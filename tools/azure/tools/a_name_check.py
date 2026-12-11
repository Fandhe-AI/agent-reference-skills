#!/usr/bin/env python3 -I
"""計画中の azure-* スキル名と、公式 Agent Skills（microsoft/azure-skills・microsoft/skills）の name、
Codex / OpenCode の組み込みスキル ID、本リポジトリ既存スキルの name を機械的に突き合わせる（Azure Phase 0 part A, item 7）。

公式側は SKILL.md のフロントマター `name:`（無ければディレクトリ名）を使う（ディレクトリ名と name が違う例があるため両方を見る）。
衝突の判定は完全一致。加えて「計画名が公式名の前方一致 / 公式名が計画名の前方一致」も near として出す（紛らわしさの参考）。

Usage: python3 -I a_name_check.py <fetch_log.tsv> <planned_names.txt> <builtin_ids.txt> <repo_skills_dir> <out.tsv>
  fetch_log.tsv: a_fetch.py のログ（raw.githubusercontent.com の SKILL.md、saved_path は絶対 or カレント相対）
  builtin_ids.txt: 1 行 1 ID（`tool<TAB>id`）
out: planned, verdict(collision/near/ok), with
"""
import os
import re
import sys


def fm_name(path):
    t = open(path, encoding="utf-8", errors="replace").read(4000)
    m = re.search(r"^name:\s*['\"]?([^'\"\n]+?)['\"]?\s*$", t, re.M)
    return m.group(1).strip() if m else ""


def main():
    log, planned_p, builtin_p, repo_dir, out = sys.argv[1:6]
    official = {}  # name -> source
    base = os.path.dirname(os.path.abspath(log))
    for ln in open(log, encoding="utf-8"):
        p = ln.rstrip("\n").split("\t")
        if len(p) < 8 or p[2] != "200":
            continue
        url, path = p[0], p[7] if os.path.isabs(p[7]) else os.path.join(base, p[7])
        m = re.match(r"https://raw\.githubusercontent\.com/([^/]+/[^/]+)/[0-9a-f]+/(.*)/SKILL\.md$", url)
        repo, d = (m.group(1), m.group(2)) if m else ("?", "?")
        nm = fm_name(path)
        for key in {nm, d.rsplit("/", 1)[-1]}:
            if key:
                official.setdefault(key, set()).add(f"{repo}:{d}")
    builtin = {}
    for ln in open(builtin_p, encoding="utf-8"):
        if ln.strip() and not ln.startswith("#"):
            tool, i = ln.rstrip("\n").split("\t")
            builtin.setdefault(i, set()).add("builtin:" + tool)
    repo = {}
    for d in sorted(os.listdir(repo_dir)):
        sp = os.path.join(repo_dir, d, "SKILL.md")
        if os.path.exists(sp):
            repo.setdefault(fm_name(sp) or d, set()).add("this-repo:skills/" + d)
    planned = [x.strip() for x in open(planned_p, encoding="utf-8") if x.strip() and not x.startswith("#")]
    allnames = {}
    for src in (official, builtin, repo):
        for k, v in src.items():
            allnames.setdefault(k, set()).update(v)
    nc = nn = 0
    with open(out, "w", encoding="utf-8") as f:
        f.write("planned\tverdict\twith\n")
        for p in planned:
            if p in allnames:
                f.write(f"{p}\tcollision\t{';'.join(sorted(allnames[p]))}\n")
                nc += 1
                continue
            near = sorted(k for k in allnames if k != p and len(k) >= 6 and (p.startswith(k + "-") or k.startswith(p + "-")))
            if near:
                f.write(f"{p}\tnear\t{';'.join(near)}\n")
                nn += 1
            else:
                f.write(f"{p}\tok\t\n")
    print(f"official_names={len(official)} builtin_ids={len(builtin)} repo_skills={len(repo)} planned={len(planned)} "
          f"collisions={nc} near={nn}")


if __name__ == "__main__":
    main()
