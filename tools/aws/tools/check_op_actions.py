#!/usr/bin/env python3
"""生成した operation ページの「- IAM actions:」行を、SAR の Markdown（full.md）だけで全件検証する（2026-12-02、
brief-gen-fix.md Task 1。試行 PR #1487 の P0「s3-control の operation に別 API の s3: action」の再発防止）。

生成器（gen_ops.py / md_ops.py / sar_md.py / op_links.py）は import しない。full.md は自前の正規表現で読む
（生成器の誤りを生成器で検証しないため）。読むもの: 生成物のディレクトリ、full.md、services.tsv、api-models-aws。

使い方: python3 -I check_op_actions.py <generated root> <sar full.md> <api-models-aws dir> [--self-test]
  <generated root> の下の */references/api/<model id>/operations-*.md を全部読む（OUT を含む）。

各 (model, operation, action) の検査:
- V1 存在: action が full.md のその prefix の action 表にある。
- V2 根拠: (a) full.md の「API operations defined by」節に、その operation の項目があり、その action を列挙し、項目の
  SDK client がモデルの boto3 名（services.tsv の cli 列を戻したもの）のどれか（SDK client 行が無い項目は節の prefix が
  モデルの arnNamespace / endpointPrefix / sigv4 / boto3 名のどれか）、または (b) action 表のその action のリンクが
  モデル自身の名前空間（下記）の、その operation の API Reference ページ。どちらも無ければ NG。
- V4 落としていない（2026-12-02、#1487 再レビュー P0-1）: 節がそのモデルの client でその operation に列挙する action が、
  V3 の意味で矛盾しない（または畳まれた相手の API のページだけを指していない）のに表示されていなければ NG。
- V5 帰属（gen97）: 節が複数 API を畳んでいるとリンクで示された項目で、同じ prefix の別の節の action 表にだけある action
  （リンクが operation ページでないもの）を表示していれば NG。V4 はそのような action を落としても NG にしない。
- V3 矛盾なし: action 表のその action のリンクが operation ページで、どれもモデル自身の名前空間に無く、どれかが
  同名 operation を持つ他のモデルの名前空間にあれば NG（= SAR 自身が別 API の operation の権限として示している）。
名前空間（API Reference のページ URL のディレクトリと API_<ns>_ の ns）: 全モデルの中で 1 つのモデルにしか無い operation
名について、action 表のリンクがその名前のページを指していればそのモデルの票とし、票が 2 以上の名前空間をそのモデルのものと
する（「API operations defined by」節は使わない。md_ops.refine とは別の方法）。
固定の確認（PR #1487 の指摘箇所）: s3-control の PutPublicAccessBlock が s3:PutAccountPublicAccessBlock だけ、
指摘の 5 operation（PutBucketLifecycleConfiguration / PutBucketPolicy / PutBucketReplication / PutBucketTagging /
PutBucketVersioning）に s3: の action が無い、s3 の PutPublicAccessBlock は s3:PutBucketPublicAccessBlock のまま。
V3 は名前空間の無いモデル（自分の API ページへのリンクが 2 本未満）では判定できず、その件数を出す。
--self-test: s3-control のページに以前の対応（PutPublicAccessBlock -> s3:PutBucketPublicAccessBlock、PutBucketTagging ->
s3:PutBucketTagging）をメモリ上で戻し、V3 と固定の確認が NG になることを確かめる。V1 / V2 も負の例（存在しない action、
無関係な実在の action）で確かめる（ファイルは書かない）。
終了コード: 問題 0 で 0、あれば 1、入力の誤りは 2。"""
import sys, os, re, csv, json, glob, collections

HERE = os.path.dirname(os.path.abspath(__file__))
ALLOW = set()   # data/refine_explicit.tsv（2026-12-13、#2889）: (model, operation, action)
_ap = os.path.join(os.path.dirname(HERE), 'data', 'refine_explicit.tsv')
if os.path.exists(_ap):
    ALLOW = {(r['model'], r['operation'], r['action']) for r in csv.DictReader(open(_ap, encoding='utf-8'), delimiter='\t')}
# data/refine_drop.tsv（2026-12-14、#2937 の Codex P0 = ses の SendEmail に ses:SendRawEmail / ses:SendTemplatedEmail）:
# (model, operation, action)。V4 は、action 名がそのモデルの別 operation の名前で、action 表のリンクがモデル自身の名前空間の
# その operation のページを指すことを full.md で確かめたときだけ外す（行だけでは外さない。dropped() の same_api_other_op）
DROP = set()
_dp = os.path.join(os.path.dirname(HERE), 'data', 'refine_drop.tsv')
if os.path.exists(_dp):
    DROP = {(r['model'], r['operation'], r['action']) for r in csv.DictReader(open(_dp, encoding='utf-8'), delimiter='\t')}
# data/added_drop.tsv（gen119）: (model, prefix)。そのモデルの operation ページが同名 action を足さない prefix（qbusiness の qapps:*）。
# V3 は、action の prefix が自モデルのもので、リンクがこの行のモデルの名前空間の同名 operation ページを指すだけのとき外す
ADDDROP = set()
_xp = os.path.join(os.path.dirname(HERE), 'data', 'added_drop.tsv')
if os.path.exists(_xp):
    ADDDROP = {(r['model'], r['prefix']) for r in csv.DictReader(open(_xp, encoding='utf-8'), delimiter='\t')}
SEC = re.compile(r'^### Actions, resources, and condition keys for (.+)$', re.M)
PFX = re.compile(r'\(service prefix: `([^`]+)`\)')
ACT_ITEM = re.compile(r'^- \*\*\s+\[([^\]]+)\]\(([^)]*)\)\s+\*\*\s*$', re.M)
ACT_ITEM_NOLINK = re.compile(r'^- \*\*\s+([A-Za-z0-9_.-]+)\s+\*\*\s*$', re.M)
ACT_ROW = re.compile(r'^\|\s*\[([^\]]+)\]\(([^)]*)\)\s*\|', re.M)
ACT_ROW_NOLINK = re.compile(r'^\|\s*([A-Za-z0-9_.-]+)\s*\|', re.M)
OP_ITEM = re.compile(r'^- \*\*\s+(?:\[([^\]]+)\]\([^)]*\)|([^*\[]+?))\s+\*\*\s*$', re.M)
PAGE = re.compile(r'^(.*?)API_([A-Za-z0-9_-]+)\.html?(?:#.*)?$')


def page_of(url):
    m = PAGE.match(url or '')
    if not m:
        return None
    ns, _, op = m.group(2).rpartition('_')
    return ((m.group(1), ns), op) if re.fullmatch(r'[A-Z][A-Za-z0-9]*', op) else None


SECS = collections.defaultdict(list)   # gen97: prefix -> [(節の題名, action 表の action 名の集合, [(op, [sdk], [p:action])])]
UNATTR_RULE = True                     # gen97: --self-test が一時的に False にして V4 が戻ることを確かめる


def read_sar(path):
    """prefix -> {'links': {action: [url ...]}, 'ops': [(op, [sdk], [p:action])]}（同じ prefix の節は併合）。"""
    text = open(path, encoding='utf-8').read()
    out = collections.defaultdict(lambda: {'links': collections.defaultdict(list), 'ops': [], 'refs': set()})
    st = list(SEC.finditer(text))
    for i, m in enumerate(st):
        body = text[m.end(): st[i + 1].start() if i + 1 < len(st) else len(text)]
        pm = PFX.search(body)
        if not pm:
            continue
        s = out[pm.group(1)]
        sec = (m.group(1).strip(), set(), [])   # gen97: (節の題名, その節の action 表の action 名, その節の項目)
        SECS[pm.group(1)].append(sec)
        s['refs'] |= {re.sub(r'[^/]*$', '', u.split('#')[0]) for u in
                      re.findall(r'\[API operations available for this service\]\(([^)]+)\)', body[:3000])}
        for sub in re.split(r'^#### ', body, flags=re.M)[1:]:
            head, _, rest = sub.partition('\n')
            if head.startswith('Actions defined') or head.startswith('Permission-only actions'):
                for rx in (ACT_ITEM, ACT_ROW):
                    for a in rx.finditer(rest):
                        sec[1].add(a.group(1))
                        if a.group(2) not in s['links'][a.group(1)]:
                            s['links'][a.group(1)].append(a.group(2))
                for rx in (ACT_ITEM_NOLINK, ACT_ROW_NOLINK):
                    for a in rx.finditer(rest):
                        if a.group(1) not in ('Actions', '---'):
                            sec[1].add(a.group(1))
                            s['links'].setdefault(a.group(1), [])
            elif head.startswith('API operations defined'):
                for blk in re.split(r'^(?=- \*\*\s)', rest, flags=re.M):
                    it = OP_ITEM.match(blk)
                    if not it:
                        continue
                    sdk = re.findall(r'^\s+- \*\*SDK client:\*\*\s*(\S+)', blk, re.M)
                    acts = re.findall(r'\*\*IAM action:\*\*\s+\[([^\]]+)\]', blk)
                    s['ops'].append(((it.group(1) or it.group(2)).strip(), sdk, acts))
                    sec[2].append(((it.group(1) or it.group(2)).strip(), sdk, acts))
    return out


def read_pages(root):
    """(model id, operation) -> (表示した action のリスト | None = not listed, ファイル, 行番号)。"""
    got = {}
    for f in sorted(glob.glob(os.path.join(root, '*', 'references', 'api', '*', 'operations-*.md'))):
        mid = os.path.basename(os.path.dirname(f))
        op = None
        for i, l in enumerate(open(f, encoding='utf-8').read().split('\n'), 1):
            m = re.match(r'^### `([^`]+)`$', l)
            if m:
                op = m.group(1)
            elif l.startswith('- IAM actions: ') and op:
                v = l[len('- IAM actions: '):]
                got[(mid, op)] = (None if v.startswith('not listed') else re.findall(r'`([^`]+)`', v), f, i)
    return got


def main():
    if len(sys.argv) < 4:
        print(__doc__)
        sys.exit(2)
    root, full, models = sys.argv[1:4]
    selftest = '--self-test' in sys.argv
    rows = list(csv.DictReader(open(os.path.join(os.path.dirname(HERE), 'services.tsv'), encoding='utf-8'), delimiter='\t'))
    rev = {'s3api': 's3', 'deploy': 'codedeploy', 'configservice': 'config', 'eventsv2': 'eventbridgev2'}
    boto = {r['id']: [rev.get(c, c) for c in r['cli'].split(',') if c != '-'] for r in rows}
    keys = {r['id']: {r['arnNamespace'], r['sigv4'], r['endpointPrefix']} | set(boto[r['id']]) for r in rows}
    mops = {}
    for r in rows:
        sh = json.load(open(os.path.join(models, r['file']), encoding='utf-8'))['shapes']
        mops[r['id']] = {k.split('#')[1] for k, v in sh.items() if v['type'] == 'operation'}
    owners = collections.defaultdict(set)
    for mid, ops in mops.items():
        for o in ops:
            owners[o].add(mid)
    sar = read_sar(full)
    got = read_pages(root)
    if not got:
        print('no operation pages under', root)
        sys.exit(2)

    # 畳まれた項目: 同じ節の同じ operation 名が複数のモデルに割り当たるもの（その相手の名前空間へのリンクも矛盾とみなす）
    grp = collections.defaultdict(set)
    entry_acts = collections.defaultdict(list)     # (model, op) -> 節がこのモデルの client で列挙する action
    for pp, s_ in sar.items():
        for o, sdk, al in s_['ops']:
            ms = [m for m in mops if o in mops[m] and (set(sdk) & set(boto[m]) if sdk else pp in keys[m])]
            grp[(pp, o)] |= set(ms)
            for m in ms:
                entry_acts[(m, o)] += [a for a in al if a not in entry_acts[(m, o)]]
    # モデル自身の prefix: 節がそのモデルの operation を載せている prefix と arnNamespace 等（生成器の own_pfx と同じ考え方）
    ownp = collections.defaultdict(set)
    for (pp, o), ms in grp.items():
        for m in ms:
            ownp[m].add(pp)
    for m in mops:
        ownp[m] |= keys[m]
    # 名前空間: 1 つのモデルにしか無い operation 名のページへのリンクの票（action の prefix がそのモデル自身の prefix のときだけ）
    votes = collections.defaultdict(collections.Counter)
    for p, s in sar.items():
        for a, urls in s['links'].items():
            for u in urls:
                pg = page_of(u)
                if pg and len(owners.get(pg[1], ())) == 1:
                    m1 = next(iter(owners[pg[1]]))
                    if p in ownp[m1]:
                        votes[m1][pg[0]] += 1
    NS = {m: {ns for ns, n in v.items() if n >= 2} for m, v in votes.items()}
    partners = collections.defaultdict(set)
    for (pp, o), ms in grp.items():
        if len(ms) > 1:
            for m in ms:
                partners[(m, o)] |= ms - {m}

    def contradicted(mid, op, a):
        """action 表のリンクが、別 API の operation（同名 operation を持つ他モデル、または畳まれた相手）のページだけを指すか。
        V4（dropped・unattributable）が「落としたのに矛盾していない」action を選ぶための述語で、V3 の判定そのものではない。
        ADDDROP（qbusiness の qapps:*）の免除を持たないのは意図どおり: その免除は V3（check()）が qapps の Tag 系 action を
        「表示してよい」とするための規則で、V4 に入れると qapps の Tag 系を「落とした」と数える側に回る。表示の有無は
        pinned() の PIN qapps が固定で見ている（gen126 の出力では、免除を入れても結果は同じ）。"""
        p, _, n = a.partition(':')
        if p not in sar or n not in sar[p]['links']:
            return False
        pgs = [x for x in (page_of(u) for u in sar[p]['links'][n]) if x]
        own = NS.get(mid, set())
        if not own or not pgs or any(x[0] in own for x in pgs):
            return False
        others = set().union(*[NS.get(x, set()) for x in owners[op] - {mid}]) if owners[op] - {mid} else set()
        pn = set().union(*[NS.get(x, set()) for x in partners[(mid, op)]]) if partners[(mid, op)] else set()
        return any((x[1] == op and x[0] in others) or x[0] in pn for x in pgs)

    def same_api_other_op(mid, op, a):
        """refine_drop.tsv の行で、action 名がこのモデルの別 operation の名前で、action 表のリンクがモデル自身の名前空間の
        その operation のページを指すか（= SAR 自身がその別 operation の権限として示している）。"""
        p, _, n = a.partition(':')
        if (mid, op, a) not in DROP or n == op or mid not in owners.get(n, ()) or p not in sar or n not in sar[p]['links']:
            return False
        own = NS.get(mid, set())
        # 2026-12-17（gen84）: 名前空間の無いモデル（sso-oidc）では、リンク先が同じ名前の operation のページ（API_<n>.html）で
        # あることだけを確かめる（md_ops.refine も名前空間の無いモデルで行の action を外す。sso-oidc CreateToken の行）
        return any(x and (x[0] in own if own else True) and x[1] == n for x in (page_of(u) for u in sar[p]['links'][n]))

    def unattributable(mid, op, a):
        """gen97（PR #3280、Lex V1 StartImport）: 項目が別 API の operation ページへのリンクで矛盾する action を持ち
        （= 節が複数 API の同名 operation を畳んでいると full.md のリンクで示されている）、この action のリンクが operation
        ページでなく、prefix が同じ複数の節のうち、この operation をこのモデルに割り当てる節の action 表には無く、同じ
        prefix の別の節の action 表にだけあるか。prefix の違う action（iam:PassRole 等）は対象外。"""
        p, _, n = a.partition(':')
        if not UNATTR_RULE or len(SECS.get(p, [])) < 2 or p not in sar:
            return False
        if any(page_of(u) for u in sar[p]['links'].get(n, [])):
            return False
        if not any(contradicted(mid, op, b) for b in entry_acts.get((mid, op), []) if b != a):
            return False
        own = [sc for sc in SECS[p] if any(o == op and (set(sdk) & set(boto[mid]) if sdk else p in keys[mid])
                                           for o, sdk, _al in sc[2])]
        if not own or any(n in sc[1] for sc in own):
            return False
        return any(n in sc[1] for sc in SECS[p] if sc not in own)

    def dropped(mid, op, acts):
        """V4: 節がこのモデルの operation に列挙し、矛盾するリンクも無いのに表示されていない action。"""
        return [f'V4 `{a}` is listed by the entry of `{op}` and not contradicted, but it is not shown'
                for a in entry_acts.get((mid, op), []) if a not in (acts or []) and not contradicted(mid, op, a)
                and not same_api_other_op(mid, op, a) and not unattributable(mid, op, a)]

    def check(mid, op, acts):
        probs = []
        for a in acts:
            p, _, n = a.partition(':')
            if p not in sar or n not in sar[p]['links']:
                probs.append(f'V1 `{a}` is not in the actions table of `{p}`')
                continue
            entry = any(o == op and a in al and (set(sdk) & set(boto[mid]) if sdk else pp in keys[mid])
                        for pp, s in sar.items() for o, sdk, al in s['ops'])
            pgs = [x for x in (page_of(u) for u in sar[p]['links'][n]) if x]
            own = NS.get(mid, set())
            # リンクだけが根拠の action は、prefix がモデル自身のものか、その prefix の節の「API operations available for this
            # service」が同じ API Reference のディレクトリを指すときだけ認める（opsworks:RegisterInstance が Cloud Map の
            # ページを指す等の SAR のリンクの誤りを通さない）
            link = any(x[0] in own and x[1] == op and (p in ownp[mid] or x[0][0] in sar[p]['refs']) for x in pgs)
            if not entry and not link:
                probs.append(f'V2 `{a}`: no entry of `{op}` for this client lists it and its link is not this operation')
            others = set().union(*[NS.get(x, set()) for x in owners[op] - {mid}]) if owners[op] - {mid} else set()
            # 2026-12-13（#2889）: data/refine_explicit.tsv の行は、full.md に SDK client がこのモデルの名前だけの項目
            # （畳まれていない項目）があり、その項目がこの action を列挙するときだけ V3 を外す（行だけでは外さない）
            # gen97: 帰属できない action（unattributable）を表示していれば NG（PR #3280 の Lex V1 StartImport）
            if unattributable(mid, op, a):
                probs.append(f'V5 `{a}` is defined only in the actions table of another section of `{p}` and the entry '
                             'of this operation is proven by links to merge several APIs, so it cannot be attributed')
                continue
            explicit = (mid, op, a) in ALLOW and any(
                o == op and a in al and sdk and set(sdk) <= set(boto[mid]) for _pp, s in sar.items() for o, sdk, al in s['ops'])
            if explicit:
                continue
            if n == op and p in ownp[mid] and any(
                    x[1] == op and x[0] in NS.get(m2, set()) and (m2, p) in ADDDROP for x in pgs for m2 in owners[op] - {mid}):
                continue
            if own and pgs and not any(x[0] in own for x in pgs) and any(x[0] in others for x in pgs):
                probs.append(f'V3 `{a}`: the actions table links it to {", ".join(sorted({x[1] for x in pgs}))} of another API')
        return probs

    def pinned(g):
        probs = []
        want = {('s3-control', 'PutPublicAccessBlock'): ['s3:PutAccountPublicAccessBlock'],
                ('s3', 'PutPublicAccessBlock'): ['s3:PutBucketPublicAccessBlock']}
        for k, v in want.items():
            if k in g and g[k][0] != v:
                probs.append(f'PIN {k[0]} {k[1]}: {g[k][0]} != {v}')
        # gen119: Q Apps の Tag 系は qapps:<名前> を示し、Q Business の Tag 系に qapps: の action を載せない（SAR の action 表が
        # qapps:TagResource 等を Q Business のページへリンクしている）
        for o in ('TagResource', 'UntagResource', 'ListTagsForResource'):
            if ('qapps', o) in g and g[('qapps', o)][0] != [f'qapps:{o}']:
                probs.append(f'PIN qapps {o}: {g[("qapps", o)][0]} != [qapps:{o}]')
            if ('qbusiness', o) in g and any(a.startswith('qapps:') for a in (g[('qbusiness', o)][0] or [])):
                probs.append(f'PIN qbusiness {o}: has a qapps: action {g[("qbusiness", o)][0]}')
        for o in ('PutBucketLifecycleConfiguration', 'PutBucketPolicy', 'PutBucketReplication', 'PutBucketTagging',
                  'PutBucketVersioning'):
            k = ('s3-control', o)
            if k in g and any(a.startswith('s3:') for a in (g[k][0] or [])):
                probs.append(f'PIN s3-control {o}: has an s3: action {g[k][0]}')
        return probs

    bad = collections.Counter()
    n_map = n_nl = 0
    shown = []
    for (mid, op), (acts, f, ln) in sorted(got.items()):
        for x in dropped(mid, op, acts):
            bad[mid] += 1
            if len(shown) < 40:
                shown.append(f'{os.path.relpath(f, root)}:{ln} `{op}`: {x}')
        if acts is None:
            n_nl += 1
            continue
        n_map += len(acts)
        for x in check(mid, op, acts):
            bad[mid] += 1
            if len(shown) < 40:
                shown.append(f'{os.path.relpath(f, root)}:{ln} `{op}`: {x}')
    pp = pinned(got)
    print('namespaces: models', len(NS), 'with none', sum(1 for r in rows if not NS.get(r['id'])),
          '| s3', sorted(NS.get('s3', ())), '| s3-control', sorted(NS.get('s3-control', ())))
    print('operations with IAM actions', len(got) - n_nl, 'mapped actions', n_map, 'not listed', n_nl)
    # V3 は名前空間の無いモデルでは判定できない（その数を出す）
    nons = {mid for mid, _ in got if not NS.get(mid)}
    print('models without a namespace (V3 not applicable):', len(nons), '| their mapped actions',
          sum(len(v[0] or []) for k, v in got.items() if k[0] in nons))
    for x in shown:
        print('NG', x)
    for x in pp:
        print('NG', x)
    print('findings', sum(bad.values()) + len(pp), 'by model', dict(bad.most_common()))
    rc = 1 if (bad or pp) else 0
    if selftest:
        g2 = dict(got)
        for o, old in (('PutPublicAccessBlock', ['s3:PutBucketPublicAccessBlock']), ('PutBucketTagging', ['s3:PutBucketTagging'])):
            k = ('s3-control', o)
            if k not in g2:
                print('self-test: s3-control', o, 'not in the tree')
                rc = 1
                continue
            g2[k] = (old,) + g2[k][1:]
            v3 = [x for x in check('s3-control', o, old) if x.startswith('V3')]
            print(f'self-test old mapping {o} -> {old}: V3', 'NG as expected' if v3 else 'PASSED (bad)')
            rc |= 0 if v3 else 1
        # V1 / V2 は実データでは発火しなかったので、メモリ上の負の例で確かめる
        for lab, acts_, rule in (('nonexistent action', ['s3:NoSuchActionForSelfTest'], 'V1'),
                                 ('real but unrelated action', ['s3:GetObject'], 'V2')):
            hit = [x for x in check('s3-control', 'PutPublicAccessBlock', acts_) if x.startswith(rule)]
            print(f'self-test {lab} {acts_}: {rule}', 'NG as expected' if hit else 'PASSED (bad)')
            rc |= 0 if hit else 1
        # V4: 矛盾していない action を落とした例（s3-control PutBucketReplication の iam:PassRole を外す）
        k = ('s3-control', 'PutBucketReplication')
        if k in got and got[k][0] and 'iam:PassRole' in got[k][0]:
            v4 = dropped('s3-control', 'PutBucketReplication', [a for a in got[k][0] if a != 'iam:PassRole'])
            print('self-test dropped uncontradicted iam:PassRole: V4', 'NG as expected' if v4 else 'PASSED (bad)')
            rc |= 0 if v4 else 1
            # refine_drop.tsv の行があっても、action 名がこのモデルの別 operation でなければ V4 を外さない（行だけでは外さない）
            DROP.add(('s3-control', 'PutBucketReplication', 'iam:PassRole'))
            v4d = dropped('s3-control', 'PutBucketReplication', [a for a in got[k][0] if a != 'iam:PassRole'])
            DROP.discard(('s3-control', 'PutBucketReplication', 'iam:PassRole'))
            print('self-test refine_drop row for iam:PassRole (not an s3-control operation): V4',
                  'NG as expected' if v4d else 'PASSED (bad)')
            rc |= 0 if v4d else 1
        else:
            print('self-test V4: s3-control PutBucketReplication does not show iam:PassRole in this tree (bad)')
            rc |= 1
        # gen97: Lex V1 StartImport の帰属できない action（V2 の節にだけある lex:CreateCustomVocabulary 等）。規則を切ると
        # V4 が戻ること、規則があっても iam:PassRole（prefix が違う）と lex:TagResource（V1 の表にある）は外せないこと
        k = ('lex-model-building-service', 'StartImport')
        if k in got and got[k][0] is not None:
            global UNATTR_RULE
            UNATTR_RULE = False
            v4u = dropped(*k, got[k][0])
            UNATTR_RULE = True
            print('self-test unattributable rule off (lex-model-building-service StartImport): V4',
                  f'{len(v4u)} NG as expected' if len(v4u) == 3 else f'{len(v4u)} NG (bad)')
            rc |= 0 if len(v4u) == 3 else 1
            old_si = got[k][0] + ['lex:CreateCustomVocabulary', 'lex:CreateTestSet', 'lex:UpdateCustomVocabulary']
            v5 = [x for x in check(*k, old_si) if x.startswith('V5')]
            print('self-test gen96 mapping of StartImport (3 actions of the Lex V2 section shown): V5',
                  f'{len(v5)} NG as expected' if len(v5) == 3 else f'{len(v5)} NG (bad)')
            rc |= 0 if len(v5) == 3 else 1
            v4k = dropped(*k, [a for a in got[k][0] if a not in ('iam:PassRole', 'lex:TagResource')])
            print('self-test dropping iam:PassRole and lex:TagResource from StartImport: V4',
                  f'{len(v4k)} NG as expected' if len(v4k) == 2 else f'{len(v4k)} NG (bad)')
            rc |= 0 if len(v4k) == 2 else 1
        else:
            print('self-test unattributable: lex-model-building-service StartImport not in the tree (bad)')
            rc |= 1
        # リンクだけが根拠で、別の API Reference の prefix の action（SAR のリンクの誤り）を V2 で NG にする
        if ('servicediscovery', 'RegisterInstance') in got:
            v2 = [x for x in check('servicediscovery', 'RegisterInstance', ['opsworks:RegisterInstance']) if x.startswith('V2')]
            print('self-test link-only action of another API reference (opsworks:RegisterInstance on servicediscovery):',
                  'V2 NG as expected' if v2 else 'PASSED (bad)')
            rc |= 0 if v2 else 1
        pp2 = pinned(g2)
        print('self-test pinned checks on the old mapping:', len(pp2), 'NG', 'as expected' if len(pp2) >= 2 else '(bad)')
        rc |= 0 if len(pp2) >= 2 else 1
    sys.exit(rc)


if __name__ == '__main__':
    main()
