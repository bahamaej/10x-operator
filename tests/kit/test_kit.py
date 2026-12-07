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

    def test_t4c_second_apply_changes_nothing_and_undo_still_reverts(self):
        before = tree(self.copy)
        self.assertEqual(run(self.copy, "update", "--apply", "--from", str(self.rel_b))[0], 0)
        after_first = tree(self.copy, skip_state=True)
        backups = sorted((self.copy / "kit/backups").iterdir())
        code, out = run(self.copy, "update", "--apply", "--from", str(self.rel_b))
        self.assertEqual(code, 0, out)
        self.assertIn("Nothing to update", out)
        self.assertEqual(after_first, tree(self.copy, skip_state=True))
        self.assertEqual(backups, sorted((self.copy / "kit/backups").iterdir()))
        code, out = run(self.copy, "update", "--undo")
        self.assertEqual(code, 0, out)
        self.assertEqual(before, tree(self.copy))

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


class TestHostileRelease(KitTestCase):
    """Releases that try to write outside the kit's own files are refused whole."""

    def setUp(self):
        super().setUp()
        self.outside = self.tmp / "outside.txt"
        self.outside.write_text("outside\n")
        write_tree(self.copy, {".env": "KEY=mine\n", "business/profile.md": "Mine.\n"})

    def make(self, entries=None, drop=(), packs=None):
        r = self.tmp / "hostile"
        if r.exists():
            shutil.rmtree(str(r))
        shutil.copytree(str(self.rel_b), str(r))
        owned = json.loads((r / "kit/owned.json").read_text())
        for rel, cls in (entries or {}).items():
            owned["files"][rel] = {"class": cls, "sha256": "0" * 64}
        for rel in drop:
            owned["files"].pop(rel)
        (r / "kit/owned.json").write_text(json.dumps(owned))
        if packs is not None:
            (r / "kit/packs.json").write_text(json.dumps({"packs": packs}))
        return r

    def assert_refused(self, r):
        before = tree(self.copy)
        for mode in ("--plan", "--apply"):
            code, out = run(self.copy, "update", mode, "--from", str(r))
            self.assertEqual(code, 2, out)
            self.assertIn("Nothing was changed", out)
        code, out = run(self.copy, "update", "--undo")
        self.assertEqual(code, 1, out)
        self.assertEqual(before, tree(self.copy))
        self.assertEqual(self.outside.read_text(), "outside\n")
        self.assertEqual(self.read(".env"), "KEY=mine\n")
        self.assertEqual(self.read("business/profile.md"), "Mine.\n")

    def test_traversal_beside_the_copy(self):
        self.assert_refused(self.make({"newdir/../../outside.txt": "kit"}))

    def test_traversal_to_env(self):
        self.assert_refused(self.make({"newdir2/../.env": "kit"}))

    def test_case_variants(self):
        for rel in (".ENV", "Business/x.md", ".GIT/config", "KNOWLEDGE/x.md"):
            self.assert_refused(self.make({rel: "kit"}))

    def test_casefold_duplicates(self):
        self.assert_refused(self.make({"docs/A.md": "kit", "docs/a.md": "kit"}))

    def test_user_file_and_machine_path_and_wrong_class(self):
        for entries in ({"business/secret.md": "kit"}, {"kit/backups/9999/manifest.json": "kit"},
                        {"kit/state.json": "kit"}, {"templates/x.md": "seed"},
                        {".claude/settings.local.json": "seed"}):
            self.assert_refused(self.make(entries))

    def test_bad_pack_skill_and_agent_names(self):
        for p in ({"name": "../evil", "skills": [], "agents": []},
                  {"name": "p1", "skills": ["../../x"], "agents": []},
                  {"name": "p1", "skills": [], "agents": ["a/b"]}):
            self.assert_refused(self.make(packs=[p]))

    def test_pack_file_not_listed(self):
        self.assert_refused(self.make(drop=["packs/p1/s2/SKILL.md"]))

    def test_safe_rel(self):
        bad = ["", "/abs", "a/../b", "./a", "a//b", "a/", "a" + chr(92) + "b", "c:x", "a" + chr(0),
               "a" + chr(10), "dir./x", "x ", "CON", "nul.txt", "docs/Lpt1.md", "com3", ".git/config",
               "x/.GiT/y", ".."]
        for p in bad:
            with self.assertRaises(kit.UnsafePathError, msg=repr(p)):
                kit.safe_rel(p)
        for p in ("AGENTS.md", ".env.example", "a/b.c/d", "console.md", "packs/p1/s1/SKILL.md"):
            self.assertEqual(kit.safe_rel(p), p)
        with self.assertRaises(kit.UnsafePathError):
            kit.safe_rel("a/b", single=True)

    def test_planted_backup_without_state(self):
        h = kit.file_hash(self.copy / "AGENTS.md")
        write_tree(self.copy, {"kit/backups/9999/manifest.json": json.dumps(
            {"from": "0", "to": "1", "created": {"AGENTS.md": h}, "changed": {}, "removed": [],
             "created_dirs": [], "state_existed": False, "undone": False})})
        before = tree(self.copy)
        code, out = run(self.copy, "update", "--undo")
        self.assertEqual(code, 1)
        self.assertIn("There is no update to undo", out)
        self.assertEqual(before, tree(self.copy))

    def test_create_appears_between_plan_and_apply(self):
        actions, info = kit.plan_update(self.copy, self.rel_b)
        write_tree(self.copy, {"templates/new.md": "Mine, made after the plan.\n"})
        before = tree(self.copy)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = kit.apply_update(self.copy, actions, info)
        self.assertEqual(code, 1, out.getvalue())
        self.assertIn("put back", out.getvalue())
        self.assertEqual(self.read("templates/new.md"), "Mine, made after the plan.\n")
        self.assertEqual(before, tree(self.copy))

    def test_undo_leaves_created_file_the_person_edited(self):
        self.assertEqual(run(self.copy, "update", "--apply", "--from", str(self.rel_b))[0], 0)
        write_tree(self.copy, {"templates/new.md": "I edited this.\n"})
        code, out = run(self.copy, "update", "--undo")
        self.assertEqual(code, 0, out)
        self.assertEqual(self.read("templates/new.md"), "I edited this.\n")
        self.assertIn("Left templates/new.md", out)
        code, out = run(self.copy, "update", "--undo")
        self.assertEqual(code, 1, out)

    def test_symlinked_parent_folder(self):
        target = self.tmp / "elsewhere"
        target.mkdir()
        try:
            os.symlink(str(target), str(self.copy / "linked"))
        except (OSError, NotImplementedError):
            self.skipTest("symlinks not available")
        g = kit.Kit(self.copy).guard(extra_kit={"linked/x.md"})
        with self.assertRaises(kit.ProtectedPathError):
            g.write_bytes("linked/x.md", b"x")
        self.assertFalse((target / "x.md").exists())

    @unittest.skipIf(not hasattr(os, "symlink"), "symlinks not available")
    def test_link_at_temp_file_is_refused(self):
        outside = self.tmp / "victim.txt"
        outside.write_text("victim\n")
        try:
            os.symlink(str(outside), str(self.copy / "AGENTS.md.kit-tmp"))
        except (OSError, NotImplementedError):
            self.skipTest("symlinks not available")
        g = kit.Kit(self.copy).guard()
        with self.assertRaises(kit.ProtectedPathError):
            g.write_bytes("AGENTS.md", b"new\n")
        self.assertEqual(outside.read_text(), "victim\n")
        self.assertEqual(self.read("AGENTS.md"), "Operating guidance A.\n")
        # a stale plain temp file is cleared and the write goes ahead
        os.unlink(str(self.copy / "AGENTS.md.kit-tmp"))
        (self.copy / "AGENTS.md.kit-tmp").write_text("stale\n")
        g.write_bytes("AGENTS.md", b"new\n")
        self.assertEqual(self.read("AGENTS.md"), "new\n")
        self.assertFalse(os.path.lexists(str(self.copy / "AGENTS.md.kit-tmp")))

    @unittest.skipIf(not hasattr(os, "symlink"), "symlinks not available")
    def test_undo_does_not_remove_folders_through_a_link(self):
        elsewhere = self.tmp / "elsewhere"
        (elsewhere / "empty").mkdir(parents=True)
        try:
            os.symlink(str(elsewhere), str(self.copy / "linked"))
        except (OSError, NotImplementedError):
            self.skipTest("symlinks not available")
        self.assertEqual(run(self.copy, "update", "--apply", "--from", str(self.rel_b))[0], 0)
        brel = json.loads(self.read("kit/state.json"))["last_update"]["backup"]
        mpath = self.copy / brel / "manifest.json"
        m = json.loads(mpath.read_text())
        m["created_dirs"] += ["linked/empty", "linked"]
        mpath.write_text(json.dumps(m))
        code, out = run(self.copy, "update", "--undo")
        self.assertEqual(code, 0, out)
        self.assertTrue((elsewhere / "empty").is_dir())
        self.assertTrue(os.path.islink(str(self.copy / "linked")))
        self.assertFalse((self.copy / "business/brand").exists())

    def test_file_edited_between_plan_and_apply(self):
        # AGENTS.md is replaced, docs/old-page.md is removed; each is edited mid-apply
        for rel in ("AGENTS.md", "docs/old-page.md"):
            with self.subTest(rel=rel):
                shutil.rmtree(str(self.copy))
                shutil.copytree(str(self.rel_a), str(self.copy))
                actions, info = kit.plan_update(self.copy, self.rel_b)
                before = tree(self.copy)
                edited = b"Edited by me after the plan.\n"
                real_copy = kit.WriteGuard.copy

                def copy_then_edit(guard, src, target, create=False, **kw):
                    real_copy(guard, src, target, create=create, **kw)
                    if target == ".claude/skills/core1/SKILL.md":
                        (self.copy / rel).write_bytes(edited)

                out = io.StringIO()
                orig = kit.WriteGuard.copy
                kit.WriteGuard.copy = copy_then_edit
                try:
                    with contextlib.redirect_stdout(out):
                        code = kit.apply_update(self.copy, actions, info)
                finally:
                    kit.WriteGuard.copy = orig
                self.assertEqual(code, 1, out.getvalue())
                self.assertIn(rel, out.getvalue())
                self.assertIn("put back", out.getvalue())
                self.assertEqual((self.copy / rel).read_bytes(), edited)
                before[rel] = hashlib.sha256(edited).hexdigest()
                self.assertEqual(before, tree(self.copy))

    @unittest.skipIf(not hasattr(os, "symlink"), "symlinks not available")
    def test_links_in_a_folder_release(self):
        def link(src, dst):
            try:
                os.symlink(str(src), str(dst))
            except (OSError, NotImplementedError):
                self.skipTest("symlinks not available")

        # a listed file that is a link to a file outside with the listed bytes
        r = self.make()
        out_file = self.tmp / "outside-new.md"
        shutil.copyfile(str(r / "templates/new.md"), str(out_file))
        (r / "templates/new.md").unlink()
        link(out_file, r / "templates/new.md")
        self.assert_refused(r)
        # a parent folder of a listed file that is a link
        r = self.make()
        out_dir = self.tmp / "outside-templates"
        if out_dir.exists():
            shutil.rmtree(str(out_dir))
        shutil.copytree(str(r / "templates"), str(out_dir))
        shutil.rmtree(str(r / "templates"))
        link(out_dir, r / "templates")
        self.assert_refused(r)
        # kit/owned.json itself a link
        r = self.make()
        out_owned = self.tmp / "outside-owned.json"
        shutil.copyfile(str(r / "kit/owned.json"), str(out_owned))
        (r / "kit/owned.json").unlink()
        link(out_owned, r / "kit/owned.json")
        self.assert_refused(r)

    def test_look_alike_names(self):
        for p in ("docs/caf" + chr(0xE9) + ".md", "docs/cafe" + chr(0x301) + ".md",
                  "AGENTS" + chr(0x200C) + ".md", "PROGRA~1/x.md", "docs/a~b.md", "docs/a b.md",
                  "com" + chr(0xB9), "docs/x" + chr(0xFF0E) + "md"):
            with self.assertRaises(kit.UnsafePathError, msg=repr(p)):
                kit.safe_rel(p)
        self.assert_refused(self.make({"AGENTS" + chr(0x200C) + ".md": "kit"}))


class TestPlanAndArchives(KitTestCase):
    def zip_of(self, root, extra=None):
        archive = self.tmp / "rel.zip"
        with zipfile.ZipFile(str(archive), "w") as zf:
            for p in root.rglob("*"):
                if p.is_file():
                    zf.write(str(p), "wrap/" + p.relative_to(root).as_posix())
            for name, data in (extra or {}).items():
                zf.writestr(name, data)
        return archive

    def test_auto_block_only_for_files_that_run(self):
        code, out = run(self.copy, "update", "--plan", "--from", str(self.rel_b))
        self.assertNotIn("run on their own", out)
        write_tree(self.rel_b, {".claude/hooks/x.py": "print(1)\n"})
        self.assertEqual(run(self.rel_b, "release-manifest")[0], 0)
        for mode in ("--plan", "--apply"):
            code, out = run(self.copy, "update", mode, "--from", str(self.rel_b))
            self.assertEqual(code, 0, out)
            self.assertIn("run on their own or set permissions", out)
            self.assertIn("  Add .claude/hooks/x.py", out)
            self.assertIn("GitHub releases page", out)

    def test_sha256(self):
        archive = self.zip_of(self.rel_b)
        good = hashlib.sha256(archive.read_bytes()).hexdigest()
        code, out = run(self.copy, "update", "--plan", "--from", str(archive))
        self.assertIn("not checked against a published checksum", out)
        before = tree(self.copy)
        code, out = run(self.copy, "update", "--apply", "--from", str(archive), "--sha256", "0" * 64)
        self.assertEqual(code, 2, out)
        self.assertEqual(before, tree(self.copy))
        code, out = run(self.copy, "update", "--plan", "--from", str(self.rel_b), "--sha256", good)
        self.assertEqual(code, 2, out)
        self.assertIn("not a folder", out)
        code, out = run(self.copy, "update", "--apply", "--from", str(archive), "--sha256", good.upper())
        self.assertEqual(code, 0, out)
        self.assertEqual(self.read("kit/VERSION"), "1.1.0\n")

    def test_zip_traversal_entry(self):
        archive = self.zip_of(self.rel_b, {"../evil": "x"})
        code, out = run(self.copy, "update", "--plan", "--from", str(archive))
        self.assertEqual(code, 2, out)
        self.assertIn("unsafe path", out)
        self.assertFalse((self.tmp / "evil").exists())

    def test_extract_cap(self):
        archive = self.zip_of(self.rel_b)
        old = kit.MAX_EXTRACT
        kit.MAX_EXTRACT = 10
        try:
            code, out = run(self.copy, "update", "--plan", "--from", str(archive))
        finally:
            kit.MAX_EXTRACT = old
        self.assertEqual(code, 2, out)
        self.assertIn("larger than this tool accepts", out)


if __name__ == "__main__":
    unittest.main()
