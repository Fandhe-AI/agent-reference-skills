#!/usr/bin/env python3
"""分割 PR 用の部分版 SKILL.md を作る。使い方: partial_skill.py <hand SKILL.md> <branch のスキルディレクトリ> <出力先>

分割投入中の PR head では、まだ投入されていないカテゴリへの導線が切れる（Codex が P1 で指摘する）。
ブランチ上に実在するディレクトリだけをツリー・マッピング表に残し、未投入のカテゴリはリンクなしで
「後続 PR で投入」と分けて書く。全カテゴリが揃ったブランチでは入力と同じ内容になる。"""
import os, re, sys

src, skill_dir, out = sys.argv[1], sys.argv[2], sys.argv[3]
text = open(src, encoding='utf-8').read()

# SKILL.md が補助ファイル（skill-anatomy.md「補助ファイル」。スキル直下の layout.md・task-map.md・coverage.md・freshness.md）へ
# 節を分けているとき、下のツリー・マッピング表の枝刈りは SKILL.md の本文にしか効かない（分けた節は `## ディレクトリ構成` 等の目印が
# 本文に無く、何もせず素通りする）。補助ファイル側の未投入カテゴリへの導線は、このツールでは落とせないので手で直す
_companions = [n for n in ('layout.md', 'task-map.md', 'coverage.md', 'freshness.md')
               if re.search(rf'\]\((?:\./)?{re.escape(n)}(?:#[^)]*)?\)', text)]
if _companions:
    print('WARNING: SKILL.md が補助ファイル ' + ', '.join(_companions) + ' を指している。部分版にするのは SKILL.md の本文だけで、'
          '補助ファイル内の未投入カテゴリへの導線は枝刈りされない。分割投入では補助ファイルを手で直すこと', file=sys.stderr)
exists = lambda rel: os.path.exists(os.path.join(skill_dir, rel))

# cx: 認可ビューの 2 ページは Insights の他ページより後の PR で投入する（#1235 の差分上限）。未投入の間は本文の導線から外す
if os.path.basename(os.path.normpath(skill_dir)) == 'gcp-gemini-enterprise-cx' and not exists('references/insights-quality-export-access/use-authorized-views.md'):
    for _a, _b in (('Pub/Sub 通知・fine-grained access control・CMEK', 'Pub/Sub 通知・CMEK'),
                   ('Insights の閲覧範囲の制御は `insights-quality-export-access/` の fine-grained access control の 2 ページ', 'Insights の閲覧範囲の制御（fine-grained access control の 2 ページ）は後続 PR で投入'),
                   ('| authorized views による fine-grained access control・CMEK・', '| CMEK・')):
        assert _a in text, _a
        text = text.replace(_a, _b)

def _rest_source_urls(keys):
    # 機械生成の REST ページの frontmatter にある出典（Discovery document）を集める。ブランチに未投入の API でも、
    # 全量の生成物（out）から版付きの URL を引けるので、SKILL.md から直接案内できる
    urls = []
    for k in keys:
        if k.split('/')[0] != 'rest': continue
        d = os.path.join(f'_/tools/gcp/out/{_sk}/references', k)
        for root, _, fs in os.walk(d):
            for f in sorted(fs):
                if not f.endswith('.md') or f == 'README.md': continue
                fm = open(os.path.join(root, f), encoding='utf-8').read().split('\n---', 1)[0]
                for u in re.findall(r'https://[^\s]+', fm):
                    if u not in urls: urls.append(u)
    return urls


def _mach_note(mach):
    # 部分投入中の機械生成カテゴリごとに、載っていない項目の公式の参照先を挙げる。REST メソッドの契約は gcloud / IAM の
    # リファレンスには無いため、REST はそのカテゴリのページの出典（Discovery document）を案内する（#1238 の Codex P2）
    tops = {k.split('/')[0] for k in mach}
    out = []
    if 'gcloud' in tops: out.append('載っていないコマンドは gcloud の公式リファレンス（https://docs.cloud.google.com/sdk/gcloud/reference ）')
    if 'rest' in tops:
        urls = _rest_source_urls(mach)
        out.append('載っていない REST メソッドはその API の Discovery document（' + ' 、'.join(urls) + ' ）' if urls else
                   '載っていない REST メソッドは各 API の公式 REST リファレンス')
    if 'iam' in tops: out.append('載っていないロールは IAM の公式リファレンス（https://docs.cloud.google.com/iam/docs/roles-permissions ）')
    return ('、'.join(out) + 'を引く。') if out else ''

missing = []  # 未投入カテゴリ（出現順・重複なし）


def _pending_ref():
    """概要・探索手順から未投入一覧（マッピング表の直後）を指す括弧書き。
    gcloud がグループ単位で一部だけ投入済みのときだけ、一覧にグループ名が載ると書く（#1260 / #1262 の Codex P2:
    gcloud が丸ごと未投入のブランチでは一覧はカテゴリ名 `gcloud` だけで、グループ名は無い）。"""
    if exists('references/gcloud'):
        return '（一覧は「タスク → カテゴリ マッピング」の表の直後。gcloud のグループ単位の未投入分もそこに載せる）'
    return '（一覧は「タスク → カテゴリ マッピング」の表の直後）'



def note_missing(name):
    if name not in missing:
        missing.append(name)


# 一部だけ投入済みのカテゴリ（生成物・手書き原稿のページ数より少ない）。{rel: (have, total)}
_sk = os.path.basename(os.path.normpath(skill_dir))


def _pages(root):
    return sum(1 for _, _, fs in os.walk(root) for f in fs if f.endswith('.md') and f != 'README.md')


partial = {}
for _base in (f'_/tools/gcp/out/{_sk}', f'_/tools/gcp/hand/{_sk}'):
    for _d, _subs, _fs in os.walk(os.path.join(_base, 'references')):
        if not any(f.endswith('.md') and f != 'README.md' for f in _fs):
            continue
        _rel = os.path.relpath(_d, _base)
        if exists(_rel):
            _have, _total = _pages(os.path.join(skill_dir, _rel)), _pages(_d)
            if _have < _total:
                partial[_rel.removeprefix('references/')] = (_have, _total)
_all_md = {f for _, ds, fs in os.walk(skill_dir) for f in fs + ds}  # ページ名とカテゴリ（ディレクトリ）名


def _glob_exists(pat):
    rx = re.compile('^' + re.escape(pat).replace('\\*', '.*') + '$')
    return any(rx.match(f) for f in _all_md)


# 1. ディレクトリ構成ツリー: 未投入カテゴリのブロック（見出し行と、それより深い字下げの行）を落とす
def prune_tree(block):
    lines = block.split('\n')
    out_lines, skip_indent = [], None
    stack = []  # (indent, name) of enclosing directories
    cur_partial = []  # [indent, rel] of the partially published directory being listed
    for ln in lines:
        indent = len(ln) - len(ln.lstrip(' '))
        if skip_indent is not None:
            if ln.strip() and indent > skip_indent:
                continue
            skip_indent = None
        # 1 行に複数のディレクトリを並べた行（`ai/ ai-platform/ gemini/ vector-search/` 等）は、ブランチ上に実在するものだけを残し、
        # 未投入のものは載せない。後続のグループは親（gcloud/）の注記と「後続 PR で投入するカテゴリ」の一覧が案内する
        # （#1265 の Codex P1: ツリーには実在するディレクトリだけを載せる。P2: 子の行の注記に挙げると配下に入るように読める）
        multi = re.match(r'^( +)((?:[A-Za-z0-9_.-]+/ +)+[A-Za-z0-9_.-]+/)(\s.*|)$', ln)
        if multi:
            _parent = '/'.join(n for i, n in stack if i < indent)
            _parent = _parent.split('/', 2)[-1] if _parent.startswith('skills/') else _parent
            _names = [x.rstrip('/') for x in multi.group(2).split()]
            _keep = [x for x in _names if exists(f'{_parent}/{x}' if _parent else x)]
            if _keep and len(_keep) < len(_names):
                ln = multi.group(1) + ' '.join(f'{x}/' for x in _keep) + multi.group(3)
        m = re.match(r'^( +)([A-Za-z0-9_.-]+)/(\s|$)', ln)
        if m:
            name = m.group(2)
            while stack and stack[-1][0] >= indent:
                stack.pop()
            rel = '/'.join([n for _, n in stack] + [name])
            # rel is relative to the skill root (the tree's first line is skills/<skill>/ at indent 0)
            rel = rel.split('/', 2)[-1] if rel.startswith('skills/') else rel
            if indent >= 2 and not exists(rel):
                note_missing(rel if indent == 2 else (name if indent == 4 else rel.removeprefix('references/')))
                skip_indent = indent
                continue
            stack.append((indent, name))
        if m and indent >= 2:
            rel = '/'.join([n for _, n in stack])
            rel = (rel.split('/', 2)[-1] if rel.startswith('skills/') else rel).removeprefix('references/')
            if rel in partial:
                have, total = partial[rel]
                # ディレクトリ行の `x-1.md ... x-N.md` も、ブランチ上に実在するページだけを挙げる（#1254 の Codex P2）
                ln = re.sub(r'([A-Za-z0-9_.]+)-1\.md \.\.\. \1-(\d+)\.md',
                            lambda mm: ', '.join(f'{mm[1]}-{k}.md' for k in range(1, int(mm[2]) + 1) if exists(f'references/{rel}/{mm[1]}-{k}.md')) or mm[0], ln)
                ln = ln.rstrip() + ('、' if '#' in ln else '  # ') + f'分割投入中（{have} / {total} ページ。収録済みは README 掲載分のみ）'
                cur_partial[:] = [indent, rel]
            elif cur_partial and indent <= cur_partial[0]:
                cur_partial[:] = []
        # 分割投入中のディレクトリの `x-1.md ... x-N.md   # N ページ` 行は、ブランチ上に実在するページ名だけに直す（#1238 の Codex P2）
        rg = re.match(r'^(\s+)([A-Za-z0-9_.]+)-1\.md \.\.\. \2-(\d+)\.md\s+# \d+ ページ\s*$', ln) if cur_partial and not m else None
        if rg:
            _stem, _n = rg.group(2), int(rg.group(3))
            _have = [f'{_stem}-{k}.md' for k in range(1, _n + 1) if exists(f'references/{cur_partial[1]}/{_stem}-{k}.md')]
            if _have and len(_have) < _n:
                ln = f'{rg.group(1)}{", ".join(_have)}   # 収録済み {len(_have)} ページ（全 {_n} ページ。残りは後続 PR で投入）'
        ex = re.search(r'(?:（例: |# 例: )([^）\n]+)', ln)
        if ex:
            sep = '・' if '・' in ex.group(1) else ' / '
            names = [x.strip() for x in ex.group(1).split(sep)]
            keep_n = [x for x in names if os.path.basename(x) in _all_md]
            if len(keep_n) != len(names):
                if keep_n:
                    ln = ln.replace(ex.group(1), sep.join(keep_n))
                elif ex.group(0).startswith('（'):
                    ln = ln.replace(ex.group(0) + '）', '')
                else:
                    ln = ln.replace(ex.group(0), '').rstrip()
                    ln = ln[:-1].rstrip() if ln.endswith('#') else ln
        out_lines.append(ln)
    return '\n'.join(out_lines)


text = re.sub(r'(## ディレクトリ構成\n\n```text\n)(.*?)(\n```)', lambda m: m.group(1) + prune_tree(m.group(2)) + m.group(3), text, count=1, flags=re.S)

# 2. マッピング表: リンク先が実在しない行を落とし、表の直後に未投入カテゴリを列挙する
def prune_table(sec):
    keep = []
    for ln in sec.split('\n'):
        links = re.findall(r'\]\(((?!https?://)[^)#]+)\)', ln)
        if ln.startswith('|') and links and not all(exists(l) for l in links):
            # 未投入として挙げるのはリンク先が実在しないカテゴリだけ（同じ行に投入済みカテゴリが並ぶ場合があるため）
            for l in links:
                if exists(l):
                    continue
                m2 = re.match(r'references/([A-Za-z0-9_-]+)(?:/([A-Za-z0-9_-]+)/)?', l)
                if m2 and not exists(f'references/{m2.group(1)}'):
                    note_missing(m2.group(1))
                elif m2 and m2.group(2) and not exists(f'references/{m2.group(1)}/{m2.group(2)}'):
                    note_missing(f'{m2.group(1)}/{m2.group(2)}')
                elif not m2:
                    note_missing(l.split('/')[0])
            continue
        keep.append(ln)
    return '\n'.join(keep)


m = re.search(r'(## タスク → カテゴリ マッピング\n)(.*?)(?=\n## )', text, re.S)
if m:
    sec = prune_table(m.group(2))
    # 表のリンク先に出てこない未投入のサブディレクトリ（`rest-schemas/<api>/` 等）と、一部だけ投入済みのカテゴリも一覧に載せる
    # （探索手順の収録範囲の記述と食い違わないようにする。Codex が P2 で指摘するため）
    _sub = []
    for _c in ('gcloud', 'rest', 'rest-schemas'):
        _full = os.path.join(f'_/tools/gcp/out/{_sk}/references', _c)
        if os.path.isdir(_full) and exists(f'references/{_c}'):
            _sub += [f'{_c}/{d}' for d in sorted(os.listdir(_full)) if os.path.isdir(os.path.join(_full, d)) and not exists(f'references/{_c}/{d}')]
    _list = missing + [x for x in _sub if x not in missing]
    if _list or partial:
        sec = sec.rstrip('\n') + '\n\n' + ('後続 PR で投入するカテゴリ（分割投入中。投入後にツリーと上の表へ追加する）: ' + ' / '.join(f'`{c}`' for c in _list) if _list else '分割投入中') + \
            ('。一部だけ収録済み: ' + ' / '.join(f'`{k}`（{h} / {n} ページ）' for k, (h, n) in partial.items()) if partial else '') + \
            '。収録済みのページは各カテゴリの README.md の索引で確認する\n'
    text = text[:m.start(2)] + sec + text[m.end(2):]

# 3. 探索手順: 未投入ディレクトリの README を指す記述に注記を付ける
def mark(mm):
    p = mm.group(1)
    return mm.group(0) if exists(p) else mm.group(0) + '（後続 PR で投入）'


m = re.search(r'(## 探索手順\n)(.*?)(?=\n## )', text, re.S)
if m:
    sec = re.sub(r'`((?:references/)?[A-Za-z0-9_-]+/README\.md)`', mark, m.group(2))
    # カテゴリ名だけを挙げる記述（`python` / `rust-calls` 等）も、未投入なら同じ注記を付ける
    sec = re.sub(r'`([A-Za-z0-9_-]+)`', lambda mm: mm.group(0) + '（後続 PR で投入）' if mm.group(1) in missing else mm.group(0), sec)
    text = text[:m.start(2)] + sec + text[m.end(2):]

# 4. 未投入ディレクトリへの導線を除く（Codex が「存在しないページへ誘導する」と P1 で指摘するため）。
#    探索手順の番号付き項目は、参照するパスがすべて未投入なら項目ごと落として番号を振り直す。
#    ツリー直後の「`references/<dir>/` が担当する…」段落（と直後の箇条書き）も、<dir> が未投入なら落とす。
def ref_exists(r):
    r = r.split('<')[0].rstrip('/')
    if not r:
        return True
    if r.startswith('references/'):
        return exists(r)
    return exists(r) or exists('references/' + r)


def body_tail(s, i):
    return s[i:i + 12]


def path_refs(s):
    return [r for r in re.findall(r'`([^`]+)`', s) if not re.search(r'\s', r) and '/' in r and (r.endswith('.md') or r.endswith('/') or r.startswith('references/'))]


dropped_machine = False
if missing:
    m = re.search(r'(## ディレクトリ構成\n.*?\n```\n)(.*?)(?=\n## 探索手順\n)', text, re.S)
    if m:
        blocks = m.group(2).split('\n\n')
        keep, skip_list = [], False
        for b in blocks:
            if skip_list and b.lstrip().startswith('- '):
                skip_list = False
                continue
            skip_list = False
            refs = path_refs(b.strip('\n').split('\n')[0])
            if b.strip('\n').startswith('`references/') and refs and not any(ref_exists(r) for r in refs):
                skip_list = b.rstrip().endswith(':') or b.rstrip().endswith('：')
                continue
            keep.append(b)
        text = text[:m.start(2)] + '\n\n'.join(keep) + text[m.end(2):]
    m = re.search(r'(## 探索手順\n)(.*?)(?=\n## )', text, re.S)
    if m:
        out_lines, n = [], 0
        machine_missing = not exists('references/gcloud') and not exists('references/rest') and not exists('references/iam')
        for ln in m.group(2).split('\n'):
            mm = re.match(r'^(\d+)\. (.*)$', ln)
            if mm:
                refs = path_refs(mm.group(2))
                if refs and not any(ref_exists(r) for r in refs):
                    dropped_machine = True
                    continue
                if machine_missing and '機械生成' in mm.group(2):
                    continue
                n += 1
                body = re.sub(r'`([^`]+)`', lambda x: x.group(0) + '（後続 PR で投入）' if x.group(1) in refs and not ref_exists(x.group(1)) and '（後続 PR で投入）' not in body_tail(mm.group(2), x.end()) else x.group(0), mm.group(2))
                out_lines.append(f'{n}. {body}')
                continue
            refs = path_refs(ln)
            if refs and not any(ref_exists(r) for r in refs) and not ln.startswith('|'):
                continue
            out_lines.append(ln)
        sec = '\n'.join(out_lines)
        if dropped_machine:
            sec = sec.rstrip('\n') + '\n\n未投入カテゴリ' + _pending_ref() + 'の探索手順は投入時に追加する。それまで上の手順が未投入カテゴリを指すときは、該当する公式ガイド（https://docs.cloud.google.com/ 配下）を引く。' + _mach_note([c for c in missing if c.split('/')[0] in ('gcloud', 'rest', 'iam')]) + '\n'
        text = text[:m.start(2)] + sec + text[m.end(2):]

# 4b. 探索手順: ページ名のパターン（`compute-tpus-*` 等）に一致するページが無ければ注記し、分割投入中のカテゴリを明示する
# （大文字の環境変数名 `CLOUDSDK_AUTH_*` 等はパターンではないので注記しない。#1235 の Codex P2）
m = re.search(r'(## 探索手順\n)(.*?)(?=\n## )', text, re.S)
if m:
    sec = re.sub(r'`([A-Za-z0-9_.-]+\*)`(?!（後続 PR で投入）)', lambda x: x.group(0) if _glob_exists(x.group(1)) or re.fullmatch(r'[A-Z0-9_]+\*', x.group(1)) else x.group(0) + '（後続 PR で投入）', m.group(2))
    if partial:
        _rs = any(k == 'rest-schemas' or k.startswith('rest-schemas/') for k in partial)
        # 機械生成（gcloud / rest / iam）以外の部分カテゴリは、そのカテゴリのページの出典（frontmatter の source）を案内先にする
        _mach = [k for k in partial if k.split('/')[0] in ('gcloud', 'rest', 'iam')]
        _docs = {}
        for k in partial:
            if k.split('/')[0] in ('gcloud', 'rest', 'rest-schemas', 'iam'): continue
            for _base in (f'_/tools/gcp/out/{_sk}', f'_/tools/gcp/hand/{_sk}'):
                _dd = os.path.join(_base, 'references', k)
                if not os.path.isdir(_dd): continue
                for _f in sorted(os.listdir(_dd)):
                    if not _f.endswith('.md') or _f == 'README.md': continue
                    _fm = open(os.path.join(_dd, _f), encoding='utf-8').read().split('\n---', 1)[0]
                    for _u in re.findall(r'https://[^\s]+', _fm):
                        _docs.setdefault(k, [])
                        if _u not in _docs[k]: _docs[k].append(_u)
        sec = sec.rstrip('\n') + '\n\n分割投入中のカテゴリ（' + ' / '.join(f'`{k}`: {h} / {n} ページ' for k, (h, n) in partial.items()) + '）は、その README に載っているページだけが収録済み。' + \
            _mach_note(_mach) + \
            ''.join(f'`{k}` の載っていない構文・関数等は、そのカテゴリの出典の公式ページ（' + ' 、'.join(us) + ' ）を引く。' for k, us in _docs.items()) + \
            ('載っていないメッセージ型（`rest-schemas/`）は、各 API の公式 REST リファレンスか、各 REST ページの Notes の `Generated from` の行にある commit 固定の Discovery document の `schemas` を引く。' if _rs else '') + '\n'
    text = text[:m.start(2)] + sec + text[m.end(2):]

# 4c. サブディレクトリ単位で一部だけ投入済みの機械生成カテゴリ（`rest/<api>/` 等）。探索手順・ツリー・対象外の記述が
#     未投入のサブディレクトリへ誘導しないよう、収録済みの範囲を明記する（Codex が P1 で指摘するため）
sub_missing = {}
for _c in ('gcloud', 'rest', 'rest-schemas'):
    _full = os.path.join(f'_/tools/gcp/out/{_sk}/references', _c)
    if os.path.isdir(_full) and exists(f'references/{_c}'):
        _subs = sorted(d for d in os.listdir(_full) if os.path.isdir(os.path.join(_full, d)))
        _have = [d for d in _subs if exists(f'references/{_c}/{d}')]
        _miss = [d for d in _subs if not exists(f'references/{_c}/{d}')]
        if _miss:
            sub_missing[_c] = (_have, _miss)
# REST ページは投入済みでメッセージ型（rest-schemas）が丸ごと未投入の間は、型の参照先も示す（Codex が P2 で指摘するため）
schemas_pending = exists('references/rest') and not exists('references/rest-schemas') and os.path.isdir(f'_/tools/gcp/out/{_sk}/references/rest-schemas')
if sub_missing or schemas_pending:
    _fmt = lambda xs: ' / '.join(f'`{x}`' for x in xs)
    _sent = ' '.join(f'`references/{c}/` は {_fmt(h)} のみ収録済みで、{_fmt(ms)} は後続 PR で投入する。' for c, (h, ms) in sub_missing.items())
    if schemas_pending:
        _sent += 'メッセージ型のページ（`rest-schemas/`）も後続 PR で投入するため、それまで REST ページに名前だけ出る型は、各 REST ページの Notes の `Generated from` の行にある commit 固定の Discovery document の `schemas` か、各 API の公式 REST リファレンスで引く。'
    if schemas_pending:
        # 探索手順のメッセージ型の参照先を、ブランチ上に実在する Discovery document にする（#1238 の Codex P2）
        text = re.sub(r'メッセージ型 → `references/rest-schemas/[^`]+/README\.md`(?:（後続 PR で投入）)?',
                      'メッセージ型 → 各 REST ページの Notes の `Generated from` の行にある commit 固定の Discovery document の `schemas`（メッセージ型のページは後続 PR で投入）', text)
    m = re.search(r'(## 探索手順\n)(.*?)(?=\n## )', text, re.S)
    if m:
        # 未投入の API も版付きの Discovery document へ直接たどれるようにする（#1251 の Codex P2）
        _pending_urls = _rest_source_urls(f'rest/{x}' for x in sub_missing['rest'][1]) if 'rest' in sub_missing else []
        # REST メソッドと gcloud が揃った後は、残りのメッセージ型だけを案内する（#1252 の Codex P2）
        _tail = ('それまで未投入の API・グループは、各 API の公式 REST リファレンスと gcloud の公式リファレンス（https://docs.cloud.google.com/sdk/gcloud/reference ）を引く。'
                 if 'rest' in sub_missing or 'gcloud' in sub_missing else
                 'それまで未収録のメッセージ型は、各 REST ページの Notes の `Generated from` の行にある commit 固定の Discovery document の `schemas` か、各 API の公式 REST リファレンスを引く。'
                 if 'rest-schemas' in sub_missing else '')
        sec = m.group(2).rstrip('\n') + '\n\n分割投入中: ' + _sent + _tail + (('未投入の API の Discovery document: ' + ' 、'.join(_pending_urls) + ' 。') if _pending_urls else '') + '\n'
        text = text[:m.start(2)] + sec + text[m.end(2):]
    for c, (h, ms) in sub_missing.items():
        text = re.sub(r'(?m)^(\s+' + re.escape(c) + r'/\s+# [^\n]*)$', lambda x: x.group(1) + f'（分割投入中: 収録済みは {" / ".join(h)}）', text, count=1)
    _extra = []
    if 'rest' in sub_missing: _extra.append('分割投入中は未投入の API も公式ページを引く')
    if schemas_pending: _extra.append('メッセージ型は収録まで公式ページか Discovery document を引く')
    if _extra:
        text = text.replace('（`references/rest/` の機械生成ページで代替）', '（`references/rest/` の機械生成ページで代替。' + '。'.join(_extra) + '）')
    # 探索手順の REST の行（`<api>` は上記 N つ）が、未投入の API のディレクトリへ直接誘導しないようにする（Codex が P1 で指摘するため）
    # rest-schemas だけが分割投入中のときも、`<api>` を全 API と読ませない（`rest-schemas/<api>/README.md` が無い API がある）
    _parts = []
    if 'rest' in sub_missing:
        # 未投入の API の `<api>/README.md` を開かせないよう、分割投入中は収録状況が分かる REST 索引を起点にする（#1251 の Codex P2）
        text = text.replace('REST（メソッド・パス・パラメータ）→ `references/rest/<api>/README.md`',
                            'REST（メソッド・パス・パラメータ）→ `references/rest/README.md` の索引で収録済みの API を確認し、その `references/rest/<api>/README.md`', 1)
        _parts.append('REST メソッドは `references/rest/README.md` に載っている API（' + ' / '.join(f'`{x}`' for x in sub_missing['rest'][0]) + '）だけが収録済み')
    if 'rest-schemas' in sub_missing:
        # 未投入の API の `<api>/README.md` を開かせないよう、メッセージ型も収録状況が分かる索引を起点にする（#1254 の Codex P2）
        text = text.replace('メッセージ型 → `references/rest-schemas/<api>/README.md`',
                            'メッセージ型 → `references/rest-schemas/README.md` の索引で収録済みの API を確認し、その `references/rest-schemas/<api>/README.md`', 1)
        _parts.append('メッセージ型は `references/rest-schemas/README.md` に載っている API（' + ' / '.join(f'`{x}`' for x in sub_missing['rest-schemas'][0]) + '）だけが収録済み')
    if _parts:
        # `<api>` の列挙は「上記 N つ。」「`a` / `b` の N つ」「`a` / `b`」（後の 2 つは句点なし、#1251 の Codex P1）の 3 形式がある
        # 未投入の API には REST ページ（`Generated from` の行）が無いので、この節の末尾に出す API 別の Discovery document へ導く（#1251 の Codex P2）
        _has_pending_urls = 'rest' in sub_missing and bool(_rest_source_urls(f'rest/{x}' for x in sub_missing['rest'][1]))
        _type_ref = ('未収録の API は、各 API の公式 REST リファレンスか、この節の末尾にある未投入の API の Discovery document を引く。'
                     '収録済みの API でページに無い型は、その API の REST ページの Notes の `Generated from` の行にある commit 固定の Discovery document の `schemas` か、公式 REST リファレンスを引く'
                     if _has_pending_urls else
                     '未収録の API と、収録済みの API でもページに無い型は、各 API の公式 REST リファレンスか、各 REST ページの Notes の `Generated from` の行にある commit 固定の Discovery document の `schemas` を引く')
        text = re.sub(r'(`<api>` は(?:上記 [0-9０-９一二三四五六七八九十]+ つ| `[^`\n]+`(?: / `[^`\n]+`)*(?: の [0-9]+ つ)?))。?',
                      lambda x: x.group(1) + '（分割投入中: ' + '、'.join(_parts) + '。' + _type_ref + '）。',
                      text, count=1)
        # 未収録の型の参照先は探索手順のこの行に集約し、節の末尾で繰り返さない（#1254 の Codex P2）
        if 'rest-schemas' in sub_missing and _type_ref in text:
            for _dup in ('載っていないメッセージ型（`rest-schemas/`）は、各 API の公式 REST リファレンスか、各 REST ページの Notes の `Generated from` の行にある commit 固定の Discovery document の `schemas` を引く。',
                         'それまで未収録のメッセージ型は、各 REST ページの Notes の `Generated from` の行にある commit 固定の Discovery document の `schemas` か、各 API の公式 REST リファレンスを引く。'):
                text = text.replace(_dup, '')
    if 'rest' in sub_missing:
        _h, _ms = sub_missing['rest']
        text = re.sub(r"は `references/rest/([A-Za-z0-9_-]+)/`[^。\n]*?（`grep -rn '([^']+)' references/rest/\1/` で引く）",
                      lambda x: x.group(0) if x.group(1) not in _ms else f'は `references/rest/{x.group(1)}/` に収録する（後続 PR で投入）。それまでは各 API の公式 REST リファレンスで `{x.group(2)}` を引く',
                      text)
    # ツリー直後の API 一覧（`references/rest/` `references/rest-schemas/` の API（N）: ...）に、カテゴリ別の収録範囲を添える
    if 'rest' in sub_missing or 'rest-schemas' in sub_missing:
        def _ann(m):
            parts = []
            for c, lbl in (('rest', 'REST メソッド'), ('rest-schemas', 'メッセージ型')):
                if c in sub_missing: parts.append(f'{lbl}（`{c}/`）は ' + ' / '.join(f'`{x}`' for x in sub_missing[c][0]) + ' のみ収録済み')
                elif exists(f'references/{c}'): parts.append(f'{lbl}（`{c}/`）は上記の全 API を収録済み')
            parts += [f'`{k}` は {h} / {n} ページ' for k, (h, n) in partial.items() if k.split('/')[0] in ('rest', 'rest-schemas')]
            return m.group(0)[:-1] + '（分割投入中: ' + '、'.join(parts) + '）。'
        text = re.sub(r'(?m)^`references/rest/` `references/rest-schemas/` の API（[0-9]+）: [^\n]*。$', _ann, text, count=1)
    for c in sub_missing:
        if c != 'rest':
            text = text.replace(f'（`references/{c}/` の機械生成ページで代替）', f'（`references/{c}/` の機械生成ページで代替。分割投入中は未投入の API に限り公式ページを引く）')

# 5. 本文の残りに出る未投入ディレクトリ（`references/<dir>/`）にも注記を付ける
if missing:
    text = re.sub(r'`(references/[A-Za-z0-9_-]+/)`(?!（後続 PR で投入）)', lambda x: x.group(0) if exists(x.group(1)) else x.group(0) + '（後続 PR で投入）', text)

# 6. 冒頭の概要段落（H1 から「## ディレクトリ構成」まで）で、未投入のカテゴリ・機械生成ページを収録済みと読める記述に注記する
#    （Codex が「存在しない参照先へ誘導する」と P1 で指摘するため）
if missing:
    m = re.search(r'(\n# [^\n]+\n)(.*?)(?=\n## ディレクトリ構成\n)', text, re.S)
    if m:
        sec = m.group(2)
        sec = re.sub(r'`([A-Za-z0-9_-]+)` カテゴリ', lambda x: x.group(0) + '（後続 PR で投入）' if x.group(1) in missing else x.group(0), sec)
        if not exists('references/gcloud') and not exists('references/rest') and not exists('references/iam'):
            sec = sec.replace('機械生成ページは本スキルにある', '機械生成ページは本スキルに後続 PR で投入する（それまでは公式リファレンス https://docs.cloud.google.com/sdk/gcloud/reference を引く）')
        # 未投入の一覧はマッピング表の直後の 1 か所に集約し、ここからは参照だけにする（#1265 の Codex P2: 概要・探索手順・表で一覧が食い違う）
        _note = '分割投入中のため、未投入のカテゴリ' + _pending_ref() + 'は後続 PR で追加する。現時点で収録済みのカテゴリは下記のツリーとマッピング表のもの。'
        # 冒頭の最初の段落の直後に独立した段落として置く（後ろの文に付けると、先に読む箇条書きの収録範囲が収録済みと読める）。
        # 収録範囲と機械生成の層は完成形の内容で、未投入の機能は公式ドキュメントを引くと明記する（Codex が P1 で指摘するため）
        if True:
            # 機械生成ページを持たないスキル（本文に「機械生成ページ（gcloud・REST・IAM）は持たない」とある）では層に触れない
            _layer = '収録範囲' if '機械生成ページ（gcloud・REST・IAM）は持たない' in text else '収録範囲と機械生成の層'
            _note2 = '分割投入中: 以下の' + _layer + 'は完成形の内容。' + _note + '未投入の機能は、投入までは公式ドキュメント（https://docs.cloud.google.com/ ）を引く。'
            _i = sec.find('\n\n', 1)
            sec = sec[:_i] + '\n\n' + _note2 + sec[_i:] if _i >= 0 else sec.rstrip('\n') + '\n\n' + _note2 + '\n'
        text = text[:m.start(2)] + sec + text[m.end(2):]

# 7. `references/` を付けずに書いた未投入カテゴリのページパス（`<cat>/<page>.md`）にも注記する
if missing:
    text = re.sub(r'`([A-Za-z0-9_-]+)/([A-Za-z0-9_.-]+\.md)`(?!（後続 PR で投入）)', lambda x: x.group(0) + '（後続 PR で投入）' if x.group(1) in missing else x.group(0), text)

# 8. 同時に分割投入中で skills/ にまだ無い姉妹スキル（`gcp-*`、（予定）付きを除く）に注記する。本文の最初の出現と「- `name` —」の箇条書き
_sk_root = os.path.dirname(os.path.normpath(skill_dir))
_fm_end = text.find('\n---\n', 4) + 5
_body = text[_fm_end:]
_self = os.path.basename(os.path.normpath(skill_dir))
_note = '（分割投入中で未配布。それまでは公式ドキュメント https://docs.cloud.google.com/ を引く）'
for _n in sorted(set(re.findall(r'`(gcp-[a-z0-9-]+)`', _body))):
    if _n == _self or os.path.isdir(os.path.join(_sk_root, _n)):
        continue
    _pat = re.compile(r'`' + re.escape(_n) + r'`(?!（)')
    _body = re.sub(r'^(- )`' + re.escape(_n) + r'`(?!（)', lambda x: x.group(1) + '`' + _n + '`' + _note, _body, flags=re.M)
    _m = _pat.search(_body)
    if _m and _body[_m.end():_m.end() + len(_note)] != _note:
        _body = _body[:_m.end()] + _note + _body[_m.end():]
text = text[:_fm_end] + _body

# 9. gcloud のコマンド数の箇条書きは完成形の全グループ分。分割投入中は、現時点の収録数を gcloud/README.md の表示と揃えて併記する（#1265 の Codex P2）
_gr = os.path.join(skill_dir, 'references', 'gcloud', 'README.md')
_cl = re.compile(r'^(- `references/gcloud/` のコマンド数（リリーストラック合算)(）: )(.*)$', re.M)
if os.path.exists(_gr) and _cl.search(text):
    _rows = re.findall(r'^\| gcloud ([a-z0-9-]+) \| (?:(\d+) of )?(\d+) commands?\b', open(_gr, encoding='utf-8').read(), re.M)
    _all = re.findall(r'`([a-z0-9-]+)` \d+', _cl.search(text).group(3))
    if _rows and len(_rows) < len(_all):
        _have = '、'.join(f'`{g}` の {a or b} / {b} コマンド' if a else f'`{g}` の {b} コマンド' for g, a, b in _rows)
        text = _cl.sub(lambda x: x.group(1) + '、全グループ投入後の予定' + x.group(2) + x.group(3) + f'。現時点で収録済みは {_have}（`references/gcloud/README.md` の表示）で、ほかのグループは後続 PR で投入する', text, count=1)

# 10. 手書きカテゴリ数・ページ数の文は完成形の件数。分割投入中は全パート投入後の予定であることと現時点の収録数を併記する（#1375 の Codex P2）
_MACH = {'gcloud', 'rest', 'rest-schemas', 'iam', 'commands'}
_refd = os.path.join(skill_dir, 'references')
_hc = [d for d in (sorted(os.listdir(_refd)) if os.path.isdir(_refd) else []) if d not in _MACH and os.path.isdir(os.path.join(_refd, d))]
_hp = sum(1 for d in _hc for f in os.listdir(os.path.join(_refd, d)) if f.endswith('.md') and f != 'README.md')
_c1 = re.compile(r'^手書きの (\d+) カテゴリが合計 (\d+) ページ', re.M)
_m1 = _c1.search(text)
if _m1 and (int(_m1.group(1)), int(_m1.group(2))) != (len(_hc), _hp):
    text = _c1.sub(lambda x: x.group(0) + f'（全パート投入後の予定。本 PR の時点で収録済みは {len(_hc)} カテゴリ・{_hp} ページで、残りは後続 PR で投入）', text, count=1)
    text = re.sub(r'(他の )(\d+)( カテゴリは)', lambda x: x.group(1) + x.group(2) + ' カテゴリ（全パート投入後の予定。本 PR の時点では ' + str(len(_hc)) + ' カテゴリ）' + x.group(3)[len(' カテゴリ'):], text, count=1)

# 行の削除で空行が連続すると markdownlint の MD012 になるため 1 行に畳む（フェンス内の空行連続は SKILL.md に無い前提）
text = re.sub(r'\n{3,}', '\n\n', text)
open(out, 'w', encoding='utf-8').write(text)
print(f'partial SKILL.md: {len(missing)} categories pending' + (': ' + ', '.join(missing) if missing else '') + (f'; partial: {partial}' if partial else ''))
