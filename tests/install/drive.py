#!/usr/bin/env python3
"""Install-test driver: a simulated first-time owner (claude -p) drives the real
product (a Claude Code session inside tmux).

Each turn: capture the product screen, ask the persona for the next action,
send it with tmux, wait for the screen to settle, log it. At the end the full
tmux scrollback is saved to <out>/transcript.txt. That file is what judge.py
grades.

Standard library only. Python 3.9 compatible.

Setup (once): start the product yourself in a tmux session, inside a disposable
copy of the repo, e.g.
    tmux new-session -d -s product -x 200 -y 50 -c "$WORKDIR" 'claude'
    tmux set-option -t product history-limit 50000

Usage:
    python3 drive.py --out runs/run1 --session product --max-turns 40
Environment (all optional, flags win):
    INSTALL_TEST_SESSION   tmux session name (default: product)
    INSTALL_TEST_OUT       output folder (default: ./install-test-out)
"""
import argparse
import datetime
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import time

HERE = pathlib.Path(__file__).resolve().parent

# Markers that mean the product is still generating. Active-only signals: the
# interrupt hint, the live "(12s ·" counter, braille spinner glyphs. The static
# "Brewed for 17s" done-bullet must not match (past false-positive bug).
BUSY = re.compile(r"esc to interrupt|\(\d+s\s*·|[⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏⣾⣽⣻⢿⡿⣟⣯⣷]")

KEYMAP = {"ENTER": "C-m", "DOWN": "Down", "UP": "Up", "TAB": "Tab",
          "ESCAPE": "Escape", "ESC": "Escape", "SPACE": "Space",
          "CTRL-C": "C-c", "CTRLC": "C-c"}


def child_env():
    """Environment for every claude call: no API key, so the run uses the
    subscription login and never bills per token."""
    env = dict(os.environ)
    env.pop("ANTHROPIC_API_KEY", None)
    return env


def capture(session, full=False):
    cmd = ["tmux", "capture-pane", "-t", session, "-p"]
    if full:
        cmd += ["-S", "-"]
    return subprocess.run(cmd, capture_output=True, text=True).stdout


def settle(session, max_wait=150):
    """Wait until the screen is stable and shows no work markers."""
    t0, prev, stable = time.time(), None, 0
    while time.time() - t0 < max_wait:
        cur = capture(session)
        if BUSY.search(cur):
            stable, prev = 0, cur
            time.sleep(2)
            continue
        if cur == prev:
            stable += 1
            if stable >= 2:
                return cur, True
        else:
            stable = 0
        prev = cur
        time.sleep(1.5)
    return capture(session), False


def ask_persona(persona, directive, screen, history, scratch):
    intent = ("YOUR CURRENT INTENT (what you're trying to get done right now): %s\n\n" % directive
              if directive else "")
    user = ("%sCURRENT SCREEN:\n---\n%s\n---\nRECENT HISTORY (what you just did):\n%s\n\n"
            "What is the single next thing you do? Respond with the action block only."
            % (intent, screen, history or "Nothing yet."))
    r = subprocess.run(["claude", "-p", "--append-system-prompt", persona, user],
                       cwd=scratch, capture_output=True, text=True, timeout=180,
                       env=child_env())
    return r.stdout.strip()


def parse(block):
    out = {"ACTION": "WAIT", "PAYLOAD": "", "CONFUSION": "NONE", "WHY": ""}
    for line in block.splitlines():
        for k in out:
            if line.strip().upper().startswith(k + ":"):
                out[k] = line.split(":", 1)[1].strip()
    words = out["ACTION"].upper().split()
    out["ACTION"] = words[0] if words else "WAIT"
    return out


def apply(session, action, payload):
    if action == "KEY":
        key = KEYMAP.get(payload.upper().replace(" ", ""), payload)
        subprocess.run(["tmux", "send-keys", "-t", session, key])
    elif action == "TYPE":
        # Clear stray input, type literally, pause, then Enter. Sending Enter
        # too fast after literal text intermittently leaves it unsent.
        subprocess.run(["tmux", "send-keys", "-t", session, "C-u"])
        time.sleep(0.5)
        subprocess.run(["tmux", "send-keys", "-t", session, "-l", payload])
        time.sleep(1.0)
        subprocess.run(["tmux", "send-keys", "-t", session, "C-m"])


def log(runlog, phase, turn, p):
    ts = datetime.datetime.now().strftime("%H:%M:%S")
    entry = ("\n**Turn %d** (%s, %s) `%s` `%s`\n- CONFUSION: %s\n- why: %s\n"
             % (turn, phase, ts, p["ACTION"], p["PAYLOAD"][:80], p["CONFUSION"], p["WHY"]))
    with open(runlog, "a") as f:
        f.write(entry)
    flag = "  CONFUSION" if p["CONFUSION"].upper() != "NONE" else ""
    print("TURN %d | %s | %s | %s |%s %s" % (turn, phase, p["ACTION"], p["PAYLOAD"][:60],
                                             flag, p["CONFUSION"][:90]), flush=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--session", default=os.environ.get("INSTALL_TEST_SESSION", "product"))
    ap.add_argument("--out", default=os.environ.get("INSTALL_TEST_OUT", "install-test-out"))
    ap.add_argument("--persona", default=str(HERE / "persona-system.md"))
    ap.add_argument("--directive", default=str(HERE / "directive.txt"))
    ap.add_argument("--phase", default="run")
    ap.add_argument("--max-turns", type=int, default=30)
    args = ap.parse_args()

    out = pathlib.Path(args.out).expanduser().resolve()
    out.mkdir(parents=True, exist_ok=True)
    persona = pathlib.Path(args.persona).read_text()
    dpath = pathlib.Path(args.directive)
    directive = dpath.read_text().strip() if dpath.exists() else ""
    runlog = out / "run-log.md"
    transcript = out / "transcript.txt"
    scratch = tempfile.mkdtemp(prefix="install-test-persona-")

    history = []
    try:
        screen, ok = settle(args.session)
        if not ok:
            print("NOTE: initial settle timeout", flush=True)
        for turn in range(1, args.max_turns + 1):
            p = parse(ask_persona(persona, directive, screen, "\n".join(history[-6:]), scratch))
            log(runlog, args.phase, turn, p)
            if p["ACTION"] == "DONE":
                print("PERSONA-DONE at turn %d" % turn, flush=True)
                break
            if p["ACTION"] == "WAIT":
                time.sleep(4)
                screen, _ = settle(args.session)
                history.append("T%d: WAITed" % turn)
                continue
            apply(args.session, p["ACTION"], p["PAYLOAD"])
            history.append("T%d: %s '%s' (confusion: %s)"
                           % (turn, p["ACTION"], p["PAYLOAD"][:50], p["CONFUSION"][:50]))
            screen, ok = settle(args.session)
            if not ok:
                print("SETTLE-TIMEOUT after turn %d" % turn, flush=True)
        else:
            print("MAX-TURNS %d reached" % args.max_turns, flush=True)
    finally:
        transcript.write_text(capture(args.session, full=True))
        print("TRANSCRIPT %s" % transcript, flush=True)


if __name__ == "__main__":
    sys.exit(main())
