"""Discovery のスキーマ（プロパティ）とパラメーターの説明に書かれたリソース名の書式を、全 Discovery のパスパターンの
コレクション名の並びと照合し、どのパターンの前方にも一致しないもの・括弧の対応が崩れたものを列挙する。
pathform_notes() はパス引数しか見ないため、スキーマ説明の誤記（/location/ 単数形・messagesBuses・Pub/Sub topic への
locations 混入など）を生成前に拾うために使う。
使い方: python3 -I schema_fmt_scan.py <discovery_dir> <api.ver>...
出力: api.ver<TAB>場所<TAB>理由<TAB>書式"""
import sys, json, re, os, glob

D = sys.argv[1]
TEMPLATE = re.compile(r'((?:projects|organizations|folders|billingAccounts)/[\w{}()\-/*.@:]+)')


def walk_methods(res):
    for r in res.values():
        for m in r.get('methods', {}).values():
            yield m
        yield from walk_methods(r.get('resources', {}))


def lit(seg):
    return bool(re.fullmatch(r'[a-z][A-Za-z0-9]*', seg))


# 既知のコレクション名の並び（パターンの偶数位置の英小文字始まりリテラル）
known = set()
for f in glob.glob(os.path.join(D, '*.json')):
    d = json.load(open(f))
    for m in walk_methods(d.get('resources', {})):
        for p in m.get('parameters', {}).values():
            pat = p.get('pattern')
            if not pat:
                continue
            segs = re.sub(r'\[\^/\]\+|\.\*|\.\+', '*', pat.strip('^$')).split('/')
            known.add(tuple(s if lit(s) else '*' for s in segs))
        fp = m.get('flatPath') or ''
        segs = re.sub(r'^v\d\w*/', '', fp).split('/')
        known.add(tuple(s if lit(s) else '*' for s in segs))


def ok(tmpl):
    segs = [s for s in tmpl.rstrip('.,;:)`').split('/') if s]
    shape = tuple(s if lit(s) else '*' for s in segs)
    for k in known:
        # 既知側の * は ID の位置（奇数番目）でだけ一致させる。コレクション名の位置の * は {+name} 等の崩れなので使わない
        if len(k) >= len(shape) and all(a == b or (i % 2 == 1 and (a == '*' or b == '*')) for i, (a, b) in enumerate(zip(shape, k))):
            return True
    return False


def braces(tmpl):
    return tmpl.count('{') != tmpl.count('}') or re.search(r'\{[^}/]*\)', tmpl) is not None


for av in sys.argv[2:]:
    d = json.load(open(os.path.join(D, av + '.json')))
    items = []
    for sn, s in d.get('schemas', {}).items():
        for pn, p in s.get('properties', {}).items():
            items.append((f'schema {sn}.{pn}', p.get('description', '')))
    for m in walk_methods(d.get('resources', {})):
        for pn, p in m.get('parameters', {}).items():
            if p.get('location') != 'path':
                items.append((f'param {m["id"]}.{pn}', p.get('description', '')))
    for where, desc in items:
        for t in TEMPLATE.findall(desc):
            if braces(t):
                print(f'{av}\t{where}\tbraces\t{t}')
            elif not ok(t):
                print(f'{av}\t{where}\tno-pattern\t{t}')
