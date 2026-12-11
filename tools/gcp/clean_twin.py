#!/usr/bin/env python3
"""Usage: python -I clean_twin.py <in.md.txt> <out.md>
docs.cloud.google.com twin の `.md.txt` を URL から外し、HTML 混入(404 本文)を検出して exit 2。"""
import re, sys
src = open(sys.argv[1], encoding="utf-8").read()
if src.lstrip().lower().startswith("<!doctype html"):
    sys.exit(2)
out = re.sub(r"\.md\.txt(?=[#)\s\"'>]|$)", "", src)
open(sys.argv[2], "w", encoding="utf-8").write(out)
