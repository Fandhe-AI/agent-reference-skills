"""proto の oneof（排他フィールド）を抽出し、Discovery のスキーマ名・REST JSON 名に対応付けて data/oneofs.json に書く。

usage: python3 -I _/tools/gcp/gen_oneofs.py <googleapis の proto ルート（commit 固定）> <commit>
Discovery document は oneof を表さないため、REST スキーマ表に「同時に指定できるのは 1 つまで」と示す根拠にする。
対応付けは、Discovery の同じ版のスキーマに oneof の全フィールドが REST JSON 名で存在する場合だけ採用する（名前の一致だけでは採用しない）。
"""
import json, os, re, sys

ROOT, COMMIT = sys.argv[1], sys.argv[2]
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
# Discovery の API 名と版 → proto のディレクトリ
API_PROTO = {
    'bigquery': {'v2': 'google/cloud/bigquery/v2'},
    'analyticshub': {'v1': 'google/cloud/bigquery/analyticshub/v1'},
    'biglake': {'v1': 'google/cloud/bigquery/biglake/v1'},
    'bigqueryconnection': {'v1': 'google/cloud/bigquery/connection/v1', 'v1beta1': 'google/cloud/bigquery/connection/v1beta1'},
    'bigquerydatapolicy': {'v1': 'google/cloud/bigquery/datapolicies/v1', 'v2': 'google/cloud/bigquery/datapolicies/v2'},
    'bigquerydatatransfer': {'v1': 'google/cloud/bigquery/datatransfer/v1'},
    'bigqueryreservation': {'v1': 'google/cloud/bigquery/reservation/v1'},
    'datacatalog': {'v1': 'google/cloud/datacatalog/v1', 'v1beta1': 'google/cloud/datacatalog/v1beta1'},
    'dataform': {'v1': 'google/cloud/dataform/v1', 'v1beta1': 'google/cloud/dataform/v1beta1'},
    # ces の現在の対応表は commit 2ebce05 の proto から作成し、各項目に commit を持たせている（#1254）
    'ces': {'v1': 'google/cloud/ces/v1', 'v1beta': 'google/cloud/ces/v1beta'},
}

def camel(n):
    return re.sub(r'_([a-z0-9])', lambda m: m.group(1).upper(), n)

def parse(text):
    """{メッセージのフルネーム（ネストは . 区切り）: [(oneof 名, [(proto 名, json 名)])]}"""
    # 文字列リテラル内の `//` や `/*`（URL・`projects/*/...` のパターン）をコメントと誤認しないよう、文字列とコメントを同時に走査する
    text = re.sub(r'"(?:[^"\\\n]|\\.)*"|//[^\n]*|/\*.*?\*/', lambda m: m.group(0) if m.group(0).startswith('"') else ' ', text, flags=re.S)
    toks = re.findall(r'"(?:[^"\\]|\\.)*"|[A-Za-z_][\w.]*|\d+|[{}\[\];=<>,()]', text)
    out = {}; stack = []; i = 0; oneof = None
    while i < len(toks):
        t = toks[i]
        if t in ('message', 'enum', 'service', 'extend') and i + 2 < len(toks) and toks[i + 2] == '{':
            stack.append((t, toks[i + 1])); i += 3; continue
        if t == 'oneof' and i + 2 < len(toks) and toks[i + 2] == '{':
            oneof = (toks[i + 1], []); i += 3; continue
        if t == '{':
            stack.append(('block', '')); i += 1; continue
        if t == '}':
            if oneof is not None:
                msg = '.'.join(n for k, n in stack if k == 'message')
                out.setdefault(msg, []).append(oneof); oneof = None
            elif stack: stack.pop()
            i += 1; continue
        if oneof is not None and i + 3 < len(toks) and toks[i + 2] == '=' and re.match(r'\d+$', toks[i + 3]):
            name = toks[i + 1]; j = i + 4; jn = None
            if j < len(toks) and toks[j] == '[':
                k = j
                while toks[k] != ']': k += 1
                opt = toks[j:k + 1]
                if 'json_name' in opt: jn = opt[opt.index('json_name') + 2].strip('"')
                j = k + 1
            oneof[1].append((name, jn or camel(name))); i = j; continue
        i += 1
    return out

res = {}
for api, vers in API_PROTO.items():
    for v, d in vers.items():
        dp = os.path.join(ROOT, d)
        disc = os.path.join(DATA, 'discovery', f'{api}.{v}.json')
        if not os.path.isdir(dp) or not os.path.exists(disc): continue
        schemas = json.load(open(disc, encoding='utf-8')).get('schemas', {})
        found = {}
        for fn in sorted(os.listdir(dp)):
            if not fn.endswith('.proto'): continue
            _t = open(os.path.join(dp, fn), encoding='utf-8').read()
            # Discovery が型名にパッケージ名を前置する API（`GoogleCloudDatacatalogV1TagField` 等）のため、パッケージから接頭辞を作る
            _pk = re.search(r'(?m)^package\s+([\w.]+)\s*;', _t)
            _pre = ''.join(x[:1].upper() + x[1:] for x in _pk.group(1).split('.')) if _pk else ''
            for msg, groups in parse(_t).items():
                for gname, fields in groups:
                    found.setdefault(msg, []).append((gname, fields, f'{d}/{fn}', _pre))
        m = {}
        for msg, groups in found.items():
            parts = msg.split('.')
            # Discovery のスキーマ名の候補: 最内の名前、ネストを連結した名前
            _pres = sorted({g[3] for g in groups if g[3]})
            for cand in dict.fromkeys([parts[-1], ''.join(parts)] + [pr + x for pr in _pres for x in (parts[-1], ''.join(parts))]):
                props = (schemas.get(cand) or {}).get('properties') or {}
                ok = [{'oneof': g, 'fields': [jn for _, jn in f], 'proto': src} for g, f, src, _p in groups if len(f) > 1 and all(jn in props for _, jn in f)]
                if ok:
                    if cand in m and m[cand] != ok:  # 同名で中身の違う候補は採用しない
                        m[cand] = None
                    elif cand not in m:
                        m[cand] = ok
        res.setdefault(api, {})[v] = {k: x for k, x in m.items() if x}
json.dump({'commit': COMMIT, 'apis': res}, open(os.path.join(DATA, 'oneofs.json'), 'w', encoding='utf-8'), indent=1, sort_keys=True)
print({a: {v: len(x) for v, x in vs.items()} for a, vs in res.items()})
