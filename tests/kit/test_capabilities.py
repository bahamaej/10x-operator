"""Tests for scripts/capabilities.py. Run: python3 -m unittest discover -s tests/kit -v

Each test builds a tiny fake tree in a temp folder. No network, no git.
"""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import capabilities  # noqa: E402

HOOK_CMD = 'python3 "${CLAUDE_PROJECT_DIR}/.claude/hooks/run.py" %s || exit 0'

TREE = {
    ".claude/skills/core1/SKILL.md": "---\nname: core1\ndescription: Does the core thing for every single session. Use it first.\n---\nBody.\n",
    ".claude/skills/core2/SKILL.md": "---\nname: core2\ndescription: >\n  Folded text that\n  spans lines.\n---\n",
    ".claude/skills/s1/SKILL.md": "---\nname: s1\ndescription: Pack skill copied in. Second sentence.\n---\n",
    ".claude/agents/helper.md": "---\nname: helper\ndescription: Helps with reading.\n---\n",
    ".claude/rules/one.md": "# Rule one\n\nText.\n",
    ".claude/hooks/alpha.py": '#!/usr/bin/env python3\n"""Start hook: loads the index.\n\nMore.\n"""\n',
    ".claude/settings.json": json.dumps({
        "hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": HOOK_CMD % "alpha"}]}]}}),
    "docs/principles/planning.md": "# Planning\n\nText.\n",
    "templates/brief.md": "# Brief\n",
    "examples/README.md": "# Example\n",
    "kit/packs.json": json.dumps({"packs": [{
        "name": "p1", "description": "Test pack.", "skills": ["s1", "s2"],
        "agents": ["pa"], "needs": []}]}),
    "packs/p1/s1/SKILL.md": "---\nname: s1\ndescription: Pack skill one.\n---\n",
    "packs/p1/s2/SKILL.md": "---\nname: s2\ndescription: Pack skill two.\n---\n",
    "packs/p1/agents/pa.md": "---\nname: pa\ndescription: Pack agent.\n---\n",
}


def write_tree(root, files):
    for rel, text in files.items():
        p = Path(root).joinpath(*rel.split("/"))
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode())


def run(root, *argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = capabilities.main(list(argv) + ["--root", str(root)])
    return code, out.getvalue()


class CapabilitiesTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        write_tree(self.root, TREE)
        self.page = self.root / "docs" / "capabilities.md"

    def tearDown(self):
        self._tmp.cleanup()

    def sections(self):
        text = self.page.read_text(encoding="utf-8")
        parts = {}
        cur = None
        for line in text.splitlines():
            if line.startswith("## "):
                cur = line
                parts[cur] = []
            elif cur:
                parts[cur].append(line)
        return {k: "\n".join(v) for k, v in parts.items()}

    def test_core_and_pack_skills_land_in_the_right_sections(self):
        self.assertEqual(run(self.root)[0], 0)
        sec = self.sections()
        core = sec["## Core skills (2)"]
        self.assertIn("`core1`", core)
        self.assertIn("`core2`", core)
        self.assertNotIn("`s1`", core)
        pack = sec["## Packs (1)"]
        self.assertIn("### p1 (2 skills)", pack)
        self.assertIn("`s1`", pack)
        self.assertIn("`s2`", pack)
        self.assertIn("python3 scripts/kit.py pack on p1", pack)
        self.assertIn("`pa`", pack)
        self.assertNotIn("`core1`", pack)

    def test_descriptions_and_counts(self):
        run(self.root)
        text = self.page.read_text(encoding="utf-8")
        self.assertIn("| `core1` | Does the core thing for every single session. |", text)
        self.assertIn("| `core2` | Folded text that spans lines. |", text)
        sec = self.sections()
        self.assertIn("## Agents (1)", sec)
        self.assertIn("`helper`", sec["## Agents (1)"])
        self.assertNotIn("`pa`", sec["## Agents (1)"])
        self.assertIn("## Hooks (1)", sec)
        self.assertIn("| SessionStart | `alpha` | Start hook: loads the index. |", text)
        self.assertIn("## Checks (1)", sec)
        self.assertIn("## Principle pages (1)", sec)
        self.assertIn("## Templates (1)", sec)
        self.assertIn("## Examples (1)", sec)

    def test_long_description_trimmed_at_a_word_boundary(self):
        long = "word " * 80
        out = capabilities.short_description(long)
        self.assertLessEqual(len(out), capabilities.DESCRIPTION_LIMIT + 3)
        self.assertTrue(out.endswith("word..."))

    def test_thin_first_sentence_takes_the_next_one(self):
        self.assertEqual(capabilities.short_description("The first hour. Then more detail follows here."),
                         "The first hour. Then more detail follows here.")

    def test_second_run_is_byte_identical(self):
        run(self.root)
        first = self.page.read_bytes()
        run(self.root)
        self.assertEqual(first, self.page.read_bytes())
        self.assertNotIn(b"\r", first)

    def test_no_em_dash_in_output(self):
        run(self.root)
        self.assertNotIn(chr(0x2014), self.page.read_text(encoding="utf-8"))

    def test_check_exits_0_when_current_and_1_when_stale(self):
        run(self.root)
        code, _ = run(self.root, "--check")
        self.assertEqual(code, 0)
        write_tree(self.root, {".claude/skills/core3/SKILL.md": "---\nname: core3\ndescription: New.\n---\n"})
        before = self.page.read_bytes()
        code, msg = run(self.root, "--check")
        self.assertEqual(code, 1)
        self.assertIn("out of date", msg)
        self.assertEqual(before, self.page.read_bytes())

    def test_check_with_no_page_is_stale(self):
        self.assertEqual(run(self.root, "--check")[0], 1)
        self.assertFalse(self.page.exists())


if __name__ == "__main__":
    unittest.main()
