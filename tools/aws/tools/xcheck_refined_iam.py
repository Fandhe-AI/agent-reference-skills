"""refined.tsv / added.tsv の行について、iam-actions の表のセルと API ページの IAM actions 行を照合する（読み取りのみ）。
使い方: python3 -I xcheck_refined_iam.py <gen dir> [--self-test]
--self-test: added.tsv の 1 行目の表のセルから足した action を外した場合に NG になることを確かめる。"""
import sys, csv, glob, re, os, collections
G = sys.argv[1]
SELFTEST = '--self-test' in sys.argv
rows = list(csv.DictReader(open(G.rstrip('/') + '.refined.tsv'), delimiter='\t'))
arows = [r for r in csv.DictReader(open(G.rstrip('/') + '.added.tsv'), delimiter='\t') if r['sdk_client'] != '!']
items = collections.defaultdict(dict)
for r in rows:
    items[(r['prefix'], r['operation'], r['sdk_client'])][r['model']] = r
def api_actions(model, op):
    for f in sorted(glob.glob(f'{G}/*/references/api/{model}/operations-*.md')):
        t = open(f).read().split('\n')
        for i, l in enumerate(t):
            if l.strip() in (f'### {op}', f'### `{op}`'):
                for l2 in t[i + 1:]:
                    if l2.startswith('### '):
                        break
                    if l2.startswith('- IAM actions:'):
                        v = l2.split(':', 1)[1].strip()
                        return [] if v.startswith('not listed') else re.findall(r'`([^`]+)`', v)
                return 'NO-IAM-LINE'
    return 'NO-OP'
def page_rows(prefix):
    out = collections.defaultdict(list)
    for f in glob.glob(f'{G}/*/references/iam-actions/{prefix}.md') + glob.glob(f'{G}/*/references/iam-actions/{prefix}-[0-9]*.md'):
        for l in open(f):
            m = re.match(r'\| `([^`]+)` \| (.*?) \| (.*) \|$', l.rstrip('\n'))
            if m and not l.startswith('| `' + prefix + ':'):
                sdk = ','.join(re.findall(r'`([^`]+)`', m.group(2))) or '-'
                out[(m.group(1), sdk)].append(m.group(3))
    return out
ok = ng = multi = 0
cache = {}
for (p, op, sdk), per in sorted(items.items()):
    ms = next(iter(per.values()))['item_models'].split(',')
    pr = cache.setdefault(p, page_rows(p))
    cells = pr.get((op, sdk), [])
    if not cells:
        print('NO-ROW', p, op, sdk); ng += 1; continue
    if len(ms) != 1:
        multi += 1
        bad = [c for c in cells if not c.endswith('(differs by API; see Notes)')]
        if bad: print('MULTI-UNMARKED', p, op, sdk, bad); ng += 1
        continue
    exp = api_actions(ms[0], op)
    for c in cells:
        got = [] if c == 'not listed' else re.findall(r'`([^`]+)`', c)
        if isinstance(exp, str) or got != exp:
            print('NG', p, op, sdk, ms[0], 'page', got, 'api', exp); ng += 1
        else:
            ok += 1
print('single-model rows ok', ok, 'multi rows', multi, 'ng', ng)
aitems = collections.defaultdict(dict)
for r in arows:
    aitems[(r['prefix'], r['operation'], r['sdk_client'])][r['model']] = r
def check_added(mutate=None):
    ok_ = ng_ = multi_ = 0
    for key, per in sorted(aitems.items()):
        p, op, sdk = key
        ms = next(iter(per.values()))['item_models'].split(',')
        cells = cache.setdefault(p, page_rows(p)).get((op, sdk), [])
        if mutate and key == mutate[0]:
            cells = [mutate[1](c) for c in cells]
        if not cells:
            print('ADDED NO-ROW', p, op, sdk); ng_ += 1; continue
        exp = {m: api_actions(m, op) for m in ms}
        vals = {tuple(v) if isinstance(v, list) else v for v in exp.values()}
        for c in cells:
            if len(vals) != 1:
                multi_ += 1
                if not c.endswith('(differs by API; see Notes)'):
                    print('ADDED MULTI-UNMARKED', p, op, sdk, c); ng_ += 1
                continue
            e = next(iter(vals))
            got = tuple([] if c == 'not listed' else re.findall(r'`([^`]+)`', c))
            added = [a.split('|', 1)[0] for r in per.values() for a in r['added'].split(';')]
            if isinstance(e, str) or got != e or not all(a in got for a in added):
                print('ADDED NG', p, op, sdk, ms, 'page', list(got), 'api', e); ng_ += 1
            else:
                ok_ += 1
    return ok_, multi_, ng_
aok, amulti, ang = check_added()
print('added rows ok', aok, 'multi', amulti, 'ng', ang)
if SELFTEST:
    k0 = sorted(aitems)[0]
    drop = next(iter(aitems[k0].values()))['added'].split(';')[0].split('|', 1)[0]
    _o, _m, bad = check_added((k0, lambda c: re.sub(r',? ?`' + re.escape(drop) + '`', '', c)))
    print('self-test added action removed from', k0, ':', 'NG as expected' if bad > ang else 'PASSED (bad)')
    if bad <= ang:
        sys.exit(1)
sys.exit(1 if ng or ang else 0)
