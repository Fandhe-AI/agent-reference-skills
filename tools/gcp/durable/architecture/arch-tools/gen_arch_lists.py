"""Usage: python3 -I gen_arch_lists.py <S> -> arch-lists.md（カテゴリ表と、カテゴリ別のページ一覧。各ページに行数・分割案のチャンク数・コード片の分類）。
入力: arch-scopes/、arch-tools/plans.tsv、arch-tools/codecat.tsv、arch-splits.tsv、arch-tools/codeblocks.tsv。
コード片の分類: F = fenced（npx skills だけのフェンスを除く）、I = インデントのコードのみ、N = npx skills のフェンスのみ、- = なし。"""
import os, sys
S = sys.argv[1]; T = S + "/arch-tools"
order = [l.strip()[1:-1] for l in open(T + "/categories.txt") if l.startswith("[")]
PL = {l.split("\t")[0]: l.rstrip("\n").split("\t")[1:] for l in open(T + "/plans.tsv") if not l.startswith("#")}
cc = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(T + "/codecat.tsv")}
sp = {l.split("\t")[1]: l.rstrip("\n").split("\t") for l in open(S + "/arch-splits.tsv") if not l.startswith("#")}
cb = {l.split("\t")[0]: l.rstrip("\n").split("\t") for l in open(T + "/codeblocks.tsv")}
def cls(p):
    r = cb[p]; f, i, x = int(r[2]) - int(r[5]), int(r[3]), int(r[5])
    return "F" if f else "I" if i else "N" if x else "-"
tab = ["| Category | Pages | Twin lines | 分割後のページ | コードのあるページ (F / I) | 案 A | 案 B | 案 C |", "|---|---|---|---|---|---|---|---|"]; body = []; T3 = [0, 0, 0, 0]
for c in order:
    fs = [os.path.basename(l.split("\t")[0].strip())[:-3].replace("__", "/") for l in open(f"{S}/arch-scopes/{c}.txt") if l.strip()]
    ls = [int(sp[p][2]) for p in fs]; ch = sum(int(sp[p][3]) for p in fs); r = cc[c]
    T3[0] += len(fs); T3[1] += sum(ls); T3[2] += ch; T3[3] += int(r[2]) + int(r[3])
    tab.append(f"| `{c}` | {len(fs)} | {sum(ls):,} | {ch} | {r[2]} / {r[3]} | " + " | ".join(PL[c]) + " |")
    body.append(f"#### `{c}` ({len(fs)} pages, {sum(ls):,} lines, 分割後 {ch})\n")
    for p in fs: body.append(f"- `{p}` ({sp[p][2]} 行・分割 {sp[p][3]}・コード {cls(p)}) https://docs.cloud.google.com/{p}")
    body.append("")
tab.append(f"| **Total** | **{T3[0]}** | **{T3[1]:,}** | **{T3[2]}** | **{T3[3]}** | | | |")
open(S + "/arch-lists.md", "w").write("\n".join(tab) + "\n\n### Pages per category\n\n" + "\n".join(body))
print(T3)
