#!/usr/bin/env python3
"""機械生成リファレンス: gcloud（verbatim help）・REST（Discovery）・IAM（roles/permissions）。
使い方: HELP=<help-text-dir> python3 -I gen_machine.py <skill> <skills_root> [--only gcloud,rest,iam] [--groups a,b] [--apis x,y] [--iam svc,svc] [--tag SUFFIX]
出力: <skills_root>/<skill>/references/{gcloud,rest,rest-schemas,iam}/...（README 含む）。SKILL.md は触らない。
--tag を付けると PR 分割用に出力ディレクトリ名のみ変えず、対象を絞る（--groups/--apis/--iam で絞る）。"""
import collections
import sys, os, re, json, glob, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from product_map import P, skill_for_api
from group_map import M

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
DATE = '2026-12-23'
# gcloud の help（`gcloud meta generate-help-docs`）を取得した日。スキルごとに環境変数 GCP_HELP_DATE で渡す（既定は従来どおり DATE）。
# Discovery / IAM の取得日（DATE）とは別（gcp-data-pipelines は help を 2026-11-28 に取り直した）
HELP_DATE = os.environ.get('GCP_HELP_DATE', DATE)
assert re.fullmatch(r'\d{4}-\d{2}-\d{2}', HELP_DATE), HELP_DATE
GCLOUD_VER = '596.0.1'
LIMIT = 1500  # 1 ページの目安行数
IAM_PAGE_BYTES = 60000  # IAM ロールページ 1 枚の上限バイト数（長い 1 行が多いため行数ではなくバイトで分割）

ap = argparse.ArgumentParser()
ap.add_argument('skill'); ap.add_argument('root')
ap.add_argument('--only', default='gcloud,rest,iam')
ap.add_argument('--groups'); ap.add_argument('--apis'); ap.add_argument('--iam')
a = ap.parse_args()
only = set(a.only.split(','))
HELP = os.environ['HELP']
OUT = os.path.join(a.root, a.skill, 'references')

def w(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    text = '\n'.join(l.rstrip() for l in text.split('\n'))
    text = re.sub(r'\n{3,}', '\n\n', text)
    open(path, 'w', encoding='utf-8').write(text.rstrip('\n') + '\n')

def _dot_before(cell_text, extra):
    """説明に後ろの文（In the REST JSON response ... / In the REST URL ...）を足すとき、説明が文末記号で終わっていなければ `.` を足す
    （Discovery の説明にはピリオドが無いものがあり、`results In the REST JSON response` と文が連結する）。"""
    if extra and extra.startswith(' In the ') and cell_text and cell_text.strip() != '—' and not re.search(r'[.!?:;)]$|[.!?]`$', cell_text.rstrip()):
        return cell_text.rstrip() + '.'
    return cell_text

def fence(body, lang='text'):
    n = 3
    while '`' * n in body: n += 1
    f = '`' * n
    return f'{f}{lang}\n{body.rstrip()}\n{f}'

def esc(s, raw=True):
    """散文の Markdown 記号を無害化（コードスパス内は触らない）。MD037/MD049/MD051 対策。"""
    out = []
    # URL の後ろに空白のあるリンク（[project](https://…#x )）は下のどの平文化にも一致せず、`\[project\](…)` がそのまま表示される。先に空白を除く
    s = re.sub(r'(\[(?:[^\[\]`]|`[^`]*`)*\]\((?:https?://|#|/)[^)\s]*)[ \t]+\)', r'\1)', s)
    # リンク文字列にコードスパスを含むリンク（[`gcloud x`](/sdk/...)）は下のコードスパス分割で [ と ]( が別パートに割れ、
    # 平文化されずにサイト相対パスが残る（スキルルート外リンクになる）。分割前に平文 + 絶対 URL へ畳む。
    s = re.sub(r'\[([^\[\]]*`[^\[\]]*)\]\(((?:https?://|/)[^)\s]*)\)',
               lambda m: f"{m.group(1)} ({'https://cloud.google.com' + m.group(2) if m.group(2).startswith('/') else m.group(2)})", s)
    # ラベルのコードスパンの中に角括弧があるリンク（[`DROP [ALL] ROW ACCESS POLICY`](https://…)）は上の規則に一致しないため、
    # コードスパンを 1 つのまとまりとして読んで畳む
    s = re.sub(r'\[((?:[^\[\]`]|`[^`]*`)*`[^`]*`(?:[^\[\]`]|`[^`]*`)*)\]\(((?:https?://|/)[^)\s]*)\)',
               lambda m: f"{m.group(1)} ({'https://cloud.google.com' + m.group(2) if m.group(2).startswith('/') else m.group(2)})", s)
    # ラベルにコードスパンを含むページ内アンカーリンク（[`x`](#Type.FIELDS.x)、[`x` field](#…)）も同じ理由で下の平文化に届かず、
    # `\[`x`\](#…)` がそのまま表示される。アンカーは公式リファレンスのページ用でこのページには無いため、ラベルだけにする
    s = re.sub(r'\[([^\[\]]*`[^\[\]]*)\]\(#[^)\s]*\)', r'\1', s)
    s = re.sub(r'\[((?:[^\[\]`]|`[^`]*`)*`[^`]*`(?:[^\[\]`]|`[^`]*`)*)\]\(#[^)\s]*\)', r'\1', s)
    # 「` (backtick)」と書かれた単独バッククォート（"quoted using ` (backtick)" 等）は文字そのものの説明で、コードスパスを開かない。
    # 前後が空白というだけでは判定しない（"Add ` DESC` after" のような先頭空白のコードスパスを壊すため）。
    # 先にリテラル化しておかないと、後続のコードスパスと誤って対になりセル全体の表示が崩れる
    s, lone = re.subn(r'(?<=\s)`(?= \(backtick\))', '\\\\`', s)
    # Discovery が <placeholder> を落とした跡の空の `` （"where `` is ..."、"\* `` can be ..."）は Markdown では 2 連のバッククォートとして
    # 後方の `` と対になり、間の文をコードスパスにしてしまう。`` ` `` / `` `x` `` / `` foo.`x&y` `` のような二重バッククォートの区切り（直後・直前が空白 + `、または空白を含まない 1 語を挟んで閉じる）は残す
    empty = 0
    def _empty(m):
        nonlocal empty
        if m.group(1): return m.group(1)
        empty += 1; return '\\`\\`'
    s = re.sub(r'(?<!`)(`` \S+ ``)(?!`)|(?<![`\\\S])(?<!` )``(?=[\s.,;)]|:(?!:)|$)(?! `)', _empty, s)
    lone += 2 * empty
    if (s.count('`') - lone) % 2:  # 閉じられていないコードスパスは表のセルを壊すため、最後の 1 個をリテラルにする
        k = s.rfind('`'); s = s[:k] + '\\`' + s[k + 1:]
    # Discovery の説明には "[Custom Method] (https://...)" のようにラベルと URL の間に空白のあるリンクがある。下の平文化と同じ扱いにする（角括弧をエスケープして残さない）
    s = re.sub(r'\[([^\[\]`]{1,120})\] \((https?://[^)\s]+)\)', r'[\1](\2)', s)
    for i, part in enumerate(re.split(r'(?<!\\)(`[^`]*`)', s)):
        if i % 2 == 0:
            # Markdown リンクは URL / アンカー先のものだけを平文化する（`[a-z]([a-z0-9-]...)` のような正規表現をリンクと誤認しない）
            part = re.sub(r'\[\s*([^\]`]*?)\s*\]\(((?:https?://|#|/)[^)\s]*)\)', lambda m: m.group(1) + (f' ({m.group(2)})' if m.group(2).startswith('http') else ''), part)
            part = re.sub(r'\[([^\]]*)\]\(#[^)]*\)', r'\1', part)
            # raw=True（Discovery 等の平文）は ASCII 記号の前のバックスラッシュを文字として残す（`\\!` `\\-` が消えないように）。`` ` `` と `|` は esc / cell が入れた
            # エスケープなので除く（`_` は下の規則が扱う）。raw=False（Markdown twin 由来で既にエスケープ済みの IAM の説明）は従来どおり `[` `]` の前だけ
            part = re.sub(r'\\(?=[!-/:-@\[-^{}~])' if raw else r'\\(?=[\[\]])', r'\\\\', part); part = part.replace('*', '\\*'); part = part.replace('[', '\\[').replace(']', '\\]')
            part = re.sub(r'(?<![\w\\])_(?=\S)|(?<=\S)_(?![\w])', r'\\_', part)
            # コードスパン直後の `_`（RST リンクの名残 "`Zone `_ on GCP"）は part の先頭に来て上の後読みが効かず、強調の開始と誤認される（MD037）
            if i: part = re.sub(r'^_', r'\\_', part)
        out.append(part)
    return re.sub(r'^(\s*)#', r'\1\\#', ''.join(out))

SHARED_PARAM_APIS = ('compute',)
SHARED_PARAM_NAMES = ('filter', 'orderBy')
SHARED_PARAM_HEAD = '### Shared query parameter descriptions'


def share_params(pages):
    """[(path, text)] の各名前について、全ページで最も多い 1 つの文の表の行を短い行にし、文は各ページの `## Options / Props` の直下に原文のまま 1 回置く。
    文の違う行は表に残す。"""
    common = {}
    for n in SHARED_PARAM_NAMES:
        rows = collections.Counter(l for _, t in pages for l in t.split('\n') if l.startswith(f'| `{n}` | query | string | no | '))
        if rows and rows.most_common(1)[0][1] > 1:
            common[n] = rows.most_common(1)[0][0]
    out = []
    for path, t in pages:
        L = t.split('\n')
        used = [n for n in SHARED_PARAM_NAMES if common.get(n) in L]
        if used:
            short = {common[n]: f'| `{n}` | query | string | no | See `{n}` under [Shared query parameter descriptions](#shared-query-parameter-descriptions). |' for n in used}
            L = [short.get(l, l) for l in L]
            at = L.index('## Options / Props') + 1
            L[at + 1:at + 1] = [SHARED_PARAM_HEAD, '', *[f'- `{n}`: ' + common[n].split(' | ', 4)[4][:-2] for n in used], '']
        out.append((path, '\n'.join(L)))
    return out


def ro_desc(p):
    """スキーマの表の説明欄。Discovery に説明が無く `readOnly: true` のフィールドは `Output only.` と書く（「—」だと要求に入れてよく見える）。"""
    d = one_line(p.get("description"), 300)
    return d or ('Output only.' if p.get('readOnly') else d)


RO_MARK = '\x07'  # 印を補った行の目印。ro_note が見てから、ページを書く前に取り除く


def ro_mark(p):
    return RO_MARK if p.get('readOnly') and not one_line(p.get("description"), 300) else ''


def ro_note(body, title):
    """`ro_desc` の印があるページに足す Notes の行。"""
    if RO_MARK not in body:
        return []
    pk, _tag, sha = DISC_PIN
    return ['- `Output only.` marks a field that has `readOnly: true` in the pinned Discovery documents linked on the `Generated from` line (they give no '
            'description for these fields). The Discovery API defines `readOnly` (`JsonSchema.readOnly` in discovery.v1.json, same commit, '
            f'https://github.com/googleapis/{pk}/blob/{sha}/googleapiclient/discovery_cache/documents/discovery.v1.json) as: "The value is read-only, generated '
            'by the service. The value cannot be modified by the client. If the value is included in a POST, PUT, or PATCH request, it is ignored by the '
            f'service." This is the general definition; how the {title} handles such a field in a request was not tested.']


def cell(s, raw=True):
    return esc(re.sub(r'\s+', ' ', (s or '—').replace('|', '\\|')).strip() or '—', raw)

def readme(dirpath, title, rows):
    L = [f'# {title}', '', '| Name | Description | Path |', '|---|---|---|']
    for n, d, p in rows: L.append(f'| {cell(n)} | {cell(d)} | [{p}](./{p}) |')
    w(os.path.join(dirpath, 'README.md'), '\n'.join(L))

# REST メソッド・スキーマのブロックで、Signature / Usage 部分と Options / Props の表を分ける区切り
OPTSEP = '\n\x1e\n'

def paginate(blocks, limit=LIMIT):
    """blocks: [(key, text)] を limit 行ごとに詰める。戻り: [[(key,text)...], ...]"""
    pages, cur, n = [], [], 0
    for k, t in blocks:
        c = t.count('\n') + 1
        if cur and n + c > limit: pages.append(cur); cur, n = [], 0
        cur.append((k, t)); n += c
    if cur: pages.append(cur)
    return pages

# alpha / beta のコマンドのうち、help の DESCRIPTION が (DEPRECATED) で始まるもの（full → 冒頭の段落）。add_runnable.py の minex() は
# この Notes 行（DEP_PREVIEW_HEAD）に挙がったコマンドに最小の例を作らない
DEP_PREVIEW = {}
DEP_PREVIEW_HEAD = ('- Deprecated alpha / beta commands (the ' + GCLOUD_VER + ' help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page '
                    'leaves out for alpha and beta commands; quoted verbatim): ')

def _md_lit(q):
    """help の原文を Markdown の本文に置くとき、記号（バッククォート・強調・角括弧）を文字として残す。"""
    for a in ('\\', '`', '*', '[', ']'):
        q = q.replace(a, '\\' + a)
    # `_` は語の内側（URL のアンカー `#assets_page`・`my_table`）ではエスケープしない（強調と誤認されるのは語の端の `_` だけ。#assets\\_page に戻る型の修正）
    return re.sub(r'(?<![\w\\])_(?=\S)|(?<=\S)_(?![\w])', r'\\_', q)

# path 変数の説明が「A or B」と小文字の or で 2 つの形（projects/{id} と projects/{id}/locations/{loc}）を挙げる API。別メソッドと URL テンプレートを共有する
# メソッドに、flatPath の実ルートを Notes に出す（#2372〜#2420 の再生成でレビューが足した行が消えた型。全 API に広げると他スキルで過剰になるため API を限る）
ROUTE_NOTE_APIS = ('clouderrorreporting.',)

# ---------------------------------------------------------------- ページ割りの固定（rest / rest-schemas）
# GCP_PIN_ROOT=<スキルの references ディレクトリ> を渡すと、既存ページの割り付け（どのメソッド・型がどのファイルにあるか）を読んで維持する。
# 規則: (1) 既存の項目は元のファイルから動かさない（増えた分でページが LIMIT を超えても分けない）。(2) 新しい項目は、並び順で直前か直後の
# 項目のページに入れる（LIMIT 内に収まる方。どちらも超えるなら直前）。末尾の追加ページは作らない: 索引は各ページを先頭と末尾の名前の範囲で
# 示すため、並び順から外れた追加ページの項目は名前から引けない（PR #3965 のレビュー）
# (3) 項目が無くなったページは作らない（残るファイル名は変えない）。未指定なら従来どおり paginate() で詰め直す。
PIN_ROOT = os.environ.get('GCP_PIN_ROOT')

def pin_read(kind, name):
    """戻り: (番号順のファイル名, {キー: ファイル名})。"""
    d = os.path.join(PIN_ROOT, kind, name)
    rx = re.compile(re.escape(name) + r'(?:-(\d+))?\.md')
    files = sorted((int(m.group(1) or 0), f) for f in (os.listdir(d) if os.path.isdir(d) else []) for m in [rx.fullmatch(f)] if m)
    at = {}
    for _, f in files:
        body = open(os.path.join(d, f), encoding='utf-8').read().split('\n## Options / Props\n')[0].split('\n## Notes\n')[0]
        for m in re.finditer(r'^### `([^`]+)`(?: \(([^()`]+)\))?$', body, re.M):
            at.setdefault(m.group(1) + (f' ({m.group(2)})' if m.group(2) else ''), f)
    return [f for _, f in files], at

def pin_pages(kind, name, blocks, keyf):
    """戻り: (ページの列, 同じ順のファイル名)。"""
    files, at = pin_read(kind, name) if PIN_ROOT else ([], {})
    if not files:
        pages = paginate(blocks)
        return pages, [f'{name}.md' if len(pages) == 1 else f'{name}-{i}.md' for i in range(1, len(pages) + 1)]
    keys = [keyf(k, x) for k, x in blocks]
    size = [x.count('\n') + 1 for _, x in blocks]
    where = [at.get(k) for k in keys]
    # 版違いの型は、優先版が替わるとキー（`名前` / `名前 (版)`）が替わる。同じ名前の未使用のキーがあれば引き継ぐ
    left = {k: f for k, f in at.items() if k not in set(keys)}
    for i, k in enumerate(keys):
        if where[i] is None:
            alt = [x for x in left if x.split(' ')[0] == k.split(' ')[0]]
            if len(alt) == 1: where[i] = left.pop(alt[0])
    total = {f: 0 for f in files}
    for i, f in enumerate(where):
        if f: total[f] += size[i]
    old = list(where)
    for i in range(len(blocks)):
        if old[i]: continue
        prev = next((where[j] for j in range(i - 1, -1, -1) if where[j]), None)
        nxt = next((old[j] for j in range(i + 1, len(blocks)) if old[j]), None)
        near = [c for c in (prev, nxt) if c]
        f = next((c for c in near if total[c] + size[i] <= LIMIT), near[0] if near else files[-1])
        where[i] = f; total[f] += size[i]
    order = [f for f in files if f in where]
    return [[b for b, w_ in zip(blocks, where) if w_ == f] for f in order], order

# ---------------------------------------------------------------- gcloud
def gen_gcloud():
    cmds = {l.strip() for l in open(f'{DATA}/cmds.txt') if l.strip()}
    groups = sorted(g for g, s in M.items() if s == a.skill)
    if a.groups: groups = [g for g in a.groups.split(',')]
    top = []
    # gcp-cli は横断コマンドを references/commands/ に置く（計画の決定。プロダクトスキルは references/gcloud/）
    gdir = 'commands' if a.skill == 'gcp-cli' else 'gcloud'
    if a.skill == 'gcp-cli' and not a.groups: groups = ['gcloud'] + groups
    for g in groups:
        # トラック別の (path tuple) → ファイル
        items = {}  # (track, parts) -> file
        if g == 'gcloud':
            # ルート `gcloud` の help は GLOBAL FLAGS の正本。全スキルの gcloud ページが「gcloud-wide flags は gcp-cli」と案内する先
            items[('ga', ('gcloud',))] = os.path.join(HELP, 'GROUP')
        elif g in ('alpha', 'beta'):
            # `gcloud alpha|beta` 配下の各コマンドは担当グループのページがトラック別に持つため、ここではトラックのルートだけを置く
            items[('ga', (g,))] = os.path.join(HELP, g, 'GROUP')
        for track, base in (('ga', os.path.join(HELP, g)), ('beta', os.path.join(HELP, 'beta', g)), ('alpha', os.path.join(HELP, 'alpha', g))):
            if g in ('gcloud', 'alpha', 'beta'): continue
            if os.path.isfile(base):
                # `gcloud init` のようにグループではなく単独コマンドのトップレベル（help がファイル 1 つ）
                full = 'gcloud ' + ('' if track == 'ga' else track + ' ') + g
                if full in cmds: items[(track, (g,))] = base
                continue
            if not os.path.isdir(base): continue
            for r, ds, fs in os.walk(base):
                for f in fs:
                    rel = os.path.relpath(os.path.join(r, f), HELP).split(os.sep)
                    if track != 'ga': rel = rel[1:]
                    full = 'gcloud ' + ('' if track == 'ga' else track + ' ') + ' '.join(rel if rel[-1] != 'GROUP' else rel[:-1])
                    if rel[-1] == 'GROUP':
                        # macOS の大文字小文字を区別しない FS では、`group` という名前のコマンド（gcloud scc findings group 等）の
                        # help がグループの help `GROUP` を上書きしている。NAME 行がそのコマンドなら、コマンドのページとして収録する
                        if full + ' group' in cmds and re.match(r'NAME\n +' + re.escape(full + ' group') + ' - ', open(os.path.join(r, f)).read()):
                            items[(track, tuple(rel[:-1]) + ('group',))] = os.path.join(r, f)
                            continue
                        # 配下のコマンドが全て hidden のグループ（例: gcloud alpha run services dev、alpha だけのトップレベル gcloud alpha beyondcorp）は
                        # コマンド一覧に葉として載るので、グループの help をそのコマンドのページとして収録する
                        if full in cmds and not any(c.startswith(full + ' ') for c in cmds) and (len(rel) > 2 or track != 'ga'):
                            items[(track, tuple(rel[:-1]))] = os.path.join(r, f)
                        continue
                    if full not in cmds: continue  # hidden を除外
                    items[(track, tuple(rel))] = os.path.join(r, f)
        if not items: continue
        # ページキー: 深さ 2（group + sub）。大きければ深さを増やす
        def key_of(parts, depth): return tuple(parts[:depth])
        def build(depth_map):
            pg = {}
            for (track, parts), fp in items.items():
                d = depth_map.get(parts[:2], 2)
                pg.setdefault(key_of(parts, min(d, len(parts) - 0 if len(parts) < d else d)) if len(parts) > 1 else (parts[0],), []).append((track, parts, fp))
            return pg
        depth = {}
        for _ in range(4):
            pg = build(depth)
            big = {k: v for k, v in pg.items() if sum(os.path.getsize(fp) for _, _, fp in v) / 38 > LIMIT * 1.6 and len(k) < 5 and any(len(p) > len(k) + 1 for _, p, _ in v)}
            if not big: break
            for k in big:
                for kk in {tuple(p[:len(k)]) for _, p, _ in big[k]}: pass
                depth[k[:2]] = max(depth.get(k[:2], 2), len(k) + 1)
        # build で depth_map は先頭 2 要素 → depth にしか対応しない簡易版。大きいグループは深さ 3 へ。
        pg = build(depth)
        outdir = os.path.join(OUT, gdir, g)
        rows = []
        for key in sorted(pg):
            ents = sorted(pg[key], key=lambda e: ({'ga': 0, 'beta': 1, 'alpha': 2}[e[0]], e[1]))
            blocks = []
            for track, parts, fp in ents:
                text = open(fp, encoding='utf-8', errors='replace').read()
                full = 'gcloud ' + ('' if track == 'ga' else track + ' ') + ' '.join(parts) if parts != ('gcloud',) else 'gcloud'
                if track == 'ga':
                    blocks.append((full, f'### {full}\n\n' + fence(text)))
                else:
                    # alpha / beta は DESCRIPTION の前で切るため、DESCRIPTION 冒頭の (DEPRECATED) がページに残らない。その段落を Notes に引用する
                    _dd = re.search(r'^DESCRIPTION\n +(?:\([A-Z]+\) )*\(DEPRECATED\) ', text, re.M)
                    if _dd:
                        # 冒頭の段落が移行先を述べないとき（"Run a workflow template."）は、deprecated を述べる次の段落も引用する（add_runnable.dep_note と同じ規則）
                        _par = text[_dd.end():].split('\n\n')
                        _q = ' '.join(_par[0].split())
                        if 'deprecat' not in _q.lower() and len(_par) > 1 and 'deprecat' in _par[1].lower():
                            _q += ' ' + ' '.join(_par[1].split())
                        DEP_PREVIEW[full] = _q
                    m = re.split(r'\n(?=DESCRIPTION\n|EXAMPLES\n|POSITIONAL ARGUMENTS\n|REQUIRED FLAGS\n|FLAGS\n|LIST COMMAND FLAGS\n|GCLOUD WIDE FLAGS\n)', text, 1)
                    blocks.append((full, f'### {full}\n\n' + fence(m[0])))
            name = '-'.join(key)
            title = 'gcloud ' + ' '.join(key) if key != ('gcloud',) else 'gcloud (global flags)'
            pages = paginate(blocks)
            for i, pb in enumerate(pages, 1):
                fn = f'{name}.md' if len(pages) == 1 else f'{name}-{i}.md'
                tracks = sorted({t for t, _, _ in ents})
                if not tracks:
                    # gcloud 本体のページ（key == ('gcloud',)）は ents が空のため、見出しから判定する（`Release tracks on this page: .` の空表記を出さない。#2184）
                    tracks = sorted({('alpha' if k.startswith('gcloud alpha') else 'beta' if k.startswith('gcloud beta') else 'ga') for k, _ in pb})
                # GA が無いページは出典 URL を実在するリリーストラック（beta 優先、なければ alpha）のパスに揃える
                tr = '' if 'ga' in tracks else ('beta/' if 'beta' in tracks else 'alpha/')
                src = 'https://docs.cloud.google.com/sdk/gcloud/reference/' + (tr + '/'.join(key) if key != ('gcloud',) else '')
                L = [f'---\nsource: {src}\n---\n', f'# {title}' + (f' (part {i}/{len(pages)})' if len(pages) > 1 else ''), '',
                     '## Signature / Usage', '',
                     'GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).', '']
                L += [t for _, t in pb for t in (t, '')]
                _dp = [k for k, _ in pb if k in DEP_PREVIEW]
                L += ['## Notes', '', f'- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI {GCLOUD_VER} (retrieved {HELP_DATE}). Release tracks on this page: {", ".join(tracks)}.',
                      *([DEP_PREVIEW_HEAD + '; '.join(f'`{k}`: "{_md_lit(DEP_PREVIEW[k])}"' for k in _dp) + '. Do not start new work with them; use the command that the quote names, where it names one.'] if _dp else []),
                      *([f'- {GCLOUD_LIFE[g]}.'] if g in GCLOUD_LIFE else []),
                      '- Examples are verbatim from `gcloud help`. Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.',
                      '- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.',
                      f'- Source: {src} (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)', '', '## Related', '', '- [README.md](./README.md)']
                w(os.path.join(outdir, fn), '\n'.join(L))
                first = pb[0][0].replace('gcloud ', '', 1); last = pb[-1][0]
                rows.append((title if len(pages) == 1 else f'{title} (part {i})', f'{len(pb)} commands ({", ".join(tracks)}); {first} … ' if len(pb) > 1 else first, fn))
        gt = f'gcloud {g}' if g != 'gcloud' else 'gcloud (root and global flags)'
        readme(outdir, gt, rows)
        # 配下がすべて hidden のグループの help（GROUP を葉として収録したもの）も items に入るため、この数はコマンドとグループ見出しの合計。
        # gcloud_readme_counts.py が README を「C commands and G command group(s)」に数え直す（#1266 r2 の Codex P2）
        top.append((gt, f'{len(items)} commands across release tracks', f'{g}/README.md'))
    if top: readme(os.path.join(OUT, gdir), 'gcloud command groups', top)

# ---------------------------------------------------------------- REST
def vkey(v):
    # stable (v1, v2...) 優先、次に beta、alpha
    # v1p7beta1 のような point リリースも解釈し、最後は文字列で比較して順序を決定的にする（同順位だと glob 順で出典が揺れる）
    m = re.match(r'v(\d+)(?:p(\d+))?(alpha|beta)?(\d*)', v)
    if not m: return (0, 0, 0, 0, v)
    stage = {None: 2, 'beta': 1, 'alpha': 0}[m.group(3)]
    return (stage, int(m.group(1)), int(m.group(2) or 0), int(m.group(4) or 0), v)

def walk(res, prefix, out):
    for n, m in res.get('methods', {}).items(): out.append((prefix + [n], m))
    for rn, r in res.get('resources', {}).items(): walk(r, prefix + [rn], out)

INTERNAL = '(internal link)'
AIP = 'https://google.aip.dev/'
# 置き換えた箇所（直前の英数字 20 字 + 置換後リンク）。Discovery に元からある公開版 AIP リンクと区別し、置換したページにだけ Notes を付けるため
AIP_REPLACED = set()

def _aip_sub(m):
    link = f'{AIP}{m.group(1)}{m.group(2) or ""}'
    AIP_REPLACED.add(re.sub(r'\s+', ' ', re.sub(r'[^A-Za-z0-9 ]', '', m.string[:m.start()]))[-20:].strip() + '\x00' + link)
    return link

# Google 社内の短縮リンク（#1293 r1 の Codex P0: `http://go/...`・`http://b/...`・`http://cs/...` が残っていた）。対象は全 API の
# Discovery で実際に現れるもの: スキーム付きの go / b / cs / google3 / cloud（`http://cloud/dataproc/docs/...`）と、スキーム無しの
# go/ / b/<数字> / cs/ / google3/ / yaqs/。`http://metadata/...`（Compute Engine のメタデータサーバー）は公開の挙動なので置き換えない
_INT_PATH = r'[\w./#%?&=;:~+-]*[\w/#=]'
_INT_SCHEME = re.compile(r'https?://(?:go|b|cs|google3|cloud)/' + _INT_PATH)
_INT_BARE = re.compile(r'(?<![\w/.:@-])(?:(?:go|cs|google3|yaqs)/[\w/][\w./#%?&=;:~+-]*[\w/#=]|b/\d+\b)')


# Google 社内のホスト名（#1303 r1 の Codex P0: スキーム無しの `sobi.corp.google.com/trajectory/` が残っていた）。全 API の Discovery で実際に
# 現れるのは `*.corp.google.com`（g3doc / sobi）と `*.googleplex.com`（liveplayer / screenshot）。`*.prod.google.com`・`*.borg.google.com`・
# `*.googlers.com`・`*.corp.goog` は現れないが、同じ社内用のドメインなので対象に含める。公開ホスト（`*.google.com` の他のサブドメイン、
# `googlesource.com` 等）は当たらない。スキームの有無を問わず、ホスト名と続くパス・クエリまでを置き換える（文末の `.` `,` は残す）
_INT_HOST = re.compile(r'(?:https?://)?(?<![\w.@-])(?:[a-z0-9-]+\.)*(?:corp\.google\.com|googleplex\.com|prod\.google\.com|borg\.google\.com|'
                       r'googlers\.com|corp\.goog)(?![\w.-]*[a-z0-9])(?:[/?#][\w./#%?&=;:~+-]*[\w/#=])?')


def internal_links(s):
    s = _INT_HOST.sub(INTERNAL, s)
    s = _INT_SCHEME.sub(INTERNAL, s)
    return _INT_BARE.sub(INTERNAL, s)


def first_sentence(s):
    """索引の Description 用に、説明の最初の 1 文（「. 」の後に大文字が続く位置まで）を返す。"""
    mo = re.search(r'(?<![A-Z]\.)(?<!e\.g)(?<!i\.e)\.\s+(?=[A-Z])', s or '')
    return s[:mo.start() + 1] if mo else (s or '')


def one_line(s, n=None):
    s = re.sub(r'`{3,}(?:\w+(?=\s))?', '', s or '')
    # Discovery の説明に残る Google 社内向け go/ 短縮リンクは導入先から辿れないため置き換える（Notes に明記）
    # 社内 AIP リンク（http://go/aip/N）は公開版 https://google.aip.dev/N に置き換える（page_notes で Notes に明記）
    s = re.sub(r'(?:https?://)?(?<![\w.-])go/aip/(\d+)(#[\w-]+)?', _aip_sub, s)
    s = internal_links(s)
    return re.sub(r'\s+', ' ', s).strip()

def _elem(p, inner=False):
    # 値型を持つマップ（`type: object` + `additionalProperties`）は `map<string, 値型>` と書く（`object` に丸めると値の型が表から消える）
    # 配列の要素・マップの値の `format`（int64 等）も残す（`array<string (int64)>`）。最上位の format は type_of が付ける
    t = p.get('$ref') or p.get('type', '')
    if t == 'object' and isinstance(p.get('additionalProperties'), dict) and p['additionalProperties']:
        return 'map<string, ' + _elem(p['additionalProperties'], True) + '>'
    if t == 'array': return 'array<' + _elem(p.get('items', {}), True) + '>'
    if inner and p.get('enum'): t += ' enum'
    if inner and p.get('format') and not p.get('$ref'): t += f' ({p["format"]})'
    return t

def type_of(p):
    t = _elem(p)
    if p.get('repeated'): t = f'repeated {t}'
    if p.get('enum'): t += ' enum'
    if p.get('format'): t += f' ({p["format"]})'
    return t

_DEP_RX = re.compile(r'(?i)^\W*\[?(?:pick one\]\s*)?deprecated\b|\[deprecated\]|\bthis (?:field|property) is deprecated|\bdeprecated:|\bfield is deprecated')
_DEP_HOW = re.compile(r'(?i)\b(?:use|instead|manage \w+ through|rather than|(?:and|or) (?:above|later|newer)|starting (?:in|with)|prefer|in favou?r of|replac\w*|supersed\w*|canonical|no effect|no longer|not be explicitly set|does not contain|avoid|set the `\w+` field on|migrate to|for more information|will be removed|unused|never populate|backward-compatibility|end of life|now available|should now provide|now tells you)\b')

# #1470 r1 の Codex P1: apigee `ApiDoc.graphql*` の "DEPRECATED: manage documentation through the `getDocumentation` and `updateDocumentation` methods" と
# `Deployment.pods` の "Runtime versions 1.3 and above report instance level status rather than pod status." も移行先・現状を述べる文として拾う
def _dep_how(x):
    """移行先・現状を述べる文か。「Use the following format: ...」のような書式の案内は移行先ではない（2026-12 の gcp-networking 再生成のレビュー:
    networkservices の `MulticastGroupConsumerActivation.multicastGroup`）。"""
    return bool(_DEP_HOW.search(re.sub(r'(?i)\buse (?:the )?(?:following |this )?format\b', '', x)))

def is_dep(p):
    return bool(p.get('deprecated')) or bool(_DEP_RX.search(p.get('description') or ''))

# 移行先を述べる文（"Use X instead" / "Deprecated: Use X" / "in favor of X" / "replaced by X" 等）。この文に出る名前だけを移行先とみなす
# （#1361 の Codex P0: dataproc `ClusterConfig.gkeClusterConfig` の "mutually exclusive with Compute Engine-based options, such as gce_cluster_config, ..."
# の名前を移行先として出し、Notes では "The Discovery document states no replacement." の直後に並べて自己矛盾していた）
_DEP_REPL = re.compile(r'(?i)\b(?:use|instead|in favou?r of|replac(?:e|ed|es|ing|ement)|supersed(?:e|ed|es|ing)|migrate to|switch to|prefer)\b')


def rest_names(p, props):
    """非推奨フィールドの説明が proto の snake_case で書いた移行先を、同じスキーマの REST JSON 名（camelCase）に対応付ける。
    名前は移行先を述べる文（_DEP_REPL）からだけ取る。そうした文が無ければ移行先は無い（Notes は "states no replacement"）。"""
    out = []
    _repl = ' '.join(x for x in re.split(r'(?<=[.!?])\s+', p.get('description') or '') if _DEP_REPL.search(x))
    for sn in dict.fromkeys(re.findall(r'\b[a-z][a-z0-9]*(?:_[a-z0-9]+)+\b', _repl)):
        cn = re.sub(r'_([a-z0-9])', lambda m: m.group(1).upper(), sn)
        if cn in props: out.append((sn, cn))
    return out

# 説明の一節 → (説明の snake_case 名, 移行先のメッセージ, REST JSON 名)。根拠は REST_ERRATA の Notes
# 移行先が版ごとに別名の型にあるもの（型名を固定できないので文で示す。#1244 の Codex P1）
DEP_TARGET_TXT = {'please switch to `layout_parsing_config`.': ' REST JSON field name of the replacement: `layoutParsingConfig` (`layout_parsing_config` in the description), a field of the enclosing `ParsingConfig` beside `ocrParsingConfig`, not a field of this message.',
                  # #1387 の Codex P1: recaptchaenterprise `AccountVerificationInfo.username` の移行先は `Assessment.event.userInfo.accountId`（Discovery の Assessment / Event / UserInfo で確認）
                  'Customers should now provide the `account_id` field in `event.user_info`.': ' REST JSON path of the replacement: `event.userInfo.accountId` of the enclosing `GoogleCloudRecaptchaenterpriseV1Assessment` (`account_id` field in `event.user_info` in the description), not a field of this message.'}
# 移行先が入れ子のフィールド: 説明の proto 名 → 完全な REST JSON パス（#1257 の Codex P1）
DEP_PATH = {'`annotator_selector.run_auto_labeling_annotator`': 'annotatorSelector.runAutoLabelingAnnotator',
            '`request.annotator_selector.run_auto_labeling_annotator`': 'request.annotatorSelector.runAutoLabelingAnnotator'}
DEP_TARGET = {'`transferred_bytes` has the canonical value': ('transferred_bytes', 'JobStatistics2', 'transferredBytes')}

def rest_name_note(p, props):
    # 説明が自分自身の名前を挙げている場合は移行先ではないので除く（#1254 の Codex P1）
    r = [x for x in rest_names(p, props) if props.get(x[1]) != p] if is_dep(p) else []
    t = [v for k, v in DEP_TARGET.items() if is_dep(p) and k in (p.get('description') or '')]
    dp = [(k, v) for k, v in DEP_PATH.items() if is_dep(p) and k in (p.get('description') or '')]
    if dp: r = []
    out = (' REST JSON field name of the replacement (a separate field with its own type; see its row): ' + ', '.join(f'`{cn}` (`{sn}` in the description)' for sn, cn in r) + '.') if r else ''
    # \x03名前\x03 はページ分割後に定義へのリンクに置き換える
    out += ''.join(f' REST JSON field name: `{cn}` of \x03{msg}\x03 (`{sn}` in the description; it is not a field of this message; see Notes).' for sn, msg, cn in t)
    out += ''.join(v for k, v in DEP_TARGET_TXT.items() if is_dep(p) and k in (p.get('description') or ''))
    out += ''.join(f' REST JSON path of the replacement: `{v}` ({k} in the description).' for k, v in dp)
    return out

def dep_mark(p, props={}):
    """スキーマ表のセル: 説明に非推奨と書かれていない `deprecated: true` のフィールドに印を付け、移行先の REST JSON 名を添える。"""
    return (' Deprecated (`deprecated: true` in the Discovery document; see Notes).' if p.get('deprecated') and not re.search(r'(?i)deprecat', p.get('description') or '') else '') + rest_name_note(p, props)

def inline_props(p):
    """フィールド内に定義されたインラインオブジェクトの properties と、子の名前の接頭辞（配列の要素は `[]`）。"""
    if p.get('properties'): return p['properties'], '.'
    it = p.get('items') or {}
    if it.get('properties'): return it['properties'], '[].'
    return None, ''

def walk_props(props, prefix=''):
    """(表示名, フィールド定義, 同じ階層の properties) を、インラインオブジェクトの子まで深さ優先で返す。"""
    for pn, p in props.items():
        yield prefix + pn, p, props
        cp, sep = inline_props(p)
        if cp: yield from walk_props(cp, prefix + pn + sep)

# スキーマ（メッセージ型）そのものの非推奨: 説明が "Deprecated" で始まるか、"This message/type ... is deprecated" と述べるもの（#1297 r2 の Codex P1:
# `GoogleCloudAiplatformV1beta1ApiAuth` の "Deprecated. Please use AuthConfig"）。"non-deprecated" や、別のものの非推奨を述べるだけの文は当たらない
_SCHEMA_DEP_RX = re.compile(r'(?i)(?:^\W*|(?<=[.!?] ))\[?deprecated(?=[.:,\]]|\s+(?:in favou?r|since|and)\b)|\bthis (?:message|type|object|schema|resource) is deprecated\b')


def dep_schema_notes(items, names=()):
    """ページ内の非推奨フィールド・非推奨のスキーマと、説明が述べる移行先・現状（原文の引用）を Notes に並べる。"""
    out = []
    for it in items:
        nm, props0 = it[0], it[1]; vl = f' ({it[2]})' if len(it) > 2 and it[2] else ''
        sd = one_line(it[3] if len(it) > 3 else '', 10000)
        if sd and _SCHEMA_DEP_RX.search(sd):
            how = [x for x in re.split(r'(?<=[.!?])\s+', sd) if _dep_how(x)]
            # 説明が proto のメッセージ名で書いた移行先（"Please use AuthConfig ... instead."）に、同じ版の REST の型名があれば添える
            pre = re.match(r'(.*?V\d+(?:alpha|beta)?\d*)[A-Z]', nm)
            rn = [f'{pre.group(1)}{x}' for x in dict.fromkeys(re.findall(r'\b[Uu]se\s+`?([A-Z][A-Za-z0-9]+)`?', ' '.join(how)))
                  if pre and f'{pre.group(1)}{x}' in names and f'{pre.group(1)}{x}' != nm]
            out.append(f'- Deprecated: `{nm}`{vl} (the schema; its Discovery description). '
                       + ('Replacement or status stated in the description: ' + ' '.join(f'"{esc(x)}"' for x in how) if how else 'The Discovery document states no replacement.')
                       + (' REST schema name: ' + ', '.join(f'`{x}`' for x in rn) + '.' if rn else ''))
        for pn, p, props in walk_props(props0):
            if not is_dep(p): continue
            d = one_line(p.get('description') or '', 10000)
            how = [x for x in re.split(r'(?<=[.!?])\s+', d) if _dep_how(x)]
            src = '`deprecated: true` in the Discovery document' + (' and its description' if _DEP_RX.search(d) else '') if p.get('deprecated') else 'its Discovery description'
            out.append(f'- Deprecated: `{nm}.{pn}`{vl} ({src}). ' + ('Replacement or status stated in the description: ' + ' '.join(f'"{esc(x)}"' for x in how) if how else 'The Discovery document states no replacement.') + rest_name_note(p, props))
    return out

# google.iam.v1 Policy の説明にある YAML 例。Discovery では改行とインデントが失われているため、proto コメントの原文を使う
# （google/iam/v1/policy.proto、googleapis commit 5ce0245。行頭の `// ` を除いてインデントを詰めた）
IAM_POLICY_YAML = "bindings:\n- members:\n  - user:mike@example.com\n  - group:admins@example.com\n  - domain:google.com\n  - serviceAccount:my-project-id@appspot.gserviceaccount.com\n  role: roles/resourcemanager.organizationAdmin\n- members:\n  - user:eve@example.com\n  role: roles/resourcemanager.organizationViewer\n  condition:\n    title: expirable access\n    description: Does not grant access after Sep 2020\n    expression: request.time < timestamp('2020-10-01T00:00:00.000Z')\netag: BwWWja0YfJA=\nversion: 3"
_IAM_EX = re.compile(r'\*\*JSON example:\*\* ``` (.*?) ``` \*\*YAML example:\*\* ``` (.*?) ``` ?', re.S)

def iam_examples(desc):
    """IAM Policy の説明から JSON / YAML の例を取り出す。(例を除いた説明, JSON 文字列, YAML 文字列) または None。"""
    m = _IAM_EX.search(re.sub(r'\s+', ' ', desc or ''))
    if not m: return None
    raw = m.group(1)
    try: obj = json.loads(raw)
    except ValueError: obj = json.loads(re.sub(r',\s*([}\]])', r'\1', raw))  # 末尾カンマは JSON として無効なので除く（Notes に記載）
    flat = lambda x: re.sub(r'\s+', ' ', x).strip()
    yml = IAM_POLICY_YAML if flat(IAM_POLICY_YAML) == flat(m.group(2)) else None
    rest = re.sub(r'\s+', ' ', desc).replace(m.group(0), 'The JSON and YAML examples of this description are shown below. ')
    # #1243 の Codex P0: 実在ドメインへの組織管理者ロールの付与を例示用ドメインに置き換える（Notes に記載）
    _dom = lambda x: x.replace('domain:google.com', 'domain:example.com') if x else x
    return rest, _dom(json.dumps(obj, indent=2)), _dom(yml)

_AUDIT_EX = 'Example Policy with multiple AuditConfigs: '

def _camel_keys(x):
    if isinstance(x, dict): return {re.sub(r'_([a-z0-9])', lambda m: m.group(1).upper(), k): _camel_keys(v) for k, v in x.items()}
    if isinstance(x, list): return [_camel_keys(v) for v in x]
    return x

def audit_examples(desc):
    """AuditConfig の説明に埋め込まれた Policy の例（proto のフィールド名）を取り出し、REST JSON 名のコードブロックにする。(例を除いた説明, JSON 文字列) または None。"""
    t = re.sub(r'\s+', ' ', desc or '')
    i = t.find(_AUDIT_EX)
    if i < 0: return None
    j = i + len(_AUDIT_EX)
    if not t.startswith('{', j): return None
    depth = 0
    for k in range(j, len(t)):
        depth += {'{': 1, '}': -1}.get(t[k], 0)
        if depth == 0: break
    obj = json.loads(t[j:k + 1])
    rest = t[:i] + 'The `Policy` example of this description is shown below with the REST JSON field names. ' + t[k + 1:].lstrip()
    return rest, json.dumps(_camel_keys(obj), indent=2)

def fm_source(urls):
    """frontmatter の source。複数の版の Discovery document から作ったページは、全版の URL を YAML のリストで記録する（差分更新で各版を追跡できるように）。"""
    urls = list(dict.fromkeys(urls))
    return f'source: {urls[0]}' if len(urls) == 1 else 'source:\n' + '\n'.join(f'  - {u}' for u in urls)

# 値の例の上書き: 説明が必須条件を述べる型は、説明の例の値を REST JSON（camelCase）のフィールド名で示す
EX_OVERRIDE = {
    'AuditConfig': ({'service': 'allServices', 'auditLogConfigs': [{'logType': 'DATA_READ', 'exemptedMembers': ['user:jose@example.com']}, {'logType': 'DATA_WRITE'}]},
                    'The values are taken from the example in the `AuditConfig` description ("An AuditConfig must have one or more AuditLogConfigs"), with the REST JSON (camelCase) field names. The proto (snake_case) names `audit_log_configs`, `log_type` and `exempted_members` are in the original Discovery description; both JSON examples on this page (this one and the `Policy` example under `AuditConfig`) use the REST JSON names.'),
}

BINDING_NOTE = ('- Generated from the field types (not in the official docs): the example `Binding` value shows only the JSON shape, with an empty `role`, an empty `members` array and an empty `condition` object. '
                'The Discovery `Policy.bindings` description says that each binding must contain at least one principal, so fill in `role` and `members` before you use the value in a policy.')

def ref_of(p):
    """フィールドの型が参照するスキーマ名（配列の要素・マップの値も辿る）。"""
    if p.get('$ref'): return p['$ref']
    if isinstance(p.get('items'), dict): return ref_of(p['items'])
    if isinstance(p.get('additionalProperties'), dict): return ref_of(p['additionalProperties'])
    return None

# proto の oneof（排他フィールド）。Discovery document は oneof を表さないため、gen_oneofs.py が googleapis の proto（commit 固定）から抽出した対応表を使う
_ONEOF_PATH = os.path.join(DATA, 'oneofs.json')
ONEOFS = json.load(open(_ONEOF_PATH, encoding='utf-8')) if os.path.exists(_ONEOF_PATH) else {'commit': '', 'apis': {}}
# gen_oneofs.py の対象外の API で、レビューで指摘された oneof を手で足す（proto と commit を明記。#1243 の Codex P1）
_GA56 = '56eddd2a45213efec86ad4a36246923b0b7a1a58'
ONEOF_EXTRA = {
    ('discoveryengine', 'GoogleMonitoringV3TypedValue'): [{'oneof': 'value', 'fields': ['boolValue', 'int64Value', 'doubleValue', 'stringValue', 'distributionValue'],
                                                          'proto': 'google/monitoring/v3/common.proto', 'commit': _GA56}],
    ('discoveryengine', 'GoogleTypeDateTime'): [{'oneof': 'time_offset', 'fields': ['utcOffset', 'timeZone'], 'proto': 'google/type/datetime.proto', 'commit': _GA56}],
    # 例が observedPayload と PASS を同時に示さないようにする（observedPayload の outcome は常に SKIPPED。#1254 の Codex P1）
    ('ces', 'EvaluationResultGoldenExpectationOutcome'): [{'oneof': 'result', 'fields': ['observedToolCall', 'observedToolResponse', 'observedAgentResponse', 'observedAgentTransfer', 'observedPayload'],
                                                          'proto': 'google/cloud/ces/v1beta/evaluation.proto', 'commit': '2ebce051518da5fb33003def9d21c3986b989fb4'}],
}

# 型名に埋め込まれた API 版（`V1beta` 等）が Discovery document の版と違う型に印を付ける（#1243 の Codex P1）
_TYPE_VER = re.compile(r'^GoogleCloud[A-Z][a-z0-9]*?(V\d+(?:alpha|beta)\d*)[A-Z]')
def ver_mark(nm, v):
    m = _TYPE_VER.match(nm)
    return f' (the Discovery document version; the type name carries `{m.group(1)}`, see Notes)' if m and m.group(1).lower() != v.lower() else ''

# `format: byte` の JSON 上の表現（#1254 の Codex P1）。Discovery と ProtoJSON でアルファベットの記述が異なるので両方を原文で示す
BYTE_NOTE = '- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.'

def schema_count(keys, total=False):
    """索引の件数。同じ型に版別の定義があるときは、定義の数と型の数を分けて示す（#1254 の Codex P2）。"""
    n = len(keys); t = len({k.split(' ')[0] for k in keys})
    if n == t:
        return f'{n} schema' if n == 1 else f'{n} schemas'
    return f'{n} schema definitions ({t} types' + (' in total' if total else '') + '; a type that differs by version has one definition per version)'

def oneofs_of(api, nm, vers):
    """スキーマ nm の oneof グループ（[{oneof, fields, proto}]）。共有する版のうち最初に対応表にある版のもの。"""
    found = [(v, ONEOFS['apis'].get(api, {}).get(v, {}).get(nm)) for v in vers]
    found = [(v, g) for v, g in found if g]
    if not found: return ONEOF_EXTRA.get((api, nm), [])
    v0, out = found[0][0], []
    for g in found[0][1]:
        # vers は同じフィールドを持つ版。公開 proto が古い版には無いメンバーは、確認できた版に範囲を限定して示す（#1254 の Codex P1）
        best = g
        for v, gg in found[1:]:
            for h in gg:
                if h['oneof'] == g['oneof'] and set(best['fields']) < set(h['fields']):
                    best = {**h, 'scope': (v, v0, list(g['fields']))}
        out.append(best)
    # 最初の版の proto に無い oneof も、同じフィールドを持つ別の版にあれば含める
    _seen = {g['oneof'] for g in out}
    for v, gg in found[1:]:
        for h in gg:
            if h['oneof'] not in _seen:
                _seen.add(h['oneof'])
                out.append({**h, 'scope': (v, v0, [])})
    # 同じフィールドを持つ版の proto にこの oneof が無いときは、確認できた版に範囲を限定する（#1255 の Codex P1）
    # 対応表に版そのものが無い API では、proto に無いと言えないので限定しない
    _miss = [v for v in vers if v in ONEOFS['apis'].get(api, {}) and not ONEOFS['apis'][api][v].get(nm)]
    if _miss:
        out = [g if g.get('scope') else {**g, 'scope': (v0, _miss[0], [])} for g in out]
    return out

def oneof_mark(pn, groups, desc=''):
    for g in groups:
        if pn in g['fields']:
            others = [f'`{x}`' for x in g['fields'] if x != pn]
            # 出力専用のフィールドは呼び出し側が設定しないので、レスポンスの仕様として書く
            _how = 'a response contains at most one' if (desc or '').lstrip().startswith('Output only') else 'set at most one'
            if g.get('scope'):
                _v, _v0, _conf = g['scope']
                _base = [f'`{x}`' for x in _conf if x != pn]
                _extra = [f'`{x}`' for x in g['fields'] if x != pn and x not in _conf]
                if pn in _conf and _base:
                    return f' Mutually exclusive with {", ".join(_base)} (proto `oneof {g["oneof"]}`; {_how}; see Notes). In `{_v}` also with {", ".join(_extra)}; not confirmed for `{_v0}`.'
                return f' In `{_v}`, mutually exclusive with {", ".join(others)} (proto `oneof {g["oneof"]}`; {_how}; not confirmed for `{_v0}`; see Notes).'
            return f' Mutually exclusive with {", ".join(others)} (proto `oneof {g["oneof"]}`; {_how}; see Notes).'
    return ''

def oneof_notes(api, items):
    """items: [(型名, 版の一覧)]。ページの Notes に oneof の出典を 1 行ずつ出す。"""
    out = []
    for nm, vers in items:
        for g in oneofs_of(api, nm, vers):
            _sc = g.get('scope'); _in = f'the `{_sc[0]}` proto' if _sc else 'the proto'; _msg = f'a `{_sc[0]}` message' if _sc else 'a message'; _lim = ''
            if _sc:
                _mis = ', '.join(f'`{x}`' for x in g['fields'] if x not in _sc[2])
                _lim = (f'For `{_sc[1]}`, the `{_sc[1]}` proto at this commit has only ' + ', '.join(f'`{x}`' for x in _sc[2]) + f' in this `oneof` and does not have {_mis}' if _sc[2]
                        else f'For `{_sc[1]}`, the `{_sc[1]}` proto at this commit does not have this `oneof` or {_mis}') + f', although the `{_sc[1]}` Discovery document lists them, so the constraint on them is not confirmed for `{_sc[1]}`. '
            out.append(f'- Mutually exclusive fields of `{nm}`: ' + ', '.join(f'`{x}`' for x in g['fields']) + f' are the members of `oneof {g["oneof"]}` in {_in} (`{g["proto"]}`, '
                       + f'https://github.com/{g.get("repo", "googleapis/googleapis")}/blob/{g.get("commit", ONEOFS["commit"])}/{g["proto"]}, commit `{g.get("commit", ONEOFS["commit"])[:7]}`), so {_msg} contains at most one of them (for output-only fields, the response contains at most one). '
                       + g.get('note', '') + _lim + 'The Discovery document has no notation for `oneof` and lists them as independent fields.')
    return out

# 説明が許容値を列挙する文字列（enum ではない）: 例は最初の値にする（空文字列だと説明の制約に反する）
_VV_RE = re.compile(r'(?i)valid values are "([^"]+)"')
# 日付・時刻は型から決める空文字列（AGENTS.md の例外 (1)）。「未来の時刻」の説明があっても未来の値は作らない
def ex_vv(p):
    return p.get('type') == 'string' and not p.get('enum') and _VV_RE.search(p.get('description') or '')
# 必須の文字列フィールド（format 無し・enum 無し）の例は空文字列でなく、フィールド名の大文字のプレースホルダーにする（#1244 の Codex P1）
_PH_RE = re.compile(r'[A-Z][A-Z0-9_]*')
def ex_req_ph(pn, p, v):
    if v == '' and p.get('type') == 'string' and not p.get('format') and not p.get('enum') and (p.get('required') or re.match(r'\s*Required\.', p.get('description') or '')):
        return re.sub(r'(?<=[a-z0-9])(?=[A-Z])', '_', pn).upper()
    return v

# 値の例に使わない列挙値と、代わりに選ぶ理由（例をそのまま送ると既存のデータを上書きする）
EX_ENUM_AVOID = {'WRITE_TRUNCATE': 'which overwrites an existing table'}
def ex_enum_default(p):
    """enum の先頭が `*_UNSPECIFIED` で、出典（その値の enumDescriptions かフィールドの説明）がその既定を EX_ENUM_AVOID の値と
    書いていれば (先頭の値, 既定の値)。ほかは None（`*_UNSPECIFIED` 一般は飛ばさない）。"""
    x = p['enum'][0]
    if not x.endswith('_UNSPECIFIED'): return None
    m = _ENUM_DEF_RE.search((p.get('enumDescriptions') or [''])[0] or '') or _ENUM_DEF_RE.search(p.get('description') or '')
    return (x, m.group(1)) if m and m.group(1) in EX_ENUM_AVOID and m.group(1) in p['enum'] else None
def ex_enum_why(pn, p):
    """EX_ENUM_AVOID のために先頭から値を飛ばしたとき、例の fence の直前の行に足す文。飛ばしていなければ空。
    避けられる値が無く、上書きになる値のまま出すときは、その旨を書く。"""
    if p.get('type') != 'string' or not p.get('enum'): return ''
    v, d = ex_value(p), ex_enum_default(p)
    if v in EX_ENUM_AVOID or (d and v == d[0]):
        w = f'`{v}`, {EX_ENUM_AVOID[v]}' if v in EX_ENUM_AVOID else f'`{v}`, which defaults to `{d[1]}`, {EX_ENUM_AVOID[d[1]]}'
        return f' `{pn}` takes {w}, because the enum has no value that avoids this.'
    skip = p['enum'][:p['enum'].index(v)]
    if not skip: return ''
    say = [f'`{x}`, {EX_ENUM_AVOID[x]}' if x in EX_ENUM_AVOID else f'`{x}`, which defaults to `{d[1]}`' + ('' if d[1] in skip else f', {EX_ENUM_AVOID[d[1]]}') for x in skip]
    return f' `{pn}` takes `{v}` rather than {", or ".join(say)}; check the default in the table before you omit the field.'

def ex_value(p, depth=0):
    """スキーマ表の型に適合する最小の値（空文字列・0・false・空の配列 / オブジェクト。enum は最初の値（上書きになる値は避ける）、日付・時刻は空文字列。AGENTS.md の gcp-* 例外 (1)）。"""
    t = p.get('type'); f = p.get('format')
    if p.get('$ref'): return {}
    if t == 'array': return []
    if t == 'object': return {}
    if t == 'boolean': return False
    # 説明が正の値だけを許す数値は 1（0 だと説明の制約に反する例になる）。「must be positive or zero」は 0 を許すので除く
    _pos = bool(re.search(r'(?i)only positive values|must be (?:a )?positive(?!(?:\s+(?:integer|number|value))?\s+or\s+(?:zero|0)\b)|must be greater than (?:0|zero)|positive (?:integer|number|value)s? (?:only|are allowed)', p.get('description') or ''))
    if t in ('integer', 'number'): return 1 if _pos else 0
    if t == 'any': return None
    if t == 'string':
        if p.get('enum'):
            # AGENTS.md の gcp-* 例外 (1): 値は型から決める（enum は先頭値）。UNSPECIFIED や非推奨の値というだけでは飛ばさない
            # 上書きになる値（EX_ENUM_AVOID）と、既定がその値になる先頭の `*_UNSPECIFIED` だけは避ける（安全性の訂正）。避けられる値が無ければ先頭値のまま（ex_enum_why が注記する）
            _d = ex_enum_default(p)
            return next((x for x in p['enum'] if x not in EX_ENUM_AVOID and not (_d and x == _d[0])), p['enum'][0])
        if _pos and f in ('int64', 'uint64'): return '1'
        if ex_vv(p): return ex_vv(p).group(1)
        return {'int64': '0', 'uint64': '0', 'google-duration': '0s'}.get(f, '')  # 日付・時刻（date / date-time / google-datetime）は空文字列（AGENTS.md の例外 (1): 空文字列・0・false・空の配列とオブジェクト）
    return None

def tcell(p):
    """型列のセル。`array<X>` の山括弧は HTML タグと解釈される（表示から消える、MD033）ため、コードスパンで囲む。"""
    t = type_of(p)
    return f'`{t}`' if '<' in t else cell(t)

def req_of(p, nested=False):
    """Required 列。path 変数と required: true は yes。説明の「Required if ...」は条件付きで、無条件の必須にしない。"""
    desc = p.get('description') or ''
    # path 変数は説明が Optional でも、掲載したルートには必須（省略形の URL は Discovery に無い）。Notes で個別に注記する
    if p.get('required') or p.get('location') == 'path': return 'yes'
    # 「Optional. ... The request fails if `update_mask` is missing or empty.」のように、任意と書きながら省略すると失敗すると述べるものは必須（#1466 r1 の Codex P2。Notes で出典の食い違いを書く）
    if re.search(r'\b[Tt]he request (?:fails|will fail) if `?\w+`? is (?:missing|not (?:set|specified|provided))\b', desc): return 'yes'
    if re.search(r'\bRequired (if|when|for|unless)\b', desc): return 'conditional'
    # 文中の「This is required if ...」「If ..., force flag must be set to true」も条件付きの必須
    # 「Optional. ... This field is required for PQC algorithms.」のように、任意と書いたうえで特定の場合だけ必須とするもの
    if re.match(r'\s*Optional\b', desc) and re.search(r'\b(?:is|are) required for\b', desc): return 'conditional'
    # 「Optional. ... When listing repositories via securesourcemanager.googleapis.com, this field is required.」のように、
    # 任意と書いたうえで特定の経路（エンドポイント等）でだけ必須とするもの
    if re.match(r'\s*Optional\b', desc) and re.search(r'\bWhen [^,]*, this field is required\b', desc): return 'conditional'
    if re.search(r'\b(?:is|are) required (?:if|when)\b', desc) or re.search(r'\bIf\b[^.]*\bmust be set\b', desc): return 'conditional'
    # `parent.child` 形式の query パラメータは任意の親メッセージ（または oneof の一方）の中でだけ必須
    if nested and re.search(r'(^|[.:] )Required\b', desc): return 'conditional'
    # 「Optional. ... Requests for policies with any conditional role bindings must specify version 3.」のように、特定の要求でだけ必須とするもの
    if re.search(r'\bRequests (?:for|with) [^.]*\bmust specify\b', desc): return 'conditional'
    # 「Operations updating conditional access policy binding in datasets must specify version 3.」「You must specify the location ... for the following scenarios」
    # 「This is required only if ...」のように、特定の操作・場合でだけ必須とするもの
    # 説明が「Deprecated: ... was required ... no longer used」のように廃止済みのものは除く。URL を含む文（`(https://...)`）があるため [^.] で文を区切らない
    if not re.match(r'\s*Deprecated\b', desc) and re.search(r'\bOperations [^.]*\bmust specify\b|\bYou must \[?specify the\b.{0,200}?\bfor the following scenarios\b|\b(?:is|are) required only (?:if|when)\b', desc): return 'conditional'
    # 「This must be provided for all formats except `selfsignedcert`」「... is required for all ... except ...」のように、除外のある条件付きの必須（#1460 r2 の Codex P1）
    if re.search(r'\b(?:must be (?:provided|specified|supplied|set)|(?:is|are) required)\b[^.;]*\bexcept\b', desc): return 'conditional'
    # 「Required. ...」で始まらない説明の「must be provided if / when / unless ...」も条件付きの必須
    if not re.match(r'\s*\(?Required\b', desc) and re.search(r'\bmust be (?:provided|specified|supplied) (?:if|when|unless)\b', desc): return 'conditional'
    if re.match(r'\s*Optional\b', desc): return 'no'
    # 「(Required) limit results to ...」形式（括弧付きで説明の先頭）も必須
    return 'yes' if re.search(r'(^|[.:] )\(?Required\b', desc) else 'no'

# `parent.child` 形式の query パラメータのうち、親メッセージ自体が必須のもの（原典 proto の field_behavior = REQUIRED で確認）。
# req_of() は親が任意の場合を想定して conditional にするため、ここに挙げたものだけ yes にし、例にも含め、根拠を Notes に出す
_MON_PROTO = 'https://github.com/googleapis/googleapis/blob/6f8ddc394a90ea2c6a355afd2e9d21f56622df14/google/monitoring/v3/metric_service.proto'
NESTED_REQ = {
    (r'^monitoring\.(?:projects|organizations|folders)\.timeSeries\.list$', 'interval.endTime'):
        'its parent `interval` is required in `ListTimeSeriesRequest` ("Required. The time interval for which results should be returned."; '
        f'`TimeInterval interval = 4 [(google.api.field_behavior) = REQUIRED];`, `google/monitoring/v3/metric_service.proto`, {_MON_PROTO}, commit `6f8ddc3`, retrieved 2026-11-18)',
}

def nested_req(mid, pn):
    return next((why for (rx, q), why in NESTED_REQ.items() if q == pn and re.match(rx, mid)), None)

def nested_req_notes(onpage, meths):
    out = []
    for (rx, pn), why in NESTED_REQ.items():
        ids = [mid for mid in onpage if re.match(rx, mid) and pn in (meths[mid]['m'].get('parameters') or {})]
        if ids:
            out.append(f'- `{pn}` in {", ".join(f"`{i}`" for i in ids)} is `yes`, not `conditional`: although it is a `parent.child` parameter, {why}.')
    return out

# 説明が Optional の path 変数のうち、メソッド説明が省略時の別ルートを明記しているもの: (method id, param) -> 省略時のルート
OPT_PATH_ALT = {
    ('cloudtasks.projects.locations.queues.tasks.buffer', 'taskId'): '`POST https://cloudtasks.googleapis.com/v2/projects/PROJECT_ID/locations/LOCATION_ID/queues/QUEUE_ID/tasks:buffer` (Cloud Tasks generates the ID)',
}

def opt_path_desc(mid, pn, p, d):
    """説明が「Optional.」で始まる path 変数の表のセル。掲載ルートでは必須なので先頭を「Required in the URL」に替え、原文は Notes で説明する（#1240 の Codex P2）。"""
    mo = re.match(r'\s*Optional\.\s*', d or '')
    if p.get('location') != 'path' or not mo or (mid, pn) in OPT_PATH_ALT: return d
    return 'Required in the URL (corrected from the Discovery document, which begins with "Optional."; see Notes). ' + d[mo.end():]

def opt_path_notes(onpage, meths):
    """説明が Optional で始まる path 変数。掲載ルートでは必須で、省略形の URL は Discovery に無いことを明記する。"""
    allh = [(mid, pn) for mid in onpage for pn, p in (meths[mid]['m'].get('parameters') or {}).items()
            if p.get('location') == 'path' and re.match(r'\s*Optional\b', p.get('description') or '')]
    alt = [f'- `{pn}` in `{mid}` is `conditional`: the route above takes it in the path to set the ID; to omit it, use {OPT_PATH_ALT[(mid, pn)]}, as the method description says.' for mid, pn in allh if (mid, pn) in OPT_PATH_ALT]
    hits = [f'`{pn}` in `{mid}`' for mid, pn in allh if (mid, pn) not in OPT_PATH_ALT]
    if not hits: return alt
    return alt + [f'- Path variables described as "Optional" in the Discovery document are still required by the route shown, so they are `yes` in the Required column: {", ".join(hits)}. Their "Optional" disagrees with the URL template, and the Discovery document defines no URL without that segment; their descriptions in the table are corrected to say that they are required. Where a sibling method covers an alternative parent (another resource\'s method listed separately), call that method\'s route instead.']

def outonly_cell(p, desc):
    """「Output only」で始まる path 変数の表のセル。URL で必須であることを先に書き、本文フィールド向けの「Output only.」は Notes（outonly_path_notes）に回す。"""
    if p.get('location') != 'path' or not re.match(r'\s*Output only\b', desc or ''):
        return desc
    return 'Required in the URL: names the resource that this method acts on. ' + re.sub(r'^\s*Output only\b[.:,]?\s*', '', desc)


def outonly_path_notes(onpage, meths):
    """説明が「Output only」で始まる path 変数（主に patch の `name`）。説明はリクエスト本文の同名フィールドのもので、URL では必須であることを明記する。"""
    hits = [f'`{pn}` in `{mid}`' for mid in onpage for pn, p in sorted((meths[mid]['m'].get('parameters') or {}).items())
            if p.get('location') == 'path' and re.match(r'\s*Output only\b', p.get('description') or '')]
    if not hits: return []
    return [f'- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: {", ".join(hits)}. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".']

_PF_ANY = re.compile(r'(?<![\w/{}.-])((?:projects|organizations|folders|billingAccounts|locations)/[^\s`"\']+)')
# apigee の「Use the following structure in your request: `organizations/...`」も書式の導入句として読む（#1460 r2 の Codex P1。全 Discovery で増えるのは apigee の 3 件）
_PF_FORM = re.compile(r'(?:\bform\b|\bformat\b|\bpattern\b|\bstructures?\b)[^`:]{0,20}:?\s*`?(?<![\w/{}.-])((?:projects|organizations|folders|billingAccounts|locations)/[^\s`"\']+)', re.I)

_PF_BT = re.compile(r'`((?:projects|organizations|folders|billingAccounts|locations)/[^`\s]+)`')
_PF_BT_APIS = {'apigateway', 'apigee', 'apihub', 'migrationcenter', 'rapidmigrationassessment', 'serviceconsumermanagement', 'servicecontrol',
               'servicemanagement', 'vmmigration', 'vmwareengine'}

def _pf_segs(s, pattern=False):
    if pattern:
        # 単独セグメントの `.*` は `/` を含む残り全体に一致するため `**`（0 個以上のセグメント）として扱う
        return ['**' if x == '.*' else x.replace('.*', '*') for x in s.strip('^$').replace('[^/]+', '*').split('/')]
    s = s.rstrip('.,;)`')
    # `{project_number/id}` のように 1 つの波括弧プレースホルダーが `/` を含む場合は 1 セグメントとして扱う
    s = re.sub(r'\{[^{}/]*(?:/[^{}/]*)+\}', '{x}', s)
    return ['*' if (x in ('*', '-') or x.startswith('{') or x.startswith('<') or (x.isupper() and len(x) > 1)) and '}' not in x[:-1] else x for x in s.split('/')]

def ex_placeholder(var):
    """例の URL の path / query 変数を大文字のプレースホルダーにする（flatPath の `{projectsId}` は PROJECT、`{+projectId}` は PROJECT_ID）。"""
    v = var
    if v.endswith('sId') and len(v) > 3:
        v = v[:-3]
        if v.endswith('ie'): v = v[:-2] + 'y'
        # -es の複数形（branches → BRANCH、addresses → ADDRESS）。caches のような -ache は除く
        elif re.search(r'(?:ch|sh|x|ss|zz)e$', v) and not v.endswith('ache'): v = v[:-1]
    v = re.sub(r'(?<=[a-z0-9])(?=[A-Z])', '_', v.replace('.', '_'))
    return v.upper()


def flat_form(m, pn):
    """`{+pn}` の path 変数が取るリソース名の書式を、メソッドの flatPath（実際のルート）から取り出す。取れなければ None。"""
    path, flat = m.get('path') or '', m.get('flatPath') or ''
    key = '{+' + pn + '}'
    if path.count(key) != 1 or not flat:
        return None
    pre, suf = path.split(key)
    if '{+' in pre or '{+' in suf:
        # 他の {+x} は、その path パターンの [^/]+ を flatPath の {xId} に読み替えて照合する（#1239 の Codex P1: A2A の tasks 系）
        params = m.get('parameters') or {}
        def _part(s):
            out = ''
            for tok in re.split(r'(\{\+\w+\})', s):
                mm = re.fullmatch(r'\{\+(\w+)\}', tok)
                if not mm:
                    out += re.escape(tok); continue
                pat = (params.get(mm.group(1)) or {}).get('pattern')
                if not pat: return None
                out += pat.lstrip('^').rstrip('$').replace('[^/]+', r'\{[^/{}]+\}')
            return out
        a, b = _part(pre), _part(suf)
        mm = re.fullmatch(a + '(.+?)' + b, flat) if a is not None and b is not None else None
        f = mm.group(1) if mm else ''
        return f if '{' in f and '{+' not in f else None
    if not flat.startswith(pre) or not flat.endswith(suf) or len(flat) <= len(pre) + len(suf):
        return None
    f = flat[len(pre):len(flat) - len(suf)]
    # `{+name}` が `v1/operations` のコレクション名そのもの（`{operationsId}` 等の変数を持たない）を取る route も書式として返す
    # （cloudshell `operations.list`: 他の注記が「the form above」と参照するのに書式の行が出なかった）
    if '{' not in f and re.fullmatch(r'[A-Za-z][A-Za-z0-9]*(?:/[A-Za-z][A-Za-z0-9]*)*', f):
        return f
    return f if '{' in f and '{+' not in f else None


def with_flat_form(m, pn, desc, meths=None, orig=None):
    """説明が汎用の命名ガイド（apis/design/resource_names）を案内するだけの path 変数と、同じ API の別メソッドと
    URL テンプレートが同じで flatPath だけが違うメソッドの path 変数に、flatPath から取った書式を書き足す。"""
    shared = any(o['m'] is not m and o['m'].get('httpMethod') == m.get('httpMethod') and o['m'].get('path') == m.get('path')
                 and o['m'].get('flatPath') != m.get('flatPath') for o in (meths or {}).values())
    f = flat_form(m, pn)
    if not f: return desc
    # flatPath が変数 1 つだけ（`v1/{v1Id}:getIamPolicy` の `{v1Id}`）のときは、リソース名の書式を示さない（コレクション名が無く、書き足しても情報にならない）
    if re.fullmatch(r'\{[^{}/]+\}', f): return desc
    # 説明が書式を示さない（または flatPath の一部のコレクションしか示さない）`{+pn}` の path 変数にも書式を足す。
    # 例: 「The project resource name」だけの parent に `projects/{project}` を代入すると `locations/{location}` が欠ける
    _cols = [c for c in f.split('/') if c and not c.startswith('{')]
    _named = all(f'{c}/' in (desc or '') for c in _cols)
    if 'apis/design/resource_names' not in (desc or '') and not shared and _named:
        return desc
    # 説明が、このメソッドの flatPath と同じコレクション列の書式（`locations/global/metricsScopes/{ID}/projects/{ID}` 等、末尾の句点を除く）を
    # そのまま示しているなら、書き足さず原文のままにする（切り詰めると `.../projects/{M}Authorization` のように文が壊れる）
    _fr = re.sub(r'\\\{[^/]*?\\\}', r'\\{[^/\\s}]+\\}', re.escape(f))
    if _named and re.search(r'(?<![\w/])' + _fr + r'(?=\.(?:\s|$))', desc or ''):
        return desc
    # URL テンプレートを共有する別メソッドがあるときは、このメソッドが受け付ける書式に限定し、説明が併記する別の書式はそのメソッドへ案内する
    # （`{+parent}` に別の書式を代入すると、別メソッドのルートに送られる）
    alts = [(o['m']['id'], flat_form(o['m'], pn)) for o in (meths or {}).values()
            if o['m'] is not m and o['m'].get('httpMethod') == m.get('httpMethod') and o['m'].get('path') == m.get('path') and o['m'].get('flatPath') != m.get('flatPath')]
    alts = [(i, af) for i, af in alts if af and af != f]
    # 案内先は、ロケーションの有無だけが違う同じリソースのルートに限る（`{+name}` を共有する別リソースのメソッドは無関係）
    _nl = lambda x: re.sub(r'/locations/\{[^}]+\}', '', x)
    alts = [(i, af) for i, af in alts if _nl(af) == _nl(f)]
    # 説明自体が複数のリソース名の書式を併記するもの（`projects/{project_id}` or `projects/{project_id}/locations/{location_id}` 等）に限る
    if shared and alts and len(re.findall(r'projects/\{', desc or '')) >= 2:
        # 説明が両ルートの書式を並べているため、書式を含む文を除き、このルートの書式だけを示す（原文の扱いは Notes の '*' 項目）
        keep = [t for t in re.split(r'(?<=\.)\s+|(?<=`)\s+(?=(?:Examples?:|In |For |See )\b)', desc) if 'projects/{' not in t and not re.search(r'\bfollowing forms?\b|\bin the form\b|\bin the format\b', t)]
        us = ' On this route (no location in the name), the location must be `US`.' if 'the location must be `US`' in desc and '/locations/' not in f else ''
        return (' '.join(keep) + ' ' if keep else '') + f'This route takes `{f}` (from its `flatPath`); for ' + '; for '.join(f'`{af}`, use `{i}`' for i, af in sorted(alts)) + '.' + us + \
            ' (Shortened from the Discovery description, which lists the forms of both routes; see Notes.)'
    # 説明の `Format:` が同じ API の別ルート（`collections/` の無い名前・`engines/` 配下等）の書式だけを示すときは、その書式を表から外し、
    # このメソッドの flatPath の書式を示す（表で先に出た書式を選ぶと別ルートに送られる。#1238 の Codex P1。原文は Notes の '*' 項目）
    # 変数 `{project_number/id}` の中の `/` は区切りではない（コレクション列の比較で変数を 1 つの要素として数える）
    _cs = lambda x: [c for i, c in enumerate(re.sub(r'\{[^}]*\}', '{}', x).split('/')) if i % 2 == 0]
    _rx = r'`((?:projects|organizations|folders|billingAccounts)/[^`\s]+)`'
    _other = lambda x: len(_cs(x)) >= 3 and _cs(x) != _cs(f) and _cs(x) != _cs(f)[:len(_cs(x))] and _cs(f) != _cs(x)[:len(_cs(f))]
    # `An example name would be: `projects/123/...`` の例の名前は書式ではない。外すと「An example name would be.」の断片が残る
    # （収録済み main の gcp-foundation serviceusage は原文のまま）。直前の 60 字に "example" があるバッククォート付きの名前は対象外にする
    _fs = [x for x in re.findall(_rx, desc or '') if not re.search(r'(?i)\bexample (?:resource )?names?\b[^`]{0,40}`' + re.escape(x) + '`', desc or '')]
    if _fs and all(_other(x) for x in _fs) and not any(re.search(re.escape(x) + r'/', desc) for x in _fs):
        cut = desc
        # 書式を外すときは導入句（`Format:` / `such as` / `of the form` 等）と書式の間の `or` / `,` も外し、
        # 文末の句点は残す（`such as If ...` や `Fully qualified name or.` を残さない。#1238 の Codex P1 / P2）
        for x in _fs:
            cut = cut.replace(f'`{x}`', '\x00')
        cut = re.sub(r'\x00(?:\s*(?:,\s*(?:or|and)\b|,|\bor\b|\band\b)\s*\x00)+', '\x00', cut)
        cut = re.sub(r'[,:]?\s*(?:\b(?:such as|for example|e\.g\.,?|of the form|in the form(?: of)?|in the format(?: of)?|(?:[Tt]he )?format is|Follows pattern|Acceptable formats?|Examples?|Formats?)\s*:?\s*)?\x00', '', cut)
        cut = re.sub(r'\s+([.,;])', r'\1', re.sub(r'\.{2,}', '.', cut))
        cut = _drop_stub(re.sub(r'\s{2,}', ' ', cut).rstrip())
        if cut and not cut.endswith('.'): cut += '.'
        if not re.findall(_rx, cut):
            return cut + f' Format for this method (from its `flatPath`): `{f}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.)'
    # 書式がバッククォートなし（`Format: projects/...` や `"projects/..."`）で、すべてこのルートと別のコレクション列のときも、
    # 表から外して flatPath の書式を示す（短い書式を `{+name}` に入れると別ルートに届く。#1252 の Codex P0。原文は Notes の '*' 項目）
    # 書式は単一引用符で囲まれることもある（`Format: 'projects/{project_id}/.../AutoMigrationConfig'`）。末尾の単独の区間（`/AutoMigrationConfig`）も
    # 書式に含め、引用符と導入句（`in the format:`）も一緒に外す（#2179 のレビュー: `in the format: ''.` / `Format: '/AutoMigrationConfig'.` の断片が残った）
    # 末尾の `/gatewaySecurityPolicies/*` のような `*` の区間も書式に含める（含めないと「... created./gatewaySecurityPolicies/\*.」の断片が残る。
    # 2026-12 の gcp-networking 再生成のレビュー）
    _plain_rx = r'(?<![\w/}])["\']?(projects/\{[^}\s"\']+\}(?:/[A-Za-z]+/(?:\{[^}\s"\']+\}|\*(?![\w*])))*(?:/[A-Za-z]+(?![/\w{}]))?)["\']?'
    _plain = re.findall(_plain_rx, re.sub(r'`[^`]*`', '', desc or ''))
    # 説明が projects/ 以外の書式（folders/ organizations/）も並べるときは、projects/ の書式だけを切ると「This may be, "folders/{folder}"」のように文が壊れる。
    # 切らずに原文を残し、別ルートの書式を「In the text, ... name other routes」で名指す（下の _oth の規則。#2372〜#2420 でレビューが直した形）
    _scoped = [x for x in re.findall(r'(?<![\w/])((?:projects|folders|organizations)/\{[^}\s"\']+\}(?:/[A-Za-z]+/\{[^}\s"\']+\})*(?:/[A-Za-z]+(?![/\w{}]))?)', re.sub(r'`[^`]*`', '', desc or ''))]
    _multi = len({x.split('/')[0] for x in _scoped}) >= 2
    if _plain and not _fs and not _multi and all(_cs(x) != _cs(f) for x in _plain) and not any(x + '/' in desc for x in _plain):
        cut = re.sub(r'[,:]?\s*(?:\b(?:in the format(?: of)?|Acceptable formats?|Examples?|Format|format is|such as|e\.g\.,?)\s*:?\s*)?' + _plain_rx, '', desc)
        cut = re.sub(r'\s+([.,;])', r'\1', re.sub(r'\.{2,}', '.', cut))
        cut = _drop_stub(re.sub(r'\s{2,}', ' ', cut).rstrip())
        if cut and not cut.endswith('.'): cut += '.'
        if not re.search(_plain_rx, cut):
            # 書式の違いが `locations` を `location` と書く誤記だけなら、別ルートとは言わない（2026-12 の gcp-networking 再生成のレビュー:
            # networksecurity の `gatewaySecurityPolicies.rules.create` / `rules.get`）
            if all(_cs(x.replace('/location/', '/locations/')) == _cs(f) for x in _plain):
                return cut + f' Format for this method (from its `flatPath`): `{f}`. (Shortened from the Discovery description, whose resource-name format writes `location` instead of `locations`; this page shows the format from the method\'s `flatPath`.)'
            return cut + f' Format for this method (from its `flatPath`): `{f}`. (Shortened from the Discovery description, which gives the resource-name format of another route; see Notes.)'
    # 説明が自ルートの書式と別ルートの書式を併記するときは、別ルートの書式を名指しし、同じ動詞で同じコレクション列の
    # flatPath を持つメソッドがあればその ID を添える（#1238 の Codex P1。原文は残し、Notes の '*' 項目で説明する）
    _verb = m['id'].rsplit('.', 1)[-1]
    _tail = '.'.join(m['id'].split('.')[-2:])
    # 前方一致の短い書式（`projects/{project}/locations/{location}` 等）も、同じリソース・動詞のメソッドがその書式の
    # ルートを持つときは別ルートとして扱う（`userEvents.write` の Location level。#1238 の Codex P1）
    _sib = lambda x: _cs(x) != _cs(f) and any(o['m'] is not m and '.'.join(o['m']['id'].split('.')[-2:]) == _tail and flat_form(o['m'], pn)
                                            and _cs(flat_form(o['m'], pn)) == _cs(x) for o in (meths or {}).values())
    _oth = list(dict.fromkeys(x for x in _fs if _other(x) or _sib(x)))
    if not _fs and _multi:
        _oth = list(dict.fromkeys(x for x in _scoped if _cs(x) != _cs(f)))
    if _oth:
        # 同じリソース・動詞（ID の末尾 2 区間）→ 同じ動詞 → 単数リソースの動詞（`get` と `getCmekConfig`、`patch` と
        # `updateCmekConfig`）の順に、コレクション列が一致するメソッドを探し、1 件に絞れたときだけ ID を添える
        _nv = lambda v: re.sub(r'^patch', 'update', v)
        _rel = lambda v: any(re.fullmatch(re.escape(a) + r'[A-Z]\w*', b) for a, b in ((_nv(_verb), _nv(v)), (_nv(v), _nv(_verb))))
        def _route(x):
            for ok in (lambda i: '.'.join(i.split('.')[-2:]) == _tail, lambda i: i.rsplit('.', 1)[-1] == _verb, lambda i: _rel(i.rsplit('.', 1)[-1])):
                hits = sorted({o['m']['id'] for o in (meths or {}).values() if o['m'] is not m and ok(o['m']['id'])
                               and flat_form(o['m'], pn) and _cs(flat_form(o['m'], pn)) == _cs(x)})
                if hits: return f' (route of `{hits[0]}`)' if len(hits) == 1 else ''
            return ''
        _named = ', '.join(f'`{x}`' + _route(x) for x in _oth) + (' name other routes' if len(_oth) > 1 else ' names another route')
        # 説明の書式がすべて別ルートのものなら、このメソッドの書式を欄の先頭に置き、原文は後ろに引用として回す
        # （冒頭の「Required. ... of the form <別ルート>」を先に読むと別ルートに送られる。#1240 の Codex P1）
        if _fs and set(_fs) <= set(_oth):
            _req = re.match(r'\s*Required\.\s*', desc)
            # 引用は Discovery の原文から取る（`outonly_cell` が Output only を「Required in the URL: ...」に書き換えた後の文を「Discovery description reads」に入れると、
            # 原文に無い文を引用符で囲むことになる）
            _q = orig if orig and orig != desc else desc
            _qr = re.match(r'\s*Required\.\s*', _q)
            _pfx = 'Required. ' if _req else ('Required in the URL: names the resource that this method acts on. ' if desc.startswith('Required in the URL: names the resource that this method acts on. ') else '')
            return _pfx + f'Format for this method (from its `flatPath`): `{f}`. The Discovery description reads "{_q[_qr.end():] if _qr else _q}"; ' + \
                'in it, ' + _named + ', not this method (see Notes).'
        return _endsent(desc) + f' Format for this method (from its `flatPath`): `{f}`. In the text, ' + _named + ', not this method (see Notes).'
    return _endsent(desc) + f' Format for this method (from its `flatPath`): `{f}`.'


def _drop_stub(cut):
    """書式を外した後に残る、目的語の無い文（「Must be.」「It matches pattern.」「Format:.」）を外す（2026-12 の gcp-networking 再生成のレビュー:
    networksecurity の addressGroups、networkservices の lbTcpExtensions）。"""
    cut = re.sub(r'\s+in the following format\s*:?\s*\.$', '.', cut)
    out = re.sub(r'(?:(?<=[.;])|^)\s*(?:It |This )?(?:[Mm]ust be|[Ss]hould be|[Mm]atches pattern|must match(?: the)? pattern|[Ff]ormat(?: is)?)(?: in the format(?: of)?| of the form)?\s*:?\s*\.(?=\s|$)', '', cut)
    return re.sub(r'\s{2,}', ' ', out).strip()


def _endsent(desc):
    """説明の末尾に句点が無ければ足す（`Format: projects/.../{outboundEndpoint}` の後に「Format for this method」の文が続くと、2 つの文が
    つながって読める。2026-12 の gcp-networking 再生成のレビューで 58 箇所を手で補った）。"""
    d = (desc or '').rstrip()
    return d if not d or d.endswith(('.', '!', '?')) else d + '.'


_SCOPE_RX = re.compile(r'\b(?:(?:in|under) (?:a|the)(?: given| specified)?(?: parent)? project(?: and location)?|for the admin project)\b')


def _scope_parent(m):
    """説明がプロジェクト / ロケーション全体を対象と読めるのに、`parent` の pattern がより狭い親（データ交換・リポジトリ、
    またはロケーション）を要求するメソッドについて、(範囲を述べる語句の一致, flatPath の書式) を返す。該当しなければ None。"""
    if 'parent' not in (m.get('parameters') or {}):
        return None
    desc = m.get('description') or ''
    pat = m['parameters']['parent'].get('pattern') or ''
    cols = [x for x in pat.strip('^$').split('/') if re.fullmatch(r'[A-Za-z]+', x)]
    if not cols or cols[-1] == 'projects':
        return None
    if cols[-1] == 'locations' and re.search(r'location|region', desc, re.I):
        return None
    mo = _SCOPE_RX.search(desc)
    if mo and re.match(r"\s*,\s*(?:location\b|folder\b|and\b)|\s+(?:and|or)\s|'s\b|\s+resource\b", desc[mo.end():]):
        return None
    f = flat_form(m, 'parent') if mo else None
    return (mo, f) if f else None


def _created_fix(m):
    """`Creates a new X in ...` の X が parent（pattern の最後のコレクション）そのもので、要求本文の型が X で始まる別の型（X + Rule 等）のとき、
    (X, 要求本文の型) を返す（2026-12 の gcp-networking 再生成のレビュー: `gatewaySecurityPolicies.rules.create` の説明は
    「Creates a new GatewaySecurityPolicy」だが、作るのは GatewaySecurityPolicyRule）。該当しなければ None。"""
    mo = re.match(r'\s*Creates? (?:a )?(?:new )?([A-Z][A-Za-z0-9]*)\b', m.get('description') or '')
    rq = (m.get('request') or {}).get('$ref') or ''
    pat = ((m.get('parameters') or {}).get('parent') or {}).get('pattern') or ''
    cols = [x for x in pat.strip('^$').split('/') if re.fullmatch(r'[A-Za-z]+', x)]
    if not mo or not rq or not cols:
        return None
    x = mo.group(1)
    last = cols[-1][0].upper() + cols[-1][1:]
    if rq != x and rq.startswith(x) and (last == x + 's' or last == x[:-1] + 'ies' or last == x + 'es'):
        return x, rq
    return None


def scope_corr(m):
    """_scope_parent に当たるメソッドの説明の範囲の語句を、pattern が受け付ける親に置き換えた概要を返す（原文は scope_notes で Notes に残す）。"""
    r = _scope_parent(m)
    if not r:
        return None
    mo, f = r
    desc = one_line(m.get('description'))
    _cf = _created_fix(m)
    if _cf:
        desc = re.sub(r'\b' + re.escape(_cf[0]) + r'\b', _cf[1], desc, count=1)
        mo = _SCOPE_RX.search(desc)
    rep_ = f'for the admin project, in the parent `{f}`' if mo.group(0) == 'for the admin project' else f'in the parent `{f}`'
    return esc(desc[:mo.start()]) + rep_ + esc(desc[mo.end():]) + ' (Corrected from the Discovery document; the original description is quoted in Notes.)'


def scope_notes(onpage, meths):
    out = []
    for mid in onpage:
        m = meths[mid]['m']
        if mid in METHOD_CORR or not _scope_parent(m):
            continue
        out.append(f'- Corrected from the Discovery document: the description of `{mid}` is "{one_line(m.get("description"))}", '
                   f'but the path pattern of `parent` is `{m["parameters"]["parent"]["pattern"]}`, so a call covers only that parent; '
                   'the summary of this method on this page names that parent'
                   + (f' and the resource it creates (`{_created_fix(m)[1]}`, the request type; the original text says {_created_fix(m)[0]}).' if _created_fix(m) else '.'))
    return out


def pathform_notes(onpage, meths, name=''):
    """path 変数の説明に書かれたリソース名の書式が、その変数の pattern（実際のルート）と合わない箇所を Notes で訂正する。
    説明は verbatim のまま残す。ワイルドカード（`*`・`{x}`・大文字のプレースホルダー）はどの固定セグメントとも一致とみなし、
    固定セグメントの綴り・大小文字・欠落/余分なセグメント・閉じ括弧だけの残骸（`settings}`）を誤りとして拾う。
    REST_ERRATA の文字列トリガーが既に当たる説明は二重に書かない。"""
    trig = [tg for api, tg, _ in REST_ERRATA if isinstance(tg, str) and api in (name, '*')]
    out = []
    for mid in onpage:
        for pn, pp in sorted((meths[mid]['m'].get('parameters') or {}).items()):
            if pp.get('location') != 'path' or not pp.get('pattern'):
                continue
            # `clusters/{cluster}/ backups/...` のように説明中の書式が `/` の後の空白で折れている場合はつなげて読む
            desc = re.sub(r'/\s+(?=[\w{<\[])', '/', pp.get('description') or '')
            if any(tg in desc for tg in trig):
                continue
            # 説明が複数の書式を挙げる（親が project / organization / folder のどれでもよい等）場合は、1 つでも pattern に合えば正しいとみなす
            forms = [mm.group(1) for mm in _PF_FORM.finditer(desc)]
            # 導入句の無いバッククォート付きの書式（`Use **one** of the following structures ...: * `...``、`For example: `...``、説明の末尾の `...`）も候補にする。
            # #1460 r2 の横断点検で入れた規則で、全 Discovery では 149 件増え（dlp・discoveryengine・run 等）未点検のため、点検済みの API に限る
            if name in _PF_BT_APIS:
                forms = list(dict.fromkeys(forms + _PF_BT.findall(desc)))
            b = _pf_segs(pp['pattern'], True)
            # `.../documents/[^/]+/.*` のような末尾 `/.*` のパターンは追加バインディング（`/**`）のことが多く、主バインディング（末尾 2 セグメントなし）の書式も正しいとみなす
            bp = b[:-2] if len(b) > 2 and b[-1] == '**' and b[-2] == '*' else None
            def ok(d):
                a = _pf_segs(d)
                if bp is not None and len(a) == len(bp) and all(x == '*' or y == '*' or x == y for x, y in zip(a, bp)):
                    return True
                if '**' in b:
                    k = b.index('**')
                    if len(a) < k or any(y == '**' for y in b[k + 1:]):
                        return False
                    a, bb = a[:k] + a[k:][len(a) - (len(b) - k - 1):] if len(b) - k - 1 else a[:k], b[:k] + b[k + 1:]
                    return len(a) == len(bb) and all(x == '*' or y == '*' or x == y for x, y in zip(a, bb)) and not any('}' in x and '{' not in x for x in a)
                return len(a) == len(b) and all(x == '*' or y == '*' or x == y for x, y in zip(a, b)) and not any('}' in x and '{' not in x for x in a)
            # 「format `A` or `B`」の B のように format の語の直後にない書式も候補に含め、どれか 1 つでも合えば正しいとみなす
            if forms and not any(ok(d) for d in forms + _PF_ANY.findall(desc)):
                d = forms[0].rstrip('.,;)')
                # 空白でつないだ書式は、説明の原文どおり（`/` の後の空白を含む形）で引用する
                mo = re.search(re.escape(d).replace('/', r'/\s*'), pp.get('description') or '')
                d = mo.group(0) if mo else d
                ds = list(dict.fromkeys(x.rstrip('.,;)') for x in forms)) if name in _PF_BT_APIS else [d]
                if len(ds) > 1:
                    d = ', '.join(f'`{x}`' for x in ds[:-1]) + f' and `{ds[-1]}`'
                    out.append(f'- Corrected from the Discovery document: the description of `{pn}` in `{mid}` gives the resource name formats {d}, '
                               f'but the path pattern of `{pn}` is `{pp["pattern"]}`; a value must match the pattern to reach the route.')
                    continue
                out.append(f'- Corrected from the Discovery document: the description of `{pn}` in `{mid}` gives the resource name format `{d}`, '
                           f'but the path pattern of `{pn}` is `{pp["pattern"]}`; a value must match the pattern to reach the route.')
    return out

def src_url(name, v):
    return f'https://{name}.googleapis.com/$discovery/rest?version={v}'

# (API 名, ページ本文に含まれるトリガー文字列, Notes の訂正文)。Discovery の説明は verbatim のまま残す。
_DR_UNK = ('there is no Device Run proto in googleapis (`google/` and `google/cloud/` at commit `5ce0245`, checked 2026-11-19) and no Device Run docs page states the expression, so the original is not known; do not use the rendered text as a validation pattern')
DC_DEP = ('the Data Catalog deprecations page lists Data Catalog with deprecated date "February 3, 2025" and shutdown date "June 1, 2026", and says "This deprecation applies to Data Catalog metadata search and cataloging features (such as custom entries, entry groups, and tag templates). The Policy Tag Manager service (taxonomies and policy tags), which is used for column-level access control and dynamic data masking in BigQuery, isn\'t deprecated and continues to be served under the `datacatalog.googleapis.com` API endpoint. The `datacatalog.googleapis.com` API must remain enabled for projects that use BigQuery policy tags."; for metadata search and cataloging it points to Knowledge Catalog (https://docs.cloud.google.com/dataplex/docs/transition-to-dataplex-catalog) (https://docs.cloud.google.com/data-catalog/docs/deprecations, retrieved 2026-11-19)')
DM_DEP = ('the Deployment Manager documentation says "Support for Google Cloud Deployment Manager was discontinued on April 1, 2026.", "After June 30, 2027, you won\'t be able to use the Deployment Manager service, and it will be turned down. All related APIs and functions will no longer be supported." and "As of June 30, 2026, new users are blocked from enabling Google Cloud Deployment Manager V2 API or creating their first deployment."; it recommends Infrastructure Manager (https://docs.cloud.google.com/deployment-manager/docs/deprecations, retrieved 2026-11-19)')
# googleapis の原典（proto）への固定リンクの接頭辞
_GA5CE = 'https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/'
# AI Platform Training & Prediction（ml.googleapis.com）の提供終了（#1279、add_runnable.py の _AIP_ABOUT と同じ一次情報の引用）
ML_DEP = ('the VPC Service Controls page of supported products (https://docs.cloud.google.com/vpc-service-controls/docs/supported-products, retrieved '
          '2026-11-27) says for AI Platform Prediction "This legacy version of AI Platform Prediction is deprecated and will no longer be available on '
          'Google Cloud after January 31, 2025. All models, associated metadata, and deployments will be deleted after January 31, 2025. Migrate your '
          'resources to Gemini Enterprise Agent Platform to get new machine learning features that are unavailable in AI Platform." and for AI Platform '
          'Training "This legacy version of AI Platform Training is deprecated and will no longer be available on Google Cloud after January 31, 2025. '
          'Migrate your resources to Gemini Enterprise Agent Platform Managed Training to get new machine learning features that are unavailable in AI '
          'Platform."')
# servicemanagement の returnPartialSuccess の Notes: 共通の文 → このメソッドの事実(`name` は使わないクエリ引数、パスは `v1/operations`)
SM_RPS_NOTE = (
    ('On those routes the example value does not match the method\'s `flatPath` (the form of `name` in the table), so it does not fit the route',
     'The path of this method (`v1/operations`) has no project or location and its `name` query parameter is marked "Not used.", so the example value does not fit it'),
    ('whether these routes support reading', 'whether this method supports reading'),
    ('description of the `operations.list` methods marked', 'description of `operations.list` marked'),
)

REST_ERRATA = [
    ('contactcenterinsights', 'contains the customer (corrected', 'Corrected from the Discovery document: `IngestConversationsRequest.ConversationConfig.customerChannel` repeats the `agentChannel` text "contains the agent" (also in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto). `Conversation.CallMetadata.customerChannel` is "The audio channel that contains the customer." (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto)'),
    ('contactcenterinsights', 'to read the feedback labels from', 'Source inconsistency: `BulkUploadFeedbackLabelsRequest.SheetsSource.spreadsheetUri` says "The Google Sheets document to write the feedback labels to.", the wording of the download destination, while its type says "Google Sheets document details to get the feedback label file from". The type is not in the public protos'),
    ('contactcenterinsights', 'its Discovery description repeats `questionBody`', 'Source inconsistency: `QaQuestionAnswerDimensionMetadata.answerValue` has the same description as `questionBody`, "The full body of the question." (also in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto). The message is described as "useful for showing the answer distribution", and what `answerValue` holds is not confirmed'),
    ('contactcenterinsights', 'deprecated; use `generator`, see Notes', 'Deprecated `summarizationModel` values: the Discovery `enumDescriptions` of `BASELINE_MODEL` and `BASELINE_MODEL_V2_0` say "This model is deprecated and will be removed in the future. We recommend using `generator` instead." `generator` is the field beside `summarizationModel` in this message; the official summarization guide (https://docs.cloud.google.com/gemini-enterprise-cx/insights/summarization) shows a request that sets it'),
    ('contactcenterinsights', 'Updates are denied and this configuration is disregarded', 'Added from the official analysis rules page (https://docs.cloud.google.com/gemini-enterprise-cx/insights/analysis-rule), not in the Discovery document: "CX Insights denies any updates to the old analysis configuration settings, and that configuration is disregarded in favor of the analysis rules." That page links to the `v1` `Settings` resource, so this page does not state it for the `V1alpha1` or `V1main` copies'),
    ('ces', 'completed from `OpenApiTool.tlsConfig`', 'Completed from the Discovery document: `OpenApiToolset.tlsConfig` stops at "Includes the custom server certificates" in the Discovery documents and the proto (`open_api_toolset.proto` at commit `2ebce05`). The ending is taken from `OpenApiTool.tlsConfig`, and `TlsConfig.caCerts` lists the custom CA certificates allowed for HTTPS verification.'),
    ('discoveryengine', '(the Discovery text links a Cloud Retail API guide; see Notes)',
     'Replaced links: the Discovery descriptions of these fields link Cloud Retail API guides (https://cloud.google.com/retail/docs/boosting#boost and https://cloud.google.com/retail/docs/filter-and-order), which describe the Retail API (Vertex AI Search for commerce); this page points to the Agent Search guides of this skill instead. Check the boost, order and filter syntax there before you build a request'),
    ('discoveryengine', '(corrected from the Discovery document, which says denylist entries',
     'Corrected from the Discovery document: the `suggestions` field of `ImportCompletionSuggestionsRequest.InlineSource` reads "A list of all denylist entries to import.", the text of `ImportSuggestionDenyListEntriesRequest.InlineSource.entries`; its items are `CompletionSuggestion`, so this page writes completion suggestions (deny list entries are imported with `ImportSuggestionDenyListEntriesRequest`)'),
    ('discoveryengine', '(corrected from the `FirestoreSource` schema of the Discovery document, which says Cloud SQL',
     'Corrected from the Discovery document: the `projectId` field of the `FirestoreSource` schemas (v1, v1alpha and v1beta) reads "The project ID that the Cloud SQL source is in", the text of `CloudSqlSource.projectId`; this page writes "the Firestore source", the source that `FirestoreSource` describes'),
    ('*', '(the Discovery document version; the type name carries `',
     'Type names and versions: the `Version` line of a type names the Discovery document it was taken from. A type name carries the API version the type belongs to (for example `V1`, `V1alpha` or `V1beta`), and a Discovery document can also define types of other versions, so a `v1` document can contain a type whose name carries `V1beta`. '
     'A method uses the exact type name its request or response names in the REST reference; search this category\'s pages for that exact type name (README.md lists only the first and last type of each page), if it is not there, search the `schemas` of the pinned Discovery document that the referencing type came from (its `Version` line and the `Generated from` line) for the full `$ref` name, and do not assume that a type of another version applies to the method'),
    ('discoveryengine', '(rewritten from the Discovery document, which describes `content` as the name to be displayed',
     'Rewritten from the Discovery document: the `content` field of `GoogleCloudNotebooklmV1alphaUserContentTextContent` reads "The name to be displayed for the source.", which repeats its sibling `sourceName` ("The display name of the text source."), '
     'while the type itself and the parent field `textContent` are "The text content uploaded as source."; this page describes `content` as the text of the source, an inference from those descriptions that the Discovery document does not state'),
    # #1243 の Codex P0: IAM Policy 例の domain:google.com
    ('*', 'member is written as `domain:example.com` (see Notes)',
     'Adapted from the Discovery document: the JSON and YAML examples of the `Policy` description grant `roles/resourcemanager.organizationAdmin` to `domain:google.com`, a real domain; this page writes that member as `domain:example.com`, a domain reserved for examples (RFC 2606). '
     'The examples show the policy format only: do not apply them as they are, and grant each principal only the narrowest role it needs on the target resource'),
    # #1243 の Codex P1: is_nan の戻り値が Discovery とランキングガイドで逆
    # #1243 の Codex P1: 非推奨の enum 値（enum_of() が印を付ける）
    ('*', re.compile(r'` \(deprecated[;,] '),
     'Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); '
     'where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests'),
    ('discoveryengine', 'the value it returns for a NaN signal is unconfirmed, because the Discovery text and the custom ranking guide',
     'Source inconsistency: the `rankingExpression` descriptions say "`is_nan(signal)` -- returns 0 if signal is NaN, 1 otherwise.", while the custom ranking guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/custom-ranking, see `custom-ranking.md`) says "`is_nan(expression)`: When the expression evaluates to being NaN, such as when a signal is missing for a document, `1` is returned. Otherwise, `0` is returned."; '
     'the two are opposite, and neither text says which is current, so check the return value with the API version you use before a formula relies on it (for example the `0.3 * is_nan(keyword_similarity_score)` term of the second formula example)'),
    # #1243 の Codex P1 / P2: UserEvent.feedback の add-feedback と eventType の許容値、trainDataPath の列順と \t
    ('discoveryengine', 'This field is optional except for the `add-feedback` event types (',
     'Source inconsistency: the `feedback` field of the `UserEvent` schemas is described as "optional except for the `add-feedback` event types", but the `eventType` description of the same schemas, which lists the allowed values, does not include `add-feedback`; '
     'the source proto has the same two comments (google/cloud/discoveryengine/v1beta/user_event.proto, googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/user_event.proto). Neither says whether `add-feedback` is accepted, so check it against the current user event documentation before you send or validate it'),
    ('discoveryengine', 'it should have the query-id corpus-id score as tsv file header',
     'Source inconsistency: the `trainDataPath` description first lists the columns as "the doc_id and query_id and score", then gives the header and the example in the order query ID, corpus ID, score (`query-id\\tcorpus-id\\tscore`, `query1\\tdoc1\\t1`); '
     'the source proto has the same text (google/cloud/discoveryengine/v1beta/search_tuning_service.proto, googleapis commit 56eddd2). In the example, `\\t` stands for the tab character that separates the columns of a TSV file, not the two characters `\\` and `t`'),
    ('discoveryengine', '(corrected from the `Control` schema of the Discovery document',
     'Corrected from the Discovery document: the `name` field of the `Control` schemas (v1, v1beta and v1alpha) reads "Immutable. Fully qualified name `projects/*/locations/global/dataStore/*/controls/*`"; '
     'the `controls` routes of the same documents are `projects/{projectsId}/locations/{locationsId}/dataStores/{dataStoresId}/controls/{controlsId}`, `.../collections/{collectionsId}/dataStores/{dataStoresId}/controls/{controlsId}` and `.../collections/{collectionsId}/engines/{enginesId}/controls/{controlsId}` (their `flatPath`), '
     'with the plural `dataStores`, so the table writes `dataStores` and lists the other two forms; the schema names `locations/global` while the routes have a variable location (`locations/{locationsId}`), which shows the URL syntax only, not which locations the service accepts, so the table keeps `global` and states the difference'),
    ('discoveryengine', '(corrected from the `Conversation` schema of the Discovery document',
     'Corrected from the Discovery document: the `name` field of the `Conversation` schemas (v1, v1beta and v1alpha) gives the first format as `projects/{project}/locations/global/collections/{collection}/dataStore/*/conversations/*`; '
     'the route `discoveryengine.projects.locations.collections.dataStores.conversations.patch` takes `.../collections/{collection}/dataStores/*/conversations/*` (its path pattern is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/dataStores/[^/]+/conversations/[^/]+$`), '
     'so the table writes the plural `dataStores`; the same schema writes `locations/global` in both collection formats, while that pattern and the `flatPath` of `discoveryengine.projects.locations.collections.engines.conversations.patch` (`projects/{projectsId}/locations/{locationsId}/collections/{collectionsId}/engines/{enginesId}/conversations/{conversationsId}`) take any location, which shows the URL syntax only, not which locations the service accepts, so the table keeps `global` and states the difference; conversations are also named without `collections/` (`projects/{project}/locations/{location}/dataStores/*/conversations/*`, the `flatPath` of `discoveryengine.projects.locations.dataStores.conversations.patch`)'),
    ('*', 'Adapted (not in the official docs): `role` is `',
     'Adapted (not in the official docs): the example `Binding` value is not generated with an empty `role` and `members` (the Discovery `Policy.bindings` description says that each binding must contain at least one principal); '
     'it uses the `viewer` role of this service from the IAM roles reference (https://docs.cloud.google.com/iam/docs/roles-permissions, see `references/iam/`), or the basic Viewer role when the service has none, and one placeholder principal'),
    ('bigquerydatatransfer', 'The returned list of transfer runs of the transfer config (`transferRuns`',
     'Corrected from the Discovery document: the `ListTransferRunsResponse` description reads "The returned list of pipelines in the project.", the text of `ListTransferConfigsResponse`; the same text is in the proto. '
     'The message holds `transferRuns` (`array<TransferRun>`) and is the response of `transferConfigs.runs.list`, which lists the runs of one transfer config '
     '(`google/cloud/bigquery/datatransfer/v1/datatransfer.proto`, ' + _GA5CE + 'google/cloud/bigquery/datatransfer/v1/datatransfer.proto, commit `5ce0245`, retrieved 2026-11-21)'),
    ('bigqueryconnection', 'with the required `updateMask` query parameter set to `configuration.parameters.parameter_id`',
     'Adapted from the Discovery document: the `parameters` description of `ConnectorConfiguration` says "To update a single parameter value, call ConnectionService.UpdateConnection with `update_mask` set to `configuration.parameters.parameter_id`."; '
     '`ConnectionService.UpdateConnection` is the RPC name and `update_mask` the proto field name. In REST, the method is `bigqueryconnection.projects.locations.connections.patch` (PATCH `v1/{+name}`, see `references/rest/bigqueryconnection/`), whose required query parameter is `updateMask`. '
     'The field-mask value `configuration.parameters.parameter_id` and the backtick-escaping example are kept as in the Discovery text (`parameter_id` stands for the map key)'),
    ('bigqueryconnection', 'which name the `parameters` map of `ConnectorConfiguration`, are left out',
     'Shortened from the Discovery document: the `parameters` description of `ConnectorConfigurationAuthentication` repeats the text of `ConnectorConfiguration.parameters`, including '
     '"To update a single parameter value, call ConnectionService.UpdateConnection with `update_mask` set to `configuration.parameters.parameter_id`." and the backtick-escaping example `` configuration.parameters.`parameter id` ``. '
     'That path names the `parameters` map directly under `configuration` (`ConnectorConfiguration.parameters`), not the map under `configuration.authentication`. '
     'Neither the Discovery document nor the googleapis protos (`google/cloud/bigquery/connection/v1/connection.proto` at commit `5ce0245` has no `ConnectorConfiguration` message) state whether a single key of the authentication map can be updated with an update mask, '
     'so the table gives only the field description; the instructions are kept on `ConnectorConfiguration.parameters`'),
    ('bigquery', 'A sentence about `flattenResults`, which is not a field of `QueryRequest`, is left out',
     'Shortened from the Discovery document: the `useLegacySql` description of `QueryRequest` (`jobs.query`) ends with "When useLegacySql is set to false, the value of flattenResults is ignored; query will be run as if flattenResults is false.", the text of `JobConfigurationQuery.useLegacySql`. '
     '`QueryRequest` has no `flattenResults` field in the Discovery document or the proto; `flattenResults` is a field of `JobConfigurationQuery`, the query configuration of `jobs.insert` ("If true and query uses legacy SQL dialect, flattens all nested and repeated fields in the query results. ... For GoogleSQL queries, this flag is ignored and results are never flattened."). '
     'With `jobs.query`, `useLegacySql` selects the SQL dialect only: legacy SQL when true (the default), GoogleSQL when false'),
    ('bigquery', 'the documented restriction of the REST resource; to create a policy whose filter uses a subquery',
     'Scope of the `filterPredicate` restriction (`RowAccessPolicy`): the description, also in the REST reference (https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/rowAccessPolicies, retrieved 2026-11-21), says that references to other tables, routines and temporary functions are not supported. '
     'The row-level security guide (https://docs.cloud.google.com/bigquery/docs/managing-row-level-security, retrieved 2026-11-21; see `references/row-column-security-masking/managing-row-level-security.md`) creates policies whose `FILTER USING` expression has a subquery on a lookup table with the GoogleSQL DDL statement `CREATE ROW ACCESS POLICY`, '
     'and lists `bigquery.tables.getData` "on the target table and any referenced tables in granted subquery row-level access policies" as a required permission. '
     'With the REST methods (`bigquery.rowAccessPolicies.insert` and `update`), follow the documented restriction and send a predicate that references no other table; '
     'to create a policy that filters with a subquery on a lookup table, run the DDL statement as a GoogleSQL query job (`bigquery.jobs.query` or `jobs.insert`; set `useLegacySql` to `false`, because it defaults to `true` for these methods). '
     'Adapted from that guide, with the lookup table qualified by project and dataset because the request sets no `defaultDataset` (the guide writes `FROM lookup_table`): '
     '`CREATE OR REPLACE ROW ACCESS POLICY apac_filter ON project.dataset.my_table GRANT TO (\'domain:example.com\') FILTER USING (region IN (SELECT region FROM project.dataset.lookup_table WHERE email = SESSION_USER()));`'),
    ('bigquery', 'REST JSON field name: `transferredBytes` of',
     'Replacement of `LoadQueryStatistics.bytesTransferred`: the description names `transferred_bytes`, which is not a field of `LoadQueryStatistics`. In the proto, `transferred_bytes` ("Total bytes transferred for BigQuery Omni queries from the remote cloud back to Google Cloud") is a field of `JobStatistics2`, '
     'the message that also holds `load_query_statistics` (`google/cloud/bigquery/v2/job_stats.proto`, ' + _GA5CE + 'google/cloud/bigquery/v2/job_stats.proto, commit `5ce0245`, retrieved 2026-11-21), so in REST JSON it is `statistics.query.transferredBytes` next to `statistics.query.loadQueryStatistics`; '
     'the proto has no `bytes_transferred` field in `LoadQueryStatistics`'),
    ('*', 'with the proto field names `audit_configs`, `audit_log_configs`, `log_type` and `exempted_members` written as',
     'Adapted from the Discovery document: the `AuditConfig` description embeds an "Example Policy with multiple AuditConfigs" in one line with the proto field names (`audit_configs`, `audit_log_configs`, `log_type`, `exempted_members`); '
     'this page shows it as a JSON block of a `Policy` with the REST JSON (camelCase) field names; the values are unchanged'),
    ('*', 'quoted as a JSON block; only the trailing comma after the `condition.expression` value is removed',
     'Corrected from the Discovery document: the JSON example in the `Policy` description (the `google.iam.v1` text shared by the IAM methods) has a trailing comma after the `condition.expression` value '
     '(`"expression": "request.time < timestamp(\'2020-10-01T00:00:00.000Z\')", } }`), which is not valid JSON; the same comma is in the proto comment. This page shows the example as a JSON block without that comma. '
     'The Discovery text of the YAML example has lost its line breaks and indentation, so the YAML block is taken from the proto comment (`google/iam/v1/policy.proto`, ' + _GA5CE + 'google/iam/v1/policy.proto, commit `5ce0245`, retrieved 2026-11-21)'),
    # Discovery が `[user[:password]` や `<epoch>` 等の角括弧部分を落とした書式（原典の proto コメントで確認）
    ('*', 'Shortened from the Discovery description, which lists the forms of both routes',
     'Shortened from the Discovery document: the methods marked "Shortened from the Discovery description, which lists the forms of both routes" share their URL template with another route, and their path-variable descriptions list the resource-name forms of both routes '
     '(for example "Must be in the format projects/{project_id}/locations/{location_id} or projects/{project_id}." or "If you are using the regionless method ... If you are using the regionalized method ..."); '
     'the table removes those sentences and gives only the form of the route in the method\'s `flatPath`, with the method to use for the other form'),
    ('*', 'protocol://@]proxyhost[:port]',
     'Corrected from the source proto: the proxy URL format `protocol://@]proxyhost[:port]` in the `proxySecretVersionName` description lost its leading part in the Discovery document; '
     'the proto comment it is generated from reads "The proxy URL should be in format `[protocol://][user[:password]@]proxyhost[:port]`." '
     '(`google/devtools/cloudbuild/v1/cloudbuild.proto`, https://github.com/googleapis/googleapis/blob/6f8ddc394a90ea2c6a355afd2e9d21f56622df14/google/devtools/cloudbuild/v1/cloudbuild.proto, commit `6f8ddc3`, retrieved 2026-11-18)'),
    ('*', 'This string is of the form :- and',
     'Corrected from the source proto: the `fullName` format `:-` lost its placeholders in the Discovery document; the proto comment reads "This string is of the form '
     '`<epoch>:<name>-<revision>` and is only set when kind is NORMAL." (backticks added) (`grafeas/v1/package.proto`, https://github.com/googleapis/googleapis/blob/6f8ddc394a90ea2c6a355afd2e9d21f56622df14/grafeas/v1/package.proto, commit `6f8ddc3`, retrieved 2026-11-18)'),
    # logging の getCmekSettings / getSettings 系: 説明の例は /cmekSettings・/settings 込みだが、HTTP パスがその接尾辞を足す
    ('logging', 'For example:"organizations/12345/cmekSettings"',
     'Corrected from the official docs (the Discovery text above is verbatim): the `name` descriptions of `getCmekSettings` / `updateCmekSettings` and `getSettings` / `updateSettings` '
     'give the value with a trailing `/cmekSettings` or `/settings` (for example `"organizations/12345/cmekSettings"`), but the HTTP paths are `v2/{+name}/cmekSettings` and '
     '`v2/{+name}/settings` and the path patterns of `name` end at the parent resource (for example `^organizations/[^/]+$`). Pass the parent resource as `name` '
     '(`organizations/12345`); the path appends `/cmekSettings` or `/settings`'),
    # cloudtrace の traceSinks（v2beta1）は 2026-02-18 に非推奨・作成変更不可（Discovery の説明には無い）
    ('cloudtrace', 'cloudtrace.projects.traceSinks.create',
     'Deprecated: the Cloud Trace guide says that as of February 18, 2026 export of span data to BigQuery by using Cloud Trace sinks is deprecated, '
     'that you cannot create or modify trace sinks, and that sinks used to export spans to BigQuery will be removed on or after February 18, 2027 '
     '(https://docs.cloud.google.com/trace/docs/trace-export-overview, retrieved 2026-11-18). The `traceSinks` methods are still in the v2beta1 Discovery document; '
     'use Observability Analytics instead (https://docs.cloud.google.com/trace/docs/analytics-migrate)'),
    # 同じ非推奨をスキーマページ（TraceSink / ListTraceSinksResponse / OutputConfig）にも出す
    ('cloudtrace', '### `TraceSink`',
     'Deprecated: the `TraceSink`, `ListTraceSinksResponse` and `OutputConfig` schemas belong to the trace sink methods. The Cloud Trace guide says that as of February 18, 2026 '
     'export of span data to BigQuery by using Cloud Trace sinks is deprecated, that you cannot create or modify trace sinks, and that sinks used to export spans to BigQuery '
     'will be removed on or after February 18, 2027 (https://docs.cloud.google.com/trace/docs/trace-export-overview, retrieved 2026-11-18). The schemas are still in the v2beta1 Discovery document; '
     'use Observability Analytics instead (https://docs.cloud.google.com/trace/docs/analytics-migrate)'),
    # eventarc の OAuthToken / OidcToken の serviceAccount 説明はロール名を roles/roles/... と二重に書いている
    ('eventarc', 'roles/roles/iam.serviceAccountTokenCreator',
     'Corrected from the official docs (the Discovery text above is verbatim): the `serviceAccount` descriptions of the `OAuthToken` and `OidcToken` schemas say the Eventarc service agents must have '
     '"roles/roles/iam.serviceAccountTokenCreator"; the role is `roles/iam.serviceAccountTokenCreator` (Service Account Token Creator), with `roles/` once'),
    # Deployment Manager はサポート終了（2026-04-01）・2027-06-30 停止。REST・スキーマの全ページに出す（DM_DEP）
    ('deploymentmanager', re.compile(r'\A'), 'Deprecated: ' + DM_DEP + '. The methods are still in the Discovery documents'),
    # Data Catalog は検索・カタログ機能のみ廃止（2026-06-01 停止）、Policy Tag Manager は存続。REST・スキーマの全ページに出す（DC_DEP）
    ('datacatalog', re.compile(r'\A'), 'Deprecated (partly): ' + DC_DEP + '. The Discovery documents used here (`datacatalog` v1 and v1beta1, retrieved 2026-11-14) contain `catalog.search`, '
     'the organization and project config methods, the v1 long-running operations and the Policy Tag Manager methods (taxonomies, policy tags); they contain no entry group, entry, tag or tag template methods, '
     'so this skill does not list those (they belong to the shut-down cataloging features)'),
    # AI Platform Training & Prediction は 2025-01-31 で提供終了。REST・スキーマの全ページに出す（ML_DEP、#1279）
    ('ml', re.compile(r'\A'), 'Shut down: ' + ML_DEP + ' The methods and types are still in the Discovery document of `ml` v1 used here; for the '
     'current service, use the Agent Platform API (`aiplatform`, the `rest/aiplatform/` and `rest-schemas/aiplatform/` pages of this skill)'),
    # modelMonitoringJobs.list の説明の書式が `moodelMonitors` と誤記し、parent の値と完成したパスを 1 つに書いている（#1290 r1 の Codex P0）
    ('aiplatform', 'moodelMonitors/-/modelMonitoringJobs',
     'Corrected from the Discovery document: the description of `aiplatform.projects.locations.modelMonitors.modelMonitoringJobs.list` gives the format '
     '`projects/{project_id}/locations/{location}/moodelMonitors/-/modelMonitoringJobs`, with the collection misspelled as `moodelMonitors`; the '
     'collection is `modelMonitors` (the method\'s `flatPath` is `v1beta1/projects/{projectsId}/locations/{locationsId}/modelMonitors/{modelMonitorsId}/'
     'modelMonitoringJobs`, and its `parent` parameter says "Format: `projects/{project}/locations/{location}/modelMonitors/{model_monitor}`"). The '
     'format also joins the `parent` value and the request path: to read across monitors as the description says ("by using \'-\' (the hyphen or dash '
     'character) as a wildcard character instead of modelMonitor id in the parent"), the `parent` value is '
     '`projects/{project_id}/locations/{location}/modelMonitors/-`, and the method path `v1beta1/{+parent}/modelMonitoringJobs` adds '
     '`/modelMonitoringJobs` after it. The description above is verbatim'),
    # 同じ型の誤記（`modelMoniitors`）がスキーマ側の CreateModelMonitoringJobRequest.parent にもある（REST 側はパスパターンの照合で Notes に出る）
    ('aiplatform', 'The parent of the ModelMonitoringJob. Format: `projects/{project}/locations/{location}/modelMoniitors/{model_monitor}` |',
     'Corrected from the Discovery document: the `parent` field of `GoogleCloudAiplatformV1beta1CreateModelMonitoringJobRequest` gives the format '
     '`projects/{project}/locations/{location}/modelMoniitors/{model_monitor}`, with the collection misspelled as `modelMoniitors`; the collection is '
     '`modelMonitors` (the path pattern of `parent` in `aiplatform.projects.locations.modelMonitors.modelMonitoringJobs.create` is '
     '`^projects/[^/]+/locations/[^/]+/modelMonitors/[^/]+$`). The description in the table is verbatim'),
    # #1297 r1 の Codex P1。CustomCodeExecutionSpec.evaluationFunction の例は Discovery が角括弧を落としている（v1beta1 の proto で確認。v1 の公開 proto は無い）
    ('aiplatform', "if instance'response' == instance'reference':",
     'Corrected from the Discovery document: the `evaluationFunction` description of `CustomCodeExecutionSpec` gives the example function line as '
     '"if instance\'response\' == instance\'reference\':", with the square brackets dropped. The v1beta1 proto (the `evaluation_function` comment of '
     '`CustomCodeExecutionSpec` in https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/evaluation_service.proto) writes it as '
     '`if instance[\'response\'][\'text\'] == instance[\'reference\'][\'text\']:`, which compares the `text` values of the converted input '
     '(`{\'response\': {\'text\': \'The answer is 4.\'}, \'reference\': {\'text\': \'4\'}}` in the same comment). The public googleapis protos have '
     'no v1 `CustomCodeExecutionSpec` (googleapis commit fc38bc195c0db21fbf363f2b6d824b191e7496d1); the v1 Discovery description is the same text. The '
     'description in the table is verbatim'),
    # #1297 r1 の Codex P1。CustomJobSpec.baseOutputDirectory の環境変数の値は Discovery が `<...>` のプレースホルダーを落としている（custom_job.proto で確認）
    ('aiplatform', 'AIP_MODEL_DIR = `/model/`',
     'Corrected from the Discovery document: the `baseOutputDirectory` description of `CustomJobSpec` gives the environment variables as '
     '"AIP_MODEL_DIR = `/model/`", "AIP_CHECKPOINT_DIR = `/checkpoints/`" and "AIP_TENSORBOARD_LOG_DIR = `/logs/`" (and `//model/`, `//checkpoints/` '
     'and `//logs/` for a Trial), with the placeholders dropped. The proto comment (`CustomJobSpec.base_output_directory` in https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1/custom_job.proto '
     'and https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/custom_job.proto) gives "AIP_MODEL_DIR = `<base_output_directory>/model/`", "AIP_CHECKPOINT_DIR = '
     '`<base_output_directory>/checkpoints/`" and "AIP_TENSORBOARD_LOG_DIR = `<base_output_directory>/logs/`" for a CustomJob, and '
     '`<base_output_directory>/<trial_id>/model/`, `<base_output_directory>/<trial_id>/checkpoints/` and `<base_output_directory>/<trial_id>/logs/` '
     'for a CustomJob backing a Trial of HyperparameterTuningJob. "a subdirectory of name id" in the same description is "a subdirectory of name '
     '`[id][google.cloud.aiplatform.v1.Trial.id]`" in the v1 proto (`v1beta1.Trial.id` in the v1beta1 proto), the ID of the Trial. The description in the '
     'table is verbatim'),
    # #1299 r1 の Codex P1。Discovery が `<...>` のプレースホルダーを落とした書式（Discovery の原文から落ちている。生成器の変換ではない）。原文は googleapis の proto
    ('aiplatform', 'in the format of `bq://..`.',
     'Corrected from the Discovery document: the `tablePath` description of `ImportIndexRequest.ConnectorConfig.BigQuerySourceConfig` gives the format '
     '`bq://..`, with the placeholders dropped; the proto comment (`BigQuerySourceConfig.table_path` in https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/index_service.proto) gives '
     '`bq://<project_id>.<dataset_id>.<table>`'),
    ('aiplatform', 'a new dataset is created with name `dataset___` where',
     'Corrected from the Discovery document: the `bigqueryDestination` description of `InputDataConfig` gives the dataset name as `dataset___` and the '
     'environment variables as "bigquery_destination.dataset___.training", "...validation" and "...test", with the placeholders dropped; the proto comment '
     '(`InputDataConfig.bigquery_destination` in https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1/training_pipeline.proto and https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/training_pipeline.proto) gives the name '
     '`dataset_<dataset-id>_<annotation-type>_<timestamp-of-training-call>` and AIP_TRAINING_DATA_URI = '
     '"bigquery_destination.dataset_<dataset-id>_<annotation-type>_<time>.training" (`.validation` and `.test` for the other two)'),
    ('aiplatform', 'a new directory is created with name: `dataset---` where',
     'Corrected from the Discovery document: the `gcsDestination` description of `InputDataConfig` gives the directory name as `dataset---` and the '
     'environment variables as "gcs_destination/dataset---/training-*.${AIP_DATA_FORMAT}" and so on, with the placeholders dropped; the proto comment '
     '(`InputDataConfig.gcs_destination` in https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1/training_pipeline.proto and https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/training_pipeline.proto) gives the name '
     '`dataset-<dataset-id>-<annotation-type>-<timestamp-of-training-call>` and AIP_TRAINING_DATA_URI = '
     '"gcs_destination/dataset-<dataset-id>-<annotation-type>-<time>/training-*.${AIP_DATA_FORMAT}" (`validation-*` and `test-*` for the other two)'),
    ('aiplatform', 'Format: `bq://.model_deployment_monitoring_._`',
     'Corrected from the Discovery document: the `bigqueryTablePath` description of `ModelDeploymentMonitoringBigQueryTable` gives the format '
     '`bq://.model_deployment_monitoring_._`, with the placeholders dropped; the proto comment (`ModelDeploymentMonitoringBigQueryTable.bigquery_table_path` '
     'in https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1/model_deployment_monitoring_job.proto and https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/model_deployment_monitoring_job.proto) gives '
     '`bq://<project_id>.model_deployment_monitoring_<endpoint_id>.<tolower(log_source)>_<tolower(log_type)>`'),
    ('aiplatform', 'request, in the form of `slice.dimension = `.',
     'Corrected from the Discovery document: the `sliceDimensions` description of `ModelEvaluation` gives the filter as `slice.dimension = `, with the '
     'value dropped; the proto comment (`ModelEvaluation.slice_dimensions` in https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1/model_evaluation.proto and https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/model_evaluation.proto) gives '
     '`slice.dimension = <dimension>`'),
    # #1299 r1 の Codex P1。allValues は REST では boolean。例の `{"value":true}` は proto の BoolValue のメッセージの形（proto の原文も同じ）
    ('aiplatform', 'Example: `{"all_values":{"value":true}}`',
     'Source inconsistency: the `allValues` description of `ModelEvaluationSlice.Slice.SliceSpec.SliceConfig` gives the example '
     '`{"all_values":{"value":true}}`, and Examples 4 and 5 of the `SliceConfig` schema description write `"all_values": { "value": true }`; the proto '
     'comments (https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1/model_evaluation_slice.proto and https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/model_evaluation_slice.proto) have the same examples, and the field is '
     '`google.protobuf.BoolValue all_values = 3`. The Discovery type of `allValues` is boolean, and protobuf\'s `wrappers.proto` (tag v33.1, '
     'https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/wrappers.proto) says "The JSON representation for `BoolValue` is JSON '
     '`true` and `false`.", so in a REST JSON request the field is `"allValues": true`. The descriptions in the table are verbatim'),
    # #1299 r1 の Codex P1。memoryType の説明が、enum に無い値と Memory に無いフィールドを挙げている（proto の原文も同じ）
    ('aiplatform', 'If `STRUCTURED_COLLECTION` or `STRUCTURED_PROFILE` is used, then `structured_data` must be provided.',
     'Source inconsistency: the `memoryType` description of `Memory` says "If `STRUCTURED_COLLECTION` or `STRUCTURED_PROFILE` is used, then '
     '`structured_data` must be provided.", but the `MemoryType` enum has only `MEMORY_TYPE_UNSPECIFIED`, `NATURAL_LANGUAGE_COLLECTION` and '
     '`STRUCTURED_PROFILE` (the Values in the table), and `Memory` has no `structured_data` field; its structured field is `structuredContent` '
     '(`structured_content` in the proto). The proto comment (https://github.com/googleapis/googleapis/blob/fc38bc195c0db21fbf363f2b6d824b191e7496d1/google/cloud/aiplatform/v1beta1/memory_bank.proto) has the same sentence, and its `MemoryType` enum has the '
     'same three values; `structured_data` there is an output-only field of `MemoryRevision` and `IntermediateExtractedMemory`. Use the enum values in '
     'the table and `structuredContent`. The description in the table is verbatim'),
    # #1301 r1 の Codex P1。強化チューニングの説明の例は、タグの部分と添字・改行が Discovery の時点で落ちている（生成器の変換ではない）。
    # 公開の googleapis の proto（commit fc38bc1）にこれらのメッセージは無く、google-genai の SDK も同じ文のため、原文の完全な形は確かめられない
    ('aiplatform', re.compile(r'"regexExtractExpression": "\.\\?\*\(\.\\?\*\?\)"|regex `"\.\*\(\.\*\?\)"`'),
     'Source inconsistency: the `ReinforcementTuningParseResponseConfig` description says that, for the sample response "<ans>Yes</ans>", the parse '
     'config `{ "parseType": "REGEX_EXTRACT", "regexExtractExpression": ".*(.*?)" }` gives `"Yes"`, but the expression has no tag parts: in Python, '
     '`re.search(r\'.*(.*?)\', \'<ans>Yes</ans>\').group(1)` is the empty string (measured), not `Yes`. The same expression `".*(.*?)"` is in the '
     '`autoraterResponseParseConfig` description of `ReinforcementTuningAutoraterScorer` (a score "stored in the `2.0` block") and in the '
     '`parseResponseConfig` description of `SingleReinforcementTuningRewardConfig` ("the text only between `` and ``"), where the tag names are dropped '
     'as well. The public googleapis protos have no reinforcement tuning messages (googleapis commit fc38bc195c0db21fbf363f2b6d824b191e7496d1; the descriptions of `ReinforcementTuningParseResponseConfig` and `ReinforcementTuningCodeExecutionRewardScorer` in the java-genai SDK, commit f0114a755612c2f92a0cc351ad7fa15ca32d0e91, have the same text), so the full original form is not confirmed here; write an expression that matches the tags of your responses, and do not copy the example. The descriptions are verbatim'),
    ('aiplatform', re.compile(r'response_str = response\.get\("parts", \\?\[\\?\]\)0 references'),
     'Source inconsistency: the example python code snippet in the `pythonCodeSnippet` description of `ReinforcementTuningCodeExecutionRewardScorer` and '
     'in the `references` description of `ReinforcementTuningExample` reads `response_str = response.get("parts", [])0 references = '
     'example.get("references", {})`, with the line breaks and indentation of the code lost and an index or call after `response.get("parts", [])` '
     'missing (`[])0`); as given, the snippet is not valid Python (`compile()` raises SyntaxError, measured). The public googleapis protos have no reinforcement tuning messages (googleapis commit fc38bc195c0db21fbf363f2b6d824b191e7496d1; the descriptions of `ReinforcementTuningParseResponseConfig` and `ReinforcementTuningCodeExecutionRewardScorer` in the java-genai SDK, commit f0114a755612c2f92a0cc351ad7fa15ca32d0e91, have the same text), so the full original form is not confirmed here; do not copy the snippet as '
     'it is. The descriptions are verbatim'),
    # #1302 r1 の Codex P1。前のステップの出力の参照 `{step..output}` は、Discovery の時点で `<step_id>` が落ちている。公開の googleapis の proto
    # （commit fc38bc1）にこのメッセージは無く、同じ API から生成された python-aiplatform の型（commit 5f33314）の docstring が完全な形を書いている
    ('aiplatform', '`{step..output}`',
     'Corrected from the Discovery document: the `steps` description of `StepBasedLlmMetricSpec` and the `promptTemplate` and `stepId` descriptions of '
     '`StepBasedLlmMetricSpecStep` write the reference to the output of an earlier step as `{step..output}`, with the step ID dropped, so it cannot be '
     'used in this form. The public googleapis protos have no step-based metric messages (googleapis commit fc38bc195c0db21fbf363f2b6d824b191e7496d1); '
     'the Gen AI SDK types in python-aiplatform (`StepBasedLLMMetricStep` and `StepBasedLLMMetric` in '
     'https://github.com/googleapis/python-aiplatform/blob/5f33314b8afacd02b390ad9c1bbf9fbd10101a94/agentplatform/_genai/types/common.py, generated by '
     'the Google Gen AI SDK generator) write it as `{step.<step_id>.output}` ("Later steps reference its output as `{step.<step_id>.output}`."), where '
     '`<step_id>` is the `stepId` of that step. The descriptions in the table are verbatim'),
    # Pub/Sub Lite は非推奨（2027-01-31 停止、2024-09-24 以降は新規不可）。REST・スキーマの全ページに出す（PSL_DEP）
    ('pubsublite', re.compile(r'\A'),
     'Deprecated: '+'the Pub/Sub Lite documentation says "Pub/Sub Lite is deprecated. Effective January 31, 2027, Pub/Sub Lite will be turned down.", "Pub/Sub Lite is no longer available for new customers after September 24, 2024." and that projects that did not use Pub/Sub Lite between April 15, 2025 and July 15, 2025 cannot access it starting on July 15, 2025; it recommends migrating to Google Cloud Managed Service for Apache Kafka (https://docs.cloud.google.com/pubsub/lite/docs/migrate-pubsub-lite-to-managed-service-for-apache-kafka) or Pub/Sub (https://docs.cloud.google.com/pubsub/lite/docs/migrate-pubsub-lite-to-pubsub) (https://docs.cloud.google.com/pubsub/lite/docs, retrieved 2026-11-18). The methods are still in the v1 Discovery document'),
    # webrisk Submission API は新規受付終了・廃止予定（Discovery の説明は旧い案内のまま）
    ('webrisk', 'webrisk.projects.submissions.create',
     'Deprecated (not in the Discovery document): the Submission API (`webrisk.projects.submissions.create`) is in a formal feature freeze and closed to new orders ahead of full '
     'deprecation no later than December 31, 2027; existing services stay operational until the end of the active contract (`web-risk/submission-api.md`, '
     'https://docs.cloud.google.com/web-risk/docs/submission-api). Do not use it for new integrations, despite the method description\'s pointer to Sales'),
    # secretmanager のリージョナルシークレットは、そのロケーションのリージョナルエンドポイントで扱う
    ('secretmanager', 'secretmanager.projects.locations.secrets.addVersion',
     'Regional secrets: the `projects.locations.secrets.*` methods manage regional secrets, which use the regional endpoints listed above ("Endpoints: Regional endpoints" for the '
     'regional service in `secret-manager/global-regionalized-service-comparison.md`); a regional endpoint only lets a request proceed if the resource exists in the endpoint\'s location '
     '(`secret-manager/locations.md`, for example `https://secretmanager.me-central2.rep.googleapis.com` for a secret in `me-central2`)'),
    # containeranalysis の projects.locations.* は、説明の形式が locations を欠く（パスパターンには含まれる）
    ('containeranalysis', 'containeranalysis.projects.locations.notes.batchCreate',
     'Corrected from the official docs (the Discovery text above is verbatim): the `parent`, `name` and `resource` descriptions of the `containeranalysis.projects.locations.*` methods give '
     'forms without the location (`projects/[PROJECT_ID]`, `projects/[PROVIDER_ID]/notes/[NOTE_ID]`, `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]`, '
     '`projects/[PROJECT_ID]/resources/[RESOURCE_URL]`), but their path patterns include it: `projects/[PROJECT_ID]/locations/[LOCATION]`, '
     '`projects/[PROJECT_ID]/locations/[LOCATION]/notes/[NOTE_ID]`, `projects/[PROJECT_ID]/locations/[LOCATION]/occurrences/[OCCURRENCE_ID]` and '
     '`projects/[PROJECT_ID]/locations/[LOCATION]/resources/[RESOURCE_URL]` (see each method\'s HTTP path). The forms without `locations/` are the routes of the '
     '`containeranalysis.projects.*` methods, which do not take a location'),
    # networkservices TcpRoute.RouteMatch.address の例で /8 のマスクを取り違えている
    ('networkservices', '10.0.0.0 subnet and 255.255.255.0 mask',
     'Corrected from the official docs (the Discovery text above is verbatim): the `TcpRouteRouteMatch.address` example says `"10.0.0.0/8"` matches "any IP address within the 10.0.0.0 subnet and 255.255.255.0 mask"; '
     'the mask of a `/8` prefix is `255.0.0.0` (`10.0.0.0`–`10.255.255.255`), and `255.255.255.0` is the mask of a `/24` prefix'),
    # networksecurity TlsInspectionPolicy.excludePublicCaSet の説明が推奨値を取り違えている
    ('networksecurity', 'When possible, prefer setting this to "false" and explicitly specifying trusted CAs',
     'Corrected from the official docs (the Discovery text above is verbatim): the `TlsInspectionPolicy.excludePublicCaSet` description says "If TRUE, do not accept our default set of public CAs. '
     'Only CAs specified in trust_config will be accepted" and that trusting public root CAs is not recommended, but then says "prefer setting this to \\"false\\" and explicitly specifying trusted CAs '
     'and certificates in a TrustConfig". By the same description, `false` keeps the public CAs trusted in addition to the TrustConfig; to accept only the CAs in the TrustConfig, set `excludePublicCaSet` to `true`'),
    # networkservices.v1 / v1beta1 Discovery（2026-11-14 取得）の name 説明が末尾 ID を欠く
    ('networkservices', re.compile(r'It matches pattern `projects/\*/locations/\*/[A-Za-z]+/`'),
     'Corrected from the official docs (the Discovery text above is verbatim): `name` descriptions that read "It matches pattern `projects/*/locations/*/<collection>/`" '
     '(for `gateways`, `meshes`, `grpcRoutes`, `serviceBindings`, `agentGateways`, `agentConnectivityTemplates` and `expressLinks`) lack the resource ID; the Discovery path patterns of the '
     'corresponding `patch` methods end with `/<collection>/[^/]+` (for example `projects/[^/]+/locations/[^/]+/gateways/[^/]+`), so the name is '
     '`projects/{project}/locations/{location}/<collection>/{id}`'),
    # networksecurity.v1 / v1beta1 Discovery（2026-11-14 取得）の path パラメータ説明と pattern の食い違い
    ('networksecurity', 'It matches pattern `projects/*/locations/{location}/addressGroups/`',
     'Corrected from the official docs (the Discovery text above is verbatim): the AddressGroup `name` (the resource field, and the path parameter of `addressGroups.patch` for projects and organizations) is described as matching '
     '`projects/*/locations/{location}/addressGroups/`, which lacks the address group ID; the Discovery path patterns are `projects/[^/]+/locations/[^/]+/addressGroups/[^/]+` and '
     '`organizations/[^/]+/locations/[^/]+/addressGroups/[^/]+`, so the name is `projects/{project}/locations/{location}/addressGroups/{address_group}` (or `organizations/{organization}/...`)'),
    ('networksecurity', 'It matches pattern `projects/{project}/locations/{location}/authorizationPolicies/`',
     'Corrected from the official docs (the Discovery text above is verbatim): the AuthorizationPolicy `name` (the resource field, and the path parameter of `authorizationPolicies.patch`) is described as matching '
     '`projects/{project}/locations/{location}/authorizationPolicies/`, which lacks the policy ID; the Discovery path pattern is '
     '`projects/[^/]+/locations/[^/]+/authorizationPolicies/[^/]+`, so the name is `projects/{project}/locations/{location}/authorizationPolicies/{authorization_policy}`'),
    ('networksecurity', 'projects/{project}/location/{location}/gatewaySecurityPolicies/',
     'Corrected from the official docs (the Discovery text above is verbatim): the `parent` of `gatewaySecurityPolicies.rules.create` and the `name` of `gatewaySecurityPolicies.rules.get` '
     'are described with `projects/{project}/location/{location}/...`; the Discovery path patterns are `projects/[^/]+/locations/[^/]+/gatewaySecurityPolicies/[^/]+` and '
     '`projects/[^/]+/locations/[^/]+/gatewaySecurityPolicies/[^/]+/rules/[^/]+` (`locations`, plural)'),
    ('networkconnectivity', 'https://www.googleapis.com/compute/v1/projects/{project}/locations/global/networks/{network}',
     'Corrected from the official docs (the Discovery text above is verbatim): the `network` description of `InternalRange` gives the examples '
     '`https://www.googleapis.com/compute/v1/projects/{project}/locations/global/networks/{network}` and `projects/{project}/locations/global/networks/{network}`, '
     'but a Compute Engine network URL has no `locations/` segment (`https://www.googleapis.com/compute/v1/projects/{project}/global/networks/{network}`); '
     'the `{network}` ID form that the description also lists avoids the ambiguity'),
    ('compute', '- alpha - This is the default value, which means that the VLAN attachment carries unencrypted traffic',
     'Corrected from the official docs (the Discovery text above is verbatim): the `encryption` description of `InterconnectAttachmentGroupsCreateMembersInterconnectAttachmentInput` '
     '(compute `alpha` Discovery document) names the default, unencrypted value `alpha`, but the field\'s enum is `IPSEC` and `NONE` only; '
     'the `enumDescriptions` entry for `NONE` reads "This is the default value, which means the Interconnect Attachment will carry unencrypted traffic", so the unencrypted default is `NONE`'),
    ('compute', 'projects/project/global/global/machineImages/machineImage',
     'Corrected from the official docs (the Discovery text above is verbatim): the `sourceMachineImage` description of `compute.instances.insert` gives the example URLs '
     '`https://www.googleapis.com/compute/v1/projects/project/global/global/machineImages/machineImage` and `projects/project/global/global/machineImages/machineImage` '
     'with `global` repeated; the same description\'s short form is `global/machineImages/machineImage`, so the full and partial forms are '
     '`https://www.googleapis.com/compute/v1/projects/project/global/machineImages/machineImage` and `projects/project/global/machineImages/machineImage`'),
    # compute.preview の Discovery は servicePath が compute/v1/（preview 限定メソッドの URL が /compute/v1/ になるのは出典どおり）
    ('compute', '- Versions: preview',
     'Methods whose `Versions` line starts with `preview` are not in the `v1` or `beta` Discovery documents; their URL comes from the `compute` `preview` Discovery document, '
     'whose base URL is `https://compute.googleapis.com/compute/v1/` (`servicePath: compute/v1/`, revision 20261106), so the `/compute/v1/` path is the one that document gives. '
     'It does not mean the method is in the `v1` API version. For the `alpha` version, the base URL is `https://compute.googleapis.com/compute/alpha/`'),
    # compute.v1 Discovery（2026-11-14 取得）の SSL policy 系メソッドの説明の取り違え
    ('compute', 'Lists all of the ordered rules present in a single specified policy.',
     'Corrected from the official docs (the Discovery text above is verbatim): `compute.sslPolicies.get` / `compute.regionSslPolicies.get` are described as '
     '"Lists all of the ordered rules present in a single specified policy."; they are `GET` requests that return the specified SSL policy resource (Response: `SslPolicy`)'),
    ('compute', 'Returns the specified SSL policy resource.',
     'Corrected from the official docs (the Discovery text above is verbatim): `compute.sslPolicies.insert` is described as "Returns the specified SSL policy resource."; '
     'it is a `POST` that creates an SSL policy from the request body (Request: `SslPolicy`, Response: `Operation`), like `compute.regionSslPolicies.insert` '
     '("Creates a new policy in the specified project and region using the data included in the request.")'),
    # oracledatabase / osconfig の path パラメータの説明と Discovery の pattern の食い違い（oracledatabase.v1 / osconfig.v1 の Discovery、2026-11-14 取得）
    ('oracledatabase', 'Format: projects/{project}/location/{location}/autonomousDatabases/{autonomous_database}',
     'Corrected from the official docs (the Discovery text above is verbatim): the `name` of `oracledatabase.projects.locations.autonomousDatabases.refresh` is described as '
     '`projects/{project}/location/{location}/autonomousDatabases/{autonomous_database}`; the Discovery path pattern is `projects/[^/]+/locations/[^/]+/autonomousDatabases/[^/]+` '
     '(`locations`, plural)'),
    ('oracledatabase', 'in the following format: projects/{project}/locations/{location}/cloudVmClusters/{cloudVmCluster}',
     'Corrected from the official docs (the Discovery text above is verbatim): the `parent` of `oracledatabase.projects.locations.exadbVmClusters.dbNodes.list` repeats the '
     '`cloudVmClusters` format of `cloudVmClusters.dbNodes.list`; its Discovery path pattern is `projects/[^/]+/locations/[^/]+/exadbVmClusters/[^/]+`, so use '
     '`projects/{project}/locations/{location}/exadbVmClusters/{exadbVmCluster}`'),
    ('osconfig', '/osPolicyAssignments/{assignment}/reports`',
     'Corrected from the official docs (the Discovery text above is verbatim): the `parent` of `osconfig.projects.locations.instances.osPolicyAssignments.reports.list` is '
     'described with a trailing `/reports`, but its Discovery path pattern is `projects/[^/]+/locations/[^/]+/instances/[^/]+/osPolicyAssignments/[^/]+` and the method '
     'path `v1/{+parent}/reports` adds `/reports` itself; pass `projects/{project}/locations/{location}/instances/{instance}/osPolicyAssignments/{assignment}` '
     '(`-` is accepted for `{instance}` and `{assignment}` as described)'),
    # scopes.namespaces.patch の name の説明だけ scopes/{scope} が抜けている（同じリソースの get / delete と create の parent は scopes 配下）
    ('gkehub', 'The resource name for the namespace `projects/{project}/locations/{location}/namespaces/{namespace}`',
     'Corrected from the official docs (the Discovery text above is verbatim): the fleet namespace resource name (the `name` field of the `Namespace` type and the `name` '
     'parameter of `gkehub.projects.locations.scopes.namespaces.patch`) is described as `projects/{project}/locations/{location}/namespaces/{namespace}`, but '
     'the Discovery path pattern of the `scopes.namespaces` methods is `projects/[^/]+/locations/[^/]+/scopes/[^/]+/namespaces/[^/]+`; use '
     '`projects/{project}/locations/{location}/scopes/{scope}/namespaces/{namespace}`'),
    # Discovery は `[a][b]` 形（Markdown の参照リンクに見える）の正規表現を落とす。原文は googleapis master 97f6460 の各 proto
    ('bigtableadmin', 'instances/a-z+[a-z0-9]`',
     'Corrected from the official docs (the Discovery text above is verbatim): Discovery dropped bracket expressions from the instance name format; in google/bigtable/admin/v2/instance.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/bigtable/admin/v2/instance.proto) it is `projects/{project}/instances/[a-z][a-z0-9\\\\-]+[a-z0-9]` (shown above as `instances/a-z+[a-z0-9]`)'),
    ('bigtableadmin', 'clusters/a-z*`',
     'Corrected from the official docs (the Discovery text above is verbatim): Discovery dropped the bracket expressions from the cluster name format; in google/bigtable/admin/v2/instance.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/bigtable/admin/v2/instance.proto) it is `projects/{project}/instances/{instance}/clusters/[a-z][-a-z0-9]*` (shown above as `clusters/a-z*`)'),
    ('bigtableadmin', '`\\p{Ll}\\p{Lo}{0,62}`',
     'Corrected from the official docs (the Discovery text above is verbatim): Discovery dropped the bracket expressions from the label key regular expression; in google/bigtable/admin/v2/instance.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/bigtable/admin/v2/instance.proto) it is `[\\p{Ll}\\p{Lo}][\\p{Ll}\\p{Lo}\\p{N}_-]{0,62}` (shown above as `\\p{Ll}\\p{Lo}{0,62}`); the label value expression is shown intact'),
    ('bigtableadmin', 'match the regex \\_a-zA-Z0-9\\*',
     'Corrected from the official docs (the Discovery text above is verbatim): Discovery dropped the bracket expressions from the backup ID regular expression; in google/bigtable/admin/v2/bigtable_table_admin.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/bigtable/admin/v2/bigtable_table_admin.proto) it is `[_a-zA-Z0-9][-_.a-zA-Z0-9]*` (shown above as `_a-zA-Z0-9*`)'),
    ('datastore', '`A-Za-z_$*`',
     'Corrected from the official docs (the Discovery text above is verbatim): Discovery dropped the bracket expressions from the `namedBindings` key regular expression of `GqlQuery`; in google/datastore/v1/query.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/datastore/v1/query.proto) it is `[A-Za-z_$][A-Za-z_$0-9]*` (shown above as `A-Za-z_$*`)'),
    ('firestore', 'Valid characters are /a-z-/',
     'Corrected from the official docs (the Discovery text above is verbatim): Discovery dropped the bracket expressions from the database ID character class; in google/firestore/admin/v1/firestore_admin.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/firestore/admin/v1/firestore_admin.proto) it reads "Valid characters are `/[a-z][0-9]-/`" (shown above as `/a-z-/`), that is lower-case letters, digits and hyphens, as the newer descriptions of the same field say'),
    # google.rpc の ErrorInfo / FieldViolation は Discovery が `[...]` を落とす。原文は googleapis google/rpc/error_details.proto（master 97f6460）
    ('*', 'match a regular expression of `a-z+`',
     'Corrected from the official docs (the Discovery text above is verbatim): Discovery dropped the bracket expressions from the `ErrorInfo` `metadata` key regular expression; in google/rpc/error_details.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/rpc/error_details.proto) it is `[a-z][a-zA-Z0-9-_]+` (shown above as `a-z+`)'),
    ('*', 'match a regular expression of `A-Z+[A-Z0-9]`',
     'Corrected from the official docs (the Discovery text above is verbatim): Discovery dropped the bracket expressions from the `ErrorInfo` / `FieldViolation` `reason` regular expression; in google/rpc/error_details.proto (googleapis commit 97f6460, https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/google/rpc/error_details.proto) it is `[A-Z][A-Z0-9_]+[A-Z0-9]` (UPPER_SNAKE_CASE; shown above as `A-Z+[A-Z0-9]`)'),
    ('datamigration', 'use pattern: (?',
     'Incomplete in the official docs (the Discovery text above is verbatim): in the `backupFilePattern` examples of `SqlServerHomogeneousMigrationJobConfig`, Discovery dropped the names of the named capture groups, so `(?<name>...)` is shown as `(?...)` and the patterns are not usable as written. The capture group sets are year (`yy` / `yyyy`), month (`mm`), day (`dd`), hour (`hh`), minutes (`mi`) and seconds (`ss`), or `timestamp` (Unix timestamp); the exact group names are not in the Discovery document, the googleapis protos (commit 97f6460 has no `backup_file_pattern`) or the .NET client reference, so confirm them in the Database Migration Service documentation or console before relying on a pattern. The first example also contains `_backup_`, which the example file name `TestDB_20230802_155400.trn` does not contain'),

    ('file', 'my-computer.filestore.: ',
     'Incomplete in the official docs (the Discovery text above is verbatim): the `computer` description of `ManagedActiveDirectoryConfig` shows the mount command `$mount -o vers=4.1,sec=krb5 my-computer.filestore.: `, whose angle-bracket parts after `my-computer.filestore.` (the rest of the server name and the exported path) were dropped by Discovery; it is not a complete command, so take the mount target from the Filestore documentation for Managed Microsoft AD (Kerberos) instances'),
    ('storage', '| `email_address` | string | The ID of the notification. |',
     'Corrected from the official docs (the Discovery text above is verbatim): the `ServiceAccount` type is described as "A subscription to receive Google PubSub notifications", its `email_address` as "The ID of the notification" and its `kind` as `storage#notification`; these texts are copied from `Notification`. `ServiceAccount` is the response of `storage.projects.serviceAccount.get` ("Get the email address of this project\'s Google Cloud Storage service account"): `email_address` is that service account\'s email address, and `kind` is `storage#serviceAccount` (the field default in Discovery)'),
    ('parallelstore', 'gs:///',
     'Corrected from the official docs (the Discovery text above is verbatim): the source comments lost their angle-bracket placeholders: the Cloud Storage URI format `gs:///` stands for `gs://<bucket_name>/<path_inside_bucket>` (the path is optional), and the service agent `service-@gcp-sa-parallelstore.iam.gserviceaccount.com` stands for `service-<project_number>@gcp-sa-parallelstore.iam.gserviceaccount.com`'),
    ('netapp', '/volumes/volumes/{volume_id}/quotaRules/',
     'Corrected from the official docs (the Discovery text above is verbatim): the `name` format of the quota rule methods repeats `volumes` (`.../volumes/volumes/{volume_id}/quotaRules/{quota_rule_id}`); the path pattern in Discovery is `projects/{project_number}/locations/{location_id}/volumes/{volume_id}/quotaRules/{quota_rule_id}`'),
    ('file', '/instances/{instance_id}/share/{share_id}',
     'Corrected from the official docs (the Discovery text above is verbatim): the share `name` format is written `.../instances/{instance_id}/share/{share_id}`; the collection is `shares` (Discovery path pattern `projects/{project_id}/locations/{location}/instances/{instance_id}/shares/{share_id}`)'),
    ('backupdr', "/backupVaults/{resource_name}/dataSource/{resource_name}'",
     'Corrected from the official docs (the Discovery text above is verbatim): the data source `name` format is written `.../backupVaults/{resource_name}/dataSource/{resource_name}`; the collection is `dataSources` (Discovery path pattern `projects/{project_id}/locations/{location}/backupVaults/{backup_vault}/dataSources/{data_source}`)'),
    ('backupdr', '### `backupdr.projects.locations.backupVaults.dataSources.list`',
     'Corrected from the official docs (the Discovery text above is verbatim): the `parent` descriptions of `backupVaults.dataSources.list` and `backupVaults.dataSources.backups.list` give the format `projects/{project_id}/locations/{location}`, but the Discovery path patterns require the backup vault (`projects/{project_id}/locations/{location}/backupVaults/{backup_vault}`) and, for `backups.list`, the data source (`.../backupVaults/{backup_vault}/dataSources/{data_source}`); the `-` wildcard that the descriptions mention stands for `{location}` in those longer paths'),
    ('cloudidentity', '### `cloudidentity.devices.wipe`',
     'Corrected from the official docs (the Discovery text above is verbatim): the `name` description of `cloudidentity.devices.wipe` gives the DeviceUser format '
     '`devices/{device}/deviceUsers/{device_user}`, but the method wipes a whole Device, whose resource name is `devices/{device}` (as in `cloudidentity.devices.get`); '
     'the DeviceUser format belongs to `cloudidentity.devices.deviceUsers.wipe`, which wipes only the user account'),
    ('cloudidentity', '/clientState/{partner}',
     'Corrected from the official docs (the Discovery text above is verbatim): the ClientState name format is written `devices/{device}/deviceUsers/{device_user}/clientState/{partner}`; '
     'the collection is `clientStates` (as in the `clientStates.get` and `clientStates.list` paths), so use `.../clientStates/{partner}`'),
    ('cloudidentity', '0abcdefg1234567&update_mask=rank',
     'Corrected from the official docs (the Discovery text above is verbatim): the `inboundSsoAssignments.patch` example `/v1/inboundSsoAssignments/0abcdefg1234567&update_mask=rank` lacks the `?` '
     'that starts the query string; the request is `PATCH /v1/inboundSsoAssignments/0abcdefg1234567?updateMask=rank` (`updateMask` is the query parameter in the table)'),
    ('cloudsupport', 'supportApiService.supportEventSubscriptions()',
     'Corrected from the official docs (the Discovery text above is verbatim): the Python snippets in the `organizations.supportEventSubscriptions.*` descriptions call '
     '`supportApiService.supportEventSubscriptions()` (and the `delete` snippet has a stray `)` after `supportApiService`); with the Discovery client the resource chain is '
     '`supportApiService.organizations().supportEventSubscriptions()`'),
    ('iam', '### `iam.projects.serviceAccounts.signBlob`',
     'Migration: `iam.projects.serviceAccounts.signBlob` and `signJwt` are deprecated; use `projects.serviceAccounts.signBlob` / `signJwt` of the IAM Service Account Credentials API '
     '(`iamcredentials`), and use `iam.projects.serviceAccounts.patch` instead of `update` (its description says it is being deprecated in favor of PatchServiceAccount)'),
    ('domains', '### `domains.projects.locations.registrations.delete`',
     'Restriction: after January 2024, `domains.projects.locations.registrations.delete` deletes a `Registration` only when `state` is `EXPORTED`, `EXPIRED`, `REGISTRATION_FAILED` or `TRANSFER_FAILED`; '
     'see https://cloud.google.com/domains/docs/deprecations/feature-deprecations'),
    # validateOnly の説明が AIP-163 の ReviewBookRequest の例文（preview the review）のまま。実際は検証のみで変更しない
    # eventarc スキーマ説明のリソース名書式の誤記（location 単数形・messagesBuses・Pub/Sub topic への locations 混入）
    ('eventarc', 'projects/{project}/location/{location}/channels/{channel_id}',
     'Corrected from the official docs (the Discovery text above is verbatim): the `ChannelConnection.channel` description gives the format `projects/{project}/location/{location}/channels/{channel_id}`; the collection is `locations` (plural): the eventarc.v1 Discovery path pattern for channels is `projects/[^/]+/locations/[^/]+/channels/[^/]+`, so the value has the form `projects/{project}/locations/{location}/channels/{channel_id}`'),
    ('eventarc', 'messagesBuses/{MESSAGE_BUS_ID)',
     'Corrected from the official docs (the Discovery text above is verbatim): the `GoogleApiSource.destination` description gives the format `projects/{PROJECT_ID}/locations/{region}/messagesBuses/{MESSAGE_BUS_ID)`; the collection is `messageBuses` (the eventarc.v1 Discovery path pattern is `projects/[^/]+/locations/[^/]+/messageBuses/[^/]+`) and the closing brace is `}`, so the value has the form `projects/{PROJECT_ID}/locations/{region}/messageBuses/{MESSAGE_BUS_ID}`'),
    ('eventarc', 'Format: `projects/{project}/locations/{location}/topics/{topic}`',
     'Corrected from the official docs (the Discovery text above is verbatim): the `GoogleCloudEventarcV1PipelineDestination.topic` description gives the format `projects/{project}/locations/{location}/topics/{topic}`; a Pub/Sub topic name has no location segment: the pubsub.v1 Discovery path pattern is `projects/[^/]+/topics/[^/]+`, the `Channel.pubsubTopic` description in the same document gives `projects/{project}/topics/{topic_id}`, and `gcloud eventarc pipelines create --destinations=pubsub_topic=...` (gcloud 593.0.0, `googlecloudsdk/api_lib/eventarc/pipelines.py`) builds `projects/{project}/topics/{topic}`. The value has the form `projects/{project}/topics/{topic}`'),
    ('eventarc', 'preview the review, but do not post it',
     'Corrected from the official docs (the Discovery text above is verbatim): the `validateOnly` descriptions say "Optional. If set, validate the request and preview the review, but do not post it." (the same comment is in google/cloud/eventarc/v1/eventarc.proto at googleapis commit dfce92d); this is the wording of the `ReviewBookRequest` example in AIP-163 (https://google.aip.dev/163, aip-dev/google.aip.dev commit 8b98ffe), and these methods do not post or save reviews. AIP-163 describes the option as a way to "validate, but not actually execute, a request" and return the response the request would have returned; the API must still perform the permission checks and other validation of a live request, and the request must fail if the actual request would fail. With `validateOnly` set, the method validates the request without creating, updating or deleting the resource'),
    ('monitoring', 'preview the review, but do not actually save it',
     'Corrected from the official docs (the Discovery text above is verbatim): the `validateOnly` descriptions say "If set, validate the request and preview the review, but do not actually save it."; this is the wording of the `ReviewBookRequest` example in AIP-163 (https://google.aip.dev/163, aip-dev/google.aip.dev commit 8b98ffe), and these methods do not post or save reviews. AIP-163 describes the option as a way to "validate, but not actually execute, a request" and return the response the request would have returned; the API must still perform the permission checks and other validation of a live request, and the request must fail if the actual request would fail. With `validateOnly` set, the method validates the request without creating, updating or deleting the resource'),
    # Response 型のスキーマ説明が Request と書かれている（Discovery の誤記）。応答型であることを Notes で訂正する
    ('managedkafka', '### `ListSchemaRegistriesResponse`',
     'Corrected from the official docs (the Discovery text above is verbatim): the `ListSchemaRegistriesResponse` schema is described as "Request for ListSchemaRegistries.", but it is the response message of `managedkafka.projects.locations.schemaRegistries.list` (the method\'s `response` in the Discovery document), not a request'),
    ('baremetalsolution', '### `ListOSImagesResponse`',
     'Corrected from the official docs (the Discovery text above is verbatim): the `ListOSImagesResponse` schema is described as "Request for getting all available OS images.", but it is the response message of `baremetalsolution.projects.locations.osImages.list` (the method\'s `response` in the Discovery document), not a request'),
    ('cloudbilling', '### `ListProjectBillingInfoResponse`',
     'Corrected from the official docs (the Discovery text above is verbatim): the `ListProjectBillingInfoResponse` schema is described as "Request message for `ListProjectBillingInfoResponse`.", but it is the response message of `cloudbilling.billingAccounts.projects.list` (the method\'s `response` in the Discovery document), not a request'),
    # devicerun は Discovery が正規表現の `[...]` を落としている。googleapis に proto が無く原文を確認できないため、訂正せず注意だけ出す
    ('devicerun', 'match the following regex: ^a-z{2,61}',
     'Caution (the Discovery text above is verbatim): Discovery dropped bracket expressions from the `sessionId` regular expression; as written, `^a-z{2,61}[a-z0-9]$` '
     'matches only a literal `a-` followed by 2 to 61 `z` characters and one lowercase letter or digit, not the IDs of 4 to 63 characters the same sentence describes; '
     + _DR_UNK),
    ('devicerun', 'Key regex: `a-zA-Z_*`',
     'Caution (the Discovery text above is verbatim): Discovery dropped bracket expressions from the `envVars` key regular expression (`a-zA-Z_*`) and the `displayName` '
     'regular expression of `SessionConfig` / `JobConfig` (`^A-Za-z0-9*$`); as written they match literal text such as `a-zA-Z_` rather than character classes; '
     + _DR_UNK),
    ('devicerun', 'match a regular expression of `A-Z*[A-Z0-9]`',
     'Caution (the Discovery text above is verbatim): Discovery dropped bracket expressions from the `IssueSummary` `reason` regular expression; as written, `A-Z*[A-Z0-9]` '
     'matches only a literal `A-` followed by any number of `Z` characters and one uppercase letter or digit, so it does not match UPPER_SNAKE_CASE values such as `CUSTOMER_ERROR` that the same sentence describes; '
     'it is not the `ErrorInfo` `reason` expression of google.rpc either (that one is `A-Z+[A-Z0-9]` in Discovery); ' + _DR_UNK),
    ('developerconnect', '### `ListInsightsConfigsResponse`',
     'Corrected from the official docs (the Discovery text above is verbatim): the `ListInsightsConfigsResponse` schema is described as "Request for response to listing InsightsConfigs.", but it is the response message of `developerconnect.projects.locations.insightsConfigs.list` (the method\'s `response` in the Discovery document), not a request'),
    # スキーマ説明のリソース名書式の括弧崩れ（閉じ括弧が `)`、閉じ括弧だけの残骸 `settings}`）。schema_fmt_scan.py で検出
    ('eventarc', 'pipelines/{PIPELINE_ID)',
     'Corrected from the official docs (the Discovery text above is verbatim): the `Enrollment.destination` description gives the format `projects/{PROJECT_ID}/locations/{region}/pipelines/{PIPELINE_ID)`; the closing brace is `}` (the eventarc.v1 Discovery path pattern is `projects/[^/]+/locations/[^/]+/pipelines/[^/]+`), so the value has the form `projects/{PROJECT_ID}/locations/{region}/pipelines/{PIPELINE_ID}`'),
    ('connectors', 'locations/global/settings}',
     'Corrected from the official docs (the Discovery text above is verbatim): the `Settings.name` description and the `name` path parameter of `connectors.projects.locations.global.updateSettings` give the format `projects/{project}/locations/global/settings}`; the path pattern of `name` is `^projects/[^/]+/locations/global/settings$` (no trailing `}`), so the value has the form `projects/{project}/locations/global/settings`'),
    # devops のスキーマ説明のコレクション名の単数形（schema_fmt_scan.py で検出）
    ('cloudbuild', '/connections/*/gitRepositoryLink/*',
     'Corrected from the official docs (the Discovery text above is verbatim): the `DeveloperConnectConfig.gitRepositoryLink` and `GitSourceRepository.developerConnect` descriptions give the format `projects/*/locations/*/connections/*/gitRepositoryLink/*`; the collection is `gitRepositoryLinks` (the developerconnect.v1 Discovery path pattern is `projects/[^/]+/locations/[^/]+/connections/[^/]+/gitRepositoryLinks/[^/]+`), so the value has the form `projects/*/locations/*/connections/*/gitRepositoryLinks/*`'),
    ('artifactregistry', '/repository//pythonPackages/',
     'Corrected from the official docs (the Discovery text above is verbatim): the `PythonPackage.name` description gives the format `projects//locations//repository//pythonPackages/` (placeholders dropped, see below); the collection is `repositories`, as in the example of the same description and the artifactregistry.v1 Discovery path pattern `projects/[^/]+/locations/[^/]+/repositories/[^/]+/pythonPackages/[^/]+`'),
    ('cloudchannel', 'preview the review, but do not post it',
     'The `validateOnly` description "Validate the request and preview the review, but do not post it." is the upstream Discovery text of a dry-run flag of '
     '`ProvisionCloudIdentityRequest`; it describes the API behavior and is not an instruction to the reader'),
    # beyondcorp.v1 Discovery（2026-11-14 取得）の securityGateways の name 説明が単数形のコレクション名と別リソース名を書いている
    ('beyondcorp', 'securityGateway/{security_gateway_id}',
     'Corrected from the official docs (the Discovery text above is verbatim): the `name` path parameters of `securityGateways.get` and `securityGateways.applications.get` '
     'are described with `.../securityGateway/{security_gateway_id}` (singular), and the `securityGateways.get` description calls the resource a "PartnerTenant"; '
     'the Discovery path patterns are `projects/[^/]+/locations/[^/]+/securityGateways/[^/]+` and `projects/[^/]+/locations/[^/]+/securityGateways/[^/]+/applications/[^/]+` '
     '(`securityGateways`, plural), and `securityGateways.get` returns a `GoogleCloudBeyondcorpSecuritygatewaysV1SecurityGateway`'),
    # privateca.v1 Discovery（2026-11-14 取得）の CertificateRevocationList.name の書式で区切りが欠けている
    ('privateca', 'caPools/*certificateAuthorities/*/ certificateRevocationLists/*',
     'Corrected from the official docs (the Discovery text above is verbatim): the `CertificateRevocationList` `name` format is written '
     '`projects/*/locations/*/caPools/*certificateAuthorities/*/ certificateRevocationLists/*` (no `/` after `caPools/*`, and a space before `certificateRevocationLists`); '
     'the Discovery path pattern of `certificateRevocationLists.patch` is '
     '`projects/[^/]+/locations/[^/]+/caPools/[^/]+/certificateAuthorities/[^/]+/certificateRevocationLists/[^/]+`'),
]
# BigQuery / Knowledge Catalog 系 API（2026-11-19）: Discovery がプレースホルダー（`<...>`・`[...]`）を落とした説明と、
# path pattern と合わないコレクション名。googleapis の proto（commit 5ce0245）で原文を確認した
REST_ERRATA += [
    ('datacatalog', re.compile(r'for the (?:organization|project) that `name` names'),
     'Corrected from the Discovery document: the organization and project routes of `retrieveEffectiveConfig` and `setConfig` share the descriptions '
     '"Retrieves the effective configuration related to the migration from Data Catalog to Dataplex Universal Catalog for a specific organization or project. If there is no specific configuration set for the resource, the setting is checked hierarchicahlly through the ancestors of the resource, starting from the resource itself." and '
     '"Sets the configuration related to the migration to Dataplex Universal Catalog for an organization or project.", and the `name` descriptions '
     '"Required. The resource whose effective config is being retrieved." and "Required. The organization or project whose config is being specified."; '
     'each route takes only the resource of its path pattern (`^organizations/[^/]+/locations/[^/]+$` or `^projects/[^/]+/locations/[^/]+$`), so the summaries and tables name that resource and point to the other route'),
    ('bigquery', re.compile(r'Dataset ID of the dataset to restore|of the table of the row access policy to (?:create|update)'),
     'Corrected from the Discovery document: the `datasetId` description of `bigquery.datasets.undelete` reads "Required. Dataset ID of dataset being deleted", and the `projectId` / `datasetId` / `tableId` descriptions of '
     '`bigquery.rowAccessPolicies.insert` and `.update` read "Required. Project ID of the table to get the row access policy." (likewise Dataset ID / Table ID), the text of `rowAccessPolicies.get`; '
     'the table describes the dataset to restore and the table of the row access policy to create or update'),
    ('bigqueryreservation', 'Resource name of the reservation to delete.',
     'Corrected from the Discovery document: the `name` description of `bigqueryreservation.projects.locations.reservations.delete` reads '
     '"Required. Resource name of the reservation to retrieve. E.g., `projects/myproject/locations/US/reservations/team1-prod`", the text of `reservations.get`; the table describes the reservation to delete'),
    ('bigqueryreservation', 'Deletes the reservation group that `name` names',
     'Corrected from the Discovery document: the `bigqueryreservation.projects.locations.reservationGroups.delete` description reads '
     '"Deletes a reservation. Returns `google.rpc.Code.FAILED_PRECONDITION` when reservation has assignments." and its `name` description reads '
     '"Required. Resource name of the reservation group to retrieve. E.g., `projects/myproject/locations/US/reservationGroups/team1-prod`"; '
     'the same text is in the proto (`DeleteReservationGroup`, `DeleteReservationGroupRequest`), where the description is the one of `DeleteReservation`. '
     'The path pattern `^projects/[^/]+/locations/[^/]+/reservationGroups/[^/]+$` names a reservation group, so the summary and the table describe deleting a reservation group; '
     'the `FAILED_PRECONDITION` condition of the original is stated for reservations and is not repeated for reservation groups '
     '(`google/cloud/bigquery/reservation/v1/reservation.proto`, ' + _GA5CE + 'google/cloud/bigquery/reservation/v1/reservation.proto, commit `5ce0245`, retrieved 2026-11-19)'),
    ('bigquery', re.compile(r'IAM permissions: requires (?:no specific IAM permission to use this method; results are filtered|the `bigquery\.(?:models|routines|tables)\.list`)'),
     'Corrected from the Discovery document: the `bigquery.datasets.list`, `models.list`, `routines.list` and `tables.list` descriptions also state legacy dataset-role requirements, '
     '"Lists all datasets in the specified project to which the user has been granted the READER dataset role." (datasets.list) and "Requires the READER dataset role." (models.list, routines.list, tables.list); '
     'the summaries above omit them and keep the "IAM Permissions" part of the same descriptions (roles such as `roles/bigquery.metadataViewer` contain these permissions without data access; see `references/iam/`)'),
    ('bigqueryreservation', 'the reservation that `resource` names',
     'Corrected from the Discovery document: the `getIamPolicy`, `setIamPolicy` and `testIamPermissions` methods of reservations and of reservation assignments share the descriptions '
     '"Supported resources are: - Reservations - ReservationAssignments" (getIamPolicy) or "Supported resources are: - Reservations" (setIamPolicy, testIamPermissions), and name the permissions '
     '`bigqueryreservation.reservations.getIamPolicy` and `bigqueryreservation.reservations.setIamPolicy`; the IAM roles reference lists these permissions as `bigquery.reservations.getIamPolicy` and '
     '`bigquery.reservations.setIamPolicy`, and lists no IAM-policy permissions for reservation assignments (`bigquery.reservationAssignments.*` has only create, delete, list and search). '
     'The summaries above name the resource that each route takes (from its path pattern)'),
    ('bigquery', 'IAM permissions: requires the `bigquery.jobs.get` permission on the job resource',
     'Corrected from the Discovery document: the `bigquery.jobs.get` and `bigquery.jobs.list` descriptions also state legacy project-role requirements, '
     '"Requires that you\'re the person who ran the job, or have the Is Owner project role." (jobs.get) and '
     '"Requires the Can View project role, or the Is Owner project role if you set the allUsers property." (jobs.list); '
     'the summaries above omit them and keep the "IAM Permissions" part of the same descriptions, whose permissions roles other than Owner also contain (see `references/iam/`)'),
    ('bigqueryreservation', 'The admin project and location of the capacity commitments',
     'Corrected from the Discovery document: the `parent` description of `capacityCommitments.create` and `.list` reads "Required. Resource name of the parent reservation. E.g., `projects/myproject/locations/US`"; '
     'the path pattern `^projects/[^/]+/locations/[^/]+$` and the example name a project and location, not a reservation, so the table describes the admin project and location'),
    ('bigquerydatatransfer', 'This account is not the credential that authenticates the PATCH request',
     'Corrected from the Discovery document: the `serviceAccountName` description of `transferConfigs.patch` is the text of `create`, '
     '"If this field is set, the transfer config will be created with this service account\'s credentials. ... Note that not all data sources support service account credentials when creating a transfer config."; '
     'the same text is in the proto (`UpdateTransferConfigRequest.service_account_name`, ' + _GA5CE + 'google/cloud/bigquery/datatransfer/v1/datatransfer.proto, commit `5ce0245`, retrieved 2026-11-19). '
     'Neither source states further how an update applies the service account credentials; the table quotes the `versionInfo` note of the same request and the `bq update` flag rule of the scheduled-queries guide'),
    ('bigquerydatatransfer', 'The resource name of the existing transfer config to update; this route takes',
     'Corrected from the Discovery document: the `name` description of `transferConfigs.patch` is the field description of `TransferConfig.name`, '
     '"Identifier. The resource name of the transfer config. Transfer config names have the form either `projects/{project_id}/locations/{region}/transferConfigs/{config_id}` or `projects/{project_id}/transferConfigs/{config_id}`, '
     'where `config_id` is usually a UUID, even though it is not guaranteed or required. The name is ignored when creating a transfer config."; '
     'in this method it is the required path variable that names the transfer config to update, so the table gives the form of each route and omits the create-only sentence'),
    ('bigquerydatatransfer', 'the former authorization-code procedure is omitted',
     'Shortened from the Discovery document: after "Use `version_info` instead.", the `authorizationCode` description of `transferConfigs.create` and `.patch` goes on to describe the former OAuth authorization-code procedure '
     '(when it was required and a URL to obtain the code); the table omits it because the description itself says the parameter is no longer used in any data sources. '
     '`version_info` is the proto field name; the REST query parameter is `versionInfo`'),
    ('bigquerydatatransfer', 'The name of the project and location resource in the form',
     'Corrected from the Discovery document: the `name` description of `bigquerydatatransfer.projects.locations.enrollDataSources` and `.unenrollDataSources` reads '
     '"Required. The name of the project resource in the form: `projects/{project_id}`", the same as the regionless `bigquerydatatransfer.projects.enrollDataSources`; '
     'their path pattern is `^projects/[^/]+/locations/[^/]+$`, so the table shows the form with the location'),
    # 2. datacatalog (v1 and v1beta1 documents both carry GoogleCloudDatacatalogV1ContactsPerson)
    ('datacatalog', 'in the format of `john.doe@xyz`',
     'Corrected from the source proto: the `email` formats of `GoogleCloudDatacatalogV1ContactsPerson` lost their angle-bracket parts in the Discovery document (the second format is empty and the third is shown as `John Doe`); '
     'the proto comment reads "Email of the person in the format of `john.doe@xyz`, `<john.doe@xyz>`, or `John Doe<john.doe@xyz>`." '
     '(`google/cloud/datacatalog/v1/datacatalog.proto`, ' + _GA5CE + 'google/cloud/datacatalog/v1/datacatalog.proto, commit `5ce0245`, retrieved 2026-11-19)'),
    # 4. bigquery StandardSqlDataType examples
    ('bigquery', 'type names restored from the source proto',
     'Corrected from the source proto: the type names of the examples in the `StandardSqlDataType` description lost their angle-bracket parameters in the Discovery document (shown as `ARRAY:`, `STRUCT>:` and `RANGE:`); '
     'the proto comment heads the examples with `ARRAY<STRING>:`, `STRUCT<x STRING, y ARRAY<DATE>>:` and `RANGE<DATE>:` (bullet markers omitted, backticks added) '
     '(`google/cloud/bigquery/v2/standard_sql.proto`, ' + _GA5CE + 'google/cloud/bigquery/v2/standard_sql.proto, commit `5ce0245`, retrieved 2026-11-19)'),
    # 5. bigquery ExternalCatalogTableOptions.connectionId
    ('bigquery', '`<project_id>.<location_id>.<connection_id>`',
     'Corrected from the source proto: the two `connectionId` formats of `ExternalCatalogTableOptions` (`..` and `projects//locations//connections/`) lost their placeholders in the Discovery document; '
     'the proto comment reads "The connection_id format must be either `<project_id>.<location_id>.<connection_id>` or `projects/<project_id>/locations/<location_id>/connections/<connection_id>`." '
     '(`google/cloud/bigquery/v2/external_catalog_table_options.proto`, ' + _GA5CE + 'google/cloud/bigquery/v2/external_catalog_table_options.proto, commit `5ce0245`, retrieved 2026-11-19)'),
    # 7. analyticshub BigtableConfig.table (Pub/Sub type embedded in the analyticshub document; source is google/pubsub/v1/pubsub.proto)
    ('analyticshub', '`projects/<project>/instances/<instance>/tables/<table>`',
     'Corrected from the source proto: the `table` format `projects//instances//tables/` of `BigtableConfig` (a Pub/Sub type in this document) lost its placeholders in the Discovery document; '
     'the proto comment reads "Values are of the form `projects/<project>/instances/<instance>/tables/<table>`." '
     '(`google/pubsub/v1/pubsub.proto`, ' + _GA5CE + 'google/pubsub/v1/pubsub.proto, commit `5ce0245`, retrieved 2026-11-19)'),
    # 8. analyticshub LinkedResource.linkedPubsubSubscription (collection repeated; the proto has the same text)
    ('analyticshub', 'the Discovery document repeats `subscriptions`',
     'Corrected from the official docs: the `LinkedResource.linkedPubsubSubscription` example `projects/subscriberproject/subscriptions/subscriptions/sub_id` repeats `subscriptions` '
     '(the proto comment in `google/cloud/bigquery/analyticshub/v1/analyticshub.proto` at googleapis commit `5ce0245` has the same text); a Pub/Sub subscription name has one `subscriptions` segment: '
     'the `GooglePubsubV1Subscription.name` description in the analyticshub.v1 Discovery document gives the format `projects/{project}/subscriptions/{sub}`, and the pubsub.v1 Discovery path pattern is `projects/[^/]+/subscriptions/[^/]+`'),
    # 9. dataplex GoogleCloudDataplexV1Partition.location
    ('dataplex', 'Or projects//datasets//tables/',
     'Corrected from the source proto: the BigQuery form `projects//datasets//tables/` in the `location` description of `GoogleCloudDataplexV1Partition` lost its placeholders in the Discovery document; '
     'the proto comment reads "for example, `gs://bucket/path/to/entity/key1=value1/key2=value2`. Or `projects/<project_id>/datasets/<dataset_id>/tables/<table_id>`" '
     '(`google/cloud/dataplex/v1/metadata.proto`, ' + _GA5CE + 'google/cloud/dataplex/v1/metadata.proto, commit `5ce0245`, retrieved 2026-11-19)'),
    # 11. dataplex lakes.tasks.delete / lakes.tasks.jobs.cancel (singular collections; the proto has the same text)
    ('dataplex', '/lakes/{lake_id}/task/{task_id}',
     'Corrected from the official docs (the Discovery text above is verbatim): the `name` descriptions of `dataplex.projects.locations.lakes.tasks.delete` and `dataplex.projects.locations.lakes.tasks.jobs.cancel` give '
     '`projects/{project_number}/locations/{location_id}/lakes/{lake_id}/task/{task_id}` and `.../lakes/{lake_id}/task/{task_id}/job/{job_id}` (singular; the proto comments in `google/cloud/dataplex/v1/service.proto` at googleapis commit `5ce0245` have the same text); '
     'the Discovery path patterns are `projects/[^/]+/locations/[^/]+/lakes/[^/]+/tasks/[^/]+` and `projects/[^/]+/locations/[^/]+/lakes/[^/]+/tasks/[^/]+/jobs/[^/]+` (`tasks` and `jobs`, plural), '
     'so the names have the forms `projects/{project_number}/locations/{location_id}/lakes/{lake_id}/tasks/{task_id}` and `projects/{project_number}/locations/{location_id}/lakes/{lake_id}/tasks/{task_id}/jobs/{job_id}`, as in `tasks.run` and `tasks.jobs.get`'),
    # 12. bigquerydatatransfer TransferRunBrief.run (no proto source in googleapis at 5ce0245)
    ('bigquerydatatransfer', 'corrected from `/run/{run}`',
     'Corrected from the official docs: the `TransferRunBrief.run` description gives the format `projects/{project}/locations/{location}/transferConfigs/{transfer_config}/run/{run}`; '
     'the collection is `runs` (the bigquerydatatransfer.v1 Discovery path pattern of `projects.locations.transferConfigs.runs.get` is `projects/[^/]+/locations/[^/]+/transferConfigs/[^/]+/runs/[^/]+`), '
     'so the value has the form `projects/{project}/locations/{location}/transferConfigs/{transfer_config}/runs/{run}`'),
    # N1. analyticshub NoWrapper.writeMetadata (Pub/Sub type; the analyticshub copy of pubsub.proto has the comment)
    ('analyticshub', '`x-goog-pubsub-<KEY>:<VAL>`',
     'Corrected from the source proto: the header formats in the `writeMetadata` description of `NoWrapper` (`x-goog-pubsub-:` and `:`) lost their placeholders in the Discovery document; '
     'the proto comment reads "When true, writes the Pub/Sub message metadata to `x-goog-pubsub-<KEY>:<VAL>` headers of the HTTP request. Writes the Pub/Sub message attributes to `<KEY>:<VAL>` headers of the HTTP request." '
     '(`google/cloud/bigquery/analyticshub/v1/pubsub.proto`, ' + _GA5CE + 'google/cloud/bigquery/analyticshub/v1/pubsub.proto, commit `5ce0245`, retrieved 2026-11-19)'),
    # N2. analyticshub JavaScriptUDF.code (JSDoc types and the function name lost)
    ('analyticshub', 'angle-bracket parts restored from the source proto, see Notes',
     'Corrected from the source proto: the signature in the `code` description of `JavaScriptUDF` lost its angle-bracket parts in the Discovery document (`{(Object)>|null)}`, `{(Object)>}`, `{Object}` and `function (message, metadata)`); '
     'the proto comment reads `@return {(Object<string, (string | Object<string, string>)>|null)}`, `\'attributes\' : {Object<string, string>}`, '
     '`@param  {(Object<string, (string | Object<string, string>)>} Pub/Sub`, `@param  {Object<string, any>} metadata` and `function <function_name>(message, metadata) {` (backticks added). '
     'The first `@param` type in the proto has an unmatched opening parenthesis (`{(Object<...>)>}` with no closing `)`); the table drops that `(` so that the type expression is balanced, `{Object<string, (string | Object<string, string>)>}` '
     '(`google/cloud/bigquery/analyticshub/v1/pubsub.proto`, ' + _GA5CE + 'google/cloud/bigquery/analyticshub/v1/pubsub.proto, commit `5ce0245`, retrieved 2026-11-19)'),
    # N3. bigquery BigtableColumn / BigtableColumnFamily (placeholders and a bracket expression lost)
    ('bigquery', '`<family field name>.<column field name>` field',
     'Corrected from the source proto: in the `BigtableColumn` and `BigtableColumnFamily` descriptions the Discovery document lost the family field name placeholders (shown as `.` and `.Column`) and the bracket expressions of the identifier pattern (shown as `a-zA-Z*`); '
     'the proto comments read "exposed as `<family field name>.<column field name>` field" (`BigtableColumn.qualifier_encoded`), "can be accessed as `<family field name>.<column field name>`" and "the `<family field name>.Column` field" (`BigtableColumnFamily.columns`, where Discovery shows `.Column`) '
     'and "does not match `[a-zA-Z][a-zA-Z0-9_]*`" (`qualifier_encoded` and `field_name`; backticks added) '
     '(`google/cloud/bigquery/v2/external_data_config.proto`, ' + _GA5CE + 'google/cloud/bigquery/v2/external_data_config.proto, commit `5ce0245`, retrieved 2026-11-19)'),
    # N4. bigquery Explanation.featureName
    ('bigquery', '`<column_name>.<encoded_feature_name>`',
     'Corrected from the source proto: the feature name format `.` in the `featureName` description of `Explanation` lost its placeholders in the Discovery document; '
     'the proto comment reads "For non-numerical features, will be formatted like `<column_name>.<encoded_feature_name>`." '
     '(`google/cloud/bigquery/v2/model.proto`, ' + _GA5CE + 'google/cloud/bigquery/v2/model.proto, commit `5ce0245`, retrieved 2026-11-19)'),
    # N5. bigqueryconnection CloudResourceProperties / SparkProperties serviceAccountId
    ('bigqueryconnection', '`<service-1234>@gcp-sa-bigquery-cloudresource',
     'Corrected from the source proto: the service account formats in the `serviceAccountId` descriptions of `CloudResourceProperties` (`@gcp-sa-bigquery-cloudresource.iam.gserviceaccount.com`) and `SparkProperties` '
     '(`bqcx--@gcp-sa-bigquery-consp.iam.gserviceaccount.com`) lost their placeholders in the Discovery document; the proto comments read "The account ID is in the form of: `<service-1234>@gcp-sa-bigquery-cloudresource.iam.gserviceaccount.com`" '
     'and "The account ID is in the form of: `bqcx-<projectnumber>-<uniqueid>@gcp-sa-bigquery-consp.iam.gserviceaccount.com`" (backticks added) '
     '(`google/cloud/bigquery/connection/v1/connection.proto`, ' + _GA5CE + 'google/cloud/bigquery/connection/v1/connection.proto, commit `5ce0245`, retrieved 2026-11-19)'),
    # N6. dataplex searchEntries scope
    ('dataplex', 'It must either be organizations/ or projects/.',
     'Corrected from the source proto: the `scope` forms `organizations/` and `projects/` of `dataplex.projects.locations.searchEntries` lost their placeholders in the Discovery document; '
     'the proto comment reads "It must either be `organizations/<org_id>` or `projects/<project_ref>`." '
     '(`google/cloud/dataplex/v1/catalog.proto`, ' + _GA5CE + 'google/cloud/dataplex/v1/catalog.proto, commit `5ce0245`, retrieved 2026-11-19)'),
    # N7. dataplex aspectKeys (entries.patch parameter, UpdateEntryRequest and ModifyEntryRequest fields)
    ('dataplex', 'syntaxes: - matches an aspect of the given type and empty path.',
     'Corrected from the source proto: the `aspectKeys` syntaxes (the `entries.patch` parameter and the `GoogleCloudDataplexV1UpdateEntryRequest` / `GoogleCloudDataplexV1ModifyEntryRequest` fields) lost the aspect type placeholder in the Discovery document, '
     'so the first syntax is empty and the next ones are shown as `@path` and `@*`, and the path format is shown as `Schema.`; the proto comments read "`<aspect_type_reference>` - matches an aspect of the given type and empty path.", '
     '"`<aspect_type_reference>@path` - matches an aspect of the given type and specified path. For example, to attach an aspect to a field that is specified by the `schema` aspect, the path should have the format `Schema.<field_name>`." '
     'and "`<aspect_type_reference>@*` - matches aspects of the given type for all paths." '
     '(`google/cloud/dataplex/v1/catalog.proto`, ' + _GA5CE + 'google/cloud/dataplex/v1/catalog.proto, commit `5ce0245`, retrieved 2026-11-19)'),
    # N8. dataplex GoogleCloudDataplexV1StorageFormat.mimeType
    ('dataplex', 'text/csv text/ image/',
     'Corrected from the source proto: the supported value `text/` in the `mimeType` description of `GoogleCloudDataplexV1StorageFormat` lost its placeholder in the Discovery document; '
     'the proto comment lists `text/<subtypes>` (backticks added) between `text/csv` and `image/{image subtype}` '
     '(`google/cloud/dataplex/v1/metadata.proto`, ' + _GA5CE + 'google/cloud/dataplex/v1/metadata.proto, commit `5ce0245`, retrieved 2026-11-19)'),
]

# 同じ Pub/Sub の型（BigtableConfig / JavaScriptUDF / NoWrapper）は pubsub 自身の Discovery でも同じく欠けているため、pubsub にも同じ訂正を出す
REST_ERRATA += [('pubsub', tg, nt.replace(' (a Pub/Sub type in this document)', '')) for api, tg, nt in list(REST_ERRATA)
                if api == 'analyticshub' and any(k in nt for k in ('`BigtableConfig`', '`JavaScriptUDF`', '`NoWrapper`'))]

def dep_notes(onpage, meths):
    """このページのメソッドのうち、Discovery で deprecated のもの・説明で非推奨化を告知しているものを Notes にまとめる。"""
    flag = [mid for mid in onpage if meths[mid]['m'].get('deprecated')]
    told = [mid for mid in onpage if mid not in flag and re.search(r'deprecat', meths[mid]['m'].get('description') or '', re.I)]
    n = []
    if flag: n.append('- Deprecated methods (`deprecated: true` in Discovery): ' + ', '.join(f'`{x}`' for x in flag) + '. Avoid them in new code.')
    # 説明に deprecat を含むだけのメソッド（イメージの deprecation status を扱う images.deprecate 等）もあるため、メソッド自体の非推奨とは断定しない
    if told: n.append('- Methods whose description mentions deprecation (this can be about the method itself or about the deprecation status of the resources it handles, '
                      'such as deprecated images; these methods are not marked `deprecated: true` in Discovery): ' + ', '.join(f'`{x}`' for x in told)
                      + '; read the method description above to see which applies and whether it names a replacement.')
    return n

REST_ERRATA += [
    ('discoveryengine', 'which names `CreateBookRequest`',
     'Corrected from the Discovery document: the `parent` description of `siteSearchEngine.targetSites.batchCreate` says "The parent field in the CreateBookRequest messages must either be empty or match this field.", '
     'but the `requests` field of `BatchCreateTargetSitesRequest` is an array of `CreateTargetSiteRequest` (v1, v1beta and v1alpha), and no `CreateBookRequest` type exists in these Discovery documents'),
    ('discoveryengine', 'which says "for which to import denylist entries"',
     'Corrected from the Discovery document: the `parent` description of `suggestionDenyListEntries.purge` says "The parent data store resource name for which to import denylist entries.", '
     'but the method description is "Permanently deletes all SuggestionDenyListEntry for a DataStore.", so `parent` names the data store whose entries are deleted; the import wording is copied from `suggestionDenyListEntries.import`'),
    ('discoveryengine', 'Gets a single Chunk: the chunk that `name` names',
     'Corrected from the Discovery document: the `chunks.get` description says "Gets a Document.", but the response is `GoogleCloudDiscoveryengineV1alphaChunk` and the `name` path pattern ends in `/documents/[^/]+/chunks/[^/]+$` (v1alpha), so the method gets one chunk of a document'),
    ('discoveryengine', 'Lists all Authorizations in the location that `parent` names',
     'Corrected from the Discovery document: the `authorizations.list` description says "Lists all Authorizations under an Engine.", but its `parent` is "Format: `projects/{project}/locations/{location}`" with the path pattern `^projects/[^/]+/locations/[^/]+$` (v1alpha), which names a location, not an engine'),
]
REST_ERRATA += [
    ('*', 'The generic example `projects/example/locations/-` of the text is omitted',
     'Shortened from the Discovery document: the `returnPartialSuccess` description of the `operations.list` methods marked "The generic example `projects/example/locations/-` of the text is omitted" is the common `google.longrunning` text, which says "This can only be `true` when reading across collections. For example, when `parent` is set to `"projects/example/locations/-"`." '
     'On those routes the example value does not match the method\'s `flatPath` (the form of `name` in the table), so it does not fit the route, and neither the Discovery document nor the official docs used here say whether these routes support reading across collections; '
     'leave `returnPartialSuccess` unset there unless the product documentation says otherwise (the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise")'),
    ('*', 'is the common `google.longrunning` text; whether this API supports `-`',
     'Not confirmed: the `returnPartialSuccess` description of the `operations.list` methods marked "is the common `google.longrunning` text" keeps the example `projects/example/locations/-` because it matches the method\'s `flatPath`, but the example comes from the common `google.longrunning` text, and neither the Discovery document nor the official docs used here say whether this API supports `-` in place of a location; '
     'the text itself says the field "will result in an `UNIMPLEMENTED` error if set unless explicitly documented otherwise"'),
]
REST_ERRATA += [
    ('*', 'which gives the resource-name format of another route',
     'Shortened from the Discovery document: the path variables marked "Shortened from the Discovery description, which gives the resource-name format of another route" have a description whose resource-name format is that of another route of the API; '
     'the table omits that format and shows the format from the method\'s `flatPath`, which is the route that the method\'s URL takes. '
     'The original descriptions are in the Discovery documents under Source'),
    ('*', ', not this method (see Notes).',
     'Clarified from the Discovery document: where a path variable\'s description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method\'s `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); '
     'substituting such a form into this method\'s URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method'),
]
REST_ERRATA += [
    # #1238 の Codex P0: purge の説明が存在しない list メソッドで事前確認するよう案内している
    ('discoveryengine', 'which also says it lists the products under the parent branch',
     'Corrected from the Discovery document: the `filter` description of the `controls.list` methods reads "Supported features: * List all the products under the parent branch if filter is unset. Currently this field is unsupported.", text that describes product listing, while these methods list the controls of the data store or engine in `parent`; the table keeps only that the field is unsupported'),
    ('discoveryengine', 'which shows two quoted strings',
     'Corrected from the Discovery document: the `orderBy` example of the `conversations.list` methods reads `"update_time desc" "create_time"`, while the text asks for a comma-separated list; the table gives the single value `update_time desc,create_time`'),
    ('discoveryengine', 'and send `version: 3` and the `etag` from that response (added; see Notes)',
     'Added to the Discovery document: the `setIamPolicy` descriptions do not say that the request replaces the existing policy. The official guide says "The `setIamPolicy` method replaces the existing policy. To avoid removing existing permissions, your request must include all the policy bindings you want to retain, in addition to any new or modified bindings." '
     'and, for the `getIamPolicy` response, "Copy the `etag` value from the response. This value is required to update the IAM policy." (https://docs.cloud.google.com/gemini/enterprise/docs/iam-policy-for-apps , retrieved 2026-11-21; see `gemini-enterprise-agents-admin/iam-policy-for-apps.md`). '
     'For conditions, this Discovery document says for `options.requestedPolicyVersion` "Requests for policies with any conditional role bindings must specify version 3." and for `GoogleIamV1Policy.version` "Any operation that affects conditional role bindings must specify version `3`." '
     'and "If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost."'),
    ('discoveryengine', 'send it in the `X-Goog-Api-Key` header (or the `key` query parameter)',
     'Added to the Discovery document: the `searchLite` entries list only OAuth scopes. The official guide calls `searchLite` with `?key=API_KEY` (https://docs.cloud.google.com/generative-ai-app-builder/docs/preview-search-results , retrieved 2026-11-21), and the Google Cloud system parameters page maps the `key` URL query parameter to the `X-Goog-Api-Key` HTTP header '
     '(https://docs.cloud.google.com/apis/docs/system-parameters , retrieved 2026-11-22; see `search-query-results/preview-search-results.md`)'),
    ('discoveryengine', 'The JavaScript pixel authenticates this method with an API key',
     'Added to the Discovery document: the `userEvents.collect` entries list only OAuth scopes. The official guide says "An API key is required if you use a JavaScript pixel to collect user events from users\' browsers." and creates that key "for calls to the `userEvents.collect` method" '
     '(https://docs.cloud.google.com/generative-ai-app-builder/docs/record-user-events , retrieved 2026-11-21; see `user-events-autocomplete/record-user-events.md`)'),
    ('discoveryengine', 'which gives `projects/{project_id_or_number}`; see Notes)',
     'Corrected from the Discovery document: `name` of `discoveryengine.projects.locations.provision` is described as "Required. Full resource name of a Project, such as `projects/{project_id_or_number}`.", the text of `discoveryengine.projects.provision`, '
     'but its path pattern is `^projects/[^/]+/locations/[^/]+$`; a project name alone would expand the URL template `v1/{+name}:provision` to the project-level route'),
    ('discoveryengine', 'and the Engine example of the Discovery text belong to',
     'The `servingConfig` description of the `dataStores.servingConfigs.recommend` methods ends with "One default serving config is created along with your recommendation engine creation. The engine ID is used as the ID of the default serving config. For example, for Engine `projects/*/locations/global/collections/*/engines/my-engine`, you can use `projects/*/locations/global/collections/*/engines/my-engine/servingConfigs/my-engine` for your RecommendationService.Recommend requests.", the rule and example of the `engines` route; on the `dataStores` routes, `servingConfig` is a serving config under the data store (see the format from the `flatPath`)'),
    ('discoveryengine', 'which says "to get"; see Notes)',
     'Corrected from the Discovery document: `name` of the `conversations.converse` methods is described as "Required. The resource name of the Conversation to get.", '
     'but these methods (`POST .../conversations/*:converse`) converse in the conversation that `name` names; getting a conversation is `conversations.get`'),
    ('discoveryengine', 'holds at most 100 names, chosen at random, so do not judge the scope',
     'Corrected from the Discovery document: the `documents.purge` descriptions say "To get a list of the Documents to be deleted, set PurgeDocumentsRequest.force to false.", '
     'but the `PurgeDocumentsResponse` schema (v1, v1beta and v1alpha) describes `purgeSample` as "A sample of document names that will be deleted. Only populated if `force` is set to false. A max of 100 names will be returned and the names are chosen at random." '
     'and `purgeCount` as "The total count of documents purged as a result of the operation."'),
    ('discoveryengine', "not the Discovery document's `default_serving_config` (corrected; see Notes)",
     'Corrected from the Discovery document: the `servingConfig` descriptions of the `engines.servingConfigs` methods give examples ending in `servingConfigs/default_serving_config`, '
     'while the official serving configs page says "For search apps, the default serving config\'s ID is `default_search`." (https://docs.cloud.google.com/generative-ai-app-builder/docs/serving-configs , retrieved 2026-11-21; see `agent-search-overview-setup/serving-configs.md`). '
     'The Engine example in these descriptions is shown with `default_search` on this page; for a search app created with the defaults, use `servingConfigs/default_search`, or the ID of a serving config you created'),
    ('discoveryengine', 'A sentence on the action type, copied from `controls.patch`, is omitted',
     'Corrected from the Discovery document: the descriptions of the `conversations.patch` and `sessions.patch` methods read "Updates a Conversation. Conversation action type cannot be changed. ..." and "Updates a Session. Session action type cannot be changed. ...", the sentence of `controls.patch` ("Control action type cannot be changed.") with the resource name changed; '
     'the `Conversation` and `Session` schemas have no action type, so that sentence is omitted on this page'),
    ('discoveryengine', 'which gives `tasks/{task_id}`; see Notes)',
     'Corrected from the Discovery document: `parent` of `a2a.v1.tasks.pushNotificationConfigs.create` is described as "Required. The parent task resource for this config. Format: tasks/{task_id}", '
     'but its path pattern is `^tasks/[^/]+/pushNotificationConfigs$` and the URL template `{+tenant}/a2a/v1/{+parent}` adds no `/pushNotificationConfigs`, so the value in the URL is `tasks/TASK_ID/pushNotificationConfigs` (the route\'s `flatPath` ends in `/a2a/v1/tasks/{tasksId}/pushNotificationConfigs`)'),
    ('discoveryengine', 'whose two formats, under `collections/`, belong to other routes; see Notes)',
     'Shortened from the Discovery document: the `name` description of `discoveryengine.projects.locations.dataStores.conversations.patch` reads "Immutable. Fully qualified name `projects/{project}/locations/global/collections/{collection}/dataStore/*/conversations/*` or `projects/{project}/locations/global/collections/{collection}/engines/*/conversations/*`."; '
     'both formats contain `collections/` and so are names of other routes, not of this route, whose `flatPath` has no `collections/`; the table gives the format from the method\'s `flatPath`. '
     'The first format writes the collection as `dataStore`, a typo in the Discovery document: the route `discoveryengine.projects.locations.collections.dataStores.conversations.patch` takes `projects/{project}/locations/global/collections/{collection}/dataStores/*/conversations/*` (plural `dataStores`; its path pattern is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/dataStores/[^/]+/conversations/[^/]+$`), '
     'and the second belongs to `discoveryengine.projects.locations.collections.engines.conversations.patch`'),
    ('discoveryengine', 'which says "the catalog under which the events are created"',
     'Corrected from the Discovery document: the `parent` description of the `userEvents.purge` methods reads "Required. The resource name of the catalog under which the events are created."; the method deletes the user events of the data store named by `parent`, and the same description gives a `dataStores/{dataStore}` format, '
     'so the table calls it the data store whose user events are deleted'),
    ('discoveryengine', 'which says "branch"; see Notes)',
     'Corrected from the Discovery document: the `parent` descriptions corrected for the word "branch" read "The parent branch resource name, such as ..."; the example that follows names a location (`projects/{project}/locations/{location}`) or a UserStore (`.../userStores/{user_store_id}`), not a branch, so the table names that resource'),
    ('discoveryengine', 'which writes `dataStore`; see Notes)',
     'Corrected from the Discovery document: the `name` description of the `conversations.patch` methods gives `projects/{project}/locations/global/collections/{collection}/dataStore/*/conversations/*`; the collection is `dataStores` '
     '(the path pattern of `discoveryengine.projects.locations.collections.dataStores.conversations.patch` is `^projects/[^/]+/locations/[^/]+/collections/[^/]+/dataStores/[^/]+/conversations/[^/]+$`)'),
    ('discoveryengine', 'for this route it is not documented (see Notes)',
     'The `name` description of `discoveryengine.projects.locations.collections.engines.conversations.converse` is the text of the `dataStores` route: "Format: `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/conversations/{conversation_id}`. '
     'Use `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/conversations/-` to activate auto session mode, which automatically creates a new conversation inside a ConverseConversation session." '
     'Its path pattern (`.../engines/[^/]+/conversations/[^/]+$`) accepts `-` as the conversation ID, but no Discovery document says that `-` starts auto session mode on the Engine route; use the `dataStores` route for the documented procedure'),
    ('discoveryengine', 'which says "Optional tenant"; see Notes)',
     'Corrected from the Discovery document: `tenant` of the `a2a.v1` methods is described as "Optional tenant, provided as a path parameter.", but it is a path parameter marked `required` whose `{+tenant}` is part of every URL template of these methods, so a request without it does not match the route'),
    ('discoveryengine', 'which names a data store; see Notes)',
     'Corrected from the Discovery document: on the `discoveryengine.projects.locations.collections.engines.*` routes, some method descriptions ("by their parent DataStore", "linked to this dataStore") and `parent` descriptions ("parent data store", "The data store resource name") name a data store, '
     'but the `flatPath` of `parent` on these routes ends in `/engines/{enginesId}`, so `parent` is an Engine (`projects/{project}/locations/{location}/collections/{collection}/engines/{engine}`). A data store name in their text belongs to the `dataStores` routes of the same methods'),
    ('discoveryengine', 'which says "data store"; see Notes), in the format of',
     'Corrected from the Discovery document: the `parent` description of `collections.list` reads "The parent data store resource name, in the format of `projects/{project}/locations/{location}`.", while its path pattern is `^projects/[^/]+/locations/[^/]+$`: `parent` is a location, not a data store'),
    ('discoveryengine', 'whose examples are `state_filter = ...` expressions with unbalanced quotes',
     'Corrected from the Discovery document: `stateFilter` of `alphaEvolvePrograms.list` is a query parameter of type string with the enum values `PROGRAM_STATE_UNSPECIFIED`, `INITIALIZED`, `GENERATING`, `EVALUATING` and `COMPLETED`, '
     'but its description gives the examples "state_filter = \\\'COMPLETED\\\'" "state_filter = \\\'INITIALIZED\\\' OR "state_filter = \\\'EVALUATING\\\'" (quoted as in the document), expressions whose quotes do not pair; the table asks for one enum value'),
    ('discoveryengine', 'which splits the name into two quoted strings',
     'Corrected from the Discovery document: in the `filter` description of the `sessions.list` methods, the `collaborative_project` example reads `"projects/123/locations/global/collections/default_collection/engines/" "default_engine/collaborative_projects/cp1"`, which splits one resource name into two quoted strings; '
     'the table joins them into one quoted resource name'),
    # #1238 の Codex P1: 患者フィルタのメソッドは healthcare data store 専用で、Agent Search for healthcare は廃止予定
    ('discoveryengine', 'must be a healthcare data store',
     'Deprecated: the patient filter methods marked "must be a healthcare data store" (`addPatientFilter`, `deletePatientFilter`, `removePatientFilter`, `replacePatientFilter`) need a healthcare data store, and "Agent Search for healthcare is deprecated and won\'t be available after May 15, 2027." '
     '(https://docs.cloud.google.com/generative-ai-app-builder/docs/prepare-data , retrieved 2026-11-21); do not adopt them in new implementations'),
    ('discoveryengine', 'no `userEvents.list` method exists to test the filter first',
     'Corrected from the Discovery document: the `userEvents.purge` description says "To test a filter, use the list command first.", but the `discoveryengine` Discovery documents (v1, v1beta, v1alpha) define no `userEvents.list` method '
     '(the `userEvents` methods are `collect`, `import`, `purge` and `write`), and the `force` field of `PurgeUserEventsRequest` is "currently not supported. Purge user event requests will permanently delete all purgeable events.", '
     'so a filter cannot be tested this way before the purge. Confirm the project, data store and time range in `filter`, and try the purge in a disposable project on a narrow time range first (see `references/user-events-autocomplete/manage-user-events.md`)'),
    # #1238 の Codex P1: Discovery の endpoints（.rep.）とは別に、us / eu のマルチリージョンのホストがある
    ('discoveryengine', 'https://discoveryengine.googleapis.com/v1',
     'Multi-region hosts (from the official docs, not in the Discovery documents): resources in the `us` or `eu` multi-region are reached through `us-discoveryengine.googleapis.com` or `eu-discoveryengine.googleapis.com`, with `locations/us` or `locations/eu` in the path, '
     'and `global` resources through `discoveryengine.googleapis.com` (the official streamAssist page, https://docs.cloud.google.com/gemini/enterprise/docs/invoke-agent-streamassist: "The multi-region for both the hostname and resource path (`global`, `us`, or `eu`). '
     'If your app resides in the `global` location, omit the location prefix from the hostname (`discoveryengine.googleapis.com`)."). The `us-` host is written out in the official CMEK examples; the `eu-` host is the same form with `eu`. '
     'These multi-region hosts are separate from the regional endpoint form `discoveryengine.LOCATION.rep.googleapis.com` that the Discovery document lists'),
]

# 生成に使った Discovery document の版（`_/tools/gcp/data/discovery/*.json` の 537 件は、取得日 2026-11-14 時点で
# google-api-python-client のタグ v2.202.0 の同梱ファイルと git blob が一致することを確認済み。#1238 の Codex P1）
DISC_PIN = ('google-api-python-client', 'v2.204.1', 'e891d4cc165f399f9f2619e4ad62095154e634a7')

def disc_pin(name, used, revs):
    """Notes の 1 行目に、生成元の Discovery document のファイル・タグ・commit と各版の revision を出す。"""
    pk, tag, sha = DISC_PIN
    return (f'byte-identical to `googleapiclient/discovery_cache/documents/{name}.<version>.json` in {pk} {tag}, commit `{sha[:7]}`, '
            # 公式エンドポイントは同じ URL のまま更新されるので、型の照合先として版ごとの commit 固定ファイルを示す（#1251 の Codex P1）
            'use these pinned files for type lookups: '
            + ', '.join(f'{v} (revision {revs.get(v)}) https://github.com/googleapis/{pk}/blob/{sha}/googleapiclient/discovery_cache/documents/{name}.{v}.json' for v in used))


def endpoint_notes(d, name, page_docs=None):
    """Discovery の endpoints（リージョナル / ロケーション別エンドポイント）を Notes 1 行にする。メソッドの URL は rootUrl（グローバル）のみを示すため。
    URL 中のロケーションを LOCATION に置き換えた形でまとめ、形ごとの description（Regional / Locational Endpoint）とロケーションを示す。
    page_docs はそのページのメソッドが属する版の Discovery document。根拠の版と置き換えの対象を一致させる（#1251 の Codex P2）。"""
    page_docs = page_docs or [d]
    d = page_docs[0]
    eps = d.get('endpoints') or []
    if not eps: return []
    _epset = lambda x: sorted((e.get('endpointUrl', ''), e.get('location', '')) for e in x.get('endpoints') or [])
    _same_eps = all(_epset(x) == _epset(d) for x in page_docs)
    groups = {}  # 形 -> (description の集合, ロケーションの集合)
    for e in eps:
        u, l = e.get('endpointUrl', ''), e.get('location', '')
        form = re.sub(r'(?<=[/.])' + re.escape(l) + r'(?=[.-])', 'LOCATION', u) if l else u
        g = groups.setdefault(form, (set(), set()))
        if e.get('description'): g[0].add(e['description'])
        if l: g[1].add(l)
    q = lambda xs: ', '.join(f'`{x}`' for x in sorted(xs))
    same = len({frozenset(g[1]) for g in groups.values()}) == 1
    parts = [f'`{f}`' + (f' ({", ".join(sorted(g[0]))})' if g[0] else '') + ('' if same else f' for LOCATION in {q(g[1])}') for f, g in groups.items()]
    head = parts[0] if len(parts) == 1 else ', '.join(parts[:-1]) + ' and ' + parts[-1]
    tail = f', for LOCATION in {q(next(iter(groups.values()))[1])}' if same else ''
    n = len(eps)
    if len(page_docs) > 1 and _same_eps:
        _vs = ', '.join(f'{x.get("version")} revision {x.get("revision")}' for x in page_docs)
        _src = f'the Discovery documents (`{name}` {_vs}) each list'
        _scope = ''
    else:
        _src = f'the Discovery document (`{name}` {d.get("version")}, revision {d.get("revision")}) also lists'
        # 版で一覧が違うときは、確認した版のメソッドにだけ置き換えを案内する
        _scope = '' if len(page_docs) == 1 else f' This applies to `{d.get("version")}` only; for another version, use the `endpoints` of its pinned Discovery document.'
    return [f'- Regional endpoints: {_src} {n} endpoint{"s" if n != 1 else ""} '
            f'of the form {head}{tail}. The method URLs above use the global host `{d.get("rootUrl")}`; to send a request through one of these endpoints, '
            f'replace the host with the endpoint for the resource\'s location (for example `{eps[0].get("endpointUrl")}`) and keep the path.{_scope}']

REST_ERRATA += [
    ('analyticshub', 'analyticshub.projects.locations.dataExchanges.queryTemplates.create',
     'Corrected from the Discovery document: the `parent` parameter of `analyticshub.projects.locations.dataExchanges.queryTemplates.create` and the `name` parameter of `analyticshub.projects.locations.dataExchanges.queryTemplates.get` are both described as "The parent resource path of the QueryTemplate" with an example that ends in the template ID (`create`: "Required. The parent resource path of the QueryTemplate. e.g. `projects/myproject/locations/us/dataExchanges/123/queryTemplates/myQueryTemplate`."; `get`: the same sentence with `myqueryTemplate`). The table cells for these two parameters are replaced with corrected descriptions. '
     'Their path patterns in the same document differ: `parent` of `create` is the data exchange (`^projects/[^/]+/locations/[^/]+/dataExchanges/[^/]+$`, for example `projects/myproject/locations/us/dataExchanges/123`), and the new template ID goes in the query parameter `queryTemplateId`; '
     '`name` of `get` is the full name of the template (`^projects/[^/]+/locations/[^/]+/dataExchanges/[^/]+/queryTemplates/[^/]+$`), as for `approve`, `delete` and `submit`'),
]

REST_ERRATA += [
    ('analyticshub', 'analyticshub.projects.locations.dataExchanges.listings.subscribe',
     "Corrected from the Discovery document: the description of `analyticshub.projects.locations.dataExchanges.listings.subscribe` is \"Subscribes to a listing. Currently, with Analytics Hub, you can create listings that reference only BigQuery datasets. Upon subscription to a listing for a BigQuery dataset, Analytics Hub creates a linked dataset in the subscriber's project.\" and is replaced on this page, because it says that listings can reference only BigQuery datasets, "
     'but its request type `SubscribeListingRequest` in the v1 document has both `destinationDataset` ("Input only. BigQuery destination dataset to create for the subscriber.") and `destinationPubsubSubscription` ("Input only. Destination Pub/Sub subscription to create for the subscriber."), '
     'and [analytics-hub-introduction.md](../../sharing-analytics-hub/analytics-hub-introduction.md) says that subscribing to a listing with a shared Pub/Sub topic creates a linked Pub/Sub subscription in the subscriber project. '
     'Subscribing to a listing for a BigQuery dataset creates a linked dataset; subscribing to a listing for a Pub/Sub topic creates a linked Pub/Sub subscription. '
     'This applies to v1 only: the v1beta1 `SubscribeListingRequest` has only `destinationDataset`, so the v1beta1 method subscribes only to listings for a BigQuery dataset'),
]

REST_ERRATA += [
    ('biglake', 'biglake.projects.catalogs.namespaces.getIamPolicy',
     'Corrected from the Discovery document: the descriptions of `biglake.projects.catalogs.namespaces.getIamPolicy` and `.setIamPolicy` say "the specified Catalog" / "the specified catalog", and those of `biglake.projects.catalogs.namespaces.tables.getIamPolicy` and `.setIamPolicy` say the same, '
     'but the path pattern of `resource` is `^projects/[^/]+/catalogs/[^/]+/namespaces/[^/]+$` for the namespace methods and `^projects/[^/]+/catalogs/[^/]+/namespaces/[^/]+/tables/[^/]+$` for the table methods, '
     'so they get and set the policy of the namespace (`projects/PROJECT/catalogs/CATALOG/namespaces/NAMESPACE`) and of the table (`projects/PROJECT/catalogs/CATALOG/namespaces/NAMESPACE/tables/TABLE`), as the `testIamPermissions` methods of the same resources say ("the specified namespace", "the specified table"). '
     'For the catalog itself, use `biglake.projects.catalogs.getIamPolicy` and `.setIamPolicy`, whose `resource` pattern is `^projects/[^/]+/catalogs/[^/]+$`. The descriptions of these four methods are replaced on this page'),
]

REST_ERRATA += [
    ('datalineage', 'processOpenLineageRunEvent',
     'The request body of `datalineage.projects.locations.processOpenLineageRunEvent` is the OpenLineage run event itself: the Discovery document gives it no named type (an object with any fields), '
     'and the source proto maps the body to the field `open_lineage` ("Required. OpenLineage message following OpenLineage format: https://github.com/OpenLineage/OpenLineage/blob/main/spec/OpenLineage.json", a `google.protobuf.Struct`; '
     '`body: "open_lineage"` in `ProcessOpenLineageRunEvent`, ' + _GA5CE + 'google/cloud/datacatalog/lineage/v1/lineage.proto, commit `5ce0245`, retrieved 2026-11-19). '
     'An example request with `eventTime`, `eventType`, `run`, `job`, `inputs` and `outputs` is in [open-lineage.md](../../data-lineage/open-lineage.md)'),
]
REST_ERRATA += [
    ('analyticshub', 'analyticshub.projects.locations.dataExchanges.listings.listSubscriptions',
     'Corrected from the Discovery document: `analyticshub.projects.locations.dataExchanges.listSubscriptions` and `analyticshub.projects.locations.dataExchanges.listings.listSubscriptions` '
     'share the URL template `v1/{+resource}:listSubscriptions`, the description "Lists all subscriptions on a given Data Exchange or Listing." and the `resource` description '
     '"Required. Resource name of the requested target. This resource may be either a Listing or a DataExchange. e.g. projects/123/locations/us/dataExchanges/456 OR e.g. projects/123/locations/us/dataExchanges/456/listings/789". '
     'Their `resource` path patterns differ (`^projects/[^/]+/locations/[^/]+/dataExchanges/[^/]+$` and `^projects/[^/]+/locations/[^/]+/dataExchanges/[^/]+/listings/[^/]+$`), '
     'so on this page each method\'s description and `resource` example are limited to the resource its pattern accepts.'),
]
REST_ERRATA += [
    ('analyticshub', 'analyticshub.projects.locations.subscriptions.refresh',
     '`analyticshub.projects.locations.dataExchanges.subscribe`, `analyticshub.projects.locations.subscriptions.delete` and `analyticshub.projects.locations.subscriptions.refresh` return a long-running `Operation`. '
     'The Discovery documents of this API define no `operations` resource, so this page lists no method that gets the operation. The returned `Operation` is its state at the time of the response: if `done` is `true`, either `error` or `response` is set; if `done` is `false`, the operation is still in progress, and the methods on this page and that first response alone cannot confirm that it finished or failed '
     '(official reference: https://docs.cloud.google.com/bigquery/docs/reference/analytics-hub/rest/v1/Operation , retrieved 2026-11-20)'),
]

# (メソッド ID の接頭辞, 説明の誤った一文, 置き換え)。#1238 の Codex P0: purge の説明が存在しない list で事前確認するよう案内している
DESC_SUB = [
    # #1239 の Codex P1 / P2: force=false で返るのは最大 100 件のサンプル（説明の文そのものを置き換える）
    ('discoveryengine.', 'To get a list of the Documents to be deleted, set PurgeDocumentsRequest.force to false.',
     'With PurgeDocumentsRequest.force set to false, the result lists only a sample: `purgeSample` in `PurgeDocumentsResponse` holds at most 100 names, chosen at random, so do not judge the scope of the deletion from it alone (corrected; see Notes).'),
    # #1239 の Codex P1: conversations / sessions の patch が controls.patch の action type の文を流用している
    ('discoveryengine.', 'Conversation action type cannot be changed. ', ''),
    ('discoveryengine.', 'Session action type cannot be changed. ', ''),
    ('discoveryengine.', 'To test a filter, use the list command first.',
     'The deletion cannot be undone, and no `userEvents.list` method exists to test the filter first: before the call, confirm the project, the data store in `parent` and the time range in `filter` (corrected from the Discovery document; see Notes).'),
]

# (メソッド ID の正規表現, 説明の後ろに足す文)。#1238 の Codex P1: setIamPolicy の置き換えと userEvents.collect の API キー認証
DESC_ADD = [
    # #1252 の Codex P1: 型定義の `analysisConfig` を選ぶと更新が拒否される（公式の analysis-rule ページ）
    (r'contactcenterinsights\.projects\.locations\.updateSettings$',
     'CX Insights denies updates to the old analysis configuration settings (`analysisConfig` in `Settings`) and disregards that configuration in favor of analysis rules; use `analysis-rule.md` in the insights-ingest-analysis category instead (see Notes).'),
    (r'discoveryengine\..*\.(?:conversations|sessions)\.patch$',
     'A sentence on the action type, copied from `controls.patch`, is omitted (corrected from the Discovery document; see Notes).'),
    (r'discoveryengine\..*\.setIamPolicy$',
     'The `policy` sent replaces the whole existing policy: get it first with the matching `getIamPolicy` and `options.requestedPolicyVersion=3`, keep every binding to retain with its `condition`, and send `version: 3` and the `etag` from that response (added; see Notes).'),
    # #1238 の Codex P2: searchLite は API キーで呼べるが、Discovery は OAuth スコープだけを載せる
    (r'discoveryengine\..*\.searchLite$',
     'With an API key, send it in the `X-Goog-Api-Key` header (or the `key` query parameter); the OAuth scopes listed below apply to OAuth calls (added; see Notes and `search-query-results/preview-search-results.md`).'),
    (r'discoveryengine\..*\.userEvents\.collect$',
     'The JavaScript pixel authenticates this method with an API key, not with the OAuth scopes listed below (added; see Notes and `user-events-autocomplete/record-user-events.md`).'),
]

REST_ERRATA += [
    ('ces', 'is deprecated in favor of `disable_barge_in_control`',
     'REST JSON name of the replacement of `BargeInConfig.disableBargeIn`: `ChannelProfile.disableBargeInControl` (`disable_barge_in_control` in the description)'),
    ('ces', 'If not set, Source.Live will be applied by default. Will be deprecated in favor of',
     'Source inconsistency: for `ces.projects.locations.apps.conversations.list` (v1 and v1beta, revision 20261016), `source` says "If not set, Source.Live will be applied by default. Will be deprecated in favor of `sources` field." '
     'and `sources` says "If not set, all available sources will be applied by default." Neither the Discovery documents nor the source proto (`google/cloud/ces/v1/agent_service.proto` and its `v1beta` counterpart, googleapis commit `5ce0245`) '
     'says which default applies when both are omitted, or which wins when both are set, so set `sources` explicitly and leave out `source`. On this method `source` is announced as deprecated but is not marked `deprecated: true`. '
     'The `source` parameter of `conversations.get` and `conversations.delete` is `deprecated: true` in v1 and v1beta, with no replacement stated'),
    ('ces', 'Deprecated: Use evaluation_filter and evaluation_run_filter instead.',
     'Deprecated: `filter` of `ces.projects.locations.apps.evaluations.list` (the method is in v1beta only; `deprecated: true`) says "Deprecated: Use evaluation_filter and evaluation_run_filter instead."; '
     'the REST query parameters are `evaluationFilter` and `evaluationRunFilter`'),
    # #1251 の Codex P2: SSE の指定は Discovery に無く、公式の A2A ガイドの呼び出し例にだけある
    ('ces', 'To enable streaming individual text chunks directly from the model',
     '`ces.projects.locations.apps.sessions.streamRunSession`: the official A2A guide (https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/a2a-protocol) '
     'calls this method with `?alt=sse` and `Accept: text/event-stream`, although the `alt` enum in the Discovery documents lists only `json`, `media` and `proto`. '
     '`enable_text_streaming` in the description is the JSON field `config.enableTextStreaming` (`SessionConfig`). The full request is on `a2a-pass-through.md` in the cx-agent-studio-tools category'),
    ('contactcenterinsights', '(method name corrected; see Notes)',
     'Corrected from the Discovery document: the `pageToken` descriptions of `assessments.list` and `authorizedViews.search` name another method (`ListAssessmentRules` and `ListAuthorizedViews`); '
     'their responses are `GoogleCloudContactcenterinsightsV1ListAssessmentsResponse` and `GoogleCloudContactcenterinsightsV1SearchAuthorizedViewsResponse`, so pass the `nextPageToken` of the previous response of the same method'),
    ('contactcenterinsights', 'Lists the AuthorizedViews under the AuthorizedViewSet',
     'Corrected from the Discovery document: the descriptions of `authorizedViews.list` and `authorizedViews.search` read "List AuthorizedViewSets" and "SearchAuthorizedViewSets", '
     'but their paths end in `/authorizedViews` and `/authorizedViews:search` and their responses are `GoogleCloudContactcenterinsightsV1ListAuthorizedViewsResponse` and `GoogleCloudContactcenterinsightsV1SearchAuthorizedViewsResponse`'),
    ('contactcenterinsights', 'CX Insights denies updates to the old analysis configuration settings',
     'Added from the official docs: `updateSettings` is limited by this note on the analysis rules page (https://docs.cloud.google.com/gemini-enterprise-cx/insights/analysis-rule): '
     '"CX Insights denies any updates to the old analysis configuration settings, and that configuration is disregarded in favor of the analysis rules."'),
    ('contactcenterinsights', 'the existing feedback labels to',
     'Corrected from the Discovery document: the `parent` descriptions of `bulkDeleteFeedbackLabels` and `bulkDownloadFeedbackLabels` (location and dataset routes) read "The parent resource for new feedback labels", the same text as `bulkUploadFeedbackLabels`. These two methods act on existing labels, so the table says so'),
    ('contactcenterinsights', 'backticks corrected',
     'Corrected from the Discovery document: the `filter` description of `qaQuestionTags.list` puts a closing backtick after the `revision_id` text and opens the last code span before `qa_question_id` without closing it after the name. The table encloses only each field name'),
    ('contactcenterinsights', 'The result scope of this route is not documented',
     'Source inconsistency: the Discovery descriptions of `datasets.listAllFeedbackLabels` ("List all feedback labels by project number.", "The parent resource of all feedback labels per project.", "A filter to reduce results to a specific subset in the entire project.") are those of `projects.locations.listAllFeedbackLabels`, but its `flatPath` ends in `/datasets/{datasetsId}`. '
     'The public v1 proto at googleapis commit `2ebce05` defines only the location route, so the result scope of the dataset route is not confirmed and the table omits the project wording. For a project-wide list, use the location route'),
    ('contactcenterinsights', 'the pattern accepts 1-63 characters, while the text says 4-64',
     'Source inconsistency: the descriptions of `assessmentRuleId`, `authorizedViewId`, `authorizedViewSetId` and `dashboardId` say the value "should be 4-64 characters" and give the regular expression `^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$`, which accepts 1-63 characters. '
     'The public v1 proto at googleapis commit `2ebce05` does not contain this expression, so the limit that the server enforces is not confirmed. An ID of 4-63 characters that matches the expression satisfies both statements; check the length separately if you reuse the expression for validation'),
    ('contactcenteraiplatform', 'an API implementer note on the Create RPC is omitted',
     'Shortened from the Discovery document: the `contactCenterId` description of `contactCenters.create` reads "Required. Id of the requesting object If auto-generating Id server-side, remove this field and contact_center_id from the method_signature of Create RPC". '
     'The second sentence is a note for whoever implements the API, so the table keeps only "Required." The Discovery `required` flag is not set on this parameter and `googleapis/googleapis` has no proto for this API, '
     'so whether the server accepts a request without it is not confirmed'),
    ('contactcenteraiplatform', 'this description both requires a mask and describes omitting it',
     'Source inconsistency: the Discovery description of `updateMask` on `contactCenters.patch` starts with "Required." and also says "If the user does not provide a mask then all fields will be overwritten." '
     'The Discovery document does not say which applies, and `googleapis/googleapis` has no proto for this API, so this page keeps the text and tells you to send a mask'),
    ('*', 'In the REST URL, send each path in lowerCamelCase',
     'Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` '
     '(tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": '
     '"In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions."'),
    ('contactcenterinsights', 'placeholders restored from the `flatPath`',
     'Corrected from the Discovery document: the `parent` description of the `create` methods marked "placeholders restored from the `flatPath`" reads "Format: `projects//locations/` or `projects//locations/`", with the placeholders dropped; the table shows the form of each method\'s `flatPath`'),
    # #1251 の Codex P2: 表は URL に入れる値を先に示すので、Discovery の原文と実例の場所はここに残す
    ('ces', 'Resource name in the URL, required on this route',
     '`tenant` of the A2A methods: the Discovery description is "Optional. Opaque routing identifier. Must match the `tenant` value from the selected `AgentInterface` in the Agent Card when that field is set."; '
     'the table states the URL use first because these routes contain `{+tenant}`. A `message:send` request with the app resource name in the URL is on `a2a-protocol.md` in the cx-agent-studio-tools category'),
    # #1251 の Codex P2: 同じ説明の前半はデータセットの ID と述べており、末尾だけ別リソースに読める（表は PARAM_SUB で訂正）
    # トリガーは PARAM_SUB の適用後の本文に当てるので、訂正後の文言にする
    ('ces', 'automatically assigned for the evaluation dataset (corrected; see Notes)',
     'Corrected from the Discovery document: `evaluationDatasetId` of `ces.projects.locations.apps.evaluationDatasets.create` (v1beta) says "If not provided, a unique ID will be automatically assigned for the evaluation."; '
     'the same description says this ID becomes the final component of the evaluation dataset\'s resource name, so the table says "evaluation dataset"'),
]

# 生の HTTP 例はリクエストの形式を示すだけなので、token の扱いまで含む実行例の場所を API ごとに示す（#1251 の Codex P2）
# REST ページの Base URL の直後に足す、ホストとリソースのロケーションの対応（#1252 の Codex P0。出典は regionalization.md）
BASE_URL_NOTE = {
    'contactcenterinsights': 'With this global host, the resource location in the URL is `us-central1`; for a regional instance, change both the host and the location as listed on `regionalization.md` in the insights-quality-export-access category. ',
}

EX_RUN_NOTE = {
    'ces': 'This block shows the HTTP form only. To run it, copy the whole subshell of the curl example on `api-access.md` in the cx-agent-studio-deploy-evaluate-access category, keeping `set +x`, `set +a`, `unset TOKEN`, the token command and `curl -q --fail-with-body`, and change only the HTTP method, the URL and the request body (remove `-d` and `Content-Type` for a method without a body)',
    # Insights のグローバルホストのロケーションは `global` ではなく `us-central1`（regionalization.md。#1252 の Codex P1）
    'contactcenterinsights': 'This block shows the HTTP form only. To run it from a shell, start from the REST example under "Create an analysis" on `create-analyze-conversation-api.md` in the insights-ingest-analysis category: keep `set +x`, `set +a`, `unset TOKEN`, the token command and `curl -q --fail-with-body`, change the HTTP method, the URL and the request body (remove `-d` and `Content-Type` for a method without a body), and replace its response check with one for this method. With the global host shown here, `LOCATION` is `us-central1`; for a regional instance, change both the host and `LOCATION` as listed on `regionalization.md` in the insights-quality-export-access category',
    'contactcenteraiplatform': 'This block shows the HTTP form only and is not a runnable command. The guides have no curl example for this API; to call it from a shell, use the token handling of the curl example on `api-access.md` in the cx-agent-studio-deploy-evaluate-access category (`set +x`, `set +a`, `unset TOKEN`, the token command and `curl -q --fail-with-body`), and change the HTTP method and the URL. This `GET` has no request body, so remove `-d @request.json` and the `Content-Type` header',
}

# (メソッド ID の接頭辞, パラメータ, 説明の誤った一文, 置き換え)。原文は REST_ERRATA の Notes に残す（#1238 の Codex P1）
PARAM_SUB = [
    # 接頭辞は正規表現（re.match）
    (r'ces\..*\.evaluationDatasets\.create$', 'evaluationDatasetId', 'automatically assigned for the evaluation.', 'automatically assigned for the evaluation dataset (corrected; see Notes).'),
    # #1252 の Codex P1: データセットのルートの parent / filter がプロジェクト全体を対象と読める（原文は REST_ERRATA）
    (r'contactcenterinsights\.projects\.locations\.datasets\.listAllFeedbackLabels$', 'parent',
     'The parent resource of all feedback labels per project.', 'The dataset that this route names (the text on a project is omitted; see Notes).'),
    (r'contactcenterinsights\.projects\.locations\.datasets\.listAllFeedbackLabels$', 'filter',
     'A filter to reduce results to a specific subset in the entire project.', 'A filter to reduce results to a specific subset (the text on the entire project is omitted; see Notes).'),
    # #1252 の Codex P2: フィルタ項目のバッククォートの位置がずれている（原文は Discovery）
    (r'contactcenterinsights\.projects\.locations\.qaQuestionTags\.list$', 'filter',
     'to list tags for` * `qa_question_id - id of the question to list tags for`',
     'to list tags for * `qa_question_id` - id of the question to list tags for (backticks corrected; see Notes)'),
    # #1252 の Codex P2: 削除・ダウンロードの parent が bulkUpload の「新規ラベルの親」の文のまま（原文は REST_ERRATA）
    (r'contactcenterinsights\.projects\.locations(?:\.datasets)?\.bulkDeleteFeedbackLabels$', 'parent',
     'The parent resource for new feedback labels.', 'The parent resource of the existing feedback labels to delete (corrected; see Notes).'),
    (r'contactcenterinsights\.projects\.locations(?:\.datasets)?\.bulkDownloadFeedbackLabels$', 'parent',
     'The parent resource for new feedback labels.', 'The parent resource of the existing feedback labels to download (corrected; see Notes).'),
    # #1252 の Codex P2: 必須の ID の説明に API 実装者向けのメモが残り、省略できると読める（原文は REST_ERRATA）
    (r'contactcenteraiplatform\..*\.contactCenters\.create$', 'contactCenterId',
     'Id of the requesting object If auto-generating Id server-side, remove this field and contact_center_id from the method_signature of Create RPC',
     'Id of the requesting object; send it in the request (an API implementer note on the Create RPC is omitted; see Notes).'),
    # #1252 の Codex P1: pageToken の説明が別メソッド（ルール一覧・list）のレスポンスを名指ししている（原文は REST_ERRATA）
    (r'contactcenterinsights\..*\.assessments\.list$', 'pageToken',
     'The value returned by the last `ListAssessmentRulesResponse`; indicates that this is a continuation of a prior `ListAssessmentRules` call',
     'The value returned by the last `ListAssessmentsResponse`; indicates that this is a continuation of a prior `ListAssessments` call (method name corrected; see Notes)'),
    (r'contactcenterinsights\..*\.authorizedViews\.search$', 'pageToken',
     'The value returned by the last `ListAuthorizedViewsResponse`. This value indicates that this is a continuation of a prior `ListAuthorizedViews` call',
     'The value returned by the last `SearchAuthorizedViewsResponse`. This value indicates that this is a continuation of a prior `SearchAuthorizedViews` call (method name corrected; see Notes)'),
    # #1252 の Codex P1: Discovery がプレースホルダーを落とし、同じ `projects//locations/` が 2 回並ぶ（原文は REST_ERRATA）
    (r'contactcenterinsights\..*\.create$', 'parent', 'Format: `projects//locations/` or `projects//locations/`',
     'Format: `projects/{project}/locations/{location}` (placeholders restored from the `flatPath`; see Notes).'),
    # #1251 の Codex P2: A2A の tenant は URL では必須のリソース名で、任意なのは Agent Card 側のフィールド。URL に入れる値を先に示す（原文は REST_ERRATA）
    (r'ces\..*\.(?:message\.(?:send|stream)|getExtendedAgentCard)$', 'tenant', 'Optional. Opaque routing identifier. Must match the `tenant` value from the selected `AgentInterface` in the Agent Card when that field is set.',
     'Resource name in the URL, required on this route (format below). When the selected `AgentInterface` in the Agent Card sets `tenant`, this value must match it (see Notes).'),
    # #1251 の Codex P2: SSE の指定は Discovery に無く Notes にしか書けないので、組み立てる場所である表から Notes へ導く
    (r'ces\..*\.sessions\.streamRunSession$', 'session', '`projects/{project}/locations/{location}/apps/{app}/sessions/{session}`',
     '`projects/{project}/locations/{location}/apps/{app}/sessions/{session}`. For SSE, add `?alt=sse` and the header `Accept: text/event-stream` (from the official A2A guide, not the Discovery `alt` enum; see the `streamRunSession` line in Notes).'),
    # #1239 の Codex P0: pushNotificationConfigs.create の parent はコレクション名まで含む / conversations.patch の別ルートが単数形
    (r'discoveryengine\..*\.tasks\.pushNotificationConfigs\.create$', 'parent', 'Required. The parent task resource for this config. Format: tasks/{task_id}',
     'Required. The parent task resource for this config, written with the collection: `tasks/{task_id}/pushNotificationConfigs` (the path pattern of `parent` is `^tasks/[^/]+/pushNotificationConfigs$`; corrected from the Discovery document, which gives `tasks/{task_id}`; see Notes).'),
    # #1239 の Codex P1: Engine ルートの converse は自動セッションの文が dataStores ルートのもの（説明から外し PARAM_ADD で案内する）
    (r'discoveryengine\.projects\.locations\.(?:collections\.engines|dataStores)\.conversations\.converse$', 'name', ' Use `projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store_id}/conversations/-` to activate auto session mode, which automatically creates a new conversation inside a ConverseConversation session.', ''),
    # #1240 の Codex P1: ロケーション単位の provision の name / P2: dataStores の recommend の Engine 例は別ルート
    (r'discoveryengine\.projects\.locations\.provision$', 'name', 'Required. Full resource name of a Project, such as `projects/{project_id_or_number}`.',
     'Required. Full resource name of a location of a Project, such as `projects/{project_id_or_number}/locations/{location}` (corrected from the Discovery document, which gives `projects/{project_id_or_number}`; see Notes).'),
    (r'discoveryengine\..*\.dataStores\.servingConfigs\.recommend$', 'servingConfig', 'One default serving config is created along with your recommendation engine creation. The engine ID is used as the ID of the default serving config. For example, for Engine `projects/*/locations/global/collections/*/engines/my-engine`, you can use `projects/*/locations/global/collections/*/engines/my-engine/servingConfigs/my-engine` for your RecommendationService.Recommend requests.',
     '. Give a serving config that exists under the data store; the default serving config rule (the engine ID as its ID) and the Engine example of the Discovery text belong to `discoveryengine.projects.locations.collections.engines.servingConfigs.recommend` (shortened; see Notes).'),
    # #1240 の Codex P0: Follows pattern の書式がバッククォートなしで、別ルート（collections.dataStores）の検出から漏れる
    (r'discoveryengine\.', 'parent', 'Follows pattern projects/*/locations/*/collections/*/dataStores/*.', 'Follows pattern `projects/*/locations/*/collections/*/dataStores/*`.'),
    # #1239 の Codex P1: converse の name は「取得する」会話ではなく対話に使う会話
    (r'discoveryengine\..*\.conversations\.converse$', 'name', 'Required. The resource name of the Conversation to get.',
     'Required. The resource name of the Conversation to converse in (corrected from the Discovery document, which says "to get"; see Notes).'),
    # #1240 の Codex P2: collections の無いルートでは説明の 2 書式がどちらも別ルートで、切り取ると「Fully qualified name ... or.」が残る
    (r'discoveryengine\.projects\.locations\.dataStores\.conversations\.patch$', 'name',
     'Fully qualified name `projects/{project}/locations/global/collections/{collection}/dataStore/*/conversations/*` or `projects/{project}/locations/global/collections/{collection}/engines/*/conversations/*`.',
     'Fully qualified name of the conversation (shortened from the Discovery document, whose two formats, under `collections/`, belong to other routes; see Notes).'),
    # #1240 の Codex P1: purge の parent は削除対象のデータストア / P2: 一覧の parent を branch と呼ぶ（実際は location・UserStore）
    (r'discoveryengine\..*\.userEvents\.purge$', 'parent', 'The resource name of the catalog under which the events are created.',
     'The resource name of the data store whose user events are deleted (corrected from the Discovery document, which says "the catalog under which the events are created"; see Notes).'),
    (r'discoveryengine\.', 'parent', 'The parent branch resource name, such as `projects/{project}/locations/{location}`.',
     'The parent location resource name (corrected from the Discovery document, which says "branch"; see Notes), such as `projects/{project}/locations/{location}`.'),
    (r'discoveryengine\.', 'parent', 'The parent branch resource name, such as `projects/{project}/locations/{location}/userStores/{user_store_id}`.',
     'The parent UserStore resource name (corrected from the Discovery document, which says "branch"; see Notes), such as `projects/{project}/locations/{location}/userStores/{user_store_id}`.'),
    (r'discoveryengine\..*\.conversations\.patch$', 'name', '`projects/{project}/locations/global/collections/{collection}/dataStore/*/conversations/*`',
     '`projects/{project}/locations/global/collections/{collection}/dataStores/*/conversations/*` (corrected from the Discovery document, which writes `dataStore`; see Notes)'),
    # #1239 の Codex P1: A2A ルートの tenant は URL テンプレートの必須の path 変数
    (r'discoveryengine\..*\.a2a\.v1\.', 'tenant', 'Optional tenant, provided as a path parameter.',
     'The tenant, provided as a path parameter: required on these routes, whose URL templates contain `{+tenant}` (corrected from the Discovery document, which says "Optional tenant"; see Notes).'),
    # #1239 の Codex P1: collections.list の parent はロケーション / alphaEvolvePrograms.list の stateFilter は列挙値だが例が式
    (r'discoveryengine\..*\.collections\.list$', 'parent', 'The parent data store resource name, in the format of',
     'The parent location resource name (corrected from the Discovery document, which says "data store"; see Notes), in the format of'),
    (r'discoveryengine\..*\.alphaEvolvePrograms\.list$', 'stateFilter', r'''Examples: "state_filter = \'COMPLETED\'" "state_filter = \'INITIALIZED\' OR "state_filter = \'EVALUATING\'"''',
     'Send one of the values listed below, for example `stateFilter=COMPLETED` (corrected from the Discovery document, whose examples are `state_filter = ...` expressions with unbalanced quotes; see Notes).'),
    (r'discoveryengine\.', 'parent', 'The parent field in the CreateBookRequest messages must either be empty or match this field.',
     'The `parent` field in the `CreateTargetSiteRequest` messages of `requests` must either be empty or match this field (corrected from the Discovery document, which names `CreateBookRequest`; see Notes).'),
    # import と purge の parent は同じ文（import 側は正しい）なので、purge だけを直す（#1238 の Codex P0）
    (r'discoveryengine\..*\.suggestionDenyListEntries\.purge$', 'parent', 'The parent data store resource name for which to import denylist entries.',
     'The data store whose suggestion denylist entries are all permanently deleted (corrected from the Discovery document, which says "for which to import denylist entries"; see Notes).'),
    # #1238 の Codex P1: controls.list の filter が商品一覧の説明を流用している / conversations.list の orderBy 例にカンマが無い
    (r'discoveryengine\..*\.controls\.list$', 'filter', 'Supported features: * List all the products under the parent branch if filter is unset. Currently this field is unsupported.',
     'Currently this field is unsupported; omit it (corrected from the Discovery document, which also says it lists the products under the parent branch; see Notes).'),
    (r'discoveryengine\..*\.conversations\.list$', 'orderBy', 'Example: "update_time desc" "create_time"',
     'Example: `update_time desc,create_time` (corrected from the Discovery document, which shows two quoted strings; see Notes)'),
    # #1238 の Codex P1: sessions.list の filter 例がリソース名を 2 つの引用文字列に分けている
    (r'discoveryengine\.', 'filter', '`collaborative_project = "projects/123/locations/global/collections/default_collection/engines/" "default_engine/collaborative_projects/cp1"`',
     '`collaborative_project = "projects/123/locations/global/collections/default_collection/engines/default_engine/collaborative_projects/cp1"` (corrected from the Discovery document, which splits the name into two quoted strings; see Notes)'),
]

# (メソッド ID の正規表現, パラメータ, 説明の後ろに足す文)。#1239 の Codex P1: Engine ルートの converse は自動セッションの値が説明から落ちる
PARAM_ADD = [
    # #1252 の Codex P0: 「Required」と「省略すると全フィールドを上書き」が同じ説明に並ぶ（公開 proto が無く、どちらが正かは確認できない）
    (r'contactcenteraiplatform\..*\.contactCenters\.patch$', 'updateMask',
     'Send a mask that names only the fields to change: this description both requires a mask and describes omitting it (source inconsistency; see Notes).'),
    # #1252 の Codex P1: 説明の「4-64 文字」と正規表現（1〜63 文字を受理）が食い違う（公開 proto にこの式は無い）
    *[(rf'contactcenterinsights\..*\.{_res}\.create$', _pn,
       'Send an ID of 4-63 characters that matches the pattern: the pattern accepts 1-63 characters, while the text says 4-64 (source inconsistency; see Notes).')
      for _res, _pn in (('assessmentRules', 'assessmentRuleId'), ('authorizedViews', 'authorizedViewId'),
                        ('authorizedViewSets', 'authorizedViewSetId'), ('dashboards', 'dashboardId'))],
    (r'discoveryengine\.projects\.locations\.(?:collections\.engines|dataStores)\.conversations\.converse$', 'name',
     'Auto session mode (a `name` ending in `/conversations/-`) is documented only for the `dataStores` route (`discoveryengine.projects.locations.collections.dataStores.conversations.converse`); for this route it is not documented (see Notes).'),
]

# HTTP 例の LOCATION を置き換えるときに Host も変わる API（#1239 の Codex P1: マルチリージョンのホスト）
EX_HOST_NOTE = {
    'discoveryengine': 'For a `us` or `eu` resource, send the request to `https://us-discoveryengine.googleapis.com` or `https://eu-discoveryengine.googleapis.com` (connect to that host and set `Host` to it) with `locations/us` or `locations/eu` in the path (Notes)',
}

# Discovery の説明が誤っているメソッドに、説明の直後へ置く訂正行（根拠は REST_ERRATA の Notes に書く）
METHOD_CORR = {
    # #1405 の Codex P0: updateDataset の説明が存在しない権限名（documentai.googleapis.com/datasets.update）を挙げ、プロセッサ作成ができると書く
    'documentai.projects.locations.processors.updateDataset': 'Updates metadata associated with a dataset. This method requires the `documentai.datasets.update` permission on the project (in `roles/documentai.admin` and `roles/documentai.editor`), which is highly privileged.',
    # #1252 の Codex P0 / P1: データセットのルートの説明がプロジェクト全体のルートと同じ文（公開 proto はロケーションのルートのみで、結果の範囲は未確認）
    'contactcenterinsights.projects.locations.datasets.listAllFeedbackLabels': 'Lists feedback labels through the route whose `parent` names a dataset. The result scope of this route is not documented; for a project-wide list, use `contactcenterinsights.projects.locations.listAllFeedbackLabels`.',
    # #1252 の Codex P0: authorizedViews の list / search の説明が親リソース（AuthorizedViewSets）を名指ししている
    'contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.list': 'Lists the AuthorizedViews under the AuthorizedViewSet that `parent` names.',
    'contactcenterinsights.projects.locations.authorizedViewSets.authorizedViews.search': 'Searches the AuthorizedViews under the AuthorizedViewSet that `parent` names.',
    # #1238 の Codex P0: chunks.get の説明が documents.get の文（「Gets a Document.」）のまま
    'discoveryengine.projects.locations.collections.dataStores.branches.documents.chunks.get': 'Gets a single Chunk: the chunk that `name` names (`projects/{project}/locations/{location}/collections/{collection}/dataStores/{data_store}/branches/{branch}/documents/{document}/chunks/{chunk}`, from the path pattern), not the whole Document.',
    'discoveryengine.projects.locations.dataStores.branches.documents.chunks.get': 'Gets a single Chunk: the chunk that `name` names (`projects/{project}/locations/{location}/dataStores/{data_store}/branches/{branch}/documents/{document}/chunks/{chunk}`, from the path pattern), not the whole Document.',
    'discoveryengine.projects.locations.authorizations.list': 'Lists all Authorizations in the location that `parent` names (`projects/{project}/locations/{location}`, from the path pattern).',
    'datacatalog.organizations.locations.retrieveEffectiveConfig': 'Retrieves the effective configuration related to the migration from Data Catalog to Dataplex Universal Catalog for the organization that `name` names (`organizations/{organization}/locations/{location}`, from the path pattern); for a project, use `datacatalog.projects.locations.retrieveEffectiveConfig`. If there is no specific configuration set for the resource, the setting is checked hierarchically through the ancestors of the resource, starting from the resource itself.',
    'datacatalog.organizations.locations.setConfig': 'Sets the configuration related to the migration to Dataplex Universal Catalog for the organization that `name` names (`organizations/{organization}/locations/{location}`, from the path pattern); for a project, use `datacatalog.projects.locations.setConfig`.',
    'datacatalog.projects.locations.retrieveEffectiveConfig': 'Retrieves the effective configuration related to the migration from Data Catalog to Dataplex Universal Catalog for the project that `name` names (`projects/{project}/locations/{location}`, from the path pattern); for an organization, use `datacatalog.organizations.locations.retrieveEffectiveConfig`. If there is no specific configuration set for the resource, the setting is checked hierarchically through the ancestors of the resource, starting from the resource itself.',
    'datacatalog.projects.locations.setConfig': 'Sets the configuration related to the migration to Dataplex Universal Catalog for the project that `name` names (`projects/{project}/locations/{location}`, from the path pattern); for an organization, use `datacatalog.organizations.locations.setConfig`.',
    'bigqueryreservation.projects.locations.reservationGroups.delete': 'Deletes the reservation group that `name` names (`projects/{project}/locations/{location}/reservationGroups/{reservationGroup}`, from the path pattern). For a reservation, use `bigqueryreservation.projects.locations.reservations.delete`. The failure conditions of deleting a reservation group are not documented in the Discovery document or the proto (see Notes).',
    'bigquery.datasets.list': 'Lists all datasets in the specified project. IAM permissions: requires no specific IAM permission to use this method; results are filtered to only include datasets on which the caller has the `bigquery.datasets.get` permission.',
    'bigquery.models.list': 'Lists all models in the specified dataset. After retrieving the list of models, you can get information about a particular model by calling the models.get method. IAM permissions: requires the `bigquery.models.list` permission on the dataset.',
    'bigquery.routines.list': 'Lists all routines in the specified dataset. IAM permissions: requires the `bigquery.routines.list` permission on the dataset.',
    'bigquery.tables.list': 'Lists all tables in the specified dataset. IAM permissions: requires the `bigquery.tables.list` permission on the dataset.',
    'bigqueryreservation.projects.locations.reservations.getIamPolicy': "Gets the access control policy of the reservation that `resource` names (`projects/{project}/locations/{location}/reservations/{reservation}`, from the path pattern). May return: a `NOT_FOUND` error if the resource doesn't exist or you don't have the permission to view it; an empty policy if the resource exists but doesn't have a set policy. IAM permission: `bigquery.reservations.getIamPolicy`.",
    'bigqueryreservation.projects.locations.reservations.setIamPolicy': 'Sets the access control policy of the reservation that `resource` names (`projects/{project}/locations/{location}/reservations/{reservation}`, from the path pattern). Replaces any existing policy. IAM permission: `bigquery.reservations.setIamPolicy`.',
    'bigqueryreservation.projects.locations.reservations.assignments.getIamPolicy': "Gets the access control policy of the reservation assignment that `resource` names (`projects/{project}/locations/{location}/reservations/{reservation}/assignments/{assignment}`, from the path pattern). May return: a `NOT_FOUND` error if the resource doesn't exist or you don't have the permission to view it; an empty policy if the resource exists but doesn't have a set policy. For the reservation itself, use `bigqueryreservation.projects.locations.reservations.getIamPolicy`. The IAM roles reference lists no `getIamPolicy` permission for reservation assignments (see Notes).",
    'bigqueryreservation.projects.locations.reservations.assignments.setIamPolicy': 'Route for the reservation assignment that `resource` names (`projects/{project}/locations/{location}/reservations/{reservation}/assignments/{assignment}`, from the path pattern; the proto declares it as an additional HTTP binding of `SetIamPolicy`). Replaces any existing policy. The method description lists only Reservations as supported resources, so neither the Discovery document nor the proto confirms that the service accepts a reservation assignment on this route; for the reservation itself, use `bigqueryreservation.projects.locations.reservations.setIamPolicy`. The IAM roles reference lists no `setIamPolicy` permission for reservation assignments (see Notes).',
    'bigqueryreservation.projects.locations.reservations.assignments.testIamPermissions': "Route for the reservation assignment that `resource` names (`projects/{project}/locations/{location}/reservations/{reservation}/assignments/{assignment}`, from the path pattern; the proto declares it as an additional HTTP binding of `TestIamPermissions`). Returns an empty set of permissions if the resource doesn't exist. No Google IAM permissions are required to call this method. The method description lists only Reservations as supported resources, so neither the Discovery document nor the proto confirms that the service accepts a reservation assignment on this route; for the reservation itself, use `bigqueryreservation.projects.locations.reservations.testIamPermissions`.",
    'bigquery.jobs.get': 'Returns information about a specific job. Job information is available for a six month period after creation. IAM permissions: requires the `bigquery.jobs.get` permission on the job resource; if the user matches the creator of the job, the `bigquery.jobs.create` permission on the project is required instead.',
    'bigquery.jobs.list': "Lists all jobs that you started in the specified project. Job information is available for a six month period after creation. The job list is sorted in reverse chronological order, by job creation time. IAM permissions: no specific permission is needed to list the jobs that you created; with `bigquery.jobs.listAll` you can list all jobs with all metadata, and with `bigquery.jobs.list` all jobs, with redacted information for jobs that you did not create (set `allUsers=true` to include other users' jobs).",
    'analyticshub.projects.locations.dataExchanges.listSubscriptions': 'Lists all subscriptions on the Data Exchange that `resource` names (`projects/{project}/locations/{location}/dataExchanges/{dataExchange}`, from the path pattern). For a Listing, use `analyticshub.projects.locations.dataExchanges.listings.listSubscriptions`.',
    'analyticshub.projects.locations.dataExchanges.listings.listSubscriptions': 'Lists all subscriptions on the Listing that `resource` names (`projects/{project}/locations/{location}/dataExchanges/{dataExchange}/listings/{listing}`, from the path pattern). For a Data Exchange, use `analyticshub.projects.locations.dataExchanges.listSubscriptions`.',
    'biglake.projects.catalogs.namespaces.getIamPolicy': 'Gets the IAM policy of the namespace that `resource` names (`projects/{project}/catalogs/{catalog}/namespaces/{namespace}`, from the path pattern), not of the catalog. For the catalog itself, use `biglake.projects.catalogs.getIamPolicy`.',
    'biglake.projects.catalogs.namespaces.setIamPolicy': 'Sets the IAM policy of the namespace that `resource` names (`projects/{project}/catalogs/{catalog}/namespaces/{namespace}`, from the path pattern), not of the catalog. For the catalog itself, use `biglake.projects.catalogs.setIamPolicy`.',
    'biglake.projects.catalogs.namespaces.tables.getIamPolicy': 'Gets the IAM policy of the table that `resource` names (`projects/{project}/catalogs/{catalog}/namespaces/{namespace}/tables/{table}`, from the path pattern), not of the catalog. For the catalog itself, use `biglake.projects.catalogs.getIamPolicy`.',
    'biglake.projects.catalogs.namespaces.tables.setIamPolicy': 'Sets the IAM policy of the table that `resource` names (`projects/{project}/catalogs/{catalog}/namespaces/{namespace}/tables/{table}`, from the path pattern), not of the catalog. For the catalog itself, use `biglake.projects.catalogs.setIamPolicy`.',
    'analyticshub.projects.locations.dataExchanges.listings.subscribe': 'Subscribes to a listing. A listing can reference a BigQuery dataset or a Pub/Sub topic. Subscribing to a listing for a BigQuery dataset creates a linked dataset (`destinationDataset` in `SubscribeListingRequest`); subscribing to a listing for a Pub/Sub topic creates a linked Pub/Sub subscription (`destinationPubsubSubscription`). Pub/Sub subscriptions are v1 only: the v1beta1 `SubscribeListingRequest` has only `destinationDataset`, so with v1beta1 subscribe only to listings for a BigQuery dataset.'}

# 説明が誤読されやすいメソッドへの補足（Discovery のスキーマ等で確認できる事実のみ）
METHOD_NOTE = {
    'bigquery.datasets.get': 'IAM permissions by setting (from https://docs.cloud.google.com/bigquery/docs/dataset-access-control; see `references/access-control-iam/dataset-access-control.md`): without fine-grained dataset ACL permissions (the default), the IAM permissions in the description above apply. When the `enable_fine_grained_dataset_acls_option` configuration setting is `TRUE`, these replace them: `datasetView` unspecified or `FULL` needs `bigquery.datasets.get` and `bigquery.datasets.getIamPolicy`; `METADATA` needs only `bigquery.datasets.get`; `ACL` needs only `bigquery.datasets.getIamPolicy`.',
    'bigquery.datasets.insert': 'IAM permissions by setting (from https://docs.cloud.google.com/bigquery/docs/dataset-access-control; see `references/access-control-iam/dataset-access-control.md`): without fine-grained dataset ACL permissions (the default), the IAM permissions in the description above apply. When the `enable_fine_grained_dataset_acls_option` configuration setting is `TRUE`, these replace them: creating a dataset with access controls (the `access` field) needs `bigquery.datasets.create` and `bigquery.datasets.setIamPolicy`; without access controls, only `bigquery.datasets.create`.',
    'bigquery.datasets.update': 'IAM permissions by setting (from https://docs.cloud.google.com/bigquery/docs/dataset-access-control; see `references/access-control-iam/dataset-access-control.md`): without fine-grained dataset ACL permissions (the default), the IAM permissions in the description above apply. When the `enable_fine_grained_dataset_acls_option` configuration setting is `TRUE`, these replace them: `updateMode` unspecified, `UPDATE_ACL` or `UPDATE_FULL` needs `bigquery.datasets.update` and `bigquery.datasets.setIamPolicy`; `UPDATE_METADATA` needs only `bigquery.datasets.update`.',
    'bigquery.datasets.patch': 'IAM permissions by setting (from https://docs.cloud.google.com/bigquery/docs/dataset-access-control; see `references/access-control-iam/dataset-access-control.md`): without fine-grained dataset ACL permissions (the default), the IAM permissions in the description above apply. When the `enable_fine_grained_dataset_acls_option` configuration setting is `TRUE`, these replace them: `updateMode` unspecified or `UPDATE_FULL` needs `bigquery.datasets.update` and `bigquery.datasets.setIamPolicy`; `UPDATE_METADATA` needs only `bigquery.datasets.update`; `UPDATE_ACL` needs only `bigquery.datasets.setIamPolicy`.',
    'bigquery.tabledata.insertAll': 'Rows per request: `rows` in `TableDataInsertAllRequest` is an array (each element\'s `json` is "Data for a single row."), so one request can stream several rows; '
                                    '"one record at a time" in the description refers to streaming rows without a load job, not to one row per request. '
                                    'Template tables: when `templateSuffix` makes BigQuery create the instance table, the caller also needs `bigquery.tables.create` '
                                    '("Required if a template table creates the table automatically" in the Required permissions table of https://docs.cloud.google.com/bigquery/docs/write-api-rest; '
                                    'the IAM permissions in the Discovery description above do not list it).',
}

# METHOD_NOTE の補足が値ごとの権限を説明するパラメータ（表のセルから補足を案内する）
PARAM_SEE_NOTE = {('bigquery.datasets.get', 'datasetView'): 'Without fine-grained dataset ACL permissions, `METADATA` and `ACL` are accepted, and `FULL` or unspecified keep the previous behavior (`bigquery.datasets.get` returns both metadata and access controls). (from `references/access-control-iam/dataset-access-control.md`; permissions by value: see the IAM permissions by setting line of the method above).',
                  ('bigquery.datasets.update', 'updateMode'): 'Selecting the update scope takes effect only when fine-grained dataset ACL permissions are enabled (the `enable_fine_grained_dataset_acls_option` configuration setting is `TRUE`). Without the opt-in, BigQuery keeps the previous behavior: the request updates both metadata and access controls whatever this value is, so `UPDATE_METADATA` does not keep the access controls unchanged. `datasets.update` replaces the entire dataset resource (method description), so in that case the access controls are replaced too. (from `references/access-control-iam/dataset-access-control.md`; permissions by value: see the IAM permissions by setting line of the method above).',
                  ('bigquery.datasets.patch', 'updateMode'): 'Selecting the update scope takes effect only when fine-grained dataset ACL permissions are enabled (the `enable_fine_grained_dataset_acls_option` configuration setting is `TRUE`). Without the opt-in, BigQuery keeps the previous behavior whatever this value is: `datasets.patch` replaces only the fields provided in the submitted dataset resource (method description), so the access controls change only when the request body includes the `access` field; to leave them unchanged, omit `access` from the body (`UPDATE_METADATA` alone does not protect them). (from `references/access-control-iam/dataset-access-control.md`; permissions by value: see the IAM permissions by setting line of the method above).'}
# 例のリクエスト行に足すクエリ（説明つき）。必要な権限を最小にする値など
EX_QUERY = {'bigquery.datasets.get': ('datasetView=METADATA', '`datasetView=METADATA` reads only metadata, which needs only `bigquery.datasets.get` when fine-grained dataset ACL permissions are enabled')}

# 提供終了日を過ぎた機能のメソッド。メソッドの項目内に終了日と移行先を出す（根拠の引用は各ページの Notes）
METHOD_SHUTDOWN = {
    'datacatalog.catalog.search': 'Data Catalog metadata search has the shutdown date June 1, 2026 on the Data Catalog deprecations page (https://docs.cloud.google.com/data-catalog/docs/deprecations, retrieved 2026-11-19; quoted in Notes), '
                                  'which has passed; for metadata search, the page points to Knowledge Catalog (formerly Dataplex Universal Catalog): https://docs.cloud.google.com/dataplex/docs/transition-to-dataplex-catalog.',
}

# 説明がメタデータ（設定）とデータを一緒に送ることを求める upload メソッド。simple は multipart だけを案内する
META_UPLOAD = {'bigquery.jobs.insert'}

# Discovery の原文そのものを読み込み時に直すもの: (api, 原文の部分文字列, 置換後, Notes)。
# プレースホルダーの欠落は原典 proto の表記に戻し、閉じていないコードスパンは閉じる（表のセル全体の表示が崩れるため）。
# 原文が見つからなければ例外にする（Discovery の更新で置換が黙って外れるのを防ぐ）
SRC_FIX = [
    # #1254 の Codex P0: Discovery が proto の `<...>` と `[...]` のプレースホルダーを落とし、必須の書式が使えない
    ('ces', '`$context.variables.`', '`$context.variables.<name_of_variable>`',
     'Corrected from the Discovery document: the `<name_of_variable>` placeholder of the context-variable format, which the Discovery text drops, is restored from the [ces protos at commit `2ebce05`](https://github.com/googleapis/googleapis/tree/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces)'),
    ('ces', 'service-@gcp-sa-ces', 'service-<PROJECT-NUMBER>@gcp-sa-ces',
     'Corrected from the Discovery document: the `<PROJECT-NUMBER>` placeholder of the CES service agent address, which the Discovery text drops, is restored from the [ces protos at commit `2ebce05`](https://github.com/googleapis/googleapis/tree/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces)'),
    ('ces', '`gs:///`', '`gs://<bucket-name>/<object-name>`',
     'Corrected from the Discovery document: the `<bucket-name>` and `<object-name>` placeholders of the Cloud Storage URI format, which the Discovery text drops, are restored from the [ces protos at commit `2ebce05`](https://github.com/googleapis/googleapis/tree/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces)'),
    ('ces', 'By default, it has the following format: \\" result - \\".', 'By default, it has the following format: `<evaluation-display-name> result - <timestamp>`.',
     'Corrected from the Discovery document: the `<evaluation-display-name>` and `<timestamp>` placeholders of the default `EvaluationResult.displayName`, which the Discovery text drops, are restored from the [ces protos at commit `2ebce05`](https://github.com/googleapis/googleapis/tree/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces)'),
    ('ces', 'default: \\" run - \\".', 'default: `<evaluation-dataset-display-name> run - <timestamp>`.',
     'Corrected from the Discovery document: the `<evaluation-dataset-display-name>` and `<timestamp>` placeholders of the default `EvaluationRun.displayName`, which the Discovery text drops, are restored from the [ces protos at commit `2ebce05`](https://github.com/googleapis/googleapis/tree/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces)'),
    ('ces', '\\"https://example.com/act?X-Api-Key=\\"', '`https://example.com/act?X-Api-Key=<API KEY>`',
     'Corrected from the Discovery document: the `<API KEY>` placeholder of the `keyName` example, which the Discovery text drops, is restored from the [ces protos at commit `2ebce05`](https://github.com/googleapis/googleapis/tree/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces)'),
    # proto の lint 指示は API の契約ではないので除く（#1254 の Codex P2）。Notes は 1 行にまとめる
    ('ces', 'Required. protolint:enable REPEATED_FIELD_NAMES_PLURALIZED The set of interaction modes', 'Required. The set of interaction modes', 'Corrected from the Discovery document: the upstream proto lint directives `protolint:enable REPEATED_FIELD_NAMES_PLURALIZED` and `protolint:disable REPEATED_FIELD_NAMES_PLURALIZED` are removed from the descriptions of `LfA2aV1AgentCard.defaultInputModes`, `LfA2aV1StringList`, `LfA2aV1Task.history` and `LfA2aV1Task.metadata`; they are tooling comments, not part of the API contract'),
    ('ces', 'protolint:disable REPEATED_FIELD_NAMES_PLURALIZED A list of strings.', 'A list of strings.', ''),
    ('ces', 'protolint:disable REPEATED_FIELD_NAMES_PLURALIZED The history of interactions', 'The history of interactions', ''),
    ('ces', 'protolint:enable REPEATED_FIELD_NAMES_PLURALIZED A key/value object', 'A key/value object', ''),
    # 同じ型の上流の開発用注記（`contactcenteraiplatform`）
    ('contactcenteraiplatform', 'LINT.IfChange First Channel to receive', 'First Channel to receive', 'Corrected from the Discovery document: the upstream tooling marker `LINT.IfChange` is removed from the start of the `Early` description; it is not part of the API contract'),
    ('contactcenteraiplatform', 'Output only. TODO(b/283407860) Deprecate this field.', 'Output only. The Discovery text has an internal TODO about deprecating this field (see Notes).', 'Corrected from the Discovery document: the `ContactCenter.privateComponents` description reads "Output only. TODO(b/283407860) Deprecate this field.", an internal tracking note. The field has no `deprecated` flag in the Discovery document, so a published deprecation is not confirmed'),
    # 更新時の etag: 書き込み可の型と Output only の型で扱いが違う（#1254 の Codex P1）
    ('ces', 'If the etag is empty, the update will overwrite any concurrent changes.', 'If the etag is empty, the update will overwrite any concurrent changes. (See the `etag` line in Notes.)', '`etag` in updates: on `Agent`, `Example`, `Guardrail`, `Tool` and `Toolset` the field is not output-only, so send the value from your last read in the update body; an empty value overwrites concurrent changes. Source inconsistency: `App`, `AppVersion` and `Deployment` (and, in v1beta, `Evaluation`, `EvaluationDataset`, `EvaluationExpectation` and `ScheduledEvaluationRun`) mark `etag` as `Output only` but carry the same read-modify-write sentence, and no update method has an `etag` parameter, so the Discovery document and proto do not confirm that an update of these types checks a value; do not rely on it for conflict detection. Each `delete` method of these types has its own optional `etag` query parameter'),
    # 説明の値が enum に無い（#1254 の Codex P0）
    ('ces', 'Only populated if execution_state is COMPLETE.', 'Only populated if `executionState` is `COMPLETED` (see Notes).', 'Corrected from the Discovery document: the `evaluationStatus` and `outcomeMetadata` descriptions of `EvaluationResult` say "Only populated if execution_state is COMPLETE" (the proto has the same text); the `executionState` enum has `COMPLETED` and no `COMPLETE`, so the REST JSON field name and the enum value are used here'),
    # A2A の tenant は CES REST ではパスパラメータ（#1254 の Codex P1）
    ('ces', 'clients MUST include this value in the `tenant` field of all request messages sent to this interface.', 'clients MUST include this value in the `tenant` field of all request messages sent to this interface. In the CES REST methods `message.send`, `message.stream` and `getExtendedAgentCard`, pass it as the required `tenant` URL path parameter (`{+tenant}`, see `references/rest/ces/ces.md`); `LfA2aV1SendMessageRequest` has no body field `tenant`.', 'Added to the Discovery text: `LfA2aV1AgentInterface.tenant` refers to a `tenant` field of the A2A request messages; in the CES Discovery documents (v1, v1beta) that value is the required path parameter `tenant` of `message.send`, `message.stream` and `getExtendedAgentCard`, and `LfA2aV1SendMessageRequest` has only `configuration`, `message` and `metadata`'),
    # AppVersion の不変性の文と patch が食い違う（#1254 の Codex P1）
    ('ces', 'It is immutable and cannot be modified once created.', 'It is immutable and cannot be modified once created. (Source inconsistency: `apps.versions.patch` updates `displayName` and `description`, and `snapshot` is output-only; see Notes.)', 'Source inconsistency: the `AppVersion` description says it "is immutable and cannot be modified once created", but the same Discovery documents (v1, v1beta) define `apps.versions.patch`, whose `updateMask` says "If empty, fields `display_name` and `description` will be updated", and mark `snapshot` as `Output only`. Read the immutability as applying to the stored `snapshot`; no retrieved source states this scope directly'),
    # 録音同意の 2 つの説明の食い違い、平坦化された openssl の例、sourceToolName の形式（#1255 の Codex P1）
    ('ces', "Turns that complete before the client first sends this are recorded according to the app's logging settings, as though the field did not exist.", "Turns that complete before the client first sends this are recorded according to the app's logging settings, as though the field did not exist. (Source inconsistency: when `LoggingSettings.requiredRecordingConsent` is `true`, that field says recording stays off until this field is first sent; see Notes.)", 'Source inconsistency: `SessionInput.recordingControl` says turns before its first value "are recorded according to the app\'s logging settings", while `LoggingSettings.requiredRecordingConsent` says that, when true, "a session starts with recording off and stays off until the client sends SessionInput.recording_control". Which sentence applies before the first value with `requiredRecordingConsent: true` is not confirmed for audio recording, conversation history, BigQuery export or Cloud Logging, so do not rely on either as a guarantee that nothing is stored before consent'),
    ('ces', 'When `false`, the default, the settings above decide on their own and the client does not have to send anything.', "When `false`, the default, the settings above decide on their own and the client does not have to send anything. (Source inconsistency: `SessionInput.recordingControl` says turns before its first value follow the app's logging settings. Which applies is not confirmed, so do not rely on this field alone to prevent storage before consent; see Notes.)", ''),
    ('ces', '``` openssl x509 -req -days 200 -in example.com.csr \\\\ -signkey example.com.key \\\\ -out example.com.crt \\\\ -extfile <(printf \\"\\\\nsubjectAltName=\'DNS:www.example.com\'\\") ```', '`openssl x509 -req -days 200 -in example.com.csr -signkey example.com.key -outform DER -out example.com.der -extfile <(printf \\"\\\\nsubjectAltName=\'DNS:www.example.com\'\\")` (corrected, and needs bash or zsh; see Notes for the base64 step).', "Corrected from the Discovery document: the `TlsConfigCaCert.cert` command is on one line because Discovery flattened the line continuations of the multi-line command in the proto (`google/cloud/ces/v1/common.proto` at commit `2ebce05`), and `-out example.com.crt` is now `-outform DER -out example.com.der` because this field takes DER and `openssl x509` writes PEM by default. Encode the file for this field with `base64 < example.com.der | tr -d '\\n' | tr '+/' '-_'`, which gives the padded URL-safe form that both the Discovery format reference and the ProtoJSON format accept. Measured with OpenSSL 4.0.3 under bash and zsh, not against the live API"),
    ('ces', '(e.g., a search tool or a custom function). Format: `projects/{project}/locations/{location}/agents/{agent}/tools/{tool}`', '(e.g., a search tool or a custom function). Format: `projects/{project}/locations/{location}/agents/{agent}/tools/{tool}` (Source inconsistency: `Tool.name` uses `projects/{project}/locations/{location}/apps/{app}/tools/{tool}`; see Notes.)', 'Source inconsistency: `WidgetToolDataMapping.sourceToolName` gives the format `projects/{project}/locations/{location}/agents/{agent}/tools/{tool}` in the Discovery documents and the proto (`widget_tool.proto` at commit `2ebce05`), but neither Discovery document (v1, v1beta) has a `tools` collection under `agents`, and `Tool.name` uses `projects/{project}/locations/{location}/apps/{app}/tools/{tool}`. Which form this field accepts is not confirmed'),
    # 評価実行の形式、additionalProperties の型、attachOnly、REST 名の補足（#1255 の Codex P1 / P2）
    ('ces', 'A list of evaluation runs used to generate the quality report. Format: `projects/{project}/locations/{location}/evaluationRuns/{evaluationRun}`.', 'A list of evaluation runs used to generate the quality report. Format: `projects/{project}/locations/{location}/evaluationRuns/{evaluationRun}`. (Source inconsistency: `apps.evaluationRuns.get` uses `projects/{project}/locations/{location}/apps/{app}/evaluationRuns/{evaluationRun}`; see Notes.)', 'Source inconsistency: `QualityReport.evaluationRuns` gives the format `projects/{project}/locations/{location}/evaluationRuns/{evaluationRun}` (Discovery v1beta and `agent_service.proto` at commit `2ebce05`), without `apps/{app}`, while `apps.evaluationRuns.get` and `ScheduledEvaluationRun.lastCompletedRun` use `projects/{project}/locations/{location}/apps/{app}/evaluationRuns/{evaluationRun}`. To fetch a run, use the `apps.evaluationRuns.get` path. Whether returned values omit `apps/{app}` is not confirmed'),
    ('ces', 'Optional. Can either be a boolean or an object, controls the presence of additional properties.', 'Optional. Can either be a boolean or an object, controls the presence of additional properties. (Source inconsistency: this field is typed `Schema`; see Notes.)', 'Source inconsistency: `Schema.additionalProperties` says it "Can either be a boolean or an object", but its type in the Discovery documents and the proto (`schema.proto` at commit `2ebce05`) is the `Schema` message. Send a `Schema` object; no retrieved source confirms that a JSON boolean is accepted'),
    ('ces', 'May be empty when `confirmation_response` is set (answering a pending confirmation without adding a new message); at least one of the two must be provided.', 'May be empty when `confirmation_response` is set (answering a pending confirmation without adding a new message); at least one of the two must be provided. (Source inconsistency: `attachOnly`, `operationCompletedEvent` and `resumeFromSequenceNumber` describe requests that attach or resume instead of sending a new prompt; see Notes.)', 'Source inconsistency: `StreamChatAiAssistantRequest.message` says at least one of `message` and `confirmationResponse` must be provided, but `attachOnly` attaches "to an existing in-flight turn without submitting a new message", `operationCompletedEvent` "Resumes an assistant session paused waiting for a client-managed long-running operation to complete", and `resumeFromSequenceNumber` is a cursor "to resume and replay events". No retrieved source says whether the requirement applies to those requests, so do not reject them in client-side validation for having no message. Whether the server accepts them without one is not confirmed'),
    ('ces', 'Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections.', 'Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. The REST query parameter is `returnPartialSuccess` on `operations.list`; per its description, it is not supported by default and returns `UNIMPLEMENTED` unless the service documents support for it.', 'Added to the Discovery description of `ListOperationsResponse.unreachable`: the REST name and conditions of `returnPartialSuccess`, from the `operations.list` parameter description'),
    ('contactcenteraiplatform', 'Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections.', 'Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. The REST query parameter is `returnPartialSuccess` on `operations.list`; per its description, it is not supported by default and returns `UNIMPLEMENTED` unless the service documents support for it.', 'Added to the Discovery description of `ListOperationsResponse.unreachable`: the REST name and conditions of `returnPartialSuccess`, from the `operations.list` parameter description'),
    ('contactcenterinsights', 'Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections.', 'Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. The REST query parameter is `returnPartialSuccess` on `operations.list`; per its description, it is not supported by default and returns `UNIMPLEMENTED` unless the service documents support for it.', 'Added to the Discovery description of `ListOperationsResponse.unreachable`: the REST name and conditions of `returnPartialSuccess`, from the `operations.list` parameter description'),
    ('ces', 'Optional. Deprecated. Use tool_identifier instead.', 'Optional. Deprecated. Use tool_identifier instead. In REST JSON, that is `toolId` for a standalone tool or `toolset` for a toolset tool (the members of proto `oneof tool_identifier`).', 'Added to the Discovery description of `MockedToolCall.tool`: `tool_identifier` is a proto `oneof` group (`mocks.proto` at commit `2ebce05`), so it has no REST JSON field of that name: use `toolId` or `toolset`'),
    # appVersion の説明が、スキーマに無い deployment を挙げる（#1255 の Codex P1）
    ('ces', 'Optional. The app version to evaluate. At most one of `app_version` or `deployment` can be set.', 'Optional. The app version to evaluate. At most one of `app_version` or `deployment` can be set. (Source inconsistency: this schema has no `deployment` field; see Notes.)', 'Source inconsistency: `RunEvaluationRequest.appVersion` says "At most one of `app_version` or `deployment` can be set", but neither the v1beta Discovery document nor `RunEvaluationRequest` in `evaluation.proto` at commit `2ebce05` has a `deployment` field, and `apps.runEvaluation` has no such parameter. Whether a deployment can be specified is not confirmed'),
    # widgetType の既定値が列挙値に無い（#1255 の Codex P1）
    ('ces', 'If not specified, the default type will be CUSTOMIZED.', 'If not specified, the default type will be CUSTOMIZED. (Source inconsistency: `CUSTOMIZED` is not an enum value; see Notes.)', 'Source inconsistency: `WidgetTool.widgetType` names `CUSTOMIZED` as the default, but the enum in the Discovery documents (v1, v1beta) and the proto (`widget_tool.proto` at commit `2ebce05`) has `CUSTOM` and no `CUSTOMIZED`. To get the default, omit the field and do not send `CUSTOMIZED`. Whether the default is `CUSTOM` is not confirmed'),
    # トークン作成ロールを受け取る主体と、Schema.ref の例（#1255 の Codex P2）
    ('ces', 'role granted to the CES service agent `service-<PROJECT-NUMBER>@gcp-sa-ces.iam.gserviceaccount.com`.', 'role granted to the CES service agent `service-<PROJECT-NUMBER>@gcp-sa-ces.iam.gserviceaccount.com`. The CES service agent is the principal that receives this role, in the project that contains this service account. When this service account is in another project, the CES pages do not say which project `<PROJECT-NUMBER>` means. The project that holds the CES app is an inference, so before granting, confirm the email of the principal that has `roles/ces.serviceAgent` in the allow policy of that project. Use a service account dedicated to this tool; see Notes.', 'Clarified from the official OpenAPI tool page (https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/open-api): the "Customer Engagement Suite" service agent is what "must have" `roles/iam.serviceAccountTokenCreator`, and across projects the permissions are granted in the project that contains the service account. The page does not say on which resource in that project to grant the role. A grant on the project applies to all service accounts in it, so prefer granting it on a service account used only for this tool (see `cx-agent-studio-tools/open-api.md` in this skill). Whether CX Agent Studio accepts the role on a single service account is not stated in the official docs. The IAM page on service account types (https://docs.cloud.google.com/iam/docs/service-account-types) says the email of a project-level service agent "contains the numeric ID for that project". The CES pages do not name that project for a cross-project setup, so reading it as the project that holds the CES app is an inference. The IAM service agents page (https://docs.cloud.google.com/iam/docs/service-agents) lists this agent with `roles/ces.serviceAgent`, "Granted on the project"'),
    ('ces', '``` type: object properties: pet: ref: #/defs/Pet defs: Pet: type: object properties: name: type: string ```', '`{\\"type\\":\\"OBJECT\\",\\"properties\\":{\\"pet\\":{\\"ref\\":\\"#/defs/Pet\\"}},\\"defs\\":{\\"Pet\\":{\\"type\\":\\"OBJECT\\",\\"properties\\":{\\"name\\":{\\"type\\":\\"STRING\\"}}}}}`', 'Adapted from the Discovery document: its YAML example of `Schema.ref` lost its line breaks, so it is written as one line of REST JSON with the enum values `OBJECT` and `STRING`. The nesting follows the proto comment (`schema.proto` at commit `2ebce05`)'),
    # Schema.enum の例が JSON として壊れ、スキーマに無い format を使う（#1255 の Codex P1）
    ('ces', '{type:STRING, format:enum, enum:[\\"EAST\\", NORTH\\", \\"SOUTH\\", \\"WEST\\"]} 2. We can define apartment number as : {type:INTEGER, format:enum, enum:[\\"101\\", \\"201\\", \\"301\\"]}', '`{\\"type\\":\\"STRING\\",\\"enum\\":[\\"EAST\\",\\"NORTH\\",\\"SOUTH\\",\\"WEST\\"]}` 2. We can define apartment number as : `{\\"type\\":\\"INTEGER\\",\\"enum\\":[\\"101\\",\\"201\\",\\"301\\"]}`', 'Corrected from the Discovery document: the two `Schema.enum` examples are written as valid REST JSON (the source has no opening quote before `NORTH` and leaves keys and values unquoted), and `format:enum` is removed because `Schema` has no `format` field in the Discovery documents or the proto (`schema.proto` at commit `2ebce05`). The `enum` items stay strings, as the field type says'),
    # Secret Accessor の付与先と、ref だけのノードの type（#1255 の Codex P1 / P2）
    ('ces', '`roles/secretmanager.secretAccessor` role to the CES service agent `service-<PROJECT-NUMBER>@gcp-sa-ces.iam.gserviceaccount.com`.', '`roles/secretmanager.secretAccessor` role to the CES service agent `service-<PROJECT-NUMBER>@gcp-sa-ces.iam.gserviceaccount.com`. Grant it on the secret that holds this version, not on the project; see Notes.', 'Added from the official Secret Manager authentication steps (https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/open-api#secret-manager-auth): the service agent gets `roles/secretmanager.secretAccessor` "on the new secret". A grant on the project would also let it read the other secrets in that project'),
    ('ces', 'The value of the \\"pet\\" property is a reference to the schema node named \\"Pet\\".', 'The value of the \\"pet\\" property is a reference to the schema node named \\"Pet\\". The `pet` node has no `type` although `Schema.type` is marked Required; see Notes.', 'Source inconsistency: `Schema.type` is `Required` in the Discovery documents and the proto (`schema.proto` at commit `2ebce05`), but the `Schema.ref` example in the same proto gives the `pet` node only `ref`. No source says whether `type` may be omitted on a node that only has `ref`, so a client validator should not assume either'),
    # カスタムヘッダーの変数は会話履歴に残り得る（#1255 の Codex P1）
    ('ces', 'and can be set in the session variables.', 'and can be set in the session variables. Use these variables only for values that are not secret, and use `apiAuthentication` for credentials; see Notes.', 'Added, not in the Discovery document: the official variables page (https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/variable#dynamic) says of dynamic variables that "when they are updated, their new values are appended as `state update` events to the conversation history", and does not exclude a variable that holds a credential. So a token in a `customHeaders` variable can stay in that history'),
    # ワイルドカードの例の留保と planningHorizon の説明（#1256 の Codex P2）
    ('contactcenteraiplatform', 'For example, when attempting to list all resources across all supported locations.', 'For example, when attempting to list all resources across all supported locations. This example is common `google.longrunning` text; whether this API accepts `-` in place of a location is not confirmed.', ''),
    ('contactcenterinsights', 'For example, when attempting to list all resources across all supported locations.', 'For example, when attempting to list all resources across all supported locations. This example is common `google.longrunning` text; whether this API accepts `-` in place of a location is not confirmed.', ''),
    ('contactcenteraiplatform', 'Required. The solver will generate the maximum number of shifts per shift template.', 'Required. The time interval (`startTime`, `endTime`) in which the solver should generate shifts, from the `PlanningHorizon` definition. The solver will generate the maximum number of shifts per shift template. See Notes for how this relates to `workforceDemands`.', 'Source inconsistency: `GenerateShiftsRequest.planningHorizon` is a required interval, while `workforceDemands` says "The planning horizon is defined between the earliest start time and the latest end time across all the entries". The Discovery document does not say which applies when the two differ'),
    # Discovery が落としたプレースホルダーを proto から戻す（#1257 の Codex P1）
    ('contactcenterinsights', '`projects//locations//issueModels//issues/`', '`projects/<Project-ID>/locations/<Location-ID>/issueModels/<Issue-Model-ID>/issues/<Issue-ID>`', 'Corrected from the source proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto): the map key format of `CalculateStatsResponse.issueMatches` and `issueMatchesStats` lost its angle-bracket placeholders in the Discovery document (`projects//locations//issueModels//issues/`)'),
    ('contactcenterinsights', '`gs:///`', '`gs://<bucket-name>/<object-name>`', 'Corrected from the source proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto): the `objectUri` format of `ExportIssueModelRequest.GcsDestination` and `ImportIssueModelRequest.GcsSource` lost its angle-bracket placeholders in the Discovery document (`gs:///`). The `V1alpha1` and `V1main` copies are not in the public proto and have the same Discovery text'),
    ('contactcenterinsights', '`projects//locations//generators/`', '`projects/<Project ID>/locations/<Location ID>/generators/<Generator ID>`', 'Corrected from the source proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto): the format of `RuntimeAnnotationUserInput.generatorName` lost its angle-bracket placeholders in the Discovery document (`projects//locations//generators/`). The `V1alpha1` and `V1main` copies are not in the public proto and have the same Discovery text'),
    ('contactcenterinsights', 'existing created generator. Format: projects//locations//generators/', 'existing created generator. Official example: `projects/PROJECT_ID/locations/global/generators/generator_id` (other locations are not confirmed; see Notes).', 'Format not confirmed: `AnnotatorSelector.SummarizationConfig.generator` is not in the public proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto). Its Discovery format `projects//locations//generators/` lost its placeholders, so the table shows the official example. The official summarization guide (https://docs.cloud.google.com/gemini-enterprise-cx/insights/summarization) sets this field to `projects/PROJECT_ID/locations/global/generators/generator_id`; whether a generator in another location is accepted is not confirmed'),
    # 説明が挙げる名前がスキーマに無い（#1257 の Codex P1）
    ('contactcenterinsights', 'This field is populated by default, unless the question has a selection strategy configured to return multiple answer values, in which case `answer_values` will be populated instead.', 'How multiple answer values are returned is not confirmed; see Notes.', 'Source inconsistency: the `answerValue` descriptions of `QaAnswer` and `QaAnswerAnswerSource` say "This field is populated by default, unless the question has a selection strategy configured to return multiple answer values, in which case `answer_values` will be populated instead.", but no type in the Discovery document defines `answerValues` and the public protos (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto) have no `answer_values`. The REST JSON key, type and parent object for multiple values are not confirmed'),
    ('contactcenterinsights', 'If the `kms_key_name` field is left empty, no encryption will be enforced.', 'The key field of `EncryptionSpec` is `kmsKey`. Whether this request accepts an empty key is not confirmed; see Notes.', 'Source inconsistency: the Discovery description of `InitializeEncryptionSpecRequest.encryptionSpec` says "If the `kms_key_name` field is left empty, no encryption will be enforced.", but `EncryptionSpec` defines `kmsKey` (`kms_key` in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto), which is marked Required and says "If empty, the resource is secured by our default encryption key". The official CMEK page (https://docs.cloud.google.com/gemini-enterprise-cx/insights/cmek) sends `kms_key` with a key name and does not show an empty key'),
    ('contactcenterinsights', '* `qa_question_tag_name` - the name of the tag', '* (not a confirmed updatable field: the Discovery document also lists `qa_question_tag_name`, which `QaQuestionTag` does not define; see Notes)', ''),
    # Speech-to-Text の Recognizer の書式（#1257 の Codex P0）
    ('contactcenterinsights', '`projects/{project_id}/locations/{location}/recognizer/{recognizer}`', '`projects/{project}/locations/{location}/recognizers/{recognizer}` (corrected; see Notes)', 'Corrected from the Discovery document: `SpeechConfig.speechRecognizer` gives the format `projects/{project_id}/locations/{location}/recognizer/{recognizer}` (singular `recognizer`). The Speech-to-Text v2 proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/speech/v2/cloud_speech.proto) gives `Recognizer.name` as `projects/{project}/locations/{location}/recognizers/{recognizer}`, and the resource pattern in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto is the same'),
    # Dialogflow intent の書式と v2 のパスの違い（#1257 の Codex P0 と同型）
    ('contactcenterinsights', 'Dialogflow intent, format: projects/{project}/agent/{agent}/intents/{intent}', 'Dialogflow intent; its format differs between sources and the returned form is not confirmed, see Notes.', 'Source inconsistency: `Conversation.dialogflowIntents` and `DialogflowInteractionData.dialogflowIntentId` give the format `projects/{project}/agent/{agent}/intents/{intent}` (also in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto), while the Dialogflow v2 Discovery document (revision 20261106, https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v2.json) has the method path `v2/projects/{projectsId}/agent/intents/{intentsId}`. The form this API actually returns is not confirmed'),
    ('contactcenterinsights', 'Dialogflow intent resource path. Format: projects/{project}/agent/{agent}/intents/{intent}', 'Dialogflow intent resource path. Its format differs between sources and the returned form is not confirmed; see Notes.', 'Source inconsistency: `Conversation.dialogflowIntents` and `DialogflowInteractionData.dialogflowIntentId` give the format `projects/{project}/agent/{agent}/intents/{intent}` (also in https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto), while the Dialogflow v2 Discovery document (revision 20261106, https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/dialogflow.v2.json) has the method path `v2/projects/{projectsId}/agent/intents/{intentsId}`. The form this API actually returns is not confirmed'),
    ('contactcenterinsights', 'see the Type table below.', 'see the per-type keys in Notes (this Discovery document does not include the table).', '`Entity.metadata` keys by `type`, from the `Entity.Type` comments of the [public v1 proto](https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto) (the Discovery document leaves them out; `V1alpha1` and `V1main` have the same enum values but no public proto): `PHONE_NUMBER`: `number`, `national_prefix`, `area_code`, `extension`; `ADDRESS`: `street_number`, `locality`, `street_name`, `postal_code`, `country`, `broad_region`, `narrow_region`, `sublocality`; `DATE`: `year`, `month`, `day`; `NUMBER`: the metadata is the number itself; `PRICE`: `value`, `currency`. The proto marks several of these as present only if detected. They are map keys, so they keep their snake_case form'),
    ('contactcenterinsights', 'is both a SEGMENT and a FULL_CONVERSATION.', 'has both `SEGMENT` and `FULL` (corrected; see Notes).', 'Corrected from the Discovery document: the `correlationTypes` description reads "is both a SEGMENT and a FULL_CONVERSATION", but the enum of this field has `FULL` and no `FULL_CONVERSATION`. The type is not in the public v1 proto, so the example is matched to the enum'),
    # XSD の説明と書式が矛盾するので、proto の書式と例に揃える（#1254 の Codex P0。discoveryengine と同じ扱い）
    ('ces', 'The value must be formatted as an XSD `dayTimeDuration` value (a restricted subset of an ISO 8601 duration value). The pattern for this is: `nDnM]`.', 'The value is a duration in the pattern `[nD][T[nH][nM][nS]]`, written without a leading `P`, for example `5D`, `3DT12H30M` or `T24H` (rewritten from the Discovery text, which calls it an XSD `dayTimeDuration` value; see Notes).',
     'Corrected from the Discovery document: the freshness `attributeValue` description drops the bracketed parts of its pattern; google/cloud/ces/v1/data_store_tool.proto (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/ces/v1/data_store_tool.proto, commit `2ebce05`) reads `[nD][T[nH][nM][nS]]` and its `FRESHNESS` comment gives the examples `5D`, `3DT12H30M` and `T24H`. Source inconsistency: the same text calls the value an XSD `dayTimeDuration`, whose lexical form (https://www.w3.org/TR/xmlschema11-2/#dayTimeDuration) requires a leading `P`, while the pattern and the examples have none. This page follows the pattern and the examples; no source states whether a value with a leading `P` is also accepted'),
    ('ces', '[ToolCallContext](https://docs.cloud.google.com/customer-engagement-ai/conversational-agents/ps/tool/python#environment for details)',
     'ToolCallContext (see https://docs.cloud.google.com/customer-engagement-ai/conversational-agents/ps/tool/python#environment for details)',
     'Corrected from the Discovery document: the `ToolCallContext` link in `ExecuteToolRequest.context` has "for details" inside its URL, so it is written here as a plain URL'),
    # #1252 の Codex P1: Discovery が proto の `[a-z][0-9]-` の角括弧部分を落とし、同じ文の正規表現と矛盾する
    ('contactcenterinsights', 'Valid characters are `a-z-`',
     'Valid characters are lowercase letters, digits and `-` (digits restored; see Notes)',
     'Corrected from the Discovery document: the ID descriptions marked "digits restored" read "Valid characters are `a-z-`", which contradicts their own regular expression `^[a-z0-9-]{4,64}$`. '
     'The [v1 proto at commit `2ebce05`](https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto) '
     'has `[a-z][0-9]-` (lowercase letters, digits and `-`) for `conversation_id`, `qa_question_id`, `qa_scorecard_id` and `qa_scorecard_revision_id`; `qaQuestionTagId` and the `V1alpha1` and `V1main` copies of `UploadConversationRequest` '
     'are not in that proto, so for them the correction follows the regular expression of the same description'),
    # #1247 の Codex P2: OpenAPI 3.0.3 の URL の末尾の余分なスラッシュ
    ('discoveryengine', '(see https://spec.openapis.org/oas/v3.0.3.html/ and AIP-146)',
     '(see https://spec.openapis.org/oas/v3.0.3.html and AIP-146; trailing slash removed, see Notes)',
     'Corrected from the Discovery document: the `outputSchema` description links `https://spec.openapis.org/oas/v3.0.3.html/` with a trailing slash; this page links `https://spec.openapis.org/oas/v3.0.3.html`, as the `parameterSchema` description does'),
    # #1246 の Codex P1: advancedSiteSearchDataSources の例の値が Discovery で欠落
    ('discoveryengine', 'Assuming a page with `` in meta tag, and `` in page map: if this enum is set to METATAGS, we will only index ``; if this enum is not set, we will merge them and index ``.',
     'Assuming a page with `<author, a>` in meta tag, and `<author, b>` in page map: if this enum is set to METATAGS, we will only index `<author, a>`; if this enum is not set, we will merge them and index `<author, [a, b]>` (values restored from the source proto; see Notes).',
     'Corrected from the Discovery document: the `advancedSiteSearchDataSources` descriptions of `FieldConfig` leave the example values empty (the angle-bracketed text was dropped); google/cloud/discoveryengine/v1alpha/schema.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1alpha/schema.proto) reads `<author, a>` in meta tag, `<author, b>` in page map, `<author, a>` indexed with `METATAGS`, and `<author, [a, b]>` merged when the field is not set'),
    # #1245 の Codex P1: Retail API のガイドへのリンク、streamAnswer の将来形
    ('discoveryengine', 'For more information on boosting, see [Boosting](https://cloud.google.com/retail/docs/boosting#boost)',
     'For more information on boosting, see `references/search-query-results/boost-search-results.md` (the Discovery text links a Cloud Retail API guide; see Notes)', ''),
    ('discoveryengine', 'For more information on ordering, see [Ordering](https://cloud.google.com/retail/docs/filter-and-order#order)',
     'For more information on ordering, see `references/search-query-results/preview-search-results.md` (the Discovery text links a Cloud Retail API guide; see Notes)', ''),
    ('discoveryengine', 'Syntax documentation: https://cloud.google.com/retail/docs/filter-and-order',
     'Syntax documentation: `references/search-query-results/filter-search-metadata.md` and `references/ranking-serving-controls/configure-serving-controls.md` (the Discovery text links a Cloud Retail API guide; see Notes)', ''),
    ('discoveryengine', 'Deprecated: This field is deprecated. Streaming Answer API will be supported.',
     'Deprecated: This field is deprecated. Streaming Answer API will be supported (`servingConfigs.streamAnswer`, which takes the same request, is in the v1, v1beta and v1alpha Discovery documents; see Notes).',
     'Added to the Discovery description: the `asynchronousMode` description says "Streaming Answer API will be supported." in the future tense; the v1, v1beta and v1alpha Discovery documents define `discoveryengine.projects.locations.collections.engines.servingConfigs.streamAnswer`, which takes the same `AnswerQueryRequest`, so use it to stream answers instead of the deprecated asynchronous mode. The client changes: instead of receiving an answer or session name and polling `GetAnswer` / `GetSession`, it reads a stream of `AnswerQueryResponse` messages; and the streaming answer guide (`references/answers-summaries/stream-answer.md`) says "Only Gemini models can be used with the streaming answer method."'),
    # #1244 の Codex P2: params の strictFiltering の既定も未確認として扱う
    ('discoveryengine', '* `strictFiltering`: Boolean. True by default.',
     '* `strictFiltering`: Boolean. True by default (the `filter` description of the same request implies the opposite when `params` is omitted, so the default is unconfirmed; set it explicitly, `true` for only matching results; see Notes).',
     ''),
    # #1244 の Codex P1: 推薦の strictFiltering の既定、ランキングモデルの既定、refreshInterval の 0
    ('discoveryengine', 'If your filter blocks all results, the API returns generic (unfiltered) popular Documents.',
     'If your filter blocks all results, the API returns generic (unfiltered) popular Documents (the `params` description of the same request says `strictFiltering` is true by default, which returns empty results instead; set `params.strictFiltering` explicitly to get the behavior you need; see Notes).',
     'Source inconsistency: the `filter` description of `RecommendRequest` says that when the filter blocks all results "the API returns generic (unfiltered) popular Documents" unless `strictFiltering` is set to `true`, while its `params` description says "`strictFiltering`: Boolean. True by default. If set to `false`, the service returns generic (unfiltered) popular Documents instead of empty"; '
     'which applies when `params` is omitted is not stated, so set `params.strictFiltering` to `true` when you want only results that match the filter, or `false` when you want popular documents as a fallback'),
    ('discoveryengine', 'It is set to `semantic-ranker-512@latest` by default if unspecified.',
     'It is set to `semantic-ranker-512@latest` by default if unspecified (the ranking guide gives `semantic-ranker-default@latest` as the default; set `model` explicitly when you need a specific model; see Notes).',
     'Source inconsistency: the `model` description of `RankRequest` lists only `semantic-ranker-512@latest` and calls it the default, while the ranking guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking, see `ranking.md`) uses `semantic-ranker-default@latest` as the default and in its request examples; set `model` explicitly'),
    ('discoveryengine', 'If duration is set to 0, the data will be synced in real time. The streaming feature is not supported yet.',
     'If duration is set to 0, the data will be synced in real time. The streaming feature is not supported yet (the same description gives a minimum of 30 minutes, so whether `0` is accepted is unconfirmed; see Notes).',
     'Source inconsistency: the `refreshInterval` description of `DataConnector` says "If duration is set to 0, the data will be synced in real time.", then "The streaming feature is not supported yet." and "The minimum is 30 minutes and maximum is 7 days."; whether a value of `0` is accepted is not stated consistently, so use a value from 30 minutes to 7 days'),
    # #1244 の Codex P1 / P2: dataStoreSpecs の制約は複数データストアのエンジンだけ、BAP の説明の社内ビルドパス
    ('discoveryengine', "Unless it specifies exactly one data store, some request fields, such as `order_by` and `query_expansion_spec`, aren't supported and return an `INVALID_ARGUMENT` error.",
     "On such an engine, unless it specifies exactly one data store, some request fields, such as `order_by` and `query_expansion_spec`, aren't supported and return an `INVALID_ARGUMENT` error (scope made explicit; the Discovery text begins with Unless; see Notes).",
     'Rewritten from the Discovery document: the `dataStoreSpecs` description says the field "is only considered for Engines with multiple data stores" and then "Unless it specifies exactly one data store, some request fields ... return an `INVALID_ARGUMENT` error."; the table begins that sentence with "On such an engine," so the restriction reads as one for engines with multiple data stores, as the preceding sentences describe'),
    ('discoveryengine', 'Handlers convert between the two via helpers in //cloud/ml/discoveryengine/external_service/v1main/data_connector_service/lib:bap_custom_tool_util.',
     'Handlers convert between the two via internal helpers (an internal build target; see Notes).',
     'Shortened from the Discovery document: the `BAPConfigToolspecOverride` description names the internal Google build target of its conversion helpers, which is not available outside Google; this page leaves it out'),
    # #1244 の Codex P2: DataStoreSpec の条件の無い INVALID_ARGUMENT
    ('discoveryengine', 'A struct to define data stores to filter on in a search call and configurations for those data stores. Otherwise, an `INVALID_ARGUMENT` error is returned.',
     'A struct to define data stores to filter on in a search call and configurations for those data stores (for the conditions that return `INVALID_ARGUMENT`, see the `dataStoreSpecs` field of `SearchRequest`; see Notes).',
     'Shortened from the Discovery description: the `SearchRequest.DataStoreSpec` description ends with "Otherwise, an `INVALID_ARGUMENT` error is returned." without a condition; the `dataStoreSpecs` field of `SearchRequest` says that, unless it specifies exactly one data store, some request fields, such as `order_by` and `query_expansion_spec`, are not supported and return an `INVALID_ARGUMENT` error'),
    # #1244 の Codex P1: DocumentContent.mimeType の native PDF 限定とパーサーガイド、FacetKey.orderBy の対象
    ('discoveryengine', '(PDF, only native PDFs are supported for now)',
     '(PDF, only native PDFs are supported for now; the parse and chunk guide says scanned PDFs can be processed with the OCR parser for PDFs or the layout parser set in `documentProcessingConfig`, and the layout parser needs document chunking, which can\'t be turned on later for an existing data store; see Notes)',
     'Source inconsistency: the `mimeType` description of `DocumentContent` says "only native PDFs are supported for now", while the parse and chunk guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/parse-chunk-documents, see `parse-chunk-documents.md`) says "For scanned PDFs and PDFs where the text is part of an image, ... the OCR parser for PDFs can be good choice" and '
     '"If you have complex non-searchable PDFs, such as scanned PDFs with complicated hierarchy or tables, ... Google recommends layout parser instead of the OCR parser"; the same guide says "The layout parser is available only when using document chunking for RAG." and, for an existing data store, "The **Document chunking** settings can\'t be changed. If the data store doesn\'t have document chunking enabled, then you can\'t choose the layout parser."; for a scanned PDF, set one of those parsers in the data store\'s document processing config and check the result'),
    ('discoveryengine', 'The order in which documents are returned. Allowed values are: * \\"count desc\\", which means order by SearchResponse.Facet.values.count',
     'The order of the values of this facet (`SearchResponse.Facet.values`), not of the documents returned (rewritten; see Notes). Allowed values are: * \\"count desc\\", which means order by SearchResponse.Facet.values.count',
     'Corrected from the Discovery document: the `orderBy` description of `FacetSpec.FacetKey` begins "The order in which documents are returned.", but its allowed values (`count desc`, `value desc`) order `SearchResponse.Facet.values`; the order of the documents is set by `SearchRequest.orderBy`'),
    # #1244 の Codex P0: FULL の削除条件、拒否リスト取り込みの gcs_source.schema（REST は gcsSource.dataSchema）
    ('discoveryengine', 'In which case ReconciliationMode.FULL is highly recommended to avoid duplicate contents.',
     'In which case ReconciliationMode.FULL is highly recommended to avoid duplicate contents (`FULL` may delete existing documents that are not in the source location, so use it only when the source holds every document you want to keep; see Notes).',
     'Added to the Discovery description: the `FULL` value of `reconciliationMode` is described as "Calculates diff and replaces the entire document dataset. Existing documents may be deleted if they are not present in the source location." (its `enumDescriptions` entry); '
     'the table repeats this where `autoGenerateIds` recommends `FULL` and in the `reconciliationMode` row, because an import of only new or changed documents in `FULL` mode can delete the others'),
    ('discoveryengine', 'The mode of reconciliation between existing documents and the documents to be imported. Defaults to ReconciliationMode.INCREMENTAL.',
     'The mode of reconciliation between existing documents and the documents to be imported. Defaults to ReconciliationMode.INCREMENTAL. (`INCREMENTAL` inserts new documents or updates existing ones; `FULL` replaces the entire document dataset and may delete existing documents that are not in the source location; from the enum descriptions, see Notes.)',
     ''),
    ('discoveryengine', 'Supported values `gcs_source.schema` for',
     'Supported values `gcsSource.dataSchema` (corrected from `gcs_source.schema`; see Notes) for',
     'Corrected from the Discovery document: the `gcsSource` description of `ImportSuggestionDenyListEntriesRequest` names the field `gcs_source.schema`, but `GcsSource` has no `schema` field; its fields are `dataSchema` and `inputUris` (proto `data_schema`), so the table writes `gcsSource.dataSchema`'),
    # #1244 の Codex P0: Bigtable の field 名パターンの角括弧が Discovery で欠落
    ('discoveryengine', 'The name has to match the pattern `a-zA-Z0-9*`.',
     'The name has to match the pattern `[a-zA-Z0-9][a-zA-Z0-9-_]*` (restored from the source proto; see Notes).',
     'Corrected from the Discovery document: the Bigtable field name descriptions (`keyFieldName`, and `fieldName` of a column and of a column family) give the pattern as `a-zA-Z0-9*`, with the bracketed parts dropped; google/cloud/discoveryengine/v1/import_config.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1/import_config.proto) reads `[a-zA-Z0-9][a-zA-Z0-9-_]*`: '
     'a letter or digit, then letters, digits, `-` or `_`'),
    # #1244 の Codex P1 / P2: Discovery が角括弧・山括弧を落とした Engine.name の ID パターン、Chunk.dataUrls の書式、ファセット区間の例
    ('discoveryengine', 'engine should be 1-63 characters, and valid characters are /a-z0-9*/. Otherwise',
     'engine should be 1-63 characters, and valid characters are `/[a-z0-9][a-z0-9-_]*/` (pattern restored from the source proto; see Notes). Otherwise',
     'Corrected from the Discovery document: the `Engine.name` descriptions give the ID pattern as `/a-z0-9*/`, with the brackets dropped; google/cloud/discoveryengine/v1/engine.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1/engine.proto) reads `/[a-z0-9][a-z0-9-_]*/`: a lowercase letter or digit, then lowercase letters, digits, `-` or `_`, 1 to 63 characters in all'),
    ('discoveryengine', 'and the data itself: data:,',
     'and the data itself: `data:[<mediatype>][;base64],<data>` (format restored from the source proto; see Notes)',
     'Corrected from the Discovery document: the `Chunk.dataUrls` descriptions end with "data:,", with the bracketed parts dropped; google/cloud/discoveryengine/v1/chunk.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1/chunk.proto) reads `data:[<mediatype>][;base64],<data>`, for an image for example `data:image/png;base64,` followed by the base64 data'),
    ('discoveryengine', 'such as 10, 20) for facet \\"price\\". It matches [SearchRequest.FacetSpec.FacetKey.intervals.',
     'such as `[10, 20)` for facet \\"price\\" (opening bracket restored from the source proto; see Notes). It matches `SearchRequest.FacetSpec.FacetKey.intervals`.',
     'Corrected from the Discovery document: the facet value descriptions give the interval example as `10, 20)` and the reference as `[SearchRequest.FacetSpec.FacetKey.intervals`, with brackets dropped; google/cloud/discoveryengine/v1beta/search_service.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_service.proto) reads `[10, 20)` (in interval notation, `10` included and `20` excluded) and links `SearchRequest.FacetSpec.FacetKey.intervals`'),
    # #1244 の Codex P1: ControlBoostAction.filter の「No-op」は全件へのブーストを指す
    ('discoveryengine', 'Required. Specifies which products to apply the boost to. If no filter is provided all products will be boosted (No-op).',
     'Specifies which products to apply the boost to. An empty string boosts every document in the data store, as the serving controls guide says; whether a request that omits the key is accepted is unconfirmed, because the Discovery text marks the field Required. (rewritten; the Discovery text also calls this case No-op; see Notes).',
     'Source inconsistency: the `filter` description of the boost actions says "Required." and "If no filter is provided all products will be boosted (No-op)."; the serving controls guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/configure-serving-controls, see `configure-serving-controls.md`) says '
     '"If this field is empty, then the boost is applied to all documents in the data store." and "If you don\'t specify a filter, then the boost is applied to all documents in the data store."; so an empty string boosts every document; the guide also says that an unspecified filter does, but the Discovery text marks the field `Required.`, so whether REST accepts a request that omits the key is unconfirmed (send an empty string to boost all documents)'),
    # #1244 の Codex P1: SharePoint の例のテナント名が Discovery で欠落（`-my` は無効なホストラベル）
    ('discoveryengine', 'e.g., \\"-my\\". This is different from the instance_uri which is the full URL of the 3P app e.g., \\"https://-my.sharepoint.com\\".',
     'e.g., \\"YOUR_TENANT-my\\". This is different from the instance_uri which is the full URL of the 3P app e.g., \\"https://YOUR_TENANT-my.sharepoint.com\\" (tenant placeholder added; see Notes).',
     'Corrected from the Discovery document: the `instanceName` description of `ThirdPartyOauthConfig` gives the examples `-my` and `https://-my.sharepoint.com`, with the tenant name dropped (`-my` is not a valid host label); '
     'google/cloud/discoveryengine/v1beta/data_store.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/data_store.proto) gives the same examples with a sample tenant name in front of `-my`; this page writes the tenant as the placeholder `YOUR_TENANT`, to be replaced with your SharePoint tenant name'),
    # #1243 の Codex P1: Supported functions の箇条書きが平坦化され、乗算の項が 4 項目に見える
    ('discoveryengine', 'Supported functions: * double * relevance_score * double * dotProduct(embedding_field_path)',
     'Supported functions: `double * relevance_score` and `double * dotProduct(embedding_field_path)` (list restored from the source proto; each item is one product term; see Notes)',
     'Corrected from the Discovery document: the `rankingExpression` descriptions flatten the list of supported functions into '
     '`Supported functions: * double * relevance_score * double * dotProduct(embedding_field_path)`; google/cloud/discoveryengine/v1beta/search_service.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_service.proto) '
     'has two list items, `double * relevance_score` and `double * dotProduct(embedding_field_path)`, each a coefficient multiplied by a function'),
    # #1243 の Codex P1: streamAssist の file_ids と RANK_BY_EMBEDDING の relevance_score / relevanceScore
    ('discoveryengine', 'Empty query is only supported if `file_ids` are provided.',
     'Empty query is only supported if `file_ids` are provided (no `file_ids` or `fileIds` field appears in the `StreamAssistRequest` or `Query` schemas of this Discovery document, so how to provide them is not stated; see Notes).',
     'Source inconsistency: the `query` description of the `StreamAssistRequest` schemas says "Empty query is only supported if `file_ids` are provided", but the `StreamAssistRequest` and `Query` schemas of the v1, v1alpha and v1beta Discovery documents have no `file_ids` / `fileIds` field; '
     'do not send an empty `query` relying on this sentence until you find where the API takes the file IDs'),
    ('discoveryengine', '`relevance_score`: pre-defined keywords, used for measure relevance between query and document.',
     '`relevance_score`: pre-defined keywords, used for measure relevance between query and document (the custom ranking guide writes it as `relevanceScore` for `RANK_BY_EMBEDDING`; which spelling the API accepts is not stated, see Notes).',
     'Source inconsistency: for `RANK_BY_EMBEDDING`, the `rankingExpression` descriptions use `relevance_score` (the `Supported functions:` items `double * relevance_score` and `double * dotProduct(embedding_field_path)`), while the custom ranking guide (https://docs.cloud.google.com/generative-ai-app-builder/docs/custom-ranking, see `custom-ranking.md`) writes "(`double * relevanceScore`)"; '
     'the same guide lists `relevance_score` among the signals for `RANK_BY_FORMULA`. Check which spelling the API version you use accepts before you rely on it'),
    # #1243 の Codex P1: PurgeUserEventsRequest.force は現行では保護にならない
    ('discoveryengine', 'without deleting any user events. This field will default to false if not included in the request.',
     'without deleting any user events. This field will default to false if not included in the request. (Today, `force: false` or an omitted `force` does not protect anything: the request permanently deletes every purgeable event that matches `filter`; the purge-count behavior described for `false` applies only once development is complete. See Notes.)',
     'Added to the Discovery description: the `force` description of `PurgeUserEventsRequest` says the field "is currently not supported" and that purge requests "will permanently delete all purgeable events", and describes what `force: false` will do "once the development is complete"; '
     'the table therefore states that today `force: false` or an omitted `force` still deletes the matching events. Confirm the `filter` before you send the request (see `references/user-events-autocomplete/manage-user-events.md`)'),
    # #1243 の Codex P1 / P2: trainDataPath の列順と feedback の add-feedback をフィールド表からも Notes へ参照する
    ('discoveryengine', 'Each line should have the doc_id and query_id and score (number).', 'Each line should have the doc_id and query_id and score (number) (this order differs from the header and the example below, which put the query ID first; see Notes).', ''),
    ('discoveryengine', 'This field is optional except for the `add-feedback` event types.', 'This field is optional except for the `add-feedback` event types (`add-feedback` is not among the `eventType` values this schema lists, and whether the API accepts it is unconfirmed; see Notes).', ''),
    # #1243 の Codex P1: is_nan の戻り値の不一致をフィールド表からも示す（原文は REST_ERRATA の Notes に引用）
    ('discoveryengine', '`is_nan(signal)` -- returns 0 if signal is NaN, 1 otherwise.', '`is_nan(signal)` -- tests whether signal is NaN; the value it returns for a NaN signal is unconfirmed, because the Discovery text and the custom ranking guide give opposite values (rewritten; see Notes).', ''),
    # #1243 の Codex P1: freshness の dayTimeDuration、TypedValue の上付き、Duration の REST JSON、ranking 例のシグナル
    ('discoveryengine', 'The value must be formatted as an XSD `dayTimeDuration` value (a restricted subset of an ISO 8601 duration value). The pattern for this is: `nDnM]`.', 'The value is a duration in the pattern `[nD][T[nH][nM][nS]]`, written without a leading `P`, for example `2DT12H` (rewritten from the Discovery text, which calls it an XSD `dayTimeDuration` value; see Notes).', 'Corrected from the Discovery document: the freshness `attributeValue` descriptions (boost control points) read "The value must be formatted as an XSD `dayTimeDuration` value (a restricted subset of an ISO 8601 duration value). The pattern for this is: `nDnM]`."; the bracketed parts of the pattern were dropped, and google/cloud/discoveryengine/v1beta/control.proto (https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/control.proto) and google/cloud/discoveryengine/v1beta/search_service.proto (https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_service.proto), googleapis commit 56eddd2, read "The pattern for this is: `[nD][T[nH][nM][nS]]`.". The XSD wording does not match the pattern: the lexical form of the XSD `dayTimeDuration` type (https://www.w3.org/TR/xmlschema11-2/#dayTimeDuration) requires a leading `P`, while the pattern, the examples of some of the same descriptions (`5D`, `3DT12H30M`, `T24H`) and the boost search results guide (`2DT12H`, https://docs.cloud.google.com/generative-ai-app-builder/docs/boost-search-results, see `boost-search-results.md`) have none, so this page states the product notation; neither source says whether the API also accepts the `P` form'),
    ('*', 'Its magnitude is approximately \\u00b110\\u00b1300 and', 'Its magnitude is approximately \\u00b110^\\u00b1300 (superscript restored from the source proto; not in the official docs: as an IEEE 754 binary64 value, a finite value lies between `-1.7976931348623157e308` and `1.7976931348623157e308`; see Notes) and', 'Corrected from the Discovery document: the `doubleValue` description of `TypedValue` reads "approximately ±10±300", with the superscript markup dropped; google/monitoring/v3/common.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/monitoring/v3/common.proto) writes `&plusmn;10<sup>&plusmn;300</sup>`, shown here as `±10^±300`. Not in the official docs: the largest finite double (IEEE 754 binary64) is about `1.7976931348623157e308`'),
    ('*', 'Its range is approximately \\u00b19.2x1018.', 'Its range is approximately \\u00b19.2x10^18 (superscript restored from the source proto; see Notes).', 'Corrected from the Discovery document: the `int64Value` description of `TypedValue` reads "approximately ±9.2x1018", with the superscript markup dropped; google/monitoring/v3/common.proto (googleapis commit 56eddd2) writes `&plusmn;9.2x10<sup>18</sup>`, shown here as `±9.2x10^18`. Not in the official docs: a signed 64-bit integer ranges from `-9223372036854775808` to `9223372036854775807`'),
    ('*', 'would be represented as { seconds: -14400 }.', 'would be represented as { seconds: -14400 } (in REST JSON, the string `\\"-14400s\\"`; see Notes).', 'Adapted from the Discovery document: `utcOffset` of `DateTime` is a `google.protobuf.Duration` (`format: google-duration`); the example `{ seconds: -14400 }` is the proto message form, and in REST JSON a Duration is a string of seconds ending in `s` (the protobuf JSON mapping, https://protobuf.dev/programming-guides/json/), so this page adds `"-14400s"`'),
    ('discoveryengine', 'then MediaInfo.media_progress_duration.seconds should be set to 90.', 'then MediaInfo.media_progress_duration.seconds should be set to 90 (in REST JSON, `\\"mediaProgressDuration\\": \\"90s\\"`; see Notes).', 'Adapted from the Discovery document: `mediaProgressDuration` is a `google.protobuf.Duration` (`format: google-duration`); the description sets its proto field `seconds`, and in REST JSON a Duration is a string of seconds ending in `s` (the protobuf JSON mapping, https://protobuf.dev/programming-guides/json/), so this page adds `"mediaProgressDuration": "90s"`'),
    ('discoveryengine', 'also add constant 0.3 adjustment to the final score if `semantic_similarity_score` is NaN.', 'also add the term `0.3 * is_nan(keyword_similarity_score)`, which tests `keyword_similarity_score` (corrected; the Discovery text names `semantic_similarity_score`; whether the term adds 0.3 for a NaN or a non-NaN value depends on the `is_nan` return value, see Notes).', 'Corrected from the Discovery document: the second `rankingExpression` formula example, `0.2 * exp(fill_nan(semantic_similarity_score, 0)) + 0.3 * is_nan(keyword_similarity_score)`, is explained as adding "constant 0.3 adjustment to the final score if `semantic_similarity_score` is NaN"; its `is_nan` term tests `keyword_similarity_score`, so this page names that signal and does not say for which value the 0.3 is added'),
    # #1243 の Codex P0 / P2: filter 例の ANY の引用符、semantic_smilarity_score の誤記
    ('discoveryengine', 'name:\'ANY(\\"king kong\\")\'', 'name: ANY(\\"king kong\\") (quoting corrected; see Notes)', 'Corrected from the Discovery document: the `filter` descriptions give the example `filter --> name:\'ANY("king kong")\'`, which puts the whole `ANY(...)` in single quotes; the filter syntax page (https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata, see `filter-search-metadata.md`) writes `ANY` as an operator whose arguments are quoted strings (`category: ANY("persona_A")`), so this page shows `name: ANY("king kong")`; inside a JSON request body the inner double quotes are escaped (`"filter": "category: ANY(\\"persona_A\\")"` on that page)'),
    ('discoveryengine', '`semantic_smilarity_score`', '`semantic_similarity_score` (spelling corrected; see Notes)', 'Corrected from the Discovery document: the `rankingExpression` descriptions spell the signal `semantic_smilarity_score` in two of the example explanations; the same descriptions list the supported signal as `semantic_similarity_score`, which this page uses'),
    # #1243 の Codex P0 / #1242 の P2: GcsTrainingInput の gs:/// と title の引用符、LanguageInfo.region の空のコードスパン
    ('discoveryengine', 'The data path format is `gs:///`.', 'The data path format is `gs://<bucket_to_data>/<jsonl_file_name>` (placeholders restored from the source proto; see Notes).', 'Corrected from the Discovery document: the `corpusDataPath` and `queryDataPath` descriptions (`GcsTrainingInput`) give the data path format as `gs:///`, with the placeholders dropped; in google/cloud/discoveryengine/v1beta/search_tuning_service.proto (and the v1 and v1alpha files; googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_tuning_service.proto) both comments read "The data path format is `gs://<bucket_to_data>/<jsonl_file_name>`.", which this page shows'),
    ('discoveryengine', 'whose format should be `gs:///`.', 'whose format should be `gs://<bucket_to_data>/<tsv_file_name>` (placeholders restored from the source proto; see Notes).', 'Corrected from the Discovery document: the `trainDataPath` description (`GcsTrainingInput`) gives the format as `gs:///`; in google/cloud/discoveryengine/v1beta/search_tuning_service.proto (and the v1 and v1alpha files; googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/search_tuning_service.proto) the comment reads "`gs://<bucket_to_data>/<tsv_file_name>`", which this page shows'),
    ('discoveryengine', 'Example: `{\\"_id\\": \\"doc1\\", title: \\"relevant doc\\", \\"text\\": \\"relevant text\\"}`', 'Example: `{\\"_id\\": \\"doc1\\", \\"title\\": \\"relevant doc\\", \\"text\\": \\"relevant text\\"}` (key `title` quoted; corrected, see Notes)', 'Corrected from the Discovery document: the `corpusDataPath` example line reads `{"_id": "doc1", title: "relevant doc", "text": "relevant text"}`, with the key `title` unquoted (the source proto comment is the same); a JSONL line must be valid JSON, where object keys are strings in double quotes, so this page quotes it'),
    ('discoveryengine', '`en` -> ``.', '`en` -> an empty string (see Notes).', 'Clarified from the Discovery document: the `region` description of the language info ends "`en` -> ``." with an empty code span, as does the comment in google/cloud/discoveryengine/v1beta/data_store.proto (googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1beta/data_store.proto); for a tag with no region, `region` holds the empty string (the proto3 default for `string`), and under the proto3 JSON mapping a field with its default value may be left out of the response'),
    # #1242 の Codex P0: Discovery が Dialogflow エージェント名の `<...>` を落とした。原文は googleapis 56eddd2 の engine.proto
    ('discoveryengine', 'Format: `projects//locations//agents/`', 'Format: `projects/<Project ID>/locations/<Location ID>/agents/<Agent ID>` (placeholders restored from the source proto; see Notes)',
     'Corrected from the Discovery document: the `dialogflowAgentToLink` (`ChatEngineConfig`) and `dialogflowAgent` (`ChatEngineMetadata`) descriptions give the format `projects//locations//agents/`, with the placeholders dropped; '
     'in google/cloud/discoveryengine/v1/engine.proto (and the v1beta and v1alpha files; googleapis commit 56eddd2, https://github.com/googleapis/googleapis/blob/56eddd2a45213efec86ad4a36246923b0b7a1a58/google/cloud/discoveryengine/v1/engine.proto) '
     'both comments read "Format: `projects/<Project ID>/locations/<Location ID>/agents/<Agent ID>`.", which this page shows'),
    # ホスト名の直後の `//`（Discovery の原文。プレースホルダーの欠落ではない）を 1 つにする
    ('*', 'https://cloud.google.com//compute/docs/networks-and-firewalls#networks', 'https://cloud.google.com/compute/docs/networks-and-firewalls#networks',
     'Corrected from the Discovery document: the link https://cloud.google.com//compute/docs/networks-and-firewalls#networks has a double slash after the host name; this page shows it as https://cloud.google.com/compute/docs/networks-and-firewalls#networks'),
    ('*', 'https://cloud.google.com//dataproc/docs/concepts/configuring-clusters/customer-managed-encryption#use_cmek_with_cluster_data', 'https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/customer-managed-encryption#use_cmek_with_cluster_data',
     'Corrected from the Discovery document: the link https://cloud.google.com//dataproc/docs/concepts/configuring-clusters/customer-managed-encryption#use_cmek_with_cluster_data has a double slash after the host name; this page shows it as https://cloud.google.com/dataproc/docs/concepts/configuring-clusters/customer-managed-encryption#use_cmek_with_cluster_data'),
    ('*', 'https://cloud.google.com//data-catalog/docs/fully-qualified-names', 'https://cloud.google.com/data-catalog/docs/fully-qualified-names',
     'Corrected from the Discovery document: the link https://cloud.google.com//data-catalog/docs/fully-qualified-names has a double slash after the host name; this page shows it as https://cloud.google.com/data-catalog/docs/fully-qualified-names'),
    ('*', 'https://developers.google.com//workspace/drive/api/guides/transfer-file', 'https://developers.google.com/workspace/drive/api/guides/transfer-file',
     'Corrected from the Discovery document: the link https://developers.google.com//workspace/drive/api/guides/transfer-file has a double slash after the host name; this page shows it as https://developers.google.com/workspace/drive/api/guides/transfer-file'),
    ('*', 'https://cloud.google.com//apis/design/resource_names#relative_resource_name', 'https://cloud.google.com/apis/design/resource_names#relative_resource_name',
     'Corrected from the Discovery document: the link https://cloud.google.com//apis/design/resource_names#relative_resource_name has a double slash after the host name; this page shows it as https://cloud.google.com/apis/design/resource_names#relative_resource_name'),
    # google.iam.v1 の PolicyName.region（dataform / iap 等が同梱）は社内の参照先を挙げる
    # 置換後の文を空にしない（Notes はページに置換後の文があるときだけ出すため、空だと全ページに出る）
    ('*', 'for Policies owned by global IAM. Must name a region from prodspec/cloud-iam-cloudspec for Regional IAM Policies, see go/iam-faq#where-is-iam-currently-deployed. ',
     'for Policies owned by global IAM. (A sentence on regional IAM policies that points to Google-internal references is left out; see Notes.) ',
     'Shortened from the Discovery document: the `PolicyName.region` description has one more sentence on regional IAM policies, which points to two Google-internal references (a region list and an FAQ page); '
     'they are not reachable outside Google, so the sentence is left out. No public page retrieved for this skill lists the regions of regional IAM policies'),
    ('datacatalog', 'The type of the entry. For details, see [`EntryType`](#entrytype).', 'The type of the entry; the values of the `EntryType` enum are listed below.',
     'Adapted from the Discovery document: the `type` description of `GoogleCloudDatacatalogV1Entry` reads "The type of the entry. For details, see `EntryType`." with a link to the `entrytype` anchor of the official REST reference page; '
     'that anchor does not exist on this page, so the cell refers to the enum values listed in the same cell'),
    ('bigquery', 'Currently, only views are supported, but additional target types may be added in the future.',
     'Currently, only views are supported, but additional target types may be added in the future. (The Discovery enum also lists `ROUTINES`; the official docs confirm only `VIEWS`; see Notes.)',
     'Unconfirmed in the official docs: the `targetTypes` description of `DatasetAccessEntry` says "Currently, only views are supported", while its enum lists `TARGET_TYPE_UNSPECIFIED`, `VIEWS` and `ROUTINES` '
     '(enumDescriptions: "This entry applies to views in the dataset." and "This entry applies to routines in the dataset."; the same in `google/cloud/bigquery/v2/dataset.proto` at commit `5ce0245`). '
     'The authorized datasets guide (https://docs.cloud.google.com/bigquery/docs/authorized-datasets, retrieved 2026-11-21) sets `target_types` only to `VIEWS`, and no page retrieved for this skill states that `ROUTINES` is accepted; '
     'to authorize a routine of another dataset, the dataset resource has the separate `access[].routine` entry (https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/datasets, retrieved 2026-11-21). Use `VIEWS` for an authorized dataset'),
    # コードスパン全体を置き換える（スパンの途中から置き換えると、Notes を出す判定の esc() がスパンの境界を誤る）
    ('bigqueryconnection', 'Example: `projects/[kms_project_id]/locations/[region]/keyRings/[key_region]/cryptoKeys/[key]`', 'Example: `projects/[kms_project_id]/locations/[region]/keyRings/[key_ring_id]/cryptoKeys/[key]` (key ring placeholder corrected; see Notes)',
     'Corrected from the Discovery document: the `kmsKeyName` example of `Connection` is `projects/[kms_project_id]/locations/[region]/keyRings/[key_region]/cryptoKeys/[key]`; the segment after `keyRings/` is the key ring ID '
     '(a Cloud KMS key name is `projects/PROJECT_ID/locations/LOCATION/keyRings/KEY_RING/cryptoKeys/KEY_NAME`), so the example shows `[key_ring_id]` in place of `[key_region]`'),
    # RemoteFunctionOptions.endpoint: 例のプロジェクト ID にアンダースコア（プロジェクト ID に使えない）
    ('bigquery', 'https://us-east1-my_gcf_project.cloudfunctions.net/remote_add',
     'https://us-east1-my-gcf-project.cloudfunctions.net/remote_add (project ID in the example corrected; see Notes)',
     'Corrected from the Discovery document: the `endpoint` example of `RemoteFunctionOptions` is `https://us-east1-my_gcf_project.cloudfunctions.net/remote_add`; a Google Cloud project ID contains only lowercase letters, digits and hyphens, '
     'so the example uses `my-gcf-project` (the remote-function examples of the GoogleSQL reference in this skill use `your-project` and `myproject`)'),
    # RowAccessPolicy.filterPredicate: 他テーブル参照の禁止は REST リファレンスの記述。DDL のサブクエリとの関係は REST_ERRATA の Notes
    ('bigquery', 'References to other tables, routines, and temporary functions are not supported.',
     'References to other tables, routines, and temporary functions are not supported (the documented restriction of the REST resource; to create a policy whose filter uses a subquery on a lookup table, use the GoogleSQL `CREATE ROW ACCESS POLICY` statement instead; see Notes).', None),
    # AuditLogConfig の説明の例は親の AuditConfig.auditLogConfigs（proto 名）。要素の値として REST JSON 名で示す（2 種類の原文、'*' は未適用でも止めない）
    ('*', 'Example: { \\"audit_log_configs\\": [ { \\"log_type\\": \\"DATA_READ\\", \\"exempted_members\\": [ \\"user:jose@example.com\\" ] }, { \\"log_type\\": \\"DATA_WRITE\\" } ] } This enables', 'Example (two `AuditLogConfig` values, the elements of `auditLogConfigs` in an `AuditConfig`, with REST JSON field names; example corrected, see Notes): `{ \\"logType\\": \\"DATA_READ\\", \\"exemptedMembers\\": [ \\"user:jose@example.com\\" ] }` and `{ \\"logType\\": \\"DATA_WRITE\\" }`. This enables', 'Corrected from the Discovery document: the `AuditLogConfig` description gives the example `{ "audit_log_configs": [ { "log_type": "DATA_READ", "exempted_members": [ "user:jose@example.com" ] }, { "log_type": "DATA_WRITE" } ] }`, which is the `auditLogConfigs` array of the parent `AuditConfig` written with proto field names, not an `AuditLogConfig` value; the `AuditLogConfig` example above shows the two array elements as `AuditLogConfig` values with the REST JSON (camelCase) field names `logType` and `exemptedMembers` (a whole `AuditConfig` with the same values in REST JSON: `{ "service": "allServices", "auditLogConfigs": [ { "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }, { "logType": "DATA_WRITE" } ] }`)'),
    ('*', 'Example:\\n\\n    {\\n      \\"audit_log_configs\\": [\\n        {\\n          \\"log_type\\": \\"DATA_READ\\",\\n          \\"exempted_members\\": [\\n            \\"user:jose@example.com\\"\\n          ]\\n        },\\n        {\\n          \\"log_type\\": \\"DATA_WRITE\\"\\n        }\\n      ]\\n    }\\n\\nThis enables', 'Example (two `AuditLogConfig` values, the elements of `auditLogConfigs` in an `AuditConfig`, with REST JSON field names; example corrected, see Notes): `{ \\"logType\\": \\"DATA_READ\\", \\"exemptedMembers\\": [ \\"user:jose@example.com\\" ] }` and `{ \\"logType\\": \\"DATA_WRITE\\" }`. This enables', None),
    # SparkOptions: main_jar_uri は存在しない（mainFileUri）。REST JSON 名で書く
    ('bigquery', 'Exactly one of main_class and main_jar_uri field should be set for Java/Scala language type.', 'Exactly one of `mainClass` and `mainFileUri` should be set for Java/Scala language type (REST JSON field names; corrected, see Notes).', "Corrected from the Discovery document: the `mainClass` description of `SparkOptions` says \"Exactly one of main_class and main_jar_uri field should be set for Java/Scala language type.\"; there is no `main_jar_uri` field in the Discovery document or the proto, and the `mainFileUri` description of the same message says \"Exactly one of main_class and main_file_uri field should be set for Java/Scala language type.\" (`google/cloud/bigquery/v2/routine.proto`, " + _GA5CE + "google/cloud/bigquery/v2/routine.proto, commit `5ce0245`, retrieved 2026-11-21). Both rows use the REST JSON field names `mainClass` and `mainFileUri`; `definition_body` in the `mainFileUri` description is `Routine.definitionBody`"),
    ('bigquery', 'Exactly one of the definition_body field and the main_file_uri field must be set for Python. Exactly one of main_class and main_file_uri field should be set for Java/Scala language type.', 'Exactly one of `definitionBody` (a field of the `Routine`, not of `SparkOptions`) and `mainFileUri` must be set for Python. Exactly one of `mainClass` and `mainFileUri` should be set for Java/Scala language type (REST JSON field names; see Notes).', None),
    # QueryRequest.queryResultsFormat: QueryResponse.results_schema / results は proto の oneof 名で、REST JSON のフィールドは arrowSchema / arrowRecordBatch
    ('bigquery', '`QueryResponse.results_schema` field',
     '`QueryResponse.arrowSchema` field (the Discovery text names the proto `oneof` group `results_schema`; field name corrected, see Notes)',
     'Corrected from the Discovery document: the `queryResultsFormat` description of `QueryRequest` says the schema "will be provided in `QueryResponse.results_schema` field" and the first page "in `QueryResponse.results` field"; the same text is in the proto. '
     'In the proto, `results_schema` and `results` are the names of two `oneof` groups of `QueryResponse`, not fields: `oneof results_schema` has the single member `arrow_schema` ("Output only. Arrow schema") and `oneof results` has the single member `arrow_record_batch` ("Output only. Serialized row data in Arrow RecordBatch format."), '
     'which are `arrowSchema` and `arrowRecordBatch` in the `QueryResponse` table; both groups are marked "This feature is not yet available." '
     '(`google/cloud/bigquery/v2/job.proto`, ' + _GA5CE + 'google/cloud/bigquery/v2/job.proto, commit `5ce0245`, retrieved 2026-11-21)'),
    ('bigquery', '`QueryResponse.results` field',
     '`QueryResponse.arrowRecordBatch` field (the Discovery text names the proto `oneof` group `results`; field name corrected, see Notes)', None),
    # QueryRequest.useLegacySql: flattenResults は JobConfigurationQuery（jobs.insert）のフィールドで、QueryRequest（jobs.query）には無い。
    # 先頭の引用符で QueryRequest の説明（"Optional." で始まらない）だけに当てる
    ('bigquery', '"Specifies whether to use BigQuery\'s legacy SQL dialect for this query. The default value is true. If set to false, the query uses BigQuery\'s [GoogleSQL](https://docs.cloud.google.com/bigquery/docs/introduction-sql). When useLegacySql is set to false, the value of flattenResults is ignored; query will be run as if flattenResults is false."',
     '"Specifies whether to use BigQuery\'s legacy SQL dialect for this query. The default value is true. If set to false, the query uses BigQuery\'s [GoogleSQL](https://docs.cloud.google.com/bigquery/docs/introduction-sql). (A sentence about `flattenResults`, which is not a field of `QueryRequest`, is left out; see Notes.)"', None),
    # ListTransferLogsResponse.nextPageToken: 次ページは同じ一覧メソッドの pageToken に渡す（GetTransferRunLogRequest は存在しない）
    ('bigquerydatatransfer', 'this token can be used as the `GetTransferRunLogRequest.page_token` to request',
     'this token can be used as the `pageToken` query parameter of the same `transferLogs.list` method (`ListTransferLogsRequest.page_token`; request type name corrected, see Notes) to request',
     'Corrected from the Discovery document: the `nextPageToken` description of `ListTransferLogsResponse` says the token "can be used as the `GetTransferRunLogRequest.page_token`"; the same text is in the proto. '
     'There is no `GetTransferRunLogRequest` message or method in the proto or the Discovery document. The response is returned by `transferLogs.list` (with and without `locations` in the path), whose request message is `ListTransferLogsRequest`, '
     'and its `page_token` ("Pagination token ... Use the `page_token` value to request the next page of list results") is the `pageToken` query parameter of those methods '
     '(`google/cloud/bigquery/datatransfer/v1/datatransfer.proto`, ' + _GA5CE + 'google/cloud/bigquery/datatransfer/v1/datatransfer.proto, commit `5ce0245`, retrieved 2026-11-21)'),
    # RowAccessPolicy の creationTime / lastModifiedTime: 型は google-datetime（RFC 3339 の文字列）で、エポックミリ秒ではない
    ('bigquery', 'The time when this row access policy was created, in milliseconds since the epoch.',
     'The time when this row access policy was created, as an RFC 3339 timestamp string (the `google-datetime` format; corrected, see Notes).',
     'Corrected from the Discovery document: the `creationTime` and `lastModifiedTime` descriptions of `RowAccessPolicy` read "The time when this row access policy was created, in milliseconds since the epoch." '
     '(likewise "was last modified"); the same text is in the REST reference (https://docs.cloud.google.com/bigquery/docs/reference/rest/v2/rowAccessPolicies, retrieved 2026-11-21) and the proto. The fields are `google.protobuf.Timestamp` in the proto '
     '(`google/cloud/bigquery/v2/row_access_policy.proto`, ' + _GA5CE + 'google/cloud/bigquery/v2/row_access_policy.proto, commit `5ce0245`), `format: google-datetime` in the Discovery document, and the REST reference types them as a string in the `google.protobuf.Timestamp` format, '
     'so the JSON value is an RFC 3339 timestamp string (for example `2026-01-01T00:00:00Z`), not a number of milliseconds'),
    ('bigquery', 'The time when this row access policy was last modified, in milliseconds since the epoch.',
     'The time when this row access policy was last modified, as an RFC 3339 timestamp string (the `google-datetime` format; corrected, see Notes).', None),
    # AddGranteesRequest / RemoveGranteesRequest: proto の `data_policy` フィールドは REST では URL のパス変数（body に入れない）
    ('bigquerydatapolicy', 'The target data policy is determined by the `data_policy` field.',
     'The target data policy is the one named in the URL path (`{+dataPolicy}` of `addGrantees` / `removeGrantees`, a required path parameter); the request body carries only `grantees` (corrected; see Notes).',
     'Corrected from the Discovery document: the `grantees` descriptions of `AddGranteesRequest` and `RemoveGranteesRequest` read "The target data policy is determined by the `data_policy` field."; '
     'in the proto, `data_policy` is a field of the request message that the HTTP binding maps to the URL path (`post: \"/v2/{data_policy=projects/*/locations/*/dataPolicies/*}:addGrantees\"`, likewise `:removeGrantees`), '
     'and the Discovery document has no `dataPolicy` property in these request schemas; the methods take it as the required path parameter `dataPolicy` (`v2/{+dataPolicy}:addGrantees`, `v2/{+dataPolicy}:removeGrantees`), so the policy name goes in the URL, not in the body '
     '(`google/cloud/bigquery/datapolicies/v2/datapolicy.proto`, ' + _GA5CE + 'google/cloud/bigquery/datapolicies/v2/datapolicy.proto, commit `5ce0245`, retrieved 2026-11-21)'),
    # google.iam.v1 の共通メッセージ。多数の API の Discovery document が同じ原文を持つため全 API に適用する（'*' は未適用検査の対象外）
    ('*', 'A subset of `TestPermissionsRequest.permissions` that the caller is allowed.',
     'A subset of `TestIamPermissionsRequest.permissions` that the caller is allowed (request type name corrected; see Notes).',
     'Corrected from the Discovery document: the `TestIamPermissionsResponse.permissions` description reads "A subset of `TestPermissionsRequest.permissions` that the caller is allowed."; '
     'the same text is in the `google.iam.v1` proto, where the request message of `TestIamPermissions` is `TestIamPermissionsRequest` (`google/iam/v1/iam_policy.proto`, ' + _GA5CE + 'google/iam/v1/iam_policy.proto, commit `5ce0245`, retrieved 2026-11-21)'),
    ('bigqueryreservation',
     'reservations: `` and `` In this example, deletion of the `` assignment won\'t affect the other assignment ``.',
     'reservations: `<organizationA, res1>` and `<project1, res1>` In this example, deletion of the `<organizationA, res1>` assignment won\'t affect the other assignment `<project1, res1>`.',
     'Restored from the source proto: in the `assignments.delete` and `assignments.list` descriptions, the Discovery document shows the assignments as empty code spans because it drops angle-bracket pairs; '
     'this page shows them as the proto comments read: "associations between entities and reservations: `<organizationA, res1>` and `<project1, res1>`" and, for DeleteAssignment, '
     '"In this example, deletion of the `<organizationA, res1>` assignment won\'t affect the other assignment `<project1, res1>`." '
     '(`google/cloud/bigquery/reservation/v1/reservation.proto`, ' + _GA5CE + 'google/cloud/bigquery/reservation/v1/reservation.proto, commit `5ce0245`, retrieved 2026-11-19)'),
    ('bigqueryreservation',
     'reservations: `` and `` In this example, ListAssignments',
     'reservations: `<organizationA, res1>` and `<project1, res1>` In this example, ListAssignments', None),
    ('bigquery', 'The syntax is `labels.[:]`', 'The syntax is `labels.<name>[:<value>]`',
     'Restored from the source proto: the Discovery document shows the label filter syntax in the `filter` description of `bigquery.datasets.list` as `labels.[:]` because it drops angle-bracket placeholders; '
     'this page shows it as the proto comment reads: "The syntax is `labels.<name>[:<value>]`." '
     '(`google/cloud/bigquery/v2/dataset.proto`, ' + _GA5CE + 'google/cloud/bigquery/v2/dataset.proto, commit `5ce0245`, retrieved 2026-11-19)'),
    ('dataform', r'`filter=\"display_name=\"MyFolder\"\"`', r'`display_name=\"MyFolder\"` (the value of `filter`; URL-encode it in a query string)',
     'Corrected from the Discovery document: the `filter` example of the Dataform folder and repository list methods reads `filter="display_name="MyFolder""`, which nests the same quotes; '
     'this page shows the parameter value `display_name="MyFolder"` (URL-encode it in a query string)'),
    ('bigqueryreservation', '`projects/*/locations/*reservations/*`', '`projects/*/locations/*/reservations/*`',
     'Corrected from the Discovery document: the `searchAssignments` and `searchAllAssignments` descriptions write the `ListAssignments` parent as `projects/*/locations/*reservations/*` (no `/` before `reservations`); '
     'this page shows `projects/*/locations/*/reservations/*`, the format of the reservation resource name'),
    ('dataform', 'parameters provided to `QueryUserRootFolderContents`,', 'parameters provided to `queryUserRootContents`,',
     'Corrected from the Discovery document: the `pageToken` descriptions of `queryUserRootContents` and `searchFiles` name the request message or an RPC name (`QueryUserRootFolderContents`, `SearchFilesRequest`) as the previous call and as the call whose parameters must match; '
     'this page names the methods (`queryUserRootContents`, `searchFiles`)'),
    ('dataform', 'parameters provided to `SearchFilesRequest`,', 'parameters provided to `searchFiles`,', None),
    ('dataform', 'received from a previous `SearchFilesRequest` call', 'received from a previous `searchFiles` call', None),
    ('bigquery', r'Example: selected_fields = \"a,e.d.f\";', r'Example: `selectedFields=a%2Ce.d.f` (the value `a,e.d.f`, URL-encoded in the query string);',
     'Corrected from the Discovery document: the `selectedFields` example of `bigquery.tabledata.list` reads `selected_fields = "a,e.d.f";`, the proto field name; '
     'the REST query parameter is `selectedFields`, so this page shows `selectedFields=a%2Ce.d.f`'),
    ('bigquery', 'In this case, the Upload URI accepts the job configuration and the data as two distinct multipart MIME parts.',
     'In this case, with `uploadType=multipart`, the Upload URI accepts the job configuration and the data as two distinct multipart MIME parts; with `uploadType=resumable`, the request that starts the session sends only the job configuration as its JSON body, and the data is sent to the session URI that the response returns.',
     'Adapted from the Discovery document: the `bigquery.jobs.insert` description says only "In this case, the Upload URI accepts the job configuration and the data as two distinct multipart MIME parts."; '
     'the summary names `uploadType=multipart` for that form and adds the `uploadType=resumable` session start, which the media upload protocols of the same Discovery document define (see the Media upload lines)'),
    # 表のセルで、Discovery が落とした書式を原典 proto の形に戻す（Notes は REST_ERRATA の各項目）
    ('analyticshub', 'Values are of the form `projects//instances//tables/`.', 'Values are of the form `projects/<project>/instances/<instance>/tables/<table>` (placeholders restored from the source proto; see Notes).', None),
    ('analyticshub', 'projects/subscriberproject/subscriptions/subscriptions/sub_id', 'projects/subscriberproject/subscriptions/sub_id (corrected: the Discovery document repeats `subscriptions`; see Notes)', None),
    ('analyticshub', 'metadata to `x-goog-pubsub-:` headers of the HTTP request. Writes the Pub/Sub message attributes to `:` headers of the HTTP request.', 'metadata to `x-goog-pubsub-<KEY>:<VAL>` headers of the HTTP request. Writes the Pub/Sub message attributes to `<KEY>:<VAL>` headers of the HTTP request (placeholders restored from the source proto; see Notes).', None),
    ('analyticshub', "Required. JavaScript code that contains a function `function_name` with the below signature: ``` /** * Transforms a Pub/Sub message. * @return {(Object)>|null)} - To * filter a message, return `null`. To transform a message return a map * with the following keys: * - (required) 'data' : {string} * - (optional) 'attributes' : {Object} * Returning empty `attributes` will remove all attributes from the * message. * * @param {(Object)>} Pub/Sub * message. Keys: * - (required) 'data' : {string} * - (required) 'attributes' : {Object} * * @param {Object} metadata - Pub/Sub message metadata. * Keys: * - (required) 'message_id' : {string} * - (optional) 'publish_time': {string} YYYY-MM-DDTHH:MM:SSZ format * - (optional) 'ordering_key': {string} */ function (message, metadata) { } ```", "Required. JavaScript code that contains a function `function_name` with the below signature (code fence removed; angle-bracket parts restored from the source proto, see Notes): /** * Transforms a Pub/Sub message. * @return `{(Object<string, (string | Object<string, string>)>|null)}` - To * filter a message, return `null`. To transform a message return a map * with the following keys: * - (required) 'data' : `{string}` * - (optional) 'attributes' : `{Object<string, string>}` * Returning empty `attributes` will remove all attributes from the * message. * * @param `{Object<string, (string | Object<string, string>)>}` Pub/Sub * message. Keys: * - (required) 'data' : `{string}` * - (required) 'attributes' : `{Object<string, string>}` * * @param `{Object<string, any>}` metadata - Pub/Sub message metadata. * Keys: * - (required) 'message_id' : `{string}` * - (optional) 'publish_time': `{string}` YYYY-MM-DDTHH:MM:SSZ format * - (optional) 'ordering_key': `{string}` */ `function <function_name>(message, metadata) { }`", None),
    ('bigqueryconnection', 'The account ID is in the form of: @gcp-sa-bigquery-cloudresource.iam.gserviceaccount.com', 'The account ID is in the form of: `<service-1234>@gcp-sa-bigquery-cloudresource.iam.gserviceaccount.com` (placeholders restored from the source proto; see Notes)', None),
    ('bigqueryconnection', 'The account ID is in the form of: bqcx--@gcp-sa-bigquery-consp.iam.gserviceaccount.com', 'The account ID is in the form of: `bqcx-<projectnumber>-<uniqueid>@gcp-sa-bigquery-consp.iam.gserviceaccount.com` (placeholders restored from the source proto; see Notes)', None),
    ('bigquery', 'Examples include: * INT64:', 'Examples include (type names restored from the source proto; see Notes): * INT64:', None),
    ('bigquery', '* ARRAY: { \\"typeKind\\": \\"ARRAY\\"', '* `ARRAY<STRING>`: { \\"typeKind\\": \\"ARRAY\\"', None),
    ('bigquery', '* STRUCT>: {', '* `STRUCT<x STRING, y ARRAY<DATE>>`: {', None),
    ('bigquery', '* RANGE: {', '* `RANGE<DATE>`: {', None),
    ('bigquery', 'must be either `..` or `projects//locations//connections/`.', 'must be either `<project_id>.<location_id>.<connection_id>` or `projects/<project_id>/locations/<location_id>/connections/<connection_id>` (placeholders restored from the source proto; see Notes).', None),
    ('bigquery', 'exposed as `.` field.', 'exposed as `<family field name>.<column field name>` field (placeholders restored from the source proto; see Notes).', None),
    ('bigquery', 'does not match a-zA-Z*,', 'does not match `[a-zA-Z][a-zA-Z0-9_]*` (restored from the source proto; see Notes),', None),
    ('bigquery', 'can be accessed as `.`. Other columns can be accessed as a list through the `.Column` field.', 'can be accessed as `<family field name>.<column field name>`. Other columns can be accessed as a list through the `<family field name>.Column` field (placeholders restored from the source proto; see Notes).', None),
    ('bigquery', 'will be formatted like `.`.', 'will be formatted like `<column_name>.<encoded_feature_name>` (placeholders restored from the source proto; see Notes).', None),
    ('bigquerydatatransfer', '/transferConfigs/{transfer_config}/run/{run}`', '/transferConfigs/{transfer_config}/runs/{run}` (corrected from `/run/{run}`; see Notes)', None),
    ('datacatalog', 'in the format of `john.doe@xyz`, ``, or `John Doe`.', 'in the format of `john.doe@xyz`, `<john.doe@xyz>`, or `John Doe<john.doe@xyz>` (angle-bracket parts restored from the source proto; see Notes).', None),
    ('bigquerydatatransfer', 'form: * `projects/{project_id} If you are using the regionalized method',
     'form: * `projects/{project_id}` If you are using the regionalized method',
     'Corrected from the Discovery document: the `parent` descriptions of `bigquerydatatransfer.projects.transferConfigs.list` and `bigquerydatatransfer.projects.locations.transferConfigs.list` '
     'do not close the code span after `projects/{project_id}` (the original continues "If you are using the regionalized method" inside the span); this page adds the closing backtick'),
]

# #1361 の Codex P0。gcp-data-pipelines の Discovery が proto コメントの `[...]` を落とした箇所（Markdown の参照リンクとして消える型）。
# 原文は googleapis commit 97f6460（bigtableadmin / datastore / firestore / google.rpc の同型の訂正と同じ commit）の各 proto。表のセルも原典の形に戻す
_GA97 = 'https://github.com/googleapis/googleapis/blob/97f6460c3558c1435d7fd001a9251f8df058ae2f/'
_DP_WT = (_GA97 + 'google/cloud/dataproc/v1/workflow_templates.proto')
# monitoring.v1 の MonitoredProject の name の説明は「...{MONITORED_PROJECT_ID_OR_NUMBER}Authorization requires」と文の区切りを欠く（原文の誤り。レビューで句点と空白を足した）
SRC_FIX += [
    ('monitoring', '{MONITORED_PROJECT_ID_OR_NUMBER}Authorization requires', '{MONITORED_PROJECT_ID_OR_NUMBER}. Authorization requires', ''),
]
SRC_FIX += [
    ('dataproc', 'Values in maps can be referenced by key:', 'Values in maps can be referenced by key (brackets restored from the source proto; see Notes):',
     'Corrected from the source proto: in the `fields` description of `TemplateParameter` the Discovery document lost the square brackets of the field path '
     'syntax (shown as `labels\'key\'`, `jobs\'step-id\'.hadoopJob.jarFileUris0` and `jobs\'step-id\'.sparkJob.args0`); the proto comment reads '
     '`labels[\'key\']`, `jobs[\'step-id\'].hadoopJob.jarFileUris[0]` and `jobs[\'step-id\'].sparkJob.args[0]`, and the table writes every path of that '
     'description with the brackets (`google/cloud/dataproc/v1/workflow_templates.proto`, ' + _DP_WT + ', commit `97f6460`, retrieved 2026-11-28)'),
    ('dataproc', "'key'", "['key']", None),
    ('dataproc', "'step-id'", "['step-id']", None),
    ('dataproc', 'Uris0', 'Uris[0]', None),
    ('dataproc', 'args0', 'args[0]', None),
    ('dataproc', '\\\\p{Ll}\\\\p{Lo}{0,62}', '[\\\\p{Ll}\\\\p{Lo}][\\\\p{Ll}\\\\p{Lo}\\\\p{N}_-]{0,62} (restored from the source proto; see Notes) ',
     'Corrected from the source proto: the label key and value regular expressions of `ManagedCluster.labels` and `OrderedJob.labels` lost their bracket '
     'expressions in the Discovery document (shown as `\\p{Ll}\\p{Lo}{0,62}` and `\\p{Ll}\\p{Lo}\\p{N}_-{0,63}`); the proto comments read '
     '`[\\p{Ll}\\p{Lo}][\\p{Ll}\\p{Lo}\\p{N}_-]{0,62}` and `[\\p{Ll}\\p{Lo}\\p{N}_-]{0,63}` (`google/cloud/dataproc/v1/workflow_templates.proto`, '
     + _DP_WT + ', commit `97f6460`, retrieved 2026-11-28)'),
    ('dataproc', '\\\\p{Ll}\\\\p{Lo}\\\\p{N}_-{0,63}', '[\\\\p{Ll}\\\\p{Lo}\\\\p{N}_-]{0,63} (restored from the source proto; see Notes) ', None),
    ('dataproc', 'Valid characters are /a-z-/.', 'Valid characters are /[a-z][0-9]-/ (restored from the source proto; see Notes).',
     'Corrected from the source proto: the `sessionId` description of `dataproc.projects.locations.sessions.create` reads "Valid characters are /a-z-/." in '
     'the Discovery document; the proto comment reads "Valid characters are `/[a-z][0-9]-/`." (backticks added; `google/cloud/dataproc/v1/sessions.proto`, ' + _GA97
     + 'google/cloud/dataproc/v1/sessions.proto, commit `97f6460`, retrieved 2026-11-28), the text of the `batchId` description of the same document'),
    ('composer', '\\\\p{Ll}\\\\p{Lo}{0,62}', '[\\\\p{Ll}\\\\p{Lo}][\\\\p{Ll}\\\\p{Lo}\\\\p{N}_-]{0,62} (restored from the source proto; see Notes)',
     'Corrected from the source proto: the label key regular expression of `Environment.labels` lost its bracket expressions in the Discovery document '
     '(shown as `\\p{Ll}\\p{Lo}{0,62}`); the v1 proto comment reads "Keys must conform to regexp: `[\\p{Ll}\\p{Lo}][\\p{Ll}\\p{Lo}\\p{N}_-]{0,62}`" (backticks added) '
     '(`google/cloud/orchestration/airflow/service/v1/environments.proto`, ' + _GA97 + 'google/cloud/orchestration/airflow/service/v1/environments.proto, '
     'commit `97f6460`, retrieved 2026-11-28; the v1beta1 Discovery document has the same text, and the v1beta1 proto was not checked)'),
    ('composer', '`a-zA-Z_*`', '`[a-zA-Z_][a-zA-Z0-9_]*` (restored from the source proto; see Notes)',
     'Corrected from the source proto: the environment variable name regular expression of `SoftwareConfig.envVariables` lost its bracket expressions in the '
     'Discovery document (shown as `a-zA-Z_*`); the v1 proto comment reads "Environment variable names must match the regular expression '
     '`[a-zA-Z_][a-zA-Z0-9_]*`." (`google/cloud/orchestration/airflow/service/v1/environments.proto`, ' + _GA97
     + 'google/cloud/orchestration/airflow/service/v1/environments.proto, commit `97f6460`, retrieved 2026-11-28; the v1beta1 Discovery document has the '
     'same text, and the v1beta1 proto was not checked)'),
    ('dataflow', '\\\\p{Ll}\\\\p{Lo}{0,62}', '[\\\\p{Ll}\\\\p{Lo}][\\\\p{Ll}\\\\p{Lo}\\\\p{N}_-]{0,62} (restored from the source proto; see Notes)',
     'Corrected from the source proto: the label key regular expression of `Job.labels` lost its bracket expressions in the Discovery document (shown as '
     '`\\p{Ll}\\p{Lo}{0,62}`); the proto comment reads "Keys must conform to regexp:  `[\\p{Ll}\\p{Lo}][\\p{Ll}\\p{Lo}\\p{N}_-]{0,62}`" (backticks added) '
     '(`google/dataflow/v1beta3/jobs.proto`, ' + _GA97 + 'google/dataflow/v1beta3/jobs.proto, commit `97f6460`, retrieved 2026-11-28)'),
    ('metastore', 'regular expression a-z?.', 'regular expression [a-z]([-a-z0-9]*[a-z0-9])? (restored from the source proto; see Notes).',
     'Corrected from the source proto: the auxiliary service name regular expression of `HiveMetastoreConfig.auxiliaryVersions` lost its bracket '
     'expressions in the Discovery documents (shown as `a-z?`); the proto comments read "it must match the regular expression `[a-z]([-a-z0-9]*[a-z0-9])?`" (backticks added) '
     '(`google/cloud/metastore/v1/metastore.proto`, ' + _GA97 + 'google/cloud/metastore/v1/metastore.proto, and the v1alpha proto at the same path, commit '
     '`97f6460`, retrieved 2026-11-28; the v1beta Discovery document has the same text, and the v1beta proto was not checked)'),
]
# datastream の ErrorInfo / FieldViolation の正規表現は、全 API 共通の REST_ERRATA（'*'、google/rpc/error_details.proto、commit 97f6460）が
# Notes で訂正していたが表のセルは落ちた形のままだった。同じ原典で表のセルも戻す（#1361 と同じ型。'*' の項目は他スキルのためそのまま残す）
_RPC_ED = _GA97 + 'google/rpc/error_details.proto'
SRC_FIX += [
    ('datastream', 'match a regular expression of `a-z+`', 'match a regular expression of `[a-z][a-zA-Z0-9-_]+` (restored from the source proto; see Notes)',
     'Corrected from the source proto: Discovery dropped the bracket expressions from the `ErrorInfo` `metadata` key regular expression (shown as `a-z+`); '
     'in google/rpc/error_details.proto (googleapis commit 97f6460, ' + _RPC_ED + ') it is `[a-z][a-zA-Z0-9-_]+`'),
    ('datastream', 'match a regular expression of `A-Z+[A-Z0-9]`', 'match a regular expression of `[A-Z][A-Z0-9_]+[A-Z0-9]` (restored from the source proto; see Notes)',
     'Corrected from the source proto: Discovery dropped the bracket expressions from the `ErrorInfo` / `FieldViolation` `reason` regular expression (shown as '
     '`A-Z+[A-Z0-9]`); in google/rpc/error_details.proto (googleapis commit 97f6460, ' + _RPC_ED + ') it is `[A-Z][A-Z0-9_]+[A-Z0-9]` (UPPER_SNAKE_CASE)'),
]
# metastore StartMigrationRequest.migrationExecutionId は v1 / v1alpha の公開 proto（commit 97f6460、v1 は 2ebce05 も）に無く、原文を確かめられない。
# devicerun と同じく訂正せず、Discovery の文のまま注意だけ出す
REST_ERRATA += [('metastore', 'valid characters are a-z0-9-.',
                 'Caution (the Discovery text above is verbatim): the `migrationExecutionId` description of `StartMigrationRequest` reads "valid characters are '
                 'a-z0-9-.", which looks like a character class that lost its square brackets in the Discovery document (as in the other descriptions of this '
                 'API that were checked against the proto); the field is not in the public metastore protos (`google/cloud/metastore/v1/metastore.proto` and '
                 '`v1alpha/metastore.proto` at googleapis commit `97f6460`, and v1 at `2ebce05`), so the original is not known. The same sentence says the value '
                 '"must be between 2 and 63 characters long inclusive, begin with a letter, end with a letter or number"')]

SRC_HIT = set()

# 同じ原文が複数のスキーマのフィールドに複写されていて、一方だけが誤っているもの（SRC_FIX は全出現を置き換えるため使えない）。
# (API, スキーマ, フィールド) → (原文の一節, 置き換え)。原文は REST_ERRATA の Notes に残す
REST_ERRATA += [('contactcenterinsights', 'is a string expression, for example', '`IssueModelInputDataConfig.filter` is a string, so the medium is part of the filter expression: the [official topic modeling request](https://docs.cloud.google.com/gemini-enterprise-cx/insights/topic-modeling) sends `"filter": "medium=\\"CHAT\\""`')]

REST_ERRATA += [('contactcenterinsights', 'whether the server accepts it as the mask path', 'Source inconsistency: the Discovery description of `QueryMetricsRequest.measureMask` says "For example, a path from a measure mask to get the conversation count is "conversation_measure.count"." `ConversationMeasure` has no `count` field; its field is `conversationCount`, and JSON field masks use lowerCamelCase ([field_mask.proto](https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto))')]

REST_ERRATA += [('contactcenterinsights', 'Format follows the method route: `projects', 'Corrected from the Discovery document: `BulkDeleteConversationsRequest.parent` says "Format: projects/{project}/locations/{location}", but the method also has a dataset route, whose `flatPath` is `v1/projects/{projectsId}/locations/{locationsId}/datasets/{datasetsId}/conversations:bulkDelete`')]

# lifecycle.json（gcp-services-index の Lifecycle と同じ出典）にある一部の機能・版の告知。原文の引用と URL は lifecycle.json から取り、
# サービス全体の終了と読まれないよう範囲を文頭に置く（gcp-data-pipelines、2026-11-28 の main 判断）。引用は生成のたびに lifecycle.json と照合する
LIFE = {x['svc']: x for x in json.load(open(os.path.join(DATA, 'lifecycle.json'), encoding='utf-8'))}

def _life_src(x):
    return x['url'].removesuffix('.md.txt') + f' (retrieved {x["retrieved"]})'

def _life_q(svc, *parts):
    x = LIFE[svc]; hay = (x['quote'] + ' ' + x['notes']).replace('**', '')
    for q in parts: assert q in hay, (svc, q)
    return x

_CMP_Q1 = "On September 15, 2026 , all Managed Airflow (Legacy Gen 1) environments will reach their planned end of life, and you won't be able to use them."
_CMP_Q2 = ("On September 15, 2026 , versions 2.0.x of Managed Airflow (Gen 2) will reach their planned end of life, and you won't be able to use them. "
           "Versions 2.1.x and later aren't affected by this change.")
_CMP = _life_q('composer', _CMP_Q1, _CMP_Q2)
COMPOSER_LIFE = ('Lifecycle (Managed Airflow (Legacy Gen 1) environments and Managed Airflow (Gen 2) 2.0.x environments only, not the whole service): '
                 f'the Managed Service for Apache Airflow documentation says "{_CMP_Q1}" and "{_CMP_Q2}" ({_life_src(_CMP)}; the page still uses the future tense '
                 'after that date, and no later statement was found). Managed Airflow (Gen 3) and Managed Airflow (Gen 2) 2.1.x and later are not affected; '
                 f'the successor is {_CMP["successor"]}')
_DST = _life_q('datastream', 'The v1alpha1 version will be deprecated by the end of 2022.')
DATASTREAM_LIFE = ('Deprecated version (the `v1alpha1` Discovery document only; `v1` is generally available): the Datastream documentation says '
                   f'"{_DST["quote"]}" ({_life_src(_DST)}); it gives no shutdown date. The `v1alpha1` methods and types are listed because the pinned '
                   'Discovery document is still published; use `v1`')
REST_ERRATA += [('composer', re.compile(r'\A'), COMPOSER_LIFE), ('datastream', re.compile(r'\bv1alpha1\b'), DATASTREAM_LIFE)]
# Notebooks API（notebooks）の managed notebooks / user-managed notebooks の終了告知（gcp-agent-platform-ml、2026-11-28 の main 判断）。
# notebooks サービスは Workbench instances（v2、継続）も担うため、範囲を文頭に置き、サービス全体の終了と読まれないようにする。
# v1 / v2 と製品の対応は Discovery が述べる範囲だけを書く（v1 `Runtime` と v1 `instances.migrate` の説明）。executions / schedules / environments の帰属は書かない
_NB_Q1 = 'On April 14, 2025, support for managed notebooks ended, and the ability to create managed notebooks instances was removed.'
_NB_Q2 = ("Existing instances will continue to function until March 30, 2026, but patches, updates, and upgrades won't be available. "
          'On March 30, 2026, all managed notebooks instances and their associated data will be deleted.')
_NB_Q3 = 'On March 30, 2026, your user-managed notebooks instances will be converted to standard Compute Engine virtual machines (VMs).'
_NB = _life_q('notebooks', _NB_Q1, _NB_Q2, _NB_Q3)
# 原文の表の行の user-managed notebooks の日付は lifecycle.json の dates にある（引用は quote / notes に無いため、dates の文字列で照合する）
_NB_UM_DATES = 'user-managed notebooks: deprecated January 16, 2024, shutdown April 14, 2025'
assert _NB_UM_DATES in _NB['dates'], _NB['dates']
_NB_DISC = json.load(open(os.path.join(DATA, 'discovery', 'notebooks.v1.json'), encoding='utf-8'))
# notebooks v1 の `Runtime` は Discovery の版によって無い（google-api-python-client v2.204.1 で消えた）。ある版でだけ引用する
_NB_RT = _NB_DISC['schemas'].get('Runtime', {}).get('description')
_NB_MIG = _NB_DISC['resources']['projects']['resources']['locations']['resources']['instances']['methods']['migrate']['description']
assert _NB_RT in (None, 'The definition of a Runtime for a managed notebook instance.'), _NB_RT
_NB_RT_Q = f'`Runtime` is "{_NB_RT}" and ' if _NB_RT else ''
# `gcloud notebooks` の runtimes / instances / environments は 595.0.0 で削除された（gcloud release notes）。
# 同梱のコマンド一覧に instances が無ければ、残るのが locations だけであることを書く
_NB_CMDS = open(os.path.join(DATA, 'cmds.txt'), encoding='utf-8').read().split('\n')
_NB_GONE = 'gcloud notebooks instances' not in _NB_CMDS
if _NB_GONE: assert 'gcloud notebooks locations list' in _NB_CMDS
assert _NB_MIG == 'Migrates an existing User-Managed Notebook to Workbench Instances.', _NB_MIG
_NB_HEAD = ('Lifecycle (Vertex AI Workbench managed notebooks and user-managed notebooks only, not Workbench instances): the Agent Platform deprecations page '
            f'says "{_NB_Q1}" and "{_NB_Q2}", lists user-managed notebooks with the same dates (deprecated January 16, 2024, shutdown April 14, 2025), and says '
            f'"{_NB_Q3}" ({_life_src(_NB)}; the page still uses the future tense after that date). The successor is {_NB["successor"]}, which continue')
NOTEBOOKS_LIFE = (_NB_HEAD + f'. In the v1 Discovery document, {_NB_RT_Q}`instances.migrate` {"" if _NB_RT else "is "}"{_NB_MIG}"; the v2 `instances` methods '
                  '(Workbench instances; a method whose `Versions` line lists v2 shows the v2 URL) continue. The Discovery documents do not say which product '
                  'the other v1 resources belong to')
REST_ERRATA += [('notebooks', re.compile(r'\A'), NOTEBOOKS_LIFE)]
# notebooks の DiagnosticConfig.gcsBucket は存在しない IAM 権限 `storage.buckets.writer` を挙げる（gcloud の diagnose の --gcs-bucket と同じ。
# add_runnable.py の HELP_TEXT_FIXES と同じ訂正。#1370 r2 の Codex P0）
REST_ERRATA += [
    ('notebooks', 'storage.buckets.writer: Must be given',
     'Corrected from the official docs (the Discovery text above is verbatim): the `DiagnosticConfig.gcsBucket` description (notebooks `v1` and `v2` '
     'Discovery documents) says "storage.buckets.writer: Must be given to the project\'s service account"; Cloud Storage has no IAM permission named '
     '`storage.buckets.writer` (https://docs.cloud.google.com/iam/docs/roles-permissions/storage, retrieved 2026-11-14, lists the `storage.buckets.*` and '
     '`storage.objects.*` permissions). Writing the log files to the bucket takes `storage.objects.create`, which is in, for example, Storage Object Creator '
     '(`roles/storage.objectCreator`) and Storage Legacy Bucket Writer (`roles/storage.legacyBucketWriter`); the Discovery document does not say which other '
     'permissions the diagnosis uses'),
]
# notebooks v1 の List*Response.unreachable の例が `location/`（単数形）。networksecurity / eventarc の前例と同じ型
REST_ERRATA += [
    ('notebooks', 'projects/{project_id}/location/{location}/executions/',
     'Corrected from the official docs (the Discovery text above is verbatim): the `ListExecutionsResponse.unreachable` description (notebooks `v1` Discovery document) '
     'gives the examples `projects/{project_id}/location/{location}/executions/imagenet_test1` and `projects/{project_id}/location/{location}/executions/classifier_train1`; '
     'the collection is `locations` (plural): the notebooks.v1 Discovery path pattern for executions is `projects/[^/]+/locations/[^/]+/executions/[^/]+`, so the value has '
     'the form `projects/{project_id}/locations/{location}/executions/{execution_id}`'),
    ('notebooks', 'projects/{project_id}/location/{location}/schedules/',
     'Corrected from the official docs (the Discovery text above is verbatim): the `ListSchedulesResponse.unreachable` description (notebooks `v1` Discovery document) '
     'gives the examples `projects/{project_id}/location/{location}/schedules/monthly_digest` and `projects/{project_id}/location/{location}/schedules/weekly_sentiment`; '
     'the collection is `locations` (plural): the notebooks.v1 Discovery path pattern for schedules is `projects/[^/]+/locations/[^/]+/schedules/[^/]+`, so the value has '
     'the form `projects/{project_id}/locations/{location}/schedules/{schedule_id}`'),
]
# gcloud notebooks は v1 / v1beta1、gcloud workbench は v2 を呼ぶ（同梱 gcloud の api_lib の ApiVersionSelector）。workbench には出さない
NOTEBOOKS_GCLOUD_LIFE = (_NB_HEAD + '. `gcloud notebooks` calls the Notebooks API v1 (GA) or v1beta1 (alpha, beta) (`ApiVersionSelector` in '
                         f'`googlecloudsdk/api_lib/notebooks/util.py` of Google Cloud CLI {GCLOUD_VER}); in the v1 Discovery document, {_NB_RT_Q}'
                         f'`instances.migrate` {"" if _NB_RT else "is "}"{_NB_MIG}". ' + ('The Google Cloud CLI 595.0.0 release notes (2026-12-08) say "Removed gcloud notebooks runtimes, '
                         'gcloud notebooks instances and gcloud notebooks environments command groups"; `gcloud notebooks` keeps `locations list`. ' if _NB_GONE else '')
                         + '`gcloud workbench` calls v2 (`googlecloudsdk/api_lib/workbench/util.py`), the version of '
                         'Workbench instances')
# gcloud のグループの全ページの Notes に出す lifecycle の行
GCLOUD_LIFE = {'composer': COMPOSER_LIFE, 'notebooks': NOTEBOOKS_GCLOUD_LIFE}

# Discovery に別版の型の写しがある API の、スキーマページ冒頭の説明（#1258 の Codex P1）
SCHEMA_INTRO = {'contactcenterinsights': 'Message types in the `schemas` of the v1 Discovery document. Not all of them are referenced by the methods listed under `references/rest/contactcenterinsights/`: the `V1alpha1` and `V1main` copies are not, so to look up a request or response, use the full type name in the method entry.'}

REST_ERRATA += [('contactcenterinsights', 'corrected from the public proto; see Notes', 'Corrected from the Discovery document: `QaAnswer.answerValue` reads "The answer value from this source.", the text of `QaAnswerAnswerSource.answerValue`. The [public v1 proto](https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto) says "The main answer value, incorporating any manual edits if they exist." `V1alpha1` and `V1main` have the same fields but no public proto')]

# ---- ai-apis（gcp-ai-apis / gcp-sdp-fraud-defense の REST・スキーマ）2026-11-28 ----
# Discovery が proto の `<mark>` / `<YOUR_API_KEY>` / `<project number>` / `<bucket>/<path>` を落とした箇所（googleapis commit 97f6460 の proto で確認）
SRC_FIX += [
    ('texttospeech', "It's only supported via `` of SSML input.", "It's only supported via `<mark>` of SSML input.",
     'Corrected from the source proto: Discovery dropped the `<mark>` tag name from the v1beta1 `SynthesizeSpeechResponse.timepoints` and `Timepoint.markName` '
     'descriptions (shown as an empty code span); in google/cloud/texttospeech/v1beta1/cloud_tts.proto (googleapis commit 97f6460, '
     + _GA97 + 'google/cloud/texttospeech/v1beta1/cloud_tts.proto) they read "It\'s only supported via `<mark>` of SSML input." and '
     '"Timepoint name as received from the client within `<mark>` tag."'),
    ('texttospeech', 'Timepoint name as received from the client within `` tag.', 'Timepoint name as received from the client within `<mark>` tag.', ''),
    ('recommendationengine', '`projects/*/locations/global/catalogs/default_catalog/eventStores/default_event_store/predictionApiKeyRegistrations/`',
     '`projects/*/locations/global/catalogs/default_catalog/eventStores/default_event_store/predictionApiKeyRegistrations/<YOUR_API_KEY>`',
     'Corrected from the source proto: Discovery dropped the `<YOUR_API_KEY>` placeholder at the end of the `name` example of '
     '`recommendationengine.projects.locations.catalogs.eventStores.predictionApiKeyRegistrations.delete`; in '
     'google/cloud/recommendationengine/v1beta1/prediction_apikey_registry_service.proto (googleapis commit 97f6460, '
     + _GA97 + 'google/cloud/recommendationengine/v1beta1/prediction_apikey_registry_service.proto) it is '
     '`projects/*/locations/global/catalogs/default_catalog/eventStores/default_event_store/predictionApiKeyRegistrations/<YOUR_API_KEY>`'),
    ('retail', '`service-@gcp-sa-retail.iam.gserviceaccount.com`', '`service-<project number>@gcp-sa-retail.iam.gserviceaccount.com`',
     'Corrected from the source proto: Discovery dropped the `<project number>` placeholder of the Retail service agent address in the '
     '`ImportProductsRequest.notificationPubsubTopic` description (v2, v2alpha and v2beta, shown as `service-@gcp-sa-retail.iam.gserviceaccount.com`); in '
     'google/cloud/retail/v2/import_config.proto (googleapis commit 97f6460, ' + _GA97 + 'google/cloud/retail/v2/import_config.proto; v2alpha and v2beta '
     'are the same) it is `service-<project number>@gcp-sa-retail.iam.gserviceaccount.com`'),
    ('dlp', 'in the format `gs:///`', 'in the format `gs://<bucket>/<path>`',
     'Corrected from the source proto: Discovery dropped the `<bucket>` and `<path>` placeholders of the Cloud Storage URL format in the `FileSet.url` and '
     '`CloudStorageFileSet.url` descriptions (shown as `gs:///`); in google/privacy/dlp/v2/storage.proto (googleapis commit 97f6460, '
     + _GA97 + 'google/privacy/dlp/v2/storage.proto) it is `gs://<bucket>/<path>`'),
    # #1385 の Cursor Bugbot: customAlphabet の文字一覧は二重バッククォートのコードスパンの中にバッククォート自体を含む（奇数個）。
    # esc() の「閉じられていないコードスパス」判定が最後の 1 個をリテラルにして一覧が閉じなくなるため、バッククォートの前後で 2 つのコードスパンに分ける
    ('dlp', '``0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz~`!@#$%^&*()_-+={[}]|\\\\:;\\"\'<,>.?/``',
     '`0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz~`, then the backtick character (grave accent, U+0060), then `!@#$%^&*()_-+={[}]|\\\\:;\\"\'<,>.?/` (one list split around the backtick; see Notes)',
     ''),  # Notes は表のセルの `|` が `\|` になり page_notes() の SRC_FIX 照合に当たらないため、下の REST_ERRATA で出す
]
REST_ERRATA += [
    ('dlp', '(one list split around the backtick; see Notes)',
     'Adapted from the Discovery document: the `customAlphabet` description of `GooglePrivacyDlpV2CryptoReplaceFfxFpeConfig` gives the allowed characters as one '
     'double-backtick code span that itself contains a backtick (U+0060); the table writes the same characters in the same order as two code spans with the '
     'backtick named in words between them, so that the table cell renders'),
]
# 説明の書式がパスのパターンと合わない箇所（proto も同じ文面のため説明は verbatim のまま、Notes で訂正する）。
# recommendationengine catalogItems.get の `catalogitems` と retail の REST ページの servingConfigs.patch は、生成器が説明を短縮済み（他ルートの書式）のため対象外
REST_ERRATA += [
    ('dlp', 'projects/dlp-test-project/dlpJob/53234423',
     'Corrected from the official docs (the Discovery text above is verbatim): the `name` description of `dlp.projects.locations.dlpJobs.hybridInspect` gives the '
     'example `projects/dlp-test-project/dlpJob/53234423` (singular `dlpJob`, no `locations`; the proto comment of `HybridInspectDlpJobRequest.name` in '
     'google/privacy/dlp/v2/dlp.proto at googleapis commit `97f6460` has the same text); the Discovery path pattern is '
     '`^projects/[^/]+/locations/[^/]+/dlpJobs/[^/]+$`, so the name has the form `projects/{project}/locations/{location}/dlpJobs/{dlp_job}`'),
    ('retail', '`projects/*/locations/global/catalogs/*/servingConfig/*`',
     'Corrected from the official docs (the Discovery text above is verbatim): `ServingConfig.name` and the `name` parameter of '
     '`retail.projects.locations.catalogs.servingConfigs.patch` give `projects/*/locations/global/catalogs/*/servingConfig/*` (singular `servingConfig`; '
     'the proto comment in google/cloud/retail/v2/serving_config.proto at googleapis commit `97f6460` has the same text); the Discovery path pattern is '
     '`^projects/[^/]+/locations/[^/]+/catalogs/[^/]+/servingConfigs/[^/]+$` and the proto resource pattern is '
     '`projects/{project}/locations/{location}/catalogs/{catalog}/servingConfigs/{serving_config}` (plural `servingConfigs`)'),
    ('documentai', 'This method requires the `documentai.datasets.update` permission on the project',
     'Corrected from the Discovery document: the description of `documentai.projects.locations.processors.updateDataset` is "Updates metadata associated '
     'with a dataset. Note that this method requires the `documentai.googleapis.com/datasets.update` permission on the project, which is highly '
     'privileged. A user or service account with this permission can create new processors that can interact with any gcs bucket in your project." '
     '(the proto comment of `UpdateDataset` in google/cloud/documentai/v1beta3/document_service.proto at googleapis commit `2ebce05` has the same text). '
     'IAM permissions are named `service.resource.verb` (https://docs.cloud.google.com/iam/docs/overview), and the Document AI roles and permissions page '
     'lists the permission as `documentai.datasets.update` (in `roles/documentai.admin` and `roles/documentai.editor`; see `iam/clouddocumentai.md` in this '
     'skill), with no `documentai.googleapis.com/datasets.update`. The sentence that a holder "can create new processors" is left out of the summary: the '
     'IAM page does not confirm it, and creating a processor is the separate permission `documentai.processors.create`'),
    ('documentai', 'Format: `projects/{project}/processorTypes/{processor_type}`',
     'Source inconsistency: `ProcessorType.name` (v1 and v1beta3) gives the format `projects/{project}/processorTypes/{processor_type}` (no `locations`; the '
     'proto comments in google/cloud/documentai/v1/processor_type.proto and v1beta3/processor_type.proto at googleapis commit `97f6460` have the same text), '
     'while the resource pattern in the same protos is `projects/{project}/locations/{location}/processorTypes/{processor_type}` and the Discovery path '
     'pattern of `documentai.projects.locations.processorTypes.get` is `^projects/[^/]+/locations/[^/]+/processorTypes/[^/]+$`'),
]
# Cloud Talent Solution（jobs）の v3 / v3p1beta1 は 2021-10 に停止（lifecycle.json の cloudjobdiscovery、2 ページで日付が違うので両方を verbatim で引く）。
# DATASTREAM_LIFE と同じ型（版のみ。製品と v4 は継続）
_JOBS_Q1 = 'Deprecated means that these versions will continue to work until October 13, 2021, at which time these versions will be shut down.'
_JOBS_Q2 = 'Calls to deprecated versions (v3p1beta1, v4beta1, and v3) will be unsuccessful starting October 14, 2021.'
_JOBS = _life_q('cloudjobdiscovery', _JOBS_Q1, _JOBS_Q2)
JOBS_LIFE = ('Lifecycle (the `v3` and `v3p1beta1` Discovery documents only, not the whole service; `v4` is the current version): the Cloud Talent '
             f'Solution release notes say "{_JOBS_Q1}" (https://docs.cloud.google.com/talent-solution/docs/release-notes), and the migration page says '
             f'"{_JOBS_Q2}" (https://docs.cloud.google.com/talent-solution/job-search/docs/migrate; both retrieved {_JOBS["retrieved"]}; the two pages give '
             'different dates, and both use the future tense). The `v3` and `v3p1beta1` methods and types are '
             'listed because the pinned Discovery documents are still published; use `v4`')
REST_ERRATA += [('jobs', re.compile(r'\bv3p1beta1\b|\bv3\b'), JOBS_LIFE)]

PROP_CORR = {
    # QaAnswer の代表回答（#1258 の Codex P2）
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1QaAnswer', 'answerValue'): ('The answer value from this source.', 'The main answer value, incorporating any manual edits if they exist (corrected from the public proto; see Notes).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1QaAnswer', 'answerValue'): ('The answer value from this source.', 'The main answer value, incorporating any manual edits if they exist (corrected from the public proto; see Notes).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainQaAnswer', 'answerValue'): ('The answer value from this source.', 'The main answer value, incorporating any manual edits if they exist (corrected from the public proto; see Notes).'),
    # バッククォートなしの snake_case のフィールド名（#1258 の Codex P2）
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1AnalysisRule', 'annotatorSelector'): ('conversation_filter', '`conversationFilter` (`conversation_filter` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1AnnotatorSelector', 'issueModels'): ('run_issue_model_annotator', '`runIssueModelAnnotator` (`run_issue_model_annotator` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1AnnotatorSelector', 'issueModels'): ('run_issue_model_annotator', '`runIssueModelAnnotator` (`run_issue_model_annotator` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainAnnotatorSelector', 'issueModels'): ('run_issue_model_annotator', '`runIssueModelAnnotator` (`run_issue_model_annotator` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1AnnotatorSelector', 'phraseMatchers'): ('run_phrase_matcher_annotator', '`runPhraseMatcherAnnotator` (`run_phrase_matcher_annotator` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1AnnotatorSelector', 'phraseMatchers'): ('run_phrase_matcher_annotator', '`runPhraseMatcherAnnotator` (`run_phrase_matcher_annotator` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainAnnotatorSelector', 'phraseMatchers'): ('run_phrase_matcher_annotator', '`runPhraseMatcherAnnotator` (`run_phrase_matcher_annotator` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1AuthorizedView', 'conversationFilter'): ('conversation_filter', '`conversationFilter` (`conversation_filter` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1AutoLabelingRule', 'conditions'): ('label_key', '`labelKey` (`label_key` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1AutoLabelingRule', 'labelKey'): ('label_key_type', '`labelKeyType` (`label_key_type` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsRequest', 'templateQaScorecardId'): ('conversation_filter', '`conversationFilter` (`conversation_filter` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainBulkDownloadFeedbackLabelsRequest', 'templateQaScorecardId'): ('conversation_filter', '`conversationFilter` (`conversation_filter` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1CorrelationRule', 'constraintExpression'): ('join_key_expression', '`joinKeyExpression` (`join_key_expression` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1IngestConversationsMetadataIngestConversationsStats', 'failedIngestCount'): ('partial_errors', '`partialErrors` of `IngestConversationsMetadata` (`partial_errors` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1IngestConversationsMetadataIngestConversationsStats', 'failedIngestCount'): ('partial_errors', '`partialErrors` of `IngestConversationsMetadata` (`partial_errors` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainIngestConversationsMetadataIngestConversationsStats', 'failedIngestCount'): ('partial_errors', '`partialErrors` of `IngestConversationsMetadata` (`partial_errors` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1SampleConversationsMetadataSampleConversationsStats', 'failedSampleCount'): ('partial_errors', '`partialErrors` of `SampleConversationsMetadata` (`partial_errors` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1SampleConversationsMetadataSampleConversationsStats', 'failedSampleCount'): ('partial_errors', '`partialErrors` of `SampleConversationsMetadata` (`partial_errors` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainSampleConversationsMetadataSampleConversationsStats', 'failedSampleCount'): ('partial_errors', '`partialErrors` of `SampleConversationsMetadata` (`partial_errors` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1QaAnswerAnswerValue', 'normalizedScore'): ('potential_score', '`potentialScore` (`potential_score` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1QaAnswerAnswerValue', 'normalizedScore'): ('potential_score', '`potentialScore` (`potential_score` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainQaAnswerAnswerValue', 'normalizedScore'): ('potential_score', '`potentialScore` (`potential_score` in the description)'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1QaQuestionAnswerChoice', 'score'): ('na_value', '`naValue` (`na_value` in the description)'),
    # 一括操作の parent（#1258 の Codex P0 / P1）
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1BulkDeleteConversationsRequest', 'parent'): ('Format: projects/{project}/locations/{location}', 'Format follows the method route: `projects/{project}/locations/{location}` for `locations.conversations.bulkDelete`, `projects/{project}/locations/{location}/datasets/{dataset}` for `locations.datasets.conversations.bulkDelete` (corrected; see Notes and the method tables in references/rest/contactcenterinsights).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1BulkDeleteFeedbackLabelsRequest', 'parent'): ('The parent resource for new feedback labels.', 'The parent resource of the existing feedback labels to delete (corrected; see Notes). Its format follows the method route (location or dataset).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsRequest', 'parent'): ('The parent resource for new feedback labels.', 'The parent resource of the existing feedback labels to download (corrected; see Notes). Its format follows the method route (location or dataset).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1BulkDeleteConversationsRequest', 'parent'): ('Format: projects/{project}/locations/{location}', 'Format follows the method route: `projects/{project}/locations/{location}` for `locations.conversations.bulkDelete`, `projects/{project}/locations/{location}/datasets/{dataset}` for `locations.datasets.conversations.bulkDelete` (corrected; see Notes and the method tables in references/rest/contactcenterinsights).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1BulkDeleteFeedbackLabelsRequest', 'parent'): ('The parent resource for new feedback labels.', 'The parent resource of the existing feedback labels to delete (corrected; see Notes). Its format follows the method route (location or dataset).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainBulkDeleteConversationsRequest', 'parent'): ('Format: projects/{project}/locations/{location}', 'Format follows the method route: `projects/{project}/locations/{location}` for `locations.conversations.bulkDelete`, `projects/{project}/locations/{location}/datasets/{dataset}` for `locations.datasets.conversations.bulkDelete` (corrected; see Notes and the method tables in references/rest/contactcenterinsights).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainBulkDeleteFeedbackLabelsRequest', 'parent'): ('The parent resource for new feedback labels.', 'The parent resource of the existing feedback labels to delete (corrected; see Notes). Its format follows the method route (location or dataset).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainBulkDownloadFeedbackLabelsRequest', 'parent'): ('The parent resource for new feedback labels.', 'The parent resource of the existing feedback labels to download (corrected; see Notes). Its format follows the method route (location or dataset).'),
    # FieldMask のパスは REST JSON の形で示す（#1258 の Codex P1）
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1UpdateQaQuestionTagRequest', 'updateMask'): ('* (not a confirmed updatable field: the Discovery document also lists `qa_question_tag_name`, which `QaQuestionTag` does not define; see Notes) * `qa_question_ids` - the list of questions the tag applies to', '`qaQuestionIds` (`qa_question_ids` in the description; REST JSON field masks use lowerCamelCase), the list of questions the tag applies to. The Discovery document also lists `qa_question_tag_name`, which `QaQuestionTag` does not define, so it is not a confirmed updatable field; see Notes.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1UpdateQaQuestionTagRequest', 'updateMask'): ('* (not a confirmed updatable field: the Discovery document also lists `qa_question_tag_name`, which `QaQuestionTag` does not define; see Notes) * `qa_question_ids` - the list of questions the tag applies to', '`qaQuestionIds` (`qa_question_ids` in the description; REST JSON field masks use lowerCamelCase), the list of questions the tag applies to. The Discovery document also lists `qa_question_tag_name`, which `QaQuestionTag` does not define, so it is not a confirmed updatable field; see Notes.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainUpdateQaQuestionTagRequest', 'updateMask'): ('* (not a confirmed updatable field: the Discovery document also lists `qa_question_tag_name`, which `QaQuestionTag` does not define; see Notes) * `qa_question_ids` - the list of questions the tag applies to', '`qaQuestionIds` (`qa_question_ids` in the description; REST JSON field masks use lowerCamelCase), the list of questions the tag applies to. The Discovery document also lists `qa_question_tag_name`, which `QaQuestionTag` does not define, so it is not a confirmed updatable field; see Notes.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1QueryMetricsRequest', 'measureMask'): ('For example, a path from a measure mask to get the conversation count is "conversation_measure.count".', 'The response field for the conversation count is `conversationMeasure.conversationCount`; whether the server accepts it as the mask path is not confirmed; see Notes.'),
    # REST JSON の名前と filter の式（#1258 の Codex P1）
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1BulkAnalyzeConversationsMetadata', 'totalRequestedAnalysesCount'): ('Total number of analyses requested. Computed by the number of conversations returned by `filter` multiplied by `analysis_percentage` in the request.', 'Total number of analyses requested. Computed by the number of conversations returned by `filter` multiplied by `analysisPercentage` (`analysis_percentage` in the description) in the request.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1BulkAnalyzeConversationsMetadata', 'totalRequestedAnalysesCount'): ('Total number of analyses requested. Computed by the number of conversations returned by `filter` multiplied by `analysis_percentage` in the request.', 'Total number of analyses requested. Computed by the number of conversations returned by `filter` multiplied by `analysisPercentage` (`analysis_percentage` in the description) in the request.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainBulkAnalyzeConversationsMetadata', 'totalRequestedAnalysesCount'): ('Total number of analyses requested. Computed by the number of conversations returned by `filter` multiplied by `analysis_percentage` in the request.', 'Total number of analyses requested. Computed by the number of conversations returned by `filter` multiplied by `analysisPercentage` (`analysis_percentage` in the description) in the request.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsRequest', 'conversationFilter'): ('Optional. Filter parent conversations to download feedback labels for. When specified, the feedback labels will be downloaded for the conversations that match the filter. If `template_qa_scorecard_id` is set, all the conversations that match the filter will be paired with the questions under the scorecard for labeling.', 'Optional. Filter parent conversations to download feedback labels for. When specified, the feedback labels will be downloaded for the conversations that match the filter. If `templateQaScorecardId` (`template_qa_scorecard_id` in the description) is set, all the conversations that match the filter will be paired with the questions under the scorecard for labeling.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainBulkDownloadFeedbackLabelsRequest', 'conversationFilter'): ('Optional. Filter parent conversations to download feedback labels for. When specified, the feedback labels will be downloaded for the conversations that match the filter. If `template_qa_scorecard_id` is set, all the conversations that match the filter will be paired with the questions under the scorecard for labeling.', 'Optional. Filter parent conversations to download feedback labels for. When specified, the feedback labels will be downloaded for the conversations that match the filter. If `templateQaScorecardId` (`template_qa_scorecard_id` in the description) is set, all the conversations that match the filter will be paired with the questions under the scorecard for labeling.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1BulkDownloadFeedbackLabelsRequestSheetsDestination', 'spreadsheetUri'): ('Required. The Google Sheets document to write the feedback labels to. Retrieved from Google Sheets URI. E.g. `https://docs.google.com/spreadsheets/d/1234567890` The spreadsheet must be shared with the Insights P4SA. The spreadsheet ID written to will be returned as `file_names` in the BulkDownloadFeedbackLabelsMetadata.', 'Required. The Google Sheets document to write the feedback labels to. Retrieved from Google Sheets URI. E.g. `https://docs.google.com/spreadsheets/d/1234567890` The spreadsheet must be shared with the Insights P4SA. The spreadsheet ID written to will be returned as `downloadStats.fileNames` (`file_names` in the description) in the BulkDownloadFeedbackLabelsMetadata.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainBulkDownloadFeedbackLabelsRequestSheetsDestination', 'spreadsheetUri'): ('Required. The Google Sheets document to write the feedback labels to. Retrieved from Google Sheets URI. E.g. `https://docs.google.com/spreadsheets/d/1234567890` The spreadsheet must be shared with the Insights P4SA. The spreadsheet ID written to will be returned as `file_names` in the BulkDownloadFeedbackLabelsMetadata.', 'Required. The Google Sheets document to write the feedback labels to. Retrieved from Google Sheets URI. E.g. `https://docs.google.com/spreadsheets/d/1234567890` The spreadsheet must be shared with the Insights P4SA. The spreadsheet ID written to will be returned as `downloadStats.fileNames` (`file_names` in the description) in the BulkDownloadFeedbackLabelsMetadata.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1GenerativeInsightsRequest', 'naturalLanguageQuery'): ('The natural language query specified by the user. If this field is specified, `sql_query` will be ignored.', 'The natural language query specified by the user. If this field is specified, `sqlQuery` (`sql_query` in the description) will be ignored.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1GenerativeInsightsResponse', 'timeZone'): ('The time zone name from the [IANA Time Zone Database](https://www.iana.org/time-zones) that the query actually used to group results. Equals the requested `time_zone` when the chart SQL supports time zones, otherwise `"UTC"`.', 'The time zone name from the [IANA Time Zone Database](https://www.iana.org/time-zones) that the query actually used to group results. Equals the requested `timeZone` (`time_zone` in the description) when the chart SQL supports time zones, otherwise `"UTC"`.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightsResponse', 'timeZone'): ('The time zone name from the [IANA Time Zone Database](https://www.iana.org/time-zones) that the query actually used to group results. Equals the requested `time_zone` when the chart SQL supports time zones, otherwise `"UTC"`.', 'The time zone name from the [IANA Time Zone Database](https://www.iana.org/time-zones) that the query actually used to group results. Equals the requested `timeZone` (`time_zone` in the description) when the chart SQL supports time zones, otherwise `"UTC"`.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainGenerativeInsightsResponse', 'timeZone'): ('The time zone name from the [IANA Time Zone Database](https://www.iana.org/time-zones) that the query actually used to group results. Equals the requested `time_zone` when the chart SQL supports time zones, otherwise `"UTC"`.', 'The time zone name from the [IANA Time Zone Database](https://www.iana.org/time-zones) that the query actually used to group results. Equals the requested `timeZone` (`time_zone` in the description) when the chart SQL supports time zones, otherwise `"UTC"`.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1IngestConversationsRequestConversationConfig', 'agentId'): ('Optional. An opaque, user-specified string representing a human agent who handled all conversations in the import. Note that this will be overridden if per-conversation metadata is provided through the `metadata_bucket_uri`.', 'Optional. An opaque, user-specified string representing a human agent who handled all conversations in the import. Note that this will be overridden if per-conversation metadata is provided through the `gcsSource.metadataBucketUri` (`metadata_bucket_uri` in the description).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1IngestConversationsRequestConversationConfig', 'agentId'): ('Optional. An opaque, user-specified string representing a human agent who handled all conversations in the import. Note that this will be overridden if per-conversation metadata is provided through the `metadata_bucket_uri`.', 'Optional. An opaque, user-specified string representing a human agent who handled all conversations in the import. Note that this will be overridden if per-conversation metadata is provided through the `gcsSource.metadataBucketUri` (`metadata_bucket_uri` in the description).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainIngestConversationsRequestConversationConfig', 'agentId'): ('Optional. An opaque, user-specified string representing a human agent who handled all conversations in the import. Note that this will be overridden if per-conversation metadata is provided through the `metadata_bucket_uri`.', 'Optional. An opaque, user-specified string representing a human agent who handled all conversations in the import. Note that this will be overridden if per-conversation metadata is provided through the `gcsSource.metadataBucketUri` (`metadata_bucket_uri` in the description).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1IngestConversationsRequestGcsSource', 'bucketObjectType'): ('Optional. Specifies the type of the objects in `bucket_uri`. Avoid passing this. This is inferred from the `transcript_bucket_uri`, `audio_bucket_uri`.', 'Optional. Specifies the type of the objects in `bucketUri` (`bucket_uri` in the description). Avoid passing this. This is inferred from the `transcriptBucketUri` (`transcript_bucket_uri` in the description), `audioBucketUri` (`audio_bucket_uri` in the description).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1IngestConversationsRequestGcsSource', 'bucketObjectType'): ('Optional. Specifies the type of the objects in `bucket_uri`. Avoid passing this. This is inferred from the `transcript_bucket_uri`, `audio_bucket_uri`.', 'Optional. Specifies the type of the objects in `bucketUri` (`bucket_uri` in the description). Avoid passing this. This is inferred from the `transcriptBucketUri` (`transcript_bucket_uri` in the description), `audioBucketUri` (`audio_bucket_uri` in the description).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainIngestConversationsRequestGcsSource', 'bucketObjectType'): ('Optional. Specifies the type of the objects in `bucket_uri`. Avoid passing this. This is inferred from the `transcript_bucket_uri`, `audio_bucket_uri`.', 'Optional. Specifies the type of the objects in `bucketUri` (`bucket_uri` in the description). Avoid passing this. This is inferred from the `transcriptBucketUri` (`transcript_bucket_uri` in the description), `audioBucketUri` (`audio_bucket_uri` in the description).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1IngestConversationsRequestGcsSource', 'bucketUri'): ('Optional. The Cloud Storage bucket containing source objects. Avoid passing this. Pass this through one of `transcript_bucket_uri` or `audio_bucket_uri`.', 'Optional. The Cloud Storage bucket containing source objects. Avoid passing this. Pass this through one of `transcriptBucketUri` (`transcript_bucket_uri` in the description) or `audioBucketUri` (`audio_bucket_uri` in the description).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1IngestConversationsRequestGcsSource', 'bucketUri'): ('Optional. The Cloud Storage bucket containing source objects. Avoid passing this. Pass this through one of `transcript_bucket_uri` or `audio_bucket_uri`.', 'Optional. The Cloud Storage bucket containing source objects. Avoid passing this. Pass this through one of `transcriptBucketUri` (`transcript_bucket_uri` in the description) or `audioBucketUri` (`audio_bucket_uri` in the description).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainIngestConversationsRequestGcsSource', 'bucketUri'): ('Optional. The Cloud Storage bucket containing source objects. Avoid passing this. Pass this through one of `transcript_bucket_uri` or `audio_bucket_uri`.', 'Optional. The Cloud Storage bucket containing source objects. Avoid passing this. Pass this through one of `transcriptBucketUri` (`transcript_bucket_uri` in the description) or `audioBucketUri` (`audio_bucket_uri` in the description).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1IngestConversationsRequestGcsSource', 'customMetadataKeys'): ('Optional. Custom keys to extract as conversation labels from metadata files in `metadata_bucket_uri`. Keys not included in this field will be ignored. Note that there is a limit of 100 labels per conversation.', 'Optional. Custom keys to extract as conversation labels from metadata files in `metadataBucketUri` (`metadata_bucket_uri` in the description). Keys not included in this field will be ignored. Note that there is a limit of 100 labels per conversation.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1IngestConversationsRequestGcsSource', 'customMetadataKeys'): ('Optional. Custom keys to extract as conversation labels from metadata files in `metadata_bucket_uri`. Keys not included in this field will be ignored. Note that there is a limit of 100 labels per conversation.', 'Optional. Custom keys to extract as conversation labels from metadata files in `metadataBucketUri` (`metadata_bucket_uri` in the description). Keys not included in this field will be ignored. Note that there is a limit of 100 labels per conversation.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainIngestConversationsRequestGcsSource', 'customMetadataKeys'): ('Optional. Custom keys to extract as conversation labels from metadata files in `metadata_bucket_uri`. Keys not included in this field will be ignored. Note that there is a limit of 100 labels per conversation.', 'Optional. Custom keys to extract as conversation labels from metadata files in `metadataBucketUri` (`metadata_bucket_uri` in the description). Keys not included in this field will be ignored. Note that there is a limit of 100 labels per conversation.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1PhraseMatcher', 'versionTag'): ('The customized version tag to use for the phrase matcher. If not specified, it will default to `revision_id`.', 'The customized version tag to use for the phrase matcher. If not specified, it will default to `revisionId` (`revision_id` in the description).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1QaScorecardResult', 'potentialScore'): ('The maximum potential overall score of the scorecard. Any questions answered using `na_value` are excluded from this calculation.', 'The maximum potential overall score of the scorecard. Any questions answered using `naValue` (`na_value` in the description) are excluded from this calculation.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1QaScorecardResult', 'potentialScore'): ('The maximum potential overall score of the scorecard. Any questions answered using `na_value` are excluded from this calculation.', 'The maximum potential overall score of the scorecard. Any questions answered using `naValue` (`na_value` in the description) are excluded from this calculation.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainQaScorecardResult', 'potentialScore'): ('The maximum potential overall score of the scorecard. Any questions answered using `na_value` are excluded from this calculation.', 'The maximum potential overall score of the scorecard. Any questions answered using `naValue` (`na_value` in the description) are excluded from this calculation.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1QaScorecardResultScoreSource', 'potentialScore'): ('The maximum potential overall score of the scorecard. Any questions answered using `na_value` are excluded from this calculation.', 'The maximum potential overall score of the scorecard. Any questions answered using `naValue` (`na_value` in the description) are excluded from this calculation.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1QaScorecardResultScoreSource', 'potentialScore'): ('The maximum potential overall score of the scorecard. Any questions answered using `na_value` are excluded from this calculation.', 'The maximum potential overall score of the scorecard. Any questions answered using `naValue` (`na_value` in the description) are excluded from this calculation.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainQaScorecardResultScoreSource', 'potentialScore'): ('The maximum potential overall score of the scorecard. Any questions answered using `na_value` are excluded from this calculation.', 'The maximum potential overall score of the scorecard. Any questions answered using `naValue` (`na_value` in the description) are excluded from this calculation.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1TestCorrelationConfigRequest', 'filter'): ('Optional. Filter to select conversations to test correlation against. Conversations matching this filter will be sampled based on start time. The most recent `max_sample_count` conversations will be selected. If no conversations match the filter, the request will fail with an `INVALID_ARGUMENT` error.', 'Optional. Filter to select conversations to test correlation against. Conversations matching this filter will be sampled based on start time. The most recent `maxSampleCount` (`max_sample_count` in the description) conversations will be selected. If no conversations match the filter, the request will fail with an `INVALID_ARGUMENT` error.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1IssueModelInputDataConfig', 'medium'): ('set the `medium` field on `filter`.', 'set the `medium` field on `filter`. `filter` is a string expression, for example `medium="CHAT"`; see Notes.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1IssueModelInputDataConfig', 'medium'): ('set the `medium` field on `filter`.', 'set the `medium` field on `filter`. `filter` is a string expression, for example `medium="CHAT"`; see Notes.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainIssueModelInputDataConfig', 'medium'): ('set the `medium` field on `filter`.', 'set the `medium` field on `filter`. `filter` is a string expression, for example `medium="CHAT"`; see Notes.'),
    # エクスポートの既定の上書きと v19 の指定（#1257 の Codex P0 / P2）
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1ExportInsightsDataRequest', 'writeDisposition'): ('Options for what to do if the destination table already exists.', 'Options for what to do if the destination table already exists. `WRITE_TRUNCATE`: "If the table already exists, BigQuery will overwrite the table data and use the schema from the load." `WRITE_APPEND`: "If the table already exists, BigQuery will append data to the table." Set `WRITE_APPEND` to keep existing rows.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1ExportInsightsDataRequest', 'exportSchemaVersion'): ('Optional. Version of the export schema.', 'Optional. Version of the export schema. To export the v19 schema, set `EXPORT_V19`.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1ExportInsightsDataRequest', 'writeDisposition'): ('Options for what to do if the destination table already exists.', 'Options for what to do if the destination table already exists. `WRITE_TRUNCATE`: "If the table already exists, BigQuery will overwrite the table data and use the schema from the load." `WRITE_APPEND`: "If the table already exists, BigQuery will append data to the table." Set `WRITE_APPEND` to keep existing rows.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1ExportInsightsDataRequest', 'exportSchemaVersion'): ('Optional. Version of the export schema.', 'Optional. Version of the export schema. To export the v19 schema, set `EXPORT_V19`.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainExportInsightsDataRequest', 'writeDisposition'): ('Options for what to do if the destination table already exists.', 'Options for what to do if the destination table already exists. `WRITE_TRUNCATE`: "If the table already exists, BigQuery will overwrite the table data and use the schema from the load." `WRITE_APPEND`: "If the table already exists, BigQuery will append data to the table." Set `WRITE_APPEND` to keep existing rows.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainExportInsightsDataRequest', 'exportSchemaVersion'): ('Optional. Version of the export schema.', 'Optional. Version of the export schema. To export the v19 schema, set `EXPORT_V19`.'),
    # 説明の取り違え（#1257 の Codex P0 / P1）
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1IngestConversationsRequestConversationConfig', 'customerChannel'): ('Optional. Indicates which of the channels, 1 or 2, contains the agent.', 'Optional. Indicates which of the channels, 1 or 2, contains the customer (corrected; the Discovery text says "the agent"; see Notes).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1DimensionQaQuestionAnswerDimensionMetadata', 'answerValue'): ('Optional. The full body of the question.', 'Optional. What this field holds is not confirmed: its Discovery description repeats `questionBody`; see Notes.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1GenerativeInsightsResponseGenerativeResponse', 'textOutput'): ('or some in-progress response.', 'or some in-progress response. `textMessage` has the same description; the Discovery document does not link the two fields.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1IngestConversationsRequestConversationConfig', 'customerChannel'): ('Optional. Indicates which of the channels, 1 or 2, contains the agent.', 'Optional. Indicates which of the channels, 1 or 2, contains the customer (corrected; the Discovery text says "the agent"; see Notes).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1DimensionQaQuestionAnswerDimensionMetadata', 'answerValue'): ('Optional. The full body of the question.', 'Optional. What this field holds is not confirmed: its Discovery description repeats `questionBody`; see Notes.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1alpha1GenerativeInsightsResponseGenerativeResponse', 'textOutput'): ('or some in-progress response.', 'or some in-progress response. `textMessage` has the same description; the Discovery document does not link the two fields.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainIngestConversationsRequestConversationConfig', 'customerChannel'): ('Optional. Indicates which of the channels, 1 or 2, contains the agent.', 'Optional. Indicates which of the channels, 1 or 2, contains the customer (corrected; the Discovery text says "the agent"; see Notes).'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainDimensionQaQuestionAnswerDimensionMetadata', 'answerValue'): ('Optional. The full body of the question.', 'Optional. What this field holds is not confirmed: its Discovery description repeats `questionBody`; see Notes.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1mainGenerativeInsightsResponseGenerativeResponse', 'textOutput'): ('or some in-progress response.', 'or some in-progress response. `textMessage` has the same description; the Discovery document does not link the two fields.'),
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1BulkUploadFeedbackLabelsRequestSheetsSource', 'spreadsheetUri'): ('Required. The Google Sheets document to write the feedback labels to.', 'Required. The Google Sheets document to read the feedback labels from, as the type description says ("to get the feedback label file from"); corrected, see Notes.'),
    # 公式の分析ルールのページ: 旧設定の更新は拒否され、分析ルールが優先される
    ('contactcenterinsights', 'GoogleCloudContactcenterinsightsV1Settings', 'analysisConfig'): ('Default analysis settings.', 'Default analysis settings. Updates are denied and this configuration is disregarded in favor of analysis rules; see Notes.'),
    # #1255 の Codex P2: OpenApiToolset.tlsConfig の説明が proto の時点で文の途中で切れている
    ('ces', 'OpenApiToolset', 'tlsConfig'): ('Includes the custom server certificates', 'Includes the custom server certificates that the client will trust (completed from `OpenApiTool.tlsConfig`; see Notes)'),
    # #1244 の Codex P0: ImportCompletionSuggestionsRequest.inlineSource.suggestions が拒否リストの説明の複写
    ('discoveryengine', 'GoogleCloudDiscoveryengineV1ImportCompletionSuggestionsRequestInlineSource', 'suggestions'): ('A list of all denylist entries to import.', 'A list of all completion suggestions to import (corrected from the Discovery document, which says denylist entries; see Notes).'),
    ('discoveryengine', 'GoogleCloudDiscoveryengineV1alphaImportCompletionSuggestionsRequestInlineSource', 'suggestions'): ('A list of all denylist entries to import.', 'A list of all completion suggestions to import (corrected from the Discovery document, which says denylist entries; see Notes).'),
    ('discoveryengine', 'GoogleCloudDiscoveryengineV1betaImportCompletionSuggestionsRequestInlineSource', 'suggestions'): ('A list of all denylist entries to import.', 'A list of all completion suggestions to import (corrected from the Discovery document, which says denylist entries; see Notes).'),
    # #1244 の Codex P0: FirestoreSource.projectId の説明が CloudSqlSource の複写
    ('discoveryengine', 'GoogleCloudDiscoveryengineV1FirestoreSource', 'projectId'): ('The project ID that the Cloud SQL source is in',
        'The project ID that the Firestore source is in (corrected from the `FirestoreSource` schema of the Discovery document, which says Cloud SQL; see Notes)'),
    ('discoveryengine', 'GoogleCloudDiscoveryengineV1alphaFirestoreSource', 'projectId'): ('The project ID that the Cloud SQL source is in',
        'The project ID that the Firestore source is in (corrected from the `FirestoreSource` schema of the Discovery document, which says Cloud SQL; see Notes)'),
    ('discoveryengine', 'GoogleCloudDiscoveryengineV1betaFirestoreSource', 'projectId'): ('The project ID that the Cloud SQL source is in',
        'The project ID that the Firestore source is in (corrected from the `FirestoreSource` schema of the Discovery document, which says Cloud SQL; see Notes)'),
    # #1243 の Codex P1: NotebookLM の TextContent.content が表示名と説明されている
    ('discoveryengine', 'GoogleCloudNotebooklmV1alphaUserContentTextContent', 'content'): ('The name to be displayed for the source.',
        'The text to upload as the source (rewritten from the Discovery document, which describes `content` as the name to be displayed; `sourceName` is the display name; see Notes).'),
    # #1242 の Codex P0: Control / Conversation の name の `dataStore`（ルートは `dataStores`）
    ('discoveryengine', 'GoogleCloudDiscoveryengineV1Control', 'name'): ('Fully qualified name `projects/*/locations/global/dataStore/*/controls/*`', 'Fully qualified name `projects/*/locations/global/dataStores/*/controls/*` (corrected from the `Control` schema of the Discovery document, which writes `dataStore`; the `controls` routes take a variable location in their URL syntax, but neither source says which locations the service accepts; controls are also named under `projects/*/locations/*/collections/*/dataStores/*/controls/*` and `projects/*/locations/*/collections/*/engines/*/controls/*`; see Notes)'),
    ('discoveryengine', 'GoogleCloudDiscoveryengineV1Conversation', 'name'): ('`projects/{project}/locations/global/collections/{collection}/dataStore/*/conversations/*` or `projects/{project}/locations/global/collections/{collection}/engines/*/conversations/*`', '`projects/{project}/locations/global/collections/{collection}/dataStores/*/conversations/*` or `projects/{project}/locations/global/collections/{collection}/engines/*/conversations/*` (corrected from the `Conversation` schema of the Discovery document, where it reads `dataStore`; the `conversations` routes take a variable location in their URL syntax, but neither source says which locations the service accepts; a conversation of a data store outside `collections/` is named `projects/{project}/locations/{location}/dataStores/*/conversations/*`; each format is the name for the `conversations` routes of the same shape; see Notes)'),
    ('discoveryengine', 'GoogleCloudDiscoveryengineV1alphaControl', 'name'): ('Fully qualified name `projects/*/locations/global/dataStore/*/controls/*`', 'Fully qualified name `projects/*/locations/global/dataStores/*/controls/*` (corrected from the `Control` schema of the Discovery document, which writes `dataStore`; the `controls` routes take a variable location in their URL syntax, but neither source says which locations the service accepts; controls are also named under `projects/*/locations/*/collections/*/dataStores/*/controls/*` and `projects/*/locations/*/collections/*/engines/*/controls/*`; see Notes)'),
    ('discoveryengine', 'GoogleCloudDiscoveryengineV1alphaConversation', 'name'): ('`projects/{project}/locations/global/collections/{collection}/dataStore/*/conversations/*` or `projects/{project}/locations/global/collections/{collection}/engines/*/conversations/*`', '`projects/{project}/locations/global/collections/{collection}/dataStores/*/conversations/*` or `projects/{project}/locations/global/collections/{collection}/engines/*/conversations/*` (corrected from the `Conversation` schema of the Discovery document, where it reads `dataStore`; the `conversations` routes take a variable location in their URL syntax, but neither source says which locations the service accepts; a conversation of a data store outside `collections/` is named `projects/{project}/locations/{location}/dataStores/*/conversations/*`; each format is the name for the `conversations` routes of the same shape; see Notes)'),
    ('discoveryengine', 'GoogleCloudDiscoveryengineV1betaControl', 'name'): ('Fully qualified name `projects/*/locations/global/dataStore/*/controls/*`', 'Fully qualified name `projects/*/locations/global/dataStores/*/controls/*` (corrected from the `Control` schema of the Discovery document, which writes `dataStore`; the `controls` routes take a variable location in their URL syntax, but neither source says which locations the service accepts; controls are also named under `projects/*/locations/*/collections/*/dataStores/*/controls/*` and `projects/*/locations/*/collections/*/engines/*/controls/*`; see Notes)'),
    ('discoveryengine', 'GoogleCloudDiscoveryengineV1betaConversation', 'name'): ('`projects/{project}/locations/global/collections/{collection}/dataStore/*/conversations/*` or `projects/{project}/locations/global/collections/{collection}/engines/*/conversations/*`', '`projects/{project}/locations/global/collections/{collection}/dataStores/*/conversations/*` or `projects/{project}/locations/global/collections/{collection}/engines/*/conversations/*` (corrected from the `Conversation` schema of the Discovery document, where it reads `dataStore`; the `conversations` routes take a variable location in their URL syntax, but neither source says which locations the service accepts; a conversation of a data store outside `collections/` is named `projects/{project}/locations/{location}/dataStores/*/conversations/*`; each format is the name for the `conversations` routes of the same shape; see Notes)'),
    ('bigquerydatatransfer', 'ListTransferRunsResponse', None): (
        'The returned list of pipelines in the project.',
        'The returned list of transfer runs of the transfer config (`transferRuns`; the response of `transferConfigs.runs.list`; corrected, see Notes).'),
    ('bigqueryconnection', 'ConnectorConfiguration', 'parameters'): (
        'call ConnectionService.UpdateConnection with `update_mask` set to `configuration.parameters.parameter_id`.',
        'call `bigqueryconnection.projects.locations.connections.patch` (the REST method of the RPC `ConnectionService.UpdateConnection`) with the required `updateMask` query parameter set to `configuration.parameters.parameter_id` (method and parameter names given in REST form; see Notes).'),
    ('bigqueryconnection', 'ConnectorConfigurationAuthentication', 'parameters'): (
        ' To update a single parameter value, call ConnectionService.UpdateConnection with `update_mask` set to `configuration.parameters.parameter_id`. If ``parameter_id`` doesn\'t fit the `[a-zA-Z0-9_]+` pattern, ``parameter_id`` should be escaped with backticks\u2014for example, ``configuration.parameters.`parameter id` ``.',
        ' (The update-mask instructions of the Discovery text, which name the `parameters` map of `ConnectorConfiguration`, are left out; see Notes.)'),
}
PROP_HIT = set()

# google.protobuf.Any は Discovery では map<string, any> になり @type が見えないので、行と Notes で補う（#1256 の Codex P2）
ANY_MARK = '`google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes.'
ANY_NOTE = ('- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". '
            'The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; '
            'a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.')

def any_mark(d):
    for sc in (d.get('schemas') or {}).values():
        for p in (sc.get('properties') or {}).values():
            ap = p.get('additionalProperties') or (p.get('items') or {}).get('additionalProperties') or {}
            if 'Contains field @type' in (ap.get('description') or '') and ANY_MARK not in (p.get('description') or ''):
                p['description'] = ((p.get('description') or '').rstrip() + ' ' + ANY_MARK).strip()
    return d

def prop_corr(d, name):
    for (api, sn, pn), (old, new) in PROP_CORR.items():
        if api != name: continue
        p = (d.get('schemas', {}).get(sn) or {}) if pn is None else ((d.get('schemas', {}).get(sn) or {}).get('properties') or {}).get(pn)
        if p and old in (p.get('description') or ''):
            p['description'] = p['description'].replace(old, new); PROP_HIT.add((api, sn, pn))
    return d

def src_fix(text, name):
    # 版ごとの Discovery document に同じ原文があるとは限らないため、どれか 1 版で当たれば良い（gen_rest の最後に未適用を検査する）
    for i, (api, old, new, _) in enumerate(SRC_FIX):
        if api in (name, '*') and old in text:
            # google.iam.v1 の共通の訂正（`TestPermissionsRequest` → `TestIamPermissionsRequest`）は、その API が自前の `TestPermissionsRequest`
            # スキーマを持つ場合（deploymentmanager 等）は誤り。原文のままの参照が正しい（#2183 のレビューで差し戻し）
            if old.startswith('A subset of `TestPermissionsRequest.permissions`') and re.search(r'"id"\s*:\s*"TestPermissionsRequest"', text):
                continue
            SRC_HIT.add(i); text = text.replace(old, new)
    return text

# Discovery のパラメータ説明が誤っているもの（表のセルを置き換え、原文は REST_ERRATA の Notes に残す）。
# 値が (本文, 注記) の組のものは、廃止済みの手順を省いた短縮版（省いた理由は Notes に書く）
_DTS_AUTH = ("Deprecated: Authorization code was required when `transferConfig.dataSourceId` is 'youtube_channel' but it is no longer used in any data sources. Use `versionInfo` instead.",
             '(Shortened from the Discovery document: the former authorization-code procedure is omitted; see Notes.)')
PARAM_CORR = {
    ('bigqueryreservation.projects.locations.capacityCommitments.create', 'parent'): 'Required. The admin project and location of the capacity commitments (`projects/{project}/locations/{location}`, from the path pattern). E.g., `projects/myproject/locations/US`.',
    ('bigqueryreservation.projects.locations.capacityCommitments.list', 'parent'): 'Required. The admin project and location of the capacity commitments (`projects/{project}/locations/{location}`, from the path pattern). E.g., `projects/myproject/locations/US`.',
    ('bigquerydatatransfer.projects.locations.transferConfigs.patch', 'serviceAccountName'): 'Optional service account email. The transfer config runs with this service account\'s credentials (the `create` description says the config "will be created with this service account\'s credentials"; the `versionInfo` description of this method says it should not be set "when `service_account_name` is used to update the transfer config"). This account is not the credential that authenticates the PATCH request: the caller authenticates with its own OAuth 2.0 access token and must have permission to act as this service account (`iam.serviceAccounts.actAs`, in the Service Account User role `roles/iam.serviceAccountUser` granted on that service account; see `references/data-transfer-scheduled-queries/scheduling-queries.md`). Not all data sources support service account credentials; for the latest list, read about [using service accounts](https://cloud.google.com/bigquery-transfer/docs/use-service-accounts). With the `bq` tool, `bq update --transfer_config` applies `--service_account_name` only together with `--update_credentials`.',
    ('bigquerydatatransfer.projects.locations.transferConfigs.patch', 'name'): 'Required. The resource name of the existing transfer config to update; this route takes `projects/{project_id}/locations/{region}/transferConfigs/{config_id}` (from its path pattern), where `config_id` is the ID of the existing transfer config and is required; the ID is usually a UUID, but the UUID format is not guaranteed or required.',
    ('bigquerydatatransfer.projects.transferConfigs.patch', 'serviceAccountName'): 'Optional service account email. The transfer config runs with this service account\'s credentials (the `create` description says the config "will be created with this service account\'s credentials"; the `versionInfo` description of this method says it should not be set "when `service_account_name` is used to update the transfer config"). This account is not the credential that authenticates the PATCH request: the caller authenticates with its own OAuth 2.0 access token and must have permission to act as this service account (`iam.serviceAccounts.actAs`, in the Service Account User role `roles/iam.serviceAccountUser` granted on that service account; see `references/data-transfer-scheduled-queries/scheduling-queries.md`). Not all data sources support service account credentials; for the latest list, read about [using service accounts](https://cloud.google.com/bigquery-transfer/docs/use-service-accounts). With the `bq` tool, `bq update --transfer_config` applies `--service_account_name` only together with `--update_credentials`.',
    ('bigquerydatatransfer.projects.transferConfigs.patch', 'name'): 'Required. The resource name of the existing transfer config to update; this route takes `projects/{project_id}/transferConfigs/{config_id}` (from its path pattern), where `config_id` is the ID of the existing transfer config and is required; the ID is usually a UUID, but the UUID format is not guaranteed or required.',
    ('datacatalog.organizations.locations.setConfig', 'name'): 'Required. The organization whose config is being specified (`organizations/{organization}/locations/{location}`, from the path pattern).',
    ('datacatalog.organizations.locations.retrieveEffectiveConfig', 'name'): 'Required. The organization whose effective config is being retrieved (`organizations/{organization}/locations/{location}`, from the path pattern).',
    ('datacatalog.projects.locations.setConfig', 'name'): 'Required. The project whose config is being specified (`projects/{project}/locations/{location}`, from the path pattern).',
    ('datacatalog.projects.locations.retrieveEffectiveConfig', 'name'): 'Required. The project whose effective config is being retrieved (`projects/{project}/locations/{location}`, from the path pattern).',
    ('bigquery.datasets.undelete', 'datasetId'): 'Required. Dataset ID of the dataset to restore.',
    ('bigquery.rowAccessPolicies.insert', 'projectId'): 'Required. Project ID of the table of the row access policy to create.',
    ('bigquery.rowAccessPolicies.insert', 'datasetId'): 'Required. Dataset ID of the table of the row access policy to create.',
    ('bigquery.rowAccessPolicies.insert', 'tableId'): 'Required. Table ID of the table of the row access policy to create.',
    ('bigquery.rowAccessPolicies.update', 'projectId'): 'Required. Project ID of the table of the row access policy to update.',
    ('bigquery.rowAccessPolicies.update', 'datasetId'): 'Required. Dataset ID of the table of the row access policy to update.',
    ('bigquery.rowAccessPolicies.update', 'tableId'): 'Required. Table ID of the table of the row access policy to update.',
    ('bigqueryreservation.projects.locations.reservations.delete', 'name'): 'Required. Resource name of the reservation to delete. E.g., `projects/myproject/locations/US/reservations/team1-prod`.',
    ('bigqueryreservation.projects.locations.reservationGroups.delete', 'name'): 'Required. Resource name of the reservation group to delete. E.g., `projects/myproject/locations/US/reservationGroups/team1-prod`.',
    **{(f'bigquerydatatransfer.projects.{r}transferConfigs.{op}', 'authorizationCode'): _DTS_AUTH for r in ('', 'locations.') for op in ('create', 'patch')},
    ('bigquerydatatransfer.projects.locations.enrollDataSources', 'name'): 'Required. The name of the project and location resource in the form: `projects/{project_id}/locations/{location_id}` (from the path pattern `^projects/[^/]+/locations/[^/]+$`). For the regionless form `projects/{project_id}`, use `bigquerydatatransfer.projects.enrollDataSources`.',
    ('bigquerydatatransfer.projects.locations.unenrollDataSources', 'name'): 'Required. The name of the project and location resource in the form: `projects/{project_id}/locations/{location_id}` (from the path pattern `^projects/[^/]+/locations/[^/]+$`).',
    ('analyticshub.projects.locations.dataExchanges.listSubscriptions', 'resource'): 'Required. Resource name of the Data Exchange whose subscriptions are listed. e.g. `projects/123/locations/us/dataExchanges/456`.',
    ('analyticshub.projects.locations.dataExchanges.listings.listSubscriptions', 'resource'): 'Required. Resource name of the Listing whose subscriptions are listed. e.g. `projects/123/locations/us/dataExchanges/456/listings/789`.',
    ('analyticshub.projects.locations.dataExchanges.queryTemplates.create', 'parent'): 'Required. The data exchange that contains the new QueryTemplate. e.g. `projects/myproject/locations/us/dataExchanges/123`. Give the ID of the new QueryTemplate in `queryTemplateId`.',
    ('analyticshub.projects.locations.dataExchanges.queryTemplates.get', 'name'): 'Required. The resource path of the QueryTemplate itself. e.g. `projects/myproject/locations/us/dataExchanges/123/queryTemplates/myqueryTemplate`.',
}

# REST 索引（README）の説明列。Discovery の説明が提供終了した機能を現行のように書く API は、提供継続の範囲を書く（根拠は各ページの Notes）
API_DESC = {
    'datacatalog': 'Data Catalog metadata search and cataloging (custom entries, entry groups, tag templates) has the shutdown date June 1, 2026 on the Data Catalog deprecations page; '
                   'the Policy Tag Manager (taxonomies, policy tags) used by BigQuery continues under this endpoint (see Notes).',
    # Discovery の description が空の API は、リンク先のページの内容（API 名と版）だけを書く
    'ces': 'REST methods of the ces API (v1, v1beta).',
    'contactcenteraiplatform': 'REST methods of the contactcenteraiplatform API (v1alpha1).',
    'contactcenterinsights': 'REST methods of the contactcenterinsights API (v1).',
}

def api_desc(name, info):
    return API_DESC.get(name) or first_sentence(one_line(info.get('description')))

# 質問タグの updateMask は REST 表でもスキーマ表と同じ案内にする（#1258 の Codex P1）
PARAM_SUB.append(('contactcenterinsights\\.projects\\.locations\\.qaQuestionTags\\.patch$', 'updateMask', '* (not a confirmed updatable field: the Discovery document also lists `qa_question_tag_name`, which `QaQuestionTag` does not define; see Notes) * `qa_question_ids` - the list of questions the tag applies to', '`qaQuestionIds` (`qa_question_ids` in the description; REST JSON field masks use lowerCamelCase), the list of questions the tag applies to. The Discovery document also lists `qa_question_tag_name`, which `QaQuestionTag` does not define, so it is not a confirmed updatable field; see Notes.'))
PARAM_SEE_NOTE[('contactcenterinsights.projects.locations.qaQuestionTags.patch', 'updateMask')] = 'In the REST URL, send the listed field as `qaQuestionIds`.'
REST_ERRATA.append(('contactcenterinsights', 'so it is not a confirmed updatable field', 'Source inconsistency: the `updateMask` description of `UpdateQaQuestionTagRequest` and of `qaQuestionTags.patch` lists "`qa_question_tag_name` - the name of the tag", but `QaQuestionTag` has `name` and `displayName` and no such field. The type is not in the public protos (https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/contact_center_insights.proto, https://github.com/googleapis/googleapis/blob/2ebce051518da5fb33003def9d21c3986b989fb4/google/cloud/contactcenterinsights/v1/resources.proto), so which field it stands for is not confirmed. The other listed path, `qaQuestionIds`, is a field of `QaQuestionTag`. No update was sent to the API, so whether the server accepts either path is not measured'))

def _a2a_endpoints():
    """aiplatform の a2a のメソッドの `a2aEndpoint`: メソッド ID → (説明の例, flatPath から導いた値)（#1283 r1 の Codex P1）。
    `path` は `{+name}/a2a/{+a2aEndpoint}` の後ろに固定の接尾辞（`:send` 等）を付けるので、値は flatPath の `/a2a/` より後ろから、その接尾辞を除いたもの。"""
    out = {}
    for f in sorted(glob.glob(os.path.join(DATA, 'discovery', 'aiplatform.*.json'))):
        d = json.load(open(f, encoding='utf-8'))
        def walk(res):
            for r in res.get('resources', {}).values():
                walk(r)
            for m in res.get('methods', {}).values():
                prm = m.get('parameters', {}).get('a2aEndpoint')
                mp = re.search(r'/a2a/\{\+a2aEndpoint\}(.*)$', m.get('path', ''))
                fp = re.search(r'/a2a/(.*)$', m.get('flatPath', ''))
                if not (prm and mp and fp):
                    continue
                val = fp.group(1)[:len(fp.group(1)) - len(mp.group(1))] if mp.group(1) and fp.group(1).endswith(mp.group(1)) else fp.group(1)
                ex = re.search(r'(?:e\.g\.,|i\.e\.)\s*`?([^`\s]+?)`?\.?$', prm.get('description', ''))
                out[m['id']] = (ex.group(1) if ex else '', val)
        walk(d)
    return out


A2A_EP = _a2a_endpoints()


def _a2a_note(text):
    """本文にある a2a のメソッドのうち、`a2aEndpoint` の説明の例が flatPath から導いた値と食い違うものの Notes 行（無ければ None）。"""
    bad = []
    for mid, (ex, val) in sorted(A2A_EP.items()):
        if f'`{mid}`' not in text:
            continue
        pat = '^' + re.sub(r'\\\{[^}]*\\\}', '[^/]+', re.escape(val)) + '$'
        if not ex or not re.match(pat, ex):
            bad.append(f'`{mid}`: `{val}`')
    if not bad:
        return None
    return ('- Corrected from the Discovery document: the `a2aEndpoint` descriptions of the a2a methods give examples ("e.g., v1/message:send", '
            '"e.g., v1/message:stream.", "i.e. `v1/tasks/123`" and "i.e. `v1/tasks/123:subscribe`.") that do not match the URL of each method. Its '
            '`path` ends with `/a2a/{+a2aEndpoint}` followed by a fixed suffix for some methods (such as `:send`), so a value that ends with the suffix '
            'repeats it in the URL (`...:send:send`), and its `flatPath` gives the endpoint itself. The value of `a2aEndpoint`, taken from the `flatPath` '
            '(the part after `/a2a/`, without the suffix that `path` adds), is: ' + '; '.join(bad) + '. The descriptions in the table are verbatim')


_PT_ADDS = [
    ('pageToken', re.compile(r' In the REST JSON response the field is `nextPageToken` \(`[^`]+`\); pass its value as `pageToken`\.'),
     '"In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."'),
    ('pageSize', re.compile(r' In the REST JSON response the field is `nextPageToken` \(`[^`]+`\)\.'),
     '"In the REST JSON response the field is `nextPageToken` (...)."'),
    ('nextPageToken', re.compile(re.escape(' In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name).')),
     '"In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."'),
    ('nextPageToken', re.compile(re.escape(' In REST, pass the value as the `pageToken` parameter of the next request to the same method (`next_page_token` in the description is the proto name of this response field, not a request parameter).')),
     '"In REST, pass the value as the `pageToken` parameter of the next request to the same method (`next_page_token` in the description is the proto name of this response field, not a request parameter)."'),
    ('nextPageToken', re.compile(re.escape(' In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name).')),
     '"In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name)."'),
]

_NPT_QUERY = ' In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name).'
_NPT_BODY = ' In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name).'
# discoveryengine の search / searchLite は POST。配布ページで手直しした文をそのまま生成する（PR #3965 のレビュー）
_NPT_SEARCH = (' In REST, `servingConfigs.search` and `servingConfigs.searchLite` are POST methods, so pass the value as the `pageToken` field in the '
               'JSON request body (`SearchRequest`) of the next request, not as a query parameter (`page_token` is the proto field name).')
_PT_ADDS.append(('nextPageToken', re.compile(re.escape(_NPT_SEARCH)),
                 'the sentence that starts "In REST, `servingConfigs.search` and `servingConfigs.searchLite` are POST methods"'))

_PT_PLACES = {}
def page_token_places(api, schema):
    """その型を応答に持つメソッド（API の全版）ごとに (pageToken がクエリ, pageToken が要求本文) を返す。"""
    if api not in _PT_PLACES:
        out = {}
        for f in sorted(glob.glob(f'{DATA}/discovery/{api}.*.json')):
            d = json.load(open(f, encoding='utf-8'))
            todo = [d]
            while todo:
                r = todo.pop()
                todo += list((r.get('resources') or {}).values())
                for m in (r.get('methods') or {}).values():
                    req = (d.get('schemas') or {}).get((m.get('request') or {}).get('$ref')) or {}
                    out.setdefault((m.get('response') or {}).get('$ref'), []).append(
                        ('pageToken' in (m.get('parameters') or {}), 'pageToken' in (req.get('properties') or {})))
        _PT_PLACES[api] = out
    return _PT_PLACES[api].get(schema, [])

def pagetoken_notes(text):
    """生成器が pageToken / pageSize / nextPageToken の行に足した REST の名前の補足を Notes で開示する（足した文は Discovery に無い。
    2026-12 の gcp-networking 再生成のレビュー: vpcaccess の REST、apim / ids / networksecurity の rest-schemas）。"""
    out = []
    for fld, rx, quote in _PT_ADDS:
        owners, cur = [], None
        for ln in text.split('\n'):
            mh = re.match(r'### `([^`]+)`(?: \([^)]*\))?(?: parameters| fields)?(?: \([^)]*\))?$', ln)
            if mh: cur = mh.group(1); continue
            if cur and ln.startswith(f'| `{fld}` |') and rx.search(ln) and cur not in owners: owners.append(cur)
        if not owners: continue
        rest = fld != 'nextPageToken'
        who = (f'`{owners[0]}`' if len(owners) == 1 else ', '.join(f'`{o}`' for o in owners[:-1]) + f' and `{owners[-1]}`') if len(owners) <= 6 else f'{len(owners)} {"methods" if rest else "types"} (`{owners[0]}` … `{owners[-1]}`)'
        if 'searchLite' in quote:
            req = ' and '.join(f'`{o[:-len("Response")]}Request`' for o in owners)
            out.append(f'- Added to the Discovery description: the `{fld}` row{"s" if len(owners) > 1 else ""} of {who} end{"" if len(owners) > 1 else "s"} with {quote}; the Discovery description'
                       + ('s do' if len(owners) > 1 else ' does') + ' not say this. It follows from the same Discovery document, where both methods are POST and '
                       f'`pageToken` is a field of {req}, not a query parameter.')
            continue
        out.append(f'- Added to the Discovery description: the `{fld}` row{"s" if len(owners) > 1 else ""} of {who} end{"" if len(owners) > 1 else "s"} with {quote}; the Discovery description'
                   + ('s do' if len(owners) > 1 else ' does') + ' not say this. '
                   + ('The name and the response type come from the same method in the Discovery document.' if rest else 'It restates the `pageToken` field that the request body type of the method returning this type defines in the same Discovery document.' if 'request body' in quote else 'It restates the `pageToken` query parameter that the list methods define in the same Discovery document.'))
    # 非推奨のフィールドの行に足した移行先の REST JSON の名前（rest_name_note）も開示する（networksecurity の `wildfireInlineMlSettings`）
    owners, cur = [], None
    for ln in text.split('\n'):
        mh = re.match(r'### `([^`]+)`(?: \([^)]*\))? fields(?: \([^)]*\))?$', ln)
        if mh: cur = mh.group(1); continue
        mr = re.match(r'\| `([^`]+)` \|', ln)
        if cur and mr and ' REST JSON field name of the replacement' in ln and f'{cur}.{mr.group(1)}' not in owners: owners.append(f'{cur}.{mr.group(1)}')
    if owners:
        who = ', '.join(f'`{o}`' for o in owners[:-1]) + f' and `{owners[-1]}`' if len(owners) > 1 else f'`{owners[0]}`'
        out.append(f'- Added to the Discovery description: the {who} row{"s end" if len(owners) > 1 else " ends"} with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) '
                   'field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.')
    return out


def page_notes(text, name=''):
    """生成済み本文から、上流 Discovery の欠落・置換に関する Notes 行を返す。"""
    n = pagetoken_notes(text) + [f'- {t}.' for api, trig, t in REST_ERRATA if api in (name, '*') and (trig.search(text) if isinstance(trig, re.Pattern) else trig in text)]
    # 「single resource such as `cmekConfig`」の例は、そのページに cmekConfig のメソッドがあるときだけ書く（無いページでは読者が例を特定できない。
    # 2026-12 の gcp-networking 再生成のレビュー: networksecurity）
    if not re.search(r'[Cc]mekConfig', text):
        n = [x.replace(', or for a single resource such as `cmekConfig` the matching `get...` / `update...` method', '') for x in n]
    if name == 'servicemanagement':
        # 経路の説明(flatPath の name)が当てはまらないので、共通の Notes の理由を差し替える。1 件でも当たらなければ止める
        _hit = [i for i, x in enumerate(n) if x.startswith('- Shortened from the Discovery document: the `returnPartialSuccess`')]
        for i in _hit:
            for _old, _new in SM_RPS_NOTE:
                if _old not in n[i]:
                    raise SystemExit(f'servicemanagement: the returnPartialSuccess note no longer contains {_old!r}')
                n[i] = n[i].replace(_old, _new)
    if name == 'aiplatform' and 'a2aEndpoint' in text:
        _an = _a2a_note(text)
        if _an:
            n.append(_an + '.')
    # SRC_FIX の置換後は JSON 文字列の中身（\" 等のエスケープ付き）なので、デコードしてから本文と照合する
    n += list(dict.fromkeys(f'- {t}.' for api, old, new, t in SRC_FIX if t and api in (name, '*') and esc(json.loads('"' + new + '"')) in text))
    if ANY_MARK in text: n.append(ANY_NOTE)
    norm = lambda x: re.sub(r'\s+', ' ', re.sub(r'[^A-Za-z0-9 ]', '', x))
    plain = norm(text)
    if any(c.split('\x00')[1] in text and norm(c.split('\x00')[0] + ' ' + c.split('\x00')[1]) in plain for c in AIP_REPLACED):
        n.append(f'- Adapted from the official docs: Google-internal `go/aip/N` links in the Discovery descriptions are replaced with the public AIP pages `{AIP}N`.')
    if INTERNAL in text:
        n.append(f'- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms '
                 f'such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) '
                 f'are replaced with `{INTERNAL}`; they are not reachable outside Google.')
    # `[a-z]//[a-z]` は `https://` と区別できる（`//` の直前が英字）。`.../projects//locations` のように URL 中で欠落した場合も拾う
    # 欠落の跡がある行（表の行・見出し）を特定し、Notes にそのフィールド名を挙げる（該当しないページに一般論の注記を出さない）
    # `E.g.: `...`` のような「略語の点 + コロン」は欠落の跡ではない
    _ph = re.compile(r'[a-z]//[a-z]|where `` |\\`\\`|&& in \w|"@\.|(?<!end in )(?<!end with )"/"|\*/[a-zA-Z]+/`|gs:///|[a-z]-@[a-z]|(?<![Ee]\.g)(?<![Ii]\.e)\.: `')
    _hits = []; _hd = ''
    for _ln in text.split('\n'):
        if _ln.startswith('### '): _hd = re.sub(r'^### `?([^` ]+)`?.*$', r'\1', _ln)
        if _ln.startswith('## Notes'): break
        if _ph.search(_ln):
            _m = re.match(r'\| `([^`]+)` \|', _ln)
            _nm = (f'{_hd}.{_m.group(1)}' if _hd and _m else _m.group(1) if _m else _hd) or '?'
            if _nm not in _hits: _hits.append(_nm)
    if _hits:
        n.append('- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: ' + ', '.join(f'`{x}`' for x in _hits[:12]) + (', ...' if len(_hits) > 12 else '') + '): a format such as '
                 '`projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as '
                 '`... && in labels` lost its left operand (for example `\'label_value\' in labels`). Check the method or field in the '
                 'product\'s REST reference before relying on such a format.')
    return n

_ENUM_DEP_RE = re.compile(r'Deprecated:\s*Use `([^`]+)` instead\.')
_ENUM_DEF_RE = re.compile(r'\b[Dd]efaults? to `?([A-Z][A-Z0-9_]+)`?')
_ENUM_REC_RE = re.compile(r'deprecated and will be removed in the future\. We recommend using `([^`]+)` instead\.')
def enum_of(p):
    """Discovery の enum 値（配列要素の enum を含む）を説明セルの末尾に付ける文字列。値の説明（enumDescriptions）はサイズ上限のため省くが、
    非推奨の値（enumDeprecated、または説明が "Deprecated" で始まるもの）には印と移行先を付ける（#1243 の Codex P1）。"""
    src = p if p.get('enum') else (p.get('items') or {})
    e = src.get('enum')
    if not e: return ''
    ds, dp = src.get('enumDescriptions') or [], src.get('enumDeprecated') or []
    def one(i, x):
        d = ds[i] if i < len(ds) else ''
        m = _ENUM_DEP_RE.match(d) or _ENUM_REC_RE.search(d)
        if m: return f'`{x}` (deprecated; use `{m.group(1)}`, see Notes)'
        if (i < len(dp) and dp[i]) or d.lower().startswith('deprecated'): return f'`{x}` (deprecated, see Notes)'
        return f'`{x}`'
    # フィールドの説明が既定値を（条件付きで）述べていれば、値の説明から引いた「`X` defaults to `Y`.」を足さない。足すと説明と重複し、
    # 条件（`policy_mode = PRESET` のときだけ等）の無い断定になる（2026-12 の gcp-networking 再生成のレビュー: networkconnectivity の Hub）
    _fd = (p.get('description') or '') + ' ' + ((p.get('items') or {}).get('description') or '')
    dflt = ''.join(f' `{x}` defaults to `{m.group(1)}`.' for x, d in zip(e, ds) for m in [_ENUM_DEF_RE.search(d)] if m and m.group(1) in e
                   and not re.search(r'\b[Dd]efaults? to `?' + re.escape(m.group(1)) + r'\b', _fd))
    return ' Values: ' + ', '.join(one(i, x) for i, x in enumerate(e)) + '.' + dflt

def sig(s):
    """スキーマの同一性判定に使う署名（フィールド名 → 型と enum の値。配列要素・map 値の参照型まで含む）。
    enum の値を含めないと、値だけが違う版が「same fields」にまとまり、代表の版に無い値がページから落ちる（#3806: securitycenter の
    `MitreAttack` で v1beta1 / v1beta2 だけにある `CLOUD_STORAGE_OBJECT_DISCOVERY`）。値の並び順の違いは差とみなさない。"""
    return {pn: type_of(p) + '|' + type_of(p.get('additionalProperties') or {}) + '|' + ','.join(sorted(enum_values(p))) for pn, p in (s.get('properties') or {}).items()}

def enum_values(p):
    """フィールド・引数の enum の値の集合（配列要素・map 値とその配列要素を含む）。"""
    ap_ = p.get('additionalProperties') or {}
    return {x for q in (p, p.get('items') or {}, ap_, ap_.get('items') or {}) for x in q.get('enum') or []}

def param_versions(mv, shown):
    """メソッドの引数の表に足す、版ごとの差。mv は {版: メソッド}、shown は表の元にした版。
    戻り値は (表にある引数 → 説明の末尾に足す文, [(ほかの版だけにある引数, 定義を採った版, 末尾に足す文)])。
    enum の値は、その引数を持つ版のうち一部にしか無いものすべて（表の元にした版だけの値も含む）に版を付ける。"""
    ps = {v: m.get('parameters') or {} for v, m in mv.items()}; base = ps[shown]
    def note(pn):
        has = [v for v in ps if pn in ps[v]]; t = ''
        if len(has) < len(ps): t += f' Only in {", ".join(has)} (not in {", ".join(v for v in ps if v not in has)}).'
        vals = {v: enum_values(ps[v][pn]) for v in has}; en = [v for v in has if vals[v]]
        part = {x: [v for v in has if x in vals[v]] for x in sorted(set().union(*vals.values()))}
        part = {x: vs for x, vs in part.items() if len(vs) < len(has)}  # en ではなく has と比べる。表の元にした版に enum が無くても、ほかの版の値を落とさない
        if part: t += ' Values only in some versions: ' + ', '.join(f'`{x}` ({", ".join(vs)})' for x, vs in part.items()) + '.'
        if en and len(en) < len(has): t += f' No enum values in {", ".join(v for v in has if v not in en)}.'
        return t
    mark = {pn: note(pn) for pn in base}
    names = dict.fromkeys(pn for v in ps for pn in ps[v] if pn not in base)
    return mark, [(pn, next(v for v in ps if pn in ps[v]), note(pn)) for pn in names]

def gen_rest():
    apis = {}
    for f in sorted(glob.glob(f'{DATA}/discovery/*.json')):
        name, ver = os.path.basename(f)[:-5].rsplit('.', 1)
        if skill_for_api(name) == a.skill and (not a.apis or name in a.apis.split(',')):
            apis.setdefault(name, []).append(ver)
    top, top_s = [], []
    rrows = []
    for name in sorted(apis):
        _rest_pending = []
        vers = sorted(apis[name], key=vkey, reverse=True)
        meths = {}  # id -> (ver, parts, m, d)
        schemas = {}; svers = {}  # svers: 同じ定義を共有する版の一覧（集約された型は複数）
        info = None; revs = {}; ver_docs = {}
        for v in vers:
            d = any_mark(prop_corr(json.loads(src_fix(open(f'{DATA}/discovery/{name}.{v}.json', encoding='utf-8').read(), name)), name))
            info = info or d; revs[v] = d.get('revision'); ver_docs[v] = d
            lst = []; walk(d, [], lst)
            for parts, m in lst:
                if m['id'] not in meths: meths[m['id']] = {'v': [v], 'parts': parts, 'm': m, 'd': d, 'mv': {v: m}, 'dv': {v: d}}
                else: meths[m['id']]['v'].append(v); meths[m['id']]['mv'][v] = m; meths[m['id']]['dv'][v] = d
            for sn, s in d.get('schemas', {}).items():
                # 先に見たバージョン（preferred）と property 集合が同じなら集約、異なればバージョン別の項目として残す
                same = next((k for k, (vv, ss) in schemas.items() if k.split(' ')[0] == sn and sig(ss) == sig(s)), None)
                if same is None:
                    _k = sn if sn not in schemas else f'{sn} ({v})'; schemas[_k] = (v, s); svers[_k] = [v]
                else: svers[same].append(v)
        base = (info.get('rootUrl', '') + info.get('servicePath', '')).rstrip('/')
        # グルーピング: 最上位リソース
        groups = {}
        for mid, e in meths.items(): groups.setdefault(e['parts'][0] if len(e['parts']) > 1 else '(service)', []).append(mid)
        blocks = []
        for gk in sorted(groups):
            for mid in sorted(groups[gk]):
                e = meths[mid]; m = e['m']; d = e['d']
                url = d['rootUrl'].rstrip('/') + '/' + (d.get('servicePath', '') + m['path']).lstrip('/') if not m['path'].startswith('/') else d['rootUrl'].rstrip('/') + m['path']
                # Discovery の説明が誤っているメソッドは訂正した説明を出し、原文は REST_ERRATA の Notes に残す
                _desc = f'{METHOD_CORR[mid]} (Corrected from the Discovery document; the original description is quoted in Notes.)' if mid in METHOD_CORR else (scope_corr(m) or esc(one_line(m.get("description"))))
                # 説明の一文だけが誤っているもの（存在しない操作の案内等）は、その文を訂正文に置き換える（原文は REST_ERRATA の Notes に残す）
                for _px, _o, _n in DESC_SUB:
                    if mid.startswith(_px): _desc = _desc.replace(_o, _n)
                # 説明に欠けている呼び出し上の注意を説明の後ろに足す（根拠は REST_ERRATA の Notes）
                for _rx, _add in DESC_ADD:
                    if re.match(_rx, mid): _desc += ' ' + _add
                # #1239 の Codex P1: engines 配下のルートの説明が親を DataStore と言う（path パターンの親は Engine）
                if mid.startswith('discoveryengine.') and '.engines.' in mid and '.dataStores.' not in mid and re.search(r'\b(?:parent DataStore|this dataStore)\b', _desc) and (flat_form(m, 'parent') or '').endswith('/engines/{enginesId}'):
                    # #1239 の Codex P2: 冒頭から Engine と書く（原文との差は Notes）
                    _desc = re.sub(r'\b(?:parent DataStore|this dataStore)\b', lambda x: 'parent Engine' if x.group(0).startswith('parent') else 'this Engine', _desc).rstrip('.') + ' (corrected from the Discovery document, which names a data store; see Notes).'
                L = [f'### `{mid}`', '', f'- Versions: {", ".join(e["v"])}', f'- `{m["httpMethod"]} {url}`', f'- {_desc}']
                # 同じ API の別メソッドと URL テンプレートが同じで flatPath だけが違う場合は、このメソッドの実ルートを示す
                # （path 変数の説明が複数の種類のリソース名を挙げ、どちらを展開するか説明だけでは決まらないものに限る）
                _pv = [p.get('description') or '' for p in (m.get('parameters') or {}).values() if p.get('location') == 'path']
                if (any(re.search(r'\b(?:either|OR)\b', x) for x in _pv) or mid.startswith(ROUTE_NOTE_APIS)) and m.get('flatPath') and m['path'] in url and any(o['m'] is not m and o['m'].get('httpMethod') == m['httpMethod'] and o['m'].get('path') == m['path']
                                                                  and o['m'].get('flatPath') != m['flatPath'] for o in meths.values()):
                    L.append(f'- Route of this method (from its `flatPath`; another method shares the URL template above): `{m["httpMethod"]} {url.replace(m["path"], m["flatPath"])}`')
                # google.cloud.location.Locations の共通説明は「name が空なら公開ロケーション」と書くが、REST ルートの name は必須のパス変数
                _np = (m.get('parameters') or {}).get('name') or {}
                if mid.endswith('.locations.list') and 'If `name` is empty' in (m.get('description') or '') and _np.get('location') == 'path':
                    # 親は pattern の先頭のコレクションから決める（`organizations.locations.list` の pattern は `^organizations/[^/]+$` で、
                    # 「set it to the project」は誤り。2026-12 の gcp-networking 再生成のレビュー）
                    _top = re.match(r'\^?([a-z][A-Za-z]*)/', _np.get('pattern') or '')
                    _tc = _top.group(1) if _top else 'projects'
                    _tn = {'projects': 'project', 'organizations': 'organization', 'folders': 'folder', 'billingAccounts': 'billing account'}.get(_tc, _tc[:-1] if _tc.endswith('s') else _tc)
                    _tv = {'billingAccounts': 'billingAccount'}.get(_tc, _tc[:-1] if _tc.endswith('s') else _tc)
                    L.append(f'- In the REST route above, `name` is a required path variable: set it to the {_tn} (`{_tc}/{{{_tv}}}`, path pattern `' + (_np.get('pattern') or '') + '`). The Discovery document defines no URL for the empty-`name` case in the description above.')
                if mid in META_UPLOAD:
                    _rq0 = (m.get('request') or {}).get('$ref')
                    L.append(f'- Upload URI: the two MIME parts described above are the `uploadType=multipart` form. With `uploadType=resumable`, the request that starts the session carries the `{_rq0}` configuration as its JSON body, and the data is sent to the session URI that the response returns (see the Media upload lines below).')
                if m.get('deprecated'): L.append('- Deprecated: `deprecated: true` in the Discovery document')
                if mid in METHOD_SHUTDOWN: L.append('- Shut down: ' + METHOD_SHUTDOWN[mid])
                if mid in METHOD_NOTE: L.append('- ' + METHOD_NOTE[mid])
                # mediaUpload を持つメソッドは、ファイル本体を通常の URL ではなく upload 用のパスへ送る（uploadType で形式を選ぶ）
                mu = m.get('mediaUpload') or {}
                for proto, pv in (mu.get('protocols') or {}).items():
                    uurl = d['rootUrl'].rstrip('/') + pv['path']
                    _rq = (m.get('request') or {}).get('$ref')
                    if proto == 'simple':
                        # 説明が「設定とデータを 2 つの multipart MIME パートで送る」とするメソッド（bigquery.jobs.insert）は、ファイルだけを送る media では設定を渡せない
                        if mid in META_UPLOAD and pv.get('multipart'):
                            kinds = f'`uploadType=multipart` (a `multipart/related` body with the `{_rq}` JSON part followed by the content part; `uploadType=media` sends only the file and cannot carry the `{_rq}` configuration this method needs)'
                        else:
                            kinds = '`uploadType=media` (the body is the file content only)' + (
                                ' or `uploadType=multipart` (a `multipart/related` body with the JSON metadata part followed by the content part)' if pv.get('multipart') else '')
                    else:
                        kinds = '`uploadType=resumable` (starts a resumable upload session' + (f'; the request that starts the session carries the `{_rq}` JSON in its body' if _rq else '') + '; send the content to the session URI that the response returns)'
                        # Discovery の resumable 用パス（/resumable/upload/...）は製品ドキュメントの手順に出てこない。手順どおり simple のパスに uploadType=resumable を付ける
                        sp = (mu['protocols'].get('simple') or {}).get('path')
                        if sp:
                            kinds += f'; the Discovery document also lists the path `{pv["path"]}` for this protocol'
                            uurl = d['rootUrl'].rstrip('/') + sp
                    # jobs.insert の simple プロトコルで使える形式は multipart だけなので、見出しも multipart にする（Discovery のプロトコル名は括弧内に残す）
                    _lab = 'multipart; the Discovery `simple` protocol' if proto == 'simple' and mid in META_UPLOAD and pv.get('multipart') else proto
                    L.append(f'- Media upload ({_lab}): `{m["httpMethod"]} {uurl}` with {kinds}')
                if mu:
                    lim = [f'accepted media types: {", ".join(f"`{x}`" for x in mu.get("accept", []))}'] if mu.get('accept') else []
                    if mu.get('maxSize'): lim.append(f'maximum size: {mu["maxSize"]} bytes')
                    if lim: L.append('- Media upload limits: ' + '; '.join(lim))
                if m.get('scopes'): L.append('- Scopes: ' + ', '.join(f'`{s}`' for s in m['scopes']))
                req = (m.get('request') or {}).get('$ref'); res = (m.get('response') or {}).get('$ref')
                # Discovery が名前の無い型（任意フィールドの object）で書く本文は「—」（本文なし）にせず、JSON object と明記する
                _anon = lambda k: m.get(k) is not None and '$ref' not in m[k]
                _rq = "`" + req + "`" if req else ('a JSON object (no named type in the Discovery document)' if _anon('request') else '—')
                _rs = "`" + res + "`" if res else ('a JSON object (no named type in the Discovery document)' if _anon('response') else '—')
                # 版ごとに本文・応答の型が異なるメソッドは版別に示す（先頭の版の型だけを書くと、他の版へ違う形の本文を送る案内になる）
                # 型名が同じでも版でフィールドが違えば版別に示す（rest-schemas では版の違う同名の型を見出し `Name` (version) で分けて載せる）
                _mv = meths[mid].get('mv') or {}; _dv = meths[mid].get('dv') or {}
                def _per(k, one):
                    refs = {vv: ((mm.get(k) or {}).get('$ref') or '—') for vv, mm in _mv.items()}
                    def _deep(sch, r0):
                        # r0 から $ref で届く型すべての定義（版の Discovery 内）を名前順に並べた文字列
                        seen, st = {}, [r0]
                        while st:
                            x = st.pop()
                            if x in seen or x not in sch: continue
                            seen[x] = sch[x]; st += re.findall(r'"\$ref":\s*"([^"]+)"', json.dumps(sch[x]))
                        return json.dumps({k: sig(v) for k, v in sorted(seen.items())}, sort_keys=True, default=str)
                    keys = {vv: (r, _deep(_dv[vv].get('schemas') or {}, r) if r != '—' else None) for vv, r in refs.items()}
                    if len(set(keys.values())) <= 1:
                        # 型が版別の見出しに分かれていて、このメソッドの版が既定の見出し（先に見た版）に含まれなければ、版を付けてリンクする
                        _r0 = next(iter(refs.values()))
                        if _r0 != '—' and _r0 in schemas and not all(vv in svers.get(_r0, [schemas[_r0][0]]) for vv in refs):
                            return ', '.join(f'\x04{r}\x05{vv}\x04' for vv, r in refs.items())
                        return one
                    # 外側の型は全版で同じで、参照先の型だけが版で違う: 共通の定義へリンクし、参照先は版で選ぶと書く
                    outer = {vv: (r, json.dumps(sig(((_dv[vv].get('schemas') or {}).get(r)) or {}), sort_keys=True, default=str) if r != '—' else None) for vv, r in refs.items()}
                    if len(set(outer.values())) == 1 and next(iter(refs.values())) != '—':
                        r = next(iter(refs.values()))
                        return f'\x06{r}\x06 (same fields in {", ".join(refs)}; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version\'s pinned Discovery document (linked in Notes))'
                    return ', '.join(f'\x04{r}\x05{vv}\x04' if r != '—' else f'— ({vv})' for vv, r in refs.items())
                _rq = _per('request', _rq); _rs = _per('response', _rs)
                if req or res or _anon('request') or _anon('response'): L.append(f'- Request: {_rq}; Response: {_rs}')
                # 版で本文の最上位フィールドが違うメソッドは、どの版にしか無いフィールドかを書く（v1 だけのフィールドを v1beta1 に送る誤りを防ぐ）
                if len(_mv) > 1:
                    _fs = {}
                    for vv, mm in _mv.items():
                        _r = (mm.get('request') or {}).get('$ref')
                        if _r: _fs[vv] = set((((_dv[vv].get('schemas') or {}).get(_r) or {}).get('properties') or {}).keys())
                    if len(_fs) > 1 and len({frozenset(x) for x in _fs.values()}) > 1:
                        _all = set().union(*_fs.values()); _grp = {}; _ogrp = {}
                        # 版の型で `Output only` と定義されたフィールドは、要求本文に送るフィールドではない（2026-12 の gcp-networking 再生成のレビュー:
                        # networksecurity の `explicitPrivateServiceConnectAttachment` を「Request body fields」に並べていた）。持つ版すべてで
                        # Output only のものは、応答のフィールドとして別の行に書く
                        def _oo(vv, f):
                            _pr = ((((_dv[vv].get('schemas') or {}).get((_mv[vv].get('request') or {}).get('$ref')) or {}).get('properties') or {}).get(f)) or {}
                            return bool(_pr.get('readOnly')) or bool(re.match(r'\s*(?:\[Output only\]|Output only\b)', _pr.get('description') or ''))
                        for f in sorted(_all):
                            hv = tuple(vv for vv in _fs if f in _fs[vv])
                            if len(hv) < len(_fs):
                                (_ogrp if all(_oo(vv, f) for vv in hv) else _grp).setdefault(hv, []).append(f)
                        _parts = []
                        for hv, fl in sorted(_grp.items(), key=lambda kv: (len(kv[0]), kv[0])):
                            _parts.append(', '.join(f'`{f}`' for f in fl[:12]) + (f' and {len(fl) - 12} more' if len(fl) > 12 else '') + f' ({", ".join(hv)} only)')
                        if _parts:
                            L.append('- Request body fields that not every version has (Discovery documents): ' + '; '.join(_parts) + '. Send only the fields of the version you call.')
                        _oparts, _on = [], 0
                        for hv, fl in sorted(_ogrp.items(), key=lambda kv: (len(kv[0]), kv[0])):
                            _on += len(fl)
                            _oparts.append(', '.join(f'`{f}`' for f in fl[:12]) + (f' and {len(fl) - 12} more' if len(fl) > 12 else '')
                                           + f' ({", ".join(hv)} only; defined as `Output only` in the {", ".join(hv)} schema, so do not send '
                                           + ('them' if len(fl) > 1 else 'it') + ' in a request body)')
                        if _oparts:
                            _ol = 'Output-only response field' + ('s' if _on > 1 else '') + ' that not every version has (Discovery documents): ' + '; '.join(_oparts) + '.'
                            # 要求本文のフィールドの行があれば同じ行に続ける（行を増やすと paginate() の行数が変わり、分割ページの境界が動く）
                            if _parts:
                                L[-1] += ' ' + _ol
                            else:
                                L.append('- ' + _ol)
                # パラメータ表はテンプレートの ## Options / Props に置く（ページ組み立て時に OPTSEP で分ける）
                P = []
                assert e['mv'][e['v'][0]] is m, mid  # 表の元は最初に登録した版
                _vmark, _vextra = param_versions(e['mv'], e['v'][0])
                if m.get('parameters') or _vextra:
                    P += ['| Parameter | In | Type | Required | Description |', '|---|---|---|---|---|']
                    order = m.get('parameterOrder', []) + [p for p in (m.get('parameters') or {}) if p not in m.get('parameterOrder', [])]
                    for pn in order:
                        p = m['parameters'][pn]
                        _pt = ''
                        for _px, _pp, _o, _n in PARAM_SUB:
                            if re.match(_px, mid) and pn == _pp and _o in (p.get('description') or ''):
                                p = dict(p, description=p['description'].replace(_o, _n))
                        # #1239 の Codex P0: Engine ルートの servingConfig の例が検索アプリの既定 ID（default_search）と違う
                        if mid.startswith('discoveryengine.') and '.engines.' in mid and pn == 'servingConfig' and 'servingConfigs/default_serving_config' in (p.get('description') or ''):
                            # 例そのものを default_search にし、原文の ID は Notes に残す（#1239 の Codex P1）
                            p = dict(p, description=p['description'].replace('/engines/*/servingConfigs/default_serving_config', '/engines/*/servingConfigs/default_search'))
                            _pt += ' The search app example uses `default_search`, the default serving config ID of a search app, not the Discovery document\'s `default_serving_config` (corrected; see Notes).'
                        for _rx, _ap, _add in PARAM_ADD:
                            if re.match(_rx, mid) and pn == _ap: _pt += ' ' + _add
                        # #1252 の Codex P0: FieldMask の説明が列挙する proto のフィールド名は、REST の URL では lowerCamelCase で送る
                        if p.get('format') == 'google-fieldmask':
                            # 説明の例文がパラメータ自身の名前（`update_mask`）を挙げることがある。フィールドのパスではないので一覧から外す（#1372 の Codex P0）
                            _self = {pn, re.sub(r'([A-Z])', lambda _m: '_' + _m.group(1).lower(), pn)}
                            # 要求本文の型そのものの名前（`vpc_flow_logs_config`、`intercept_deployment.description` の先頭）は、リソースを包む名前で
                            # FieldMask の経路ではない（経路はリソースからの相対。2026-12 の gcp-networking 再生成のレビュー: networkmanagement の
                            # `vpcFlowLogsConfig` を送る経路として挙げていた）
                            _rqs = re.sub(r'(?<!^)([A-Z])', lambda _m: '_' + _m.group(1).lower(), (m.get('request') or {}).get('$ref') or '').lower()
                            if _rqs:
                                # 型名に `google_cloud_<api>_v1_` の接頭辞がある API は、末尾が一致する名前（`collaborative_project_memory`）もラッパー名
                                _self |= {x for x in re.findall(r'`([a-z][a-z0-9_.]*)`', p.get('description') or '')
                                          if x == _rqs or x.startswith(_rqs + '.') or ('_' in x.split('.')[0] and _rqs.startswith('google_') and _rqs.endswith('_' + x.split('.')[0]))}
                            _fd = p.get('description') or ''
                            # 説明に `updateMask=output_config` のような例があれば、その経路だけを挙げる（`trace_sink` のようなラッパー名・更新できない `writer_identity` を並べない）
                            _ex = [x.strip() for e in re.findall(r'`updateMask=([^`\s]+)`', _fd) for x in e.split(',')]
                            _snake = list(dict.fromkeys(x for x in _ex if '_' in x and x not in _self))
                            # 説明が「(e.g. `description`; *not* `intercept_deployment.description`)」のように否定で挙げる経路は、送る経路ではない
                            # （2026-12 の gcp-networking 再生成のレビュー: `interceptDeployment.description` を送る経路として挙げていた）。
                            # 否定の経路があれば、それ以外に挙がる経路（リソースからの相対パス）だけを示す
                            _neg = set(re.findall(r'\*?\bnot\b\*?\s*`([a-z][a-z0-9_.]*)`', _fd))
                            if _neg and not _snake:
                                _rel = list(dict.fromkeys(x for x in re.findall(r'`([a-z][a-z0-9_.]*)`', _fd) if x not in _neg and x not in _self))
                                if _rel:
                                    _pt += ' In the REST URL, send each path in lowerCamelCase, relative to the resource: ' + ', '.join(
                                        '`' + re.sub(r'_([a-z0-9])', lambda _m: _m.group(1).upper(), x) + '`' for x in _rel) + '.'
                                _snake = ['']  # 下の一般規則（否定の経路を拾う）を当てない
                            _snake = [x for x in _snake if x]
                            if not _snake and not _neg:
                                _snake = list(dict.fromkeys(x for x in re.findall(r'`([a-z][a-z0-9_.]*)`', _fd) if '_' in x and x not in _self))
                            if not _snake and not _neg:
                                # コードスパンの無い平文の `profile_bytes and labels fields are supported`（`field_mask.proto` のような拡張子付きの語は除く）
                                _snake = list(dict.fromkeys(x for x in re.findall(r'(?<![\w`.])([a-z][a-z0-9]*(?:_[a-z0-9]+)+)(?![\w`]|\.[a-z])', _fd) if x not in _self))
                            if _snake:
                                _pt += ' In the REST URL, send each path in lowerCamelCase: ' + ', '.join('`' + re.sub(r'_([a-z0-9])', lambda _m: _m.group(1).upper(), x) + '`' for x in _snake) + ' (see Notes).'
                        if (mid, pn) in PARAM_SEE_NOTE:
                            _pt = ' ' + PARAM_SEE_NOTE[(mid, pn)]
                        # google.longrunning の共通説明は横断取得の例を `parent` で書くが、operations.list の path 変数は `name`
                        if pn == 'returnPartialSuccess' and 'parent' not in m['parameters'] and (m['parameters'].get('name') or {}).get('location') == 'path' and '`parent` is set to' in (p.get('description') or ''):
                            p = dict(p, description=p['description'].replace('`parent` is set to', '`name` is set to'))
                            _pt = ' (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`.)'
                            # 汎用例の `projects/example/locations/-` は、name がロケーションより深いリソースを指すルートでは URL にならない（#1238 の Codex P0）
                            _nf = flat_form(m, 'name') or ''
                            _ex = ' For example, when `name` is set to `"projects/example/locations/-"`.'
                            if _ex in p['description'] and not re.fullmatch(r'projects/\{[^}]+\}/locations/\{[^}]+\}', _nf):
                                p = dict(p, description=p['description'].replace(_ex, ''))
                                _pt = (' (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` '
                                       'of the text is omitted because `name` on this route takes the form above; whether this route supports reading across collections is not documented, see Notes.)')
                            else:
                                # flatPath に合う例は残すが、共通の google.longrunning の文であり、この API が `-` を受け付ける根拠ではない（#1240 の Codex P1）
                                _pt += ' The example `projects/example/locations/-` is the common `google.longrunning` text; whether this API supports `-` (reading across locations) is not documented, see Notes.'
                        # 上の条件に当たらない 2 つの形(2026-12-24 の照合): 説明にバッククォートが無いもの(dataplex の organizations の operations.list)と、
                        # `name` がクエリ引数で使わないもの(servicemanagement の operations.list)
                        if pn == 'returnPartialSuccess' and 'parent' not in m['parameters']:
                            _d = p.get('description') or ''
                            _np = m['parameters'].get('name') or {}
                            _bare = ' For example, when parent is set to "projects/example/locations/-".'
                            _tick = ' For example, when `parent` is set to `"projects/example/locations/-"`.'
                            if _np.get('location') == 'path' and _bare in _d and not re.fullmatch(r'projects/\{[^}]+\}/locations/\{[^}]+\}', flat_form(m, 'name') or ''):
                                p = dict(p, description=_d.replace(_bare, '').replace('field.This ', 'field. This ').replace('collections.This ', 'collections. This '))
                                _pt = (' (Corrected from the Discovery document: the text says `parent`; the path variable of this method is `name`. The generic example `projects/example/locations/-` '
                                       'of the text is omitted because `name` on this route takes the form above; whether this method supports reading across collections is not documented, see Notes.)')
                            elif _np.get('location') == 'query' and _np.get('description') == 'Not used.' and _tick in _d and not re.search(r'(?:projects|locations)/', m.get('flatPath') or m.get('path') or ''):
                                p = dict(p, description=_d.replace(_tick, ''))
                                _pt = (' (Corrected from the Discovery document: the text says `parent`; the method has no `parent`, and its `name` query parameter is marked "Not used." '
                                       'The generic example `projects/example/locations/-` of the text is omitted because the path of this method (`' + (m.get('flatPath') or m.get('path')) + '`) has no project or location; '
                                       'whether this method supports reading across collections is not documented, see Notes.)')
                        # 説明が proto のフィールド名（`next_page` / `next_page_token`）で次ページのトークンを指すものは、REST JSON の名前を補う
                        _rsn = (m.get('response') or {}).get('$ref')
                        # 説明にバッククォートが無い API（ces）と、pageSize の説明で同じ名前を使う API（contactcenterinsights）も対象にする（#1251 の Codex P1）
                        # pageToken は説明がトークンの出どころを書いていない API（ces の deployments.list / operations.list）にも補う（#1251 の Codex P2）
                        if ((pn == 'pageToken' and 'nextPageToken' not in (p.get('description') or '')) or (pn == 'pageSize' and re.search(r'\bnext_page(?:_token)?\b', p.get('description') or ''))) and 'nextPageToken' in ((d.get('schemas') or {}).get(_rsn) or {}).get('properties', {}):
                            _pt = f' In the REST JSON response the field is `nextPageToken` (`{_rsn}`)' + ('; pass its value as `pageToken`.' if pn == 'pageToken' else '.')
                        # pageToken の説明が proto の名前 `page_size` で「ページサイズ以外の引数は前回と同じにする」と書くもの（#1470 r1 の横断点検: apihub / vmmigration / vmwareengine）
                        if pn == 'pageToken' and re.search(r'\bpage_size\b', p.get('description') or '') and 'pageSize' in (m.get('parameters') or {}):
                            _pt += ' `page_size` in the description is the `pageSize` parameter.'
                        if mid.startswith('discoveryengine.') and pn == 'parent' and '.engines.' in mid and '.dataStores.' not in mid and re.search(r'\bdata store\b', p.get('description') or '') and (flat_form(m, 'parent') or '').endswith('/engines/{enginesId}'):
                            _d0 = p.get('description') or ''
                            _d1 = _d0.replace('Full resource name of parent data store.', 'Full resource name of the parent Engine (corrected from the Discovery document, which names a data store; see Notes).').replace('The data store resource name.', 'The Engine resource name (corrected from the Discovery document, which names a data store; see Notes).')
                            if _d1 != _d0: p = dict(p, description=_d1)
                            else: _pt += ' For this method `parent` is an Engine (corrected from the Discovery document, which names a data store; see Notes).'
                        P.append(f'| `{pn}` | {p.get("location", "")} | {tcell(p)} | {'conditional' if (mid, pn) in OPT_PATH_ALT else ('yes' if nested_req(mid, pn) else req_of(p, '.' in pn))} | {(' '.join(PARAM_CORR[(mid, pn)]) if isinstance(PARAM_CORR[(mid, pn)], tuple) else PARAM_CORR[(mid, pn)] + ' (Corrected from the Discovery document; the original description is quoted in Notes.)') if (mid, pn) in PARAM_CORR else _dot_before(cell(with_flat_form(m, pn, outonly_cell(p, opt_path_desc(mid, pn, p, one_line(p.get("description"), 300))), meths, one_line(p.get("description"), 300))), _pt)}{_pt}{enum_of(p)}{_vmark.get(pn, "")} |')
                    # 代表の版に無く、ほかの版だけにある引数（説明と型はその版の定義）
                    for pn, _xv, _xt in _vextra:
                        p = e['mv'][_xv]['parameters'][pn]
                        P.append(f'| `{pn}` | {p.get("location", "")} | {tcell(p)} | {"conditional" if (mid, pn) in OPT_PATH_ALT else ("yes" if nested_req(mid, pn) else req_of(p, "." in pn))} | {cell(one_line(p.get("description"), 300))}{enum_of(p)}{_xt} |')
                blocks.append((gk, '\n'.join(L) + (OPTSEP + '\n'.join(P) if P else '')))
        pages, _rfns = pin_pages('rest', name, blocks, lambda k, x: x.split('`', 2)[1])
        for i, pb in enumerate(pages, 1):
            fn = _rfns[i - 1]
            used = sorted({v for k, _ in pb for mid in groups[k] for v in meths[mid]['v']}, key=vkey, reverse=True)
            src = src_url(name, used[0])
            srcs = ', '.join(src_url(name, v) for v in used)
            res_names = sorted({k for k, _ in pb})
            L = [f'---\n{fm_source([src_url(name, v) for v in used])}\n---\n', f'# {info.get("title", name)} REST API ({name})' + (f' (part {i}/{len(pages)})' if len(pages) > 1 else ''), '',
                 '## Signature / Usage', '', f'Base URL: `{base}`. {BASE_URL_NOTE.get(name, "")}Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: {vers[0]}). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.', '']
            # 例は分割後のこのページに載っているメソッドから選ぶ（同じリソース群でも別パートのメソッドを参照しない）
            onpage = [re.match(r'### `([^`]+)`', t).group(1) for _, t in pb]
            # 非推奨のメソッド（Notes で新規コードでの使用を避けるよう書くもの）は例に使わない
            _live = [mid for mid in onpage if not meths[mid]['m'].get('deprecated')] or onpage
            # 直接呼び出しに使わないメソッド（JavaScript ピクセル専用で API キー認証の userEvents.collect）は例にしない（#1240 の Codex P1）
            _live = [mid for mid in _live if not re.search(r'\.userEvents\.collect$', mid)] or _live
            # 優先版（vers[0]）にあるメソッドを例に使う（停止済みの旧版だけのメソッドを例にしない。#1405 の Codex P0: jobs の v3）
            _live = [mid for mid in _live if vers[0] in (meths[mid].get('mv') or {vers[0]: 1})] or _live
            ex = next(((mid, meths[mid]) for mid in _live if meths[mid]['m']['httpMethod'] == 'GET'), None) or next(((mid, meths[mid]) for mid in _live), None)
            # `### Example request` はページの最後のメソッドの節の直後に置かれるため、最後のメソッドが GET ならその要求行にする（別のリソースの
            # メソッドの例が無関係なメソッドの直下に置かれ、そのメソッドの例に読めた。2026-12 の gcp-networking 再生成のレビュー: networksecurity-1）
            # （リソースの `get` に限る。`operations.list` 等の一覧はそのまま先頭の GET にする）
            if onpage and onpage[-1] in _live and onpage[-1].endswith('.get') and meths[onpage[-1]]['m']['httpMethod'] == 'GET':
                ex = (onpage[-1], meths[onpage[-1]])
            opts = []
            for _, t in pb:
                sg, _sep, op = t.partition(OPTSEP)
                L += [sg, '']
                if op: opts.append((re.match(r'### `([^`]+)`', sg).group(1), op))
            if ex:
                mm = ex[1]['m']; dd = ex[1]['d']
                # 実際のルート（flatPath）があればそれを使い、path 変数は大文字のプレースホルダーに展開する（どの階層までの名前を渡すかを例で示す）
                _xp = mm.get('flatPath') or mm['path']
                u = dd['rootUrl'].rstrip('/') + '/' + (dd.get('servicePath', '') + _xp).lstrip('/') if not _xp.startswith('/') else dd['rootUrl'].rstrip('/') + _xp
                u = re.sub(r'\{\+?([A-Za-z0-9_.]+)\}', lambda x: ex_placeholder(x.group(1)), u)
                rq = [pn for pn, p in (mm.get('parameters') or {}).items() if p.get('location') == 'query' and (nested_req(ex[0], pn) or req_of(p, '.' in pn) == 'yes')]
                # getIamPolicy は条件付きロールバインディングを含むポリシーの取得に options.requestedPolicyVersion=3 が要るため、例に含める
                pv = mm['httpMethod'] == 'GET' and 'options.requestedPolicyVersion' in (mm.get('parameters') or {}) and 'options.requestedPolicyVersion' not in rq
                qs = [f'{pn}={ex_placeholder(pn)}' for pn in rq] + (['options.requestedPolicyVersion=3'] if pv else [])
                _eq = EX_QUERY.get(ex[0])
                if _eq: qs.append(_eq[0])
                if qs: u += '?' + '&'.join(qs)
                # HTTP/1.1 のメッセージとして書く（origin-form のリクエスト行 + Host ヘッダー）
                _hh, _, _hp = re.sub(r'^https?://', '', u).partition('/'); _hp = '/' + _hp
                L += ['### Example request', '', f'Generated from the Discovery entry of `{ex[0]}` (not in the official docs); replace the upper-case placeholders (path variables from the method\'s `flatPath`' + (', and required query parameters' if rq else '') + '; URL-encode query values) and `ACCESS_TOKEN`' + ('. `options.requestedPolicyVersion=3` is set so that a policy with conditional role bindings is returned in full; it can also be set for a policy without conditions' if pv else '') + (f'. {_eq[1]}' if _eq else '') + (f'. {EX_HOST_NOTE[dd["name"]]}' if dd.get('name') in EX_HOST_NOTE and 'LOCATION' in _hp else '') + (f'. {EX_RUN_NOTE[dd["name"]]}' if dd.get('name') in EX_RUN_NOTE else '') + '. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:', '',
                      fence(f'{mm["httpMethod"]} {_hp} HTTP/1.1\nHost: {_hh}\nAuthorization: Bearer ACCESS_TOKEN', 'http'), '']
            if opts:
                L += ['## Options / Props', '']
                for omid, op in opts: L += [f'### `{omid}` parameters', '', op, '']
            L += ['## Notes', '', f'- Generated from the Discovery document(s) {", ".join(used)} of `{name}` (retrieved {DATE}; ' + disc_pin(name, used, revs) + f'). Resources on this page: {", ".join(res_names)}.',
                  '- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.',
                  f'- Message schemas (the request and response types named above) are listed under `references/rest-schemas/{name}/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.'] + dep_notes(onpage, meths) + scope_notes(onpage, meths) + nested_req_notes(onpage, meths) + opt_path_notes(onpage, meths) + outonly_path_notes(onpage, meths) + pathform_notes(onpage, meths, name) + endpoint_notes(info, name, [ver_docs[v] for v in used]) + page_notes('\n'.join(L), name) + [f'- Source: {srcs} (https://developers.google.com/discovery)', '', '## Related', '', '- [README.md](./README.md)']
            _rest_pending.append((os.path.join(OUT, 'rest', name, fn), '\n'.join(L))); rrows.append((f'{info.get("title", name)} ({name})' + (f' part {i}' if len(pages) > 1 else ''),
                api_desc(name, info) if len(pages) == 1 else
                # 分割ページは説明欄に収録範囲を出す（「part 1 / part 2」だけでは目的のメソッドのページが分からない）
                'Resources ' + ', '.join(f'`{r}`' for r in res_names[:6]) + (' …' if len(res_names) > 6 else '') + f'; methods `{onpage[0]}` … `{onpage[-1]}`', fn))
        readme(os.path.join(OUT, 'rest', name), f'{info.get("title", name)} REST API', rrows); rrows = []
        top.append((f'{info.get("title", name)} ({name})', api_desc(name, info), f'{name}/README.md'))
        # schemas
        sb = []; srows = []
        for sn in sorted(schemas):
            v, s = schemas[sn]
            nm = sn.split(' ')[0]
            _ex = iam_examples(s.get('description'))
            _ax = None if _ex else audit_examples(s.get('description'))
            _d0 = esc(one_line(_ex[0] if _ex else _ax[0] if _ax else s.get("description"), 300))
            # Discovery に説明の無い型は説明の行を出さない（空の箇条書きになる）
            L = [f'### `{nm}`' + (f' ({v})' if ' ' in sn else ''), ''] + ([f'- {_d0}'] if _d0 else []) + [f'- Version: {v}' + ver_mark(nm, v) + (' (same fields in ' + ', '.join(x for x in svers.get(sn, [v]) if x != v) + ')' if len(svers.get(sn, [v])) > 1 else '')]  # 他の版と共通の型かどうかを型ごとに示す（#1254 の Codex P2）
            # フィールドの無い型は、定義の省略ではなく空のメッセージだと読めるようにする（#1255 の Codex P2）
            if s.get('type') == 'object' and not s.get('properties') and not s.get('additionalProperties'):
                L.append('- Fields: none in the Discovery document (REST JSON form: `{}`)')
            if _ax:
                L += ['', 'Adapted (not in the official docs): the `Policy` example of the Discovery `AuditConfig` description, with the proto field names `audit_configs`, `audit_log_configs`, `log_type` and `exempted_members` written as the REST JSON names `auditConfigs`, `auditLogConfigs`, `logType` and `exemptedMembers` (see Notes).', '', fence(_ax[1], 'json')]
            if _ex:
                L += ['', 'Adapted (not in the official docs): the JSON example of the Discovery `Policy` description, quoted as a JSON block; only the trailing comma after the `condition.expression` value is removed, so that the block is valid JSON, and the `domain:google.com` member is written as `domain:example.com` (see Notes).', '', fence(_ex[1], 'json')]
                if _ex[2]: L += ['', 'Adapted (not in the official docs): the YAML example of the description, with line breaks and indentation restored from the source proto and the `domain:google.com` member written as `domain:example.com` (see Notes).', '', fence(_ex[2], 'yaml')]
            P = []
            if s.get('properties'):
                P += ['| Field | Type | Description |', '|---|---|---|']
                for pn, p, pp in walk_props(s['properties']):
                    # 版によって定義が異なる型（見出しに `(version)` が付く型）を参照する場合は、同じ版の定義への参照を付ける
                    _r = ref_of(p); _vr = ''
                    if _r and any(k.startswith(_r + ' (') for k in schemas):
                        # 参照元が複数の版で共有されている場合は、版ごとの参照先をすべて示す
                        _keys = []
                        for _v in svers.get(sn, [v]):
                            _k = f'{_r} ({_v})' if f'{_r} ({_v})' in schemas else next((k for k in schemas if k.split(' ')[0] == _r and _v in svers.get(k, [])), _r)
                            if _k not in _keys: _keys.append(_k)
                        _vr = ' \x01' + '\x02'.join(_keys) + '\x01'
                    _npt = ''
                    if pn == 'nextPageToken' and re.search(r'`page_token`|\b\w+Request\.page_token\b', p.get('description') or ''):
                        _rm = page_token_places(name, nm)
                        _q, _b = any(x[0] for x in _rm), any(x[1] for x in _rm)
                        if _b and not _q: _npt = _NPT_SEARCH if name == 'discoveryengine' and nm.endswith('SearchResponse') else _NPT_BODY
                        elif _q and not _b: _npt = _NPT_QUERY
                        elif not _rm: _npt = _NPT_QUERY  # この型を直接返すメソッドが無い型は従来どおり
                    # 説明が応答側の proto 名（"Token that can be sent as `next_page_token`"）で次の要求に渡す名前を書くもの（#1470 r1 の Codex P1: apigee）
                    # 補うのは、この型を応答に持つメソッドに `pageToken` パラメーターがある場合だけ（Discovery で確かめられる範囲）
                    if pn == 'nextPageToken' and not _npt and re.search(r'\bnext_page_token\b', p.get('description') or '') and any(
                            (e['m'].get('response') or {}).get('$ref') == nm and 'pageToken' in (e['m'].get('parameters') or {}) for e in meths.values()):
                        _npt = (' In REST, pass the value as the `pageToken` parameter of the next request to the same method '
                                '(`next_page_token` in the description is the proto name of this response field, not a request parameter).')
                    # 要求の本文のフィールド `pageToken` の説明が proto の名前（`page_token` / `page_size`）で書くもの（#1470 r1 の横断点検: apihub `SearchResourcesRequest`）
                    if pn == 'pageToken' and not _npt and re.search(r'`page_token`', p.get('description') or '') and 'nextPageToken' not in (p.get('description') or ''):
                        _sz = ' and `page_size` is `pageSize`' if re.search(r'\bpage_size\b', p.get('description') or '') and 'pageSize' in pp else ''
                        _npt = (f' In REST JSON, `page_token` in the description is this `pageToken` field{_sz}; set it to the `nextPageToken` of the previous response.'
                                if any((e['m'].get('request') or {}).get('$ref') == nm and 'nextPageToken' in (((e['d'].get('schemas') or {}).get((e['m'].get('response') or {}).get('$ref')) or {}).get('properties') or {})
                                       for e in meths.values()) else '')
                    P.append(f'| `{pn}` | {tcell(p)}{_vr} | {cell(ro_desc(p))}{ro_mark(p)}{_npt}{oneof_mark(pn, oneofs_of(name, nm, svers.get(sn, [v])), p.get("description"))}{dep_mark(p, pp)}{enum_of(p)} |')
            elif s.get('type') == 'array' and (s.get('items') or {}).get('properties'):
                # 配列そのものの型（translate v2 の DetectionsResource）は、要素のフィールドを `[].name` の行で表に出す（#1416 の Codex P2）
                L.append('- Type: array; each element is an object with the fields in the table below (`[]` stands for an element of the array)')
                P += ['| Field | Type | Description |', '|---|---|---|']
                for pn, p, pp in walk_props(s['items']['properties'], '[].'):
                    P.append(f'| `{pn}` | {tcell(p)} | {cell(ro_desc(p))}{ro_mark(p)}{dep_mark(p, pp)}{enum_of(p)} |')
            elif s.get('type') == 'array' and ref_of(s.get('items') or {}):
                L.append(f'- Type: array of `{ref_of(s["items"])}`')
            elif s.get('type') and s['type'] != 'object': L.append(f'- Type: {s["type"]}')
            if s.get('additionalProperties'): L.append(f'- Map values: {tcell(s["additionalProperties"])}')
            sb.append((sn, '\n'.join(L) + (OPTSEP + '\n'.join(P) if P else '')))
        _pages, _sfns = pin_pages('rest-schemas', name, sb, lambda k, x: k)
        _file_of = {sn: _sfns[i] for i, pb in enumerate(_pages) for sn, _ in pb}
        def _vlink(m, fn_here):
            out = []
            for k in m.group(1).split('\x02'):
                kn = k.split(' ')[0]; kvs = ', '.join(svers.get(k, [schemas[k][0]]))
                anchor = re.sub(r'[^a-z0-9_ -]', '', f'{kn} ({schemas[k][0]})'.lower() if ' ' in k else kn.lower()).replace(' ', '-')
                href = ('' if _file_of[k] == fn_here else './' + _file_of[k]) + '#' + anchor
                out.append(f'[`{kn}` ({kvs})]({href})')
            return ('(definition for this version: ' if len(out) == 1 else '(definitions by version: ') + ', '.join(out) + ')'
        for i, pb in enumerate(_pages, 1):
            n = len(_pages)
            fn = _sfns[i - 1]
            # 型の見出しの版（優先版）に加え、「same fields in ...」に挙げる版（svers）も生成元に含める。分割したページでは、そのページに
            # 見出しの無い版が本文の注記と型の定義リンクにだけ現れ、生成元の説明・固定リンク・source から落ちていた（#1362 の Codex P1: metastore の v1alpha）
            used = sorted({v for sn, _ in pb for v in [schemas[sn][0]] + list(svers.get(sn, []))}, key=vkey, reverse=True)
            src = src_url(name, used[0])
            srcs = ', '.join(src_url(name, v) for v in used)
            L = [f'---\n{fm_source([src_url(name, v) for v in used])}\n---\n', f'# {info.get("title", name)} message schemas ({name})' + (f' (part {i}/{n})' if n > 1 else ''), '', '## Signature / Usage', '',
                 SCHEMA_INTRO.get(name, f'Message types referenced by the methods listed under `references/rest/{name}/`.'), '']
            opts = []
            for _, t in pb:
                sg, _sep, op = t.partition(OPTSEP)
                L += [sg, '']
                if op: opts.append((sg.split('\n', 1)[0][4:], op))
            sk = next((sn for sn, _ in pb if schemas[sn][1].get('properties')), None)
            # その型の節に公式の例（Discovery の説明の例を引いた fence）が既にあれば生成例を足さない（AGENTS.md の gcp の例外は公式例の無い型に限る。
            # 2026-12 の gcp-networking 再生成のレビューの P0: networkservices-2 の Policy）
            if sk and '```' in dict(pb)[sk].partition(OPTSEP)[0]:
                sk = None
            if sk:
                shape = {pn: type_of(p) for pn, p in schemas[sk][1]['properties'].items()}
                _og0 = oneofs_of(name, sk.split(' ')[0], svers.get(sk, [schemas[sk][0]]))
                L += ['### Shape of `' + sk.split(' ')[0] + '`' + (f' ({schemas[sk][0]})' if ' ' in sk else ''), '', 'Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is)' + ('; it lists every field, including mutually exclusive ones (proto `oneof`; set at most one of each set, see the table)' if _og0 else '') + ':', '', fence(json.dumps(shape, indent=2), 'json'), '']
                # 型名の図に加え、型表に適合する最小の値の例（JSON として有効。値は空・0・false 等で、送信するリクエストの例ではない）
                _ov = EX_OVERRIDE.get(sk.split(' ')[0])
                # Binding の値は型由来の空の値のまま出し、`role` と `members` を埋める旨は Notes（binding_note）に書く
                # 非推奨のフィールドは値の例から除く（表と Shape には残す）
                _og = oneofs_of(name, sk.split(' ')[0], svers.get(sk, [schemas[sk][0]]))
                _ooff = [x for g in _og for x in [y for y in g['fields'] if not is_dep(schemas[sk][1]['properties'].get(y, {}))][1:]]
                inst = _ov[0] if _ov else {pn: ex_req_ph(pn, p, ex_value(p)) for pn, p in schemas[sk][1]['properties'].items() if not is_dep(p) and pn not in _ooff}
                _depo = [pn for pn, p in schemas[sk][1]['properties'].items() if is_dep(p)]
                L += ['### Example `' + sk.split(' ')[0] + '` value' + (f' ({schemas[sk][0]})' if ' ' in sk else ''), '',
                      ((_ov[1] + ' The value matches the table; it is not a request to send as is.' if _ov[1].startswith('Adapted') else 'Adapted (not in the official docs): a JSON value that matches the table, written from the example in the Discovery description (not a request to send as is). ' + _ov[1]) if _ov else
                       'Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. '
                       'int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).'
                       + (' Deprecated fields are left out (' + ', '.join(f'`{x}`' for x in _depo) + '; see the table and Notes).' if _depo else '')
                       + (' Of each set of mutually exclusive fields (proto `oneof`), only the first is shown (' + ', '.join(f'`{x}`' for x in _ooff) + ' are left out; see the table and Notes).' if _ooff and not _ov else '')
                       + (' A string field whose description lists its valid values takes the first value listed.' if not _ov and any(ex_vv(p) for pn, p in schemas[sk][1]['properties'].items() if pn in inst) else '')
                       + (' A required string field (`Required.` in its description) takes a placeholder in capitals named after the field, for example `' + next(v for k, v in inst.items() if isinstance(v, str) and _PH_RE.fullmatch(v) and v == ex_req_ph(k, schemas[sk][1]['properties'][k], '')) + '`; replace it with your value.' if not _ov and any(isinstance(v, str) and _PH_RE.fullmatch(v) and v == ex_req_ph(k, schemas[sk][1]['properties'][k], '') for k, v in inst.items()) else '')
                       + ''.join(ex_enum_why(pn, p) for pn, p in schemas[sk][1]['properties'].items() if not _ov and pn in inst)), '',
                      fence(json.dumps(inst, indent=2), 'json'), '']
            if opts:
                L += ['## Options / Props', '']
                for oh, op in opts: L += [f'### {oh} fields', '', op, '']
            _ro = ro_note('\n'.join(L), info.get('title', name))
            _at = len(L)
            L += ['## Notes', '', f'- Generated from the Discovery document(s) {", ".join(used)} of `{name}` (retrieved {DATE}; ' + disc_pin(name, used, revs) + '); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version\'s heading has no suffix, the other versions\' headings have the suffix `(version)`), and each type\'s `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.'] + (['- Fields of an inline object (a field whose Discovery definition has its own `properties`) are listed as `parent.child` rows below the parent row; `[]` marks the elements of an array, for example `access[].role`.'] if any(inline_props(p)[0] for sn, _ in pb for p in (schemas[sn][1].get('properties') or {}).values()) else []) + page_notes('\n'.join(L), name) + ([BINDING_NOTE] if '### Example `Binding` value' in '\n'.join(L) else []) + ([BYTE_NOTE] if 'string (byte)' in '\n'.join(L) else []) + dep_schema_notes([(sn.split(' ')[0], schemas[sn][1].get('properties') or {}, ', '.join(svers.get(sn, [schemas[sn][0]])) if len(used) > 1 else '', schemas[sn][1].get('description') or '') for sn, _ in pb], {x.split(' ')[0] for x in schemas}) + oneof_notes(name, [(sn.split(' ')[0], svers.get(sn, [schemas[sn][0]])) for sn, _ in pb]) + [f'- Source: {srcs} (https://developers.google.com/discovery)', '', '## Related', '', '- [README.md](./README.md)']
            L[_at + 3:_at + 3] = _ro
            L = [x.replace(RO_MARK, '') for x in L]
            _txt = re.sub('\x01([^\x01]+)\x01', lambda m: _vlink(m, fn), '\n'.join(L))
            _txt = re.sub('\x03([^\x03]+)\x03', lambda m: f'[`{m.group(1)}`](' + ('' if _file_of[m.group(1)] == fn else './' + _file_of[m.group(1)]) + '#' + m.group(1).lower() + ')', _txt)
            w(os.path.join(OUT, 'rest-schemas', name, fn), _txt)
            srows.append((f'{info.get("title", name)} ({name})' + (f' part {i}' if n > 1 else ''),
                schema_count([k for k, _ in pb]) + ((f', `{pb[0][0].split(" ")[0]}`' if len(pb) == 1 else f', `{pb[0][0].split(" ")[0]}` … `{pb[-1][0].split(" ")[0]}`') if n > 1 else ''), fn))
        # REST ページの版別の型（\x04型\x05版\x04）を、その版の定義（rest-schemas の見出し）へのリンクにする
        # GitHub の見出しアンカーは `_` を残す（videointelligence の型名 `..._AnnotateVideoRequest` 等。最終 PR のリンク検査）
        def _rlink(mm):
            r, vv = mm.group(1), mm.group(2)
            k = next((k for k in schemas if k.split(' ')[0] == r and vv in svers.get(k, [schemas[k][0]])), None)
            if k is None: return f'`{r}` ({vv})'
            anchor = re.sub(r'[^a-z0-9_ -]', '', f'{r} ({schemas[k][0]})'.lower() if ' ' in k else r.lower()).replace(' ', '-')
            return f'[`{r}` ({vv})](../../rest-schemas/{name}/{_file_of[k]}#{anchor})'
        def _slink(mm):
            r = mm.group(1); k = r if r in schemas else next((k for k in schemas if k.split(' ')[0] == r), None)
            return f'[`{r}`](../../rest-schemas/{name}/{_file_of[k]}#{r.lower()})' if k == r else f'`{r}`'
        # 同じ定義（rest-schemas の同じ見出し）を指す版別の型は 1 つのリンクにまとめ、版を並べる（#1405 の Codex P0: 別定義に見える）
        def _mkey(r, vv): return next((k for k in schemas if k.split(' ')[0] == r and vv in svers.get(k, [schemas[k][0]])), None)
        def _merge(mm):
            items = re.findall('\x04([^\x04\x05]+)\x05([^\x04]+)\x04', mm.group(0)); out = []
            for r, vv in items:
                k = _mkey(r, vv)
                if out and k is not None and out[-1][0] == r and out[-1][2] == k: out[-1][1].append(vv)
                else: out.append((r, [vv], k))
            return ', '.join(f'\x04{r}\x05{", ".join(vs)}\x04' for r, vs, _k in out)
        def _rlink_m(mm):
            r, vs = mm.group(1), mm.group(2).split(', ')
            if len(vs) == 1: return _rlink(mm)
            k = _mkey(r, vs[0])
            if k is None: return f'`{r}` ({", ".join(vs)})'
            anchor = re.sub(r'[^a-z0-9_ -]', '', f'{r} ({schemas[k][0]})'.lower() if ' ' in k else r.lower()).replace(' ', '-')
            return f'[`{r}` ({", ".join(vs)})](../../rest-schemas/{name}/{_file_of[k]}#{anchor})'
        # 同じ長い説明が list 系の全メソッドの表に繰り返される API は、本文を 1 回だけ置いて行から指す（2026-12-24。版が変わったときの差分と重複を抑える）
        if name in SHARED_PARAM_APIS:
            _rest_pending = share_params(_rest_pending)
        for _rp, _rt in _rest_pending:
            _rt = re.sub('\x04[^\x04\x05]+\x05[^\x04]+\x04(?:, \x04[^\x04\x05]+\x05[^\x04]+\x04)+', _merge, _rt)
            w(_rp, re.sub('\x06([^\x06]+)\x06', _slink, re.sub('\x04([^\x04\x05]+)\x05([^\x04]+)\x04', _rlink_m, _rt)))
        if srows:
            readme(os.path.join(OUT, 'rest-schemas', name), f'{info.get("title", name)} message schemas', srows)
            top_s.append((f'{info.get("title", name)} ({name})', schema_count(list(schemas), total=True), f'{name}/README.md'))
    miss = [old[:60] for i, (api, old, _n, _t) in enumerate(SRC_FIX) if api in apis and i not in SRC_HIT]
    if miss: raise SystemExit(f'SRC_FIX: not found: {miss}')
    pmiss = [k for k in PROP_CORR if k[0] in apis and k not in PROP_HIT]
    if pmiss: raise SystemExit(f'PROP_CORR: not found: {pmiss}')
    if top: readme(os.path.join(OUT, 'rest'), 'REST API methods (Discovery)', top)
    if top_s: readme(os.path.join(OUT, 'rest-schemas'), 'REST message schemas (Discovery)', top_s)

# ---------------------------------------------------------------- IAM
GRANT = {  # Lowest-level resource → (付与コマンド, ID プレースホルダー)
    'Project': ('gcloud projects add-iam-policy-binding', 'PROJECT_ID'),
    # project に付与すると全サービスアカウントへ権限が及ぶため、対象アカウントに限定して付与する
    'Service Account': ('gcloud iam service-accounts add-iam-policy-binding', 'SERVICE_ACCOUNT_EMAIL'),
    'Folder': ('gcloud resource-manager folders add-iam-policy-binding', 'FOLDER_ID'),
    'Organization': ('gcloud organizations add-iam-policy-binding', 'ORGANIZATION_ID'),
    'Workforce pool': ('gcloud organizations add-iam-policy-binding', 'ORGANIZATION_ID'),
    'Billing Account': ('gcloud billing accounts add-iam-policy-binding', 'BILLING_ACCOUNT_ID'),
    # バケット・managed folder・Cloud Run サービス単位で付与できるロールを project に付与すると、全リソースへ権限が広がる
    'Bucket': ('gcloud storage buckets add-iam-policy-binding', 'gs://BUCKET_NAME'),
    'Managed folder': ('gcloud storage managed-folders add-iam-policy-binding', 'gs://BUCKET_NAME/MANAGED_FOLDER_NAME/'),
    'Cloud Run service': ('gcloud run services add-iam-policy-binding', 'SERVICE_NAME --region=REGION'),
}

# サービス固有のリソースが最下位のロール（Table / Instance 等）は、そのリソースに付与する例にする（project への付与は意図以上に広い）
GRANT_SVC = {
    ('bigtable', 'Table'): ('gcloud bigtable instances tables add-iam-policy-binding', 'TABLE_ID --instance=INSTANCE_ID'),
    ('spanner', 'Instance'): ('gcloud spanner instances add-iam-policy-binding', 'INSTANCE_ID'),
}


# サービス単位で IAM ページの Notes に足す行（製品ごとの非推奨など、ロール一覧の原文に無い事情）
IAM_NOTES = {
    'datacatalog': ['- Deprecated (partly): ' + DC_DEP + '. The Policy Tag Manager roles (for example `roles/datacatalog.categoryAdmin` and `roles/datacatalog.categoryFineGrainedReader`) are still used by BigQuery column-level access control.'],
    'anthospolicycontroller': ['- Deprecated product: "Policy Controller is deprecated as of November 12, 2026, and reaches end of support on December 31, 2027. '
                               'In version 1.39 and later, Google Kubernetes Engine (GKE) clusters don\'t support Policy Controller." Migrate admission policies to '
                               'Kubernetes ValidatingAdmissionPolicies or self-managed OPA Gatekeeper (see `config-sync-policy/policy-controller-deprecation.md`; '
                               'https://docs.cloud.google.com/kubernetes-engine/docs/deprecations/policy-controller, retrieved 2026-11-16).'],
    'clouddebugger': ['- Shut down product: "Cloud Debugger was deprecated on May 16, 2022 and the service was shut down on May 31, 2023." '
                      'The roles on this page are kept only for auditing existing IAM policies that still grant them; use the open source Snapshot Debugger instead '
                      '(see `observability-overview/deprecations.md`; https://docs.cloud.google.com/stackdriver/docs/deprecations/debugger-deprecation, retrieved 2026-11-18).'],
    'deploymentmanager': ['- Deprecated product: ' + DM_DEP + '. The roles on this page apply only to existing Deployment Manager resources.'],
    'ml': ['- Shut down product: ' + ML_DEP + ' The roles on this page are kept only for auditing existing IAM policies that still grant them; for the '
           'current service, see the Agent Platform (`aiplatform`) roles in [aiplatform-1.md](./aiplatform-1.md) to [aiplatform-6.md](./aiplatform-6.md).'],
    'pubsublite': ['- Deprecated product: '+'the Pub/Sub Lite documentation says "Pub/Sub Lite is deprecated. Effective January 31, 2027, Pub/Sub Lite will be turned down.", "Pub/Sub Lite is no longer available for new customers after September 24, 2024." and that projects that did not use Pub/Sub Lite between April 15, 2025 and July 15, 2025 cannot access it starting on July 15, 2025; it recommends migrating to Google Cloud Managed Service for Apache Kafka (https://docs.cloud.google.com/pubsub/lite/docs/migrate-pubsub-lite-to-managed-service-for-apache-kafka) or Pub/Sub (https://docs.cloud.google.com/pubsub/lite/docs/migrate-pubsub-lite-to-pubsub) (https://docs.cloud.google.com/pubsub/lite/docs, retrieved 2026-11-18). The roles on this page apply only to existing Pub/Sub Lite resources.'],
    'source': ['- Deprecated product (End of Sale): ' + 'the Cloud Source Repositories documentation says "Effective June 17, 2024, Cloud Source Repositories isn\'t available to new customers. If your organization hasn\'t previously used Cloud Source Repositories, you can\'t enable the API or use Cloud Source Repositories." and "Cloud Source Repositories is End of Sale. In preparation for the deprecation of this service, this page outlines migration options for multiple use cases. A shutdown date will be communicated at least one year before the shutdown occurs to provide time for you to successfully migrate to an alternative product." (https://docs.cloud.google.com/source-repositories/docs/enable-disable-cloud-source-repositories, https://docs.cloud.google.com/source-repositories/docs/migration-guides, retrieved 2026-11-19). Migration to Secure Source Manager is covered in the `secure-source-manager` category.'],
    'containerregistry': ['- Shut down product: ' + '"Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." The roles on this page are kept only for auditing existing IAM policies that still grant them; use Artifact Registry instead (see the `artifact-registry-docker-gcr-transition` category; https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr, retrieved 2026-11-19).'],
    'dspm': ['- Deprecated product: "Data Security Posture Management will be shut down on February 1, 2027. DSPM is no longer available to new organizations. '
             'Existing users retain full access until shutdown." The roles on this page apply only to organizations that already use DSPM '
             '(see `ai-protection-ciem-dspm-risk-manager/dspm-data-security.md`; https://docs.cloud.google.com/security-command-center/docs/dspm-data-security, retrieved 2026-11-18).'],
}
# notebooks のロールは Workbench instances（v2、継続）にも使われる。終了告知は managed / user-managed notebooks に限る（gcp-agent-platform-ml）
IAM_NOTES['notebooks'] = ['- ' + _NB_HEAD + '. The `notebooks` roles on this page also serve Workbench instances (Notebooks API v2), which continue; the notice '
                          'covers only managed notebooks and user-managed notebooks.']

# Translation Hub は製品全体の非推奨（lifecycle.json の translationhub。原文は未来形のまま）。IAM ページにだけ出す（REST・gcloud は無い）
_TH_Q = ('Starting on June 30, 2025, Translation Hub is officially deprecated and will no longer be supported. You can continue using Translation Hub '
         'until September 20, 2026, when it will be shut down.')
_TH_Q2 = 'For continued service, you should migrate to'
_TH = _life_q('translationhub', _TH_Q, _TH_Q2)
IAM_NOTES['translationhub'] = ['- Deprecated product: the Translation Hub deprecations page says "' + _TH_Q + '" (' + _life_src(_TH) + '; the page still '
                               'uses the future tense after that date, and no later statement was found). The Cloud Translation copy of that notice '
                               '(https://docs.cloud.google.com/translate/docs/deprecations/translation-hub) says "For continued service, you should migrate to '
                               'Cloud Translation"; see the `cloudtranslate` roles in [cloudtranslate.md](./cloudtranslate.md).']

# Open Service Broker for Google Cloud は製品 docs が無く、SAP on Google Cloud の SAP BTP 向けガイドが非推奨と後継を書く（lifecycle.json の servicebroker、
# apimig で unconfirmed から訂正。終了日は書かれていない）。IAM ページにだけ出す（REST・gcloud は無い。translationhub と同じ型）
_SB_Q = ('The Cloud Service Broker (`cloud-service-broker`) replaced the Open Service Broker for Google Cloud (`gcp-service-broker`) as the service '
         'broker for Cloud Foundry.')
_SB_Q2 = '**DEPRECATED:** This solution is deprecated.'
_SB = _life_q('servicebroker', _SB_Q, _SB_Q2.replace('**', ''))
IAM_NOTES['servicebroker'] = ['- Deprecated product: no product documentation page for Open Service Broker for Google Cloud was found; the SAP on Google Cloud guide '
                              'for using it from Cloud Foundry on SAP BTP is marked "DEPRECATED: This solution is deprecated." and says "' + _SB_Q + '" ('
                              + _life_src(_SB) + '; no shutdown date is given). The successor Cloud Service Broker is documented with Kf '
                              '(https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/deploying-cloud-sb).']

# ---- apimig（gcp-api-management / gcp-apigee / gcp-hybrid-migration の REST・スキーマ、2026-11-30）----
# vmmigration: Discovery が proto の `[a-z][0-9]` を落とした箇所（googleapis commit 97f6460 の proto で確認）
SRC_FIX += [
    ('vmmigration', 'valid characters are /a-z-/. It must start', 'valid characters are /[a-z][0-9]-/ (restored from the source proto; see Notes). It must start',
     'Corrected from the source proto: the `imageImportId` description of `vmmigration.projects.locations.imageImports.create` and the `utilizationReportId` '
     'description of `vmmigration.projects.locations.sources.utilizationReports.create` read "valid characters are `/a-z-/`." in the Discovery document; the '
     'proto comments read "valid characters are `/[a-z][0-9]-/`." (`google/cloud/vmmigration/v1/vmmigration.proto`, ' + _GA97
     + 'google/cloud/vmmigration/v1/vmmigration.proto, commit `97f6460`, retrieved 2026-11-30; the v1alpha1 proto was not checked)'),
]
# #1457 r1（Codex P0 ×2）: ApiProduct のアクセスレベル（internal）は API 呼び出しを遮断しない。product の quota は Quota ポリシーなしでは強制されない。
# 根拠は Apigee の what-api-product / enforce-monetization-limits の twin（2026-11-30 取得）。説明は verbatim のまま Notes に書く（gcloud 側は add_runnable.py の PAGE_NOTES）
_APIGEE_WAP = 'https://docs.cloud.google.com/apigee/docs/api-platform/publish/what-api-product'
_APIGEE_EML = 'https://docs.cloud.google.com/apigee/docs/api-platform/monetization/enforce-monetization-limits'
REST_ERRATA += [
    ('apigee', 'Use this property to specify the access level of the API product as either `public`, `private`, or `internal`.',
     'Caution (the Discovery text above is verbatim): the access level in the `attributes` of `GoogleCloudApigeeV1ApiProduct` (`public`, '
     '`private` or `internal`) does not block API calls. The API product documentation (' + _APIGEE_WAP + ', retrieved 2026-11-30) says '
     '"There is no functional difference between `Private` and `Internal only` access levels." and "API key enforcement doesn\'t happen '
     'automatically." ... "If you do not include a credential enforcement policy in your API Proxy, any caller can invoke your APIs." Restrict '
     'callers with a VerifyAPIKey policy or the `VerifyAccessToken` operation of the OAuthV2 policy in the API proxies of the product; see '
     '[what-api-product.md](../../apigee-publish-products-portal/what-api-product.md)'),
    ('apigee', re.compile(r'Number of request messages permitted per app by this API product|Quota parameters to be enforced for the|'
                          r'An API product is a collection of API resources combined with quota settings'),
     'Caution (the Discovery text above is verbatim): a quota on an API product (`quota`, `quotaInterval` and `quotaTimeUnit` of '
     '`GoogleCloudApigeeV1ApiProduct`, and the `quota` of the operation configs) only stores the limit; it is not enforced by itself. The API '
     'product documentation (' + _APIGEE_WAP + ', retrieved 2026-11-30) says "Setting quota limits on an API product does not automatically '
     'enforce quotas. It\'s simply a default limit that can be referenced in quota policies.", and ' + _APIGEE_EML + ' (retrieved 2026-11-30) '
     'says "You must also add Quota policies to the API proxies that are referenced by the API product to ensure the quota value defined at the '
     'API product-level is enforced." Add a Quota policy with the `<UseQuotaConfigInAPIProduct>` element to those API proxies; see '
     '[what-api-product.md](../../apigee-publish-products-portal/what-api-product.md) and '
     '[quota-policy.md](../../apigee-policies-quota-spike-arrest/quota-policy.md)'),
]
# Apigee API（apigee.v1）は googleapis に proto が無い（`google/cloud/apigee` は commit 97f6460 に無い。2026-11-30 確認）。説明は verbatim のまま Notes で訂正・注意する
_APIGEE_NOPROTO = 'there is no Apigee API (`apigee.googleapis.com`) proto in googleapis (no `google/cloud/apigee` at commit `97f6460`, checked 2026-11-30)'
REST_ERRATA += [
    # 文字列トリガーだと pathform_notes が externalApis.patch の自動訂正を出さなくなる（REST ページは説明を短縮済みでこの訂正が当たらない）ため正規表現にする
    # #1453 r1（Codex P0）: GatewayPluginConfig.pluginInstance の書式の説明は `pluginInstances/{plugin_instance}` だが、パスパターンと proto は `instances/{instance}`
    ('apihub', 'plugins/{plugin}/pluginInstances/{plugin_instance}',
     'Corrected from the official docs (the Discovery text above is verbatim): `GatewayPluginConfig.pluginInstance` gives the format '
     '`projects/{project}/locations/{location}/plugins/{plugin}/pluginInstances/{plugin_instance}` (`pluginInstances`), but plugin instances are named '
     '`projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}`: the Discovery path pattern of the plugin instance methods '
     '(`apihub.projects.locations.plugins.instances.get` and the others) is `^projects/[^/]+/locations/[^/]+/plugins/[^/]+/instances/[^/]+$`, the resource '
     'pattern of `PluginInstance` in google/cloud/apihub/v1/plugin_service.proto at googleapis commit `97f6460` is '
     '`projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}`, and the proto comment of `GatewayPluginConfig.plugin_instance` in '
     'google/cloud/apihub/v1/addon_service.proto at googleapis commit `0b7370eb7343b2d55212f420624b832955c09594` (retrieved 2026-11-30) gives the same '
     '`.../plugins/{plugin}/instances/{instance}` format'),
    ('apihub', re.compile(re.escape('externalApi/{externalApi}')),
     'Corrected from the official docs (the Discovery text above is verbatim): `ExternalApi.name` and the `name` parameter of '
     '`apihub.projects.locations.externalApis.patch` give the format `projects/{project}/locations/{location}/externalApi/{externalApi}` (singular '
     '`externalApi`; the proto comment of `ExternalApi.name` in google/cloud/apihub/v1/common_fields.proto at googleapis commit `97f6460` has the same text); '
     'the Discovery path pattern is `^projects/[^/]+/locations/[^/]+/externalApis/[^/]+$` and the proto resource pattern is '
     '`projects/{project}/locations/{location}/externalApis/{external_api}` (plural `externalApis`)'),
    ('apigee', 'security_actions_config',
     'Corrected from the Discovery document (the text above is verbatim): `SecurityActionsConfig.name` and the `name` parameters of '
     '`apigee.organizations.environments.getSecurityActionsConfig` / `updateSecurityActionsConfig` give `organizations/{org}/environments/{env}/security_actions_config` '
     '(snake case), but the Discovery path pattern of both methods is `^organizations/[^/]+/environments/[^/]+/securityActionsConfig$` (`securityActionsConfig`); '
     + _APIGEE_NOPROTO),
    ('apigee', 'environment/{env}/traceConfig',
     'Corrected from the Discovery document (the text above is verbatim): `RuntimeTraceConfig.name` and `RuntimeTraceConfigOverride.name` give '
     '`organizations/{org}/environment/{env}/traceConfig` and `organizations/{org}/environment/{env}/traceConfig/overrides/{override}` (singular `environment`), '
     'while the trace config routes of the same document have the path patterns `^organizations/[^/]+/environments/[^/]+/traceConfig$` '
     '(`apigee.organizations.environments.getTraceConfig`) and `^organizations/[^/]+/environments/[^/]+/traceConfig/overrides/[^/]+$` '
     '(`apigee.organizations.environments.traceConfig.overrides.get`; plural `environments`); ' + _APIGEE_NOPROTO),
    ('apigee', 'environment/{env}/deploymentGroups/{group}',
     'Source inconsistency (the Discovery text above is verbatim): `RoutingRule.deploymentGroup` gives `organizations/{org}/environment/{env}/deploymentGroups/{group}` '
     '(singular `environment`), while `DeploymentGroupConfig.name` in the same document gives `organizations/{org}/environments/{env}/deploymentGroups/{group}` '
     '(plural `environments`); ' + _APIGEE_NOPROTO),
    ('apigee', 'subscription "projects/foo/subscription/bar"',
     'Corrected from the Discovery document (the text above is verbatim): `Subscription.name` ("Full name of the Pub/Sub subcription") gives '
     '`subscription "projects/foo/subscription/bar"` (singular `subscription`); Pub/Sub subscription names have the form `projects/{project}/subscriptions/{sub}` '
     '(the `subscription` parameter of `pubsub.projects.subscriptions.get` in the pinned `pubsub.v1` Discovery document, path pattern '
     '`^projects/[^/]+/subscriptions/[^/]+$`)'),
    ('apigee', 'Should be of the form organizations//environments/.',
     'Caution (the Discovery text above is verbatim): the `orgenv` description of `apigee.organizations.environments.securityStats.queryTabularStats` and '
     '`queryTimeSeriesStats` reads "Should be of the form organizations//environments/." with the placeholders dropped; the Discovery path pattern of `orgenv` is '
     '`^organizations/[^/]+/environments/[^/]+$`, so the value has the form `organizations/{organization}/environments/{environment}`; ' + _APIGEE_NOPROTO
     + ', so the dropped text is not known'),
    ('apigee', 'PCRE regular expression: \\p{Ll}\\p{Lo}{0,62}',
     'Caution (the Discovery text above is verbatim): Discovery dropped bracket expressions from the label key regular expression of `ArchiveDeployment.labels` '
     '(shown as `\\p{Ll}\\p{Lo}{0,62}`; the label value expression in the same sentence keeps its brackets, `[\\p{Ll}\\p{Lo}\\p{N}_-]{0,63}`); as written it matches '
     'one lowercase letter followed by 0 to 62 letters of the Unicode category `Lo` (letters without case), so it does not match keys such as `env-1`; ' + _APIGEE_NOPROTO + ', so the original is not '
     'known; do not use the expression as written to validate keys'),
    ('apigee', 'This value should be 4-63 characters, and valid characters are /a-z-/.',
     'Caution (the Discovery text above is verbatim): the `securityMonitoringConditionId` description of '
     '`apigee.organizations.securityMonitoringConditions.create` reads "valid characters are `/a-z-/`."; as a regular expression `a-z-` is literal text, not a character '
     'class (the same sentence in the `vmmigration` Discovery document lost the brackets of `/[a-z][0-9]-/`, see that API\'s pages); ' + _APIGEE_NOPROTO
     + ', so the original is not known; do not use the expression as written to validate IDs'),
]
# apihub: ID の文字種の `[a-z][A-Z]` を Discovery が落とした（`[a-z][A-Z]` が参照リンクとして解釈され、ラベルの a-z だけが残った形）。
# googleapis commit 97f6460 の proto（provisioning_service / apihub_service / curate_service / plugin_service）の 12 件はすべて `[a-z][A-Z][0-9]-_` で、
# Discovery の 12 メソッドのパラメータはすべて `a-z[0-9]-_`。AllowedValue.id は proto と Discovery で長さ・文字種が食い違い（版差）、復元できないため下の REST_ERRATA で注意だけ出す
_APIHUB_IDC = ('Corrected from the source proto: the ID parameters of the `create` methods of API hub (`apiHubInstanceId`, `apiId`, `versionId`, `apiOperationId`, '
               '`specId`, `attributeId`, `curationId`, `dependencyId`, `deploymentId`, `externalApiId`, `pluginId`, `pluginInstanceId`) read "valid characters are '
               '`/a-z[0-9]-_/`" (`dependencyId`: "`a-z[0-9]-_`") in the Discovery document, which reads as lowercase letters only; the proto comments of these fields read '
               '"valid characters are `/[a-z][A-Z][0-9]-_/`" (`dependency_id`: "`[a-z][A-Z][0-9]-_`"), so uppercase letters are in the documented set (`google/cloud/apihub/v1/'
               'provisioning_service.proto`, `apihub_service.proto`, `curate_service.proto` and `plugin_service.proto`, ' + _GA97 + 'google/cloud/apihub/v1/, commit `97f6460`, '
               'retrieved 2026-11-30). The service behavior was not checked')
_APIHUB_R = ' (restored from the source proto; see Notes)'
SRC_FIX += [
    ('apihub', 'valid characters are `/a-z[0-9]-_/`', 'valid characters are `/[a-z][A-Z][0-9]-_/`' + _APIHUB_R, _APIHUB_IDC),
    ('apihub', 'valid characters are `a-z[0-9]-_`', 'valid characters are `[a-z][A-Z][0-9]-_`' + _APIHUB_R, _APIHUB_IDC),
    ('apihub', '4-500 characters, and valid characters are /a-z[0-9]-_/', '4-500 characters, and valid characters are /[a-z][A-Z][0-9]-_/' + _APIHUB_R, _APIHUB_IDC),
    ('apihub', '4-63 characters, and valid characters are /a-z[0-9]-_/', '4-63 characters, and valid characters are /[a-z][A-Z][0-9]-_/' + _APIHUB_R, _APIHUB_IDC),
    ('apihub', 'characters and valid characters are /a-z[0-9]-_/', 'characters and valid characters are /[a-z][A-Z][0-9]-_/' + _APIHUB_R, _APIHUB_IDC),
    ('apihub', '1000 characters, and valid characters are /a-z[0-9]-_/', '1000 characters, and valid characters are /[a-z][A-Z][0-9]-_/' + _APIHUB_R, _APIHUB_IDC),
]
REST_ERRATA += [
    ('apihub', 'This value should be 3-500 characters, and valid characters are /a-z',
     'Caution (the Discovery text above is verbatim): the `id` description of `GoogleCloudApihubV1AllowedValue` reads "This value should be 3-500 characters, and valid '
     'characters are `/a-z[0-9]-_/`."; the other ID descriptions of this Discovery document lost the bracket expression `[a-z][A-Z]` in the same way (the REST page of `apihub` '
     'restores them from the proto for the `create` methods), but the proto comment of `AllowedValue.id` at googleapis commit `97f6460` reads "This value should be 4-63 '
     'characters, and valid characters are `/[a-z][0-9]-/`." (`google/cloud/apihub/v1/common_fields.proto`, ' + _GA97 + 'google/cloud/apihub/v1/common_fields.proto), '
     'so the original of the Discovery text is not known; do not use the expression as written to validate IDs'),
    ('apigee', 'structure in your request: `projects/`',
     'Caution (the Discovery text above is verbatim): the `parent` description of `apigee.organizations.create` ends with "the following structure in your request: '
     '`projects/`", with the text after `projects/` dropped; the parameter has no path pattern in the Discovery document, and ' + _APIGEE_NOPROTO
     + ', so the dropped text is not known'),
    ('apigee', 'structure in your request: `organizations/`',
     'Caution (the Discovery text above is verbatim): the `parent` description of `apigee.organizations.spaces.create` ends with "the following structure in your '
     'request: `organizations/`", with the text after `organizations/` dropped, and says "Pass the information as a query parameter" although `parent` is a path '
     'parameter; the Discovery path pattern of `parent` is `^organizations/[^/]+$`, so the value has the form `organizations/{organization}`; ' + _APIGEE_NOPROTO),
]
# apigee: 上流の開発用注記 LINT.IfChange / LINT.ThenChange（contactcenteraiplatform の前例と同じ型）。ThenChange は Google 社内のソースパス（//depot/google3/...）を含む
SRC_FIX += [
    ('apigee', 'Allowed fields are: LINT.IfChange(allowed_update_fields_comment) - observability LINT.ThenChange()', 'Allowed fields are: - observability',
     'Corrected from the Discovery document: the upstream tooling markers `LINT.IfChange(allowed_update_fields_comment)` and `LINT.ThenChange()` are removed from '
     'the `updateMask` description of `apigee.organizations.environments.securityIncidents.patch` and of `GoogleCloudApigeeV1UpdateSecurityIncidentRequest` '
     '(the remaining text, "Allowed fields are: - observability", is verbatim); they are not part of the API contract'),
    ('apigee', 'LINT.IfChange(documented_page_size_limits) If unspecified, at most 10 feedback reports', 'If unspecified, at most 10 feedback reports',
     'Corrected from the Discovery document: the upstream tooling markers `LINT.IfChange(documented_page_size_limits)` and `LINT.ThenChange(...)` are removed '
     'from the `pageSize` description of `apigee.organizations.securityFeedback.list`; the `LINT.ThenChange` marker names a Google-internal source path, which '
     'is not reachable outside Google, and the markers are not part of the API contract'),
    ('apigee', 'coerced to 100. LINT.ThenChange( //depot/google3/edge/sense/boq/service/v1/securityfeedback/securityfeedback_rpc.go:page_size_limits )',
     'coerced to 100.', None),
]
# #1460 r1（Cursor Bugbot）: Discovery の説明が開いたコードスパンを閉じていない（奇数個のバッククォート）。esc() が最後の 1 個をリテラルにするが、
# 原文の意図（コードスパン）と表示が変わるため、SRC_FIX でスパンを閉じ、REST_ERRATA で Notes に原文を言葉で述べる（引用に単独のバッククォートを書くと
# Notes の行自体が奇数個になるため、文字は U+0060 と名前で書く。dlp の customAlphabet と同じ扱い）。5 スキルの Discovery 10 件の全 description を
# 数えて奇数個だったものはこの 7 種と resourcefiles の正規表現 4 件（文字クラスの中のバッククォートで、コードスパンではないため対象外）
SRC_FIX += [
    ('apigee', 'SecurityActions in a different state (including `ENABLED) return an error.',
     'SecurityActions in a different state (including `ENABLED`) return an error.', ''),
    ('apigee', 'API product to move in the following format: `organizations/{org}/apiproducts/{apiproduct}"',
     'API product to move in the following format: `organizations/{org}/apiproducts/{apiproduct}`"', ''),
    ('apigee', 'Name of the environment group to update in the format: `organizations/{org}/envgroups/{envgroup}."',
     'Name of the environment group to update in the format: `organizations/{org}/envgroups/{envgroup}`."', ''),
    ('apigee', "Security incident in the following format: `organizations/{org}/environments/{environment}/securityIncidents/{incident}'.",
     'Security incident in the following format: `organizations/{org}/environments/{environment}/securityIncidents/{incident}`.', ''),
    ('apigee', "Security profile in the following format: `organizations/{org}/securityProfiles/{profile}'.",
     'Security profile in the following format: `organizations/{org}/securityProfiles/{profile}`.', ''),
    ('apigee', '`organizations/{org}/instances/{instances}/natAddresses/{nataddress}``"',
     '`organizations/{org}/instances/{instances}/natAddresses/{nataddress}`"', ''),
    ('apihub', "The LookupApiHubInstance method's response.`", "The LookupApiHubInstance method's response.", ''),
]
_U60 = 'a backtick (U+0060)'
# #1466 r3 の横断点検: runtimeProjectAttachments.get の `name` の説明が API リソースの説明の写し（gcloud 側は add_runnable.py の HELP_TEXT_FIXES で訂正）
REST_ERRATA += [
    ('apihub', re.compile(r'The name of the API resource to retrieve\. Format: `?projects/\{project\}/locations/\{location\}/runtimeProjectAttachments/'),
     'Source inconsistency (the Discovery text above is verbatim): the `name` description of `apihub.projects.locations.runtimeProjectAttachments.get` reads '
     '"The name of the API resource to retrieve.", but the format that follows and the path pattern of the method name a Runtime Project Attachment '
     '(`runtimeProjectAttachments/{runtime_project_attachment}`), not an API; the `name` description of `runtimeProjectAttachments.delete` reads "The name '
     'of the Runtime Project Attachment to delete."'),
]
# #1470 r1 の横断点検: computeEnvironmentScores の要求・応答のページトークンの説明が入れ替わっている（応答の nextPageToken が「前の `ComputeScore` 呼び出しで受け取ったトークン」）
REST_ERRATA += [
    ('apigee', 'A page token, received from a previous `ComputeScore` call. Provide this to retrieve the subsequent page.',
     'Source inconsistency (the Discovery text above is verbatim): the page-token descriptions of `apigee.organizations.securityProfiles.environments.computeEnvironmentScores` '
     'read as swapped. The response field `GoogleCloudApigeeV1ComputeEnvironmentScoresResponse.nextPageToken` says "A page token, received from a previous `ComputeScore` call. '
     'Provide this to retrieve the subsequent page." (the Discovery document has no method named `ComputeScore`; the method is `computeEnvironmentScores`), and the request '
     'field `GoogleCloudApigeeV1ComputeEnvironmentScoresRequest.pageToken` says "A token that can be sent as `page_token` to retrieve the next page. If this field is omitted, '
     'there are no subsequent pages." Per the Discovery structure, `nextPageToken` is returned in the response, and its value goes in the `pageToken` field of the next request body '
     'to the same method (the method has no `pageToken` query parameter); ' + _APIGEE_NOPROTO),
]
REST_ERRATA += [
    ('apigee', 'SecurityActions in a different state (including `ENABLED`) return an error',
     'Corrected from the Discovery document: the description of `apigee.organizations.environments.securityActions.enable` has ' + _U60 + ' before '
     '`ENABLED` in "(including ENABLED) return an error." and none after it, so the code span is not closed; this page closes it after `ENABLED`, as '
     'the description of `apigee.organizations.environments.securityActions.disable` does around `DISABLED` in the same sentence; ' + _APIGEE_NOPROTO),
    ('apigee', 'API product to move in the following format: `organizations/{org}/apiproducts/{apiproduct}`',
     'Corrected from the Discovery document: the `name` description of `apigee.organizations.apiproducts.move` has ' + _U60 + ' before '
     '`organizations/{org}/apiproducts/{apiproduct}` and ends without closing the code span; this page closes it after `{apiproduct}` (the Discovery '
     'path pattern of the parameter is `^organizations/[^/]+/apiproducts/[^/]+$`); ' + _APIGEE_NOPROTO),
    ('apigee', 'Name of the environment group to update in the format: `organizations/{org}/envgroups/{envgroup}`.',
     'Corrected from the Discovery document: the `name` description of `apigee.organizations.envgroups.patch` has ' + _U60 + ' before '
     '`organizations/{org}/envgroups/{envgroup}` and none before the final period, so the code span is not closed; this page closes it after '
     '`{envgroup}` (the Discovery path pattern of the parameter is `^organizations/[^/]+/envgroups/[^/]+$`); ' + _APIGEE_NOPROTO),
    ('apigee', 'Security incident in the following format: `organizations/{org}/environments/{environment}/securityIncidents/{incident}`.',
     'Adapted from the Discovery document: the `name` description of `apigee.organizations.environments.securityIncidents.get` opens the format '
     '`organizations/{org}/environments/{environment}/securityIncidents/{incident}` with ' + _U60 + ' and ends it with an apostrophe (U+0027); this '
     'page ends the code span with a backtick instead (an editorial change to close the span; the Discovery path pattern of the parameter is '
     '`^organizations/[^/]+/environments/[^/]+/securityIncidents/[^/]+$`); ' + _APIGEE_NOPROTO),
    ('apigee', 'Security profile in the following format: `organizations/{org}/securityProfiles/{profile}`.',
     'Adapted from the Discovery document: the `name` description of `apigee.organizations.securityProfiles.get` opens the format '
     '`organizations/{org}/securityProfiles/{profile}` with ' + _U60 + ' and ends it with an apostrophe (U+0027); this page ends the code span with '
     'a backtick instead (an editorial change to close the span; the Discovery path pattern of the parameter is '
     '`^organizations/[^/]+/securityProfiles/[^/]+$`); ' + _APIGEE_NOPROTO),
    # 訂正後の文は natAddresses.get の原文と同じになるため、トリガーは訂正したメソッドの名前にする
    ('apigee', re.compile(r'`apigee\.organizations\.instances\.natAddresses\.(?:activate|delete)`'),
     'Corrected from the Discovery document: the `name` descriptions of `apigee.organizations.instances.natAddresses.activate` and '
     '`apigee.organizations.instances.natAddresses.delete` end with two backticks (U+0060) after '
     '`organizations/{org}/instances/{instances}/natAddresses/{nataddress}`, one more than the one that closes the code span; this page drops the '
     'extra backtick, which gives the text of the `name` description of `apigee.organizations.instances.natAddresses.get`; ' + _APIGEE_NOPROTO),
    ('apihub', "The LookupApiHubInstance method's response.",
     'Corrected from the Discovery document: the description of `GoogleCloudApihubV1LookupApiHubInstanceResponse` ends with ' + _U60 + ' after '
     '"The LookupApiHubInstance method\'s response." that opens no code span; this page drops it (the proto comment of `LookupApiHubInstanceResponse` '
     'in google/cloud/apihub/v1/provisioning_service.proto at googleapis commit `97f6460`, ' + _GA97 + 'google/cloud/apihub/v1/provisioning_service.proto, '
     'retrieved 2026-11-30, ends with the same backtick)'),
]
# #1466 r1（Codex P2）: apigateway の updateMask は「Optional.」で required でもないが、説明の末尾は省略すると失敗すると言う。
# req_of() はこの文から yes にする（このメソッドが例になるときは updateMask も入る）。googleapis の proto は逆のことを書くため、出典の食い違いとして Notes に出す
_AGW_PROTO = _GA97 + 'google/cloud/apigateway/v1/apigateway.proto'
REST_ERRATA += [
    ('apigateway', 'The request fails if `update_mask` is missing or empty.',
     'Source inconsistency: the `updateMask` descriptions of `apigateway.projects.locations.apis.patch`, `apigateway.projects.locations.apis.configs.patch` '
     'and `apigateway.projects.locations.gateways.patch` begin with "Optional." and the Discovery document does not mark the parameter as required, but '
     'they end with "The request fails if `update_mask` is missing or empty."; the Required column shows yes from that sentence. The proto comments of `UpdateApiRequest.update_mask`, `UpdateApiConfigRequest.update_mask` and `UpdateGatewayRequest.update_mask` in '
     'google/cloud/apigateway/v1/apigateway.proto at googleapis commit `97f6460` (' + _AGW_PROTO + ', retrieved 2026-11-30) instead say "If the user does '
     'not provide a mask then all fields will be overwritten."; a request that names the fields to change in `updateMask` is valid under both texts'),
]
# vmwareengine: `PrivateConnection.serviceNetwork` の説明が `type` の列挙値を単数形 NETAPP_CLOUD_VOLUME で書く（#1447 r2 と同じ型。gcloud help の訂正は add_runnable.py）
REST_ERRATA += [
    ('vmwareengine', 'For type = NETAPP_CLOUD_VOLUME, this field represents',
     'Corrected from the Discovery document (the text above is verbatim): the `serviceNetwork` description of `PrivateConnection` says "For type = '
     'NETAPP_CLOUD_VOLUME", but the `type` field of the same schema has no such value; its NetApp value is `NETAPP_CLOUD_VOLUMES` (Values: '
     '`TYPE_UNSPECIFIED`, `PRIVATE_SERVICE_ACCESS`, `NETAPP_CLOUD_VOLUMES`, `DELL_POWERSCALE`, `THIRD_PARTY_SERVICE`)'),
]
# vmwareengine（#1450 r1 の Codex P1 2 件。vmwareengine の全スキーマで「存在しないフィールドの参照」と「Grant / Revoke 等の対の説明の取り違え」を
# 機械的に照合し、当たったのはこの 2 件。proto は googleapis commit 97f6460 で確認）
_VMWE_RES = _GA97 + 'google/cloud/vmwareengine/v1/vmwareengine_resources.proto'
_VMWE_SVC = _GA97 + 'google/cloud/vmwareengine/v1/vmwareengine.proto'
REST_ERRATA += [
    ('vmwareengine', '`ManagementCluster.nodeTypeId`',
     'Source inconsistency (the text above is verbatim): the `managementCluster` description of `PrivateCloud` says "The following fields can\'t be '
     'changed after private cloud creation: `ManagementCluster.clusterId`, `ManagementCluster.nodeTypeId`.", but `ManagementCluster` has no '
     '`nodeTypeId` field in the Discovery document; its fields are `clusterId`, `nodeTypeConfigs`, `placementGroup` and `stretchedClusterConfig`, and '
     'the node type is given as a key of `nodeTypeConfigs` ("the key is canonical identifier of the node type (corresponds to the `NodeType`)"). The '
     'proto comment has the same reference (`google/cloud/vmwareengine/v1/vmwareengine_resources.proto`, ' + _VMWE_RES + ', commit `97f6460`, '
     'retrieved 2026-11-30), so it appears to be left from an earlier field; this page does not state which other fields can be changed after creation'),
    ('vmwareengine', '### `RevokeDnsBindPermissionRequest` fields',
     'Corrected from the Discovery document (the text above is verbatim): the `principal` description of `RevokeDnsBindPermissionRequest` repeats '
     'the text of `GrantDnsBindPermissionRequest.principal`, "The consumer provided user/service account which needs to be granted permission to bind '
     'with the intranet VPC corresponding to the consumer project."; in a revoke request, `principal` is the user or service account whose permission '
     'is revoked. The RPC comment of `RevokeDnsBindPermission` says "Revokes the bind permission from the customer provided principal(user / service '
     'account) on the intranet VPC associated with the consumer project." (`google/cloud/vmwareengine/v1/vmwareengine.proto`, ' + _VMWE_SVC + ', '
     'commit `97f6460`, retrieved 2026-11-30; the request comment there has the same repeated text), and the `--user` / `--service-account` flags of '
     '`gcloud vmware dns-bind-permission revoke` say "whose permission needs to be revoked". The `Principal` fields ("needs to be granted the '
     'permission") describe the shared type, which is also used by grant requests and by `DnsBindPermission.principals`'),
]
# 付与例の付与先を、ロール一覧の "Lowest-level resources" ではなく製品ガイドの記述で決めるサービス（付与先の種類, 理由）
IAM_GRANT_AT = {
    'riskmanager': ('Organization', 'Risk Manager (Cyber Insurance Hub) roles are granted on the enrolled organization, as in '
                    '`ai-protection-ciem-dspm-risk-manager/risk-manager-overview.md`'),
    'assuredworkloads': ('Organization', 'workloads are organization resources (`organizations/ORGANIZATION_ID/locations/LOCATION/workloads/WORKLOAD_ID`), and the Assured Workloads '
                         'guides grant the roles on the parent organization of the Assured Workloads folder, as in `assured-workloads/monitor-folder.md`; a project-level grant '
                         'does not give access to the workload'),
    'axt': ('Organization', 'Access Transparency is enabled and checked for the organization, and `access-approval-transparency-kaj/enable-access-transparency.md` requires '
            '`roles/axt.admin` to be listed for your principal under the organization; the role page also allows narrower grants down to a project'),
    'accesscontextmanager': ('Organization', 'access policies are organization resources, and the Access Context Manager guides describe the administrator as '
                             '"an organization-level Access Context Manager administrator", who can also delegate a scoped policy by granting a role on the access policy itself '
                             'with `gcloud access-context-manager policies add-iam-policy-binding` (`access-context-manager/scoped-policies.md`)'),
    'cloudcontrolspartner': ('Organization', 'every Cloud Controls Partner API resource is under `organizations/ORGANIZATION_ID/locations/LOCATION` '
                             '(cloudcontrolspartner v1 Discovery document), so the roles are granted on the organization'),
}


def _perm_scope(svc, prow, blocks):
    # 逆引き表は公式ページの permissions 節（そのサービスの名前空間の権限のみ）から作る。ロール別一覧には他サービスの権限
    # （roles/discoveryengine.admin の cloudaicompanion.* 等）も含まれるため、表に無い権限を「どのロールにも無い」と誤読させない
    ns = sorted({x[0].split('.')[0] for x in prow})
    if not ns: return ''
    nsl = set(ns)
    other = next(((rid, t) for rid, b in blocks for t in re.findall(r'`([^`]+)`', b.split('- Permissions', 1)[-1])
                  if '.' in t and not t.startswith('roles/') and t.split('.')[0] not in nsl), None)
    txt = (' The permissions table covers only the permissions the official page lists for this service (the '
           + ', '.join(f'`{n}.*`' for n in ns) + (' namespaces' if len(ns) > 1 else ' namespace') + ').')
    if other:
        txt += (f' Roles can also include permissions of other services (for example `{other[1]}` in `{other[0]}`); '
                'those appear only in the per-role Permissions lists, so a permission missing from the table is not evidence that no role grants it.')
    return txt

def gen_iam():
    # jobfunctions（職務別ロール）のページは `## ... roles` の見出しが無く、ロールを 1 件も拾えないため生成しない
    svcs = sorted(s for s, k in P.items() if k == a.skill and s != 'jobfunctions')
    if a.iam: svcs = a.iam.split(',')
    top = []
    for svc in svcs:
        raw = open(f'{DATA}/iam_pages/{svc}.md.txt', encoding='utf-8', errors='replace').read().replace('.md.txt', '')
        title = re.search(r'^## (.+?) roles$', raw, re.M)
        title = title.group(1) if title else svc
        sec = re.split(r'(?m)^## ', raw)
        roles_sec = next((s for s in sec if re.match(r'.+? roles\n', s)), '')
        perm_sec = next((s for s in sec if re.match(r'.+? permissions\n', s)), '')
        blocks = []
        for row in roles_sec.split('\n'):
            m = re.match(r'\| #### (.+?)\s*\(`(roles/[^`]+)`\)\s*(.*?)\s*\|\s*(.*?)\s*\|$', row)
            if not m: continue
            nm, rid, desc, perms = m.groups()
            stage = re.search(r'\^(\w+)\^', nm); nm = re.sub(r'\s*\^\w+\^', '', nm)
            plist = []
            for t in re.findall(r'`([^`]+)`', perms):
                # `service.resource.*` は公式ページの折りたたみ見出し（権限グループ）で、ロールに付与できる権限ではない
                if t.endswith('.*'): continue
                if t not in plist: plist.append(t)
            # 各ロールは `### Roles` の配下（H4）。同じ H3 にすると `### Roles` が空の見出しになる
            L = [f'#### {nm} (`{rid}`)', '']
            if stage: L.append(f'- Launch stage: {stage.group(1)}')
            # 公式の説明セルは service agent ロールの警告（`> [!WARNING] > **Warning:** ...`）を末尾に連結している。
            # 1 行に畳むと警告枠にならずエスケープ済みの記法が残るため、説明から切り離して太字ラベルの項目にする
            wm = re.search(r'\s*>\s*\[!WARNING\]\s*>\s*\*\*Warning:\*\*\s*(.*)$', desc)
            warn = None
            if wm: desc, warn = desc[:wm.start()], wm.group(1)
            L.append(f'- {cell(desc, raw=False)}')
            if warn: L.append(f'- **Warning:** {cell(warn, raw=False)}')
            if plist:
                L.append(f'- Permissions ({len(plist)}): ' + ', '.join(f'`{t}`' for t in plist))
            else:
                # 公式ページの権限欄が空のロール（条件付き付与で効く roles/spanner.databaseRoleUser 等）
                # 括弧書きは、ロールの説明自体が条件付き付与を述べる場合（spanner.databaseRoleUser 等）に限る。それ以外は根拠が無い
                L.append('- Permissions: none listed on the source page' + (' (the role takes effect through the IAM conditions described above).'
                         if re.search(r'\bcondition', desc, re.I) else '.'))
            blocks.append((rid, '\n'.join(L)))
        # permissions 表: 公式の行は各セルにロール名・リンク・service agent ロールの警告文まで含み、1 サービスで数 MB になる
        # （cloudasset は 2.6MB）。読み手と AI レビューの上限に収めるため、ロール ID だけを並べ、service agent ロールは件数のみにする。
        prow = []
        for r in perm_sec.split('\n'):
            mm = re.match(r'\| #### `([^`]+)` \| (.*) \|$', r)
            if not mm: continue
            main, _, sa = mm.group(2).partition('Service agent roles')
            ids = list(dict.fromkeys(re.findall(r'\(`(roles/[^`]+)`\)', main)))
            nsa = len(set(re.findall(r'\(`(roles/[^`]+)`\)', sa)))
            txt = ', '.join(f'`{x}`' for x in ids) or '—'
            if nsa: txt += f' (+{nsa} service agent role{"s" if nsa > 1 else ""})'
            prow.append((mm.group(1), f'| `{mm.group(1)}` | {txt} |', ids))
        # ページ分割はバイト数で行う（1 行が数十 KB になるため行数では上限を保てない）。ロール → 権限表の順に詰める
        units = [('role', b) for b in blocks] + [('perm', r) for r in prow]
        pages, cur, size = [], [], 0
        for u in units:
            c = len((u[1][1]).encode())
            if cur and size + c > IAM_PAGE_BYTES: pages.append(cur); cur, size = [], 0
            cur.append(u); size += c
        if cur or not pages: pages.append(cur)
        n = len(pages)
        # 公式ページに権限が 1 件も無いサービス（"There are no IAM permissions for this service."）は逆引き表を出さないので、表があるとは書かない
        no_perms = 'There are no IAM permissions for this service' in perm_sec
        intro = f'Predefined roles of `{svc}` (role ID, description, included permissions)'
        if prow:
            intro += ' and, for each permission of this service, the roles that contain it.' + _perm_scope(svc, prow, blocks)
        elif no_perms:
            intro += f'. The official page lists no permissions of the `{svc}` namespace, so this page has no permissions table'
            if blocks:  # ロールが 0 件なら「下のロール」は書かない
                intro += '; ' + ('the role below contains' if len(blocks) == 1 else 'the roles below contain') + ' only permissions of other services'
            intro += '.'
        else:
            # 表の行が取れず、権限が無いと述べる公式の文も無い: 取り出しの失敗の可能性があるので、公式ページの内容は断定しない
            print(f'WARNING: {svc}: no permission rows parsed and no "no IAM permissions" statement on the source page', file=sys.stderr)
            intro += '. This page has no permissions table.'
        L0 = [f'---\nsource: https://docs.cloud.google.com/iam/docs/roles-permissions/{svc}\n---\n', f'# {title} IAM roles and permissions', '', '## Signature / Usage', '',
              intro, '']
        for i, pu in enumerate(pages, 1):
            fn = f'{svc}.md' if n == 1 else f'{svc}-{i}.md'
            L = list(L0)
            if n > 1: L[1] = f'# {title} IAM roles and permissions (part {i}/{n})'
            pb = [u[1] for u in pu if u[0] == 'role']; pr = [u[1] for u in pu if u[0] == 'perm']
            # 分割ページの片方だけを grep で開いた読者に、もう片方（ロール定義 / 権限の索引）の場所を示す（#1251 の Codex P2）
            if n > 1 and bool(pb) != bool(pr):
                _other = 'perm' if pb else 'role'
                _links = ', '.join(f'[{svc}-{k}.md](./{svc}-{k}.md)' for k, q in enumerate(pages, 1) if any(u[0] == _other for u in q))
                if _links:
                    L[5] = (f'Predefined roles of `{svc}` (role ID, description, included permissions). The index of permissions and the roles that contain them is on {_links}.' if pb else
                            f'For each permission of `{svc}`, the roles that contain it (continued index). Role IDs, descriptions and included permissions are on {_links}.') + _perm_scope(svc, prow, blocks)
            if pb:
                L.append('### Roles')
                for _, t in pb: L += ['', t]
                # サービスエージェント専用ロールはユーザーへ付与させない（ページ自身の警告に反し、強い権限を渡しうる）。
                # 付与例は先頭の通常ロールで作り、通常ロールが無ければ読み取り専用の describe 例にする
                def _is_sa(t): return bool(re.search(r'\(`roles/[^`]+\.serviceAgent`\)|Do not grant service agent roles', t))
                gb = next((b for b in pb if not _is_sa(b[1])), None)
                if gb:
                    rid0 = re.search(r'\(`(roles/[^`]+)`\)', gb[1]).group(1)
                    first = pb[0] is gb
                    # 付与先はそのロールの "Lowest-level resources" に合わせる（組織専用ロールを project へ付与する例は失敗するため）。
                    # Service Account は対象アカウントへ付与する。Workforce pool は add-iam-policy-binding が無いため、組織に付与する。
                    low = re.search(r'Lowest-level resources where you can grant this role: - ([A-Za-z ]+?)(?: -|$)', gb[1], re.M)
                    low_found = bool(low)
                    low = low.group(1).strip() if low else 'Project'
                    # 複数列挙されている場合は先頭を使い、残りもあると明記する（先頭だけを「最下位」と書くと誤読される）
                    lows = re.search(r'Lowest-level resources where you can grant this role: ((?:- [A-Za-z ]+?(?: (?=-)|$))+)', gb[1], re.M)
                    lows = [x.strip() for x in lows.group(1).split('- ') if x.strip()] if lows else [low]
                    at = (f'at its lowest-level resource ({low})' if len(lows) < 2 else
                          f'at one of its lowest-level resources ({low}; the role page lists {", ".join(lows)})')
                    known = (svc, low) in GRANT_SVC or low in GRANT
                    cmd, rid_ph = GRANT_SVC.get((svc, low)) or GRANT.get(low, GRANT['Project'])
                    which = 'the first role on this page' if first else 'the first role on this page that is not a service agent role'
                    ov = IAM_GRANT_AT.get(svc)
                    if ov: cmd, rid_ph = GRANT[ov[0]]
                    # 付与（IAM ポリシーの変更）の例は置かない: 先頭のロールは admin 系が多く、用途を問わず広い権限を渡す例になる。
                    # 権限の確認は読み取り専用の describe で示し、付与先のコマンドは散文で案内する
                    where = (f'on the {ov[0].lower()} ({ov[1]})' if ov else
                             'on the narrowest resource the role supports (this role entry does not list its lowest-level resources)' if not low_found else
                             f'{at}' if known else f'on its lowest-level resource ({low})')
                    # 付与先の階層（組織専用ロールは組織、フォルダーはフォルダー）より狭いリソースを案内する（常に「the project」と書くと、組織に付与するページの文が食い違う）
                    _lvl = (ov[0] if ov else (low if low_found and known else 'Project'))
                    _narrow = _lvl.lower() if _lvl in ('Organization', 'Folder', 'Project') else 'project'
                    L += ['', '### Example: inspect a role', '',
                          f'Generated example (not in the official docs) describing {which}; it reads the role definition and does not change any IAM policy:', '',
                          fence(f'gcloud iam roles describe {rid0}', 'bash'), '',
                          'This page gives no grant command: choose the least-privileged role that covers the task, and grant it ' + where +
                          (f' with `{cmd}`' if (ov or (low_found and known)) else '') + '. '
                          f'To check whether a role can be granted on a specific resource narrower than the {_narrow}, '
                          'list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, '
                          'where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).']
                else:
                    rid0 = re.search(r'\(`(roles/[^`]+)`\)', pb[0][1]).group(1)
                    L += ['', '### Example: inspect a role', '',
                          'Generated example (not in the official docs) describing the first role on this page; every role on this page is a service agent role, '
                          'which is granted to the service agent by Google Cloud and must not be granted to users:', '',
                          fence(f'gcloud iam roles describe {rid0}', 'bash')]
            elif pr:
                # 権限表だけのページ: 表に出る先頭の predefined ロール（basic ロール以外）を describe する例を置く
                rids = [x for r in pr for x in r[2] if re.match(r'roles/[a-zA-Z0-9]+\.', x)]
                if rids:
                    # 権限は他サービスのロールにも含まれるので、このページのサービスのロールを優先する（#1251 の Codex P2）
                    own = next((x for x in rids if x.startswith(f'roles/{svc}.') and 'serviceagent' not in x.lower()), None)
                    rid = own or rids[0]
                    L += ['### Example: inspect a role that contains these permissions', '',
                          f'Generated example (not in the official docs) describing `{rid}`, ' + ('the first role of this service' if own else 'the first predefined role') +
                          ' listed in the table below; it reads the role definition and does not change any IAM policy:', '',
                          fence(f'gcloud iam roles describe {rid}', 'bash')]
            if pr:
                L += ['', '## Options / Props', '', '### Permissions and the roles that contain them' + (' (continued)' if i > 1 and not pb and pages[i - 2] and pages[i - 2][-1][0] == 'perm' else ''), '',
                      '| Permission | Roles |', '|---|---|'] + [r[1] for r in pr]
            if not pb and not pr:
                L.append('(The page lists no predefined roles.)')
            L += ['', '## Notes', '', f'- Roles and permissions of the `{svc}` service from the IAM roles and permissions reference (retrieved {DATE}); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.',
                  ('- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count' if prow else
                   '- This service has no permissions table on the official page' if no_perms else '- This page has no permissions table') + '; service agent roles must not be granted to principals other than service agents.',
                  *IAM_NOTES.get(svc, []), f'- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/{svc} (CC BY 4.0; https://developers.google.com/site-policies)', '', '## Related', '', '- [README.md](./README.md)']
            w(os.path.join(OUT, 'iam', fn), '\n'.join(x for x in L))
            # 件数は逆引き表の行数で、ロールが含む権限の総数ではない（分割ページは行数も分かれる。#1251 の Codex P2）
            desc = (f'{len(pb)} role{"s" if len(pb) != 1 else ""}' if pb else '') + (', ' if pb and pr else '') + (f'permission index: {len(pr)} row{"s" if len(pr) != 1 else ""}' if pr else '')
            top.append((f'{title}' + (f' part {i}' if n > 1 else ''), desc or 'no roles', fn))
    if top: readme(os.path.join(OUT, 'iam'), 'IAM roles and permissions', top)

if 'gcloud' in only: gen_gcloud()
if 'rest' in only: gen_rest()
if 'iam' in only: gen_iam()
