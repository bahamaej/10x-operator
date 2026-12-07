#!/usr/bin/env python3
"""Judge for one install-test run.

Grades ONE run from its session transcript alone. It reads three files: the
transcript, checks.json and judge-prompt.md. It does not read the product
repo's docs or the driver's own summary.

The judge model answers a fixed list of yes/no questions (checks.json), each
with a quoted line of evidence. This script checks every quote really is in the
transcript, then works out PASS or FAIL itself from the answers.

Who judges: `codex exec` (read-only) when codex is on PATH, so the grader is a
different model family from the run. Otherwise a fresh `claude -p` call from an
empty temp folder, with a clear line saying the judge was same-family.

Usage:
    python3 judge.py TRANSCRIPT [--json OUT.json]
    python3 judge.py --calibrate

Environment (optional):
    JUDGE_BACKEND          codex | claude   (default: codex if found, else claude)
    JUDGE_CODEX_EFFORT     reasoning effort for codex (default: medium)
    JUDGE_TIMEOUT          seconds per call (default: 600)

Standard library only. Python 3.9 compatible. No model ID is set here: each CLI
uses its own default model.
"""
import argparse
import json
import os
import pathlib
import shutil
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
CHECKS_FILE = HERE / "checks.json"
PROMPT_FILE = HERE / "judge-prompt.md"
FIXTURES = HERE / "fixtures"
CALIBRATION = [("good.txt", "PASS"), ("bad.txt", "FAIL")]
TIMEOUT = int(os.environ.get("JUDGE_TIMEOUT", "600"))


def child_env():
    env = dict(os.environ)
    env.pop("ANTHROPIC_API_KEY", None)
    return env


def load_checks():
    return json.loads(CHECKS_FILE.read_text())["checks"]


def build_prompt(transcript, checks):
    lines = []
    for c in checks:
        lines.append("- id: %s\n  question: %s\n  note: %s" % (c["id"], c["question"], c.get("guidance", "")))
    return (PROMPT_FILE.read_text()
            .replace("{{CHECKS}}", "\n".join(lines))
            .replace("{{TRANSCRIPT}}", transcript))


def pick_backend():
    forced = os.environ.get("JUDGE_BACKEND", "").strip().lower()
    if forced in ("codex", "claude"):
        return forced
    return "codex" if shutil.which("codex") else "claude"


def run_judge(prompt, backend):
    """Return the judge's raw text. Runs from an empty temp folder."""
    with tempfile.TemporaryDirectory(prefix="judge-") as tmp:
        if backend == "codex":
            outfile = os.path.join(tmp, "last.txt")
            effort = os.environ.get("JUDGE_CODEX_EFFORT", "medium")
            cmd = ["codex", "exec", "-s", "read-only", "--skip-git-repo-check", "--ephemeral",
                   "-C", tmp, "-c", 'model_reasoning_effort="%s"' % effort,
                   "-o", outfile, "-"]
            r = subprocess.run(cmd, input=prompt, capture_output=True, text=True,
                               timeout=TIMEOUT, env=child_env(), cwd=tmp)
            text = pathlib.Path(outfile).read_text() if os.path.exists(outfile) else ""
            if not text.strip():
                raise RuntimeError("codex returned nothing (exit %s): %s" % (r.returncode, r.stderr[-300:]))
            return text
        cmd = ["claude", "-p", "--tools", "", "--setting-sources", "", "--no-session-persistence",
               "--disable-slash-commands"]
        r = subprocess.run(cmd, input=prompt, capture_output=True, text=True,
                           timeout=TIMEOUT, env=child_env(), cwd=tmp)
        if not r.stdout.strip():
            raise RuntimeError("claude returned nothing (exit %s): %s" % (r.returncode, r.stderr[-300:]))
        return r.stdout


def parse_answers(raw):
    start, end = raw.find("{"), raw.rfind("}")
    if start < 0 or end < start:
        raise ValueError("no JSON object in judge output")
    data = json.loads(raw[start:end + 1])
    return data["answers"]


def norm(s):
    return " ".join(s.split())


def quote_in_transcript(evidence, transcript_norm):
    """True if every '...'-separated piece of the quote is in the transcript."""
    pieces = [norm(p).strip(" \"'`") for p in evidence.replace("…", "...").split("...")]
    pieces = [p for p in pieces if p]
    return bool(pieces) and all(p in transcript_norm for p in pieces)


def grade(transcript, answers, checks):
    """Pure function: answers + transcript -> (verdict, rows)."""
    tn = norm(transcript)
    by_id = {}
    for a in answers:
        by_id.setdefault(a.get("id"), a)
    rows, ok_all = [], True
    for c in checks:
        a = by_id.get(c["id"])
        if a is None:
            rows.append({"id": c["id"], "answer": "missing", "evidence": "", "status": "FAIL",
                         "reason": "judge gave no answer"})
            ok_all = False
            continue
        ans = str(a.get("answer", "")).strip().lower()
        ev = str(a.get("evidence", "")).strip()
        row = {"id": c["id"], "answer": ans, "evidence": ev, "status": "ok", "reason": ""}
        if ans not in ("yes", "no"):
            row.update(status="FAIL", reason="answer is not yes or no")
        elif ev.upper() == "NONE":
            if ans == c["pass_when"] and c["pass_when"] == "yes":
                row.update(status="FAIL", reason="a passing yes needs a quoted line, got NONE")
        elif not quote_in_transcript(ev, tn):
            row.update(status="FAIL", reason="quote not found in transcript")
        if row["status"] == "ok" and ans != c["pass_when"]:
            row.update(status="FAIL", reason="answered %s, passing answer is %s" % (ans, c["pass_when"]))
        if row["status"] != "ok":
            ok_all = False
        rows.append(row)
    return ("PASS" if ok_all else "FAIL"), rows


def judge_file(path, backend, show=True):
    transcript = pathlib.Path(path).read_text(errors="replace")
    checks = load_checks()
    raw = run_judge(build_prompt(transcript, checks), backend)
    verdict, rows = grade(transcript, parse_answers(raw), checks)
    if show:
        for r in rows:
            print("  [%s] %s: %s | %s%s" % (r["status"], r["id"], r["answer"], r["evidence"][:140],
                                           (" | " + r["reason"]) if r["reason"] else ""))
    return verdict, rows


def announce(backend):
    if backend == "codex":
        print("JUDGE: codex (different model family from the run)")
    else:
        print("JUDGE: claude, SAME-FAMILY as the run. Not an independent grader; "
              "treat the verdict as weaker evidence.")


def main():
    ap = argparse.ArgumentParser(description="Grade one install-test run from its transcript.")
    ap.add_argument("transcript", nargs="?")
    ap.add_argument("--calibrate", action="store_true",
                    help="run on the good and bad fixtures; exit 0 only if good=PASS and bad=FAIL")
    ap.add_argument("--json", help="write the full result to this file")
    ap.add_argument("--checks", help="checks file to use in place of checks.json "
                    "(for example checks-build-out.json)")
    args = ap.parse_args()
    if args.checks:
        global CHECKS_FILE
        CHECKS_FILE = pathlib.Path(args.checks).resolve()

    backend = pick_backend()
    announce(backend)

    if args.calibrate:
        good = True
        for name, expect in CALIBRATION:
            try:
                verdict, rows = judge_file(FIXTURES / name, backend, show=False)
            except Exception as e:  # a failed call is a failed calibration, said plainly
                print("%s: ERROR %s (expected %s)" % (name, e, expect))
                good = False
                continue
            hit = verdict == expect
            good = good and hit
            fails = ",".join(r["id"] for r in rows if r["status"] != "ok") or "none"
            print("%s: %s (expected %s) %s | failed checks: %s"
                  % (name, verdict, expect, "OK" if hit else "MISMATCH", fails))
        return 0 if good else 1

    if not args.transcript:
        ap.error("give a transcript file, or --calibrate")
    verdict, rows = judge_file(args.transcript, backend)
    print("VERDICT: %s" % verdict)
    if args.json:
        pathlib.Path(args.json).write_text(json.dumps(
            {"verdict": verdict, "backend": backend, "checks": rows}, indent=2))
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
