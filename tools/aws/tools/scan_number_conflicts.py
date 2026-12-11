#!/usr/bin/env python3
"""operation の説明と、その出力（と入力）のメンバーの説明で、同じ言い回しの数値が食い違う候補を全モデルで探す（2026-12-02、#1487 round 4。
ListJobs「ended within the last 90 days」と ListJobsResult.Jobs「30 days」の型）。候補を出すだけで、正誤は付けない。

使い方: python3 -I scan_number_conflicts.py <api-models-aws dir> [--show N] [--tsv <out>]
語句: (within the last | in the last | for the last | past | up to | a maximum of | maximum of | at most | no more than |
retained for | retention period of | kept for | stored for | expires after | after | older than) + 数 + 単位（seconds / minutes / hours /
days / weeks / months / years / items / results / records / characters / bytes / KB / MB / GB / TB / entries / tags）。
同じ (語句, 単位) で、operation の説明の数とメンバーの説明の数が違えば候補（メンバーの説明に同じ (語句, 単位, 数) があれば除く）。"""
import sys, os, re, json, glob, collections

CTX = r'(within the last|in the last|for the last|past|up to|a maximum of|maximum of|at most|no more than|retained for|' \
      r'retention period of|kept for|stored for|expires after|older than)'
UNIT = r'(seconds?|minutes?|hours?|days?|weeks?|months?|years?|items?|results?|records?|characters?|bytes?|KB|MB|GB|TB|' \
       r'entries|entry|tags?)'
RX = re.compile(CTX + r'\s+(\d[\d,]*)\s+' + UNIT + r'\b', re.I)


def plain(d):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', d or ''))


def facts(text):
    out = set()
    for c, n, u in RX.findall(text):
        u = u.lower()
        u = u if u in ('kb', 'mb', 'gb', 'tb', 'entries') else u.rstrip('s')
        out.add((c.lower(), u, n.replace(',', '')))
    return out


def ctx(text, fact):
    c, u, n = fact
    num = r',?'.join(re.escape(ch) for ch in n)   # 129,600 のような桁区切りも許す
    m = re.search(re.escape(c) + r'\s+' + num + r'\s+' + re.escape(u[:2]), text, re.I)
    return text[max(0, m.start() - 60):m.end() + 40].strip() if m else ''


def main():
    root = sys.argv[1]
    show = int(sys.argv[sys.argv.index('--show') + 1]) if '--show' in sys.argv else 25
    cands = []
    for f in sorted(glob.glob(os.path.join(root, 'models', '*', 'service', '*', '*.json'))):
        mid = f.split(os.sep)[-4]
        sh = json.load(open(f, encoding='utf-8'))['shapes']
        for oid, op in sh.items():
            if op['type'] != 'operation':
                continue
            od = plain(op.get('traits', {}).get('smithy.api#documentation', ''))
            of = facts(od)
            if not of:
                continue
            for side in ('output', 'input'):
                t = op.get(side, {}).get('target')
                for mn, m in (sh.get(t, {}).get('members') or {}).items():
                    md = plain(m.get('traits', {}).get('smithy.api#documentation', ''))
                    mf = facts(md)
                    for a in of:
                        for b in mf:
                            if a[:2] == b[:2] and a[2] != b[2] and b not in of and a not in mf:
                                cands.append((mid, oid.split('#')[1], side, mn, a, b, ctx(od, a), ctx(md, b)))
    if '--loose' in sys.argv:
        # 語句を問わず、時間の単位（seconds〜years）が同じで数の集合が重ならない (operation, 出力メンバー) の組。ノイズを含む
        LR = re.compile(r'(\d[\d,]*)[\s-]+(seconds?|minutes?|hours?|days?|weeks?|months?|years?)\b', re.I)
        loose = []
        for f in sorted(glob.glob(os.path.join(root, 'models', '*', 'service', '*', '*.json'))):
            mid = f.split(os.sep)[-4]
            sh = json.load(open(f, encoding='utf-8'))['shapes']
            for oid, op in sh.items():
                if op['type'] != 'operation':
                    continue
                od = plain(op.get('traits', {}).get('smithy.api#documentation', ''))
                on = collections.defaultdict(set)
                for n, u in LR.findall(od):
                    on[u.lower().rstrip('s')].add(n.replace(',', ''))
                t = op.get('output', {}).get('target')
                for mn, m in (sh.get(t, {}).get('members') or {}).items():
                    md = plain(m.get('traits', {}).get('smithy.api#documentation', ''))
                    for n, u in LR.findall(md):
                        u = u.lower().rstrip('s'); n = n.replace(',', '')
                        if on.get(u) and n not in on[u]:
                            loose.append((mid, oid.split('#')[1], mn, u, sorted(on[u]), n))
        print('loose (any wording, time units, output members)', len(loose), dict(collections.Counter(x[0] for x in loose).most_common(15)))
        for x in loose[:show]:
            print(f'  LOOSE {x[0]} {x[1]} `{x[2]}`: op {x[4]} {x[3]}(s) | member {x[5]} {x[3]}(s)')
    by_model = collections.Counter(c[0] for c in cands)
    by_kind = collections.Counter(f'{c[4][0]} N {c[4][1]}' for c in cands)
    print('candidates', len(cands), '| output', sum(1 for c in cands if c[2] == 'output'), '| input',
          sum(1 for c in cands if c[2] == 'input'))
    print('by model', dict(by_model.most_common()))
    print('by phrase', dict(by_kind.most_common()))
    for c in cands[:show]:
        print(f'  CAND {c[0]} {c[1]} ({c[2]} member `{c[3]}`): op "{c[6]}" | member "{c[7]}"')
    if '--tsv' in sys.argv:
        with open(sys.argv[sys.argv.index('--tsv') + 1], 'w', encoding='utf-8') as w:
            w.write('model\toperation\tside\tmember\top_phrase\tmember_phrase\top_context\tmember_context\n')
            for c in cands:
                w.write('\t'.join([c[0], c[1], c[2], c[3], ' '.join(c[4]), ' '.join(c[5]), c[6], c[7]]) + '\n')


if __name__ == '__main__':
    main()
