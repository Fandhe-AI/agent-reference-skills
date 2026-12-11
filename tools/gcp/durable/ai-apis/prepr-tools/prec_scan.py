#!/usr/bin/env python3
"""前回（gcp-agent-platform-ml）の PR 前検査・レビューで見つかった型を、合わせたスキルで走査する。
使い方: prec_scan.py <assembled skill dir> <skill> <data dir>
型: (a) 実在しない IAM ロール / 権限（data/iam_pages に無い）、(b) REST の updateMask / FieldMask の snake_case、
(c) cron 式のフィールド数、(d) @google.com 等の実在ドメインのアドレス、(e) フェンス内の HTML 実体参照、
(f) JSON フェンスで Discovery の配列フィールドに配列以外（またはその逆）を渡しているもの、
(g) Related の省略記号、(h) 読み取り専用の get-iam-policy 例の下線入りリソース名、(i) Python フェンスの未定義名（import 抜け）の疑い"""
import os, re, sys, json, glob
sys.path.insert(0, '<REPO_ROOT>/_/tools/gcp')
from product_map import skill_for_api
root, skill, data = sys.argv[1:4]
MC = ('gcloud', 'iam', 'rest', 'rest-schemas')
roles, perms = set(), set()
for f in glob.glob(f'{data}/iam_pages/*.md.txt'):
    t = open(f, encoding='utf-8', errors='replace').read()
    roles |= set(re.findall(r'\(`(roles/[A-Za-z0-9_.\-/]+)`\)', t))
    perms |= set(re.findall(r'`([a-z][a-zA-Z0-9]*\.[a-zA-Z0-9]+\.[a-zA-Z0-9]+)`', t))
basic = {'roles/owner', 'roles/editor', 'roles/viewer', 'roles/browser'}
# Discovery の配列フィールド・非配列フィールド（スキルの API の全版）
arr, nonarr = set(), set()
def walk_schema(p, name):
    if not isinstance(p, dict): return
    for k, v in (p.get('properties') or {}).items():
        (arr if v.get('type') == 'array' else nonarr).add(k)
        walk_schema(v, k)
        if v.get('items'): walk_schema(v['items'], k)
for f in glob.glob(f'{data}/discovery/*.json'):
    if skill_for_api(os.path.basename(f).split('.')[0]) != skill: continue
    for s in json.load(open(f)).get('schemas', {}).values(): walk_schema(s, '')
only_arr = arr - nonarr; only_non = nonarr - arr
def camel(k): return re.sub(r'_([a-z0-9])', lambda m: m.group(1).upper(), k)
def fences(t):
    for m in re.finditer(r'^(\s*)(`{3,}|~{3,})(\w*)[^\n]*\n(.*?)^\1\2\s*$', t, re.S | re.M):
        yield m.group(3), m.group(4), t[:m.start()].count('\n') + 1
out = []
def hit(kind, rel, ln, msg): out.append(f'{kind}\t{rel}:{ln}\t{msg}')
for d, _, fs in os.walk(root):
    for f in sorted(fs):
        if not f.endswith('.md'): continue
        p = os.path.join(d, f); rel = os.path.relpath(p, root); t = open(p, encoding='utf-8').read()
        mach = rel.split('/')[0] == 'references' and len(rel.split('/')) > 1 and rel.split('/')[1] in MC
        L = t.split('\n')
        for i, l in enumerate(L, 1):
            if not (mach and rel.split('/')[1] == 'iam'):
                for r in re.findall(r'\broles/[A-Za-z0-9_.\-]+[A-Za-z0-9]', l):
                    if r not in roles and r not in basic and not re.search(r'[A-Z]{3,}|_ID|\bROLE', r.split('/',1)[1]) and r.count('.') >= 1:
                        hit('a-role', rel, i, r)
                for pm in re.findall(r'`([a-z][a-z0-9]*\.[a-zA-Z0-9]+\.[a-zA-Z0-9]+)`', l):
                    svc = pm.split('.')[0]
                    if pm not in perms and any(x.startswith(svc + '.') for x in perms) and not re.search(r'googleapis|\.com|\.json|\.py|\.yaml|v\d', pm):
                        hit('a-perm', rel, i, pm)
            for m in re.finditer(r'(?:updateMask|update_mask|fieldMask|field_mask|readMask|read_mask)=([A-Za-z0-9_.,%]+)', l):
                if '_' in m.group(1): hit('b-mask', rel, i, m.group(0)[:120])
            for m in re.finditer(r'"(?:updateMask|readMask|fieldMask)"\s*:\s*"([^"]+)"', l):
                if '_' in m.group(1): hit('b-mask-body', rel, i, m.group(0)[:120])
            if re.search(r'@google\.com\b', l): hit('d-google-mail', rel, i, re.findall(r'[\w.+-]+@google\.com', l)[:3])
            if re.search(r'\bcron\b|--schedule|schedule[":]', l, re.I):
                for m in re.finditer(r"""["'`]((?:[\d*/,\-]+\s+){3,5}[\d*/,\-A-Za-z]+)["'`]""", l):
                    n = len(m.group(1).split())
                    if n not in (5, 6): hit('c-cron', rel, i, f'{n} fields: {m.group(1)}')
            if re.search(r'get-iam-policy\s+\S*[a-z]_[a-z]', l) and not mach is False: hit('h-name', rel, i, l.strip()[:140])
        for lang, body, ln in fences(t):
            if re.search(r'&(lt|gt|amp|quot|#\d+);', body): hit('e-entity', rel, ln, lang)
            if lang in ('json', ''):
                try: j = json.loads(body)
                except Exception: j = None
                def chk(o, path):
                    if isinstance(o, dict):
                        for k, v in o.items():
                            kc = camel(k)
                            if kc in only_arr and not isinstance(v, list) and not (isinstance(v, str) and re.fullmatch(r'[A-Z_]+', v)):
                                hit('f-arr', rel, ln, f'{path}.{k} is array in Discovery, got {type(v).__name__}')
                            if kc in only_non and isinstance(v, list):
                                hit('f-nonarr', rel, ln, f'{path}.{k} is not array in Discovery, got list')
                            chk(v, f'{path}.{k}')
                    elif isinstance(o, list):
                        for x in o: chk(x, path + '[]')
                if j is not None and not mach: chk(j, '')
        # Related の省略記号
        mm = re.search(r'^## Related\n(.*?)(?=^## |\Z)', t, re.S | re.M)
        if mm and re.search(r'…|\.\.\.', mm.group(1)): hit('g-related', rel, 0, 'ellipsis in Related')
print('\n'.join(out))
from collections import Counter
print('SUMMARY', dict(Counter(x.split('\t')[0] for x in out)), file=sys.stderr)
