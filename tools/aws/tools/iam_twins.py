#!/usr/bin/env python3
"""iam-actions ページの fence 用に、サービス自身の docs にある IAM ポリシー例を選ぶ（ユーザー決定 7、2026-12-01）。

ユーザー決定 7: iam-actions ページの fence は、そのサービス自身の docs のポリシー例を `Snippet taken from <URL>` で借りる。
見つからないサービスに限り fence の有無を免除する（aws-* の iam-actions ページのみ）。

「サービス自身の docs」の定義（このスクリプトの規則）: SAR Markdown の prefix の節にある「Learn how to secure this service
and its resources by [using IAM](<URL>)」のリンク先と、そのページと同じ doc set（URL の `https://docs.aws.amazon.com/<a>/latest/<b>/`
まで）にあるページ。1 段目はそのリンク先の Markdown twin（.html -> .md）、2 段目は 1 段目からのリンクのうち文字列か URL に
example と policy / iam を含み、同じ doc set にあるものを先頭から MAX2 本まで。他サービスの docs にある例は使わない。

取得はこのスクリプトではしない（fetch_twins.sh が curl で行い、manifest.tsv に URL・HTTP code・実効 URL・Content-Type・
sha256 を書く）。取得した twin は信頼しないデータとして読むだけ。

使い方:
  python3 -I iam_twins.py plan  <sar full.md> <out plan.tsv> <out fetch1.tsv>
  python3 -I iam_twins.py links <plan.tsv> <twin dir> <manifest.tsv> <out links.tsv> <out fetch2.tsv>
  python3 -I iam_twins.py pick  <plan.tsv> <links.tsv> <twin dir> <manifest.tsv> <out picks.tsv> <out no-example.txt>
選ぶ fence: 行頭（インデント無し）の ``` で始まり、本文が JSON として読めて "Statement" を持ち、Action（または NotAction）に
"<prefix>:" で始まる値を持つもの。候補ページはサービス自身の docs（下の定義）と IAM User Guide の twin 全部（llms.txt から取得。
試行 1 の追補、2026-12-01、コーディネーター指示）。Action に持つ fence を NotAction だけのものより優先し、その中で本文の行数が
最も少ないもの、同じなら行末空白の無いもの、次に直前が "**Output:**"（実行結果）でないもの、次にサービス自身の docs、最後に候補の
順・出現順。IAM User Guide の full.md（全体を 1 ファイルにした twin）は候補にしない。ただし secret_gate.allowlisted_only が通らない fence（ARN の
":secret:" 等で秘密情報ゲートが反応するもの。2026-12-01 に odb の例で 1 件）は飛ばして次の候補を使う。picks.tsv: prefix / URL（実効 URL）/ 開始行 / 終了行 /
ファイル（twin dir からの相対）/ sha256 / origin（own | iam-ug）/ matched_in（Action | NotAction）/ retrieved（manifest.tsv の取得日。
gen_iam.py が出典行の取得日に使う。2026-12-14 追加）。行番号は fence の本文（``` の行を除く）の 1 始まりの範囲。

2026-12-14（PR #2930 の Codex P1 x2）: pick に --extra-links <tsv>（links.tsv と同じ列 prefix / parent / url）を足した。1 段目の
twin からリンクされていないが、同じ doc set（SAR の "using IAM" リンク先と同じ docs.aws.amazon.com/<a>/latest/<b>/）にあり
その prefix のポリシー例を載せるページを、サービス自身の docs の候補として明示する（data/iam-twins/links-extra.tsv。rds-data:
Aurora User Guide data-api.access、rds-db: RDS User Guide UsingWithRDS.IAMDBAuth.IAMPolicy）。doc set が parent と違う行は止める。
取得は fetch_twins.sh（RETRIEVED=<取得日>）で manifest.tsv と tw/ に追記する。

2026-12-14（PR #2960 の Codex P0 x3）: pick に --exclude-fences <tsv>（列 prefix / url / start / sha256 / reason）を足した。
公式の例そのものが動かない fence（appmesh: security_iam_id-based-policy-examples の "Create a mesh" の Resource が
arn:aws:appmesh:*:{{123456789012}}:CreateMesh で、SAR の mesh の ARN の形 mesh/${MeshName} に合わず何も許可しない）を
候補から外し、残りの候補から従来の順で選ぶ（差し替える例を手で選ばない）。url は実効 URL、start は fence の本文開始行、
sha256 は本文（``` の行を除く行を \n で連結）の sha256。どの fence にも当たらない行・sha256 の違う行は止める。
除いた fence は flagged.tsv には書かない（文脈の語で除いたものと区別する）。

2026-12-14（gen69、PR #2983 の Codex P1）: --extra-links に行がある prefix に限り、比べる順の先頭に「own か」を置く（own の
fence が 1 つでもあれば IAM User Guide の fence より先に選ぶ）。links-extra.tsv の行は「サービス自身の docs にその prefix の
ポリシー例がある」ことを示すため（AGENTS.md: iam-actions の例はサービス自身のドキュメントから）。行の無い prefix の順は従来どおり
（全 prefix に広げると cloudfront / ec2 / iam / logs / s3 の行も変わるため、今回は広げない）。sqs: SAR の "using IAM" リンク先
sqs-authentication-and-access-control の twin が 404、alias の index.md は HTML で、own の候補が 0 だった。"""
import sys, os, re, json, hashlib, csv
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from secret_gate import allowlisted_only  # noqa: E402

MAX2 = 6  # 2 段目に辿るリンクの上限（2 では sts / lambda / dynamodb が見つからなかったため 6 に。2026-12-01）
DOCSET = re.compile(r'^(https://docs\.aws\.amazon\.com/[^/]+/latest/[^/]+/)')


def twin(u):
    u = u.split('#')[0]
    if u.endswith('.html'):
        return u[:-5] + '.md'
    if u.endswith('/'):
        return u + 'index.md'
    return u if u.endswith('.md') else None


def fname(url):
    return hashlib.sha1(url.encode()).hexdigest()[:16] + '.md'


def manifest(path):
    m = {}
    if os.path.exists(path):
        for r in csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'):
            m[r['url']] = r
    return m


def usable(m, url):
    r = m.get(url)
    if not r or r['http_code'] != '200':
        return None
    if 'html' in r['content_type'].lower():  # -L の先で HTML を返したもの（以前 15.md に HTML が入った）は使わない
        return None
    return r


def fences(lines, indented=False):
    """``` の fence を (本文開始行, 本文終了行, 本文の行リスト) で返す（1 始まり、``` の行は含まない）。
    indented=True（--indented-fences の prefix だけ）は 0〜3 個の空白で字下げした fence も読み、本文は字下げごと返す。"""
    i = 0
    while i < len(lines):
        m = re.match(r'^( {0,3})(```+)\S*\s*$' if indented else r'^()(```+)\S*\s*$', lines[i])
        if not m:
            i += 1
            continue
        j = i + 1
        while j < len(lines) and lines[j].rstrip() != m.group(1) + m.group(2):
            j += 1
        yield i + 2, j, lines[i + 1:j]
        i = j + 1


def has_prefix_action(doc, p, keys=('Action', 'NotAction')):
    st = doc.get('Statement') if isinstance(doc, dict) else None
    if st is None:
        return False
    for s in st if isinstance(st, list) else [st]:
        if not isinstance(s, dict):
            continue
        for k in keys:
            v = s.get(k)
            for a in (v if isinstance(v, list) else [v]):
                if isinstance(a, str) and a.lower().startswith(p.lower() + ':'):
                    return True
    return False


mode = sys.argv[1]
# --alias <alias.tsv>: 1 段目の twin が 404 / HTML だったとき、.html を -L で辿った移転先の twin（resolve_html.sh の結果から作る）
# 広い例（Allow "<prefix>:*" / "*" を Resource "*" に付ける）は同じ tier の中で最後に回す（既定、2026-12-01 コーディネーター決定 2:
# より狭い例が無いときだけ広い例を使う）。--wildcard-first で旧来の順（行数優先）に戻す（比較用）
WILDCARD_LAST = '--wildcard-first' not in sys.argv
if not WILDCARD_LAST:
    sys.argv.remove('--wildcard-first')
# 問題のある・指摘対象のポリシーを示すための例は候補にしない（2026-12-01 コーディネーター決定 1）。
# EXCLUDE_PAGES はページ全体（Access Analyzer のポリシー検査の説明で、例はすべて検査の対象を示す）、FLAG_RE は fence の
# 直前の文脈（直前の h1〜h3 見出し・直前の fence・40 行のいずれか近い方まで）に一致したらその fence だけを除く
EXCLUDE_PAGES = ('/access-analyzer-reference-policy-checks.md',)
FLAG_RE = re.compile(r'\b(findings?|warnings?|overly permissive|not recommended|(?:do not|don\'t|don’t) recommend)\b', re.I)


def context(L, a):
    """fence（本文開始行 a、1 始まり）の直前の文脈。直前の h1〜h3 見出し・直前の fence・40 行のいずれか近い方まで。"""
    ctx = []
    for k in range(a - 3, max(a - 43, -1), -1):
        s = L[k]
        if s.startswith('```') or re.match(r'^#{1,3} ', s):
            break
        ctx.append(s)
    return list(reversed(ctx))


def flag_reason(L, a):
    """除いた例の理由として Notes に引く短い原文（gen_iam.py の "No policy example:" 行）。文脈の中で FLAG_RE に一致した
    最初の文をそのまま（リンクはテキストだけ、強調記号は外す）。一致が無い（ページ全体の除外）ときは直前の見出し。"""
    # 文は行ごとに分ける（太字だけのラベル行「**Resolving the security warning**」を次の文に繋げない）。強い語
    # （overly permissive / not recommended / do not recommend）の文を優先し、"Rather," 等で始まる文は直前の文と併せる
    sents = []
    for x in context(L, a):
        x = x.strip()
        if not x or x.startswith(('#', '<a ', '---', '***', '****')):
            continue
        x = re.sub(r'!\[[^\]]*\]\([^)]*\)', '', x)
        x = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', x).replace('**', '').strip()
        sents += [s.strip() for s in re.split(r'(?<=[.!?])\s+', x) if s.strip()]
    strong = re.compile(r'overly permissive|not recommended|(?:do not|don\'t|don’t) recommend', re.I)
    for rx in (strong, FLAG_RE):
        for i, s in enumerate(sents):
            if rx.search(s) and re.search(r'[.!?]$', s):
                if re.match(r'(Rather|However|Instead|Otherwise),', s) and i:
                    return sents[i - 1] + ' ' + s
                return s
    for k in range(a - 3, -1, -1):
        m = re.match(r'^#{1,4} (.+)$', L[k])
        if m and not m.group(1).startswith('['):
            return m.group(1).strip()
    return ''


def flagged(L, a):
    """a は fence の本文開始行（1 始まり）。開始 ``` は L[a-2]、文脈はその前の行から遡る。"""
    ctx = []
    for k in range(a - 3, max(a - 43, -1), -1):
        s = L[k]
        if s.startswith('```') or re.match(r'^#{1,3} ', s):
            break
        ctx.append(s)
    return bool(FLAG_RE.search('\n'.join(ctx)))


def broad(doc, p):
    st = doc.get('Statement')
    for s in st if isinstance(st, list) else [st]:
        if not isinstance(s, dict) or s.get('Effect') != 'Allow':
            continue
        a = s.get('Action', []); a = a if isinstance(a, list) else [a]
        r = s.get('Resource', []); r = r if isinstance(r, list) else [r]
        if any(isinstance(x, str) and x.lower() in (p.lower() + ':*', '*') for x in a) and '*' in r:
            return True
    return False


EXTRA_LINKS = []
if '--extra-links' in sys.argv:
    i = sys.argv.index('--extra-links')
    for r in csv.DictReader(open(sys.argv[i + 1], encoding='utf-8'), delimiter='\t'):
        dp, du = DOCSET.match(r['parent']), DOCSET.match(r['url'])
        if not dp or not du or dp.group(1) != du.group(1):
            raise SystemExit(f"--extra-links: {r['url']} is not in the doc set of {r['parent']}")
        EXTRA_LINKS.append(r)
    del sys.argv[i:i + 2]
# --extra-links の行がある prefix は、サービス自身の docs の候補（own）を IAM User Guide（iam-ug）より先に比べる（gen69）
EXTRA_PREFIXES = {r['prefix'] for r in EXTRA_LINKS}
EXCLUDE_FENCES = {}   # (prefix, url, start) -> sha256（--exclude-fences）
EXCLUDE_REASON = {}   # (prefix, url, start) -> reason（gen130: 例が 1 つも残らない prefix の noex.tsv に書く）
UNWORKABLE = '[exclude-fences] '   # noex.tsv excluded_reasons の接頭辞。gen_iam.noex_note() が文言を分ける（ページの警告とは別物）
EXCLUDE_USED = set()
if '--exclude-fences' in sys.argv:
    i = sys.argv.index('--exclude-fences')
    for r in csv.DictReader(open(sys.argv[i + 1], encoding='utf-8'), delimiter='\t'):
        if not r.get('reason', '').strip():
            raise SystemExit(f"--exclude-fences: empty reason for {r['prefix']} {r['url']} {r['start']}")
        EXCLUDE_FENCES[(r['prefix'], r['url'], int(r['start']))] = r['sha256']
        EXCLUDE_REASON[(r['prefix'], r['url'], int(r['start']))] = r['reason'].strip()
    del sys.argv[i:i + 2]
# --pinned <tsv>（2026-12-24）: 手で選び、SAR と照合した例。列 prefix url start end sha256 label lang strip（sha256 は twin の行範囲の
# 本文）。書いた prefix は自動の選定をせず、この行範囲を使う。本文が変わっていれば止める。label / lang / strip は gen_iam.py が使う。
PINNED = {}
if '--pinned' in sys.argv:
    i = sys.argv.index('--pinned')
    PINNED = {r['prefix']: r for r in csv.DictReader(open(sys.argv[i + 1], encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE)}
    del sys.argv[i:i + 2]
ALIAS = {}
if '--alias' in sys.argv:
    i = sys.argv.index('--alias')
    for r in csv.DictReader(open(sys.argv[i + 1], encoding='utf-8'), delimiter='\t'):
        ALIAS.setdefault(r['twin'], []).append(r['resolved'])
    del sys.argv[i:i + 2]
# --unpublished <tsv>（gen83、PR #3053 の AI review P1）: 列 prefix / guide_url / checked / checked_urls。サービス自身の
# ガイドが docs.aws.amazon.com で公開されなくなった prefix（SAR の "using IAM" リンク先・その twin・ガイドの索引と目次が
# HTTP 404）。kind が unreachable になる prefix だけを unpublished に変える（他の kind になる行・使われない行は止める）。
# 理由の行は gen_iam.py が同じファイル（picks.tsv と同じディレクトリの unpublished.tsv）から書く。
UNPUB = {}
if '--unpublished' in sys.argv:
    i = sys.argv.index('--unpublished')
    for r in csv.DictReader(open(sys.argv[i + 1], encoding='utf-8'), delimiter='\t'):
        if not (r['guide_url'].startswith('https://docs.aws.amazon.com/') and re.fullmatch(r'\d{4}-\d{2}-\d{2}', r['checked'])
                and r['checked_urls'].split()):
            raise SystemExit(f"--unpublished: bad row for {r['prefix']}")
        UNPUB[r['prefix']] = r
    del sys.argv[i:i + 2]
UNPUB_USED = set()
# --indented-fences <prefix,...>（gen87）: 列挙した prefix だけ、字下げした fence（リスト項目内のポリシー例）も候補にする。
# 全 prefix に広げると main のページ（guardduty / logs / xray / continuum）の選択が変わるため限定する
INDENT_OK = set()
# --successor <successor.tsv>（gen88）: サービス自身のガイドが後継サービスへの移行を明記している prefix だけ、後継サービスの
# ガイドのページ（successor_url）を候補に足す。statement_url の twin に statement の文が逐語で無ければ止める。
# 列: prefix statement_url statement successor_guide successor_url。gen_iam.py が同じファイルを読み出典を書く
SUCC, SUCC_USED = {}, set()
if '--successor' in sys.argv:
    i = sys.argv.index('--successor')
    SUCC = {r['prefix']: r for r in csv.DictReader(open(sys.argv[i + 1], encoding='utf-8'), delimiter='\t')}
    del sys.argv[i:i + 2]
if '--indented-fences' in sys.argv:
    i = sys.argv.index('--indented-fences')
    INDENT_OK = set(sys.argv[i + 1].split(','))
    del sys.argv[i:i + 2]
if mode == 'plan':
    t = open(sys.argv[2], encoding='utf-8').read()
    sec = {}
    for s in re.split(r'^### Actions, resources, and condition keys for ', t, flags=re.M)[1:]:
        p = re.search(r'\(service prefix: `([^`]+)`\)', s)
        u = re.search(r'Learn how to secure this service and its resources by \[[^\]]*\]\((https://[^)]+)\)', s)
        if p:
            sec.setdefault(p.group(1), [])
            if u and u.group(1) not in sec[p.group(1)]:
                sec[p.group(1)].append(u.group(1))
    urls = []
    with open(sys.argv[3], 'w', encoding='utf-8') as f:
        f.write('prefix\tusing_iam\ttwin\n')
        for p in sorted(sec):
            for u in sec[p] or ['']:
                tw = twin(u) if u else ''
                f.write(f'{p}\t{u}\t{tw or ""}\n')
                if tw and tw.startswith('https://docs.aws.amazon.com/') and tw not in urls:
                    urls.append(tw)
    with open(sys.argv[4], 'w', encoding='utf-8') as f:
        for u in urls:
            f.write(f'{u}\t{fname(u)}\n')
    print('prefixes', len(sec), 'with link', sum(1 for v in sec.values() if v), 'unique twins', len(urls))
elif mode == 'links':
    plan = list(csv.DictReader(open(sys.argv[2], encoding='utf-8'), delimiter='\t'))
    d, man = sys.argv[3], manifest(sys.argv[4])
    out, seen, n = [], set(), 0
    for r in plan:
      for tw in ([r['twin']] + ALIAS.get(r['twin'], [])) if r['twin'] else []:
        m = usable(man, tw) if tw else None
        if not m:
            continue
        base = m['effective_url'].rsplit('/', 1)[0] + '/'
        ds = DOCSET.match(m['effective_url'])
        txt = open(os.path.join(d, m['file']), encoding='utf-8', errors='replace').read()
        cand = []
        for text, href in re.findall(r'\[([^\]]+)\]\(([^)\s]+)\)', txt):
            h = href if href.startswith('http') else base + href
            if re.search(r'example', text + ' ' + h, re.I) and re.search(r'polic|iam', text + ' ' + h, re.I):
                h2 = twin(h)
                if h2 and ds and h2.startswith(ds.group(1)) and h2 not in cand and h2 != tw:
                    cand.append(h2)
        for h in cand[:MAX2]:
            out.append((r['prefix'], tw, h))
        break
    with open(sys.argv[5], 'w', encoding='utf-8') as f:
        f.write('prefix\tparent\turl\n')
        for p, tw, h in out:
            f.write(f'{p}\t{tw}\t{h}\n')
    with open(sys.argv[6], 'w', encoding='utf-8') as f:
        for p, tw, h in out:
            if h not in seen and h not in man:
                seen.add(h); f.write(f'{h}\t{fname(h)}\n')
    print('2nd-level links', len(out), 'new urls to fetch', len(seen))
else:
    plan = list(csv.DictReader(open(sys.argv[2], encoding='utf-8'), delimiter='\t'))
    links = list(csv.DictReader(open(sys.argv[3], encoding='utf-8'), delimiter='\t')) + EXTRA_LINKS
    d, man = sys.argv[4], manifest(sys.argv[5])
    # IAM User Guide の twin（llms.txt から fetch3.tsv で取得したもの。HTTP 200 の Markdown だけ）
    # full.md（ガイド全体を 1 ファイルにした twin）は個別ページと重複し、出典として行番号が大きくなるため除く
    IAMUG = [u for u in man if u.startswith('https://docs.aws.amazon.com/IAM/latest/UserGuide/') and usable(man, u)
             and not u.endswith('/full.md')]
    picks, none, FLAGGED, NOEXT = [], [], {}, []
    for p in sorted({r['prefix'] for r in plan}):
        if p in PINNED:
            r = PINNED[p]; m = usable(man, r['url'])
            body = open(os.path.join(d, m['file']), encoding='utf-8').read().split('\n')[int(r['start']) - 1:int(r['end'])] if m else []
            if hashlib.sha256('\n'.join(body).encode('utf-8')).hexdigest() != r['sha256']:
                raise SystemExit(f"--pinned: {p}: the pinned lines of {r['url']} are missing or changed")
            if not allowlisted_only(body)[0]:   # 自動の選定と同じ秘密情報ゲート。値は出さない
                raise SystemExit(f"--pinned: {p}: the pinned lines of {r['url']} do not pass secret_gate.allowlisted_only")
            picks.append((p, m['effective_url'], int(r['start']), int(r['end']), m['file'], m['sha256'], 'own', 'Action', m['retrieved']))
            continue
        tws = [r['twin'] for r in plan if r['prefix'] == p and r['twin']]   # 空でも IAM User Guide は候補にする
        own = [x for tw in tws for x in [tw] + ALIAS.get(tw, [])] + [l['url'] for l in links if l['prefix'] == p]
        cands = [(u, 'own') for u in own] + [(u, 'iam-ug') for u in IAMUG if u not in own]
        if p in SUCC:
            s = SUCC[p]
            ms = usable(man, s['statement_url'])
            if not ms or s['statement'] not in open(os.path.join(d, ms['file']), encoding='utf-8').read():
                raise SystemExit(f'--successor: {p}: statement not found verbatim in {s["statement_url"]}')
            if not usable(man, s['successor_url']):
                raise SystemExit(f'--successor: {p}: successor page not fetched: {s["successor_url"]}')
            cands = [(u, o) for u, o in cands if o == 'own'] + [(s['successor_url'], 'successor')] + \
                    [(u, o) for u, o in cands if o != 'own']
        # 選び方（2026-12-01、試行 1 の追補・コーディネーター指示）: 候補はサービス自身の docs（own）と IAM User Guide の
        # twin 全部（iam-ug）。Action に "<prefix>:" を持つ fence を NotAction だけのものより優先し、その中で行数の最も
        # 少ないもの、同じ行数なら行末空白の無いもの、次に own、最後に候補の順・twin 内の出現順。
        best, reachable, gated, excl, exd = None, 0, 0, 0, []
        own_dates = set()   # gen86: own の到達できた twin の manifest の取得日（noex.tsv の own_retrieved 列）
        for rank, (u, origin) in enumerate(cands):
            m = usable(man, u)
            if not m:
                continue
            if u.endswith(EXCLUDE_PAGES) or m['effective_url'].endswith(EXCLUDE_PAGES):
                reachable += origin == 'own'
                if origin == 'own':
                    own_dates.add(m['retrieved'])
                Lx = open(os.path.join(d, m['file']), encoding='utf-8').read().split('\n')
                for ax, _, bx in fences(Lx):
                    try:
                        hit = has_prefix_action(json.loads('\n'.join(bx)), p)
                    except ValueError:
                        hit = False
                    if hit:
                        excl += 1
                        exd.append((m['effective_url'], flag_reason(Lx, ax)))
                continue
            reachable += origin == 'own'
            if origin == 'own':
                own_dates.add(m['retrieved'])
            L = open(os.path.join(d, m['file']), encoding='utf-8').read().split('\n')
            for a, b, body in fences(L, p in INDENT_OK):
                try:
                    doc = json.loads('\n'.join(body))
                except ValueError:
                    continue
                xk = (p, m['effective_url'], a)
                if xk in EXCLUDE_FENCES:
                    got_sha = hashlib.sha256('\n'.join(body).encode('utf-8')).hexdigest()
                    if got_sha != EXCLUDE_FENCES[xk]:
                        raise SystemExit(f'--exclude-fences: sha256 differs for {xk}: {got_sha}')
                    EXCLUDE_USED.add(xk)
                    # gen130: 除いた fence は、他に例が残らなければ「例なし」の理由（kind excluded）に数える。除外した例が
                    # あるのに kind none（「どのページにも無い」）と書くと事実と違う（PR #3410 の Codex P1）
                    excl += 1
                    exd.append((m['effective_url'], UNWORKABLE + EXCLUDE_REASON[xk]))
                    continue
                if has_prefix_action(doc, p, ('Action',)):
                    tier = 0
                elif has_prefix_action(doc, p, ('NotAction',)):
                    tier = 1
                else:
                    continue
                if flagged(L, a):
                    FLAGGED.setdefault(m['effective_url'], set()).add(a)
                    excl += 1
                    exd.append((m['effective_url'], flag_reason(L, a)))
                    continue
                if not allowlisted_only(body)[0]:
                    gated += 1
                    continue
                # 直前の空でない行が "**Output:**" の fence は CLI / SDK の実行結果の表示なので、同じ行数ならポリシー例を優先する
                prev = next((L[k].strip() for k in range(a - 3, -1, -1) if L[k].strip()), '')
                key = (p in EXTRA_PREFIXES and origin != 'own', tier, WILDCARD_LAST and broad(doc, p), len(body), any(x != x.rstrip() for x in body),
                       prev == '**Output:**', {'own': 0, 'successor': 1}.get(origin, 2), rank, a)
                if best is None or key < best[0]:
                    best = (key, (m['effective_url'], a, b, m['file'], m['sha256'], origin, 'Action' if tier == 0 else 'NotAction',
                                  m['retrieved']))
        got = best[1] if best else None
        if p in SUCC:
            if not got or got[5] != 'successor':
                raise SystemExit(f'--successor: {p}: the pick is not from the successor page ({got and got[5]})')
            SUCC_USED.add(p)
        if got:
            picks.append((p,) + got)
        else:
            kind = ('gated' if gated else 'excluded' if excl else 'no-link' if not tws else
                    'unreachable' if not reachable else 'none')
            if p in UNPUB:
                if kind != 'unreachable':
                    raise SystemExit(f'--unpublished: {p} has kind {kind}, not unreachable')
                kind = 'unpublished'
                UNPUB_USED.add(p)
            NOEXT.append((p, kind, reachable, len(IAMUG), gated, excl,
                          ' '.join(dict.fromkeys(u for u, _ in exd)), ' | '.join(dict.fromkeys(r for _, r in exd if r)),
                          ' '.join(sorted(own_dates))))
            own_s = ('no "using IAM" link in the SAR Markdown section' if not tws else
                     f"its own guide no longer published (HTTP 404, checked {UNPUB[p]['checked']})" if kind == 'unpublished' else
                     'its own docs unreachable (no HTTP 200 Markdown)' if not reachable else
                     f'{reachable} page(s) of its own docs')
            none.append((p, f'{gated} policy example(s) with "{p}:" withheld: the secret-pattern gate matched a value '
                         'neither on its allowlist nor containing EXAMPLE' if gated else
                         f'{excl} policy example(s) with "{p}:" excluded: ' +
                         ('they do not work as written (see exclude-fences.tsv)' if all(r.startswith(UNWORKABLE) for _, r in exd) else
                          'they illustrate a problematic or flagged policy '
                          '(an IAM Access Analyzer policy-check page, or a warning / finding / not-recommended note before '
                          'the example)') if excl else
                         f'no policy example with "{p}:" in Action / NotAction ({own_s}; {len(IAMUG)} page(s) of the '
                         'IAM User Guide)'))
    if set(SUCC) - SUCC_USED:
        raise SystemExit(f'--successor: rows matched no prefix: {sorted(set(SUCC) - SUCC_USED)}')
    if set(UNPUB) - UNPUB_USED:
        raise SystemExit(f'--unpublished: rows matched no prefix without an example: {sorted(set(UNPUB) - UNPUB_USED)}')
    if set(EXCLUDE_FENCES) - EXCLUDE_USED:
        raise SystemExit(f'--exclude-fences: rows matched no fence: {sorted(set(EXCLUDE_FENCES) - EXCLUDE_USED)}')
    with open(sys.argv[6], 'w', encoding='utf-8') as f:
        f.write('prefix\turl\tstart\tend\tfile\tsha256\torigin\tmatched_in\tretrieved\n')
        for x in picks:
            f.write('\t'.join(map(str, x)) + '\n')
    with open(sys.argv[7], 'w', encoding='utf-8') as f:
        f.write('# iam-actions ページで fence を置かない prefix（ユーザー決定 7 の免除。aws-* の iam-actions ページのみ）\n')
        f.write('# 生成: python3 -I tools/iam_twins.py pick ...（2026-12-01）。列: prefix<TAB>理由\n')
        for p, why in none:
            f.write(f'{p}\t{why}\n')
    print('IAM User Guide twins', len(IAMUG), '| picked from own docs', sum(1 for x in picks if x[6] == 'own'),
          'from the IAM User Guide', sum(1 for x in picks if x[6] == 'iam-ug'),
          '| matched in Action', sum(1 for x in picks if x[7] == 'Action'), 'NotAction only', sum(1 for x in picks if x[7] == 'NotAction'))
    # fence を置かない prefix の理由の構造化版（gen_iam.py が picks.tsv と同じディレクトリから読み、Notes の
    # "No policy example:" 行を書く）。kind: none / unreachable / unpublished / no-link / gated / excluded
    with open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[6])), 'noex.tsv'), 'w', encoding='utf-8') as f:
        # gen86: own_retrieved = own の到達できた twin の取得日（空白区切り・昇順）。gen_iam.py の kind none の行が使う
        f.write('prefix\tkind\town_pages\tiamug_pages\tgated\texcluded\texcluded_urls\texcluded_reasons\town_retrieved\n')
        for x in NOEXT:
            f.write('\t'.join(str(v).replace('\t', ' ') for v in x) + '\n')
    # 除いた fence の一覧（ページ、fence の本文開始行）
    with open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[6])), 'flagged.tsv'), 'w', encoding='utf-8') as f:
        f.write('url\tfence_start_lines\n')
        for u in sorted(FLAGGED):
            f.write(f'{u}\t{",".join(map(str, sorted(FLAGGED[u])))}\n')
    print('excluded pages', len(EXCLUDE_PAGES), '| fences excluded by context', sum(len(v) for v in FLAGGED.values()),
          'on pages', len(FLAGGED), '| wildcard last', WILDCARD_LAST)
    print('prefixes', len({r['prefix'] for r in plan}), 'picked', len(picks), 'no example', len(none),
          'of which own docs unreachable', sum(1 for _, w in none if 'unreachable' in w),
          'no using-IAM link', sum(1 for _, w in none if 'no "using' in w), 'gated', sum(1 for _, w in none if 'withheld' in w))
