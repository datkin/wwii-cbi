"""Which extraction files the builders read, and supersession.

Inputs: units/landed_batches.txt (ids under extract/runs/sonnet-v0.3-full/) and units/landed_supp.txt (globs relative to
extract/runs/, e.g. supp-jm54/*.jsonl). A supplementary record whose note says "supersedes <batch>:<line>" replaces line <line>
(1-based) of that batch; to avoid double counting, `materialise` writes a copy of each affected batch under units/_runs/ with
those lines blanked (line numbers kept) and returns the copies in place of the originals. Originals in extract/ are never touched.
"""
import glob
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RUNS = os.path.join(ROOT, "extract", "runs")
SHADOW = os.path.join(HERE, "_runs")


def _list(fn):
    return [l.split("#")[0].strip() for l in open(os.path.join(HERE, fn))] if os.path.exists(os.path.join(HERE, fn)) else []


def landed():
    files = [os.path.join(RUNS, "sonnet-v0.3-full", i + ".jsonl") for i in _list("landed_batches.txt") if i]
    for g in _list("landed_supp.txt"):
        if g:
            files += sorted(glob.glob(os.path.join(RUNS, g)))
    return files


def materialise(files):
    sup = {}
    for f in files:
        if "supp" not in os.path.basename(os.path.dirname(f)):
            continue
        for ln in open(f):
            if ln.strip():
                try:
                    note = json.loads(ln).get("note") or ""
                except ValueError:
                    continue
                for b, n in re.findall(r"supersedes (\w+):(\d+)", note):
                    sup.setdefault(b, set()).add(int(n))
    out = []
    for f in files:
        b = os.path.basename(f)[:-6]
        if b in sup and "supp" not in os.path.basename(os.path.dirname(f)):
            os.makedirs(SHADOW, exist_ok=True)
            dst = os.path.join(SHADOW, b + ".jsonl")
            with open(f) as fi, open(dst, "w") as fo:
                for i, ln in enumerate(fi, 1):
                    fo.write("\n" if i in sup[b] else ln)
            out.append(dst)
        else:
            out.append(f)
    return out, {b: len(v) for b, v in sup.items()}
