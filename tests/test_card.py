"""Exercise the shipped CLI using synthetic data only."""

import json
import subprocess
import sys
import tempfile
import unittest
from html.parser import HTMLParser
from pathlib import Path


PROGRAM = Path(__file__).resolve().parents[1] / "skills/notice-to-action/scripts/card.py"
PRIVATE = "private-123"


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.tags = []
        self.text = []
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        self.tags.append((tag, dict(attrs)))

    def handle_data(self, data):
        self.text.append(data)


class CardTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.output = Path(tmp.name) / "卡片.html"
        self.card = {
            "lang": "ar",
            "mode": "verify",
            "title": "موعد التسجيل",
            "next": "اسأل المدرسة عن التاريخ.",
            "source": f"{PRIVATE}\nFecha límite 04/05",
            "evidence": [{"quote": "04/05", "meaning": "التاريخ غير واضح."}],
            "caution": "لا تفترض ترتيب الشهر واليوم.",
            "question_lang": "es-MX",
            "question": "¿Podría escribir el mes en palabras?",
            "fallback": "اعرض البطاقة على موظف المدرسة.",
            "proof": "احتفظ بالتاريخ المكتوب.",
        }

    def invoke(self, raw=None, from_file=False):
        if raw is None:
            raw = json.dumps(self.card, ensure_ascii=False).encode()
        arg = "-"
        if from_file:
            arg = self.output.with_suffix(".json")
            arg.write_bytes(raw)
            raw = b""
        result = subprocess.run(
            [sys.executable, str(PROGRAM), arg, self.output],
            input=raw, capture_output=True, timeout=10,
        )
        self.assertNotIn(PRIVATE.encode(), result.stdout + result.stderr)
        return result

    def rejected(self, raw=None):
        result = self.invoke(raw)
        self.assertNotEqual(result.returncode, 0)
        self.assertNotIn(b"Traceback", result.stderr)
        self.assertFalse(self.output.exists())

    def test_multilingual_file(self):
        result = self.invoke(from_file=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        page = Page(self.output)
        self.assertNotIn(PRIVATE, self.output.read_text(encoding="utf-8"))
        self.assertIn(("html", {"lang": "ar", "dir": "auto"}), page.tags)
        self.assertIn(("p", {"class": "question", "dir": "auto", "lang": "es-MX"}), page.tags)
        visible = [self.card["next"], self.card["caution"], "04/05",
                   self.card["evidence"][0]["meaning"], self.card["question"],
                   self.card["fallback"], self.card["proof"]]
        offsets = [page.text.index(item) for item in visible]
        self.assertEqual(offsets, sorted(offsets))

    def test_untrusted_text_stays_text(self):
        attack = '</title><script>alert(1)</script><img src="https://example.invalid">&'
        self.card.update(title=attack, source=attack, next=attack, question=attack)
        self.card["evidence"][0].update(quote=attack, meaning=attack)
        result = self.invoke()
        self.assertEqual(result.returncode, 0, result.stderr)
        page = Page(self.output)
        self.assertFalse({"a", "img", "script", "iframe", "link"} & {t for t, _ in page.tags})
        self.assertIn(attack, page.text)

    def test_refuses_invented_quote(self):
        self.card["evidence"][0]["quote"] = "05/04"
        self.rejected()

    def test_verify_requires_caution(self):
        self.card.pop("caution")
        self.rejected()

    def test_rejects_invalid_fields(self):
        for change in ({"question_lang": 'en" onclick="bad'}, {"question": ""},
                       {"unused": PRIVATE}, {"mode": "yes"}, {"proof": None},
                       {"evidence": []}, {"evidence": self.card["evidence"] * 5}):
            with self.subTest(field=list(change)):
                saved = self.card.copy()
                self.card.update(change)
                self.rejected()
                self.card = saved
        self.card.pop("question_lang")
        self.rejected()

    def test_duplicate_keys_or_malformed_input(self):
        duplicate = ('{"mode":"act",' + json.dumps(self.card)[1:]).encode()
        for raw in (duplicate, PRIVATE.encode(), b"\xff", b"[]"):
            self.rejected(raw)

    def test_minimal_cards(self):
        for field in ("question", "question_lang", "caution", "fallback"):
            self.card.pop(field)
        for mode in ("act", "no_action"):
            self.card["mode"] = mode
            self.output = self.output.with_name(mode + ".html")
            result = self.invoke()
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn(self.card["proof"], Page(self.output).text)

    def test_refuses_overwrite(self):
        self.output.write_bytes(b"original")
        self.assertNotEqual(self.invoke().returncode, 0)
        self.assertEqual(self.output.read_bytes(), b"original")


if __name__ == "__main__":
    unittest.main()
