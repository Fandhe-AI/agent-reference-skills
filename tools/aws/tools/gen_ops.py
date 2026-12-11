#!/usr/bin/env python3
"""api-models-aws（Smithy JSON AST）から、サービスごとの operation 表と構造体表のページを機械生成する（Phase 0 の試作）。

使い方（2026-12-01 改訂。SAR JSON は引数に取らない）:
  python3 -I gen_ops.py skills  <api-models-aws dir> <sar full.md> <sar llms.txt> <botocore data dir> <not_published.tsv> <out root> --all|<id>...
  python3 -I gen_ops.py measure <api-models-aws dir> <sar full.md> <sar llms.txt> <botocore data dir> <not_published.tsv> <out tsv>
出力（skills モード）: <out>/<skill>/references/api/<model id>/{README.md, operations-N.md, shapes-N.md} と
<out>/<skill>/references/api/README.md（担当は service_map.M。OUT は <out>/OUT/）

2026-12-01 改訂（ユーザー決定 6、aws-skills-phase0.md「試行前のユーザー決定」と main の判断）:
- 公開物は SAR の Markdown・api-models-aws・botocore 1.44.15 だけから作る。SAR JSON は読まない。
  IAM action 欄は md_ops.opmap（SAR Markdown の「API operations defined by」節）、boto3 欄は botocore 1.44.15 の
  service-2.json に operation があるときの xform_name(op, '_')。JSON との差は data/not_published.tsv の件数だけを Notes に書く。
- 公式例（smithy.api#examples）は operation ごとに全件を 1 例 1 fence で、operation の節の中に載せる。
  秘密情報ゲートで要確認になる例は載せずに件数を Notes に書く（gate_ok。既定は許可リスト限定、--review-gate-examples で要確認の有無だけ）。
- ページ分割は GCP の生成器に合わせて 1 ページ LIMIT = 1500 行（operation / shape の節の途中では切らない。1 節だけで
  超えるものは単独のページ）。
- README の説明は lead()（先頭の Note: / Important: の段落と、文末記号の無い見出しだけの段落を飛ばした最初の文）。
（以下は 2026-12-01 午前の版の説明。boto3 / IAM の出典と fence の規則は上の改訂が優先する）

前提と出典:
- operation の集合は service シェイプから到達できるもの（operations / collectionOperations / resources を再帰）。
- CLI コマンド名は botocore の xform_name(op, '-') の再実装（_xform_cache の特例は data/botocore_xform_cache.py.txt から
  正規表現で読む。コードは実行しない）。CLI v2 の removals（data/cli_v2_removals.py.txt）にある組は「CLI 無し」とする。
  CLI の名前空間は services.tsv の cli 列（models.py が作る）。
- 派生欄（試行 PR の準備 2026-12-01 で一覧照合に変更。brief-trial-prep.md Task 2）:
  CLI 欄は xform で作った名前が CLI v2 コマンドリファレンス 2.42.7 の一覧（cli_ref_commands.tsv、cli_ref_list.py が作る）に
  あるときだけ載せ、無ければ「not listed in the AWS CLI v2 command reference」。boto3 欄は xform を使わず SAR JSON の
  Operations[].SDK[].Method をそのまま載せ、無ければ「not listed」。IAM action 欄は SAR JSON の AuthorizedActions、無ければ
  「not listed in the Service Authorization Reference」（推測しない。'—' は使わない）。
- 説明文は Smithy の smithy.api#documentation（HTML）を Markdown に変換して載せる。段落・リスト項目の区切りは <br>
  （表のセルでも行内でも同じ。.markdownlint.jsonc は MD033 を無効にしている）。表のセル内の '|' は '\\|' にする。
- fenced code（ユーザー決定 2026-12-01: 値・本文の無い要求行だけが生成物の例外、他は verbatim か無し）:
  operation ページは (1) ページ内の operation の smithy.api#examples の 1 件を、モデルファイルの連続行のまま（行番号付き）
  載せる。EX_CAP 行を超えるもの・secret_gate.scan_line が要確認とするものは使わない。(2) 無ければ先頭 operation の要求行
  （method・URI・X-Amz-Target・query 系の Action / Version だけ）を「Generated example (not in the official docs)」付きで置く。
  shapes ページはチャンク内で最も行数の少ない shape の定義をモデルファイルの連続行のまま「Snippet taken from」で載せる。"""
import sys, os, re, json, glob, html, csv, collections
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from md_ops import BOTOCORE_COMMIT, BOTOCORE_TAG_OBJ  # noqa: E402
from doc_tags import KNOWN as KNOWN_TAGS  # noqa: E402
DATA = os.path.join(os.path.dirname(HERE), 'data')
LIMIT = 1500  # 1 ページの行数の上限（_/tools/gcp/gen_machine.py の LIMIT と同じ。main の判断 2026-12-01）
PIN = 'aws/api-models-aws@5f67801665323ce243c208079783ed895324e99a'
PIN_DATE = '2026-11-30'          # pin コミットの日付（phase0-B.md）
SAR_DATE = '2026-12-01'          # SAR Markdown（data/sar_full.md）と CLI v2 コマンドリファレンスの取得日
CLI_VER = '2.42.7'               # CLI v2 コマンドリファレンスの版（phase0-B.md。cli_ref_commands.tsv の出典）
EX_CAP = 60                      # shapes ページの snippet が長いかどうかの集計用（例の掲載には上限を設けない）


# ---------- 名前変換（botocore xform_name の再実装） ----------
_first_cap = re.compile('(.)([A-Z][a-z]+)')
_end_cap = re.compile('([a-z0-9])([A-Z])')
_special = re.compile('[A-Z]{2,}s$')
_XCACHE = {}
# botocore 1.44.15 の botocore/__init__.py 36〜199 行（_xform_cache の辞書リテラル）の写し
_cache_txt = os.path.join(DATA, 'botocore_xform_cache.py.txt')
if os.path.exists(_cache_txt):
    for name, sep, val in re.findall(r"\(\s*'(\w+)',\s*'([_-])',?\s*\):\s*'([\w-]+)'",
                                     open(_cache_txt, encoding='utf-8').read()):
        _XCACHE[(name, sep)] = val


def xform(name, sep):
    if sep in name:
        return name
    if (name, sep) in _XCACHE:
        return _XCACHE[(name, sep)]
    m = _special.search(name)
    if m:
        name = f'{name[:-len(m.group())]}{sep}{m.group().lower()}'
    s1 = _first_cap.sub(r'\1' + sep + r'\2', name)
    return _end_cap.sub(r'\1' + sep + r'\2', s1).lower()


def cli_removals():
    p = os.path.join(DATA, 'cli_v2_removals.py.txt')
    out = set()
    if not os.path.exists(p):
        return out
    t = open(p, encoding='utf-8').read()
    for ev, body in re.findall(r"on_event='building-command-table\.([\w-]+)',\s*remove_commands=\[(.*?)\]", t, re.S):
        for c in re.findall(r"'([\w-]+)'", body):
            out.add((ev, c))
    return out


# ---------- HTML -> Markdown ----------
class _H2M(HTMLParser):
    """smithy.api#documentation（HTML）を Markdown にする。2026-12-02（試行 PR #1487 の P0-2）: doc_tags.KNOWN に無いタグの形
    （ARN の書式の <Region>・<account-id>、XML の例の <name> 等）はタグとして捨てずに本文として残す。コードスパンの中は
    そのまま、外は "\\<" にして Markdown の HTML と解釈させない（データ中の &lt; も同じ）。以前は全タグを捨てていたため
    `arn:aws:s3-outposts:::outpost//bucket/` のように書式が壊れていた（scan_doc_tags.py: 76 サービス・1,376 箇所）。"""
    BLOCK = {'p', 'li', 'ul', 'ol', 'note', 'important', 'br', 'div', 'dl', 'dt', 'dd', 'pre', 'h1', 'h2', 'h3', 'h4'}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out = []
        self.href = []
        self.in_code = 0
        self.raw_names = {}
        self.ticks = 0

    def text(self, t):
        # コードスパンの中（<code> の中、または説明文が Markdown の ` で書いたスパンの中）は "<" をそのまま残す。
        # ` の数は出力全体で数える（<code> で足した ` も含む）
        if self.in_code:
            self.out.append(t); self.ticks += t.count('`'); return
        parts = t.split('`')
        for i in range(len(parts)):
            if (self.ticks + i) % 2 == 0:
                parts[i] = parts[i].replace('<', '\\<')
        self.out.append('`'.join(parts)); self.ticks += len(parts) - 1

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag not in KNOWN_TAGS:
            raw = self.get_starttag_text() or f'<{tag}>'
            self.raw_names[tag] = raw[1:].split()[0].rstrip('>/') if len(raw) > 1 else tag
            self.text(raw)
        elif tag == 'code' and not self.in_code:
            self.out.append('`'); self.in_code += 1; self.ticks += 1
        elif tag in ('i', 'em', 'b', 'strong'):
            pass
        elif tag == 'a':
            self.href.append(a.get('href', '')); self.out.append('\x01')
        elif tag == 'li':
            self.out.append('\x02\x03')
        elif tag in ('note', 'important'):
            self.out.append('\x02' + tag.capitalize() + ':\x02')
        elif tag in self.BLOCK:
            self.out.append('\x02')

    def handle_startendtag(self, tag, attrs):
        if tag not in KNOWN_TAGS:
            self.text(self.get_starttag_text() or f'<{tag}/>')
            return
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_endtag(self, tag):
        if tag not in KNOWN_TAGS:
            self.text(f'</{self.raw_names.get(tag, tag)}>')
        elif tag == 'code' and self.in_code:
            self.out.append('`'); self.in_code -= 1; self.ticks += 1
        elif tag == 'a':
            href = self.href.pop() if self.href else ''
            # 直近の \x01 からのテキストをリンク化（絶対 URL のみ。相対はテキストだけ残す）
            i = len(self.out) - 1 - self.out[::-1].index('\x01')
            text = ''.join(self.out[i + 1:]).strip()
            del self.out[i:]
            self.out.append(f'[{text}]({href})' if href.startswith('http') and text else text)
        elif tag in self.BLOCK:
            self.out.append('\x02')

    def handle_data(self, data):
        self.text(data)


def md(doc):
    if not doc:
        return ''
    p = _H2M()
    p.feed(doc)
    p.close()
    s = ''.join(x for x in p.out if x != '\x01')
    # 段落・リスト項目（\x02 区切り、\x03 = 項目の先頭）を <br> でつなぐ。<li><p>..</p></li> の空の区切りは畳む
    segs, bullet = [], False
    for seg in s.split('\x02'):
        if seg.startswith('\x03'):
            bullet, seg = True, seg[1:]
        seg = re.sub(r'\s+', ' ', seg).strip()
        seg = re.sub(r'`\s*([^`]*?)\s*`', lambda m: f'`{m.group(1)}`' if m.group(1) else '', seg)
        if not seg:
            continue
        segs.append(('- ' if bullet else '') + seg)
        bullet = False
    return '<br>'.join(segs)


FIRST_SENTENCE = False  # 縮退案の測定用（--first-sentence）。説明を最初の 1 文に切る


def first_sentence(s):
    # 2026-12-03（#1826 の Codex P2）: 括弧の中の "." と略語の "." では文を切らない。"US East (N. Virginia)" が
    # "US East (N." で切れていた。括弧の深さが 0 で、直前の語が 1 文字の大文字・e.g.・i.e. でない文末記号だけを文末とする
    s = s.split('<br>')[0]
    depth = 0
    for m in re.finditer(r'[()\[\]]|[.!?](?=\s|$)', s):
        c = m.group(0)
        if c in '([':
            depth += 1
        elif c in ')]':
            depth = max(0, depth - 1)
        elif depth == 0:
            w = s[:m.start()].rsplit(' ', 1)[-1]
            if c == '.' and (re.fullmatch(r'[A-Z]', w) or w.lower() in ('e.g', 'i.e')):
                continue
            return s[:m.end()]
    return s


def lead(s):
    """README の説明に使う段落。md() は <note> / <important> を「Note:」「Important:」だけの段落にするので、そのラベルと
    直後の段落を飛ばす。文末記号（. ! ?）の無い見出しだけの段落（"Lambda" / "Overview" 等）も飛ばす（gen_index.py と同じ規則）。
    全部飛ばしたら元の最初の段落に戻る。"""
    segs = s.split('<br>')
    i = 0
    # 文かどうかはリンクの URL を除いて判定する（URL の "." で箇条書きの行 "- [CreateAccessPointForObjectLambda](https://...html)" を
    # 文と誤認した。s3-control GetAccessPointForObjectLambda、#1761 のレビュー、2026-12-02）。箇条書きの行と ":" で終わる前置きも飛ばす。
    # 全部飛ばしたときは、Note の段落・箇条書き・":" の前置きを除いた最初の段落（文末記号の無い文）を使う。
    def _plain(x):
        return re.sub(r'\]\([^)]*\)', ']', x).strip()

    def _not_text(x):
        # ":" で終わっても、その前に文がある段落（"... instance. ... You can use predefined attributes for:"）は文として扱う
        p_ = _plain(x)
        return p_.startswith('- ') or (p_.endswith(':') and not re.search(r'[.!?](\s|$)', p_))
    # 2026-12-03（#1826 の Codex P2）: 文末記号の無い段落でも、6 語以上で、4 文字以上の語に小文字で始まるものがある（題名の
    # 大文字の書き方でない）、":" を含まない段落は見出しではなく文として扱う（s3 RestoreObject の "Restores an archived copy of an object back
    # into Amazon S3" を飛ばし、次の注意書きの段落を要約にしていた。"Amazon Web Services Application Discovery Service" は見出し）
    def _heading(x):
        p_ = _plain(x)
        if re.search(r'[.!?]', p_):
            return False
        # ":" を含む段落（gamelift の "This API works with the following fleet types: EC2"）はラベルとして飛ばす
        w = p_.split()
        return ':' in p_ or len(w) < 6 or not any(len(t) > 3 and t[0].islower() for t in w)
    while i < len(segs) and (segs[i] in ('Note:', 'Important:') or _not_text(segs[i]) or _heading(segs[i])):
        i += 2 if segs[i] in ('Note:', 'Important:') else 1
    if i >= len(segs) or not segs[i]:
        k = 0
        while k < len(segs) and (segs[k] in ('Note:', 'Important:') or _not_text(segs[k]) or not segs[k].strip()):
            k += 2 if segs[k] in ('Note:', 'Important:') else 1
        if k < len(segs):
            return first_sentence(segs[k])
    return first_sentence(segs[i]) if i < len(segs) and segs[i] else first_sentence(s)


def strip_notices(doc):
    """README の要約用に、smithy.api#documentation（HTML）から <note> / <important> の要素を中身ごと除く（2026-12-03、#1826 の
    Codex P2）。md() は要素の終わりを残さないため、lead() は「ラベルと直後の 1 段落」しか飛ばせず、2 段落の <important>
    （s3 PutObject 等の Email Grantee ACL の終了告知）の 2 段落目を要約にしていた。除いて何も残らなければ元の文書を返す。"""
    t = re.sub(r'<(note|important)\b[^>]*>.*?</\1\s*>', ' ', doc or '', flags=re.S | re.I)
    return t if md(t).strip() else doc


def doc_summary(doc, n=120):
    return summary(md(strip_notices(doc)), n)


def summary(s, n=120):
    # README 索引の説明は最初の 1 文。リンク・コードスパンの途中で切らないよう、リンクはテキストだけにしてから切る
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', lead(s))
    if len(s) <= n:
        return s
    cut = s[:n].rsplit(' ', 1)[0]
    if cut.count('`') % 2:
        cut = cut[:cut.rfind('`')].rstrip()
    return cut + ' ...'


def esc_emph(s):
    # コードスパンの外で、語頭の _ と単独の * を強調記号と解釈させない（MD037。例: s3 SelectObjectContent の "_1, _2"）
    parts = s.split('`')
    for i in range(0, len(parts), 2):
        # 語の内側にない _（"awsdms_ apply" の語末、"_1" の語頭）を \\_ にする（MD037。2026-12-01 に語末を追加）
        parts[i] = re.sub(r'(?<![\\A-Za-z0-9])_|(?<![\\])_(?![A-Za-z0-9])', r'\\_', parts[i])
        parts[i] = parts[i].replace('][', ']\\[')  # "[:port][/path]" 等を参照リンクと解釈させない（MD052）
        # 説明文中の正規表現 "^[a-z0-9](([a-z0-9]|-(?!-))*...)" をインラインリンクと解釈させない（md() が作るリンクは
        # 絶対 URL だけなので、http(s) で始まらない "](" はリンクではない）
        parts[i] = re.sub(r'\]\((?!https?://)', ']\\\\(', parts[i])
        # md() は <b> / <strong> を落とすので、コードスパン外の * はすべて文字。** も \\*\\* にする（kendra の "**/!(*.module).ts"）
        parts[i] = re.sub(r'(?<!\\)\*', r'\\*', parts[i])
    return '`'.join(parts)


def cell(s):
    if FIRST_SENTENCE:
        s = first_sentence(s)
    return esc_emph(s).replace('|', '\\|')


# ---------- モデル ----------
class Model:
    def __init__(self, path):
        raw = open(path, encoding='utf-8').read()
        d = json.loads(raw)
        self.path = path
        self.lines = raw.split('\n')
        # shape の行範囲（モデルは indent=2 の整形。shape は 4 空白の "id": { から 4 空白の } まで）
        self.spans = {}
        cur = None
        for i, l in enumerate(self.lines, 1):
            m = re.match(r'^    "([^"]+)": \{$', l)
            if m:
                cur = (m.group(1), i)
            elif cur and re.match(r'^    \}(,)?$', l):
                self.spans[cur[0]] = (cur[1], i); cur = None
        self.sh = d['shapes']
        self.sid = [k for k, v in self.sh.items() if v['type'] == 'service'][0]
        self.svc = self.sh[self.sid]
        self.tr = self.svc.get('traits', {})
        self.ops = sorted(self._reach(), key=lambda x: x.split('#')[1])
        self.proto = next((k.split('#')[1] for k in self.tr if k.startswith('aws.protocols#')
                           and k != 'aws.protocols#awsQueryCompatible'), '')
        # AWS 独自プロトコルを持たず Smithy RPC v2 CBOR だけを宣言するモデル（eventbridgev2 等 5 件）
        if not self.proto and 'smithy.protocols#rpcv2Cbor' in self.tr:
            self.proto = 'rpcv2Cbor'

    def example_spans(self, sid):
        """operation の smithy.api#examples 配列の各要素（10 空白の { から } まで）の行範囲。"""
        a, b = self.spans.get(sid, (0, 0))
        out, st, inex = [], None, False
        for i in range(a, b + 1):
            l = self.lines[i - 1]
            if l == '        "smithy.api#examples": [':
                inex = True
            elif inex and l == '          {':
                st = i
            elif inex and st and re.match(r'^          \}(,)?$', l):
                out.append((st, i)); st = None
            elif inex and re.match(r'^        \](,)?$', l):
                break
        return out

    def excerpt(self, a, b):
        return self.lines[a - 1:b]

    def _reach(self):
        seen = set()

        def walk(ref):
            t = self.sh[ref]
            for key in ('operations', 'collectionOperations'):
                for o in t.get(key, []):
                    seen.add(o['target'])
            for k in ('create', 'put', 'read', 'update', 'delete', 'list'):
                if k in t:
                    seen.add(t[k]['target'])
            for r in t.get('resources', []):
                walk(r['target'])
        walk(self.sid)
        return seen

    def tname(self, target):
        """メンバーの型表示（プリミティブはそのまま、structure / union / enum は名前、list / map は展開）。"""
        if target.startswith('smithy.api#'):
            return target.split('#')[1].lower() if target.split('#')[1] in ('String', 'Integer', 'Long', 'Boolean',
                                                                           'Timestamp', 'Blob', 'Double', 'Float',
                                                                           'Document', 'Unit', 'Short', 'Byte',
                                                                           'BigInteger', 'BigDecimal',
                                                                           'PrimitiveBoolean', 'PrimitiveInteger',
                                                                           'PrimitiveLong') else target.split('#')[1]
        s = self.sh.get(target)
        if s is None:
            return target.split('#')[1]
        t = s['type']
        if t == 'list' or t == 'set':
            return f"list<{self.tname(s['member']['target'])}>"
        if t == 'map':
            return f"map<{self.tname(s['key']['target'])}, {self.tname(s['value']['target'])}>"
        if t in ('structure', 'union', 'enum', 'intEnum'):
            return target.split('#')[1]
        return t

    def named_deps(self, target, acc):
        """structure / union / enum を再帰的に集める（循環は acc で止める）。"""
        s = self.sh.get(target)
        if s is None:
            return
        t = s['type']
        if t in ('list', 'set'):
            self.named_deps(s['member']['target'], acc)
        elif t == 'map':
            self.named_deps(s['key']['target'], acc); self.named_deps(s['value']['target'], acc)
        elif t in ('structure', 'union', 'enum', 'intEnum'):
            if target in acc:
                return
            acc.add(target)
            for m in (s.get('members') or {}).values():
                self.named_deps(m['target'], acc)


def constraints(model, m):
    """メンバーとターゲットの制約 trait を 1 セル分の文字列にする。"""
    out = []
    for src in (m.get('traits', {}), model.sh.get(m['target'], {}).get('traits', {})):
        if 'smithy.api#length' in src:
            l = src['smithy.api#length']; out.append(f"length {l.get('min', '')}..{l.get('max', '')}")
        if 'smithy.api#range' in src:
            r = src['smithy.api#range']; out.append(f"range {r.get('min', '')}..{r.get('max', '')}")
        if 'smithy.api#pattern' in src:
            # パターン内の制御文字（JSON で \t \n 等をデコードした実文字）は表を壊すので、エスケープ表記に戻す
            pat = ''.join({'\t': '\\t', '\n': '\\n', '\r': '\\r'}.get(ch, ch) for ch in src['smithy.api#pattern'])
            out.append(f"pattern `{pat}`")
    mt = m.get('traits', {})
    if 'smithy.api#default' in mt and mt['smithy.api#default'] is not None:
        out.append(f"default `{json.dumps(mt['smithy.api#default'])}`")
    if 'smithy.api#deprecated' in mt:
        dp = mt['smithy.api#deprecated']
        out.append('deprecated' + (f": {dp.get('message')}" if dp.get('message') else ''))
    if 'smithy.api#sensitive' in model.sh.get(m['target'], {}).get('traits', {}):
        out.append('sensitive')
    return '; '.join(dict.fromkeys(out))


def location(m):
    t = m.get('traits', {})
    if 'smithy.api#httpLabel' in t:
        return 'uri'
    if 'smithy.api#httpQuery' in t:
        return f"query `{t['smithy.api#httpQuery']}`"
    if 'smithy.api#httpHeader' in t:
        return f"header `{t['smithy.api#httpHeader']}`"
    if 'smithy.api#httpPrefixHeaders' in t:
        return f"headers `{t['smithy.api#httpPrefixHeaders']}*`"
    if 'smithy.api#httpPayload' in t:
        return 'payload'
    if 'smithy.api#httpResponseCode' in t:
        return 'status code'
    return 'body'


def anchor(name):
    return name.lower()


# ---------- 正誤（モデルの説明の誤り。表のセルは verbatim のまま、ページの Notes に 1 行） ----------
# data/errata.tsv の 1 行が 1 件（2026-12-02、#1487 round 3。GCP の gen_machine.py の REST_ERRATA に相当）。列:
#   model / shape / member（'*' は全部）/ kind（inconsistency | corrected）/ match（タグを外し空白を畳んだ説明に含まれる文字列。
#   これが無ければ誤りが直ったとみなして止める）/ display（Notes に引く形。空なら match を "..." で引く）/ comment / guide /
#   url / retrieved / guide_quote（その公式ページから verbatim）
# 自動の正誤: 説明の ARN の例（値が具体的なもの）が、そのメンバー自身の smithy.api#pattern に合わないもの（auto_arn_errata）
ERRATA = []                # [dict]（data/errata.tsv）
ERRATA_USED = collections.Counter()   # errata.tsv の行番号 -> 当たった回数


def load_errata(path):
    if not os.path.exists(path):
        return
    for i, r in enumerate(csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'), 2):
        r['_line'] = i
        if r['kind'] not in ('inconsistency', 'corrected'):
            raise SystemExit(f'errata.tsv:{i}: kind must be inconsistency or corrected')
        r['table_text'] = r.get('table_text') or ''
        ERRATA.append(r)


# PR のレビューで main に入れた Notes の行（2026-12-02、#1755 / #1761 のレビュー対応。公式ページの引用を持たないため
# errata.tsv の形にならない）。列: model / shape / note（main のページの行を verbatim）。そのシェイプが載るページの
# errata の行の後ろに、ファイルの順に足す。当たらない行があれば生成を止める（unit_tree.py build が README / ページを
# 作り直したときにレビュー済みの修正が消えないようにする）。
REVIEW_NOTES = []
REVIEW_USED = collections.Counter()
# 公式例（smithy.api#examples）そのものの誤りを直す行（2026-12-03、#1791 の Codex P0 = GetBucketPolicy の例の Policy 文字列に
# 混入した `&TCX5-2025-waiver;`）。列: model / operation / title / old / new / adapted / note / count。例の本文（モデルの連続行）で old が
# ちょうど count 回（既定 1）出ることを確かめて new に置き換え、見出しの「verbatim」を外し、fence の直前に `Adapted (not in the official docs): <adapted>`、
# Notes に `- Adapted from the official docs: <note>` を置く（Notes の位置は review_notes と同じ）。当たらない行があれば止める。
# fence_audit.py は同じファイルを読み、置き換えた本文がモデルの行に一致するかを確かめる。
EXAMPLE_FIXES = []
EX_NOTES = {}                # operation id -> Notes の行（example_fix）
EXAMPLE_FIX_USED = collections.Counter()


def load_example_fixes(path):
    if not os.path.exists(path):
        return
    for i, r in enumerate(csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'), 2):
        r['_line'] = i
        EXAMPLE_FIXES.append(r)


def example_fix(model_id, op, title, body):
    """-> (本文, adapted の行 or None, Notes の行 or None)"""
    for r in EXAMPLE_FIXES:
        if r['model'] == model_id and r['operation'] == op and r['title'] == title:
            txt = '\n'.join(body)
            cnt = int(r.get('count') or 1)   # 列 count（2026-12-03 追加）: old がちょうど何回出るか（既定 1）
            if txt.count(r['old']) != cnt:
                raise SystemExit(f'example_fixes.tsv:{r["_line"]}: old text found {txt.count(r["old"])} times '
                                 f'(expected {cnt}) in {model_id} {op}')
            EXAMPLE_FIX_USED[r['_line']] += 1
            return (txt.replace(r['old'], r['new']).split('\n'), f'Adapted (not in the official docs): {r["adapted"]}',
                    f'- Adapted from the official docs: {r["note"]}')
    return body, None, None


def load_review_notes(path):
    if not os.path.exists(path):
        return
    for i, r in enumerate(csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'), 2):
        r['_line'] = i
        REVIEW_NOTES.append(r)


def plain_doc(d):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', html.unescape(d or ''))).strip()


def errata_note(e, sh_name, mem):
    q = e['display'] or f'"{e["match"]}"'
    # member が '-' の行はシェイプ自身の説明（2026-12-02、PutMultiRegionAccessPointPolicyInput の説明）
    tgt = f'`{sh_name}`' if mem == '-' else f'`{sh_name}.{mem}`'
    # 引用の中の相対リンク（[JobDetails](API_JobDetails.md)）はページから辿れないので、リンクのテキストだけにする
    e = dict(e, guide_quote=re.sub(r'\[([^\]]+)\]\((?!https?://)[^)]*\)', r'\1', e['guide_quote']))
    if e['kind'] == 'corrected':
        return (f'- Corrected from the official docs: the model documentation of {tgt} says {q}; {e["comment"]}. '
                f'The {e["guide"]} ({e["url"]}, retrieved {e["retrieved"]}) states "{e["guide_quote"]}". ' +
                (f'The table shows the corrected text "{e["table_text"]}" instead of the model text.' if e['table_text']
                 else 'The table keeps the model text.'))
    return (f'- Source inconsistency: the model documentation of {tgt} says {q}; the {e["guide"]} ({e["url"]}, '
            f'retrieved {e["retrieved"]}) states "{e["guide_quote"]}"' + (f'; {e["comment"]}' if e['comment'] else '') +
            '. The table keeps the model text.')


_ARN_EX = re.compile(r'arn:[A-Za-z0-9-]+:[A-Za-z0-9-]*:[^\s"\'`,;()\[\]]*')


def auto_arn_errata(model, sh_name, mem, m):
    """説明の ARN の例（Region が us-east-1 の形か空、アカウントが数字か空の、値が具体的な例）が、メンバー自身の pattern に合わない
    ときの Notes の行。プレースホルダー（region / account-id 等の語、{ } < > $ * ...）を含む例は照合しない（scan_arn_examples.py と同じ）。"""
    d = m.get('traits', {}).get('smithy.api#documentation', '')
    pat = m.get('traits', {}).get('smithy.api#pattern') or model.sh.get(m['target'], {}).get('traits', {}).get('smithy.api#pattern')
    if not d or not pat or 'arn' not in pat:
        return []
    text = re.sub(r'</?([A-Za-z][A-Za-z0-9-]*)\b[^>]*>', lambda x: '' if x.group(1).lower() in KNOWN_TAGS else x.group(0), d)
    out = []
    for ex in _ARN_EX.findall(text):
        ex = ex.rstrip('.')
        f = ex.split(':')
        # 大文字の EXAMPLE を含む値は AWS の文書の例示の約束（identitystore の a1b2c3d4-...-EXAMPLE11111 等）なので照合しない
        if len(f) < 6 or re.search(r'[{}<>$*]|\.\.\.|EXAMPLE', ex):
            continue
        if not re.fullmatch(r'([a-z]{2}(-[a-z]+)+-\d)?', f[3]) or not re.fullmatch(r'\d*', f[4]):
            continue
        try:
            if re.search(pat, ex):
                continue
        except re.error:
            continue
        STATS['errata_auto_arn'] += 1
        out.append(f'- Source inconsistency: the model documentation of `{sh_name}.{mem}` gives the example `{ex}`, which does not '
                   f'match the member\'s own `smithy.api#pattern` (`{pat}`) in the same model. The table keeps the model text.')
    return out


def review_lines(model_id, shape_ids):
    """review_notes.tsv の行（main のページの順）。operations ページでは main と同じく botocore の Source 行の直後
    （Not published の行の前）に置く（2026-12-03、cloudcontrol/operations-1 の位置を main に合わせた）。"""
    names = {sid.split('#')[1] for sid in shape_ids}
    out = []
    for r in REVIEW_NOTES:
        if r['model'] == model_id and r['shape'] in names:
            REVIEW_USED[r['_line']] += 1
            out.append(r['note'])
    return out


def errata_lines(model, model_id, shape_ids, review=True):
    """ページに載るシェイプのメンバーに当たる正誤の Notes の行（重複なし）。"""
    out = []
    for sid in shape_ids:
        sh = model.sh.get(sid, {})
        sn = sid.split('#')[1]
        sd = plain_doc(sh.get('traits', {}).get('smithy.api#documentation', ''))
        for e in ERRATA:
            if e['member'] == '-' and e['model'] in ('*', model_id) and e['shape'] in ('*', sn) and e['match'] in sd:
                ERRATA_USED[e['_line']] += 1
                out.append(errata_note(e, sn, '-'))
        for mem, m in (sh.get('members') or {}).items():
            pd = plain_doc(m.get('traits', {}).get('smithy.api#documentation', ''))
            for e in ERRATA:
                if e['model'] not in ('*', model_id) or e['shape'] not in ('*', sn) or e['member'] not in ('*', mem) \
                        or e['member'] == '-':
                    continue
                if e['match'] in pd:
                    ERRATA_USED[e['_line']] += 1
                    out.append(errata_note(e, sn, mem))
            out += auto_arn_errata(model, sn, mem, m)
    if review:
        out += review_lines(model_id, shape_ids)
    return list(dict.fromkeys(out))


def table_text(model, sid, mem):
    """errata.tsv の table_text（訂正した説明を表に出す行。2026-12-02、#1761 の Codex P0 で main の表を直した
    CreateAccessGrantsInstanceResult.AccessGrantsInstanceArn）。当たる行が無ければ None。"""
    sn = sid.split('#')[1]
    pd = plain_doc((model.sh.get(sid, {}).get('members') or {}).get(mem, {}).get('traits', {}).get('smithy.api#documentation', ''))
    for e in ERRATA:
        if e['table_text'] and e['model'] == getattr(model, 'model_id', None) and e['shape'] == sn and e['member'] == mem \
                and e['match'] in pd:
            return e['table_text']
    return None


def member_table(model, sid, shape_page, rest_proto, required_col=True):
    s = model.sh.get(sid, {})
    mem = s.get('members') or {}
    if not mem:
        return ['(no members)']
    hdr = '| Name | Type | ' + ('In | ' if rest_proto else '') + ('Required | ' if required_col else '') + 'Constraints | Description |'
    sep = '|---|---|' + ('---|' if rest_proto else '') + ('---|' if required_col else '') + '---|---|'
    rows = [hdr, sep]
    for n, m in mem.items():
        tn = model.tname(m['target'])
        tt = model.sh.get(m['target'], {}).get('type')
        # 型表示の中の名前（list / map の要素・キー・値を含む）を、定義のある shapes ページへリンクする
        # （以前は list の要素か map のキーだけで、map の値はリンクしていなかった。2026-12-02）
        def _ln(mo):
            w = mo.group(0)
            return f'[{w}]({shape_page[w]}#{anchor(w)})' if w in shape_page else w
        tn = re.sub(r'[A-Za-z_][A-Za-z0-9_]*', _ln, tn)
        req = 'yes' if 'smithy.api#required' in m.get('traits', {}) else 'no'
        r = f"| `{n}` | {tn} | " + (f"{location(m)} | " if rest_proto else '') + (f'{req} | ' if required_col else '')
        tt_ = table_text(model, sid, n)
        r += f"{cell(constraints(model, m))} | {cell(tt_ if tt_ is not None else md(m.get('traits', {}).get('smithy.api#documentation', '')))} |"
        rows.append(r)
    return rows


CLI_REF = set()            # (CLI 名前空間, コマンド) — cli_ref_commands.tsv
OPMAP = {}                 # (model id, operation 名) -> [IAM action]（md_ops.opmap を md_ops.refine で検証したもの。SAR Markdown）
ADDED = {}                 # (model id, operation 名) -> [(衝突なしで足した同名 action, リンク)]（md_ops.refine）
SAR_ACTIONS = {}           # SAR prefix -> {action 名}（説明に出てくる権限名の照合用）
REFINED_ROWS = []          # [(SAR prefix, operation, SDK client, model id, 載せた action)]（<out>.refined.tsv）
REFINED = {}               # (model id, operation 名) -> (節の action, [(衝突した action, リンク)], 載せた action)（md_ops.refine）
OPPREF = {}                # model id -> {SAR prefix}（対応が載っている SAR の節。Notes の出典 URL 用）
SAR_PAGES = {}             # SAR prefix -> [(title, list_<prefix>.html)]（gen_iam.slugs）
NP = {}                    # (scope, name) -> {metric: count}（data/not_published.tsv。件数だけ）
NOMD = {}                  # SAR Markdown に節が無い prefix -> JSON の action 数（ページが無い。モデルの Notes に書く）
NOMD_AT = {}               # model id -> [(その prefix, action 数)]（置き場所。load_common の規則）
NOMD_UNPLACED = {}         # 置き場所のモデルが無い prefix -> action 数（標準出力に出して報告する）
BOTO = None                # md_ops.Botocore
STATS = collections.Counter()


STRICT_EXAMPLES = True   # --review-gate-examples で False（1 行の切り替え）


def gate_ok(lines):
    """公開してよい例か。既定はコーディネーター指示 4 の字義に、試行 1 の追補で足した EXAMPLE 規則を加えたもの（ゲートが照合した
    値が全部、ALLOWED の文書化された例示値か大文字の EXAMPLE を含む値のときだけ公開。secret_gate.allowlisted_only /
    ok_value。placeholder / pattern の免除は認めない）。--review-gate-examples ではリポジトリの秘密情報ゲート
    （secret_gate.scan_line）で要確認になる行が無いことだけを見る。2026-12-01 の EXAMPLE 規則前の全件で既定 464 例、
    --review-gate-examples 115 例を外していた（sts はどちらも 7 例）。"""
    sys.path.insert(0, HERE)
    from secret_gate import allowlisted_only, scan_line
    if STRICT_EXAMPLES:
        return allowlisted_only(lines)[0]
    return all(ok for l in lines for _, ok in scan_line(l))


def request_line(model, osid):
    """ユーザー決定 2026-12-01 の範囲の要求行（method・URI・X-Amz-Target・query 系の Action / Version だけ）。"""
    nm = osid.split('#')[1]
    t = model.sh[osid].get('traits', {})
    if 'smithy.api#http' in t:
        h = t['smithy.api#http']
        return [f"{h['method']} {h['uri']} HTTP/1.1"], 'the `smithy.api#http` trait'
    if model.proto.startswith('awsJson'):
        return ['POST / HTTP/1.1', f"X-Amz-Target: {model.sid.split('#')[1]}.{nm}"], \
               f'the `{model.proto}` protocol (`X-Amz-Target: <service>.<operation>`)'
    if model.proto in ('awsQuery', 'ec2Query'):
        return ['POST / HTTP/1.1', '', f"Action={nm}&Version={model.svc.get('version', '')}"], \
               f'the `{model.proto}` protocol (`Action` and the service `version`)'
    if model.proto == 'rpcv2Cbor':
        return [f"POST /service/{model.sid.split('#')[1]}/operation/{nm} HTTP/1.1"], \
               'the Smithy RPC v2 CBOR protocol (`/service/<service>/operation/<operation>`)'
    return None, None


def boto_line(model, name, boto_names, row):
    """boto3 欄（botocore 1.44.15 の service-2.json に operation があるときだけ xform_name の名前）と、出典のパス。"""
    if not boto_names:
        return 'not listed (no boto3 client for this service in botocore 1.44.15)', []
    got, paths = [], []
    for bn in boto_names:
        s = BOTO.service(bn, row.get('version'))
        if not s:
            continue
        if s[2] != row['sdkId']:  # client ディレクトリの metadata.serviceId がモデルの sdkId と違えば使わない
            STATS['boto_serviceid_mismatch'] += 1
            continue
        paths.append(s[3])
        if name in s[1]:
            got.append(f"`{xform(name, '_')}` (client `{bn}`)")
    return (', '.join(got) if got else 'not listed in botocore 1.44.15'), paths


def generate(model_path, model_id, cli_ns, row, boto_names, removals, out_root, skill=None):
    model = Model(model_path)
    model.model_id = model_id
    bc_paths = set()
    rest = model.proto.startswith('rest')
    title = model.tr.get('smithy.api#title', model_id)
    svc_pag = model.tr.get('smithy.api#paginated', {})
    api = model.tr.get('aws.api#service', {})
    # 構造体ページ: operation の input / output を除く named shape と error shape
    io = set()
    for o in model.ops:
        op = model.sh[o]
        for k in ('input', 'output'):
            if k in op and not op[k]['target'].startswith('smithy.api#'):
                io.add(op[k]['target'])
    deps = set()
    errs = set()
    for o in model.ops:
        op = model.sh[o]
        for k in ('input', 'output'):
            if k in op and op[k]['target'] in model.sh:
                for m in (model.sh[op[k]['target']].get('members') or {}).values():
                    model.named_deps(m['target'], deps)
        for e in op.get('errors', []) + model.svc.get('errors', []):
            errs.add(e['target'])
    # エラー構造体のメンバーが指す型（ValidationException.fieldList の ValidationExceptionField、reason の enum 等）も集める。
    # 以前は入出力から辿った型だけを集めていたため、エラーからしか参照されない型の定義が出ていなかった（#1510 の Codex P2、2026-12-02）。
    for e in sorted(errs):
        for m in (model.sh.get(e, {}).get('members') or {}).values():
            model.named_deps(m['target'], deps)
    # 入出力の形状でも、他の形状のメンバーから参照されるもの（redshift の DataShare 等）は shapes ページに定義を置く。
    # 以前は deps から入出力を一律に外していたため、参照先の定義が無かった（gen24 の型定義の検査、2026-12-02）。
    # deps に入るのはメンバーから辿った形状だけなので、ここでは何も外さない。
    named = sorted(deps | errs, key=lambda x: x.split('#')[1])

    # 構造体ページの割り付け（描画した節の行数で LIMIT 行ごとに分割。ページの見出し・snippet・Notes の分を残す）
    shape_page = {}
    shape_chunks = [[]]
    lines = 0
    for sid in named:
        n = len(shape_block(model, sid, {}))
        if lines + n > LIMIT - SHAPE_OVERHEAD and shape_chunks[-1]:
            shape_chunks.append([]); lines = 0
        shape_chunks[-1].append(sid); lines += n
    # snippet に使える短い shape（モデルの定義が EX_CAP 行以内）が 1 つも無いページ（ec2 の InstanceType のように定義だけで
    # 8,000 行を超える enum 1 つのページ）には、隣のページから短い shape を 1 つ移す（隣に短い shape が 2 つ以上あるときだけ）。
    # 長い定義をそのまま snippet にするとページが LIMIT を大きく超えるため（2026-12-01 の全件生成で shapes-7.md が 10,095 行）。
    def short(x):
        return x in model.spans and model.spans[x][1] - model.spans[x][0] + 1 <= EX_CAP
    for k, ch in enumerate(shape_chunks):
        if ch and not any(short(x) for x in ch):
            for nb in (k - 1, k + 1):
                if 0 <= nb < len(shape_chunks):
                    sh_ = sorted((model.spans[x][1] - model.spans[x][0], x) for x in shape_chunks[nb] if short(x))
                    if len(sh_) >= 2:
                        shape_chunks[nb].remove(sh_[0][1]); ch.append(sh_[0][1]); STATS['shape_moved_for_snippet'] += 1
                        break
    for i, ch in enumerate(shape_chunks, 1):
        for sid in ch:
            shape_page[sid.split('#')[1]] = f'shapes-{i}.md'

    # operation ページ
    op_blocks = []
    for o in model.ops:
        op = model.sh[o]
        name = o.split('#')[1]
        t = op.get('traits', {})
        b = [f'### `{name}`', '']
        if 'smithy.api#deprecated' in t:
            dp = t['smithy.api#deprecated']
            b.append(f"- Deprecated{': ' + dp['message'] if dp.get('message') else ''}")
        d0 = md(t.get('smithy.api#documentation', ''))
        b.append(f"- {esc_emph(first_sentence(d0) if FIRST_SENTENCE else d0) or '(no description in the model)'}")
        if 'smithy.api#http' in t:
            h = t['smithy.api#http']; b.append(f"- HTTP: `{h['method']} {h['uri']}`" + (f" (success {h['code']})" if h.get('code') else ''))
        elif model.proto.startswith('awsJson'):
            b.append(f"- HTTP: `POST /` with `X-Amz-Target: {model.sid.split('#')[1]}.{name}`")
        elif model.proto in ('awsQuery', 'ec2Query'):
            b.append(f"- HTTP: `POST /` with `Action={name}`")
        elif model.proto == 'rpcv2Cbor':
            # Smithy RPC v2 CBOR の要求パス（/service/<サービス形状名>/operation/<operation 名>、Smithy-Protocol ヘッダー）
            b.append(f"- HTTP: `POST /service/{model.sid.split('#')[1]}/operation/{name}` with `Smithy-Protocol: rpc-v2-cbor`")
        # CLI: xform で作った名前を CLI v2 コマンドリファレンスの一覧で検証できたものだけ（載らないものは名前を出さない）
        clis = [f"aws {c} {xform(name, '-')}" for c in cli_ns if (c, xform(name, '-')) in CLI_REF]
        STATS['cli_listed' if clis else 'cli_not_listed'] += 1
        b.append('- CLI: ' + (', '.join(f'`{c}`' for c in clis) if clis else
                              f'not listed in the AWS CLI v2 command reference ({CLI_VER})'))
        # boto3: botocore 1.44.15 の service-2.json にある operation だけ xform_name で（SAR JSON は使わない）
        bl, bp = boto_line(model, name, boto_names, row)
        bc_paths.update(bp)
        STATS['boto_listed' if bl.startswith('`') else 'boto_not_listed'] += 1
        b.append('- boto3: ' + bl)
        # IAM actions: SAR Markdown の「API operations defined by」節（md_ops.opmap）
        acts = OPMAP.get((model_id, name), [])
        STATS['iam_listed' if acts else 'iam_not_listed'] += 1
        b.append('- IAM actions: ' + (', '.join(f'`{a}`' for a in acts) if acts else
                                      'not listed in the Service Authorization Reference'))
        # 2026-12-02（#1487 の再レビュー P0-1）: operation の説明（モデルの documentation）が名指しする権限で、上の行に無いもの。
        # SAR の action 表にある名前だけ（推測しない。aws: の condition key 等は除く）。UpdateAccessGrantsLocation の iam:PassRole 等
        named = desc_actions(t.get('smithy.api#documentation', ''), acts)
        if named:
            STATS['iam_desc_named_ops'] += 1; STATS['iam_desc_named_actions'] += len(named)
            b.append('- Also named in the description (not mapped to this operation by the Service Authorization Reference): '
                     + ', '.join(f'`{a}`' for a in named))
        pag = dict(svc_pag, **t['smithy.api#paginated']) if 'smithy.api#paginated' in t else None
        if pag:
            b.append('- Paginated: ' + ', '.join(f"{k} `{v}`" for k, v in pag.items()))
        if t.get('smithy.api#readonly') is not None and 'smithy.api#readonly' in t:
            b.append('- Read-only')
        if 'smithy.api#idempotent' in t:
            b.append('- Idempotent')
        b.append('')
        for k, lab in (('input', 'Request'), ('output', 'Response')):
            if k in op and not op[k]['target'].startswith('smithy.api#'):
                b.append(f'{lab} (`{op[k]["target"].split("#")[1]}`):')
                b.append('')
                b += member_table(model, op[k]['target'], shape_page, rest, required_col=(k == 'input'))
            else:
                b.append(f'{lab}: none')
            b.append('')
        es = [e['target'].split('#')[1] for e in op.get('errors', [])]
        if es:
            b.append('Errors: ' + ', '.join(f'[`{e}`]({shape_page.get(e, "")}#{anchor(e)})' for e in es))
            b.append('')
        # 公式例: smithy.api#examples の全件を 1 例 1 fence で（モデルファイルの連続行のまま、行番号付き）
        withheld = 0
        for a_, b_ in model.example_spans(o):
            body = model.excerpt(a_, b_)
            STATS['examples'] += 1
            if not gate_ok(body):
                withheld += 1; STATS['examples_withheld'] += 1
                continue
            ttl = next((re.match(r'^ {12}"title": (".*?"),?$', l).group(1) for l in body
                        if re.match(r'^ {12}"title": ', l)), '""')
            body, adl, fnote = example_fix(model_id, name, json.loads(ttl), body)
            if adl:
                EX_NOTES.setdefault(o, []).append(fnote)
                b += [f'Example from the model (`smithy.api#examples` of `{name}`, lines {a_}-{b_} of the model file): '
                      f'{cell(json.loads(ttl))}', '', adl, '', '```json'] + body + ['```', '']
            else:
                b += [f'Example from the model (`smithy.api#examples` of `{name}`, lines {a_}-{b_} of the model file, '
                      f'verbatim): {cell(json.loads(ttl))}', '', '```json'] + body + ['```', '']
            STATS['examples_published'] += 1
        op_blocks.append((b, o, name, withheld))

    pages = []
    cur, n, nb = [], 0, 0
    for blk in op_blocks:
        bb = sum(len(l.encode()) + 1 for l in blk[0])
        # 行数（LIMIT）に加えてバイト数でも切る（2026-12-02: s3 の operations-1.md が 1 ページで 329,648 B になり、部分版
        # SKILL.md の予備 12,000 B を足すと PR の上限 340,000 B を超えた。PAGE_BYTES は見出し・Notes の分を残した値）
        if cur and (n + len(blk[0]) > LIMIT - OP_OVERHEAD or nb + bb > PAGE_BYTES - OP_OVERHEAD_BYTES):
            pages.append(cur); cur, n, nb = [], 0, 0
        cur.append(blk); n += len(blk[0]); nb += bb
    if cur:
        pages.append(cur)

    src = f'https://github.com/aws/api-models-aws/blob/{PIN.split("@")[1]}/models/{model_id}/service/' \
          f'{os.path.basename(os.path.dirname(model_path))}/{os.path.basename(model_path)}'
    outdir = os.path.join(out_root, skill, 'references', 'api', model_id) if skill else \
        os.path.join(out_root, 'references', 'api', model_id)
    os.makedirs(outdir, exist_ok=True)
    written = []
    total = len(pages)
    index_rows = []
    for i, pg in enumerate(pages, 1):
        L = ['---', f'source: {src}', '---', '',
             f'# {title} operations ({model_id})' + (f' (part {i}/{total})' if total > 1 else ''), '',
             '## Signature / Usage', '',
             f'Operations of `{model_id}` (sdkId `{api.get("sdkId", "")}`, protocol `{model.proto}`), '
             f'from the Smithy model. Nested types link to `shapes-N.md`.', '']
        fence = None
        # 公式例を 1 件でも載せたページは要求行を置かない。1 件も無いページだけ先頭 operation の要求行（ユーザー決定の例外）
        if not any('```json' in blk for blk, *_ in pg):
            rl, how = request_line(model, pg[0][1])
            if rl:
                # 公式の例ではない。ユーザー決定の例外（値・本文の無い要求行だけ）であることを明記する
                fence = [f'Generated example (not in the official docs): the request line of `{pg[0][2]}`, built from '
                         f'{how}; no values or body.', '', '```http'] + rl + ['```', '']
                STATS['page_fence_request_line'] += 1
        L += fence or []
        L += ['## Options / Props', '']
        wh = 0
        for blk, osid, nm, w_ in pg:
            L += blk
            wh += w_
            index_rows.append((nm, f'operations-{i}.md'))
        L += ['## Notes', '',
              f'- Source: {src} (api-models-aws commit `{PIN.split("@")[1]}`, {PIN_DATE}). Generated from the Smithy '
              'JSON AST; descriptions are the model\'s `smithy.api#documentation` converted from HTML (paragraphs and '
              'list items joined with `<br>`).',
              '- Source: ' + (', '.join(u for p_ in sorted(OPPREF.get(model_id, ())) for _, u in SAR_PAGES.get(p_, [])) or
                              'https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html'
                              ' (no section maps operations of this service)') +
              f' (Service Authorization Reference, retrieved {SAR_DATE} as the Markdown twin '
              'https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are '
              'the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means '
              'the documentation does not map the operation' + (' (or that every action it maps is documented for another '
              'API; see the line below)' if any((model_id, nm) in REFINED for _b, _o, nm, _w in pg) else '') + '.' +
              (' "Also named in the description" lists permissions that the operation\'s own description names but the '
               'reference does not map to it.' if any(l.startswith('- Also named in the description') for b_, *_r in pg
                                                      for l in b_) else ''),
              ] + refined_note(model_id, [nm for _b, _o, nm, _w in pg]) + added_note(model_id, [nm for _b, _o, nm, _w in pg]) + [
              '- Source: ' + (', '.join(f'https://github.com/boto/botocore/blob/{BOTOCORE_COMMIT}/{p_}' for p_ in sorted(bc_paths))
                              or 'https://github.com/boto/botocore/tree/1.44.15/botocore/data (no client directory for this service)') +
              f' (botocore 1.44.15: tag object `{BOTOCORE_TAG_OBJ}`, commit `{BOTOCORE_COMMIT}`; Apache-2.0). boto3 '
              'method names are botocore\'s `xform_name(operation, "_")` for operations present in that file.',
              ] + review_lines(model_id, [o_ for _b, o_, _n, _w in pg] + [model.sh[o_][k_]['target'] for _b, o_, _n, _w in pg for k_ in ('input', 'output')
                                          if k_ in model.sh[o_] and not model.sh[o_][k_]['target'].startswith('smithy.api#')]) + [
              x_ for _b, o_, _n, _w in pg for x_ in EX_NOTES.get(o_, [])] + [
              np_ops_note(model_id, row),
              ] + errata_lines(model, model_id, [o_ for _b, o_, _n, _w in pg] + [model.sh[o_][k_]['target'] for _b, o_, _n, _w in pg for k_ in ('input', 'output')
                                                  if k_ in model.sh[o_] and not model.sh[o_][k_]['target'].startswith('smithy.api#')], review=False) + (
            [f'- {wh} official example(s) of the operations on this page are not shown: the secret-pattern gate '
                    'matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value '
                    'containing the uppercase placeholder marker `EXAMPLE`.'] if wh else []) + [
              '- Source: ' + (', '.join(f'https://docs.aws.amazon.com/cli/latest/reference/{c}/index.html' for c in cli_ns)
                              or 'https://docs.aws.amazon.com/cli/latest/reference/ (no namespace for this service)') +
              f' (AWS CLI v2 command reference {CLI_VER}, retrieved {SAR_DATE}). CLI commands are shown only when the '
              'reference lists them.', '',
              '## Related', '', '- [README](README.md)', '']
        fn = f'operations-{i}.md'
        open(os.path.join(outdir, fn), 'w', encoding='utf-8').write('\n'.join(L))
        written.append(fn)
    for i, ch in enumerate(shape_chunks, 1):
        if not ch:
            continue
        sp = {**shape_page}
        L = ['---', f'source: {src}', '---', '',
             f'# {title} data types ({model_id})' + (f' (part {i}/{len(shape_chunks)})' if len(shape_chunks) > 1 else ''), '',
             '## Signature / Usage', '',
             f'Structures, unions, enums and errors referenced by the operations of `{model_id}`.', '']
        # チャンク内で最も行数の少ない shape の定義を、モデルファイルの連続行のまま載せる（再直列化・切り詰めはしない）
        cand = sorted((model.spans[x][1] - model.spans[x][0], x) for x in ch if short(x)) or \
            sorted((model.spans[x][1] - model.spans[x][0], x) for x in ch if x in model.spans)
        pick = next((x for _, x in cand if gate_ok(model.excerpt(*model.spans[x]))), None)
        if pick:
            a_, b_ = model.spans[pick]
            L += [f'Snippet taken from {src}#L{a_}-L{b_} (shape `{pick.split("#")[1]}`, lines {a_}-{b_} of the model '
                  'file, verbatim):', '', '```json'] + model.excerpt(a_, b_) + ['```', '']
            STATS['shape_fence'] += 1
            if b_ - a_ + 1 > EX_CAP:
                STATS['shape_fence_over_cap'] += 1
        else:
            STATS['shape_no_fence'] += 1
        L += ['## Options / Props', '']
        for sid in ch:
            L += shape_block(model, sid, sp)
        L += ['## Notes', '', f'- Source: {src} (api-models-aws commit `{PIN.split("@")[1]}`, {PIN_DATE}).'] + \
            errata_lines(model, model_id, ch) + ['', '## Related', '', '- [README](README.md)', '']
        open(os.path.join(outdir, f'shapes-{i}.md'), 'w', encoding='utf-8').write('\n'.join(L))
        written.append(f'shapes-{i}.md')
    STATS['max_page_lines'] = max(STATS['max_page_lines'], *(len(open(os.path.join(outdir, w_), encoding='utf-8').read().split('\n'))
                                                               for w_ in written))
    R = [f'# {title} API ({model_id})', '', '| Name | Description | Path |', '|---|---|---|']
    for nm, fn in index_rows:
        R.append(f'| `{nm}` | {cell(doc_summary(model.sh[[o for o in model.ops if o.endswith("#" + nm)][0]].get("traits", {}).get("smithy.api#documentation", "")))} | [{fn}]({fn}#{anchor(nm)}) |')
    # 操作の行の後に shapes ページを 1 行ずつ載せる（試行 PR 1 の Codex P2。shapes が 1 ページなら接尾辞なしの Data types）
    sps = [w_ for w_ in written if w_.startswith('shapes-')]
    for w_ in sps:
        lab = 'Data types' if len(sps) == 1 else f'Data types ({w_[:-3]})'
        R.append(f'| {lab} | Structures, unions, enums and errors referenced by the operations of `{model_id}`. | [{w_}]({w_}) |')
    open(os.path.join(outdir, 'README.md'), 'w', encoding='utf-8').write('\n'.join(R) + '\n')
    written.append('README.md')
    return outdir, written, len(model.ops), len(named), title, md(strip_notices(model.tr.get('smithy.api#documentation', '')))


PAGE_BYTES = 300000   # operation ページ 1 枚のバイト数の上限（PR の上限 340,000 B − 部分版 SKILL.md の予備 12,000 B − README の行の余裕）
OP_OVERHEAD_BYTES = 12000  # 見出し・要求行・Notes のバイト数の見込み
OP_OVERHEAD = 40      # operation ページの見出し・要求行・Notes の行数の見込み（LIMIT から差し引く）
SHAPE_OVERHEAD = 60   # shapes ページの見出し・snippet（最も短い shape）・Notes の行数の見込み


def shape_block(model, sid, shape_page):
    s = model.sh[sid]
    nm = sid.split('#')[1]
    tr = s.get('traits', {})
    L = [f'### {nm}', '']
    # httpError trait が無いエラー（awsJson / awsQuery のモデルに多い）は HTTP の部分を出さない（状態コードを推測しない。
    # 以前は "HTTP )" と空のまま出していた。#1510 の更新で発見、2026-12-02）
    kind = s['type'] + ((f" (error, {tr['smithy.api#error']}, HTTP {tr['smithy.api#httpError']})"
                         if 'smithy.api#httpError' in tr else f" (error, {tr['smithy.api#error']})")
                        if 'smithy.api#error' in tr else '')
    L.append(f'- Kind: {kind}')
    if tr.get('smithy.api#documentation'):
        d1 = md(tr['smithy.api#documentation'])
        L.append(f"- {esc_emph(first_sentence(d1) if FIRST_SENTENCE else d1)}")
    L.append('')
    if s['type'] in ('enum', 'intEnum'):
        L += ['| Value | Description |', '|---|---|']
        for mn, m in (s.get('members') or {}).items():
            v = m.get('traits', {}).get('smithy.api#enumValue', mn)
            L.append(f"| `{v}` | {cell(md(m.get('traits', {}).get('smithy.api#documentation', '')))} |")
    else:
        L += member_table(model, sid, shape_page, False, required_col=True)
    L.append('')
    return L


def desc_actions(doc, shown):
    """説明（HTML）に出てくる `<prefix>:<Action>` のうち、SAR の action 表にあり、shown に無いもの（出現順）。"""
    out = []
    for p_, a_ in re.findall(r'(?<![A-Za-z0-9:/-])([a-z0-9][a-z0-9-]*):([A-Z][A-Za-z0-9]+)\b', doc or ''):
        x = f'{p_}:{a_}'
        if p_ != 'aws' and a_ in SAR_ACTIONS.get(p_, ()) and x not in shown and x not in out:
            out.append(x)
    return out


def added_note(model_id, names):
    """衝突なしで足した同名 action（このページの分）の Notes の行（0 行か 1 行）。"""
    hit = [(n, ADDED[(model_id, n)]) for n in names if (model_id, n) in ADDED]
    if not hit:
        return []
    return ['- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry '
            'does not list these actions, but their own entries in the actions table link to the operation\'s API Reference '
            'page. ' + ' | '.join(f"`{n}`: " + '; '.join(f'`{a}` (linked to {u})' for a, u in lst) for n, lst in hit) + '.']


def refined_note(model_id, names):
    """md_ops.refine で節の項目を使わなかった operation（このページの分）の Notes の行（0 行か 1 行）。節の action と、その
    action 表のリンク先（別 API の operation ページ）を書き、読み手が SAR で確かめられるようにする。"""
    hit = [(n, REFINED[(model_id, n)]) for n in names if (model_id, n) in REFINED]
    if not hit:
        return []
    parts = []
    for n, (acts, conf, add) in hit:
        cl = '; '.join(f"`{a}` to {' and '.join(urls)}" for a, urls in conf)
        kept = [a for a in acts if a not in [c for c, _ in conf]]
        txt = (f"`{n}`: the entry lists {', '.join(f'`{a}`' for a in acts)}; the actions table links {cl}, so "
               f"{'that action is' if len(conf) == 1 else 'those actions are'} not shown")
        if kept:
            txt += f"; kept: {', '.join(f'`{a}`' for a in kept)}"
        if add:
            txt += '; added: ' + '; '.join(f'`{a}`, which the actions table links to {u}' for a, u in add)
        if not kept and not add:
            txt += '; shown as "not listed" because no other action is documented for this operation'
        parts.append(txt)
    return ['- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" '
            'entry of these operations lists actions whose own entries in the actions table link to an operation of '
            'another API (the reference lists same-named operations of several APIs under one entry); only those actions '
            'are left out. ' + ' | '.join(parts) + '.']


def np_ops_note(model_id, row):
    """Notes の「載せていないもの」の行（data/not_published.tsv の件数だけ。名前は書かない）。サービス単位の件数で、
    分割した各ページに同じ文を置く（合計の照合は各サービス 1 回だけ数える）。"""
    c = NP.get(('model', model_id), {})
    parts = []
    if c.get('opmap_json_only'):
        parts.append(f"maps {c['opmap_json_only']} operation(s) of this service to IAM actions that the documentation does "
                     'not map (shown as "not listed")')
    if c.get('opmap_differ'):
        parts.append(f"maps {c['opmap_differ']} operation(s) to a different set of actions (the documentation's set is shown)")
    for p_, n_, named in NOMD_AT.get(model_id, []):
        # prefix 名を出すのは、それがこのモデル自身の arnNamespace / sigv4 / endpointPrefix（モデル由来の名前）のときだけ。
        # elasticfilesystem-endpoint / s3files-endpoint は SAR JSON にしか無い名前なので出さない（ユーザー決定 6）
        parts.append(f'lists {n_} action(s) for the IAM prefix `{p_}`, which the documentation does not list yet' if named
                     else f'lists {n_} action(s) under another IAM prefix related to this service (name not shown), '
                          'which the documentation does not list yet')
    if not parts and not boto_for(row, None):
        # sar_json_counts.py は JSON の operation を SDK 名（boto3 名）で引くので、boto3 名の無いモデル（3 件、57 operation）は
        # 照合していない。「none」と書くと照合済みに読めるため、照合していないことを書く
        return ('- Not published: not compared for this service. The Service Authorization Reference JSON (used only for a '
                'local cross-check; it states no license) is matched to operations by boto3 client name, and this service '
                'has none.')
    if not parts:
        return ('- Not published: none for this service. The Service Authorization Reference JSON is used only for a '
                'local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.')
    return ('- Not published (counts for the whole service): the Service Authorization Reference JSON ' + '; '.join(parts) +
            '. The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.')


def load_common(model_dir, full_md, llms, bc_data, np_tsv):
    """公開物の材料を読む（SAR JSON は読まない）。OPMAP / OPPREF / SAR_PAGES / NP / NOMD / BOTO / CLI_REF を埋める。"""
    global BOTO
    sys.path.insert(0, HERE)
    from md_ops import load_md, opmap, refine, Botocore
    from gen_iam import slugs, load_np
    rows = list(csv.DictReader(open(os.path.join(os.path.dirname(HERE), 'services.tsv'), encoding='utf-8'), delimiter='\t'))
    mdp = load_md(full_md)
    mops = {r['id']: {o.split('#')[1] for o in Model(os.path.join(model_dir, r['file'])).ops} for r in rows}
    auth, pref, stat = opmap(mdp, rows, mops, {r['id']: boto_for(r, None) for r in rows})
    # 2026-12-02（試行 PR #1487 の P0）: 節の項目が別 API の同名 operation のもの（SAR が名前で畳んだもの）を、action 表の
    # リンクで検出して外す（md_ops.refine）。not_published.tsv（sar_json_counts.py）は検証前の対応と JSON を比べた件数のまま
    ref, changes, _ns, added = refine(mdp, rows, mops, {r['id']: boto_for(r, None) for r in rows}, auth)
    OPMAP.update(ref); OPPREF.update(pref); REFINED.update(changes); ADDED.update(added)
    for p_, svc in mdp.items():
        SAR_ACTIONS[p_] = set(svc['actions'])
    for (mid, _op), lst in added.items():
        for a, _u in lst:
            OPPREF.setdefault(mid, set()).add(a.partition(':')[0])
    # 明示のリンクで載せた action の prefix の節も Notes の Source に出す（s3-control の s3-outposts:* は S3 on Outposts の
    # action 表から来るので list_s3-outposts.html を出典に足す。2026-12-02、advisor 点検）
    for (mid, _op), (_a, _c, shown) in changes.items():
        for a, _u in shown:
            OPPREF.setdefault(mid, set()).add(a.partition(':')[0])
    STATS['iam_refined_conflict_ops'] = len(changes)
    STATS['iam_refined_withheld'] = sum(1 for k in changes if not ref.get(k))
    STATS['iam_added_same_name_ops'] = len(added)
    STATS['iam_added_same_name_actions'] = sum(len(v) for v in added.values())
    # gen_iam.py の operation 表（SAR の節をそのまま写す）の Notes に書くため、検証で使わなかった項目の (prefix, operation,
    # SDK client) を残す（main が <out>.refined.tsv に書く）
    from md_ops import model_keys
    for r in rows:
        mid = r['id']
        ks = model_keys(r, boto_for(r, None))
        for (m_, op), (acts, conf, shown) in changes.items():
            if m_ != mid:
                continue
            for p_, svc in mdp.items():
                for o_, sdk, a_ in svc['opitems']:
                    if o_ == op and (set(sdk) & set(boto_for(r, None)) if sdk else p_ in ks):
                        # 2026-12-03（#1826 の Codex P1）: 節の項目が割り当たる全モデル（item_models）も書く。gen_iam.py は 1 モデルにしか
                        # 割り当たらない項目だけを検証後の対応で置き換え、複数モデルに割り当たる項目は行に注記する
                        im = sorted(r2['id'] for r2 in rows if op in mops[r2['id']] and
                                    (set(boto_for(r2, None)) & set(sdk) if sdk else p_ in model_keys(r2, boto_for(r2, None))))
                        REFINED_ROWS.append((p_, op, ','.join(sdk) or '-', mid, ','.join(ref.get((mid, op), [])) or '-',
                                             ','.join(im)))
    STATS.update({'md_items_' + k: v for k, v in stat.items()})
    load_errata(os.path.join(DATA, 'errata.tsv'))
    load_review_notes(os.path.join(DATA, 'review_notes.tsv'))
    load_example_fixes(os.path.join(DATA, 'example_fixes.tsv'))
    SAR_PAGES.update(slugs(llms))
    NP.update(load_np(np_tsv))
    for (sc, nm), v in NP.items():
        if sc == 'prefix-no-md':
            NOMD[nm] = v['json_only_actions']
    # md に節が無い prefix の件数の置き場所: arnNamespace / sigv4 / endpointPrefix がその prefix と同じモデル。無ければ
    # arnNamespace + "-" で始まる prefix（elasticfilesystem-endpoint -> efs、s3files-endpoint -> s3files）。どちらも無いものは
    # NOMD_UNPLACED（aws-catalog）。
    for p_, n_ in sorted(NOMD.items()):
        at = [r['id'] for r in rows if p_ in (r['arnNamespace'], r['sigv4'], r['endpointPrefix'])]
        named = bool(at)
        at = at or [r['id'] for r in rows if r['arnNamespace'] and p_.startswith(r['arnNamespace'] + '-')]
        for mid in at:
            NOMD_AT.setdefault(mid, []).append((p_, n_, named))
        if not at:
            NOMD_UNPLACED[p_] = n_
    print('no-md prefixes placed', {p_: [m for m, v in NOMD_AT.items() if any(x[0] == p_ for x in v)] for p_ in NOMD},
          'unplaced', NOMD_UNPLACED)
    BOTO = Botocore(bc_data)
    ref = os.path.join(os.path.dirname(HERE), 'cli_ref_commands.tsv')
    for l in open(ref, encoding='utf-8').read().split('\n')[1:]:
        if l:
            CLI_REF.add(tuple(l.split('\t')))
    return rows, None, None


def boto_for(row, sdk_names):
    # cli 列（改名適用済み）から boto3 名へ戻す
    rev = {'s3api': 's3', 'deploy': 'codedeploy', 'configservice': 'config', 'eventsv2': 'eventbridgev2'}
    return [rev.get(c, c) for c in row['cli'].split(',') if c != '-']


def main():
    global FIRST_SENTENCE, STRICT_EXAMPLES
    if '--review-gate-examples' in sys.argv:
        STRICT_EXAMPLES = False
        sys.argv.remove('--review-gate-examples')
    if '--first-sentence' in sys.argv:
        FIRST_SENTENCE = True
        sys.argv.remove('--first-sentence')
    mode = sys.argv[1]
    model_dir = sys.argv[2]
    rows, auth, sdk_names = load_common(model_dir, *sys.argv[3:7])
    sys.argv[3:7] = ['-']  # 以前の <sar json dir> の位置を 1 つ残し、以降の引数の番号（out = argv[4]）を変えない
    removals = cli_removals()
    byid = {r['id']: r for r in rows}
    if mode in ('page', 'skills'):
        # page: <out>/references/api/<id>/（旧レイアウト）。skills: <out>/<skill>/references/api/<id>/ と
        # <out>/<skill>/references/api/README.md（service_map.M で担当スキルを引く。OUT は <out>/OUT/ に出す）
        out = sys.argv[4]
        ids = [r['id'] for r in rows] if sys.argv[5:] == ['--all'] else sys.argv[5:]
        sys.path.insert(0, HERE)
        from service_map import M as SMAP
        per_skill = collections.defaultdict(list)
        for mid in ids:
            r = byid[mid]
            cli = [c for c in r['cli'].split(',') if c != '-']
            sk = SMAP[mid] if mode == 'skills' else None
            outdir, written, nops, nshapes, title, sdoc = generate(os.path.join(model_dir, r['file']), mid, cli, r,
                                                                   boto_for(r, sdk_names), removals, out, sk)
            tl = sum(len(open(os.path.join(outdir, w), encoding='utf-8').read().splitlines()) for w in written)
            tb = sum(os.path.getsize(os.path.join(outdir, w)) for w in written)
            print(f'{mid}: skill={sk} ops={nops} shapes={nshapes} files={len(written)} lines={tl} bytes={tb}')
            per_skill[sk].append((mid, title, sdoc))
        if mode == 'skills':
            for sk, lst in per_skill.items():
                R = ['# API reference', '', '| Name | Description | Path |', '|---|---|---|']
                for mid, title, sdoc in sorted(lst):
                    R.append(f'| {cell(title)} (`{mid}`) | {cell(summary(sdoc)) or "(no description in the model)"} | '
                             f'[{mid}/README.md]({mid}/README.md) |')
                open(os.path.join(out, sk, 'references', 'api', 'README.md'), 'w', encoding='utf-8').write('\n'.join(R) + '\n')
        # 正誤の行が 1 件も当たらない errata.tsv の行は、誤りが直ったか match が古い（全件生成のときだけ止める）
        if sys.argv[5:] == ['--all']:
            stale = [e['_line'] for e in ERRATA if not ERRATA_USED[e['_line']]]
            print('errata applied', {k: v for k, v in sorted(ERRATA_USED.items())}, 'stale lines', stale)
            if stale:
                raise SystemExit(f'errata.tsv lines did not match any model documentation: {stale}')
            rstale = [r['_line'] for r in REVIEW_NOTES if not REVIEW_USED[r['_line']]]
            print('review notes applied', {k: v for k, v in sorted(REVIEW_USED.items())}, 'stale lines', rstale)
            if rstale:
                raise SystemExit(f'review_notes.tsv lines did not match any page: {rstale}')
            xstale = [r['_line'] for r in EXAMPLE_FIXES if not EXAMPLE_FIX_USED[r['_line']]]
            print('example fixes applied', {k: v for k, v in sorted(EXAMPLE_FIX_USED.items())}, 'stale lines', xstale)
            if xstale:
                raise SystemExit(f'example_fixes.tsv lines did not match any example: {xstale}')
        STATS['errata_rows'] = len(ERRATA); STATS['errata_hits'] = sum(ERRATA_USED.values())
        with open(out.rstrip('/') + '.refined.tsv', 'w', encoding='utf-8') as w:
            w.write('prefix\toperation\tsdk_client\tmodel\tshown\titem_models\n')
            for row_ in sorted(set(REFINED_ROWS)):
                w.write('\t'.join(row_) + '\n')
        print('stats', dict(sorted(STATS.items())))
    elif mode == 'measure':
        import tempfile
        out_tsv = sys.argv[4]
        tmp = os.path.join(os.path.dirname(out_tsv), 'gen-measure')
        with open(out_tsv, 'w', encoding='utf-8') as w:
            w.write('id\tops\tshapes\tfiles\tlines\tbytes\n')
            for r in rows:
                cli = [c for c in r['cli'].split(',') if c != '-']
                outdir, written, nops, nshapes, _t, _d = generate(os.path.join(model_dir, r['file']), r['id'], cli,
                                                                  r, boto_for(r, sdk_names), removals, tmp)
                tl = sum(len(open(os.path.join(outdir, x), encoding='utf-8').read().splitlines()) for x in written)
                tb = sum(os.path.getsize(os.path.join(outdir, x)) for x in written)
                w.write(f"{r['id']}\t{nops}\t{nshapes}\t{len(written)}\t{tl}\t{tb}\n")
        print('measured', len(rows))


if __name__ == '__main__':
    main()
