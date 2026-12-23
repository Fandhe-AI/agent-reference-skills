#!/usr/bin/env python3
"""aws-services-index の services/<id>.md を機械生成する（試行 PR の準備の試作、2026-12-01）。
使い方: python3 -I gen_index.py <api-models-aws dir> <sar full.md> <sar llms.txt> <out skill root> <id> [<id> ...]
2026-12-01 改訂（ユーザー決定 6）: SAR JSON を読まない。IAM prefix は SAR Markdown から作る（そのモデルの operation を
対応付けている節の prefix（md_ops.opmap）と、モデルの arnNamespace と同名の節の prefix）。どちらも無ければ「not listed」。
iam_prefix.tsv（SAR JSON 由来）とは手元で照合して差の件数を標準出力に出すだけで、ページには使わない。
Notes の出典は SAR の docs ページ（list_<prefix>.html）。
出力: <out>/aws-services-index/references/services/<id>.md と README.md（索引表のみ）

各ページの中身と出典（推測で作る値は無い。見つからない値は「not listed」と書く）:
- 概要文: モデルの service シェイプの smithy.api#documentation の最初の文（HTML を Markdown にしたもの、verbatim）。
  先頭が <note> / <important> のときはその段落を、文末記号の無い見出しだけの段落も飛ばした次の段落の最初の文。
  無ければ「(no description in the model)」。llms.txt の要約は guides.tsv に持っていないので使っていない
- CLI 名前空間: services.tsv の cli 列（CLI v2 リファレンスの索引と照合した列。コマンド名の版は gen_ops.py の CLI_VER）
- IAM prefix: 上の改訂を参照（以前は iam_prefix.tsv（SAR JSON 由来）だった）
- 担当: assign.tsv の kind=model 行（service_map.py の M）。OUT は「対象外」、それ以外は今は全件「未収録（予定）」
- ガイド: guides.tsv（docs の llms.txt 一覧、978 件）の product 列がモデルの title と完全一致する行の llms.txt の
  URL から .../llms.txt を除いたもの。完全一致だけなので取りこぼしがある（例: s3 の API Reference は product が
  「Amazon S3」で title「Amazon Simple Storage Service」と一致しない）。本番では対応表を手で足す
- fenced code: モデルの service シェイプの aws.api#service trait を、モデルファイルの連続行のまま「Snippet taken
  from」で載せる（新しい例外は使わない）"""
import sys, os, re, json, csv, collections
# widx のコピー（2026-12-11）: main ツリーの _/tools/aws を読み取り専用で使う。--skills-root <clone>/skills を渡すと、
# 担当スキルが収録済み（<root>/<skill>/SKILL.md がある）のサービスは Skill 行にスキル名を出す
A = '<REPO_ROOT>/_/tools/aws'
HERE = os.path.join(A, 'tools')
sys.path.insert(0, HERE)
from gen_ops import md, first_sentence, cell, PIN, PIN_DATE, SAR_DATE, CLI_VER, Model, boto_for  # noqa
from md_ops import load_md, opmap  # noqa
from gen_iam import slugs  # noqa
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from overview import overview  # noqa

SKROOT = None
if '--skills-root' in sys.argv:
    i = sys.argv.index('--skills-root'); SKROOT = sys.argv[i + 1]; del sys.argv[i:i + 2]
models, full_md, llms, out = sys.argv[1:5]
ids = sys.argv[5:]
BUILT = {d for d in (os.listdir(SKROOT) if SKROOT else []) if os.path.isfile(os.path.join(SKROOT, d, 'SKILL.md'))}


def tsv(name):
    return list(csv.DictReader(open(os.path.join(A, name), encoding='utf-8'), delimiter='\t'))


services = {r['id']: r for r in tsv('services.tsv')}
owner = {r['name']: r['skill'] for r in tsv('assign.tsv') if r['kind'] == 'model'}
mdp = load_md(full_md)
rows_all = list(services.values())
mops = {r['id']: {o.split('#')[1] for o in Model(os.path.join(models, r['file'])).ops} for r in rows_all}
_, pref, _ = opmap(mdp, rows_all, mops, {r['id']: boto_for(r, None) for r in rows_all})
pages = slugs(llms)
# SAR のページ名（list_<name>.html の <name>）-> prefix
slug_p = {re.search(r'list_([^/]+)\.html', u).group(1): p for p, l in pages.items() for _, u in l}


def own_keys(r):
    # モデル id と boto3 名（それぞれ "-" を除いた形も）。SAR のページ名との突合に使う
    b = boto_for(r, None)
    return {r['id'], r['id'].replace('-', '')} | set(b) | {x.replace('-', '') for x in b}


prefixes = {}
by_sig = {}
for r in rows_all:
    ps = set(pref.get(r['id'], set()))
    if r['arnNamespace'] in mdp:
        ps.add(r['arnNamespace'])
    # PR #2246 の Codex / Antigravity P1（cloudcontrol の prefix が not listed、apigatewaymanagementapi に execute-api が無い）:
    # SAR のページ名がモデル id か boto3 名と一致する節の prefix も足す（list_cloudcontrol.html は「AWS Cloud Control API
    # (cloudformation)」、list_apigatewaymanagementapi.html は「Amazon API Gateway (execute-api)」）。見出しのサービス名で
    # 突合する案は、api-gateway に execute-api を足してしまうため使わない
    ps |= {slug_p[k] for k in own_keys(r) if k in slug_p}
    # PR #2250 の Codex P1（payment-cryptography-data が not listed）: SAR の節の prefix がモデルの SigV4 署名名と一致し、
    # かつその節の action 表にモデルの operation と同名の action が 1 つ以上あるときも足す（Data Plane の EncryptData 等は
    # 「AWS Payment Cryptography (payment-cryptography)」の action 表にある）。署名名だけでは足さない（connectparticipant の
    # 署名名 execute-api の節には同名の action が無い）
    sg = r['sigv4']
    if sg in mdp and mops[r['id']] & set(mdp[sg]['actions']) and sg not in ps:
        ps.add(sg)
        by_sig[r['id']] = sg
    prefixes[r['id']] = sorted(ps)


def sar_urls(sid, title):
    # prefix ごとの SAR ページ。同じ prefix に複数の節があるとき（cloudformation: CloudFormation と Cloud Control API）は、
    # 見出しのサービス名がモデルの title と一致する節だけを出典にする（一致が無ければ全部）
    out = []
    for p in prefixes[sid]:
        ps = pages.get(p, [])
        ks = own_keys(services[sid])
        same = [u for t, u in ps if t == title or re.search(r'list_([^/]+)\.html', u).group(1) in ks]
        out += same or [u for _, u in ps]
    return out


# CLI 名前空間が無いモデルについて、endpoint prefix と API version が同じで CLI 名前空間を持つ別のモデル
# （cloudwatch-events → eventbridge の `aws events`。PR #2246 の Codex P1）
same_ep = collections.defaultdict(list)
for r in rows_all:
    if r['cli'] not in ('', '-'):
        same_ep[(r['endpointPrefix'], r['version'])].append(r)
# 手元の照合だけ（ページには使わない）: SAR JSON 由来の iam_prefix.tsv との差
old = collections.defaultdict(set)
for r in tsv('iam_prefix.tsv'):
    if r['id'] != '#unmatched':
        old[r['id']].add(r['iam_prefix'])
diff = [k for k in services if set(prefixes[k]) != old.get(k, set())]
print('prefix cross-check vs iam_prefix.tsv (local only): models', len(services), 'equal', len(services) - len(diff),
      'differ', len(diff), diff[:20])
guides = collections.defaultdict(list)
for r in tsv('guides.tsv'):
    guides[r['product']].append((r['guide_type'], r['llms_url'][:-len('llms.txt')]))
od = os.path.join(out, 'aws-services-index', 'references', 'services')
os.makedirs(od, exist_ok=True)
rows = []
for sid in ids:
    s = services[sid]
    path = os.path.join(models, s['file'])
    raw = open(path, encoding='utf-8').read()
    lines = raw.split('\n')
    d = json.loads(raw)
    svc_id = next(k for k, v in d['shapes'].items() if v['type'] == 'service')
    tr = d['shapes'][svc_id].get('traits', {})
    # 先頭の Note: / Important: のラベルとその直後の段落は飛ばす（s3 は文書が <note> で始まり、「Note:」だけになった）
    # 概要文の選び方は overview.py（PR #2246 の P1: 箇条書きの項目・リンクだけの行・注意書きを概要にしていた）
    over, skip_note = overview(md(tr.get('smithy.api#documentation', '')), sid, first_sentence)
    over = over or '(no description in the model)'
    # aws.api#service trait の行範囲（service シェイプの中、8 空白の "aws.api#service": { から 8 空白の } まで）
    st = next(i for i, l in enumerate(lines, 1) if l == f'    "{svc_id}": {{')
    a = next(i for i in range(st, len(lines) + 1) if lines[i - 1] == '        "aws.api#service": {')
    b = next(i for i in range(a, len(lines) + 1) if re.match(r'^        \}(,)?$', lines[i - 1]))
    src = f'https://github.com/aws/api-models-aws/blob/{PIN.split("@")[1]}/{s["file"]}'
    sk = owner.get(sid, '')
    # 参照本文は英語（2026-12-02、試行 PR #1488 の P1 に合わせて生成器の日本語出力を全件英語化）。計画の
    # 「対象外」「未収録（予定）」に当たる英語の表記
    if sk in BUILT:
        # 収録済みスキルはそのモデルの機械生成ページ（references/api/<id>/）を持つはず。無ければ止める
        assert os.path.isdir(os.path.join(SKROOT, sk, 'references', 'api', sid)), (sid, sk)
        status = f'Covered by `{sk}`'
    else:
        status = 'Out of scope' if sk == 'OUT' else f'Not yet covered (planned: `{sk}`)'
    cli = [c for c in s['cli'].split(',') if c and c != '-']
    alt = [] if cli else [o for o in same_ep.get((s['endpointPrefix'], s['version']), []) if o['id'] != sid]
    alt_cli = [c for o in alt for c in o['cli'].split(',') if c and c != '-']
    cli_cell = (', '.join(f'`aws {c}`' for c in cli) or
                f'not listed for this model in the AWS CLI v2 command reference ({CLI_VER})' +
                ''.join(f'; `aws {c}` is the namespace of model `{o["id"]}` (sdkId `{o["sdkId"]}`), which has the same '
                        f'endpoint prefix `{s["endpointPrefix"]}` and API version `{s["version"]}`'
                        for o in alt for c in o['cli'].split(',') if c and c != '-'))
    g = guides.get(s['title'], [])
    L = ['---', f'source: {src}', '---', '', f'# {s["title"]} (`{sid}`)', '', '## Signature / Usage', '',
         f'- {cell(over)}', '',
         f'Snippet taken from {src}#L{a}-L{b} (the `aws.api#service` trait of `{svc_id.split("#")[1]}`, lines {a}-{b} '
         'of the model file, verbatim):', '', '```json'] + lines[a - 1:b] + ['```', '',
         '## Options / Props', '', '| Item | Value |', '|---|---|',
         f'| Model id | `{sid}` |', f'| sdkId | `{s["sdkId"]}` |', f'| API version | `{s["version"]}` |',
         '| CLI namespace | ' + cli_cell + ' |',
         '| IAM prefix | ' + (', '.join(f'`{p}`' for p in prefixes[sid]) or 'not listed in the Service Authorization Reference') + ' |',
         f'| Skill | {status} |',
         '| Guides | ' + ('<br>'.join(f'{t}: {u}' for t, u in g) or 'not matched (no `llms.txt` whose product equals the model title)') + ' |',
         '', '## Notes', '',
         f'- Source: {src} (api-models-aws commit `{PIN.split("@")[1]}`, {PIN_DATE}). The overview is the first sentence '
         'of the service\'s `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a '
         'documentation with no sentence gives its first paragraph)' + (f'; {skip_note}.' if skip_note else '.'),
         '- Source: ' + (', '.join(sar_urls(sid, s['title']))
                         or 'https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html') +
         f' (Service Authorization Reference, retrieved {SAR_DATE} as the Markdown twin '
         'https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the '
         'prefix of the sections that map this service\'s operations, plus the section named like the model\'s ARN namespace '
         'and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.' +
         (f' The prefix `{by_sig[sid]}` is the model\'s SigV4 signing name, and its section lists actions named like '
          'operations of this model.' if sid in by_sig else ''),
         '- Source: ' + (', '.join(f'https://docs.aws.amazon.com/cli/latest/reference/{c}/index.html' for c in cli or alt_cli)
                         or 'https://docs.aws.amazon.com/cli/latest/reference/') + f' (AWS CLI v2 {CLI_VER}, retrieved {SAR_DATE}).',
         '- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title '
         f'(retrieved {SAR_DATE}); other guides for the service may exist.', '',
         '## Related', '', '- [README](README.md)', '']
    open(os.path.join(od, f'{sid}.md'), 'w', encoding='utf-8').write('\n'.join(L))
    rows.append(f'| {cell(s["title"])} (`{sid}`) | {cell(over)} | [{sid}.md]({sid}.md) |')
    print(sid, 'lines', len(L), 'guides', len(g), 'prefixes', prefixes[sid], 'skill', sk)
open(os.path.join(od, 'README.md'), 'w', encoding='utf-8').write(
    '\n'.join(['# Services', '', '| Name | Description | Path |', '|---|---|---|'] + rows) + '\n')
