"""gen_machine.py の自己テスト: 版ごとの差（enum の値だけの差・片方の版だけの引数）がページから落ちないか、値の例（ex_value）が安全な値になるか。
v1・v1beta1・v1alpha1 の小さな Discovery を作って生成し、出力を確かめる。書き込みは一時ディレクトリだけ。
使い方: python3 -I selftest_gen_versions.py <復元した data ディレクトリ> [--gen <gen_machine.py のあるディレクトリ>]
data は README の手順で復元したもの（生成器が読み込み時に `data/discovery/notebooks.v1.json` や `data/cmds.txt` などの実物を参照するため。読むだけで変えない）。
--gen に直す前の生成器を渡すと、失敗することを確かめられる。
"""
import json, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
if len(sys.argv) < 2 or sys.argv[1].startswith('-'): sys.exit(__doc__)
DATA = os.path.abspath(sys.argv[1])
GEN = os.path.abspath(sys.argv[sys.argv.index('--gen') + 1]) if '--gen' in sys.argv else HERE
API = 'servicedirectory'  # gcp-networking の API 名を借りる（中身は架空）


def doc(ver, color, tags, params):
    parent = {'type': 'string', 'location': 'path', 'required': True, 'pattern': '^projects/[^/]+$', 'description': 'Required. The parent.'}
    prop = lambda e: {'type': 'string', 'enum': e, 'enumDescriptions': [''] * len(e), 'description': 'A value.'}
    return {
        'id': f'{API}:{ver}', 'name': API, 'version': ver, 'revision': '20260101', 'title': 'Test API', 'documentationLink': 'https://example.com/',
        'rootUrl': f'https://{API}.googleapis.com/', 'servicePath': '', 'baseUrl': f'https://{API}.googleapis.com/',
        'schemas': {
            # 名前順で先頭の型だけに値の例が付く
            'Export': {'id': 'Export', 'type': 'object', 'properties': {
                'riskyDefault': {'type': 'string', 'enum': ['W_UNSPECIFIED', 'WRITE_TRUNCATE', 'WRITE_APPEND'],
                                 'enumDescriptions': ['Not specified. Defaults to WRITE_TRUNCATE.', '', ''], 'description': 'What to do.'},
                'riskyInText': {'type': 'string', 'enum': ['W_UNSPECIFIED', 'WRITE_TRUNCATE', 'WRITE_APPEND'], 'description': 'Defaults to `WRITE_TRUNCATE`.'},
                'safeDefault': {'type': 'string', 'enum': ['W_UNSPECIFIED', 'WRITE_EMPTY', 'WRITE_TRUNCATE'],
                                'enumDescriptions': ['Defaults to WRITE_EMPTY.', '', ''], 'description': 'What to do.'},
                'riskyFirst': {'type': 'string', 'enum': ['W_UNSPECIFIED', 'WRITE_APPEND', 'WRITE_TRUNCATE'],
                               'enumDescriptions': ['Defaults to WRITE_TRUNCATE.', '', ''], 'description': 'What to do.'},
                'noSafe': {'type': 'string', 'enum': ['W_UNSPECIFIED', 'WRITE_TRUNCATE'], 'enumDescriptions': ['Defaults to WRITE_TRUNCATE.', ''], 'description': 'What to do.'},
                'plainEnum': {'type': 'string', 'enum': ['P_UNSPECIFIED', 'P_ONE'], 'enumDescriptions': ['Defaults to P_ONE.', ''], 'description': 'A value.'},
                'linked': {'type': 'string', 'description': 'See [`a` field](#Export.FIELDS.a).'},
                'nested': {'type': 'string', 'description': 'See [`DROP [ALL] POLICY`](https://example.com/drop).'},
                'spaced': {'type': 'string', 'description': 'Own the [project](https://example.com/p#h.x ) first.'},
                'spacedSite': {'type': 'string', 'description': 'Run [`gcloud x`](/sdk/x ) later.'},
                'nestedAnchor': {'type': 'string', 'description': 'Set [`x [Y]`](#Export.FIELDS.x) too.'},
                'zeroOk': {'type': 'integer', 'format': 'int32', 'description': 'Must be positive or zero.'},
                'zeroOkInt': {'type': 'integer', 'format': 'int32', 'description': 'Must be a positive integer or 0.'},
                'positive': {'type': 'integer', 'format': 'int32', 'description': 'Must be positive.'},
                'positive64': {'type': 'string', 'format': 'int64', 'description': 'Must be a positive integer.'}}},
            'Paint': {'id': 'Paint', 'type': 'object', 'properties': {'color': prop(color), 'tags': {'type': 'array', 'items': prop(tags)}}},
            'Same': {'id': 'Same', 'type': 'object', 'properties': {'kind': prop(['A', 'B'] if ver == 'v1' else ['B', 'A'])}}},
        'resources': {'projects': {'resources': {'paints': {'methods': {'list': {
            'id': f'{API}.projects.paints.list', 'path': f'{ver}/{{+parent}}/paints', 'flatPath': f'{ver}/projects/{{projectsId}}/paints', 'httpMethod': 'GET',
            'description': 'Lists paints.', 'parameterOrder': ['parent'], 'parameters': dict({'parent': parent}, **params), 'response': {'$ref': 'Paint'},
            'scopes': ['https://www.googleapis.com/auth/cloud-platform']}}}}}}}


def main():
    with tempfile.TemporaryDirectory(prefix='gen-versions-') as tmp:
        sys.exit(check(tmp))


def check(tmp):
    g = os.path.join(tmp, 'gen'); os.makedirs(g)
    for f in os.listdir(GEN):
        if f.endswith(('.py', '.json')): shutil.copy(os.path.join(GEN, f), g)
    d = os.path.join(g, 'data', 'discovery'); os.makedirs(d); disc = os.path.join(DATA, 'discovery')
    for f in os.listdir(DATA):
        if f != 'discovery': os.symlink(os.path.join(DATA, f), os.path.join(g, 'data', f))
    for f in os.listdir(disc):
        if f.endswith('.json') and f.rsplit('.', 2)[0] != API: os.symlink(os.path.join(disc, f), os.path.join(d, f))
    S = lambda **k: dict({'type': 'string', 'location': 'query', 'description': 'A query value.'}, **k)
    view = lambda e: S(enum=e, enumDescriptions=[''] * len(e))
    json.dump(doc('v1', ['RED'], ['X'], {'onlyStable': S(), 'level': S(), 'view': view(['BASIC', 'OLD_STABLE'])}), open(os.path.join(d, f'{API}.v1.json'), 'w'))
    json.dump(doc('v1beta1', ['RED', 'BLUE_BETA'], ['X', 'Y_BETA'], {'onlyBeta': S(), 'level': view(['L_BETA']), 'view': view(['BASIC', 'FULL_BETA']), 'mode': S()}), open(os.path.join(d, f'{API}.v1beta1.json'), 'w'))
    json.dump(doc('v1alpha1', ['RED', 'BLUE_BETA'], ['X', 'Y_BETA'], {'onlyBeta': S(), 'level': view(['L_BETA']), 'view': view(['BASIC', 'FULL_BETA']), 'mode': view(['M_ALPHA'])}), open(os.path.join(d, f'{API}.v1alpha1.json'), 'w'))
    r = subprocess.run([sys.executable, '-I', os.path.join(g, 'gen_machine.py'), 'gcp-networking', os.path.join(tmp, 'out'), '--only', 'rest', '--apis', API],
                       capture_output=True, text=True, env=dict(os.environ, HELP=tmp))
    if r.returncode: sys.exit('生成に失敗: ' + r.stderr[-1500:])
    ref = os.path.join(tmp, 'out', 'gcp-networking', 'references')
    read = lambda k: open(os.path.join(ref, k, API, f'{API}.md'), encoding='utf-8').read()
    rest, sch = read('rest'), read('rest-schemas')
    row = lambda pn: next((l for l in rest.split('\n') if l.startswith(f'| `{pn}` |')), '')
    shown = sch.split('### Example `Export` value', 1)[-1]
    why, _, rest_ex = shown.partition('```json\n'); ex = json.loads(rest_ex.split('\n```', 1)[0])
    checks = [
        ('既定が上書きになる先頭の UNSPECIFIED を飛ばす（enumDescriptions / フィールドの説明）', ex['riskyDefault'] == ex['riskyInText'] == 'WRITE_APPEND'),
        ('飛ばした理由が fence の直前の行に出る', '`riskyDefault` takes `WRITE_APPEND` rather than `W_UNSPECIFIED`, which defaults to `WRITE_TRUNCATE`, or `WRITE_TRUNCATE`' in why),
        ('飛ばした値だけを理由に書く', '`riskyFirst` takes `WRITE_APPEND` rather than `W_UNSPECIFIED`, which defaults to `WRITE_TRUNCATE`, which overwrites an existing table;' in why),
        ('値を飛ばしていない enum に理由を書かない', '`safeDefault` takes' not in why and '`plainEnum` takes' not in why),
        ('避けられる値が無ければ、上書きになることを書く', ex['noSafe'] == 'W_UNSPECIFIED' and '`noSafe` takes `W_UNSPECIFIED`, which defaults to `WRITE_TRUNCATE`, which overwrites an existing table, because' in why),
        ('ほかの enum は UNSPECIFIED でも先頭値のまま', ex['safeDefault'] == 'W_UNSPECIFIED' and ex['plainEnum'] == 'P_UNSPECIFIED'),
        ('ラベルがコード表記のアンカーリンクはラベルだけにする', 'See `a` field.' in sch and '](#Export.FIELDS.a)' not in sch),
        ('ラベルのコードスパンに角括弧があるリンクはラベルと URL にする', 'See `DROP [ALL] POLICY` (https://example.com/drop).' in sch),
        ('URL の後ろに空白があるリンクはラベルと URL にする', 'Own the project (https://example.com/p#h.x) first.' in sch),
        ('サイト内パスの後ろに空白があるリンクは絶対 URL にする', 'Run `gcloud x` (https://cloud.google.com/sdk/x) later.' in sch),
        ('ラベルのコードスパンに角括弧があるアンカーリンクはラベルだけにする', 'Set `x [Y]` too.' in sch),
        ('0 を許す説明の数値は 0', ex['zeroOk'] == ex['zeroOkInt'] == 0),
        ('正の値だけを許す説明の数値は 1', ex['positive'] == 1 and ex['positive64'] == '1'),
        ('enum の値だけが違う型の、v1beta1 だけの値が出る', '`BLUE_BETA`' in sch and '`Y_BETA`' in sch),
        ('値だけが違う型は版ごとの定義に分かれる', '`Paint` (v1beta1)' in sch),
        ('値の並び順だけが違う型は分けない', '`Same` (v1beta1)' not in sch and '### `Same`' in sch),
        ('v1beta1 だけにある引数が版つきで出る', 'Only in v1beta1, v1alpha1 (not in v1).' in row('onlyBeta')),
        ('v1 だけにある引数に版の印が付く', 'Only in v1 (not in v1beta1, v1alpha1).' in row('onlyStable')),
        ('引数の enum の、v1beta1 だけの値が版つきで出る', '`FULL_BETA` (v1beta1, v1alpha1)' in row('view')),
        ('引数の enum の、v1 だけの値に版の印が付く', '`OLD_STABLE` (v1)' in row('view')),
        ('全部の版にある値に印を付けない', '`BASIC`' in row('view') and '`BASIC` (' not in row('view')),
        ('v1 に無い引数の enum の、v1alpha1 だけの値が版つきで出る', '`M_ALPHA` (v1alpha1)' in row('mode')),
        ('v1 に enum が無い引数の、ほかの版の値が版つきで出る', '`L_BETA` (v1beta1, v1alpha1)' in row('level') and 'No enum values in v1.' in row('level')),
        ('全部の版にある引数に印を付けない', row('parent') != '' and 'Only in' not in row('parent'))]
    bad = [n for n, ok in checks if not ok]
    for n, ok in checks: print('ok  ' if ok else 'FAIL', n)
    print(f'{len(checks) - len(bad)}/{len(checks)} 件成功')
    return 1 if bad else 0


if __name__ == '__main__':
    main()
