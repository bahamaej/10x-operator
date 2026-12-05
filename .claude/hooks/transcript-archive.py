#!/usr/bin/env python3
"""SessionEnd and SessionStart hook: keep a copy of this project's transcripts.

OFF UNLESS YOU TURN IT ON. Set the environment variable KIT_TRANSCRIPT_ARCHIVE to
a folder outside this project, for example in your shell profile:

    export KIT_TRANSCRIPT_ARCHIVE="$HOME/claude-transcript-archive"     # macOS, Linux
    setx KIT_TRANSCRIPT_ARCHIVE "%USERPROFILE%\\claude-transcript-archive"  # Windows

Why: Claude Code keeps each session's full transcript on this computer, but it
deletes old ones after a while (the cleanupPeriodDays setting). The transcript is the
only complete record of a session, so this hook copies it, gzipped, before that
happens:
  - SessionEnd: copies the session that just ended, with its subagent transcripts.
  - SessionStart: a catch-up pass over this project's transcripts, for any session
    whose end was cut short. It only copies files that are new or changed, and it
    stops after a few seconds so a session never waits on it.

The copies hold everything the session saw, including any secret that appeared in
a command or a file. Keep the archive private and out of any shared or synced
folder. The hook refuses an archive folder inside this project, so the copies can
never be committed by accident.

Layout: <archive>/<project folder name used by Claude Code>/<session>.jsonl.gz

Fails open: any error copies nothing and prints nothing.
"""

import gzip
import os
import shutil
import time
from pathlib import Path
from typing import Iterator, Optional

import hooklib

SWEEP_SECONDS = 4.0
README = (
    "Copies of Claude Code session transcripts, made by the transcript-archive hook.\n"
    "They hold everything each session saw, which can include secrets. Keep this\n"
    "folder private. Do not commit it, share it or put it in a synced folder.\n"
)


def archive_dir(root: Path) -> Optional[Path]:
    raw = os.environ.get("KIT_TRANSCRIPT_ARCHIVE", "").strip()
    if not raw:
        return None
    dest = Path(os.path.expandvars(raw)).expanduser()
    if not dest.is_absolute():
        return None
    try:
        dest.resolve().relative_to(root.resolve())
        return None  # inside the project: refuse
    except ValueError:
        return dest


def project_transcripts(data: dict, root: Path) -> Optional[Path]:
    tp = hooklib.transcript_path(data, root)
    if tp is not None:
        return tp.parent
    pt = hooklib.load_parser(root)
    if pt is None:
        return None
    try:
        d = pt.PROJECTS_ROOT / pt.project_slug(root)
        return d if d.is_dir() else None
    except Exception:
        return None


def copy_one(src: Path, src_root: Path, dest_root: Path) -> None:
    rel = src.relative_to(src_root)
    dest = dest_root / src_root.name / (rel.as_posix() + ".gz")
    try:
        if dest.exists() and src.stat().st_mtime <= dest.stat().st_mtime + 1:
            return
    except Exception:
        pass
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_name(dest.name + f".tmp{os.getpid()}")
    try:
        with src.open("rb") as fin, gzip.open(str(tmp), "wb", compresslevel=6) as fout:
            shutil.copyfileobj(fin, fout, 1024 * 1024)
        mtime = src.stat().st_mtime
        os.utime(str(tmp), (mtime, mtime))
        os.replace(str(tmp), str(dest))
    finally:
        if tmp.exists():
            try:
                tmp.unlink()
            except Exception:
                pass


def session_files(tdir: Path, transcript: Path) -> Iterator[Path]:
    yield transcript
    sub = tdir / transcript.stem
    if sub.is_dir():
        yield from sub.rglob("*.jsonl")


def main() -> None:
    root = hooklib.repo_root()
    dest = archive_dir(root)
    if dest is None:
        return
    data = hooklib.read_input()
    tdir = project_transcripts(data, root)
    if tdir is None:
        return
    dest.mkdir(parents=True, exist_ok=True)
    readme = dest / "README.txt"
    if not readme.exists():
        readme.write_text(README, encoding="utf-8")

    if data.get("hook_event_name") == "SessionEnd":
        t = hooklib.transcript_path(data, root)
        if t is not None:
            for f in session_files(tdir, t):
                try:
                    copy_one(f, tdir, dest)
                except Exception:
                    continue
        return

    deadline = time.monotonic() + SWEEP_SECONDS
    for f in tdir.rglob("*.jsonl"):
        if time.monotonic() > deadline:
            break
        try:
            copy_one(f, tdir, dest)
        except Exception:
            continue


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
