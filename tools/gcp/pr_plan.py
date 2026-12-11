#!/usr/bin/env python3
"""生成物を 1 PR あたり ~MAX 行に詰める。使い方: pr_plan.py <gen_root> <skill> [--max 4500] > plan.json
単位: references/<cat>/<name>/ ディレクトリ（iam は 1 単位）。大きい単位はファイル単位で分割し、README はその単位の最後のチャンクへ。
カテゴリ直下の README（gcloud/README.md 等）は最後の PR。"""
import sys, os, json
root, skill = sys.argv[1], sys.argv[2]
MAX = int(sys.argv[sys.argv.index('--max')+1]) if '--max' in sys.argv else 4500
# Cursor Bugbot の差分サイズ上限（~380KB）に収めるため、行数とバイト数の重い方で詰める
MAXB = int(sys.argv[sys.argv.index('--max-bytes')+1]) if '--max-bytes' in sys.argv else 340000
base = os.path.join(root, skill)
def lines(p): return sum(1 for _ in open(p, encoding='utf-8'))
def wt(p): return max(lines(p) / MAX, os.path.getsize(p) / MAXB)  # 1.0 = 1 PR の上限
units = []; tops = []
refs = os.path.join(base, 'references')
for cat in sorted(os.listdir(refs)):
    cp = os.path.join(refs, cat)
    # iam と、サブディレクトリを持たない平坦なカテゴリ（gcp-bigquery の SQL 変換群）はカテゴリ全体を 1 単位にする
    if cat == 'iam' or not any(os.path.isdir(os.path.join(cp, x)) for x in os.listdir(cp)):
        fs = sorted(os.path.join(cp, f) for f in os.listdir(cp)); units.append((cat, fs)); continue
    for n in sorted(os.listdir(cp)):
        p = os.path.join(cp, n)
        if os.path.isdir(p): units.append((f'{cat}/{n}', sorted(os.path.join(p, f) for f in os.listdir(p))))
        elif n == 'README.md': tops.append(p)
# 他のカテゴリ（guides 等）は対象外（本スクリプトは機械生成のみ）
import re


def atoms(body):
    """body のファイルを、分割 PR の最小単位にまとめる。rest-schemas の `<api>-1.md` / `-2.md` / ... は schema 数で機械的に区切るため、
    1 つでも再生成すると境界が動き、README の範囲表記もずれる。別の PR に分かれると、先に載る PR が旧境界の part と新境界の part を
    混在させる（#2185: integrations-1 / 2 が #2181 に、3 と README が #2185 に分かれ、5/5 のレビューで境界を元に戻す修正が要った）。
    1 つの系列の合計が 1 PR に収まる（上の条件）ときは、その系列を分けない。収まらない系列は従来どおり分かれるため、先に載る PR で旧境界と新境界が混在する（運用で順に載せる）。"""
    series, order = {}, []
    for f in body:
        m = re.fullmatch(r'(.+)-\d+\.md', os.path.basename(f))
        k = (os.path.dirname(f), m.group(1)) if m and '/rest-schemas/' in f.replace(os.sep, '/') else (f,)
        if k not in series:
            series[k] = []; order.append(k)
        series[k].append(f)
    out = []
    for k in order:
        fs = series[k]
        # バイト数は Bugbot の上限（MAXB）に収め、行数は ~MAX の 1.15 倍まで許す（integrations は 5015 行・314KB で 1 本にできる）
        if len(fs) > 1 and sum(os.path.getsize(f) for f in fs) <= MAXB and sum(lines(f) for f in fs) <= MAX * 1.15:
            out.append(fs)
        else:
            out += [[f] for f in fs]
    return out


chunks = []
cur, n = [], 0
def flush():
    global cur, n
    if cur: chunks.append(cur); cur, n = [], 0
PACK = '--pack' in sys.argv  # 単位の境界で区切らず、ファイル単位で詰める（README は単位の最後のページと同じ PR）
for name, fs in (units if PACK else []):
    body = [f for f in fs if os.path.basename(f) != 'README.md']; rd = [f for f in fs if os.path.basename(f) == 'README.md']
    for at in atoms(body):
        l = sum(wt(f) for f in at)
        if cur and n + l > 1: flush()
        cur += at; n += l
    cur += rd; n += sum(wt(f) for f in rd)
for name, fs in ([] if PACK else units):
    sz = sum(wt(f) for f in fs)
    if sz > 1:
        flush()
        body = [f for f in fs if os.path.basename(f) != 'README.md']; rd = [f for f in fs if os.path.basename(f) == 'README.md']
        part, pn = [], 0
        for at in atoms(body):
            l = sum(wt(f) for f in at)
            if part and pn + l > 1: chunks.append(part); part, pn = [], 0
            part += at; pn += l
        part += rd; chunks.append(part)
    else:
        if cur and n + sz > 1: flush()
        cur += fs; n += sz
flush()
if tops:
    if chunks and sum(wt(f) for f in chunks[-1]) + sum(wt(f) for f in tops) <= 1.1: chunks[-1] += tops
    else: chunks.append(tops)
out = [{'idx': i+1, 'lines': sum(lines(f) for f in c), 'bytes': sum(os.path.getsize(f) for f in c), 'files': [os.path.relpath(f, base) for f in c]} for i, c in enumerate(chunks)]
json.dump(out, sys.stdout, ensure_ascii=False)
print(f'{len(out)} PRs, lines: {[o["lines"] for o in out]} KB: {[o["bytes"]//1024 for o in out]}', file=sys.stderr)
