"""refined.tsv の 1 モデル行について、iam-actions の表のセルと API ページの IAM actions 行を照合する（読み取りのみ）。"""
import sys, csv, glob, re, os, collections
G = sys.argv[1]
rows = list(csv.DictReader(open(G.rstrip('/') + '.refined.tsv'), delimiter='\t'))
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
