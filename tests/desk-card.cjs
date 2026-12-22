// Optional browser check. Run with Node and Playwright, e.g. node tests/desk-card.cjs
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

const card = pathToFileURL(path.join(__dirname, '../skills/notice-to-action/assets/desk-card.html')).href;

async function checkInteraction(page) {
  const find = selector => page.locator(selector);
  const row = find('.row').nth(1);
  const choices = find('#choices button');
  const dialog = find('dialog');
  await find('#reader').selectOption('zh-Hans');
  await find('#staff').selectOption('en');
  await row.press('Enter');
  await dialog.waitFor();
  assert.equal(await find('#result').isVisible(), false);
  assert.equal(await find('#choices :focus').count(), 0);
  const replies = ['We received your documents.', 'We have not received them.'];
  assert.deepEqual((await find('#choices .primary').allTextContents()).slice(0, 2), replies);
  const translated = await find('#choices .secondary').allTextContents();
  assert.notEqual(translated[0], translated[1]);
  await choices.first().press('Enter');
  assert.equal(await find('#pickedStaff').textContent(), replies[0]);
  assert.equal(await find('#pickedReader').textContent(), translated[0]);
  await page.keyboard.press('Escape');
  await dialog.waitFor({ state: 'hidden' });
  await row.click();
  assert.equal(await find('#result').isVisible(), false);
  assert.equal(await find('#pickedReader').textContent(), '');
  await choices.nth(1).click();
  assert.equal(await find('#pickedStaff').textContent(), replies[1]);
  assert.equal(await find('#pickedReader').textContent(), translated[1]);
  await find('#clear').click();
  await choices.first().click();
  await find('#close').click();
  await row.click();
  assert.equal(await find('#pickedStaff').textContent(), '');
  assert.equal(await find('#result').isVisible(), false);
  await find('#close').click();
  await find('#swap').click();
  assert.equal(await find('#reader').inputValue(), 'en');
  assert.equal(await find('#staff').inputValue(), 'zh-Hans');
  await row.click();
  assert.deepEqual(await find('#choices .primary').allTextContents(), translated);
  assert.deepEqual((await find('#choices .secondary').allTextContents()).slice(0, 2), replies);
  await find('#close').click();
}

// Run in the page so the full matrix needs only one browser round trip.
function checkMatrix() {
  const codes = ['zh-Hans', 'en', 'es', 'fr', 'ar', 'hi'];
  const counts = [4, 3, 3, 3, 4, 3];
  const get = selector => document.querySelector(selector);
  const visible = selector => get(selector).getClientRects().length > 0;
  const dialog = get('dialog');
  const texts = new Map();
  let context = 'language menus', tested = 0;
  function check(condition, message) {
    if (!condition) throw new Error(context + ': ' + message);
  }
  function select(selector, code) {
    const menu = get(selector);
    menu.value = code;
    menu.dispatchEvent(new Event('change', { bubbles: true }));
  }
  function verify(el, code, id) {
    const key = code + '/' + id;
    check(el.lang === code && el.textContent.trim(), 'missing or mislabelled ' + key);
    check(getComputedStyle(el).direction === (code === 'ar' ? 'rtl' : 'ltr'), 'direction ' + key);
    // The same question or reply must match across both roles and every pairing.
    if (!texts.has(key)) texts.set(key, el.textContent);
    check(texts.get(key) === el.textContent, 'inconsistent ' + key);
  }
  function checkEmpty() {
    check(dialog.open && visible('#choices') && !visible('#result'), 'expected unanswered question');
    check(!get('#pickedStaff').textContent && !get('#pickedReader').textContent, 'stale reply');
    check(!get('#selectedLabel').textContent, 'stale reply code');
    check(!get('#choices [aria-pressed="true"], #choices [aria-selected="true"]'), 'preselected reply');
  }
  function checkWidth(el) {
    check(el.scrollWidth <= el.clientWidth + 1, 'horizontal overflow in ' + el.tagName);
  }
  for (const reader of codes) for (const staff of codes) {
    context = reader + ' / ' + staff;
    select('#reader', reader);
    select('#staff', staff);
    check(get('#reader').value === reader && get('#staff').value === staff, 'language selection');
    check(document.documentElement.lang === reader, 'page language');
    check(document.documentElement.dir === (reader === 'ar' ? 'rtl' : 'ltr'), 'page direction');
    checkWidth(document.documentElement);
    const rows = document.querySelectorAll('.row');
    check(rows.length === counts.length, 'question count');
    rows.forEach((row, i) => {
      context = reader + ' / ' + staff + ', question ' + (i + 1);
      verify(row.querySelector('.reader'), reader, i);
      verify(row.querySelector('.staff'), staff, i);
      row.click();
      checkEmpty();
      checkWidth(dialog);
      verify(get('#large'), staff, i);
      verify(get('#small'), reader, i);
      for (let j = 0; j < counts[i]; ++j) {
        const buttons = document.querySelectorAll('#choices button');
        check(buttons.length === counts[i], 'reply count');
        const button = buttons[j], id = i + '/' + j;
        const code = String(i+1).padStart(2, '0') + 'ABCD'[j];
        const printed = document.querySelectorAll('#reverse .block')[i].querySelectorAll('.pair:not(.topic)')[j];
        check(button.querySelector('.code').textContent === code, 'wrong screen code ' + code);
        check(printed.firstElementChild.textContent === code, 'wrong paper code ' + code);
        verify(button.querySelector('.primary'), staff, id);
        verify(button.querySelector('.secondary'), reader, id);
        verify(printed.children[1], reader, id);
        verify(printed.children[2], staff, id);
        button.click();
        check(visible('#result') && visible('#clear'), 'missing result or clear button');
        check(get('#selectedLabel bdi').textContent === code, 'wrong selection code ' + code);
        verify(get('#pickedStaff'), staff, id);
        verify(get('#pickedReader'), reader, id);
        checkWidth(dialog);
        get('#clear').click();
        checkEmpty();
        tested++;
      }
      get('#close').click();
      check(!dialog.open, 'dialog stayed open');
    });
  }
  return tested;
}

async function main() {
  const browser = await chromium.launch({ headless: true, channel: process.env.BROWSER_CHANNEL || undefined });
  try {
    const page = await browser.newPage({ offline: true });
    const errors = [];
    page.on('request', request => { if (request.url() !== card) errors.push(request.url()); });
    page.on('pageerror', error => errors.push(error.message));
    page.on('console', message => { if (message.type() === 'error') errors.push(message.text()); });
    await page.goto(card);
    await checkInteraction(page);
    await page.setViewportSize({ width: 360, height: 740 });
    assert.equal(await page.evaluate(checkMatrix), 720);
    assert.deepEqual(errors, []);
    console.log('Offline desk card passed: 36 language pairs, 216 questions, 720 replies.');
  } finally {
    await browser.close();
  }
}

main().catch(error => { console.error(error); process.exitCode = 1; });
