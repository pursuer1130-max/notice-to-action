# 看懂就能办 · Notice to Action

**收到一张看不懂的通知，先弄清下一步。** 用你熟悉的语言，核对原文、期限和例外。需要问人时，给你一句能直接递到窗口的话。

**Get one step you can take and check.** Read a confusing notice in your language, find the exact words that matter, and take a question to the person who can resolve it.

[下载 Skill / Download ZIP](https://github.com/pursuer1130-max/notice-to-action/raw/refs/heads/main/downloads/notice-to-action.zip) · [中文](#中文上手) · [English](#quick-start) · [Español · العربية · Français · हिन्दी](START.md) · [评测与预测 / Evaluation](EVALUATION.md)

## 中文上手

**身边没有 AI 也能用。** 在 [GitHub 问询卡页面](skills/notice-to-action/assets/desk-card.html) 点击下载原始文件，或直接解压上面的 ZIP，打开 `assets/desk-card.html`。选择自己和工作人员的语言，点一句话就能放大给对方看。可打印后手写答复。卡片只提供六个常用问题，不会解读个人通知。无需登录、联网或填写资料。

**不用安装也能试。** 把[短提示词](START.md)复制到你用的 AI 里，再粘贴已遮掉姓名、证件号、住址、二维码和验证码的文字。支持读图的模型也可以看打码截图。请勿把私人通知发到公开的 GitHub Issue。

**在 Codex 中使用。** 解压上方的 ZIP，把里面的 `notice-to-action` 文件夹复制到项目的 `.agents/skills/` 下。确认路径是 `.agents/skills/notice-to-action/SKILL.md`。打开项目，试试下面的虚构案例。

> $notice-to-action 我发了报名表，只有发送成功的截图。学校写着 “Form must be received by 04/05. Do not resubmit if you have a receipt. Written questions welcome.” 我不会说英语，今天能让孩子带张纸去问。要重交吗？

**现在先让孩子带纸条问学校是否收到了。** “received by 04/05” 看的是学校收到的时间。`04/05` 可能是 4 月 5 日，也可能是 5 月 4 日。“if you have a receipt” 说有回执就别重交。只有发送截图，学校是否收到仍不清楚。

给老师看这句话，询问是否收件、截止月份和需不需要重交。

> Did you receive my form? Please write the deadline with the month in words and tell me if I need to submit it again.

保留截图和学校的书面答复。如果今天没有回复，尽快通过平时联系学校的渠道追问。要带走纸质版，可以再说“请做成可打印的行动卡”。

## Quick start

**No AI account needed for the [bilingual question sheet](skills/notice-to-action/assets/desk-card.html).** Download the raw HTML or open `assets/desk-card.html` from the extracted ZIP in a browser. Select your language and the staff member's, then tap a question to enlarge it or print the whole sheet. It has six fixed questions in Chinese, English, Spanish, French, Arabic and Hindi. It works offline and doesn't read documents. Without JavaScript the Chinese–English list remains available.

Copy a [short prompt](START.md) into a chat or install the whole [skill folder](skills/notice-to-action) under `.agents/skills/` in a Codex project. For all projects, use `~/.agents/skills/`. See [OpenAI’s skill guide](https://developers.openai.com/codex/skills).

> $notice-to-action I can’t make calls. Explain this school letter in simple English. Tell me what I can do today, what is uncertain and what I can show the clerk in French.

The skill can recommend acting, checking first, or doing nothing. It works with text. Photos need an image-capable host. The optional [printable card](skills/notice-to-action/references/card.md) uses Python 3.9+ with no third-party packages. A saved card opens offline. The AI host may need a connection and may process what you share.

**Protect your privacy.** Mask names, IDs, addresses, barcodes and codes before sharing. Keep private notices out of public issues. The skill does not authenticate a sender, determine eligibility or submit anything. If a message demands money or documents, check through a channel you independently trust. See the [FTC guidance on suspicious messages](https://consumer.ftc.gov/articles/how-recognize-and-report-spam-text-messages).

## 验证 / Checks

运行下列命令可以测试离线卡片。它会检查引句能否在输入文字中找到，但不能判断译文是否正确、通知是否真实。参见[行为测试和待验证的预测](EVALUATION.md)。

Run the offline tests from the repository root. They test the renderer. Check the agent's decisions separately with the [scenario tests](EVALUATION.md).

```sh
python -m unittest discover -s tests -v
```

[六道模拟题的逐项对照 / Paired examples](tests/comparison.md) · [MIT License](LICENSE) © 2026 pursuer1130-max
