#!/usr/bin/env python3 -I
"""tier 1 / 3 ページの pin（Learn の git_commit_id）が公開ミラーで開けるかを標本で確かめる（decisions.md: 版の固定・照合は
公開ミラーの原本で行う）。raw.githubusercontent.com/MicrosoftDocs/<mirror>/<git_commit_id>/<source_path> に HEAD を送る。
Usage: python3 -I guide_mirror_check.py <raw_md_dir> <n_sample> <seed>
"""
import os, random, re, sys, time, urllib.request, urllib.error

d, n, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
files = []
for root, _, fs in os.walk(d):
    files += [os.path.join(root, f) for f in fs if f.endswith(".md")]
random.Random(seed).shuffle(files)
ok = bad = skip = 0
for f in files:
    if ok + bad >= n:
        break
    t = open(f, encoding="utf-8", errors="replace").read(6000)
    m = re.search(r"^original_content_git_url: https://github\.com/MicrosoftDocs/([^/]+)/", t, re.M)
    c = re.search(r"^git_commit_id: ([0-9a-f]{40})", t, re.M)
    s = re.search(r"^source_path: (\S+)", t, re.M)
    if not (m and c and s):
        skip += 1
        continue
    mir = re.sub(r"-pr$", "", m.group(1))
    url = f"https://raw.githubusercontent.com/MicrosoftDocs/{mir}/{c.group(1)}/{s.group(1)}"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, method="HEAD", headers={"User-Agent": "Mozilla/5.0 (docs-research)"}), timeout=30) as r:
            st = r.status
    except urllib.error.HTTPError as e:
        st = e.code
    print(f"{st}\t{mir}\t{c.group(1)[:12]}\t{s.group(1)}")
    ok += st == 200
    bad += st != 200
    time.sleep(1)
print(f"checked={ok + bad} ok={ok} not_ok={bad} skipped_no_meta={skip}")
