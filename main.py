# Laptop low-battery alibi shipper -- one-bug entry for the One Percent Excuse bounty.
# Takes the single alibi line stored beside this script, checks the bounty gate,
# and drops a copy into the directory named by MAKEFUN_OUTPUT_DIR.

import json
import os
import pathlib
import sys

ALIBI_PATH = pathlib.Path(__file__).with_name("entry.txt")
CEILING = 200
COMPETITION = "u-pad1221-the-one-percent-excuse-81abf91a"


def load_alibi():
    raw = ALIBI_PATH.read_text(encoding="utf-8")
    return raw.strip()


def evaluate(text):
    problems = []
    n = len(text)
    if n < 1:
        problems.append("empty")
    if n > CEILING:
        problems.append("over cap")
    if not text.strip():
        problems.append("whitespace only")
    if "\n" in text or "\r" in text:
        problems.append("multiline")
    return {"slug": COMPETITION, "length": n, "cap": CEILING, "problems": problems}


def publish(text):
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text + "\n", encoding="utf-8", newline="\n")
    return str(target)


def main():
    line = load_alibi()
    report = evaluate(line)
    if report["problems"]:
        report["outcome"] = "rejected"
        print(json.dumps(report, ensure_ascii=False))
        return 1
    report["outcome"] = "accepted"
    report["published"] = publish(line)
    print(json.dumps(report, ensure_ascii=False))
    return 0


raise SystemExit(main())
