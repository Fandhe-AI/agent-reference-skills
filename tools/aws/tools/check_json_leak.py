#!/usr/bin/env python3
"""公開ページに SAR JSON にだけある項目が出ていないことを確かめる（逆方向の検査、2026-12-01、ユーザー決定 6）。
check_operations.py は「Markdown の action が全部ページにある」ことしか見ないので、こちらで「JSON にだけある名前が
ページに無い」ことを見る。手元専用（SAR JSON を読む。出力は件数とページのパスだけで、名前・値は出さない）。
使い方: python3 -I check_json_leak.py <sar json dir> <sar full.md> <api-models-aws dir> <生成物のルート>
検査:
  1. JSON にだけある action（"<prefix>:<Action>"、md に節が無い prefix の action を含む）が、どのページにも無い
  2. JSON にだけある action × リソース型の組が、その prefix の iam-actions ページの action 行のリソース型欄に無い
  3. JSON にだけあるリソース型・condition key が、その prefix の iam-actions ページの表の先頭セル（`name`）に無い
  4. md に節が無い prefix の名前が、ページの元のモデルファイルにも無いのにページに出ていない（モデル由来なら可）
  5. JSON にしか対応が無い operation（JSON の SDK 名 × operation 名、boto3 名で引く）の「- IAM actions:」が not listed
終了コード: どれかが 1 件でもあれば 1。"""
import sys, os, re, json, glob, csv, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sar_md import parse  # noqa: E402
sar_dir, full, models, root = sys.argv[1:5]
md = parse(open(full, encoding='utf-8').read())
J = {}
for f in glob.glob(os.path.join(sar_dir, '*.json')):
    j = json.load(open(f, encoding='utf-8'))
    J[j['Name']] = j
pages = {p: open(p, encoding='utf-8').read() for p in glob.glob(os.path.join(root, '**', 'references', '**', '*.md'), recursive=True)}
alltext = '\n'.join(pages.values())
iam_pages = collections.defaultdict(list)
for p, t in pages.items():
    m = re.search(r'/references/iam-actions/([^/]+?)(-\d+)?\.md$', p)
    if m and m.group(1) != 'README':
        iam_pages[m.group(1)].append(t)
_mt = {}


def model_text(page):
    src = re.search(r'^source: https://github\.com/aws/api-models-aws/blob/[0-9a-f]+/(models/\S+\.json)$', page, re.M)
    if not src:
        return ''
    if src.group(1) not in _mt:
        _mt[src.group(1)] = open(os.path.join(models, src.group(1)), encoding='utf-8').read()
    return _mt[src.group(1)]


bad = collections.Counter()
n = collections.Counter()
for px, j in J.items():
    m = md.get(px)
    for a in j['Actions']:
        name = f"{px}:{a['Name']}"
        if m is None or a['Name'] not in m['actions']:
            n['json_only_actions'] += 1
            rx = re.compile(r'(?<![A-Za-z0-9-])' + re.escape(name) + r'(?![A-Za-z0-9])')
            if rx.search(alltext):
                # ページの元のモデル（api-models-aws）の本文・例に同じ名前があれば、それはモデル由来（Apache-2.0）で JSON 由来ではない
                for pp, tt in pages.items():
                    if not rx.search(tt):
                        continue
                    if rx.search(model_text(tt)):
                        n['json_only_action_name_also_in_the_page_model'] += 1
                        continue
                    bad['json_only_action_on_a_page'] += 1
                    for i, l in enumerate(tt.split('\n'), 1):
                        if rx.search(l):
                            print('  JSON-only action at', os.path.relpath(pp, root) + ':' + str(i))
            continue
        mr = {x.rstrip('*') for x in m['actions'][a['Name']]['resource_list']}
        for r in a.get('Resources', []):
            if r['Name'] in mr:
                continue
            n['action_resource_pairs'] += 1
            for t in iam_pages.get(px, []):
                row = re.search(r'^\| `' + re.escape(name) + r'` \|(?:[^|]*\|){2}([^|]*)\|', t, re.M)
                if row and r['Name'] in [x.strip().replace('\\*', '').rstrip('*') for x in row.group(1).split(',')]:
                    bad['json_only_pair_on_a_page'] += 1
    if m is None:
        continue
    for r in j.get('Resources', []):
        if r['Name'] not in m['resources']:
            n['resource_types'] += 1
            if any(re.search(r'^\| `' + re.escape(r['Name']) + r'` \|', t, re.M) for t in iam_pages.get(px, [])):
                bad['json_only_resource_type_on_a_page'] += 1
    for k in j.get('ConditionKeys', []):
        if k['Name'] not in m['condkeys']:
            n['condition_keys'] += 1
            if any('`' + k['Name'] + '`' in t for t in iam_pages.get(px, [])):
                bad['json_only_condition_key_on_a_page'] += 1
MODEL_IDS = {r['id'] for r in csv.DictReader(open(os.path.join(os.path.dirname(HERE), 'services.tsv'), encoding='utf-8'), delimiter='\t')}
# 4. md に節が無い prefix の名前
for px in J:
    if px in md:
        continue
    n['prefix_no_md'] += 1
    for p, t in pages.items():
        if px not in t:
            continue
        # モデルのディレクトリ名（services.tsv の id。api ページのディレクトリ名・索引の行）と同じ名前はモデル由来
        if px in MODEL_IDS and not re.search(r'IAM prefix `' + re.escape(px) + '`', t):
            continue
        src = re.search(r'^source: https://github\.com/aws/api-models-aws/blob/[0-9a-f]+/(models/\S+\.json)$', t, re.M)
        mt = open(os.path.join(models, src.group(1)), encoding='utf-8').read() if src else ''
        if px not in mt:
            bad['no_md_prefix_name_not_from_the_model'] += 1
            print('  name of a no-md prefix on', os.path.relpath(p, root))
# 5. JSON にしか対応が無い operation の IAM actions 行
rows = list(csv.DictReader(open(os.path.join(os.path.dirname(HERE), 'services.tsv'), encoding='utf-8'), delimiter='\t'))
rev = {'s3api': 's3', 'deploy': 'codedeploy', 'configservice': 'config', 'eventsv2': 'eventbridgev2'}
jauth = collections.defaultdict(set)
for j in J.values():
    for o in j.get('Operations', []):
        for s in o.get('SDK', []):
            jauth[(s['Name'], o['Name'])].update(f"{a['Service']}:{a['Name']}" for a in o.get('AuthorizedActions', []))
for p, t in pages.items():
    m = re.search(r'/references/api/([^/]+)/operations-\d+\.md$', p)
    if not m:
        continue
    r = next((x for x in rows if x['id'] == m.group(1)), None)
    boto = [rev.get(c, c) for c in r['cli'].split(',') if c != '-'] if r else []
    for op, line in re.findall(r'^### `([^`]+)`\n(?:.*\n)*?- IAM actions: (.*)$', t, re.M):
        js = set().union(*[jauth.get((b, op), set()) for b in boto]) if boto else set()
        shown = set(re.findall(r'`([^`]+)`', line))
        if js and not shown:
            n['opmap_json_only_checked'] += 1
        extra = shown - set()  # 表示された action は全部 md にあること
        for a in shown:
            px_, an = a.split(':', 1)
            if px_ not in md or an not in md[px_]['actions']:
                bad['iam_action_line_not_in_md'] += 1
print('JSON-only items (counted from the JSON):', dict(sorted(n.items())))
print('found on published pages:', dict(sorted(bad.items())) or 'none', '| pages read', len(pages))
sys.exit(1 if bad else 0)
