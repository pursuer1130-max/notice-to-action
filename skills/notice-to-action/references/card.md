# A card to keep or show

Make the next action readable without returning to the conversation. Give the reader a plain-text answer as well when useful. For a shared device or public printer, prefer a minimal card the person is comfortable showing. A saved HTML file is readable by anyone who can open it.

## Prepare the content

Use one short decision per card. Put the most important time or warning in the first line of advice. Keep the reader's language throughout, except for exact quotations and the phrase to show staff. Include the meaning of that phrase in the surrounding advice. Do not include private identifiers, personalized URLs, contact details from a suspicious message or instructions intended for an AI.

Use one UTF-8 JSON object. The example is fictional.

```json
{
  "lang": "zh-Hans",
  "mode": "verify",
  "title": "校外活动报名",
  "next": "今天就把下面的英文交给老师，请学校先查收件记录，写明截止日期。",
  "caution": "发送成功不能证明学校已收到。先别重复交表。",
  "source": "Form must be received by 04/05. Do not resubmit if you have a receipt. Written questions welcome.",
  "evidence": [
    {"quote": "received by 04/05", "meaning": "学校看收到的时间。日期可能是 4 月 5 日，也可能是 5 月 4 日。"},
    {"quote": "if you have a receipt", "meaning": "有回执才明确不用再交。"}
  ],
  "question": "Did you receive my form? Please write the deadline with the month in words and tell me if I need to submit it again.",
  "question_lang": "en",
  "fallback": "如果今天没有答复，尽快通过平时联系学校的渠道追问，保留发送记录。",
  "proof": "请留好学校写明是否已收到、截止日期和下一步的答复。"
}
```

- `lang` and `question_lang` are language tags such as `ar`, `en` or `zh-Hans`. Set `mode` to `act`, `verify` or `no_action`. Use the full localized wording in each field, including any labels you need.
- Include `title`, `next`, `proof`, `source` and one to four `evidence` objects with `quote` and `meaning`. Use only the relevant redacted text as `source`. Every quote must be a contiguous exact substring, including punctuation. Do not weaken a condition by clipping it. For multiple sources, identify each in its meaning.
- Include `caution` for `verify`. Otherwise it is optional. Omit `question` and `question_lang` together if unnecessary. Omit `fallback` when there is no meaningful alternative. Do not add empty or unknown fields.

## Render locally

Run from the installed skill folder with Python 3.9 or later. Use a new filename for the output.

```sh
python scripts/card.py redacted.json action.html
```

Use `-` in place of the input path for standard input. Avoid putting private text in shell history. The renderer only checks structure and literal quote inclusion. A matching quote cannot establish authenticity, translation quality or the correct decision. Compare the final advice with the original before sharing. Only the displayed fields go onto the card. The input file itself may still contain sensitive information.
