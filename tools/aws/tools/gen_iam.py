#!/usr/bin/env python3
"""Service Authorization Reference（SAR）の Markdown から、IAM prefix ごとの iam-actions ページを機械生成する。

2026-12-01 改訂（ユーザー決定 6・7、aws-skills-phase0.md「試行前のユーザー決定」）:
- 公開する内容は SAR の Markdown（https://docs.aws.amazon.com/service-authorization/latest/reference/full.md、CC-BY-SA-4.0）
  だけから作る。SAR JSON は読まない（引数にも取らない）。JSON にだけあるもの（action・action × リソース型・リソース型・
  condition key）は sar_json_counts.py が数えた件数（data/not_published.tsv）だけを Notes に書く。名前は書かない。
- 同じ prefix が複数の節（apigateway / aws-marketplace / ses 等）に分かれるものは sar_md.parse が併合する。source: と
  Notes の Source 行には併合したすべての list_<prefix>.html ページを書く。
- fence: そのサービス自身の docs のポリシー例を `Snippet taken from <URL>` で借りる（iam_twins.py が選んだ picks.tsv。
  twin の該当行をそのまま写す）。見つからない prefix（iam-no-example.txt）は fence を置かない（aws-* の iam-actions ページ
  に限った免除）。分割したページでは各ページに同じ snippet を置く（各ページが単独で開かれても例があるように）。
  fence を置かないページは Notes に "- No policy example: ..." の行で理由を書く（noex_note()。picks.tsv と同じディレクトリの
  noex.tsv を読む。2026-12-01 コーディネーター指示）。
- ページ分割: 1 ページ 60,000 バイト以内（GCP の gen_machine.py の IAM_PAGE_BYTES と同じ）。超える prefix は
  <prefix>-1.md, <prefix>-2.md, ...。表の行の途中では切らない。

使い方:
  python3 -I gen_iam.py skills <full.md> <sar llms.txt> <picks.tsv> <twin dir> <not_published.tsv> <out root> --all|<prefix>...
  python3 -I gen_iam.py measure <full.md> <sar llms.txt> <picks.tsv> <twin dir> <not_published.tsv> <out tsv>
出力（skills）: <out>/<skill>/references/iam-actions/<prefix>.md（分割時は <prefix>-N.md）と README.md。担当は assign.tsv の
kind=prefix 行。"""
import sys, os, re, csv, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sar_md import parse, unlink  # noqa: E402

A = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SAR_DATE = '2026-12-01'      # data/sar_full.md と data/sar_llms.txt の取得日
TWIN_DATE = '2026-12-01'     # data/iam-twins/ の取得日（manifest.tsv の retrieved 列）
PAGE_BYTES = 60000
FULL_MD_URL = 'https://docs.aws.amazon.com/service-authorization/latest/reference/full.md'


def level(p):
    """（照合用）SAR JSON の Annotations.Properties から access level を作る。measure_sar_md_iam.py が使う。公開物には使わない。"""
    out = []
    if p.get('IsPermissionManagement'):
        out.append('Permissions management')
    if p.get('IsTaggingOnly'):
        out.append('Tagging')
    if p.get('IsWrite'):
        out.append('Write')
    if p.get('IsList'):
        out.append('List')
    return ', '.join(out or ['Read'])


def cell(s):
    # SAR の必須印 `table*` 等の * は強調記号と解釈される（MD037）ので \* にする
    return (s or '').replace('|', '\\|').replace('*', '\\*')


def code(s):
    return f'`{s}`' if s else ''


def slugs(llms):
    m = collections.defaultdict(list)
    for title, prefix, url in re.findall(r'^- \[(.+) \(([^()]+)\)\]\((https://[^)]+/list_[^)]+)\.md\)', open(llms, encoding='utf-8').read(), re.M):
        m[prefix].append((title, url + '.html'))
    return m


def load_np(path):
    np_ = collections.defaultdict(dict)
    for r in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'):
        np_[(r['scope'], r['name'])][r['metric']] = int(r['count'])
    return np_


def load_picks(path):
    return {r['prefix']: r for r in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t')}


def snippet(pick, twin_dir):
    if not pick:
        return []
    L = open(os.path.join(twin_dir, pick['file']), encoding='utf-8').read().split('\n')
    a, b = int(pick['start']), int(pick['end'])
    body = L[a - 1:b]
    # 出典はコーディネーター指示どおり docs のページ（.html）。行番号はその Markdown twin（.md）の行で、照合はその twin で行う
    return [f"Snippet taken from {html_of(pick['url'])} (lines {a}-{b} of its Markdown twin {pick['url']}, retrieved "
            f"{TWIN_DATE}, verbatim: {origin_text(pick)}):", '', '```json'] + body + ['```', '']


def origin_text(pick):
    """picks.tsv の origin（iam_twins.py: own = サービス自身の docs、iam-ug = IAM User Guide）に合わせた出典の説明。"""
    return ('a policy example from the IAM User Guide' if pick.get('origin') == 'iam-ug'
            else 'a policy example from the service\'s own documentation')


def html_of(twin_url):
    """twin（.md）に対応する docs のページ URL（.html）。"""
    return twin_url[:-3] + '.html' if twin_url.endswith('.md') else twin_url


NOEXT = {}   # iam_twins.py の noex.tsv（picks.tsv と同じディレクトリ）。main() で読む


def noex_note(p):
    """fence を置かない prefix の Notes 行（2026-12-01 コーディネーター指示: 理由を英語で、場合ごとに事実どおり書く）。
    理由は iam_twins.py pick が noex.tsv に書いた kind（none / unreachable / no-link / gated / excluded）で決まる。
    noex.tsv に無い prefix は止める（fence も理由も無いページを出さない。check_skills.py も同じ条件で NG にする）。"""
    r = NOEXT.get(p)
    if r is None:
        raise SystemExit(f'{p}: no policy example and no row in noex.tsv')
    act = f'a JSON policy example whose `Action` or `NotAction` names `{p}:`'
    ug = f"{r['iamug_pages']} pages of the IAM User Guide"
    if r['kind'] == 'none':
        return (f"- No policy example: none of the searched AWS documentation pages ({r['own_pages']} page(s) of the "
                f"service's own guide and {ug}, Markdown twins retrieved {TWIN_DATE}) contains {act}.")
    if r['kind'] == 'unreachable':
        return (f'- No policy example: the IAM page of the service\'s own guide linked from the Service Authorization '
                f'Reference could not be retrieved as a Markdown twin, and none of the {ug} searched (Markdown twins '
                f'retrieved {TWIN_DATE}) contains {act}.')
    if r['kind'] == 'no-link':
        return (f'- No policy example: the Service Authorization Reference links no IAM page of the service\'s own guide, '
                f'and none of the {ug} searched (Markdown twins retrieved {TWIN_DATE}) contains {act}.')
    if r['kind'] == 'gated':
        return (f"- No policy example: the {r['gated']} policy example(s) naming `{p}:` found in the AWS documentation "
                'contain values that look like credentials (matched by the secret-pattern check of this repository and '
                'neither a documented AWS example credential nor marked `EXAMPLE`), so none is shown.')
    if r['kind'] == 'excluded':
        urls = ', '.join(html_of(u) for u in r['excluded_urls'].split())
        why = r['excluded_reasons'].split(' | ')[0]
        return (f'- No policy example: the only examples found in the AWS documentation ({urls}) illustrate policies '
                f'that are flagged as problematic (the page says: "{why}"), so none is shown.')
    raise SystemExit(f'{p}: unknown kind {r["kind"]} in noex.tsv')


def np_note(p, np_):
    c = np_.get(('prefix', p), {})
    parts = []
    for k, lab in (('json_only_actions', 'actions'), ('action_resource_pairs', 'action/resource-type pairs'),
                   ('resource_types', 'resource types'), ('condition_keys', 'condition keys')):
        if c.get(k):
            parts.append(f'{c[k]} {lab}')
    if not parts:
        return ('- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, '
                'not published) lists nothing for this prefix that the documentation page lacks.')
    return ('- Not published: the Service Authorization Reference JSON lists ' + ', '.join(parts) + ' for this prefix '
            'that the documentation page does not list. They are not on this page: the JSON states no license, so it '
            'is used only for a local cross-check (counts only).')


def blocks(p, m):
    """表の行の単位 (節の見出し, 表の見出し行, 行) を返す。"""
    out = []
    H = ('### Actions', ['| Action | Description | Access level | Resource types (*required) | Condition keys |',
                         '|---|---|---|---|---|'])
    for an, a in m['actions'].items():
        out.append((H, f"| `{p}:{an}` | {cell(a['description']) or 'not listed'} | {cell(a['access']) or 'not listed'} | "
                       f"{cell(', '.join(a['resource_list'])) or 'not listed'} | "
                       f"{', '.join(code(x) for x in a['condkey_list']) or 'not listed'} |"))
    H = ('### Resource types', ['| Resource type | ARN | Condition keys |', '|---|---|---|'])
    for rn, r in m['resources'].items():
        arns = [x.strip() for x in unlink(r['arn']).split('<br />') if x.strip()]
        arns = [y for x in arns for y in x.split('<br>') if y]
        out.append((H, f"| `{rn}` | {'<br>'.join(code(x.strip('`')) for x in arns) or 'not listed'} | "
                       f"{', '.join(code(x) for x in r['condkey_list']) or 'not listed'} |"))
    H = ('### Condition keys', ['| Condition key | Description | Type |', '|---|---|---|'])
    for cn, c in m['condkeys'].items():
        out.append((H, f"| `{cn}` | {cell(c['description']) or 'not listed'} | {cell(c['type']) or 'not listed'} |"))
    H = ('### API operations and the actions they authorize',
         ['| Operation | SDK client | IAM actions |', '|---|---|---|'])
    for op, sdk, acts in m['opitems']:
        out.append((H, f"| `{op}` | {', '.join(code(x) for x in sdk) or 'not listed'} | {op_cell(p, op, sdk, acts)} |"))
    return out


def op_cell(p, op, sdk, acts):
    """operation 表の IAM actions のセル（2026-12-03、#1826 の Codex P1）。節の項目が別 API の同名 operation の action を
    畳んでいる行（gen_ops.py の md_ops.refine が <out>.refined.tsv に書いた行）は、項目が 1 つのモデルにしか割り当たらなければ
    検証後の対応（API reference ページと同じ。action 表のリンクで決めたもの）に置き換え、何も残らなければ "not listed"。
    複数のモデルに割り当たり、モデルごとに対応が違う項目は節のとおり写し、行に "differs by API; see Notes" を付ける。"""
    k = (op, ','.join(sdk) or '-')
    r = REF_ITEMS.get(p, {}).get(k)
    if r is None:
        return ', '.join(code(x) for x in acts) or 'not listed'
    models, shown = r
    if len(models) == 1 and models[0] in shown:
        return ', '.join(code(x) for x in shown[models[0]]) or 'not listed'
    return (', '.join(code(x) for x in acts) or 'not listed') + ' (differs by API; see Notes)'


def gen(p, m, pages, pick, twin_dir, np_):
    """prefix p のページ（分割時は複数）を [(ファイル名, 行のリスト)] で返す。"""
    title = ' / '.join(dict.fromkeys(m['titles']))
    src = pages[0][1] if pages else FULL_MD_URL
    snip = snippet(pick, twin_dir)

    def head(i, n):
        return ['---', f'source: {src}', '---', '',
                f"# {title} IAM actions, resources and condition keys (`{p}`)" + (f' (part {i}/{n})' if n > 1 else ''), '',
                '## Signature / Usage', '',
                f"Use `{p}:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource "
                f"types, condition keys and API operations of `{p}` from the Service Authorization Reference."
                + (f' This prefix is split into {n} pages; each page continues the tables of the previous one.' if n > 1 else ''),
                ''] + snip + ['## Options / Props', '']

    # 2026-12-03（#1826 の Codex P1）: 検証後の対応で足した別 prefix の action（s3 の節の s3control の行の s3-outposts:*）は、
    # その prefix の節（list_s3-outposts.html）から来るので出典に足す（gen_ops.py の OPPREF と同じ扱い）
    extra = []
    for op, sdk, acts in m['opitems']:
        r = REF_ITEMS.get(p, {}).get((op, ','.join(sdk) or '-'))
        if r and len(r[0]) == 1 and r[0][0] in r[1]:
            for a in r[1][r[0][0]]:
                q = a.partition(':')[0]
                if a not in acts and q != p and q not in extra:
                    extra.append(q)
    srcs = ', '.join([u for _, u in pages] + [u for q in sorted(extra) for _, u in SL.get(q, [])]) or FULL_MD_URL
    tail = ['## Notes', '',
            f'- Source: {srcs} (Service Authorization Reference, retrieved {SAR_DATE} as the Markdown twin {FULL_MD_URL}; '
            'CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the '
            'operation-to-action mapping are as written there'
            + (', except the rows of "API operations and the actions they authorize" named under "Checked against the '
               'actions table" below' if REF_ITEMS.get(p) else '') + '. "not listed" means the documentation has no value.']
    if pick:
        tail.append(f"- Source: {html_of(pick['url'])} (retrieved {TWIN_DATE} as the Markdown twin {pick['url']}). "
                    'The policy example in Signature / Usage is copied from this page '
                    + ('of the IAM User Guide' if pick.get('origin') == 'iam-ug' else 'of the service\'s own documentation')
                    + ' (code in the AWS documentation: MIT-0).')
    else:
        tail.append(noex_note(p))
    if len(m['titles']) > 1:
        tail.append(f'- The documentation lists this prefix in {len(pages)} sections; this page merges them (union of '
                    'resource types and condition keys per action).')
    tail.append(np_note(p, np_))
    if REF_ITEMS.get(p):
        # 2026-12-03（#1826 の Codex P1）: 節の項目が別 API の同名 operation の action を畳んでいる行は、表で検証後の対応を
        # 出す（op_cell）。以前は表を節のとおり写して Notes で説明するだけで、s3control の CreateBucket に s3:CreateBucket が
        # 載っていた（API reference の s3-control ページでは s3-outposts:CreateBucket）
        def _row(op, sdk):
            return f'`{op}` (SDK client {", ".join(f"`{x}`" for x in sdk.split(",")) if sdk != "-" else "not listed"})'
        one = [(op, sdk) for (op, sdk), (ms, sh) in REF_ITEMS[p].items() if len(ms) == 1 and ms[0] in sh]
        multi = [(op, sdk, ms, sh) for (op, sdk), (ms, sh) in REF_ITEMS[p].items() if not (len(ms) == 1 and ms[0] in sh)]
        if one:
            tail.append('- Checked against the actions table: the "API operations defined by" entry of the reference lists '
                        'same-named operations of several APIs under one item. For the rows of '
                        + ', '.join(_row(op, sdk) for op, sdk in one) + ', the entry lists actions whose own entries in the '
                        'actions table link to an operation of another API. Those actions are left out of these '
                        'rows, the other actions of the entry are kept, and actions whose entries in the actions table link '
                        'to this API\'s operation are added (the same mapping as the API reference pages generated from the '
                        'service models). "not listed" in these rows means that no action remains.')
        if multi:
            parts = []
            for op, sdk, ms, sh in multi:
                per = '; '.join(f"`{mid}`: {', '.join(code(a) for a in sh[mid]) or 'not listed'}" for mid in ms if mid in sh)
                rest = [f'`{mid}`' for mid in ms if mid not in sh]
                parts.append(f"{_row(op, sdk)} applies to the APIs {', '.join(f'`{x}`' for x in ms)}; checked mapping: {per}"
                             + (f"; {', '.join(rest)}: as written" if rest else ''))
            tail.append('- Checked against the actions table: the rows marked "differs by API" are copied as written because '
                        'the entry applies to several APIs whose actions differ; the actions table links some of the listed '
                        'actions to an operation of another API. ' + ' | '.join(parts) + '. The API reference '
                        'pages generated from the service models show the checked mapping for each API.')
    units = blocks(p, m)
    over = len('\n'.join(head(9, 9) + tail).encode()) + 200
    parts, cur, size = [], [], 0
    for h, row in units:
        c = len(row.encode()) + 1 + (len('\n'.join([h[0], ''] + h[1]).encode()) + 3 if not cur or cur[-1][0] != h else 0)
        if cur and size + c + over > PAGE_BYTES:
            parts.append(cur); cur, size = [], 0
            c = len(row.encode()) + 1 + len('\n'.join([h[0], ''] + h[1]).encode()) + 3
        cur.append((h, row)); size += c
    if cur or not parts:
        parts.append(cur)
    n = len(parts)
    out = []
    for i, pu in enumerate(parts, 1):
        L = head(i, n)
        prev = parts[i - 2][-1][0] if i > 1 and parts[i - 2] else None  # 前のページの最後の節（続きなら (continued)）
        first = True
        for h, row in pu:
            if first or h != prev:
                if not first:
                    L.append('')
                L += [h[0] + (' (continued)' if first and h == prev else ''), ''] + h[1]
                prev, first = h, False
            L.append(row)
        L.append('')
        L += tail
        if n > 1:
            others = ', '.join(f'[{p}-{k}.md]({p}-{k}.md)' for k in range(1, n + 1) if k != i)
            L.append(f'- Other parts of this prefix: {others}.')
        L += ['', '## Related', '', '- [README](README.md)', '']
        out.append((f'{p}.md' if n == 1 else f'{p}-{i}.md', L))
    return out


# SAR prefix -> {(operation, SDK client): ([項目が割り当たるモデル], {検証で変わったモデル: [載せる action]})}（--refined <tsv>）
REF_ITEMS = collections.defaultdict(dict)
SL = {}                                   # SAR prefix -> [(題名, 節の URL)]（main() の slugs(llms)）


def main():
    if '--refined' in sys.argv:
        i = sys.argv.index('--refined')
        for r in csv.DictReader(open(sys.argv[i + 1], encoding='utf-8'), delimiter='\t'):
            if not r.get('item_models'):
                raise SystemExit('refined tsv without item_models (regenerate with gen_ops.py of 2026-12-03 or later)')
            ms, sh = REF_ITEMS[r['prefix']].setdefault((r['operation'], r['sdk_client']), (r['item_models'].split(','), {}))
            sh[r['model']] = [] if r['shown'] == '-' else r['shown'].split(',')
        del sys.argv[i:i + 2]
    mode, full, llms, picks_tsv, twin_dir, np_tsv = sys.argv[1:7]
    md = parse(open(full, encoding='utf-8').read())
    sl = slugs(llms)
    SL.update(sl)
    picks = load_picks(picks_tsv)
    NOEXT.update({r['prefix']: r for r in csv.DictReader(
        open(os.path.join(os.path.dirname(os.path.abspath(picks_tsv)), 'noex.tsv'), encoding='utf-8'), delimiter='\t')})
    np_ = load_np(np_tsv)
    if mode == 'skills':
        owner = {}
        for r in csv.DictReader(open(os.path.join(A, 'assign.tsv'), encoding='utf-8'), delimiter='\t'):
            if r['kind'] == 'prefix':
                owner[r['name']] = r['skill']
        root = sys.argv[7]
        prefixes = sorted(md) if sys.argv[8:] == ['--all'] else sys.argv[8:]
        missing = [p for p in prefixes if p not in owner]
        if missing:
            raise SystemExit(f'prefixes without an owner in assign.tsv: {missing}')
        readme = collections.defaultdict(list)
        for p in prefixes:
            out = os.path.join(root, owner[p], 'references', 'iam-actions')
            os.makedirs(out, exist_ok=True)
            res = gen(p, md[p], sl.get(p, []), picks.get(p), twin_dir, np_)
            title = ' / '.join(dict.fromkeys(md[p]['titles']))
            for k, (fn, L) in enumerate(res, 1):
                t = '\n'.join(L)
                open(os.path.join(out, fn), 'w', encoding='utf-8').write(t)
                # 説明は英語（参照本文と README の説明は英語。試行 PR #1488 の P1、2026-12-02）
                # 件数は表に書き出す行と同じ集合（blocks() が全件を 1 行ずつ出す）から数える。SKILL.md の件数はここから写す
                # （試行 PR #1486 の P2: SKILL.md の「リソース型 18 件」が表の 17 行と食い違った。check_skills.py が照合する）
                readme[out].append(f"| `{p}`{f' (part {k}/{len(res)})' if len(res) > 1 else ''} | IAM actions of {cell(title)} "
                                   f"({len(md[p]['actions'])} actions, {len(md[p]['resources'])} resource types, "
                                   f"{len(md[p]['condkeys'])} condition keys) | [{fn}]({fn}) |")
                print(p, fn, 'lines', len(L), 'bytes', len(t.encode()), 'fence', 'yes' if p in picks else 'no')
        for out, rows in readme.items():
            open(os.path.join(out, 'README.md'), 'w', encoding='utf-8').write(
                '\n'.join(['# IAM actions', '', '| Name | Description | Path |', '|---|---|---|'] + rows) + '\n')
    else:
        with open(sys.argv[7], 'w', encoding='utf-8') as w:
            w.write('prefix\tactions\tpages\tmax_bytes\tfence\n')
            for p in sorted(md):
                res = gen(p, md[p], sl.get(p, []), picks.get(p), twin_dir, np_)
                w.write(f"{p}\t{len(md[p]['actions'])}\t{len(res)}\t{max(len(chr(10).join(L).encode()) for _, L in res)}\t"
                        f"{'yes' if p in picks else 'no'}\n")
        print('measured', len(md))


if __name__ == '__main__':
    main()
