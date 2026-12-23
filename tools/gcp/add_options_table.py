#!/usr/bin/env python3
"""gcloud の機械生成ページに `## Options / Props` の表を足す（冪等）。

生成ページは `gcloud help` の本文を verbatim の 1 ブロックで載せるため、フラグの説明が `## Signature / Usage` の中にしか無く、
Codex が「Options / Props の表に分ける」と繰り返し指摘した（#1265 で 3 回。ユーザー判断で表を生成する）。
表は help の POSITIONAL ARGUMENTS と各 FLAGS 節（GCLOUD WIDE FLAGS を除く）から、引数の見出し行と説明の最初の 1 文を
そのまま取る（必須・相互排他の条件は列にしない）。help 本文は変えない。GA の無いコマンドは、ページに例を載せたトラック（beta 優先）の help キャッシュから取る。
使い方: add_options_table.py <help キャッシュのディレクトリ> <file.md>...  （--check で変更対象の一覧のみ）"""
import importlib.util
import os
import re
import sys

# 分割ページの GA の判定は add_runnable.py の ga_commands() を使う（add_preview_examples.py と同じ規則にする）
_sp = importlib.util.spec_from_file_location('add_runnable', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'add_runnable.py'))
AR = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(AR)

# help の取得日（スキルごとに環境変数で渡す。既定は従来の値）: GCP_HELP_DATE = `gcloud meta generate-help-docs`、
# GCP_PREVHELP_DATE = alpha / beta の `--help` のキャッシュ（gcp-data-pipelines はどちらも 2026-11-28）
HELP_DATE = os.environ.get('GCP_HELP_DATE', '2026-11-14')
PREVHELP_DATE = os.environ.get('GCP_PREVHELP_DATE', '2026-11-26')
assert all(re.fullmatch(r'\d{4}-\d{2}-\d{2}', x) for x in (HELP_DATE, PREVHELP_DATE)), (HELP_DATE, PREVHELP_DATE)
ANSI = re.compile(r'\x1b\[[0-9;]*m')
HEAD = re.compile(r'^( +)(--\S.*|-[a-zA-Z], --\S.*|[A-Z][A-Z0-9_]*(?:[ .\[].*)?)$')
# 任意の位置引数の見出し（`[TARGET]`・`[SUBCOMMAND_NESTED]`・`[-- CMD_ARGS ...]` 等、SYNOPSIS の [ ] の形のまま）。HEAD は `[` で始まる見出しに
# 一致しないため、POSITIONAL ARGUMENTS 節の任意の位置引数が表から落ちていた（#1342 の Codex P2）。説明の中の `[1.10.14, 3.4.0), ...` のような行に
# 一致させないよう、POSITIONAL ARGUMENTS 節だけで、`[` の直後が大文字か `-- ` + 大文字のものに限る（次の行の字下げの条件は HEAD と同じ）
OPT_POS_HEAD = re.compile(r'^( +)(\[(?:-- )?[A-Z][A-Z0-9_/-]*(?: \.\.\.)?\](?: \.\.\.)?)$')
# 位置引数の見出しの metavar に `-` / `/` / `(a|b):` を含むもの（`COMPONENT-IDS [COMPONENT-IDS ...]`、`SECTION/PROPERTY`、
# `(cloudshell|localhost):SRC [(cloudshell|localhost):SRC ...]`）。HEAD は英大文字・数字・`_` だけの metavar しか受けないため、gcp-cli の
# components install / config set / unset / cloud-shell scp の位置引数が表から落ちていた（#2172 #2180 #2166 のレビュー修正で手で追加）。
# POSITIONAL ARGUMENTS 節だけに当てる（フラグの説明の小見出しを拾わない）
POS_EXT_HEAD = re.compile(r'^( +)([A-Z][A-Z0-9_]*[-/][A-Za-z0-9_/-]*(?:[ .\[].*)?|\((?:[a-z]+\|)+[a-z]+\):[A-Z][A-Z0-9_]*(?:[ .\[].*)?)$')
# `[USER@]` / `[[USER@]INSTANCE:]` で始まる位置引数の見出し（compute の ssh / scp / copy-files / connect-to-serial-port、tpus の ssh / scp）。
# 上の 3 つはどれも一致せず、表の行が作られないため main の手書きの行が残り、help が変わっても古い説明のままになっていた（#3691）
USER_POS_HEAD = re.compile(r'^( +)(\[\[?USER@\].*)$')
# 任意の位置引数を省いたときの挙動を help が書く文（"If not specified, the entire contents of the dags subdirectory will be deleted." 等）。
# 最初の 1 文だけでは省略時の挙動（delete では全件削除）が表から消えるので、該当する文を help のまま括弧で足す（#1342 の Codex P2）
_OMIT = re.compile(r'(?:^|(?<=[.!?] ))(If (?:not specified|omitted|not provided|not given|no [A-Za-z_ ]+ is (?:specified|provided|given))\b[^.!?]*[.!?])')
NOTE = ('- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of '
        f'Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved {HELP_DATE}); '
        f'for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved {PREVHELP_DATE}) of the track that carries '
        'the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked '
        'Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a '
        'Note in the help. The table does not show '
        'which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in '
        'REQUIRED FLAGS is required only as they say). Defaults, choices and the rest '
        'of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.\n')

OLD_NOTE = NOTE.replace('the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from '
                        '`; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help.',
                        'the first sentence of the help description, verbatim.')


def sections(text):
    out, cur = [], None
    for ln in text.split('\n'):
        if re.fullmatch(r'[A-Z][A-Z /-]+', ln):
            cur = [ln, []]
            out.append(cur)
        elif cur:
            cur[1].append(ln)
    return out


# 文の終わりではない略語（#1271 r1 の Codex P2: `The base model to tune, e.g. ``gemini-1.0-pro-002``` が `e.g.` で切れていた）
_ABBR = re.compile(r'(?:\b(?:e\.g|i\.e|etc|vs|cf|approx|incl|resp)\.)$', re.I)


def first_sentence(lines):
    t = ' '.join(x.strip() for x in lines)
    # 末尾が「X must be one of:」のように値の一覧を導く文なら、その文を切る（一覧は表に出さない。コロンで終わる説明にしない）
    if t.rstrip().endswith(':'):
        k = max(t.rfind('. '), t.rfind('! '), t.rfind('? '))
        if k > 0:
            t = t[:k + 1]
        else:
            t = t.rstrip(':').rstrip()
    ends = []
    for m in re.finditer(r'(?<=[.!?])\s+(?=[A-Z(`"\'])', t):
        if not _ABBR.search(t[:m.start()]):
            ends.append(m.start())
    if not ends:
        return t
    # 「Optional.」「Required.」だけの 1 文目は意味を持たないので、次の文まで含める
    if re.fullmatch(r'(?:Optional|Required|Output only|Immutable)\.', t[:ends[0]].strip()):
        return t[:ends[1]] if len(ends) > 1 else t
    return t[:ends[0]]


def esc(t):
    t = t.replace("\\'", "'")  # help の `customer\'s` は RST の名残のエスケープ（収録済み main は `customer's`）
    return re.sub(r'([\\|*<>\[\]_`])', r'\\\1', t)


def _indent(ln):
    return len(ln) - len(ln.lstrip(' '))


def rows_of(cmd, help_text):
    """1 コマンドの help から (コマンド, 引数の見出し, help の節, 説明の最初の 1 文) を返す。

    必須・相互排他の条件は表に出さない（#1265 r22: help の「Required.」導入文と SYNOPSIS の [ ] が食い違い、
    Group 列が誤った必須の印象を与えると Codex が指摘。ユーザー判断で列を削った）。条件は help 本文と SYNOPSIS で読む。
    フラグの説明の中にある KEY / VALUE 等の小見出し（--labels の書式説明）は引数ではないので表に出さない。"""
    rows = []
    for name, lines in sections(help_text):
        if not (name == 'POSITIONAL ARGUMENTS' or (name.endswith('FLAGS') and name != 'GCLOUD WIDE FLAGS')):
            continue
        heads, owner = [], {}
        for i, ln in enumerate(lines):
            h = HEAD.match(ln) or ((OPT_POS_HEAD.match(ln) or POS_EXT_HEAD.match(ln) or USER_POS_HEAD.match(ln)) if name == 'POSITIONAL ARGUMENTS' else None)
            if not h or i + 1 >= len(lines) or not re.match(r' {%d}\S' % (len(h.group(1)) + 3), lines[i + 1]):
                continue
            if i in owner:  # 別の引数の説明の中にある小見出し
                continue
            ind = len(h.group(1)) + 3
            heads.append((i, h.group(2).strip(), ind))
            for j in range(i + 1, len(lines)):
                if lines[j].strip() and _indent(lines[j]) < ind:
                    break
                owner[j] = i
        for i, arg, ind in heads:
            desc = []
            for d in lines[i + 1:]:
                if not d.strip() or _indent(d) < ind:
                    break
                desc.append(d)
            d1 = first_sentence(desc)
            if arg.startswith('['):
                _t = ' '.join(x.strip() for x in desc)
                for _om in _OMIT.finditer(_t):
                    if _om.group(1) not in d1:
                        d1 += f' (When it is omitted, the help says: "{_om.group(1)}")'
                        break
            rows.append((cmd, arg, name, d1))
            # 説明のどこかに非推奨の文（"DEPRECATED: Use x instead." 等）があれば、その文を控えておく（process() が Notes の Deprecated 行と照合して表に注記する）
            full = []
            for d in lines[i + 1:]:
                if d.strip() and _indent(d) < ind:
                    break
                full.append(d)
            t = ' '.join(' '.join(full).split())
            for sm in re.finditer(r'(?:^|(?<=[.!?] ))([^.!?]*\b(?:DEPRECATED|[Dd]eprecated)\b[^.!?]*[.!?])', t):
                DEP_INFO[(cmd, arg)] = sm.group(1).strip()
                break
    return rows


# (コマンド, 引数の見出し) → help の説明の中の非推奨の文（rows_of が集める）
DEP_INFO = {}


def _dep_row_note(row, page, syn_of):
    """非推奨のフラグの行の Description の末尾に、help の非推奨の文を引用した注記を足す（Notes に add_runnable.py の dep_note() の
    Deprecated 行があり、その行がこのフラグを挙げるときだけ。#1274 r1 の Codex P1）。"""
    c, a, sec, d = row
    q = DEP_INFO.get((c, a))
    fl = re.match(r'(--(?:\[no-\])?[a-z0-9-]+)', a)
    if not q or not fl or re.search(r'deprecated', d, re.I):
        return row  # 説明の最初の文が既に非推奨と書くときは足さない
    name = fl.group(1).replace('[no-]', '')
    dl = re.search(r'^- Deprecated \(quoted from the 596\.0\.1 help[^\n]*', page, re.M)
    if not dl or f'`{c} {name}`' not in dl.group(0):
        return row
    n = f' (Deprecated in the help: "{q}"'
    mt = re.search(r'\bUse ([a-z][a-z0-9]*(?:_[a-z0-9]+)+) instead', q)
    if mt and re.search(r'(?<![\w-])--' + mt.group(1).replace('_', '-') + r'(?:=|\b)', syn_of.get(c, '')):
        n += f'; {mt.group(1)} is the --{mt.group(1).replace("_", "-")} flag'
    n += '; see the Deprecated line in Notes.)'
    return (c, a, sec, d + n) if n not in d else row


# help の最初の 1 文が、そのコマンドについては誤っている行（Notes に Corrected がある）。(コマンド, 引数) → Description の末尾に足す注記（#1269 r1）
# #1269 r3 で remove-datapoints の --datapoints-from-file は help 本文の説明を直したため（add_runnable.py の HELP_TEXT_FIXES）、現在は空（仕組みは残す）
ROW_NOTES = {
    # #1269 r4 の Codex P2。同じページの EXAMPLES の Note（"the default limit is set to 500 with a page size of 100 when listing supported
    # Hugging Face models"）を、表の既定値（Default: 1000.）の補足にする
    ('gcloud ai model-garden models list', '--limit=LIMIT'):
        ' (Note in the EXAMPLES above: the default limit is set to 500 with a page size of 100 when listing supported Hugging Face models.)',
    # #1271 r6 の Codex P1。表の NOTE は「Corrected lines or a Note in the help」の括弧書きを説明するため、Notes の Caution 行に由来すると分かる形にする
    # （NOTE は main の 44 ページにも出るので変えない）。beta / alpha の tuning-jobs create は GA があるので表に行が無い
    ('gcloud ai tuning-jobs create', '--source-model=SOURCE_MODEL'):
        ' (Caution in Notes: the model in the help examples, gemini-1.0-pro-002, cannot be used for new jobs.)',
}


def _row_note(row):
    c, a, sec, d = row
    n = ROW_NOTES.get((c, a))
    return (c, a, sec, d + n) if n and n not in d else row


def _split_default(row):
    """引数の見出しの末尾の `; default=...`（help の書式）を Argument 列から外し、Description 列の末尾に `Default: ...` として足す
    （#1268 r5 の Codex P2: Argument 列はフラグの書式だけにする）。"""
    c, a, sec, d = row
    m = re.search(r'; default=(.+)$', a)
    if not m:
        return row
    d = d.rstrip()
    return c, a[:m.start()], sec, (d + ('' if d.endswith(('.', '!', '?')) else '.') + f' Default: {m.group(1)}.')


def process(cache, path, check=False):
    s = open(path).read()
    if '\n## Options / Props\n' in s and OLD_NOTE in s:
        # 表を作り済みのページ（main に収録済みのページ）は、#1269 r13 より前の NOTE だけを新しい NOTE に置き換える
        if check:
            print(path)
        else:
            open(path, 'w').write(s.replace(OLD_NOTE, NOTE))
        return True
    if '\n## Options / Props\n' in s or '\n## Notes\n' not in s:
        return False
    rows = []
    # 見出しと help の間には Adapted 行・Caution 行（add_runnable.py の BLOCK_CAUTION）が段落として入り得る
    blocks = {m.group(1): m.group(2) for m in re.finditer(r'^### gcloud ([^\n]+)\n\n(?:[^`\n][^\n]*\n\n)*```text\n(.*?)\n```$', s, re.S | re.M)}
    ga = {c for c in blocks if not c.startswith(('alpha ', 'beta '))}
    # 分割ページ（<name>-1.md / -2.md ...）では、GA の有無を同じグループの全ページで判定する（#1268 r3。表の行は GA があるページに載る）
    ga_all = ga | AR.ga_commands(path)
    done = set()
    for c in blocks:
        if c in ga:
            rows += rows_of(f'gcloud {c}', blocks[c])
            continue
        t, base = c.split(' ', 1)
        if base in ga_all or base in done:
            continue
        if t == 'alpha' and f'beta {base}' in blocks:
            continue
        f = os.path.join(cache, f'{t}_{base.replace(" ", "_")}.txt')
        if os.path.exists(f):
            rows += rows_of(f'gcloud {c}', ANSI.sub('', open(f).read()))
            done.add(base)
    if not rows:
        return False
    tbl = ['## Options / Props', '', '| Command | Argument | Help section | Description |', '| --- | --- | --- | --- |']
    syn_of = {}
    for c in blocks:
        sm = re.search(r'^SYNOPSIS\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', blocks[c], re.S | re.M)
        syn_of[f'gcloud {c}'] = ' '.join(sm.group(1).split()) if sm else ''
    tbl += [f'| `{c}` | `{a.replace("|", chr(92) + "|")}` | {sec} | {esc(d)} |' for c, a, sec, d in
            (_dep_row_note(r, s, syn_of) for r in map(_row_note, map(_split_default, rows)))]
    s = s.replace('\n## Notes\n', '\n' + '\n'.join(tbl) + '\n\n## Notes\n', 1)
    if NOTE not in s:
        i = s.index('## Notes\n') + len('## Notes\n\n')
        s = s[:i] + NOTE + s[i:]
    if check:
        print(path)
    else:
        open(path, 'w').write(s)
    return True


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if a != '--check']
    check = '--check' in sys.argv
    n = sum(process(args[0], p, check) for p in args[1:])
    print(f'changed: {n}', file=sys.stderr)
