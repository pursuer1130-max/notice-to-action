# 看懂就能办 · Notice to Action

**收到一张看不懂的通知，先弄清下一步。** 用你熟悉的语言，核对原文、期限和例外。需要问人时，给你一句能直接递到窗口的话。

**Get one step you can take and check.** Read a confusing notice in your language, find the exact words that matter, and take a question to the person who can resolve it.

[下载 Skill / Download ZIP](https://github.com/pursuer1130-max/notice-to-action/raw/refs/heads/main/downloads/notice-to-action.zip) · [中文](#中文上手) · [English](#quick-start) · [Español · العربية · Français · हिन्दी](START.md) · [评测与预测 / Evaluation](EVALUATION.md)

[离线问询卡 / Offline HTML](https://github.com/pursuer1130-max/notice-to-action/raw/refs/heads/main/skills/notice-to-action/assets/desk-card.html) · [中英双面版 / 中文 + English PDF](downloads/desk-card-zh-en.pdf) · [六语合订本 / All 15 pairs PDF](downloads/desk-cards-15.pdf)

## 中文上手

**在办事窗口，双方语言不通时**，用浏览器打开下载好的问询卡，也可以在 ZIP 里找 `assets/desk-card.html`。卡片能离线用，无需登录或填写个人资料。

1. 选好你和工作人员的语言。点一个问题，例如第 02 题“您收到我的材料了吗？”
2. 请对方点选或指出符合情况的答复。屏幕会同时显示两种语言。没有合适的选项就请对方写下来。
3. 返回前记下编号。返回会清除选择。请另外保留正式回执，并让工作人员写清缺什么、哪天几点前要交。

卡片有 6 个问题和 20 个固定答复，支持简体中文、英语、西班牙语、法语、阿拉伯语和印地语。它不会读取通知或翻译自由输入的内容。关闭 JavaScript 后仍可查看中英问题。纸质版可按合订本书签选两页，A4 纵向、长边翻页双面打印，正面提问并手写，背面指选答复。

**拿着答复回来问 Skill**，例如“$notice-to-action 工作人员在办事问询卡上选了 02A 和 04B，是通过了吗？”

> 还不能确认通过。02A 表示工作人员说已收到材料，04B 表示还缺一些。现在请对方写下缺项和最晚补交时间。可以给对方看这句英文。
>
> Could you write down what’s missing and the exact date and time you need it by?

[答复编号](skills/notice-to-action/references/replies.md)只适用于这张卡。其他机构的编号要看它们自己的说明。

**不用安装也能试。** 把[短提示词](START.md)复制到你用的 AI 里，再粘贴已遮掉姓名、证件号、住址、二维码和验证码的文字。支持读图的模型也可以看打码截图。请勿把私人通知发到公开的 GitHub Issue。

**在 Codex 中使用。** 解压上方的 ZIP，把里面的 `notice-to-action` 文件夹复制到项目的 `.agents/skills/` 下。确认路径是 `.agents/skills/notice-to-action/SKILL.md`。打开项目，试试下面的虚构案例。

> $notice-to-action 我发了报名表，只有发送成功的截图。学校写着 “Form must be received by 04/05. Do not resubmit if you have a receipt. Written questions welcome.” 我不会说英语，今天能让孩子带张纸去问。要重交吗？

**现在先让孩子带纸条问学校是否收到了。** “received by 04/05” 看的是学校收到的时间。`04/05` 可能是 4 月 5 日，也可能是 5 月 4 日。“if you have a receipt” 说有回执就别重交。只有发送截图，学校是否收到仍不清楚。

给老师看这句话，询问是否收件、截止月份和需不需要重交。

> Did you receive my form? Please write the deadline with the month in words and tell me if I need to submit it again.

保留截图和学校的书面答复。如果今天没有回复，尽快通过平时联系学校的渠道追问。要带走纸质版，可以再说“请做成可打印的行动卡”。

## Quick start

**At a counter with no shared language?** Open the downloaded HTML or `assets/desk-card.html` from the extracted ZIP in a browser. Choose both languages and tap a question. Staff can tap or point to a reply. Ask them to write down specifics or any answer missing from the list. Note the code before going back, which clears the selection. Keep the official receipt separately.

The offline card has six questions and 20 fixed replies in Simplified Chinese, English, Spanish, French, Arabic and Hindi. It needs no AI account and cannot read documents or translate free text. Without JavaScript you can still read the Chinese–English questions. For paper, print a bookmarked pair from the [booklet](downloads/desk-cards-15.pdf) on both sides of one A4 sheet, flipping on the long edge.

Tell the skill which [card codes](skills/notice-to-action/references/replies.md) staff chose. For example, **02A + 04B** means they say they received documents and some are missing. Ask for the list and the deadline. Approval is still unknown. Codes on unrelated slips may mean something else.

Copy a [short prompt](START.md) into a chat or install the whole [skill folder](skills/notice-to-action) under `.agents/skills/` in a Codex project. For all projects, use `~/.agents/skills/`. See [OpenAI’s skill guide](https://developers.openai.com/codex/skills).

> $notice-to-action I can’t make calls. Explain this school letter in simple English. Tell me what I can do today, what is uncertain and what I can show the clerk in French.

The skill can recommend acting, checking first, or doing nothing. It works with text. Photos need an image-capable host. The optional [printable card](skills/notice-to-action/references/card.md) uses Python 3.9+ with no third-party packages. A saved card opens offline. The AI host may need a connection and may process what you share.

**Protect your privacy.** Mask names, IDs, addresses, barcodes and codes before sharing. Keep private notices out of public issues. The skill does not authenticate a sender, determine eligibility or submit anything. If a message demands money or documents, check through a channel you independently trust. See the [FTC guidance on suspicious messages](https://consumer.ftc.gov/articles/how-recognize-and-report-spam-text-messages).

## 打印页码 / Pages to print

| 第一种语言 / First language | 第二种语言及页码 / Second language and pages |
|---|---|
| 简体中文 | English 1–2 · Español 3–4 · Français 5–6 · العربية 7–8 · हिन्दी 9–10 |
| English | Español 11–12 · Français 13–14 · العربية 15–16 · हिन्दी 17–18 |
| Español | Français 19–20 · العربية 21–22 · हिन्दी 23–24 |
| Français | العربية 25–26 · हिन्दी 27–28 |
| العربية | हिन्दी 29–30 |

## 验证 / Checks

运行下列命令可以测试离线卡片。它会检查引句能否在输入文字中找到，但不能判断译文是否正确、通知是否真实。参见[行为测试和待验证的预测](EVALUATION.md)。

Run the offline tests from the repository root. They test the renderer. Check the agent's decisions separately with the [scenario tests](EVALUATION.md).

```sh
python -m unittest discover -s tests -v
```

用 Node.js、Playwright 和 Chromium 运行下方的可选浏览器测试。它会离线检查 36 种语言组合的 216 个问题界面和 720 次答复选择。测试通过不能证明每句翻译都准确。

The optional browser test uses Node.js, Playwright and Chromium. Set `BROWSER_CHANNEL=msedge` to use an installed Edge browser. It checks selection, clearing, language direction and consistency between printed and displayed codes. Translation quality still needs human review.

```sh
node tests/desk-card.cjs
```

[六道模拟题的逐项对照 / Paired examples](tests/comparison.md) · [MIT License](LICENSE) © 2026 pursuer1130-max
