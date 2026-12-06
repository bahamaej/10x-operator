"""Tests for scripts/kit.py. Run: python3 -m unittest discover -s tests/kit -v

Each test builds throwaway kit copies in a temp folder. No network, no git.
"""
import contextlib
import hashlib
import io
import json
import os
import shutil
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
import kit  # noqa: E402

os.environ["KIT_NO_GIT"] = "1"

RELEASE_A = {
    "kit/VERSION": "1.0.0\n",
    ".gitignore": "__pycache__/\n.env\nkit/state.json\nkit/backups/\n",
    "AGENTS.md": "Operating guidance A.\n",
    "CLAUDE.md": "@AGENTS.md\n",
    ".claude/skills/core1/SKILL.md": "Core skill one, version A.\n",
    ".claude/skills/core1/references/core1-setup.md": "Setup starter A.\n",
    ".claude/skills/core2/SKILL.md": "Core skill two.\n",
    "templates/brief.md": "Brief template A.\n",
    "docs/old-page.md": "A page dropped in B.\n",
    "business/profile.md": "Not set up yet.\n",
    "business/README.md": "Business folder guide.\n",
    "knowledge/MEMORY.md": "# Memory\n",
    "packs/p1/s1/SKILL.md": "Pack skill s1, version A.\n",
    "packs/p1/s1/references/s1-setup.md": "Pack setup starter.\n",
    "packs/p1/s2/SKILL.md": "Pack skill s2.\n",
    "kit/packs.json": json.dumps({"packs": [{"name": "p1", "description": "Test pack.",
                                            "skills": [], "agents": [], "needs": []}]}),
}


def run(root, *argv):
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = kit.main(list(argv), root=Path(root))
    return code, out.getvalue()


def write_tree(root, files, crlf=False):
    for rel, text in files.items():
        p = Path(root).joinpath(*rel.split("/"))
        p.parent.mkdir(parents=True, exist_ok=True)
        data = text.encode()
        if crlf:
            data = data.replace(b"\n", b"\r\n")
        p.write_bytes(data)


def tree(root, skip_state=False):
    out = {}
    for p in sorted(Path(root).rglob("*")):
        if not p.is_file():
            continue
        rel = p.relative_to(root).as_posix()
        if rel.startswith("kit/backups/") or (skip_state and rel == "kit/state.json"):
            continue
        out[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
    return out


class KitTestCase(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp(prefix="kit-test-"))
        self.rel_a = self.tmp / "release-a"
        write_tree(self.rel_a, RELEASE_A)
        self.assertEqual(run(self.rel_a, "release-manifest")[0], 0)
        self.rel_b = self.tmp / "release-b"
        shutil.copytree(str(self.rel_a), str(self.rel_b))
        b = dict(RELEASE_A)
        b["kit/VERSION"] = "1.1.0\n"
        b["AGENTS.md"] = "Operating guidance B.\n"
        b["templates/new.md"] = "A template new in B.\n"
        b["business/brand/voice.md"] = "Voice starter, new in B.\n"
        b[".claude/skills/core1/SKILL.md"] = "Core skill one, version B.\n"
        b[".claude/skills/core1/references/core1-setup.md"] = "Setup starter B.\n"
        b["packs/p1/s1/SKILL.md"] = "Pack skill s1, version B.\n"
        write_tree(self.rel_b, b)
        (self.rel_b / "docs" / "old-page.md").unlink()
        self.assertEqual(run(self.rel_b, "release-manifest")[0], 0)
        self.copy = self.tmp / "copy"
        shutil.copytree(str(self.rel_a), str(self.copy))

    def tearDown(self):
        shutil.rmtree(str(self.tmp), ignore_errors=True)

    def read(self, rel):
        return (self.copy / rel).read_text()


class TestUpdate(KitTestCase):
    def test_t1_clean_update(self):
        code, out = run(self.copy, "update", "--apply", "--from", str(self.rel_b))
        self.assertEqual(code, 0, out)
        self.assertEqual(self.read("AGENTS.md"), "Operating guidance B.\n")
        self.assertEqual(self.read("templates/new.md"), "A template new in B.\n")
        self.assertEqual(self.read("business/brand/voice.md"), "Voice starter, new in B.\n")
        self.assertFalse((self.copy / "docs/old-page.md").exists())
        self.assertEqual(self.read("kit/VERSION"), "1.1.0\n")
        self.assertEqual(run(self.copy, "verify")[0], 0)

    def test_t2_customized_copy(self):
        write_tree(self.copy, {
            "business/profile.md": "Acme Studio. We sell design.\n",
            "knowledge/MEMORY.md": "# Memory\n- 2026-12-01 always invoice on Fridays.\n",
            "business/clients/acme/notes.md": "Client notes.\n",
            ".claude/skills/my-own/SKILL.md": "My own skill.\n",
            ".claude/skills/core1/SKILL.md": "Core skill one, edited by me.\n",
        })
        before = tree(self.copy)
        code, out = run(self.copy, "update", "--apply", "--from", str(self.rel_b))
        self.assertEqual(code, 0, out)
        after = tree(self.copy)
        for rel in ["business/profile.md", "knowledge/MEMORY.md", "business/README.md",
                    "business/clients/acme/notes.md", ".claude/skills/my-own/SKILL.md",
                    ".claude/skills/core1/SKILL.md"]:
            self.assertEqual(before[rel], after[rel], rel)
        self.assertIn(".claude/skills/core1/SKILL.md", out)
        self.assertNotIn("my-own", out)

    def test_t2b_setup_file_is_seed(self):
        write_tree(self.copy, {".claude/skills/core1/references/core1-setup.md": "My business setup.\n"})
        code, out = run(self.copy, "update", "--apply", "--from", str(self.rel_b))
        self.assertEqual(code, 0, out)
        self.assertEqual(self.read(".claude/skills/core1/references/core1-setup.md"), "My business setup.\n")
        self.assertNotIn("core1-setup.md", out)

    def test_t3_no_state_zip(self):
        self.assertFalse((self.copy / "kit/state.json").exists())
        archive = self.tmp / "release-b.zip"
        with zipfile.ZipFile(str(archive), "w") as zf:
            for p in self.rel_b.rglob("*"):
                if p.is_file():
                    zf.write(str(p), "10x-operator-1.1.0/" + p.relative_to(self.rel_b).as_posix())
        code, out = run(self.copy, "update", "--apply", "--from", str(archive))
        self.assertEqual(code, 0, out)
        self.assertEqual(self.read("kit/VERSION"), "1.1.0\n")
        self.assertEqual(self.read("AGENTS.md"), "Operating guidance B.\n")

    def test_t4_undo(self):
        write_tree(self.copy, {"business/clients/acme/notes.md": "Client notes.\n",
                               "templates/brief.md": "My edited brief.\n"})
        self.assertEqual(run(self.copy, "pack", "on", "p1")[0], 0)
        before = tree(self.copy)
        self.assertEqual(run(self.copy, "update", "--apply", "--from", str(self.rel_b))[0], 0)
        self.assertNotEqual(before, tree(self.copy))
        code, out = run(self.copy, "update", "--undo")
        self.assertEqual(code, 0, out)
        self.assertEqual(before, tree(self.copy))
        self.assertFalse((self.copy / "templates").joinpath("new.md").exists())

    def test_t4b_undo_without_state(self):
        before = tree(self.copy)
        run(self.copy, "update", "--apply", "--from", str(self.rel_b))
        run(self.copy, "update", "--undo")
        self.assertEqual(before, tree(self.copy))
        self.assertFalse((self.copy / "business/brand").exists())

    def test_t6_crlf_checkout(self):
        shutil.rmtree(str(self.copy))
        shutil.copytree(str(self.rel_a), str(self.copy))
        write_tree(self.copy, {k: v for k, v in RELEASE_A.items() if not k.endswith(".json")}, crlf=True)
        code, out = run(self.copy, "update", "--plan", "--from", str(self.rel_b))
        self.assertEqual(code, 0, out)
        self.assertNotIn("Keep", out)
        self.assertIn("Update AGENTS.md.", out)
        self.assertEqual(run(self.copy, "verify")[0], 0)

    def test_t7_plan_writes_nothing(self):
        write_tree(self.copy, {".claude/skills/core1/SKILL.md": "Edited.\n"})
        before = tree(self.copy)
        code, out = run(self.copy, "update", "--plan", "--from", str(self.rel_b))
        self.assertEqual(code, 0, out)
        self.assertIn("Nothing has been written", out)
        self.assertEqual(before, tree(self.copy))
        self.assertFalse((self.copy / "kit/state.json").exists())

    def test_pack_copies_refreshed(self):
        run(self.copy, "pack", "on", "p1")
        run(self.copy, "update", "--apply", "--from", str(self.rel_b))
        self.assertEqual(self.read(".claude/skills/s1/SKILL.md"), "Pack skill s1, version B.\n")

    def test_edited_pack_copy_is_the_persons_before_and_after_an_update(self):
        run(self.copy, "pack", "on", "p1")
        write_tree(self.copy, {".claude/skills/s1/SKILL.md": "My own version.\n"})
        code, out = run(self.copy, "verify")
        self.assertEqual(code, 0, out)
        self.assertIn("You changed your copy of the pack file .claude/skills/s1/SKILL.md", out)
        run(self.copy, "update", "--apply", "--from", str(self.rel_b))
        self.assertEqual(self.read(".claude/skills/s1/SKILL.md"), "My own version.\n")
        code, out = run(self.copy, "verify")
        self.assertEqual(code, 0, out)


class TestPacks(KitTestCase):
    def test_t5_on_off_round_trip(self):
        write_tree(self.copy, {"business/profile.md": "Filled in.\n"})
        before = tree(self.copy, skip_state=True)
        code, out = run(self.copy, "pack", "on", "p1")
        self.assertEqual(code, 0, out)
        self.assertTrue((self.copy / ".claude/skills/s1/SKILL.md").exists())
        self.assertEqual(before["business/profile.md"], tree(self.copy)["business/profile.md"])
        self.assertEqual(run(self.copy, "verify")[0], 0)
        code, out = run(self.copy, "pack", "off", "p1")
        self.assertEqual(code, 0, out)
        self.assertEqual(before, tree(self.copy, skip_state=True))
        self.assertFalse((self.copy / ".claude/skills/s1").exists())

    def test_t5_off_leaves_edited(self):
        run(self.copy, "pack", "on", "p1")
        write_tree(self.copy, {".claude/skills/s2/SKILL.md": "Edited by me.\n",
                               ".claude/skills/s1/references/s1-setup.md": "My setup.\n"})
        code, out = run(self.copy, "pack", "off", "p1")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.read(".claude/skills/s2/SKILL.md"), "Edited by me.\n")
        self.assertEqual(self.read(".claude/skills/s1/references/s1-setup.md"), "My setup.\n")
        self.assertIn(".claude/skills/s2/SKILL.md", out)
        self.assertIn("s1-setup.md", out)
        self.assertFalse((self.copy / ".claude/skills/s1/SKILL.md").exists())

    def test_t5_on_refuses_clash(self):
        write_tree(self.copy, {".claude/skills/s1/SKILL.md": "My own s1.\n"})
        before = tree(self.copy)
        code, out = run(self.copy, "pack", "on", "p1")
        self.assertEqual(code, 1)
        self.assertIn("Refused", out)
        self.assertEqual(before, tree(self.copy))

    def test_pack_list(self):
        code, out = run(self.copy, "pack", "list")
        self.assertIn("p1", out)
        self.assertIn("off", out)


class TestGuard(KitTestCase):
    def test_t8_guard_refuses(self):
        g = kit.Kit(self.copy).guard()
        with self.assertRaises(kit.ProtectedPathError):
            g.write_bytes("business/profile.md", b"x")
        with self.assertRaises(kit.ProtectedPathError):
            g.write_bytes("knowledge/x.md", b"x")
        with self.assertRaises(kit.ProtectedPathError):
            g.write_bytes(".claude/skills/my-own/SKILL.md", b"x")
        with self.assertRaises(kit.ProtectedPathError):
            g.write_bytes(".claude/skills/core1/references/core1-setup.md", b"x")
        with self.assertRaises(kit.ProtectedPathError):
            g.remove("business/profile.md")
        self.assertEqual(self.read("business/profile.md"), "Not set up yet.\n")
        g.write_bytes("AGENTS.md", b"ok\n")  # a kit file is allowed

    def test_verify_catches_stale_manifest(self):
        write_tree(self.copy, {"AGENTS.md": "Changed without a new manifest.\n",
                               "docs/unlisted.md": "New page.\n"})
        code, out = run(self.copy, "verify", "--strict")
        self.assertEqual(code, 1)
        self.assertIn("AGENTS.md", out)
        self.assertIn("docs/unlisted.md", out)

    def test_verify_in_a_fresh_copy_treats_new_files_as_the_persons(self):
        write_tree(self.copy, {".claude/skills/my-own/SKILL.md": "Mine.\n"})
        code, out = run(self.copy, "verify")
        self.assertEqual(code, 0)
        self.assertIn("Treated as yours: .claude/skills/my-own/SKILL.md", out)


if __name__ == "__main__":
    unittest.main()
