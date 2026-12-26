#!/usr/bin/env python3
"""api-models-aws（Smithy JSON AST）から、サービスごとの operation 表と構造体表のページを機械生成する（Phase 0 の試作）。

使い方（2026-12-01 改訂。SAR JSON は引数に取らない）:
  python3 -I gen_ops.py skills  <api-models-aws dir> <sar full.md> <sar llms.txt> <botocore data dir> <not_published.tsv> <out root> --all|<id>...
  python3 -I gen_ops.py measure <api-models-aws dir> <sar full.md> <sar llms.txt> <botocore data dir> <not_published.tsv> <out tsv>
出力（skills モード）: <out>/<skill>/references/api/<model id>/{README.md, operations-N.md, shapes-N.md} と
<out>/<skill>/references/api/README.md（担当は service_map.M。OUT は <out>/OUT/）

2026-12-01 改訂（ユーザー決定 6、aws-skills-phase0.md「試行前のユーザー決定」と main の判断）:
- 公開物は SAR の Markdown・api-models-aws・botocore 1.45.8 だけから作る。SAR JSON は読まない。
  IAM action 欄は md_ops.opmap（SAR Markdown の「API operations defined by」節）、boto3 欄は botocore 1.45.8 の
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
  CLI 欄は xform で作った名前が CLI v2 コマンドリファレンス 2.44.7 の一覧（cli_ref_commands.tsv、cli_ref_list.py が作る）に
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
PIN = 'aws/api-models-aws@2db75858fb106a3570a7f936172e785c7b2f12c1'
PIN_DATE = '2026-12-23'          # api-models-aws の pin コミットの日付
SAR_DATE = '2026-12-26'          # SAR Markdown（data/sar_full.md）と CLI v2 コマンドリファレンスの取得日
CLI_VER = '2.44.8'               # CLI v2 コマンドリファレンスの版（cli_ref_commands.tsv の出典）
EX_CAP = 60                      # shapes ページの snippet が長いかどうかの集計用（例の掲載には上限を設けない）


# ---------- 名前変換（botocore xform_name の再実装） ----------
_first_cap = re.compile('(.)([A-Z][a-z]+)')
_end_cap = re.compile('([a-z0-9])([A-Z])')
_special = re.compile('[A-Z]{2,}s$')
_XCACHE = {}
# botocore 1.45.8 の botocore/__init__.py 36〜211 行（_xform_cache の辞書リテラル）の写し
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
EMPTY_DROP = {'para'}   # 空の自己終了タグとして捨てる名前（gen69。_H2M.handle_startendtag）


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
        self.code_at = None   # <code> の開始 ` の self.out 上の位置と、その前の self.ticks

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
            self.code_at = (len(self.out), self.ticks)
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
        # 2026-12-14（gen69、PR #2984 の Codex / Antigravity P2 x3、macie2 SensitivityInspectionTemplateIncludes
        # .managedDataIdentifierIds）: 属性の無い空の自己終了タグ <para/> は中身の無い段落の名残なので、コードの外では
        # 何も出さない（以前は本文 "\<para/>" として残り、直前の </p> の区切りと合わせて末尾が "<br>\<para/>" になった）。
        # 対象は EMPTY_DROP の名前だけ（固定のモデルで 1 箇所）。<p/> は既に空の段落区切りになり文字を出さないので変えない
        # （"a<p/>b" の区切りを消すと 483 箇所の出力が変わる）。<code> の中は従来どおり文字として残す
        if tag in EMPTY_DROP and not attrs and not self.in_code:
            return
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
            # 2026-12-14（PR #2959 の Codex P1）: 中身に ` を含む <code>（sns SetPlatformApplicationAttributes の
            # <code>SERVICE_JSON=`jq @json <<< cat service.json`</code>）は 1 個の ` で囲むとスパンが中の ` で閉じ、md() が
            # 空のスパン（中の閉じ ` と </code> の `）を消して `SERVICE_JSON=`jq ... service.json. になっていた。
            # 中身を \x05 で囲んで残し、md() が中の ` の最長の連続より長い ` の列で囲む（CommonMark のコードスパン）。
            # ` の数（self.ticks）は <code> の前の値に戻す（スパン全体をコードの外から見て 1 つの塊にする）
            if self.code_at is not None:
                i, t0 = self.code_at
                inner = ''.join(self.out[i + 1:-1])
                if CODE_TICK_RULE(inner):
                    del self.out[i:]
                    self.out.append('\x05' + inner.replace('\x02', ' ') + '\x05'); self.ticks = t0
                self.code_at = None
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


def CODE_TICK_RULE(inner):
    # 長い区切りで囲む <code> の条件（2026-12-14）: 中身が ` で始まるか終わるもの。このときだけ従来の出力は中身の端の ` と
    # <code> の ` が空のスパンになって md() に消され、閉じない ` が残る（sns の SERVICE_JSON=`...`、braket・abuse-signal の
    # <code>`</code>、codeartifact）。中身の途中にだけ ` がある <code>（sfn の `" # % \ ^ | ~ ` $ & , ; : /`、rds の
    # --query '...==`true`...'、sqs・sns の句読点の一覧）も同じ規則で直るが、origin/main の 2 ページ（sfn shapes-1.md、
    # rds operations-6.md）が変わるため今回は対象にしない（_README.txt の 2026-12-14 gen65 の項の未解決点）
    # 2026-12-15（gen71、PR #2999 の Antigravity P2 で同じ型を constraints() に見つけたため）: 中身のどこかに ` があれば
    # 長い区切りにする（上の未解決点を解消。sfn shapes-1.md・rds operations-6.md 等の origin/main のページも変わる）
    return '`' in inner


def code_span(c):
    """c をそのまま表す CommonMark のコードスパン（2026-12-15、gen71）。c に ` が無ければ従来どおり 1 個の ` で囲む。
    ` があれば中身の ` の最長の連続 + 1 個の ` で囲み、両端に空白を 1 つずつ入れる（CommonMark は両端が空白のとき 1 つずつ
    除くので、` で始まる・終わる中身も区切りと繋がらない）。表のセルの '|' -> '\\|' は cell() が従来どおり後から行う。
    md() の <code>（_tick_span）と constraints() の pattern がこれを使う（PR #2999 の Antigravity P2 = payment-cryptography
    EmailAddress の pattern の ` で 1 個の ` のスパンが途中で閉じていた）"""
    if '`' not in c:
        return '`' + c + '`'
    n = max(len(r) for r in re.findall(r'`+', c)) + 1
    return '`' * n + ' ' + c + ' ' + '`' * n


def _tick_span(m):
    # \x05...\x05（中身に ` を含む <code>）を code_span() のコードスパンにする（空なら何も出さない）
    c = m.group(1).strip()
    if not c:
        return ''
    return code_span(c)


def code_split(s):
    """CommonMark の規則で s をコードスパンの外と中に分ける（偶数番目 = 外、奇数番目 = 区切りの ` を含むスパン全体）。
    n 個の ` の列は次の同じ長さの列で閉じ、閉じる列が無ければ文字として外に残す。esc_emph() が ` の 2 個以上の列
    （_tick_span が作る区切り）を含む文字列にだけ使う（含まない文字列は従来どおり ` の偶奇で分け、既存ページの出力を変えない）"""
    out, buf, i = [], '', 0
    while i < len(s):
        m = re.match(r'`+', s[i:])
        if not m:
            buf += s[i]; i += 1; continue
        run = m.group(0)
        close = re.search(r'(?<!`)' + run + r'(?!`)', s[i + len(run):])
        if not close:
            buf += run; i += len(run); continue
        j = i + len(run) + close.end()
        out += [buf, s[i:j]]; buf = ''; i = j
    out.append(buf)
    return out


def md(doc):
    if not doc:
        return ''
    # `(?<!` のような生の `<!` / `<?` は HTMLParser がコメント扱いで飲み込むため、文字として残す
    doc = re.sub(r'<(?=[!?](?!--))', '&lt;', doc)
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
        keep = []
        seg = re.sub('\x05([^\x05]*)\x05', lambda m: keep.append(_tick_span(m)) or f'\x06{len(keep) - 1}\x06', seg)
        seg = re.sub(r'`\s*([^`]*?)\s*`', lambda m: f'`{m.group(1)}`' if m.group(1) else '', seg)
        seg = re.sub('\x06(\\d+)\x06', lambda m: keep[int(m.group(1))], seg)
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
    # ` の 2 個以上の列（md() の _tick_span が作る区切り）を含むときは CommonMark の規則で分ける（2026-12-14）
    multi = '``' in s
    parts = code_split(s) if multi else s.split('`')
    for i in range(0, len(parts), 2):
        # 語の内側にない _（"awsdms_ apply" の語末、"_1" の語頭）を \\_ にする（MD037。2026-12-01 に語末を追加）
        parts[i] = re.sub(r'(?<![\\A-Za-z0-9])_|(?<![\\])_(?![A-Za-z0-9])', r'\\_', parts[i])
        parts[i] = parts[i].replace('][', ']\\[')  # "[:port][/path]" 等を参照リンクと解釈させない（MD052）
        # 説明文中の正規表現 "^[a-z0-9](([a-z0-9]|-(?!-))*...)" をインラインリンクと解釈させない（md() が作るリンクは
        # 絶対 URL だけなので、http(s) で始まらない "](" はリンクではない）
        parts[i] = re.sub(r'\]\((?!https?://)', ']\\\\(', parts[i])
        # md() は <b> / <strong> を落とすので、コードスパン外の * はすべて文字。** も \\*\\* にする（kendra の "**/!(*.module).ts"）
        parts[i] = re.sub(r'(?<!\\)\*', r'\\*', parts[i])
    return ''.join(parts) if multi else '`'.join(parts)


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


def constraints(model, m, pat_fix=None):
    """メンバーとターゲットの制約 trait を 1 セル分の文字列にする。pat_fix は (old, new): 実効の pattern の中の old を new に
    置き換える（gen96、kind adapted の `pattern:` 行。adapted_pattern）。"""
    out = []
    # gen94（PR #3271 の Codex P2 = cost-optimization-hub の maxResults に range 0..1000 と 0..100 が並んだ）: Smithy では
    # メンバーに付けた trait が target の同名の trait を置き換える（値の併合はしない）。length / range / pattern は、メンバーに
    # その trait があればメンバーの値だけ、無ければ target の値を出す（実効の制約だけ）
    # 並び順は従来どおり（メンバーの trait、続いて target の trait）。target の trait はメンバーに同名が無いときだけ
    mt_ = m.get('traits', {})
    for src in (mt_, {k: v for k, v in model.sh.get(m['target'], {}).get('traits', {}).items() if k not in mt_}):
        if 'smithy.api#length' in src:
            l = src['smithy.api#length']; out.append(f"length {l.get('min', '')}..{l.get('max', '')}")
        if 'smithy.api#range' in src:
            r = src['smithy.api#range']; out.append(f"range {r.get('min', '')}..{r.get('max', '')}")
        if 'smithy.api#pattern' in src:
            # パターン内の制御文字（JSON で \t \n 等をデコードした実文字）は表を壊すので、エスケープ表記に戻す
            raw = src['smithy.api#pattern']
            if pat_fix and pat_fix[0] in raw:
                raw = raw.replace(pat_fix[0], pat_fix[1])
            pat = ''.join({'\t': '\\t', '\n': '\\n', '\r': '\\r'}.get(ch, ch) for ch in raw)
            out.append(f"pattern {code_span(pat)}")   # ` を含むパターン（37 個）は長い区切り（gen71）
    mt = m.get('traits', {})
    if 'smithy.api#default' in mt and mt['smithy.api#default'] is not None:
        # 2026-12-13（#2890 の Codex P1 = api-gateway Integration.timeoutInMillis の default 0 と説明の既定 29,000 ms）: モデルの
        # smithy.api#default（メンバーを省いたときのモデル上の値）であってサービスの既定値ではないため、「model default」と書く
        out.append(f"model default `{json.dumps(mt['smithy.api#default'])}`")
    if 'smithy.api#deprecated' in mt:
        dp = mt['smithy.api#deprecated']
        out.append('deprecated' + (f": {dp.get('message')}" if dp.get('message') else ''))
    if 'smithy.api#sensitive' in model.sh.get(m['target'], {}).get('traits', {}):
        out.append('sensitive')
    return '; '.join(dict.fromkeys(out))


def location(m, output=False):
    t = m.get('traits', {})
    # 2026-12-13（#2890 の Codex P0 = api-gateway の ApiKeys.position 等）: httpLabel / httpQuery / httpQueryParams は操作の
    # 入力のトップレベルのメンバーにだけ効き、出力の構造（入力と型を共有するもの）では無視される（Smithy の HTTP バインディングの
    # 仕様）。出力の表では body にする
    if output and ('smithy.api#httpLabel' in t or 'smithy.api#httpQuery' in t or 'smithy.api#httpQueryParams' in t):
        return 'body'
    if 'smithy.api#httpLabel' in t:
        return 'uri'
    if 'smithy.api#httpQuery' in t:
        return f"query `{t['smithy.api#httpQuery']}`"
    if 'smithy.api#httpHeader' in t:
        return f"header `{t['smithy.api#httpHeader']}`"
    if 'smithy.api#httpPrefixHeaders' in t:
        return f"headers `{t['smithy.api#httpPrefixHeaders']}*`"
    # httpQueryParams（map のキーと値をそれぞれクエリパラメーターとして送る。名前は固定されない）は、httpPrefixHeaders の
    # `x-amz-meta-*` と同じ書き方で query `*` とする（2026-12-13、#2870 の Codex P0 = amp ListScrapersRequest.filters が body
    # になっていた。以前は該当なしで 'body' に落ちていた）
    if 'smithy.api#httpQueryParams' in t:
        return 'query `*`'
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
        # kind adapted（2026-12-13、#2880 の Codex P0 = cloudtrail-data AuditEvent.eventDataChecksum の未クォートの $eventdata）:
        # 公式の記述の誤りではなく、安全性のために例を直したもの。table_text で表のセルを置き換え、そのシェイプの表の直前に
        # `Adapted (not in the official docs): <display>`、Notes に `- Adapted from the official docs: <comment>` を置く（出典の列は空）
        if r['kind'] not in ('inconsistency', 'corrected', 'adapted'):
            raise SystemExit(f'errata.tsv:{i}: kind must be inconsistency, corrected or adapted')
        if r['kind'] == 'adapted' and not ((r.get('table_text') or '').strip() and r['display'] and r['comment'] and r['member'] not in ('-', '*')):
            raise SystemExit(f'errata.tsv:{i}: kind adapted needs member, display, comment and table_text')
        # match が `pattern:` で始まる行（2026-12-14、#2925 の local-llm P1 = bedrock-agent の TaggableResourcesArn の `/d{12}`）:
        # 説明ではなく、メンバーに効く smithy.api#pattern（メンバー自身か target の trait）に `pattern:` の後ろの文字列がある行。
        # 公式の正規表現は自作の正規表現に差し替えないので kind inconsistency だけ（表のセルは verbatim のまま、Notes に 1 行）
        # gen96（PR #3273 の local-llm P1 = devops-agent の returnToEndpoint の pattern が AWS 社内環境のドメインを並べる）:
        # kind adapted の `pattern:` 行は、Constraints のセルの pattern の中の match（`pattern:` の後ろ）を table_text に置き換える
        # （説明のセルは置き換えない）。表の直前の Adapted 行と Notes の行は他の adapted 行と同じ
        # gen127: `pattern:` の後ろが空の match は、空文字列が常にどの pattern にも含まれるため当たり判定が常に真になり、
        # kind adapted では table_text が pattern の文字の間ごとに入って表が壊れる。load の時点で止める
        # gen128: kind adapted の table_text が空・空白だけの行も同じ理由（表のセルが空になる、含むかの検査が常に真）で止める。
        # 独立の検査 tools/check_errata.py（cell_check）も同じ行を E4 の NG にする
        if r['match'].startswith('pattern:') and not r['match'][len('pattern:'):].strip():
            raise SystemExit(f'errata.tsv:{i}: a pattern: row needs a non-empty string after pattern:')
        if r['match'].startswith('pattern:') and r['kind'] == 'adapted':
            if r['member'] in ('-', '*') or r['shape'] == '*' or not (r.get('table_text') or '').strip():
                raise SystemExit(f'errata.tsv:{i}: an adapted pattern: row needs a shape, a member and table_text')
        elif r['match'].startswith('pattern:') and (r['kind'] != 'inconsistency' or r['member'] in ('-', '*')
                                                     or r.get('table_text')):
            raise SystemExit(f'errata.tsv:{i}: a pattern: row needs kind inconsistency, a member and no table_text')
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


def example_fix_apply(r, body):
    """example_fixes.tsv の 1 行を例の本文（行のリスト）に当てた結果。old がちょうど count 回出なければ None。
    列 scope（2026-12-13、#2878 = rds の例の末尾カンマ）: 空は本文全体、last は最後の行だけ（モデルの examples 配列で次の例との
    区切りになる閉じ括弧の後の `,` を外す。fence_audit.py も同じ規則）。"""
    cnt = int(r.get('count') or 1)
    if (r.get('scope') or '') == 'last':
        if not body or body[-1].count(r['old']) != cnt:
            return None
        return body[:-1] + [body[-1].replace(r['old'], r['new'])]
    if (r.get('scope') or '') != '':
        raise SystemExit(f'example_fixes.tsv:{r["_line"]}: unknown scope {r["scope"]!r}')
    txt = '\n'.join(body)
    if txt.count(r['old']) != cnt:
        return None
    return txt.replace(r['old'], r['new']).split('\n')


def example_fix(model_id, op, title, body):
    """-> (本文, adapted の行 or None, Notes の行 or None)。scope omit の行は (None, None, Notes の行)（例を載せない）"""
    for r in EXAMPLE_FIXES:
        if r['model'] == model_id and r['operation'] == op and r['title'] == title:
            # scope omit（2026-12-13、#2916 = rds PurchaseReservedDBInstancesOffering の例の必須入力が空文字列）: 実行できない
            # 公式例を載せず、Notes に `- Omitted: <note>` を置く（old / new / adapted は空）。Adapted による値の捏造はしない
            if (r.get('scope') or '') == 'omit':
                if r['old'] or r['new'] or r['adapted'] or not r['note']:
                    raise SystemExit(f'example_fixes.tsv:{r["_line"]}: scope omit needs note and empty old / new / adapted')
                EXAMPLE_FIX_USED[r['_line']] += 1
                STATS['examples_omitted'] += 1
                return None, None, f'- Omitted: {r["note"]}'
            cnt = int(r.get('count') or 1)   # 列 count（2026-12-03 追加）: old がちょうど何回出るか（既定 1）
            new = example_fix_apply(r, body)
            if new is None:
                raise SystemExit(f'example_fixes.tsv:{r["_line"]}: old text not found exactly {cnt} times '
                                 f'in {model_id} {op} (scope {r.get("scope") or "body"})')
            EXAMPLE_FIX_USED[r['_line']] += 1
            return (new, f'Adapted (not in the official docs): {r["adapted"]}',
                    f'- Adapted from the official docs: {r["note"]}')
    return body, None, None


# モデル単位の Notes の行（2026-12-14、#2949 の Codex P1 = Amazon Inspector Classic の inspector に終了の告知が無い）。
# data/model_notes.tsv の列: model / note（operations ページの ## Notes の先頭に置く 1 行）/ evidence（` ||| ` 区切りの
# `<url> => <文字列>`。文字列は data/errata-src/ に保存した公式ページの Markdown twin に verbatim で、url は note に含まれる。
# 確かめられなければ生成を止める）。当たるモデルが無い行も止める（全件生成のとき）。
MODEL_NOTES = []
MODEL_NOTES_USED = collections.Counter()


def _twin_path(url):
    rel = re.sub(r'\.html$', '.md', url.split('https://docs.aws.amazon.com/', 1)[-1].split('#')[0])
    return os.path.join(DATA, 'errata-src', rel.replace('/', '__'))


def load_model_notes(path):
    if not os.path.exists(path):
        return
    norm = lambda s: re.sub(r'\s+', ' ', s).strip()
    for i, r in enumerate(csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'), 2):
        r['_line'] = i
        if not r['note'].startswith('- '):
            raise SystemExit(f'model_notes.tsv:{i}: note must be a list item')
        if (r.get('scope') or '') not in ('', 'all'):
            raise SystemExit(f'model_notes.tsv:{i}: scope must be empty (operations pages) or all (operations and shapes pages)')
        for ev in [x for x in r['evidence'].split(' ||| ') if x.strip()]:
            url, _, q = ev.partition(' => ')
            src = _twin_path(url.strip())
            if not url.startswith('https://docs.aws.amazon.com/') or url.strip() not in r['note']:
                raise SystemExit(f'model_notes.tsv:{i}: evidence url must be a docs.aws.amazon.com URL named in the note: {url}')
            if not os.path.exists(src):
                raise SystemExit(f'model_notes.tsv:{i}: no saved copy of {url} ({os.path.basename(src)})')
            if norm(q) not in norm(open(src, encoding='utf-8').read()):
                raise SystemExit(f'model_notes.tsv:{i}: evidence not verbatim in {os.path.basename(src)}: {q[:60]}')
        MODEL_NOTES.append(r)


def model_note_lines(model_id, page='operations'):
    """page = operations | shapes。shapes ページには scope 列が all の行だけを置く（gen94、PR #3272 の Codex P1 = Lex V1 の
    lex-model-building-service の shapes ページにサポート終了の告知が無い。既存の行は scope が空 = operations ページだけ）"""
    out = []
    for r in MODEL_NOTES:
        if r['model'] == model_id and (page == 'operations' or (r.get('scope') or '') == 'all'):
            MODEL_NOTES_USED[r['_line']] += 1
            out.append(r['note'])
    return out


# gen124: "- Mentions deprecation:" 行の末尾。要素が非推奨とは断定せず、trait が無いことと、何が非推奨かは引用を読むことだけを述べる
MENTION_TAIL_SELF = ' (no `smithy.api#deprecated` trait; the text may refer to another item or to a status value, so read it for what is deprecated).'
MENTION_TAIL_MEMBERS = (' (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, '
                        'so read it for what is deprecated).')


def assert_notes_unique(L, fn):
    """gen126: ページの ## Notes に同じ行が 2 本出たら止める。別々の入力（手書きの TSV と自動の生成）が同じ事実を二重に出した状態
    （2026-12-21、review_notes.tsv の lightsail 行が gen92 から自動で出る行と重複した）を、検査の前に生成器自身が拒否する"""
    if '## Notes' not in L:
        return
    a = L.index('## Notes')
    b = next((j for j in range(a + 1, len(L)) if L[j].startswith('## ')), len(L))
    seen = set()
    for l in L[a + 1:b]:
        if l.strip() and l in seen:
            raise SystemExit(f'{fn}: the same line appears twice in ## Notes: {l[:120]}')
        seen.add(l)


def deprecated_notes(model, sids, kind):
    """ページの節（operation / 形状）のうち smithy.api#deprecated trait を持つものを ## Notes の行にする。

    - 理由: AGENTS.md P1（非推奨は ## Notes に書く）。節ごとの `- Deprecated` 行とは別に置く
    - 前提: sids はページの節の順。member の deprecated は対象外（member_table 側）
    - 戻り値: 節の順・重複なしの行。message / since はモデルの値を verbatim で引用する
    """
    out, seen = [], set()
    for sid in sids:
        if sid in seen:
            continue
        seen.add(sid)
        dp = model.sh[sid].get('traits', {}).get('smithy.api#deprecated')
        if dp is None:
            continue
        nm = sid.split('#')[1]
        det = []
        if dp.get('message'):
            det.append(f'message "{esc_emph(dp["message"])}"')
        if dp.get('since'):
            det.append(f'since "{esc_emph(dp["since"])}"')
        out.append(f'- Deprecated: the {kind} `{nm}` is marked deprecated in the Smithy model (`smithy.api#deprecated`'
                   + (', ' + ', '.join(det) if det else ', no message') + ').')
    if kind == 'operation':
        out += prose_deprecated_notes(model, sids)
    else:
        # gen92（PR #3257 の Codex P1 = dms ReplicationInstance.ReplicationInstancePublicIpAddress 等）: data type の
        # メンバーの smithy.api#deprecated trait（表の Constraints 列の `deprecated`）を、入力のメンバーと同じ書き方で
        # 形状ごとに 1 行にまとめる。gen100 から trait の無いメンバーの説明文の段落も（dep_paras）
        seen2 = set()
        for sid in sids:
            if sid in seen2:
                continue
            seen2.add(sid)
            nm_ = sid.split('#')[1]
            if 'smithy.api#deprecated' not in model.sh[sid].get('traits', {}):
                # gen110: data type 自身の説明文の段落（trait のある型は上の trait 行が引くので除く）
                ps0, mps0 = dep_split(model.sh[sid].get('traits', {}).get('smithy.api#documentation', ''), nm_)
                if ps0:
                    STATS['deprecated_prose_data_types_gen110'] += 1
                    out.append(f'- Deprecated: the model description of the data type `{nm_}` says {_quote_paras(ps0)}.')
                if mps0:
                    STATS['mentions_deprecation_data_types_gen124'] += 1
                    out.append(f'- Mentions deprecation: the model description of the data type `{nm_}` says {_quote_paras(mps0)}'
                               + MENTION_TAIL_SELF)
            parts, mparts = _trait_member_parts(model, sid, 'dt')
            if parts:
                out.append(f'- Deprecated: members of the data type `{sid.split("#")[1]}`: ' + '; '.join(parts) + '.')
            if mparts:
                out.append(f'- Mentions deprecation: members of the data type `{sid.split("#")[1]}`: ' + '; '.join(mparts)
                           + MENTION_TAIL_MEMBERS)
            # gen93（PR #3264 のレビュー = kendra の旧アーキテクチャのコネクタ）: data type 自身の説明文の段落のうち、
            # 文頭が "Support for ... is scheduled to end" / "Support for ... ended" のもの（kendra の 5 形状だけが当たる）
            ps = eos_dt_paras(model.sh[sid].get('traits', {}).get('smithy.api#documentation', ''), sid.split('#')[1])
            if ps:
                STATS['end_of_support_data_types'] += 1
                out.append(f'- End of support: the model description of the data type `{sid.split("#")[1]}` says '
                           f'{_quote_paras(ps)}.')
    return out


def _trait_member_parts(model, sid, kind=''):
    """kind = 'dt' | 'output'（gen100）: trait の無いメンバーの説明文の段落も dep_split() の規則で引く（入力のメンバーと
    同じ書き方。PR #3301 の Codex P1 = organizations Organization.AvailablePolicyTypes / Account.Status が表にしか無い）。
    gen124: (trait と自己言及の段落の部分, 語を含むだけの段落の部分) を返す"""
    parts, mparts = [], []
    if sid.startswith('smithy.api#'):
        return parts, mparts
    for mn, m in (model.sh.get(sid, {}).get('members') or {}).items():
        dp = m.get('traits', {}).get('smithy.api#deprecated')
        if dp is None:
            ps, mps = dep_split(m.get('traits', {}).get('smithy.api#documentation', ''), mn) if kind else ([], [])
            if ps:
                STATS[f'deprecated_prose_{kind}_members_gen100'] += 1
                parts.append(f'the model description of `{mn}` says {_quote_paras(ps)}')
            if mps:
                STATS[f'mentions_deprecation_{kind}_members_gen124'] += 1
                mparts.append(f'the model description of `{mn}` says {_quote_paras(mps)}')
            continue
        det = []
        if dp.get('message'):
            det.append(f'message "{esc_emph(dp["message"])}"')
        if dp.get('since'):
            det.append(f'since "{esc_emph(dp["since"])}"')
        STATS['deprecated_trait_members_gen92'] += 1
        parts.append(f'`{mn}` is marked deprecated in the Smithy model (`smithy.api#deprecated`'
                     + (', ' + ', '.join(det) if det else ', no message') + ')')
    return parts, mparts


# 2026-12-15（gen72、PR #3000 の Codex P1 = ec2 BundleInstance / CancelBundleTask のサポート終了と CopySnapshot 等の
# パラメーターの非推奨が本文にしか無い）: ec2 の 5 件はどれも smithy.api#deprecated trait を持たず、説明文（HTML）だけが
# 非推奨を述べる。trait だけを見る deprecated_notes() では Notes に出なかったので、operation のページに次の行を足す。
# (1) trait の無い operation の説明文の段落のうち、その operation 自身の非推奨・サポート終了を述べる段落（DEP_PROSE）。
# (2) operation の入力（input の構造）のトップレベルのメンバーの smithy.api#deprecated trait（gen67 と同じ書き方）と、
#     trait の無いメンバーの説明文の段落（同じ規則）。operation ごとに 1 行にまとめる。
# 段落はモデルの文を verbatim で引用する（タグを除き空白を畳んだもの。置き換え先は段落の文のまま、抜き出さない）。
# 規則は自己言及の文だけ: 段落が "Deprecated." で始まる、または文頭が "This <名詞> is|has been deprecated|no longer
# supported" / "[The ]<自身の名前>[ <名詞>] is|has been ..."。gen110 から、これに外れる段落でも deprecated / deprecation の語を含めば引く（dep_paras の DEP_ANY。節・メンバー自身の名前に deprecat を含むものだけ除く）。gen100 から output のメンバー・data type のメンバーの説明文にも同じ規則を使う（_trait_member_parts の kind）。
# gen124（PR #3405 の Codex P0 / Antigravity P0 / local-llm P1: bedrock FoundationModelLifecycle の "available or deprecated"、codedeploy の移行先への
# 言及、athena StartCalculationExecution の別メンバーの非推奨など、語を含むだけの段落が "- Deprecated:" になる）: 段落を 2 つに分ける。
#   (1) 自己言及の段落（rx）: 従来どおり "- Deprecated:"。gen124 で rx に足したのは標識だけ（段落の先頭が "DEPRECATED." / "(Deprecated)" /
#       "[Deprecated]"、主語が "This structure|object"）。足した分はすべて gen123 でも DEP_ANY で "- Deprecated:" に出ていた段落
#   (2) rx に外れて deprecated / deprecation の語を含むだけの段落（DEP_ANY。gen110）: "- Mentions deprecation:"（その要素が非推奨とは断定しない）
DEP_NOUN = r'(?:action|API|operation|parameter|member|field|property|attribute|target|data type|configuration|structure|object)'
DEP_BLOCK = re.compile(r'</?(?:p|note|important|li|ul|ol|dl|dt|dd|div|br)\b[^>]*>')
DEP_ANY = re.compile(r'\bdeprecat(?:ed|ion)\b', re.I)


def dep_split(doc, name):
    """-> (自己言及の段落, 語を含むだけの段落)。どちらも段落の文（タグを除き空白を畳んだもの）の verbatim。

    gen100（PR #3301 の Codex P1 = organizations Account.Status "The Status parameter in the Account object will be retired
    on September 9, 2026."）: 述語に "will be"・"retired"・"removed" を足し、主語に "in|of the <名前> object|structure|data
    type" を許す。"no longer supported for|to new ..." は新規受付の終了（gen99 の Availability の領分）なので除く。
    gen110: 自己言及に外れても deprecated / deprecation の語を含む段落は別に返す。除外は 1 つだけ: 節・メンバー自身の名前が
    deprecat を含むもの（swf DeprecateDomain、ec2 EnableImageDeprecation、iot ThingTypeMetadata.deprecated 等は非推奨の管理が機能そのもの）
    """
    rx = re.compile(r'^(?:Deprecated\.|DEPRECATED\.|\(Deprecated\)|\[Deprecated\])|(?:^|(?<=[.!?] ))(?:This ' + DEP_NOUN + r'|(?:The )?'
                    + re.escape(name) + r'(?: ' + DEP_NOUN + r')?(?: (?:in|of) the \w+ (?:object|structure|data type))?) '
                    r'(?:is|has been|will be) (?:deprecated|no longer supported(?! (?:to|for) new\b)|retired|removed)\b')
    anyrx = None if 'deprecat' in name.lower() else DEP_ANY
    selfp, mention = [], []
    for seg in DEP_BLOCK.split(doc or ''):
        t = plain_doc(seg)
        if not t:
            continue
        is_self = bool(rx.search(t))
        if is_self or (anyrx and anyrx.search(t)):
            # 引用の中で HTML と解釈される文字、対にならない `（" はそのまま引用する。gen100: モデルの文が対の ` を
            # そのまま持つとき（cloudwatchomni CreateAlertOutput.alertArn）は、表のセルと同じくコードスパンとして引く）
            if t.count('`') % 2 or '<' in t:
                raise SystemExit(f'deprecation paragraph of {name} has a character that the quote cannot hold: {t[:80]}')
            (selfp if is_self else mention).append(t)
    return selfp, mention


def dep_paras(doc, name):
    return dep_split(doc, name)[0]


def dep_mention_paras(doc, name):
    return dep_split(doc, name)[1]


def _quote_paras(ps):
    return ' and '.join(f'"{esc_emph(t)}"' for t in ps)


def prose_deprecated_notes(model, sids):
    out, seen = [], set()
    for sid in sids:
        if sid in seen:
            continue
        seen.add(sid)
        op = model.sh[sid]
        nm = sid.split('#')[1]
        t = op.get('traits', {})
        if 'smithy.api#deprecated' not in t:
            ps, mps = dep_split(t.get('smithy.api#documentation', ''), nm)
            if ps:
                STATS['deprecated_prose_ops'] += 1
                out.append(f'- Deprecated: the model description of the operation `{nm}` says {_quote_paras(ps)}.')
            if mps:
                STATS['mentions_deprecation_ops_gen124'] += 1
                out.append(f'- Mentions deprecation: the model description of the operation `{nm}` says {_quote_paras(mps)}'
                           + MENTION_TAIL_SELF)
        ps = eos_paras(t.get('smithy.api#documentation', ''), nm)
        if ps:
            STATS['end_of_support_ops'] += 1
            out.append(f'- End of support: the model description of the operation `{nm}` says {_quote_paras(ps)}.')
        it = op.get('input', {}).get('target', '')
        parts, mparts = [], []
        for mn, m in ((model.sh.get(it, {}).get('members') or {}).items() if not it.startswith('smithy.api#') else ()):
            mt = m.get('traits', {})
            dp = mt.get('smithy.api#deprecated')
            if dp is not None:
                det = []
                if dp.get('message'):
                    det.append(f'message "{esc_emph(dp["message"])}"')
                if dp.get('since'):
                    det.append(f'since "{esc_emph(dp["since"])}"')
                STATS['deprecated_trait_members'] += 1
                parts.append(f'`{mn}` is marked deprecated in the Smithy model (`smithy.api#deprecated`'
                             + (', ' + ', '.join(det) if det else ', no message') + ')')
                continue
            ps, mps = dep_split(mt.get('smithy.api#documentation', ''), mn)
            if ps:
                STATS['deprecated_prose_members'] += 1
                parts.append(f'the model description of `{mn}` says {_quote_paras(ps)}')
            if mps:
                STATS['mentions_deprecation_input_members_gen124'] += 1
                mparts.append(f'the model description of `{mn}` says {_quote_paras(mps)}')
        if parts:
            out.append(f'- Deprecated: input members of the operation `{nm}`: ' + '; '.join(parts) + '.')
        if mparts:
            out.append(f'- Mentions deprecation: input members of the operation `{nm}`: ' + '; '.join(mparts) + MENTION_TAIL_MEMBERS)
        # gen92: 出力のトップレベルのメンバーの smithy.api#deprecated trait（Response 表の `deprecated`）。gen100 から trait の無いメンバーの説明文の段落も
        ot = op.get('output', {}).get('target', '')
        oparts, omparts = _trait_member_parts(model, ot, 'output') if ot else ([], [])
        if oparts:
            out.append(f'- Deprecated: output members of the operation `{nm}`: ' + '; '.join(oparts) + '.')
        if omparts:
            out.append(f'- Mentions deprecation: output members of the operation `{nm}`: ' + '; '.join(omparts) + MENTION_TAIL_MEMBERS)
    return out


# gen92（PR #3257 の Codex P1 = dms Fleet Advisor）: operation の説明文の段落のうち "End of support notice:" で始まるもの
# （AWS の定型の告知。chime-sdk-voice・dms・rekognition・s3・workspaces）を verbatim で引用する。告知の対象は operation
# 自身とは限らない（s3 は Email Grantee ACL）ので、ラベルは Deprecated ではなく End of support とし、段落をそのまま引く
EOS_RX = re.compile(r'^End of support notice:')


def eos_paras(doc, name):
    # 段落に ` が 1 つでもあれば止める（dep_split は対になる ` をコードスパンとして引くが、End of support の告知は実データに
    # ` を含む段落が無い。含むものが来たら引用の書き方を決めてから許可する。黙って verbatim でなくなるより止める側に倒す）
    out = []
    for seg in DEP_BLOCK.split(doc or ''):
        t = plain_doc(seg)
        if t and EOS_RX.search(t):
            if '`' in t or '<' in t:
                raise SystemExit(f'end-of-support paragraph of {name} has a character that the quote cannot hold: {t[:80]}')
            out.append(t)
    return out


# gen93: data type の説明文の段落で、文頭が "Support for <...> is scheduled to end" / "Support for <...> ended" の文を含むもの。
# 段落を verbatim で引く（eos_paras と同じ書き方）。data type のメンバーの説明文・operation の説明文は対象外
EOS_DT_RX = re.compile(r'(?:^|(?<=[.!?] ))Support for [^.]+ (?:is scheduled to end|ended)\b')


def eos_dt_paras(doc, name):
    # ` の扱いは eos_paras と同じ（1 つでもあれば止める）
    out = []
    for seg in DEP_BLOCK.split(doc or ''):
        t = plain_doc(seg)
        if t and EOS_DT_RX.search(t):
            if '`' in t or '<' in t:
                raise SystemExit(f'end-of-support paragraph of {name} has a character that the quote cannot hold: {t[:80]}')
            out.append(t)
    return out


# gen99（PR #3296 の Codex P1 = glacier の NoLongerSupportedException「the API is no longer supported for new customers」）:
# モデル自身の文が、そのモデル全体について新規の顧客の受け付けを終えたと述べるときは、モデルの README と全ページの ## Notes の
# 先頭に 1 回だけ引く。対象はモデル全体にかかる 2 か所だけ: (a) service shape 自身の説明文、(b) モデルの全 operation が
# errors に挙げる（または service の errors にある）error shape 自身の説明文。operation・data type・メンバーの説明文に
# ある機能単位の告知（cloudtrail Lake、iot の Device Defender detect、s3 Select 等）は、その説明文が該当節にそのまま出るので
# 対象外。段落を verbatim で引く（説明文と同じ md() でリンクを残す。service の説明文はページのどこにも出ないため）。
# 告知の主語がモデル全体とは限らない（storage-gateway は FSx File Gateway）ので、ラベルは Availability とし判断を足さない
AVAIL_RX = re.compile(r'\bno longer (?:be )?(?:(?:available|open|supported) (?:to|for)|accept(?:s|ing)) new customers\b')


def avail_paras(doc, name):
    out = []
    for seg in DEP_BLOCK.split(doc or ''):
        if AVAIL_RX.search(plain_doc(seg)):
            t = re.sub(r'\s+', ' ', md(seg)).strip()
            if '`' in t or '<' in t or '\n' in t:
                raise SystemExit(f'availability paragraph of {name} has a character that the quote cannot hold: {t[:80]}')
            out.append(t)
    return out


def availability_lines(model):
    """モデル全体の新規受付終了の告知（AVAIL_RX）を ## Notes の行にする。モデルごとに 1 回計算してページと README で共有する。"""
    if hasattr(model, '_avail'):
        return list(model._avail)
    out = []
    q = lambda ps: ' and '.join(f'"{t}"' for t in ps)
    sname = model.sid.split('#')[1]
    ps = avail_paras(model.tr.get('smithy.api#documentation', ''), sname)
    if ps:
        out.append(f'- Availability: the model description of the service `{sname}` says {q(ps)}.')
    n = len(model.ops)
    svc_errs = {e['target'] for e in model.svc.get('errors', [])}
    common = None
    for o in model.ops:
        es = {e['target'] for e in model.sh[o].get('errors', [])} | svc_errs
        common = es if common is None else common & es
    for e in sorted(common or (), key=lambda x: x.split('#')[1]):
        if e not in model.sh:
            continue
        en = e.split('#')[1]
        ps = avail_paras(model.sh[e].get('traits', {}).get('smithy.api#documentation', ''), en)
        if ps:
            out.append(f'- Availability: the model description of the error `{en}`, which all {n} operations of this model '
                       f'list, says {q(ps)}.')
    if out:
        STATS['availability_models'] += 1
        STATS['availability_notes'] += len(out)
    model._avail = out
    return list(out)


def load_review_notes(path):
    if not os.path.exists(path):
        return
    for i, r in enumerate(csv.DictReader(open(path, encoding='utf-8'), delimiter='\t'), 2):
        r['_line'] = i
        REVIEW_NOTES.append(r)


def plain_doc(d):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', html.unescape(d or ''))).strip()


def errata_note(e, sh_name, mem):
    if e['kind'] == 'adapted':
        return f'- Adapted from the official docs: {e["comment"]}'
    q = e['display'] or f'"{e["match"]}"'
    # member が '-' の行はシェイプ自身の説明（2026-12-02、PutMultiRegionAccessPointPolicyInput の説明）
    tgt = f'`{sh_name}`' if mem == '-' else f'`{sh_name}.{mem}`'
    # 引用の中の相対リンク（[JobDetails](API_JobDetails.md)）はページから辿れないので、リンクのテキストだけにする
    e = dict(e, guide_quote=re.sub(r'\[([^\]]+)\]\((?!https?://)[^)]*\)', r'\1', e['guide_quote']))
    if e['match'].startswith('pattern:'):   # smithy.api#pattern の行（load_errata の規則で kind inconsistency だけ）
        q = e['display'] or code_span(e["match"][len("pattern:"):])
        return (f'- Source inconsistency: the `smithy.api#pattern` of {tgt} in the model contains {q}; the {e["guide"]} '
                f'({e["url"]}, retrieved {e["retrieved"]}) states "{e["guide_quote"]}"' +
                (f'; {e["comment"]}' if e['comment'] else '') + '. The table keeps the model text.')
    if e['kind'] == 'corrected':
        return (f'- Corrected from the official docs: the model documentation of {tgt} says {q}; {e["comment"]}. '
                f'The {e["guide"]} ({e["url"]}, retrieved {e["retrieved"]}) states "{e["guide_quote"]}". ' +
                (f'The {"page" if mem == "-" else "table"} shows the corrected text "{e["table_text"]}" instead of the model text.'
                 if e['table_text']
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
                   f'match the member\'s own `smithy.api#pattern` ({code_span(pat)}) in the same model. The table keeps the model text.')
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
                if e['match'].startswith('pattern:'):
                    pat = m.get('traits', {}).get('smithy.api#pattern') or \
                        model.sh.get(m['target'], {}).get('traits', {}).get('smithy.api#pattern') or ''
                    hit = e['match'][len('pattern:'):] in pat
                else:
                    hit = e['match'] in pd
                if hit:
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
                and not e['match'].startswith('pattern:') and e['match'] in pd:
            return e['table_text']
    return None


def eff_pattern(model, m):
    """メンバーに効く smithy.api#pattern（メンバー自身の trait、無ければ target の trait）。"""
    return m.get('traits', {}).get('smithy.api#pattern') or \
        model.sh.get(m.get('target', ''), {}).get('traits', {}).get('smithy.api#pattern') or ''


def adapted_pattern(model, sid, mem):
    """kind adapted の `pattern:` 行（gen96）のうち、このメンバーの実効の pattern に match があるものの (old, new)。無ければ None。"""
    sn = sid.split('#')[1]
    m = (model.sh.get(sid, {}).get('members') or {}).get(mem, {})
    for e in ERRATA:
        if e['kind'] == 'adapted' and e['match'].startswith('pattern:') and e['model'] == getattr(model, 'model_id', None) \
                and e['shape'] == sn and e['member'] == mem and e['match'][len('pattern:'):] in eff_pattern(model, m):
            return (e['match'][len('pattern:'):], e['table_text'])
    return None


def desc_text(model, sid):
    """member '-'（シェイプ / operation 自身の説明）の errata 行の table_text（2026-12-13、#2865 の Codex P0 = acm-pca の
    CertificateAuthority の説明の CSR の operation 名と DeleteCertificateAuthority の説明のパラメーター名）。当たる行が無ければ None。
    table_text の無い member '-' の行（従来の行）は今までどおり Notes だけ。"""
    sn = sid.split('#')[1]
    sd = plain_doc(model.sh.get(sid, {}).get('traits', {}).get('smithy.api#documentation', ''))
    for e in ERRATA:
        if e['table_text'] and e['member'] == '-' and e['model'] == getattr(model, 'model_id', None) and e['shape'] == sn \
                and e['match'] in sd:
            return e['table_text']
    return None


def index_summary(model, sid):
    """README の索引の operation の要約。member '-' の table_text の errata 行の match が、モデルの説明から作った要約の中に
    あるときだけ、訂正した説明（table_text）の要約にする（2026-12-15、gen73、#3005 の Codex P2 = security-ir
    GetCaseAttachmentDownloadUrl の "uploading"。ページの説明は desc_text で既に直るが、索引はモデルの説明のままだった）。
    match が要約の外にある行（acm-pca DeleteCertificateAuthority 等、要約より後ろの文の訂正）は従来どおりモデルの説明の要約。"""
    s = doc_summary(model.sh[sid].get('traits', {}).get('smithy.api#documentation', ''))
    sn = sid.split('#')[1]
    for e in ERRATA:
        if e['table_text'] and e['member'] == '-' and e['model'] == getattr(model, 'model_id', None) and e['shape'] == sn \
                and e['match'] in plain_doc(s):
            return summary(e['table_text'])
    return s


def adapted_lines(model, sid):
    """kind adapted の errata 行のうち、このシェイプのメンバーの表のセルを置き換えるものの Adapted 行（表の直前に置く）。"""
    sn = sid.split('#')[1]
    out = []
    for n, m in (model.sh.get(sid, {}).get('members') or {}).items():
        pd = plain_doc(m.get('traits', {}).get('smithy.api#documentation', ''))
        for e in ERRATA:
            hit = (e['match'][len('pattern:'):] in eff_pattern(model, m)) if e['match'].startswith('pattern:') \
                else (e['match'] in pd)
            if e['kind'] == 'adapted' and e['model'] == getattr(model, 'model_id', None) and e['shape'] == sn \
                    and e['member'] == n and hit:
                out += [f'Adapted (not in the official docs): {e["display"]}', '']
    return out


def member_table(model, sid, shape_page, rest_proto, required_col=True, output=False):
    s = model.sh.get(sid, {})
    mem = s.get('members') or {}
    if not mem:
        return ['(no members)']
    hdr = '| Name | Type | ' + ('In | ' if rest_proto else '') + ('Required | ' if required_col else '') + 'Constraints | Description |'
    sep = '|---|---|' + ('---|' if rest_proto else '') + ('---|' if required_col else '') + '---|---|'
    rows = adapted_lines(model, sid) + [hdr, sep]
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
        r = f"| `{n}` | {tn} | " + (f"{location(m, output)} | " if rest_proto else '') + (f'{req} | ' if required_col else '')
        tt_ = table_text(model, sid, n)
        r += f"{cell(constraints(model, m, adapted_pattern(model, sid, n)))} | {cell(tt_ if tt_ is not None else md(m.get('traits', {}).get('smithy.api#documentation', '')))} |"
        rows.append(r)
    return rows


CLI_REF = set()            # (CLI 名前空間, コマンド) — cli_ref_commands.tsv
OPMAP = {}                 # (model id, operation 名) -> [IAM action]（md_ops.opmap を md_ops.refine で検証したもの。SAR Markdown）
ADD_DROP_ROWS = []         # gen85: [(SAR prefix, operation, SDK client, model id, 'action|URL;...')]（<out>.added_drop.tsv）
ADDED = {}                 # (model id, operation 名) -> [(衝突なしで足した同名 action, リンク)]（md_ops.refine）
SAR_ACTIONS = {}           # SAR prefix -> {action 名}（説明に出てくる権限名の照合用）
ALIAS = {}                 # model id -> 同じ API を提供する別モデルの row（data/model_alias.tsv。2026-12-13、PR #2898 の P1）
REFINED_ROWS = []          # [(SAR prefix, operation, SDK client, model id, 載せた action)]（<out>.refined.tsv）
ADDED_ROWS = []            # [(SAR prefix, operation, SDK client, model id, 'action|URL;...', item_models)]（<out>.added.tsv）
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


# gen120: 双方向ストリーミング operation の要求行の説明に足す 1 文（モデルの構造と botocore handlers.py の docstring "Operation requires h2" で裏付く）
BIDI_NOTE = 'HTTP version omitted: this operation streams events in both directions, which requires HTTP/2.'


def event_stream_member(sh, struct_id):
    """構造体 struct_id にイベントストリーム（smithy.api#streaming が付いた union を指すメンバー）があるか。"""
    s = sh.get(struct_id)
    if not s:
        return False
    return any(sh.get(m['target'], {}).get('type') == 'union' and 'smithy.api#streaming' in sh[m['target']].get('traits', {})
               for m in s.get('members', {}).values())


def is_bidirectional(model, osid):
    """gen120: 入力にも出力にもイベントストリームがある operation（双方向ストリーミング）か。モデルの構造だけで判定し、
    operation 名のリストは持たない。tools/check_skills.py rl_derive が同じ判定を独立に行う。"""
    o = model.sh[osid]
    return event_stream_member(model.sh, o.get('input', {}).get('target')) and \
        event_stream_member(model.sh, o.get('output', {}).get('target'))


def request_line(model, osid):
    """ユーザー決定 2026-12-01 の範囲の要求行（method・URI・X-Amz-Target・query 系の Action / Version だけ）。"""
    nm = osid.split('#')[1]
    t = model.sh[osid].get('traits', {})
    # gen120: 双方向ストリーミング operation（入力にも出力にもイベントストリーム）は HTTP/2 専用なので " HTTP/1.1" を付けない
    ver = '' if is_bidirectional(model, osid) else ' HTTP/1.1'
    # 2026-12-17（gen92、PR #3254 の Codex P0 = kendra-ranking）: smithy.api#http は HTTP バインディングのプロトコル
    # （restJson1 / restXml）でだけ使われ、awsJson1_0 / awsJson1_1 / awsQuery / ec2Query / rpcv2Cbor では送信時に無視される
    # （botocore も requestUri "/"）。プロトコルの規則を先に見て、http trait はそれ以外（rest* と宣言なし）にだけ使う
    # gen129: 優先順は ①プロトコル（model.proto = 最初の aws.protocols#*（awsQueryCompatible を除く）。宣言が無く rpcv2Cbor だけなら
    # rpcv2Cbor）②smithy.api#http ③作れない（None）。HTTP バージョンは別の軸で、双方向ストリーミングは全プロトコル共通で省く。
    # 独立の検査（check_skills.py _rl_derive / rl_bidi、fence_audit.py expected_request）も同じ順で、pin の 20,429 operation のうち
    # 20,426 で 3 者が一致する（残る 3 件は healthlake の ListTagsForResource 等 = 1 つのモデルに同名 operation が 2 つあり、check_skills 側が
    # 再導出せず None を返す。healthlake は assign.tsv の OUT で、検査対象のページに出ない）
    if model.proto.startswith('awsJson'):
        return [f'POST /{ver}', f"X-Amz-Target: {model.sid.split('#')[1]}.{nm}"], \
               f'the `{model.proto}` protocol (`X-Amz-Target: <service>.<operation>`)'
    if model.proto in ('awsQuery', 'ec2Query'):
        return [f'POST /{ver}', '', f"Action={nm}&Version={model.svc.get('version', '')}"], \
               f'the `{model.proto}` protocol (`Action` and the service `version`)'
    if model.proto == 'rpcv2Cbor':
        return [f"POST /service/{model.sid.split('#')[1]}/operation/{nm}{ver}"], \
               'the Smithy RPC v2 CBOR protocol (`/service/<service>/operation/<operation>`)'
    if 'smithy.api#http' in t:
        h = t['smithy.api#http']
        return [f"{h['method']} {h['uri']}{ver}"], 'the `smithy.api#http` trait'
    return None, None


# 2026-12-20（gen118）: botocore 1.45.8 の botocore/handlers.py が `creating-client-class.<serviceId をハイフン化した名前>` で
# クライアントのメソッドを消す operation（docstring "Operation requires h2 which is currently unsupported in Python"）。
# service-2.json には operation があるが boto3 のメソッドは無い。キーは (ハイフン化した serviceId, メソッド名)、値は handlers.py の関数名。
# 全件は handlers.py の `del class_attributes[...]`（5 件）。tools/check_skills.py が handlers.py の写しから独立に検査する。
BOTO_REMOVED = {
    ('lex-runtime-v2', 'start_conversation'): 'remove_lex_v2_start_conversation',
    ('qbusiness', 'chat'): 'remove_qbusiness_chat',
    ('bedrock-runtime', 'invoke_model_with_bidirectional_stream'): 'remove_bedrock_runtime_invoke_model_with_bidirectional_stream',
    ('connecthealth', 'start_medical_scribe_listening_session'): 'remove_connecthealth_start_medical_scribe_listening_session',
    ('polly', 'start_speech_synthesis_stream'): 'remove_polly_start_speech_synthesis_stream',
}


def boto_removed(row, name):
    """BOTO_REMOVED の関数名（この operation のクライアントメソッドを botocore が消すとき）。無ければ None。"""
    return BOTO_REMOVED.get((row['sdkId'].replace(' ', '-').lower(), xform(name, '_')))


def boto_removed_note(row, names):
    """このページの operation のうち botocore がクライアントメソッドを消すものの Notes の行（0 行か 1 行）。"""
    hit = [(n, boto_removed(row, n)) for n in names if boto_removed(row, n)]
    if not hit:
        return []
    return ['- boto3: ' + ' | '.join(
        f"`{n}`: botocore 1.45.8 `botocore/handlers.py` (https://github.com/boto/botocore/blob/{BOTOCORE_COMMIT}/botocore/handlers.py) "
        f"deletes the client method `{xform(n, '_')}` when the client class is created (`{f}`, registered for "
        f"`creating-client-class.{row['sdkId'].replace(' ', '-').lower()}`; docstring \"Operation requires h2 which is currently "
        "unsupported in Python\"), so the operation is in `service-2.json` but the boto3 client has no such method"
        for n, f in hit) + '.']


def boto_line(model, name, boto_names, row):
    """boto3 欄（botocore 1.45.8 の service-2.json に operation があり、botocore がメソッドを消さないときだけ xform_name の名前）と、出典のパス。"""
    if not boto_names:
        return 'not listed (no boto3 client for this service in botocore 1.45.8)', []
    got, paths, removed = [], [], []
    for bn in boto_names:
        s = BOTO.service(bn, row.get('version'))
        if not s:
            continue
        if s[2] != row['sdkId']:  # client ディレクトリの metadata.serviceId がモデルの sdkId と違えば使わない
            STATS['boto_serviceid_mismatch'] += 1
            continue
        paths.append(s[3])
        if name in s[1]:
            if boto_removed(row, name):
                removed.append(f"`{xform(name, '_')}` (client `{bn}`)")
            else:
                got.append(f"`{xform(name, '_')}` (client `{bn}`)")
    if not got and removed:
        return (f"not listed (botocore 1.45.8 removes the client method {', '.join(removed)}; see Notes)"), paths
    return (', '.join(got) if got else 'not listed in botocore 1.45.8'), paths


def alias_note(model_id, row):
    """data/model_alias.tsv のモデルの operation ページの Notes 1 行（CLI / boto3 / IAM の行が別モデルの名前を添える理由）。"""
    al = ALIAS.get(model_id)
    if not al:
        return []
    bc = [BOTO.service(c, al['version']) for c in boto_for(al, None)]
    acli = [c for c in al['cli'].split(',') if c != '-']
    return [f"- `{model_id}` (sdkId `{row['sdkId']}`) has no AWS CLI v2 namespace, botocore client or Service Authorization "
            f"Reference SDK client of its own. The same API (endpoint prefix `{row['endpointPrefix']}`, API version "
            f"`{row['version']}`) is served under model `{al['id']}` (sdkId `{al['sdkId']}`), whose operations include all of "
            f"this model's: " + ', '.join(f"botocore `{x[3]}` has serviceId `{x[2]}`" for x in bc if x) +
            f", the CLI namespace is {', '.join(f'`{c}`' for c in acli)}, and the reference maps the operations under that "
            f"model's SDK client. Lines that start with \"not listed for this model\" name the command, method and actions "
            f"under model `{al['id']}`."]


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
    # 2026-12-12（ユーザー決定、波 2・3）: TOPO_SKILLS のスキルは型の依存順（topo_shape_chunks）で割り付ける。
    # それ以外（波 1・aws-cognito = マージ済み）は従来のアルファベット順のまま（出力は gen38 と同一）。
    topo = skill in TOPO_SKILLS
    pin_s = pinned_alloc(skill, model_id, 'shapes')
    if topo:
        shape_chunks, tdeps, tcomp = topo_shape_chunks(model, named)
    shape_page = {}
    if not topo:
        shape_chunks = [[]]
    lines = 0
    for sid in (named if not topo else ()):
        n = len(shape_block(model, sid, {}))
        if lines + n > LIMIT - SHAPE_OVERHEAD and shape_chunks[-1]:
            shape_chunks.append([]); lines = 0
        shape_chunks[-1].append(sid); lines += n
    # snippet に使える短い shape（モデルの定義が EX_CAP 行以内）が 1 つも無いページ（ec2 の InstanceType のように定義だけで
    # 8,000 行を超える enum 1 つのページ）には、隣のページから短い shape を 1 つ移す（隣に短い shape が 2 つ以上あるときだけ）。
    # 長い定義をそのまま snippet にするとページが LIMIT を大きく超えるため（2026-12-01 の全件生成で shapes-7.md が 10,095 行）。
    if pin_s:
        items = [x for x in (named if not topo else [y for ch in shape_chunks for y in ch])]
        shape_chunks = pin_pages(pin_s, items, lambda x: x.split('#')[1],
                                 lambda x: (len(shape_block(model, x, {})), 0), LIMIT - SHAPE_OVERHEAD, None, 'shape')
    def short(x):
        return x in model.spans and model.spans[x][1] - model.spans[x][0] + 1 <= EX_CAP
    for k, ch in enumerate(shape_chunks):
        if ch and not pin_s and not any(short(x) for x in ch):
            for nb in (k - 1, k + 1):
                if 0 <= nb < len(shape_chunks):
                    sh_ = sorted((model.spans[x][1] - model.spans[x][0], x) for x in shape_chunks[nb] if short(x))
                    if len(sh_) >= 2:
                        if topo:
                            # 移しても前方リンクが生じないものだけ（ページ番号の小さい側へだけリンクする性質を保つ）
                            ok_ = [x for _, x in sh_ if topo_move_ok(shape_chunks, tdeps, tcomp, x, nb, k)]
                            if not ok_:
                                continue
                            shape_chunks[nb].remove(ok_[0]); ch.append(ok_[0]); STATS['shape_moved_for_snippet'] += 1
                            break
                        shape_chunks[nb].remove(sh_[0][1]); ch.append(sh_[0][1]); STATS['shape_moved_for_snippet'] += 1
                        break
    if topo:
        # ページ内はアルファベット順（従来の見た目のまま。ページ間の割り付けだけが依存順）
        shape_chunks = [sorted(ch, key=lambda x: x.split('#')[1]) for ch in shape_chunks]
    for i, ch in enumerate(shape_chunks, 1):
        for sid in ch:
            shape_page[sid.split('#')[1]] = f'shapes-{i}.md'
    if topo:
        topo_stats(shape_chunks, tdeps, tcomp)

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
        d0 = desc_text(model, o) or md(t.get('smithy.api#documentation', ''))
        b.append(f"- {esc_emph(first_sentence(d0) if FIRST_SENTENCE else d0) or '(no description in the model)'}")
        # gen92: プロトコルの規則が http trait より先（request_line と同じ理由）
        if model.proto.startswith('awsJson'):
            b.append(f"- HTTP: `POST /` with `X-Amz-Target: {model.sid.split('#')[1]}.{name}`")
        elif model.proto in ('awsQuery', 'ec2Query'):
            b.append(f"- HTTP: `POST /` with `Action={name}`")
        elif model.proto == 'rpcv2Cbor':
            # Smithy RPC v2 CBOR の要求パス（/service/<サービス形状名>/operation/<operation 名>、Smithy-Protocol ヘッダー）
            b.append(f"- HTTP: `POST /service/{model.sid.split('#')[1]}/operation/{name}` with `Smithy-Protocol: rpc-v2-cbor`")
        elif 'smithy.api#http' in t:
            h = t['smithy.api#http']; b.append(f"- HTTP: `{h['method']} {h['uri']}`" + (f" (success {h['code']})" if h.get('code') else ''))
        # CLI: xform で作った名前を CLI v2 コマンドリファレンスの一覧で検証できたものだけ（載らないものは名前を出さない）
        clis = [f"aws {c} {xform(name, '-')}" for c in cli_ns if (c, xform(name, '-')) in CLI_REF]
        STATS['cli_listed' if clis else 'cli_not_listed'] += 1
        al = ALIAS.get(model_id)
        if al and not clis:
            # 別モデルの名前空間のコマンド（CLI v2 リファレンスにあるものだけ）
            acli = [f"aws {c} {xform(name, '-')}" for c in al['cli'].split(',') if c != '-' and (c, xform(name, '-')) in CLI_REF]
            b.append(f'- CLI: not listed for this model in the AWS CLI v2 command reference ({CLI_VER})' +
                     (f"; {', '.join(f'`{c}`' for c in acli)} is the command of model `{al['id']}` (sdkId "
                      f"`{al['sdkId']}`), which has the same endpoint prefix `{al['endpointPrefix']}` and API version "
                      f"`{al['version']}`" if acli else ''))
        else:
            b.append('- CLI: ' + (', '.join(f'`{c}`' for c in clis) if clis else
                                  f'not listed in the AWS CLI v2 command reference ({CLI_VER})'))
        # boto3: botocore 1.45.8 の service-2.json にある operation だけ xform_name で（SAR JSON は使わない）
        bl, bp = boto_line(model, name, boto_names, row)
        bc_paths.update(bp)
        STATS['boto_listed' if bl.startswith('`') else 'boto_not_listed'] += 1
        if al and not bl.startswith('`'):
            abl, abp = boto_line(model, name, boto_for(al, None), al)
            if abl.startswith('`'):
                bc_paths.update(abp)
                bl = (f"not listed for this model (no botocore 1.45.8 client has serviceId `{row['sdkId']}`); {abl} "
                      f"serves this operation under model `{al['id']}` (botocore serviceId `{al['sdkId']}`)")
        b.append('- boto3: ' + bl)
        # IAM actions: SAR Markdown の「API operations defined by」節（md_ops.opmap）
        acts = OPMAP.get((model_id, name), [])
        STATS['iam_listed' if acts else 'iam_not_listed'] += 1
        aacts = OPMAP.get((al['id'], name), []) if al and not acts else []
        if aacts:
            # バッククォートは action 名だけ（check_json_leak.py / check_op_actions.py が行の `...` を action として読む）
            # gen98: 行の action は最初の出現順で 1 回ずつ（OPMAP は md_ops.opmap で重複を除いてあるが、行の側でも保証する。
            # check_skills.py が同じ行の重複を NG にする）
            b.append('- IAM actions: not listed for this model; the Service Authorization Reference maps this operation '
                     f"under the name of model {al['id']} (sdkId {al['sdkId']}) to " + ', '.join(f'`{a}`' for a in dict.fromkeys(aacts)))
        else:
            b.append('- IAM actions: ' + (', '.join(f'`{a}`' for a in dict.fromkeys(acts)) if acts else
                                          'not listed in the Service Authorization Reference'))
        # 2026-12-02（#1487 の再レビュー P0-1）: operation の説明（モデルの documentation）が名指しする権限で、上の行に無いもの。
        # SAR の action 表にある名前だけ（推測しない。aws: の condition key 等は除く）。UpdateAccessGrantsLocation の iam:PassRole 等
        named = desc_actions(t.get('smithy.api#documentation', ''), acts or aacts)  # 別名モデルは行に出した action を除く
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
                b += member_table(model, op[k]['target'], shape_page, rest, required_col=(k == 'input'), output=(k == 'output'))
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
            if body is None:
                EX_NOTES.setdefault(o, []).append(fnote)
                continue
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
    pin_o = pinned_alloc(skill, model_id, 'operations')
    if pin_o:
        pages = pin_pages(pin_o, op_blocks, lambda b: b[2],
                          lambda b: (len(b[0]), sum(len(l.encode()) + 1 for l in b[0])),
                          LIMIT - OP_OVERHEAD, PAGE_BYTES - OP_OVERHEAD_BYTES, 'op')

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
                         f'{how}; no values or body.' + (' ' + BIDI_NOTE if is_bidirectional(model, pg[0][1]) else ''), '', '```http'] + rl + ['```', '']
                STATS['page_fence_request_line'] += 1
        L += fence or []
        L += ['## Options / Props', '']
        wh = 0
        for blk, osid, nm, w_ in pg:
            L += blk
            wh += w_
            index_rows.append((nm, f'operations-{i}.md'))
        L += ['## Notes', ''] + availability_lines(model) + model_note_lines(model_id) + [
              f'- Source: {src} (api-models-aws commit `{PIN.split("@")[1]}`, {PIN_DATE}). Generated from the Smithy '
              'JSON AST; descriptions are the model\'s `smithy.api#documentation` converted from HTML (paragraphs and '
              'list items joined with `<br>`).',
              ] + deprecated_notes(model, [o_ for _b, o_, _n, _w in pg], 'operation') + [
              '- Source: ' + (', '.join(u for p_ in sorted(OPPREF.get(model_id, ()) or (OPPREF.get(ALIAS[model_id]['id'], ())
                                                           if model_id in ALIAS else ())) for _, u in SAR_PAGES.get(p_, [])) or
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
              ] + refined_note(model_id, [nm for _b, _o, nm, _w in pg]) + added_note(model_id, [nm for _b, _o, nm, _w in pg]) + added_drop_note(model_id, [nm for _b, _o, nm, _w in pg]) + [
              '- Source: ' + (', '.join(f'https://github.com/boto/botocore/blob/{BOTOCORE_COMMIT}/{p_}' for p_ in sorted(bc_paths))
                              or 'https://github.com/boto/botocore/tree/1.45.8/botocore/data (no client directory for this service)') +
              f' (botocore 1.45.8: tag object `{BOTOCORE_TAG_OBJ}`, commit `{BOTOCORE_COMMIT}`; Apache-2.0). boto3 '
              'method names are botocore\'s `xform_name(operation, "_")` for operations present in that file.',
              ] + review_lines(model_id, [o_ for _b, o_, _n, _w in pg] + [model.sh[o_][k_]['target'] for _b, o_, _n, _w in pg for k_ in ('input', 'output')
                                          if k_ in model.sh[o_] and not model.sh[o_][k_]['target'].startswith('smithy.api#')]) + [
              x_ for _b, o_, _n, _w in pg for x_ in EX_NOTES.get(o_, [])] + alias_note(model_id, row) + boto_removed_note(row, [nm for _b, _o, nm, _w in pg]) + [
              np_ops_note(model_id, row),
              ] + errata_lines(model, model_id, [o_ for _b, o_, _n, _w in pg] + [model.sh[o_][k_]['target'] for _b, o_, _n, _w in pg for k_ in ('input', 'output')
                                                  if k_ in model.sh[o_] and not model.sh[o_][k_]['target'].startswith('smithy.api#')], review=False) + (
            [f'- {wh} official example(s) of the operations on this page are not shown: the secret-pattern gate '
                    'matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value '
                    'containing the uppercase placeholder marker `EXAMPLE`.'] if wh else []) + [
              '- Source: ' + (', '.join(f'https://docs.aws.amazon.com/cli/latest/reference/{c}/index.html' for c in (cli_ns or (
                  [c for c in ALIAS[model_id]['cli'].split(',') if c != '-'] if model_id in ALIAS else [])))
                              or 'https://docs.aws.amazon.com/cli/latest/reference/ (no namespace for this service)') +
              f' (AWS CLI v2 command reference {CLI_VER}, retrieved {SAR_DATE}). CLI commands are shown only when the '
              'reference lists them.', '',
              '## Related', '', '- [README](README.md)', '']
        fn = f'operations-{i}.md'
        assert_notes_unique(L, f'{model_id}/{fn}')
        open(os.path.join(outdir, fn), 'w', encoding='utf-8').write('\n'.join(L))
        written.append(fn)
    for i, ch in enumerate(shape_chunks, 1):
        if not ch:  # 型が 1 つも無いモデル（割り付けが [[]]）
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
        L += ['## Notes', ''] + availability_lines(model) + model_note_lines(model_id, 'shapes') + \
            [f'- Source: {src} (api-models-aws commit `{PIN.split("@")[1]}`, {PIN_DATE}).'] + \
            deprecated_notes(model, ch, 'data type') + errata_lines(model, model_id, ch) + ['', '## Related', '', '- [README](README.md)', '']
        assert_notes_unique(L, f'{model_id}/shapes-{i}.md')
        open(os.path.join(outdir, f'shapes-{i}.md'), 'w', encoding='utf-8').write('\n'.join(L))
        written.append(f'shapes-{i}.md')
    STATS['max_page_lines'] = max(STATS['max_page_lines'], *(len(open(os.path.join(outdir, w_), encoding='utf-8').read().split('\n'))
                                                               for w_ in written))
    # 題名が語としての "API" で終わるモデル（"AWS Cloud Control API" 等）は " API" を足さない（"API API" になるため）。
    # 語の一部の "Api"（AmazonApiGatewayManagementApi）は対象外
    api_word = re.search(r'(?:^|\s)API$', title) is not None
    R = [f'# {title} ({model_id})' if api_word else f'# {title} API ({model_id})', '', '| Name | Description | Path |', '|---|---|---|']
    for nm, fn in index_rows:
        R.append(f'| `{nm}` | {cell(index_summary(model, [o for o in model.ops if o.endswith("#" + nm)][0]))} | [{fn}]({fn}#{anchor(nm)}) |')
    # 操作の行の後に shapes ページを 1 行ずつ載せる（試行 PR 1 の Codex P2。shapes が 1 ページなら接尾辞なしの Data types）
    sps = [w_ for w_ in written if w_.startswith('shapes-')]
    for w_ in sps:
        lab = 'Data types' if len(sps) == 1 else f'Data types ({w_[:-3]})'
        R.append(f'| {lab} | Structures, unions, enums and errors referenced by the operations of `{model_id}`. | [{w_}]({w_}) |')
    # gen99: モデル全体の新規受付終了の告知は README にも ## Notes として置く（表の後。告知の無いモデルの README は従来どおり）
    # gen102（PR #3308 の Codex P1 = 引用を含む README に出典 URL と commit pin が無い）: README には frontmatter が無いので、
    # Availability 行にだけ、各ページの frontmatter の source: と同じ URL（pin したモデルの .json）を引用の直後に付ける。
    # 他の Notes 行・告知の無い README は変えない。ページ側（operations / shapes）は frontmatter があるので従来どおり
    if availability_lines(model):
        R += ['', '## Notes', ''] + [f'{l[:-1]} (Source: {src}).' if l.endswith('.') else f'{l} (Source: {src})'
                                     for l in availability_lines(model)]
    open(os.path.join(outdir, 'README.md'), 'w', encoding='utf-8').write('\n'.join(R) + '\n')
    written.append('README.md')
    return outdir, written, len(model.ops), len(named), title, md(strip_notices(model.tr.get('smithy.api#documentation', '')))


PAGE_BYTES = 300000   # operation ページ 1 枚のバイト数の上限（PR の上限 340,000 B − 部分版 SKILL.md の予備 12,000 B − README の行の余裕）
OP_OVERHEAD_BYTES = 12000  # 見出し・要求行・Notes のバイト数の見込み
OP_OVERHEAD = 40      # operation ページの見出し・要求行・Notes の行数の見込み（LIMIT から差し引く）
SHAPE_OVERHEAD = 60   # shapes ページの見出し・snippet（最も短い shape）・Notes の行数の見込み

# 2026-12-12（ユーザー決定、波 2・3 の SCC 問題）: shapes ページを型の依存順に割り付けるスキル（--topo-shapes-skills）。
# 空なら全モデルが従来のアルファベット順（gen38 と同一の出力）。
TOPO_SKILLS = set()
_WORD = re.compile(r'[A-Za-z_][A-Za-z0-9_]*')


def pinned_alloc(skill, model_id, kind):
    """PIN_ROOT（main の skills/）の <kind>-N.md から {節の名前: ページ番号} と {ページ番号: (節の行数, バイト数)} を読む。"""
    root = os.environ.get('PIN_ROOT')
    if not root or not skill:
        return None
    d = os.path.join(root, skill, 'references', 'api', model_id)
    where, size = {}, {}
    for f in (os.listdir(d) if os.path.isdir(d) else []):
        m = re.fullmatch(kind + r'-(\d+)\.md', f)
        if not m:
            continue
        k = int(m.group(1))
        ls = open(os.path.join(d, f), encoding='utf-8').read().split('\n')
        a = ls.index('## Options / Props') + 2
        b = max(i for i, l in enumerate(ls) if l == '## Notes')
        size[k] = (b - a, sum(len(l.encode()) + 1 for l in ls[a:b]))
        for l in ls[a:b]:
            h = re.fullmatch(r'### `?([A-Za-z0-9_]+)`?', l)
            if h:
                assert where.get(h.group(1), k) == k, (d, f, h.group(1))
                where[h.group(1)] = k
    return (where, size) if where else None


def pin_pages(pin, items, name_of, size_of, cap, byte_cap, label):
    """main にある節は同じページに置く。新しい節と、増えて容量を超えたページの末尾の節は、最後のページの空きか新ページへ。
    節が 1 つも残らないページは除いて番号を詰める（空のページは書かず、part の総数にも数えない）。"""
    where, size = pin
    order = {name_of(x): i for i, x in enumerate(items)}
    assert len(order) == len(items), 'duplicate section name'
    pages = [[] for _ in range(max(size))]
    new = []
    for x in items:
        k = where.get(name_of(x))
        (pages[k - 1] if k else new).append(x)

    def total(pg, j):
        return sum(size_of(x)[j] for x in pg)

    def over(n, b):
        return n > cap or (byte_cap is not None and b > byte_cap)
    moved = []
    for k, pg in enumerate(pages, 1):
        old = size.get(k, (0, 0))
        spill = []
        # 2026-12-26: 末尾が 1 節でほぼ 1 ページ分の節（ec2 の InstanceType）は移さない（移すと、その節だけのページの fence が
        # モデルの節全体になり 1 万行を超える）。そのページは上限を少し超える
        while len(pg) > 1 and size_of(pg[-1])[0] <= cap * 0.9 and ((total(pg, 0) > cap and total(pg, 0) > old[0]) or
                               (byte_cap is not None and total(pg, 1) > byte_cap and total(pg, 1) > old[1])):
            spill.insert(0, pg.pop())
        moved += spill
    STATS['pin_new_' + label] += len(new); STATS['pin_spilled_' + label] += len(moved)
    queue = moved + new
    grown = set()
    for x in queue:
        n, b = size_of(x)
        if pages[-1] and over(total(pages[-1], 0) + n, total(pages[-1], 1) + b):
            pages.append([]); STATS['pin_new_page_' + label] += 1
        pages[-1].append(x); grown.add(len(pages) - 1)
    for k in grown:
        pages[k].sort(key=lambda x: order[name_of(x)])
    STATS['pin_dropped_page_' + label] += sum(1 for c in pages if not c)
    # 節は分割しないため、1 節だけで上限を超えるページは残る（固定しない詰め方と同じ）。件数を出力に残す
    STATS['pin_oversize_page_' + label] += sum(1 for c in pages if len(c) == 1 and over(*(size_of(c[0]))))
    return [c for c in pages if c]


def topo_shape_deps(model, named):
    """sid -> その shape の表からリンクされる shape の sid の集合（member_table と同じ規則: 型表示の中の名前のうち、
    shapes ページに定義のあるもの。名前が同じ shape が複数あれば全部）。enum は表にリンクを持たない。"""
    by_name = collections.defaultdict(list)
    for sid in named:
        by_name[sid.split('#')[1]].append(sid)
    deps = {}
    for sid in named:
        s = model.sh.get(sid, {})
        d = set()
        if s.get('type') not in ('enum', 'intEnum'):
            for m in (s.get('members') or {}).values():
                for w in _WORD.findall(model.tname(m['target'])):
                    for t_ in by_name.get(w, ()):
                        if t_ != sid:
                            d.add(t_)
        deps[sid] = d
    return deps


def _tarjan(nodes, edges):
    index, low, on, st, res, idx = {}, {}, set(), [], [], [0]
    for v0 in nodes:
        if v0 in index:
            continue
        work = [(v0, iter(sorted(edges.get(v0, ()))))]
        index[v0] = low[v0] = idx[0]; idx[0] += 1; st.append(v0); on.add(v0)
        while work:
            v, it = work[-1]
            w = next(it, None)
            if w is not None:
                if w not in index:
                    index[w] = low[w] = idx[0]; idx[0] += 1; st.append(w); on.add(w)
                    work.append((w, iter(sorted(edges.get(w, ())))))
                elif w in on:
                    low[v] = min(low[v], index[w])
                continue
            work.pop()
            if work:
                low[work[-1][0]] = min(low[work[-1][0]], low[v])
            if low[v] == index[v]:
                comp = []
                while True:
                    x = st.pop(); on.discard(x); comp.append(x)
                    if x == v:
                        break
                res.append(sorted(comp, key=lambda x: x.split('#')[1]))
    return res


def topo_shape_chunks(model, named):
    """型の依存順に shape をページへ割り付ける。依存先（リンク先）の強連結成分を先に置き、同順位は成分内の最小の名前の
    アルファベット順。強連結成分（再帰型・相互参照）はページの途中で切らない（成分だけで LIMIT を超えるときだけ、
    成分の中を従来の規則で切る = その成分の中だけに前方リンクが残る）。返り値: (chunks, deps, sid -> 成分番号)。"""
    import heapq
    deps = topo_shape_deps(model, named)
    comps = _tarjan(sorted(named, key=lambda x: x.split('#')[1]), deps)
    cid = {x: i for i, c in enumerate(comps) for x in c}
    succ = collections.defaultdict(set)
    indeg = collections.Counter()
    for a, ds in deps.items():
        for b in ds:
            ca, cb = cid[a], cid[b]
            if ca != cb and ca not in succ[cb]:
                succ[cb].add(ca); indeg[ca] += 1      # b（依存先）を a より先に
    heap = [(comps[i][0].split('#')[1], i) for i in range(len(comps)) if indeg[i] == 0]
    heapq.heapify(heap)
    order = []
    while heap:
        _, i = heapq.heappop(heap)
        order.append(i)
        for j in succ[i]:
            indeg[j] -= 1
            if indeg[j] == 0:
                heapq.heappush(heap, (comps[j][0].split('#')[1], j))
    assert len(order) == len(comps), 'cycle in the shape condensation'
    cap = LIMIT - SHAPE_OVERHEAD
    chunks, lines = [[]], 0
    for i in order:
        comp = comps[i]
        ns = [len(shape_block(model, x, {})) for x in comp]
        if lines + sum(ns) > cap and chunks[-1]:
            chunks.append([]); lines = 0
        if sum(ns) > cap:
            STATS['shape_scc_over_limit'] += 1
            for x, n in zip(comp, ns):
                if lines + n > cap and chunks[-1]:
                    chunks.append([]); lines = 0
                chunks[-1].append(x); lines += n
        else:
            chunks[-1] += comp; lines += sum(ns)
    return chunks, deps, cid


def topo_move_ok(chunks, deps, cid, x, src, dst):
    """snippet 用の短い shape x を chunks[src] から chunks[dst]（隣）へ移しても前方リンクが生じないか。"""
    if sum(1 for c in cid.values() if c == cid[x]) > 1:
        return False                                   # 強連結成分は分けない
    pg = {y: k for k, ch in enumerate(chunks) for y in ch}
    if dst > src:   # 後ろへ移す: dst より前のページに x を指す shape があれば前方リンクになる
        return not any(x in deps[y] and pg[y] < dst for y in pg if y != x)
    # 前へ移す: x が dst より後ろのページの shape を指していれば前方リンクになる
    return all(pg[d] <= dst for d in deps[x])


def topo_stats(chunks, deps, cid):
    pg = {y: k for k, ch in enumerate(chunks) for y in ch}
    STATS['shape_topo_models'] += 1
    for a, ds in deps.items():
        for b in ds:
            if pg[b] > pg[a]:
                STATS['shape_forward_links'] += 1
                if cid[a] != cid[b]:
                    STATS['shape_forward_links_outside_scc'] += 1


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
    # 形状自体の deprecated trait（operation と同じ書式。since は operation 側も出さない。PR #2971 sqs InvalidIdFormat、
    # 2026-12-14）。member の deprecated は従来どおり member_table 側
    if 'smithy.api#deprecated' in tr:
        dp = tr['smithy.api#deprecated']
        L.append(f"- Deprecated{': ' + esc_emph(dp['message']) if dp.get('message') else ''}")
    if tr.get('smithy.api#documentation'):
        d1 = desc_text(model, sid) or md(tr['smithy.api#documentation'])
        if d1:  # "<p/>" のように本文が無い説明は行を出さない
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


def added_drop_note(model_id, names):
    """data/added_drop.tsv で足さなかった同名 action（このページの分）の Notes の行（0 行か 1 行。gen85）。"""
    import md_ops
    hit = [(n, md_ops.ADD_DROPPED[(model_id, n)]) for n in names if (model_id, n) in md_ops.ADD_DROPPED]
    if not hit:
        return []
    rows = list(dict.fromkeys(id(md_ops.ADD_DROP[(model_id, a.partition(':')[0])]) for _n, lst in hit for a, _u in lst))
    r = next(v for v in md_ops.ADD_DROP.values() if id(v) == rows[0])
    return ['- Not added from the actions table of the Service Authorization Reference: the actions table links these '
            'actions to the operation\'s API Reference page, but they are not permissions for this API. '
            + ' | '.join(f"`{n}`: " + '; '.join(f'`{a}` (linked to {u})' for a, u in lst) for n, lst in hit)
            + f'. The {r["guide"]} ({r["url"]}, retrieved {r["retrieved"]}) states "{r["quote"]}"; {r["comment"]}.']


def refined_note(model_id, names):
    """md_ops.refine で節の項目を使わなかった operation（このページの分）の Notes の行（0 行か 1 行）。節の action と、その
    action 表のリンク先（別 API の operation ページ）を書き、読み手が SAR で確かめられるようにする。"""
    hit = [(n, REFINED[(model_id, n)]) for n in names if (model_id, n) in REFINED]
    if not hit:
        return []
    parts = []
    import md_ops as _mo
    for n, (acts, conf, add) in hit:
        # gen97: md_ops.UNATTR の action（同じ prefix の別の節の action 表にだけあるもの）は理由を分けて書く
        un = _mo.UNATTR.get((model_id, n), [])
        una = [a for a, _t, _o in un]
        lconf = [(a, urls) for a, urls in conf if a not in una]
        cl = '; '.join(f"`{a}` to {' and '.join(urls)}" for a, urls in lconf)
        kept = [a for a in acts if a not in [c for c, _ in conf]]
        txt = (f"`{n}`: the entry lists {', '.join(f'`{a}`' for a in acts)}; the actions table links {cl}, so "
               f"{'that action is' if len(lconf) == 1 else 'those actions are'} not shown")
        for a, own_t, oth in un:
            txt += (f"; `{a}` has no entry in the actions table of the section {' / '.join(own_t)} (the section whose entry "
                    f"lists `{n}` for this API) and is defined only in the actions table of the section "
                    + ' / '.join(f'{t} (linked to {u})' if u else t for t, _an, u in oth)
                    + ', so it cannot be attributed to this API and is not shown')
        if kept:
            txt += f"; kept: {', '.join(f'`{a}`' for a in kept)}"
        if add:
            txt += '; added: ' + '; '.join(f'`{a}`, which the actions table links to {u}' for a, u in add)
        if not kept and not add:
            txt += '; shown as "not listed" because no other action is documented for this operation'
        if (model_id, n) in __import__("md_ops").DROPPED:
            txt += ('; the pages linked for these actions are the same API\'s own operations of those names, so they are '
                    'permissions of those operations')
        parts.append(txt)
    return ['- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" '
            'entry of these operations lists actions whose own entries in the actions table link to an operation of '
            'another API (the reference lists same-named operations of several APIs under one entry); only those actions '
            + ('are left out. ' if not any(_mo.UNATTR.get((model_id, n)) for n, _h in hit) else
               'are left out, together with actions of such an entry that are defined only in the actions table of another '
               "API's section of the reference. ")
            + ' | '.join(parts) + '.']


# 新しい operation が not listed で、件数の行が矛盾に読まれたサービスだけ補足する
CLARIFY_NOT_LISTED = {'interconnect'}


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
                'local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.'
                + (' Operations shown as "not listed" are mapped by neither source.' if model_id in CLARIFY_NOT_LISTED else ''))
    return ('- Not published (counts for the whole service): the Service Authorization Reference JSON ' + '; '.join(parts) +
            '. The JSON states no license, so it is used only for a local cross-check and nothing from it is shown.')


def load_common(model_dir, full_md, llms, bc_data, np_tsv):
    """公開物の材料を読む（SAR JSON は読まない）。OPMAP / OPPREF / SAR_PAGES / NP / NOMD / BOTO / CLI_REF を埋める。"""
    global BOTO
    sys.path.insert(0, HERE)
    from md_ops import load_md, opmap, refine, Botocore, DROPPED
    from gen_iam import slugs, load_np
    rows = list(csv.DictReader(open(os.path.join(os.path.dirname(HERE), 'services.tsv'), encoding='utf-8'), delimiter='\t'))
    mdp = load_md(full_md)
    mops = {r['id']: {o.split('#')[1] for o in Model(os.path.join(model_dir, r['file'])).ops} for r in rows}
    auth, pref, stat = opmap(mdp, rows, mops, {r['id']: boto_for(r, None) for r in rows})
    # 2026-12-02（試行 PR #1487 の P0）: 節の項目が別 API の同名 operation のもの（SAR が名前で畳んだもの）を、action 表の
    # リンクで検出して外す（md_ops.refine）。not_published.tsv（sar_json_counts.py）は検証前の対応と JSON を比べた件数のまま
    # gen97: 節ごとの action 表（md_ops.refine が帰属できない action を判定する。PR #3280）
    from sar_md import parse_sections
    ref, changes, _ns, added = refine(mdp, rows, mops, {r['id']: boto_for(r, None) for r in rows}, auth,
                                      sections=parse_sections(open(full_md, encoding='utf-8').read()))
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
    # gen85: data/added_drop.tsv で足さなかった action の行（<out>.added_drop.tsv。prefix の決め方は下の ADDED_ROWS と同じ）
    import md_ops as _mo
    for r in rows:
        ks = model_keys(r, boto_for(r, None))
        for (m_, op), lst in sorted(_mo.ADD_DROPPED.items()):
            if m_ != r['id']:
                continue
            for p_, svc in mdp.items():
                for o_, sdk, a_ in svc['opitems']:
                    if o_ == op and (set(sdk) & set(boto_for(r, None)) if sdk else p_ in ks):
                        ADD_DROP_ROWS.append((p_, op, ','.join(sdk) or '-', m_, ';'.join(f'{a}|{u}' for a, u in lst)))
    # gen_iam.py --added が operation 表に同じ同名 action を足すための行（API ページの IAM actions 行と表を一致させる）。
    # 節に項目が無い operation は prefix = action の prefix、SDK client = '!'（表に行が無い。gen_iam.py は Notes だけに書く）
    for r in rows:
        mid = r['id']
        ks = model_keys(r, boto_for(r, None))
        for (m_, op), lst in sorted(added.items()):
            if m_ != mid:
                continue
            val = ';'.join(f'{a}|{u}' for a, u in lst)
            hit = False
            for p_, svc in mdp.items():
                for o_, sdk, a_ in svc['opitems']:
                    if o_ == op and (set(sdk) & set(boto_for(r, None)) if sdk else p_ in ks):
                        im = sorted(r2['id'] for r2 in rows if op in mops[r2['id']] and
                                    (set(boto_for(r2, None)) & set(sdk) if sdk else p_ in model_keys(r2, boto_for(r2, None))))
                        ADDED_ROWS.append((p_, op, ','.join(sdk) or '-', mid, val, ','.join(im)))
                        hit = True
            if not hit:
                for q in dict.fromkeys(a.partition(':')[0] for a, _u in lst):
                    ADDED_ROWS.append((q, op, '!', mid, ';'.join(f'{a}|{u}' for a, u in lst if a.startswith(q + ':')), mid))
    STATS.update({'md_items_' + k: v for k, v in stat.items()})
    load_errata(os.path.join(DATA, 'errata.tsv'))
    load_review_notes(os.path.join(DATA, 'review_notes.tsv'))
    load_model_notes(os.path.join(DATA, 'model_notes.tsv'))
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
    # 2026-12-13（PR #2898 の local-llm P1）: 自分の CLI 名前空間・boto3 client・SAR の SDK client を持たないモデルが、同じ API を
    # 別モデルの名前で提供されているもの（cloudwatch-events -> eventbridge）。明示の表だけ（推測しない）で、ページの CLI / boto3 /
    # IAM の行は "not listed for this model" のまま、別モデルの検証済みの名前を添える。表の行は次の条件を全部満たさないと止める:
    # 同じ endpointPrefix・API version、operation が部分集合、自分は CLI 名前空間を持たず別モデルは持つ、別モデルの botocore
    # client の serviceId が別モデルの sdkId と一致し自分の sdkId とは違う。
    byid_ = {r['id']: r for r in rows}
    for l in open(os.path.join(os.path.dirname(HERE), 'data', 'model_alias.tsv'), encoding='utf-8').read().split('\n')[1:]:
        if not l:
            continue
        mid, alt = l.split('\t')[:2]
        a, b = byid_[mid], byid_[alt]
        acli = [c for c in b['cli'].split(',') if c != '-']
        bc_ = [BOTO.service(c, b['version']) for c in boto_for(b, None)]
        why = [k for k, ok in (('endpointPrefix', a['endpointPrefix'] == b['endpointPrefix']),
                               ('version', a['version'] == b['version']),
                               ('operation subset', mops[mid] <= mops[alt]),
                               ('cli', a['cli'] in ('', '-') and bool(acli)),
                               ('botocore serviceId', bool(bc_) and all(x and x[2] == b['sdkId'] != a['sdkId'] for x in bc_)))
               if not ok]
        if why:
            raise SystemExit(f'model_alias.tsv {mid} -> {alt}: check failed: {why}')
        ALIAS[mid] = b
    return rows, None, None


def boto_for(row, sdk_names):
    # cli 列（改名適用済み）から boto3 名へ戻す
    rev = {'s3api': 's3', 'deploy': 'codedeploy', 'configservice': 'config', 'eventsv2': 'eventbridgev2'}
    return [rev.get(c, c) for c in row['cli'].split(',') if c != '-']


def main():
    global FIRST_SENTENCE, STRICT_EXAMPLES
    # 2026-12-12: --topo-shapes-skills a,b,c（shapes ページを型の依存順に割り付けるスキル。省略時は全部従来の順）
    if '--topo-shapes-skills' in sys.argv:
        _i = sys.argv.index('--topo-shapes-skills')
        TOPO_SKILLS.update(x for x in sys.argv[_i + 1].split(',') if x)
        del sys.argv[_i:_i + 2]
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
            mstale = [r['_line'] for r in MODEL_NOTES if not MODEL_NOTES_USED[r['_line']]]
            print('model notes applied', {k: v for k, v in sorted(MODEL_NOTES_USED.items())}, 'stale lines', mstale)
            if mstale:
                raise SystemExit(f'model_notes.tsv lines did not match any model: {mstale}')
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
        # gen85: data/added_drop.tsv で足さなかった action（gen_iam.py が <out>.added_drop.tsv を読み、表の Notes に書く）
        with open(out.rstrip('/') + '.added_drop.tsv', 'w', encoding='utf-8') as w:
            w.write('prefix\toperation\tsdk_client\tmodel\tdropped\n')
            for row_ in sorted(set(ADD_DROP_ROWS)):
                w.write('\t'.join(row_) + '\n')
        with open(out.rstrip('/') + '.added.tsv', 'w', encoding='utf-8') as w:
            w.write('prefix\toperation\tsdk_client\tmodel\tadded\titem_models\n')
            for row_ in sorted(set(ADDED_ROWS)):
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
