"""Rebuild the whole units layer for the batches listed in units/landed_batches.txt.

usage: python3 units/rebuild.py [--close-round]    (run from the repo root; --close-round after the last rebuild of a round)
Order: build_units -> build_aliases -> build_commanders -> build_timeline -> build_strength -> build_landings -> report
Only batches named in landed_batches.txt are read (a batch still being written is ignored until the coordinator reports it landed).
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RUNS = os.path.join(ROOT, "extract", "runs", "sonnet-v0.3-full")


def landed():
    ids = [l.split("#")[0].strip() for l in open(os.path.join(HERE, "landed_batches.txt"))]
    return [os.path.join(RUNS, i + ".jsonl") for i in ids if i]


def main():
    files = landed()
    missing = [f for f in files if not os.path.exists(f)]
    if missing:
        sys.exit("missing batch files: " + ", ".join(missing))
    py = sys.executable
    steps = [[py, "units/build_units.py"], [py, "units/build_aliases.py", *files, "--out", "units/aliases.csv"]]
    for extra in ("build_commanders.py", "build_timeline.py", "build_strength.py", "build_landings.py", "report.py"):
        if os.path.exists(os.path.join(HERE, extra)):
            steps.append([py, "units/" + extra, *files] + (["--close-round"] if extra == "report.py" and "--close-round" in sys.argv else []))
    for s in steps:
        print("==", " ".join(os.path.basename(x) if i else "python3" for i, x in enumerate(s))[:100])
        r = subprocess.run(s, cwd=ROOT)
        if r.returncode:
            sys.exit(r.returncode)


if __name__ == "__main__":
    main()
