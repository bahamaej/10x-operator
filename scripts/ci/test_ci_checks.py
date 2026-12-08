"""Fixture tests for the CI checks. Run: python scripts/ci/test_ci_checks.py

Standard library only; Python 3.9 and later. Each test builds a throwaway folder.
Fake terms are built from parts so this file holds no real private name.
"""
from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import dash_check  # noqa: E402
import frontmatter_check  # noqa: E402
import image_check  # noqa: E402
import leak_check  # noqa: E402
import pointer_check  # noqa: E402
import reference_check  # noqa: E402


def make(root: Path, files: dict) -> None:
    for rel, body in files.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body, encoding="utf-8")


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()


class LeakTests(Base):
    def hashes(self):
        private = self.root / "private.txt"
        term = "zor" + "blax " + "widgets"
        private.write_text("# test list\n" + term + "\n", encoding="utf-8")
        out = self.root / "h.json"
        old = leak_check.HASH_FILE
        leak_check.HASH_FILE = out
        try:
            self.assertEqual(leak_check.build_hashes(private, out), 0)
        finally:
            leak_check.HASH_FILE = old
        return out, term

    def run_check(self, text):
        h, term = self.hashes()
        scan = self.root / "scan"
        make(scan, {"a.md": text.replace("TERM", term)})
        return leak_check.check(scan, h)

    def test_blocked_term_fails_without_printing_it(self):
        found = self.run_check("see TERM here\n")
        self.assertEqual(len(found), 1)
        self.assertNotIn("zor", found[0])

    def test_joined_form_fails(self):
        found = self.run_check("x " + "zor" + "blaxwidgets" + "\n")
        self.assertEqual(len(found), 1)

    def test_source_name_passes(self):
        self.assertEqual(self.run_check("Built from Live Your Hobby by Eric Lopez.\n"), [])

    def test_patterns(self):
        user = "/Us" + "ers/" + "jdoe/x"
        win = "C:" + "\\Us" + "ers\\" + "jdoe\\x"
        mail = "jdoe" + "@" + "corp.io"
        ident = "a" * 32
        found = self.run_check("%s\n%s\n%s\n%s\n" % (user, win, mail, ident))
        self.assertEqual(len(found), 4)

    def test_placeholders_pass(self):
        ok = "/Us" + "ers/you/x and you" + "@" + "example.com and " + "/Us" + "ers/<name>/x"
        self.assertEqual(self.run_check(ok + "\n"), [])


class OtherTests(Base):
    def test_dash(self):
        make(self.root, {"a.md": "fine\nbad " + chr(0x2014) + " here\n"})
        self.assertEqual(dash_check.check(self.root), ["a.md:2: em dash"])

    def test_dash_skips_recorded_fixtures(self):
        make(self.root, {"tests/install/fixtures/t.txt": "a " + chr(0x2014) + " b\n"})
        self.assertEqual(dash_check.check(self.root), [])

    def test_frontmatter(self):
        good = "---\nname: good\ndescription: >\n  Folded text.\n  More.\n---\nbody\n"
        make(self.root, {
            ".claude/skills/good/SKILL.md": good,
            ".claude/skills/bad/SKILL.md": "---\nname: other\nmodel: x\n---\n",
            ".claude/agents/a.md": "---\nname: a\ndescription: d\ntools: Read\nmaxTurns: 3\n---\n",
        })
        found = frontmatter_check.check(self.root)
        text = "\n".join(found)
        self.assertNotIn("skills/good", text)
        self.assertIn("missing description", text)
        self.assertIn("does not match folder", text)
        self.assertIn("'model' is not allowed", text)
        self.assertIn("'maxTurns' is not allowed", text)

    def test_reference(self):
        make(self.root, {
            "packs/p/s/SKILL.md": "x",
            "docs/real.md": "see `.claude/skills/s/SKILL.md` and `packs/p/s/SKILL.md` and `docs/<x>.md`\n"
                            "and `docs/gone.md` and `scripts/kit.py verify`\n",
            "scripts/kit.py": "",
        })
        found = reference_check.check(self.root)
        self.assertEqual(found, ["docs/real.md:2: path does not exist: docs/gone.md"])

    def test_image(self):
        make(self.root, {
            "docs/a.png": "x",
            "docs/p.md": "![ok](a.png) ![no](b.png) ![web](https://x.io/c.png)\n",
            "i.html": '<img src="docs/a.png"><img src="missing.svg">\n',
        })
        found = image_check.check(self.root)
        self.assertEqual(found, ["docs/p.md:1: image not found: b.png", "i.html:1: image not found: missing.svg"])


class PointerTests(Base):
    def test_planted_line_fails(self):
        make(self.root, {".claude/skills/x/SKILL.md": "ok\nJoin us on Sko" + "ol for more.\n"})
        self.assertEqual(pointer_check.check(self.root), [".claude/skills/x/SKILL.md:2: points to the community"])

    def test_brand_in_skill_fails(self):
        make(self.root, {"AGENTS.md": "Built by Live Your " + "Hobby.\n", "packs/p/s/SKILL.md": "Ask L" + "YH to help.\n"})
        self.assertEqual(len(pointer_check.check(self.root)), 2)

    def test_provenance_and_owner_words_pass(self):
        make(self.root, {
            "README.md": "Built at Live Your " + "Hobby by Eric " + "Lopez.\n",
            "docs/keeping-current.md": "Eric " + "Lopez runs it.\n",
            ".claude/skills/x/SKILL.md": "Add your booking link and notes from the discovery call.\n",
            "tests/t.md": "Sko" + "ol\n",
        })
        self.assertEqual(pointer_check.check(self.root), [])


if __name__ == "__main__":
    unittest.main()
