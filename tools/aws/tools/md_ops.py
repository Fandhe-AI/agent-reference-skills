#!/usr/bin/env python3
"""公開物に載せる operation → IAM action 対応と boto3 名を、SAR の Markdown と botocore 1.44.15 だけから作る（2026-12-01）。

ユーザー決定 6（aws-skills-phase0.md「試行前のユーザー決定」）: SAR JSON はライセンス記載が無いため手元の照合だけに使い、
公開物は SAR の Markdown（CC-BY-SA-4.0）・api-models-aws（Apache-2.0）・botocore 1.44.15（Apache-2.0）から作る。
このモジュールは SAR JSON を読まない（引数にも取らない）。JSON との差の件数は sar_json_counts.py が別に数える。

呼び出し元: gen_ops.py（operation ページの「IAM actions:」「boto3:」行）、gen_iam.py（prefix ごとの operation 表）、
sar_json_counts.py（同じ対応を JSON と比べる）。

operation → IAM action（SAR Markdown の「API operations defined by <service>」節の項目）:
- 項目に「SDK client:」があれば、その client 名を boto3 名（services.tsv の cli 列から gen_ops.boto_for で戻した名前）に
  持ち、かつその operation を持つモデルに割り当てる。
- 無ければ、節の prefix をモデルの arnNamespace / sigv4 / endpointPrefix / boto3 名のどれかに持ち、かつその operation を
  持つモデルに割り当てる。複数のモデルが該当すれば全部に割り当てる（MULTI に記録）。
- どのモデルにも割り当たらない項目は捨てる（UNRESOLVED に記録）。operation 名だけで推測して割り当てる変種（以前の A2）は
  JSON との照合で正誤を確かめられない対応を足すため使わない。

boto3 名: botocore 1.44.15 の data/<client>/<version>/service-2.json(.gz) の operations にその operation があれば
xform_name(op, '_')（gen_ops.xform。botocore の正規表現と _xform_cache の写し）。client のディレクトリはモデルの boto3 名で、
metadata.serviceId がモデルの sdkId と一致することを確かめる（models.py が cli 列を作ったときと同じ突合）。"""
import os, re, csv, json, gzip, collections, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sar_md import parse  # noqa: E402

# 2026-12-17（gen85、PR #3063 の Codex P0）: data/added_drop.tsv の (モデル, prefix)。衝突なしの同名 action の追加のうち、
# その prefix の action は足さない（dynamodb の GetItem 等に dax:GetItem 等。SAR の action 表は DAX の action を DynamoDB の
# operation ページへリンクするが、DAX のアクセス制御は DynamoDB と別）。外した action は ADD_DROPPED に残し、Notes に書く
ADD_DROP = {}       # (モデル, prefix) -> data/added_drop.tsv の行
ADD_DROPPED = {}    # (モデル, operation) -> [(外した action, リンク)]
UNATTR = {}       # gen97: (モデル, operation) -> [(帰属できず外した action, [この節の題名], [(定義している別の節の題名, アンカー, リンク)])]
DROPPED = set()   # data/refine_drop.tsv の (モデル, operation)。gen_ops.refined_note が別 operation の権限だと書き添える
BOTOCORE_VER = '1.44.15'
BOTOCORE_TAG_OBJ = '5fcd9d76a0711fdd02f93b0a402971921fdc2d9d'   # refs/tags/1.44.15 の tag object
BOTOCORE_COMMIT = 'ba3471b9469e977642d72aea8df476b4dd26b2d1'    # その tag object が指す commit（git/tags API で確認）
SAR_MD_URL = 'https://docs.aws.amazon.com/service-authorization/latest/reference/full.md'
SAR_MD_DATE = '2026-12-01'


def model_keys(row, boto):
    return {row['arnNamespace'], row['sigv4'], row['endpointPrefix']} | set(boto)


def opmap(md, rows, mops, boto_of):
    """(model id, op) -> [action ...]（md の出現順）、(model id) -> {prefix ...}（その対応が載っている節の prefix）。
    md は sar_md.parse の結果、mops は model id -> {op}、boto_of は model id -> [boto3 名]。"""
    auth = collections.defaultdict(list)
    pref = collections.defaultdict(set)
    stat = collections.Counter()
    keys = {r['id']: model_keys(r, boto_of[r['id']]) for r in rows}
    for p, svc in md.items():
        for op, sdk, acts in svc['opitems']:
            if sdk:
                t = [mid for mid in mops if set(boto_of[mid]) & set(sdk) and op in mops[mid]]
            else:
                t = [mid for mid in mops if p in keys[mid] and op in mops[mid]]
            stat['items'] += 1
            if not t:
                stat['unresolved'] += 1
                continue
            stat['multi' if len(t) > 1 else 'unique'] += 1
            for mid in t:
                for a in acts:
                    if a not in auth[(mid, op)]:
                        auth[(mid, op)].append(a)
                pref[mid].add(p)
    return auth, pref, stat


def refine(md, rows, mops, boto_of, auth, sections=None):
    """opmap の対応を、SAR Markdown の action 表のリンク（op_links.link_of）で検証して直す（2026-12-02、試行 PR #1487 の P0）。

    背景: SAR の「API operations defined by」節は operation を名前で畳んでいる。例えば s3 と s3control の
    PutPublicAccessBlock / PutBucketTagging は同じ action の並び（s3:PutBucketPublicAccessBlock / s3:PutBucketTagging）で
    両方の SDK client に載る（SAR JSON でも 1 つの Operation に SDK [s3, s3control]）。一方、同じ SAR の action 表では
    s3:PutBucketPublicAccessBlock のリンク先は S3 の API_PutPublicAccessBlock.html、S3 Control の
    API_control_PutPublicAccessBlock.html にリンクしているのは s3:PutAccountPublicAccessBlock で、Outposts 専用の
    API_control_PutBucketTagging.html は s3-outposts:PutBucketTagging。opmap は SDK client で正しくモデルへ割り当てているが、
    節の action の並びそのものが別 API の同名 operation のものだった（根本原因）。

    規則（推測で足さない）:
    - NS(m): 全モデルの中で m にしか無い operation 名のページ（op_links.link_of）へ action 表のリンクが向いている数を
      名前空間キーごとに数え、2 以上のものの集合（モデル m 自身の API Reference の名前空間）。
    - 衝突 C: (m, o) の action のうち、リンク先が operation ページで、その名前空間が NS(m) に無く、(a) 同名 o のページで
      o を持つ他のモデル x の NS(x) にあるもの、または (b) 節の同じ項目が畳まれた相手のモデル x の NS(x) にあるもの
      （= 別 API の operation の権限として SAR 自身が示している action。s3control の DeleteBucketTagging -> s3:PutBucketTagging
      は (b)）。
      NS(m) が空のモデル（docdb / neptune 等、自分の API ページへのリンクを持たない）は判定できないので衝突にしない。
    - 明示のリンク E: リンク先が (ns, o) で、ns が NS(m) にあり、o を持つ他のどのモデルの NS にも無い action（SAR の action 表の順）。
    - C があれば C だけを外し（節のほかの action は残す）、E を足す。残りが空なら「not listed」（推測しない）。
      2026-12-02 の再レビュー（#1487 P0-1）までは C があると節の項目を全部外していた。
    - C が無ければ節のとおりに載せ、E のうち action 名が operation 名と同じものを足す（節に無い s3express:TagResource 等）。
    返り値: (検証後の対応, {(m, o): (節の action, [(衝突した action, そのリンク先 URL のリスト)], [(足した action, リンク先 URL)])}, NS,
    {(m, o): [(衝突なしで足した同名の action, リンク先 URL)]})。"""
    # 2026-12-18（gen97、PR #3280 の指摘 = Lex V1 StartImport に lex:CreateCustomVocabulary / lex:CreateTestSet /
    # lex:UpdateCustomVocabulary）: sections（sar_md.parse_sections の結果）を渡すと、リンクで衝突 C が証明された項目
    # （= 節が複数 API の同名 operation を畳んでいる）に限り、帰属できない action も外す（UNATTR に記録）。帰属できない
    # action: リンク先が operation ページでなく、prefix が同じ複数の節のうち、この operation をこのモデルに割り当てている
    # 節の action 表には無く、同じ prefix の別の節の action 表にだけある action（Lex V1 の節の項目は、V2 の節にしか無い
    # action を lexv2 のページへの絶対 URL で並べる）。refine_drop.tsv の行だけの C は証明にしない。prefix が違う action
    # （iam:PassRole 等）は対象外
    sys.path.insert(0, HERE)
    from op_links import link_of
    keys = {r['id']: model_keys(r, boto_of[r['id']]) for r in rows}
    group = collections.defaultdict(set)
    items = []
    # 2026-12-13（#2889 の Codex P0 = bedrock-agent-runtime の ListTagsForResource / TagResource / UntagResource）:
    # data/refine_explicit.tsv の (モデル, operation, action) は衝突にしない。SAR の節がその operation を SDK client = そのモデル
    # だけの項目（畳まれていない項目）で示し、action 表のリンクだけが別 API（Bedrock の API_TagResource.html 等）を指す
    # 共有の action。以前は bedrock:CallWithBearerToken だけが残っていた。規則として一般化すると #1487 の s3-control の
    # 対応（PutPublicAccessBlock 等、SAR の節が別 API の action を並べている）まで戻るため（2026-12-13 の計測で 78 operation
    # が変わり、うち s3-control 18 件）、行で個別に許す。行は明示の項目にその action があることを確かめ、無ければ止める
    explicit = collections.defaultdict(set)   # (m, o) -> 明示の項目（SDK client がそのモデルだけ）にある action
    for p, svc in md.items():
        for op, sdk, acts in svc['opitems']:
            t = [mid for mid in mops if (set(boto_of[mid]) & set(sdk) if sdk else p in keys[mid]) and op in mops[mid]]
            items.append((p, op, acts, t))
            group[(p, op)] |= set(t)
            if sdk and len(t) == 1 and set(sdk) <= set(boto_of[t[0]]):
                explicit[(t[0], op)] |= set(acts)
    allow = set()
    ap = os.path.join(os.path.dirname(HERE), 'data', 'refine_explicit.tsv')
    if os.path.exists(ap):
        for i, r in enumerate(csv.DictReader(open(ap, encoding='utf-8'), delimiter='\t'), 2):
            if r['action'] not in explicit[(r['model'], r['operation'])]:
                raise SystemExit(f'refine_explicit.tsv:{i}: {r["action"]} is not in an explicit SDK-client item of '
                                 f'{r["model"]} {r["operation"]}')
            allow.add((r['model'], r['operation'], r['action']))

    # 2026-12-14（#2937 の Codex P0）: data/refine_drop.tsv の (モデル, operation, action) は、節の項目に並んでいても
    # この operation の権限ではないので外す（同じ API の別 operation の権限が SAR の項目に畳まれて並ぶもの。ses の SendEmail に
    # ses:SendRawEmail / ses:SendTemplatedEmail。action 名が同じモデルの別 operation の名前で、その operation のページへ
    # action 表がリンクし、その operation 自身のページにも載っている）。一般規則にすると TagResource や iam:PassRole のような
    # 依存する権限（1700 operation）まで外れるため行で個別に許す。行は節の項目にその action があることを確かめる
    ap2 = os.path.join(os.path.dirname(HERE), 'data', 'added_drop.tsv')
    if os.path.exists(ap2):
        for i, r in enumerate(csv.DictReader(open(ap2, encoding='utf-8'), delimiter='\t'), 2):
            src = os.path.join(os.path.dirname(HERE), 'data', 'errata-src',
                               r['url'].split('https://docs.aws.amazon.com/', 1)[-1].replace('.html', '.md').replace('/', '__'))
            if not (os.path.exists(src) and r['quote'] in open(src, encoding='utf-8').read()):
                raise SystemExit(f'added_drop.tsv:{i}: quote not found in the saved page {src}')
            ADD_DROP[(r['model'], r['prefix'])] = r
    drop = set()
    dp = os.path.join(os.path.dirname(HERE), 'data', 'refine_drop.tsv')
    if os.path.exists(dp):
        for i, r in enumerate(csv.DictReader(open(dp, encoding='utf-8'), delimiter='\t'), 2):
            if r['action'] not in auth.get((r['model'], r['operation']), []):
                raise SystemExit(f'refine_drop.tsv:{i}: {r["action"]} is not in the entry of {r["model"]} {r["operation"]}')
            if r['action'].partition(':')[2] not in mops[r['model']] or r['action'].partition(':')[2] == r['operation']:
                raise SystemExit(f'refine_drop.tsv:{i}: {r["action"]} is not the name of another operation of {r["model"]}')
            drop.add((r['model'], r['operation'], r['action']))

    def lks(a):
        """action の全リンクのうち operation ページのもの（同名 action が複数の節にある prefix は節ごとに 1 つ）。"""
        pp, _, n = a.partition(':')
        ent = md[pp]['actions'].get(n) if pp in md else None
        return [k for k in (link_of(u) for u in (ent or {}).get('doc_urls', [])) if k]
    owners = collections.defaultdict(set)     # operation 名 -> それを持つモデル
    for mid, ops in mops.items():
        for o in ops:
            owners[o].add(mid)
    # NS(m): 全モデルで m にしか無い operation 名について、action 表のリンクがその名前のページを指していれば m の票とし、
    # 票が 2 以上の名前空間。「API operations defined by」節は使わない（節は operation 名で畳まれているうえ、cloudwatch の
    # TagResource に oam:TagResource のように別 API の action も入るため、節から数えると名前空間が混ざる）
    own_pfx = collections.defaultdict(set)   # モデルの operation を節に載せている prefix と、モデルの arnNamespace 等
    for p, op, acts, t in items:
        for mid in t:
            own_pfx[mid].add(p)
    for mid in mops:
        own_pfx[mid] |= keys[mid]

    # 票は、action の prefix がそのモデル自身の prefix（own_pfx）のときだけ数える（2026-12-02: モデルの無い panorama の
    # DescribePackage 等のページが、同名 operation を持つ唯一のモデル codeartifact の名前空間に数えられていた）
    votes = collections.defaultdict(collections.Counter)
    for pp, svc in md.items():
        for n, ent in svc['actions'].items():
            for k in (link_of(u) for u in ent.get('doc_urls', [])):
                if k and len(owners.get(k[1], ())) == 1:
                    m1 = next(iter(owners[k[1]]))
                    if pp in own_pfx[m1]:
                        votes[m1][k[0]] += 1
    NS = collections.defaultdict(set, {m: {ns for ns, c in v.items() if c >= 2} for m, v in votes.items()})
    by_link = collections.defaultdict(list)   # (名前空間キー, operation 名) -> [(action, リンク URL)]（SAR の節の順）
    for pp, svc in md.items():
        for n, ent in svc['actions'].items():
            for u in ent.get('doc_urls', []):
                k = link_of(u)
                if k and f'{pp}:{n}' not in [a for a, _ in by_link[k]]:
                    by_link[k].append((f'{pp}:{n}', u))
    coll = collections.defaultdict(set)      # (m, o) -> 同じ節で同じ operation 名が割り当たった他のモデル（畳まれた項目）
    for (p, op), ms in group.items():
        if len(ms) > 1:
            for mid in ms:
                coll[(mid, op)] |= ms - {mid}
    # gen97: (m, o, prefix) -> (この operation を m に割り当てている節のアンカーの集合, その節の action 表の action 名の集合,
    # 節の題名)。prefix が 2 節以上のものだけ
    own_tab = {}
    for pa, secl in (sections or {}).items():
        if len(secl) < 2:
            continue
        for t_, an_, s_ in secl:
            for op_, sdk_, _acts in s_['opitems']:
                for mid in mops:
                    if op_ in mops[mid] and (set(boto_of[mid]) & set(sdk_) if sdk_ else pa in keys[mid]):
                        a0, n0, t0 = own_tab.get((mid, op_, pa), (set(), set(), []))
                        own_tab[(mid, op_, pa)] = (a0 | {an_}, n0 | set(s_['actions']), t0 + ([t_] if t_ not in t0 else []))
    def refdir(u):
        return re.sub(r'[^/]*$', '', u.split('#')[0])

    def same_ref(mid, a, u):
        """衝突なしで足す action の prefix が、モデル自身のもの（節・arnNamespace 等）か、その prefix の節の
        「API operations available for this service」がリンク先と同じ API Reference のディレクトリを指すとき True。
        2026-12-02（advisor 点検）: リンクだけを根拠に足すと、opsworks:RegisterInstance が Cloud Map のページを指す、
        panorama:* が CodeArtifact のページを指す等の SAR のリンクの誤りを載せてしまうため。s3express / s3-outposts（AmazonS3/latest/API/）、
        cloudformation（cloudcontrolapi）、dax（amazondynamodb/latest/APIReference/）は通る。
        ただし gen85 から dynamodb / dax は data/added_drop.tsv で足さない（DAX のアクセス制御は DynamoDB と別）"""
        p = a.partition(':')[0]
        if p in own_pfx[mid]:
            return True
        return refdir(u) in {refdir(x) for x in md.get(p, {}).get('api_refs', [])}
    out, changes, added = {}, {}, {}
    for mid in sorted(mops):
        for op in sorted(mops[mid]):
            acts = auth.get((mid, op), [])
            others = owners[op] - {mid}
            other_ns = set().union(*[NS[x] for x in others]) if others else set()
            coll_ns = set().union(*[NS[x] for x in coll[(mid, op)]]) if coll[(mid, op)] else set()
            C = []
            if NS[mid]:
                for a in acts:
                    if (mid, op, a) in allow:
                        continue
                    if (mid, op, a) in drop:
                        C.append(a)
                        continue
                    ks = lks(a)
                    # gen119: 同名 operation のページへのリンクが、その prefix を data/added_drop.tsv で足さない相手のモデルの名前空間を
                    # 指すだけなら、自モデルの prefix の同名 action は衝突にしない（qapps:TagResource -> Q Business のページ）
                    pa_, _, na_ = a.partition(':')
                    if na_ == op and pa_ in own_pfx[mid] and any(
                            k[1] == op and k[0] in NS[x] and (x, pa_) in ADD_DROP for k in ks for x in others):
                        continue
                    # どれか 1 つのリンクが m 自身の名前空間なら、m の operation の権限として SAR が示している（衝突しない）。
                    # リンクが API の operation ページでない action（iam:PassRole、s3express:* の一部等）も衝突にしない
                    if not ks or any(k[0] in NS[mid] for k in ks):
                        continue
                    # 同名 operation の別 API のページ、または（畳まれた項目では）畳まれた相手の API の任意の operation ページ
                    # （s3control の DeleteBucketTagging -> s3:PutBucketTagging は S3 の PutBucketTagging のページ。
                    # S3 の DeleteBucketTagging の対応がそのまま写っている）
                    if any((k[1] == op and k[0] in other_ns) or k[0] in coll_ns for k in ks):
                        C.append(a)
            else:
                # 2026-12-17（gen84）: 名前空間の票が無いモデル（sso-oidc）でも refine_drop.tsv の行は外す（wave 1 の #1784 /
                # #1786 で main を手で直した sso-oidc CreateToken -> sso-oauth:CreateTokenWithIAM を生成器へ移した）
                C = [a for a in acts if (mid, op, a) in drop]
            E = list(dict.fromkeys(au for ns in sorted(NS[mid] - other_ns) for au in by_link.get((ns, op), [])))
            if sections and any((mid, op, a) not in drop for a in C):
                U = []
                for a in acts:
                    if a in C or (mid, op, a) in allow or lks(a):
                        continue
                    pa, _, na = a.partition(':')
                    own_t = own_tab.get((mid, op, pa))
                    if own_t is None or na in own_t[1]:
                        continue
                    oth = [(t_, an_, s_['actions'][na].get('doc_url', '')) for t_, an_, s_ in sections.get(pa, [])
                           if an_ not in own_t[0] and na in s_['actions']]
                    if oth:
                        U.append((a, own_t[2], oth))
                if U:
                    UNATTR[(mid, op)] = U
                    C = C + [a for a, _t, _o in U]
            if C:
                # 2026-12-02（#1487 の再レビュー P0-1）: 衝突した action だけを外し、節のほかの action（iam:PassRole 等、
                # 別 API のページを指していないもの）は残す。そのうえで明示のリンク E を足す
                res = [a for a in acts if a not in C]
                res += [a for a, _ in E if a not in res]
                out[(mid, op)] = res
                changes[(mid, op)] = (list(acts), [(a, md[a.partition(':')[0]]['actions'][a.partition(':')[2]]['doc_urls'])
                                                   for a in C], [(a, u) for a, u in E if a not in acts])
                continue
            # 衝突が無いときも、action 表がこの operation 自身のページへリンクし、action 名が operation 名と同じ action は足す
            # （s3-control の TagResource -> s3express:TagResource（API_control_TagResource.html）。節には載っていない）。
            # 名前の違うものは足さない（cloudformation:ListStackInstances が ListStackSets のページを指す等、SAR のリンクの
            # 誤りが混じるため。2026-12-02 の計測で 681 件が同名、71 件が別名）
            add = [(a, u) for a, u in E if a.partition(':')[2] == op and a not in acts and same_ref(mid, a, u)]
            if any((mid, a.partition(':')[0]) in ADD_DROP for a, _u in add):
                ADD_DROPPED[(mid, op)] = [(a, u) for a, u in add if (mid, a.partition(':')[0]) in ADD_DROP]
                add = [(a, u) for a, u in add if (mid, a.partition(':')[0]) not in ADD_DROP]
            if add:
                added[(mid, op)] = add
            if acts or add:
                out[(mid, op)] = list(acts) + [a for a, _ in add]
    DROPPED.update((m, o) for m, o, _a in drop)
    unused = [k for k in ADD_DROP if not any(m == k[0] for m, _o in ADD_DROPPED)]
    if unused:
        raise SystemExit(f'added_drop.tsv rows not used: {unused}')
    return out, changes, NS, added


class Botocore:
    """botocore 1.44.15 の data ディレクトリ（wheel を展開したもの。tag の raw と sts / lambda で一致を確認済み）。"""

    def __init__(self, data_dir):
        self.d = data_dir
        self.cache = {}

    def service(self, client, version=None):
        """(version, operations の集合, serviceId, 相対パス) か None。version が無い・合わないときは最新の版。"""
        key = (client, version)
        if key in self.cache:
            return self.cache[key]
        cd = os.path.join(self.d, client)
        res = None
        if os.path.isdir(cd):
            vers = sorted(v for v in os.listdir(cd) if os.path.exists(os.path.join(cd, v, 'service-2.json.gz'))
                          or os.path.exists(os.path.join(cd, v, 'service-2.json')))
            v = version if version in vers else (vers[-1] if vers else None)
            if v:
                p = os.path.join(cd, v, 'service-2.json.gz')
                j = json.load(gzip.open(p, 'rt', encoding='utf-8')) if os.path.exists(p) else \
                    json.load(open(os.path.join(cd, v, 'service-2.json'), encoding='utf-8'))
                res = (v, set(j['operations']), j['metadata'].get('serviceId'), f'botocore/data/{client}/{v}/service-2.json')
        self.cache[key] = res
        return res


def load_md(full_md):
    return parse(open(full_md, encoding='utf-8').read())
