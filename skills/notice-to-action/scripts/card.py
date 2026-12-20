"""Render a redacted notice card locally. Python 3.9+, standard library only."""

import json
import re
import sys
from html import escape
from pathlib import Path


class InvalidCard(ValueError):
    """Only fixed, non-sensitive messages should reach the terminal."""


def unique_keys(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise InvalidCard("Duplicate JSON key.")
    return result


def check_text(value, field):
    if not isinstance(value, str) or not value.strip() or "\0" in value:
        raise InvalidCard(f"Expected nonblank text for {field}.")
    if field in ("lang", "question_lang") and not re.fullmatch(
        r"[a-zA-Z]{2,8}(?:-[a-zA-Z0-9]{1,8})*", value
    ):
        raise InvalidCard(f"Invalid language tag for {field}.")


def validate(card):
    required = {"lang", "mode", "title", "next", "source", "evidence", "proof"}
    allowed = required | {"question", "question_lang", "fallback", "caution"}
    if not isinstance(card, dict) or not required <= card.keys() <= allowed:
        raise InvalidCard("Missing or unexpected card fields.")
    for field in card.keys() - {"evidence"}:
        check_text(card[field], field)
    if card["mode"] not in ("act", "verify", "no_action"):
        raise InvalidCard("Mode must be act, verify or no_action.")
    if card["mode"] == "verify" and "caution" not in card:
        raise InvalidCard("Verification needs a caution.")
    if ("question" in card) != ("question_lang" in card):
        raise InvalidCard("Supply question and question_lang together.")

    evidence = card["evidence"]
    if not isinstance(evidence, list) or not 1 <= len(evidence) <= 4:
        raise InvalidCard("Supply 1 to 4 pieces of evidence.")
    for item in evidence:
        if not isinstance(item, dict) or item.keys() != {"quote", "meaning"}:
            raise InvalidCard("Each piece of evidence needs only quote and meaning.")
        for field, value in item.items():
            check_text(value, field)
        if item["quote"] not in card["source"]:
            raise InvalidCard("A quote is absent from the source. Check verbatim text.")


STYLE = """
* { box-sizing: border-box }
body { margin: 0; background: #eef3f1; color: #162c32; font: 1.1rem/1.55 system-ui, sans-serif }
main { --accent: #006459; margin: 4vh auto; max-width: 40rem; padding: clamp(1rem,5vw,2.4rem);
       background: white; border-top: .45rem solid var(--accent); overflow-wrap: anywhere }
.verify { --accent: #874300 }
.no_action { --accent: #305588 }
h1, p, blockquote, figcaption { white-space: pre-wrap; margin: 0 }
h1 { font-size: 1.15rem; color: var(--accent) }
.next { margin-top: .6rem; font-size: 1.55rem; font-weight: 700; line-height: 1.35 }
.caution { margin-top: 1rem; padding-inline-start: .8rem; border-inline-start: .25rem solid;
           color: #843900; font-weight: 650 }
figure { margin: 1.35rem 0; border-top: 1px solid #bfcdca; padding-top: .85rem }
blockquote { color: #465b63; font-size: 1rem }
figcaption { margin-top: .25rem }
.question { padding: 1rem; border: 2px solid var(--accent); border-radius: .45rem;
            font-size: 1.3rem; font-weight: 600 }
.fallback, .proof { margin-top: 1.2rem }
.proof { border-top: 2px solid var(--accent); padding-top: .8rem; font-weight: 650 }
@page { margin: 15mm }
@media print {
  body { background: white; font-size: 12pt }
  main { max-width: none; margin: 0; padding: .8rem 0 0 }
  h1, .next { break-after: avoid }
  figure, p { break-inside: avoid }
}
"""


def render(card):
    validate(card)
    title = escape(card["title"])
    blocks = [f"<h1>{title}</h1>"]

    def paragraph(field):
        if field in card:
            lang = f' lang="{card["question_lang"]}"' if field == "question" else ""
            blocks.append(f'<p class="{field}" dir="auto"{lang}>{escape(card[field])}</p>')

    paragraph("next")
    paragraph("caution")
    for item in card["evidence"]:
        blocks.append(
            f'<figure><blockquote dir="auto" lang="">{escape(item["quote"])}</blockquote>'
            f'<figcaption dir="auto">{escape(item["meaning"])}</figcaption></figure>'
        )
    for field in ("question", "fallback", "proof"):
        paragraph(field)
    content = "\n".join(blocks)
    return f"""<!doctype html>
<html lang="{card['lang']}" dir="auto">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="format-detection" content="telephone=no,email=no,address=no">
<title>{title}</title>
<style>{STYLE}</style>
</head>
<body><main dir="auto" class="{card['mode']}">
{content}
</main></body>
</html>
"""


def main(args):
    if len(args) != 2 or Path(args[1]).suffix.lower() != ".html":
        sys.exit("Usage: python card.py INPUT.json|- NEW.html")
    try:
        data = sys.stdin.buffer.read() if args[0] == "-" else Path(args[0]).read_bytes()
        card = json.loads(data.decode("utf-8-sig"), object_pairs_hook=unique_keys)
        page = render(card).encode("utf-8")
        with Path(args[1]).open("xb") as output:
            output.write(page)
    except InvalidCard as err:
        sys.exit(str(err))
    except FileExistsError:
        sys.exit("Output already exists. Choose a new file.")
    except (ValueError, RecursionError):
        sys.exit("Invalid UTF-8 JSON input.")
    except OSError:
        sys.exit("Could not read input or write output.")


if __name__ == "__main__":
    main(sys.argv[1:])
