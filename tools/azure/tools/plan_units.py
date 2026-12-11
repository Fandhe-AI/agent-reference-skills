#!/usr/bin/env python3
"""Azure 機械生成ページ（out/gen1）を PR 単位に分ける案（2026-12-02、brief-gen.md Task 8。AWS の plan_units.py を複製して
Azure 用に変えたもの: 出力名を <skill>-m<n>.txt（m = machine。手書きガイドの unit は別エージェントが <skill>-<n> で作り、
スキルの PR 列は「ガイド → 機械生成」の順。layout.md §6）にし、LICENSE.md は機械生成の最初の unit に数える（ガイドの unit が
先に入れる場合は、その unit から外す）。repo との同一判定は使わない（Azure は main に何も無い）。以下は AWS 版の説明。

使い方: python3 -I plan_units.py <gen root（$A/out/gen14）> <repo skills dir（読むだけ）> <out dir（$A/out/units）> <skill> ...
規則:
- 上限は aws-skills.md の改訂（0-11）の「約 4.5k 行かつ 340KB」。各 PR に部分版 SKILL.md（試行 PR の実測 82〜88 行・
  7.2〜7.9KB）が入るので、その分として 150 行・12,000 バイトを先に引いて詰める（RESERVE_*）。
- 数えるのは、その PR で増える行: 新しいページの全行と、部分版 README（references/api/README.md・references/api/<model>/README.md・
  references/iam-actions/README.md・索引の README）に足す行（その PR のページを指す行。表の見出しは最初の PR）。
  LICENSE.md は各スキルの最初の PR に入れる。
- リンクの閉包: 各 PR の時点でページ内の相対リンクがすべて解決するよう、リンク先を先に置く（互いに指し合うページ
  ＝強連結成分は同じ PR）。各 operations ページは同じモデルの shapes を全部指すので、shapes が先に入る。
- 既に main にあるページ（試行 PR 1 の aws-iam / sts。<repo skills dir> と内容が同じもの）は数えない。内容が違う README は
  最初の PR で差し替える（行数は新しい README の全行で数える）。
- 1 つの強連結成分だけで上限を超えるものは単独の PR にして OVER と出す。
- --assume-done <name-only list> ...: 開いている試行 PR（#1486 / #1487 / #1488）のファイルは、その PR を gen14 で更新して
  マージする前提で、ここでは数えない（README は数える）。
出力: <out>/<skill>-<n>.txt（その PR のファイル一覧。skills/ からのパス）と標準出力の表（スキル、part n/m、ファイル数、行、バイト、
機械生成 / 手書きの別）。手書きのガイドページは生成物に無いので、この表には出ない（スキルごとに「手書き 0（未作成）」と出す）。"""
import sys, os, re, collections, heapq

LIM_LINES, LIM_BYTES = 4500, 340000   # 340KB は GCP の pr_plan.py（MAXB = 340000）と同じ数え方
RESERVE_LINES, RESERVE_BYTES = 150, 12000
README_NAMES = ('README.md',)


def links(path):
    t = open(path, encoding='utf-8').read()
    t = re.sub(r'```.*?```', '', t, flags=re.S)
    t = re.sub(r'`[^`\n]*`', '', t)
    out = set()
    for l in re.findall(r'\]\(([^)#\s]+)', t):
        if l.startswith(('http://', 'https://', 'mailto:')):
            continue
        out.add(os.path.normpath(os.path.join(os.path.dirname(path), l)))
    return out


def scc(nodes, edges):
    """Tarjan（反復）。返すのは成分のリスト（各成分はノードのリスト）。"""
    index, low, on, st, res, idx = {}, {}, set(), [], [], [0]
    for v0 in nodes:
        if v0 in index:
            continue
        work = [(v0, iter(sorted(edges.get(v0, ()))))]
        index[v0] = low[v0] = idx[0]; idx[0] += 1; st.append(v0); on.add(v0)
        while work:
            v, it = work[-1]
            w = next(it, None)
            if w is not None:
                if w not in index:
                    index[w] = low[w] = idx[0]; idx[0] += 1; st.append(w); on.add(w)
                    work.append((w, iter(sorted(edges.get(w, ())))))
                elif w in on:
                    low[v] = min(low[v], index[w])
                continue
            work.pop()
            if work:
                low[work[-1][0]] = min(low[work[-1][0]], low[v])
            if low[v] == index[v]:
                comp = []
                while True:
                    x = st.pop(); on.discard(x); comp.append(x)
                    if x == v:
                        break
                res.append(sorted(comp))
    return res


def size(p):
    b = open(p, 'rb').read()
    return b.count(b'\n') + (0 if b.endswith(b'\n') or not b else 1), len(b)


def main():
    cut = sys.argv.index('--assume-done') if '--assume-done' in sys.argv else len(sys.argv)
    gen, repo, out = sys.argv[1:4]
    skills = sys.argv[4:cut]
    assumed = set()
    for lst in sys.argv[cut + 1:]:
        for l in open(lst, encoding='utf-8'):
            if l.startswith('skills/') and not l.strip().endswith(('README.md', 'SKILL.md')):
                assumed.add(os.path.normpath(os.path.join(gen, l.strip()[len('skills/'):])))
    os.makedirs(out, exist_ok=True)
    tot = collections.Counter()
    print('skill\tpart\tfiles\tlines\tbytes\tkind\tlist')
    for sk in skills:
        root = os.path.join(gen, sk)
        if not os.path.isdir(root):
            print(f'{sk}\t-\t0\t0\t0\tmachine-generated 0 / hand-written 0 (not written yet)\t-')
            continue
        allf = sorted(os.path.join(d, f) for d, _, fs in os.walk(root) for f in fs if f.endswith('.md'))
        pages = [p for p in allf if os.path.basename(p) not in README_NAMES and os.path.basename(p) != 'LICENSE.md']
        readmes = [p for p in allf if os.path.basename(p) in README_NAMES]
        lic = os.path.join(root, 'LICENSE.md')
        # main に同じ内容で既にあるページは除く
        done = set()
        for p in pages + [lic]:
            q = os.path.join(repo, sk, os.path.relpath(p, root))
            if os.path.exists(q) and open(q, 'rb').read() == open(p, 'rb').read():
                done.add(p)
            elif os.path.normpath(p) in assumed:
                done.add(p)
        todo = [p for p in pages if p not in done]
        ps = set(todo)
        edges = {p: {q for q in links(p) if q in ps and q != p} for p in todo}
        comps = scc(todo, edges)
        cid = {p: i for i, c in enumerate(comps) for p in c}
        dag = collections.defaultdict(set)
        indeg = collections.Counter()
        for p, qs in edges.items():
            for q in qs:
                a, b = cid[q], cid[p]          # q（リンク先）を先に
                if a != b and b not in dag[a]:
                    dag[a].add(b); indeg[b] += 1
        heap = [(comps[i][0], i) for i in range(len(comps)) if indeg[i] == 0]
        heapq.heapify(heap)
        order = []
        while heap:
            _, i = heapq.heappop(heap)
            order.append(i)
            for j in sorted(dag[i]):
                indeg[j] -= 1
                if indeg[j] == 0:
                    heapq.heappush(heap, (comps[j][0], j))
        assert len(order) == len(comps), 'cycle in the condensation'

        # README の行を「指しているファイル → 行」の表にしておく（azurerm のように 1 README に 1,000 行以上あるときの二乗の照合を避ける）
        rowmap, heads = {}, {}
        for rd in readmes:
            rows_ = open(rd, encoding='utf-8').read().split('\n')
            heads[rd] = rows_[:4]
            m_ = {}
            for r in rows_:
                mm = re.search(r'\]\((?:\./)?([^)#\s]+)', r) if r.startswith('| ') else None
                if mm:
                    m_.setdefault(os.path.normpath(os.path.join(os.path.dirname(rd), mm.group(1))), []).append(r)
            rowmap[rd] = m_
        by_dir = collections.defaultdict(list)
        for rd in readmes:
            by_dir[os.path.dirname(rd)].append(rd)

        def readme_rows(files, seen_dirs):
            """この PR で README に足す行（その PR のページを指す行）と、初めて触る README の見出し行。"""
            ln = by = 0
            for rd in {r for f in files for r in by_dir.get(os.path.dirname(f), [])}:
                add = [r for f in files for r in rowmap[rd].get(os.path.normpath(f), [])]
                if add and rd not in seen_dirs:
                    seen_dirs.add(rd)
                    add = heads[rd] + add          # H1・空行・表の見出し 2 行
                ln += len(add); by += sum(len(r.encode()) + 1 for r in add)
            return ln, by

        units, cur, cl, cb = [], [], 0, 0
        seen = set()
        first = lic not in done
        cap_l, cap_b = LIM_LINES - RESERVE_LINES, LIM_BYTES - RESERVE_BYTES
        if first:
            l_, b_ = size(lic); cur, cl, cb = [lic], l_, b_
        for i in order:
            comp = comps[i]
            cl_ = sum(size(p)[0] for p in comp); cb_ = sum(size(p)[1] for p in comp)
            trial_seen = set(seen)
            rl, rb = readme_rows([p for p in cur if p != lic] + comp, trial_seen)
            if cur and [p for p in cur if p != lic] and (cl + cl_ + rl > cap_l or cb + cb_ + rb > cap_b):
                units.append(cur); _ = readme_rows([p for p in cur if p != lic], seen)
                cur, cl, cb = [], 0, 0
            cur += comp; cl += cl_; cb += cb_
        if cur:
            units.append(cur)
        seen = set()
        for n, u in enumerate(units, 1):
            pg = [p for p in u if p != lic]
            rl, rb = readme_rows(pg, seen)
            touched = [rd for rd in readmes if any(os.path.dirname(rd) == os.path.dirname(p) or
                                                   os.path.dirname(rd) == os.path.dirname(os.path.dirname(p)) for p in pg)]
            L = sum(size(p)[0] for p in u) + rl
            B = sum(size(p)[1] for p in u) + rb
            over = ' OVER' if (L > LIM_LINES - RESERVE_LINES or B > LIM_BYTES - RESERVE_BYTES) else ''
            fn = os.path.join(out, f'{sk}-m{n}.txt')
            with open(fn, 'w', encoding='utf-8') as w:
                for p in u + sorted(set(touched)):
                    w.write('skills/' + os.path.relpath(p, gen) + '\n')
                w.write('skills/' + sk + '/SKILL.md\n')
            tot['units'] += 1; tot['lines'] += L; tot['bytes'] += B; tot['files'] += len(u)
            print(f'{sk}\tm{n}/{len(units)}\t{len(u)}\t{L}\t{B}\tmachine-generated{over}\t{fn}')
        print(f'{sk}\tskipped (identical on main, or in an open trial PR)\t{len(done)}\t-\t-\t-\t-')
    print('TOTAL', dict(tot), f'(limits per PR {LIM_LINES} lines / {LIM_BYTES} B, reserved for the partial SKILL.md '
          f'{RESERVE_LINES} lines / {RESERVE_BYTES} B)')


if __name__ == '__main__':
    main()
