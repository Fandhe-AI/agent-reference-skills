#!/usr/bin/env python3
"""gcloud の機械生成ページのうち、GA が無く alpha / beta だけのコマンドに、その help の EXAMPLES 節を verbatim で足す（冪等）。

生成ページは「GA は help 全文、alpha / beta は NAME と SYNOPSIS」だが、GA の無いコマンドは例が 1 つも無くなり、
Codex が「コード例が最低 1 つ必要」と繰り返し指摘した（#1265 で 5 回）。公式の help にある例だけを足し、捏造はしない。
help は同梱 gcloud 593.0.0 の `gcloud <track> <command> --help` をキャッシュしたもの（API は呼ばない）。
ページ上の NAME / SYNOPSIS と help の NAME / SYNOPSIS が一致しないときは足さずに報告する（別版の help の混入を防ぐ）。
使い方: add_preview_examples.py <help キャッシュのディレクトリ> <file.md>...  （--check で変更対象の一覧のみ）
help キャッシュのファイル名は `<track>_<command の空白を _ にしたもの>.txt`。"""
import importlib.util
import json
import os
import re
import sys

# SYNOPSIS からの引数の補完（選択肢・update のフィールド・説明文の範囲）は GA の例と同じ規則にするため、add_runnable.py の実装を使う
_sp = importlib.util.spec_from_file_location('add_runnable', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'add_runnable.py'))
AR = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(AR)

# help の取得日（スキルごとに環境変数で渡す。既定は従来の値）: GCP_HELP_DATE = `gcloud meta generate-help-docs`、
# GCP_PREVHELP_DATE = alpha / beta の `--help` のキャッシュ（gcp-data-pipelines はどちらも 2026-11-28）
HELP_DATE = os.environ.get('GCP_HELP_DATE', '2026-11-14')
PREVHELP_DATE = os.environ.get('GCP_PREVHELP_DATE', '2026-11-26')
assert all(re.fullmatch(r'\d{4}-\d{2}-\d{2}', x) for x in (HELP_DATE, PREVHELP_DATE)), (HELP_DATE, PREVHELP_DATE)
ANSI = re.compile(r'\x1b\[[0-9;]*m')
HEADER_OLD = ('GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS '
              '(use `gcloud alpha|beta <command> --help` for the rest).')
# 例は 1 トラックだけに足すため、どちらのトラックに載るかを明記する（#1265 の Codex P2: alpha 版に例が無いのに案内と食い違う）
HEADER_NEW = ('GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands '
              'that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; '
              'use `gcloud alpha|beta <command> --help` for the rest).')
NOTE = ('- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` '
        f'of Google Cloud CLI 596.0.1 (retrieved {PREVHELP_DATE}).\n')
NOTE_ADAPTED = ('- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` '
                f'of Google Cloud CLI 596.0.1 (retrieved {PREVHELP_DATE}), except the examples marked Adapted '
                '(see the Corrected lines above).\n')


def sections(text):
    """help のテキストを大文字の見出し（NAME / SYNOPSIS / EXAMPLES ...）ごとに分ける。"""
    out, cur = {}, None
    for ln in text.split('\n'):
        if re.fullmatch(r'[A-Z][A-Z /-]+', ln):
            cur = ln
            out[cur] = []
        elif cur:
            out[cur].append(ln)
    return {k: '\n'.join(v).rstrip('\n') for k, v in out.items()}


def process(cache, path, check=False):
    s = open(path).read()
    heads = re.findall(r'^### gcloud (.+)$', s, re.M)
    # 分割ページ（<name>-1.md / -2.md ...）では、同じグループの全ページの GA を見る（#1268 r3）
    ga = {h for h in heads if not h.startswith(('alpha ', 'beta '))} | AR.ga_commands(path)
    tracks = {}
    for h in heads:
        m = re.match(r'(alpha|beta) (.+)', h)
        if m and m.group(2) not in ga:
            tracks.setdefault(m.group(2), set()).add(m.group(1))
    changed = False
    bares, fixed = [], []
    for cmd, ts in tracks.items():
        # GA が無いコマンドは、より安定した beta を優先して 1 トラックだけに例を足す（同じ例の重複を避ける）
        t = 'beta' if 'beta' in ts else 'alpha'
        blk = re.compile(r'(^### gcloud ' + re.escape(f'{t} {cmd}') + r'\n\n```text\n)(.*?)(\n```\n)', re.S | re.M)
        m = blk.search(s)
        if not m or '\nEXAMPLES\n' in m.group(2):
            continue
        f = os.path.join(cache, f'{t}_{cmd.replace(" ", "_")}.txt')
        if not os.path.exists(f):
            print(f'MISSING help cache: {t} {cmd}', file=sys.stderr)
            continue
        sec = sections(ANSI.sub('', open(f).read()))
        page = sections(m.group(2))
        if 'EXAMPLES' not in sec:
            continue
        if any(page.get(k, '').strip() != sec.get(k, '').strip() for k in ('NAME', 'SYNOPSIS')):
            print(f'MISMATCH NAME/SYNOPSIS: {path}: {t} {cmd}', file=sys.stderr)
            continue
        exs = sec['EXAMPLES'].strip('\n')
        head = m.group(1)

        # コマンド名だけの例（引数なし）は、SYNOPSIS の必須部分を Notes に挙げる（そのままでは gcloud が引数不足で拒否する）
        full = f'gcloud {t} {cmd}'
        bare = [ln for ln in sec['EXAMPLES'].split('\n') if ln.strip() == '$ ' + full]
        if bare:
            syn = ' '.join(sec['SYNOPSIS'].split())
            syn = syn[len(full):] if syn.startswith(full) else syn
            while True:  # 角括弧の任意部分（入れ子を含む）を外側から順に消す
                t2 = re.sub(r'\[[^\[\]]*\]', '', syn)
                if t2 == syn:
                    break
                syn = t2
            req = ' '.join(syn.split())
            info = AR.synopsis_complete(full, sec['SYNOPSIS'], ANSI.sub('', open(f).read()))
            if info:
                # 必須部分が決まるとき（`|` の選択は最初の選択肢、update は SYNOPSIS で最初の 1 値の更新フラグ）は、例そのものに
                # SYNOPSIS のプレースホルダーを足す（#1265 の Codex P1: Notes の注意だけでは実行時に効かない。#1266 r2 で選択肢・update に拡張）
                args = info['args']
                # 対象プロジェクトも明示する（core/project の別プロジェクトを操作しないように。IAM の例と同じ扱い）
                proj = '' if ('--project' in args or AR._no_project_scope(args, full, sec['SYNOPSIS'])) else ' --project=PROJECT_ID'
                ls = exs.split('\n')
                k = next(n for n, ln in enumerate(ls) if ln.strip() == '$ ' + full)
                ls[k] = ls[k].replace('$ ' + full, '$ ' + full + ' ' + args + proj)
                desc, _ = AR._scope_paragraph(ls, k, full, info)
                exs = '\n'.join(ls)
                extra = {'choice': info['choice'], 'update': info['update'], 'apikey': info['apikey'], 'desc': desc} | ({'updatechoice': True} if info.get('updatechoice') else {}) | ({'enum': info['enum']} if info.get('enum') else {})
                head = head.replace('\n\n```text\n', '\n\nAdapted (not in the official docs): in the EXAMPLES of this help text, '
                                    + AR.synopsis_part(full, args, 'p' if proj else '', extra) + '; the rest of the help text is verbatim (see Notes).\n\n```text\n', 1)
                fixed.append(f'- Corrected from the official docs: the `{full}` example in `gcloud {t} {cmd} --help` gives only the command, without the '
                             f'arguments that the SYNOPSIS requires; the example here adds them as the SYNOPSIS placeholders (`{args}`)'
                             + (', plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property' if proj else '')
                             + ', so replace them with your values.\n')
                # 選択肢・API キー・update のフィールド・説明文を変えたときの行（GA の例と同じ文面。1 行目の総括は上の行が担う）
                fixed += AR.synopsis_notes([(full, args, 'p' if proj else '', extra)])[1:]
            elif req:
                bares.append(f'`{full}` example gives only the command, without the arguments that the SYNOPSIS requires (`{req}`); complete it from the SYNOPSIS and flags on this page')
        body = m.group(2).rstrip('\n') + '\n\nEXAMPLES\n' + exs
        s = s[:m.start()] + head + body + s[m.end(2):]
        changed = True
    if not changed:
        return False
    s = s.replace(HEADER_OLD, HEADER_NEW, 1)
    add = ''.join(fixed) + (NOTE_ADAPTED if fixed else NOTE) + ''.join(f'- Incomplete example: the {b}.\n' for b in bares)
    add = ''.join(ln for ln in add.splitlines(keepends=True) if ln not in s)
    if fixed:
        # 共通の「verbatim」行も、Adapted と明示した例を除く旨に揃える（#1265 の Codex P1: 原文の範囲の説明が矛盾しないように）
        exc = 'except the examples marked Adapted (see the Corrected lines above)'
        s = s.replace('- Text taken verbatim from `gcloud meta generate-help-docs`', f'- Text taken verbatim ({exc}) from `gcloud meta generate-help-docs`', 1)
        s = s.replace('- Examples are verbatim from `gcloud help`.', f'- Examples are verbatim from `gcloud help`, {exc}.', 1)
    # 共通の出典行は、どの部分が generate-help-docs 由来かを明記する（#1265 r16 の Codex P1: 追加した EXAMPLES と出典の日付が重なって読める）
    s = re.sub(r'(- Text taken verbatim[^\n]*? from `gcloud meta generate-help-docs` of Google Cloud CLI [0-9.]+ \(retrieved [0-9-]+\))\. ',
               lambda x: x.group(1) + ': the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta '
               'commands that have no GA version come from their `--help` (see the EXAMPLES line). ', s, count=1)
    if add:
        i = s.index('## Notes\n') + len('## Notes\n\n')
        s = s[:i] + add + s[i:]
    if check:
        print(path)
    else:
        open(path, 'w').write(s)
    return True


SPLIT_HEADER = ('GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus the EXAMPLES of one read-only command '
                'on a split page that has no GA command (see Notes; use `gcloud alpha|beta <command> --help` for the rest).')
READ_VERBS = ('list', 'describe')


def split_example(cache, path, check=False):
    """GA の判定を分割ページ全体で行った結果（#1268 r3）、EXAMPLES が 1 つも無くなった分割ページに、読み取り専用の 1 コマンド（`list`、無ければ
    `describe`。beta 優先）の `--help` の EXAMPLES を verbatim で足す（#1268 r4 の Codex P1: コード例が無い。冪等）。
    ページ冒頭の説明と Notes の出典行も、この 1 例を載せる形に書き換える。"""
    d, b = os.path.split(path)
    if not re.match(r'^(.*)-\d+\.md$', b):
        return False
    s = open(path).read()
    if '\nEXAMPLES\n' in s:
        return False
    heads = re.findall(r'^### gcloud (.+)$', s, re.M)
    if not heads or any(not h.startswith(('alpha ', 'beta ')) for h in heads):
        return False
    pick = None
    for v in READ_VERBS:
        for t in ('beta', 'alpha'):
            cands = sorted(h for h in heads if h.startswith(t + ' ') and h.split()[-1] == v)
            if cands:
                pick = cands[0]
                break
        if pick:
            break
    if not pick:
        return False
    t, cmd = pick.split(' ', 1)
    f = os.path.join(cache, f'{t}_{cmd.replace(" ", "_")}.txt')
    if not os.path.exists(f):
        print(f'MISSING help cache: {pick}', file=sys.stderr)
        return False
    sec = sections(ANSI.sub('', open(f).read()))
    blk = re.compile(r'(^### gcloud ' + re.escape(pick) + r'\n\n```text\n)(.*?)(\n```\n)', re.S | re.M)
    mm = blk.search(s)
    if not mm or 'EXAMPLES' not in sec:
        return False
    page = sections(mm.group(2))
    if any(page.get(k, '').strip() != sec.get(k, '').strip() for k in ('NAME', 'SYNOPSIS')):
        print(f'MISMATCH NAME/SYNOPSIS: {path}: {pick}', file=sys.stderr)
        return False
    s = s[:mm.start(2)] + mm.group(2).rstrip('\n') + '\n\nEXAMPLES\n' + sec['EXAMPLES'].strip('\n') + s[mm.end(2):]
    s = s.replace(HEADER_OLD, SPLIT_HEADER, 1)
    note = (f'- So that this split page has a code example, the EXAMPLES of `gcloud {pick}` (a read-only command) are verbatim from `gcloud {pick} --help` '
            f'of Google Cloud CLI 596.0.1 (retrieved {PREVHELP_DATE}); the other alpha / beta commands on this page show NAME and SYNOPSIS only.\n')
    s = re.sub(r'(- Text taken verbatim[^\n]*? from `gcloud meta generate-help-docs` of Google Cloud CLI [0-9.]+ \(retrieved [0-9-]+\))\. ',
               lambda x: x.group(1) + f': the NAME and SYNOPSIS of every command on this page; the EXAMPLES of `gcloud {pick}` come from its `--help` '
               '(see the line on the split page above). ', s, count=1)
    if note not in s:
        i = s.index('## Notes\n') + len('## Notes\n\n')
        s = s[:i] + note + s[i:]
    if check:
        print(path)
    else:
        open(path, 'w').write(s)
    return True


def split_note(path, check=False):
    """分割ページ（<name>-N.md）で EXAMPLES が 1 つも無いページに、GA 版の help と例があるページへの案内を Notes に 1 行足す（冪等）。
    GA の判定を分割ページ全体で行うと（#1268 r3）、GA 版がすべて別のページにある -2 等には例が残らないため、例のあるページを示す（ユーザー判断）。"""
    d, b = os.path.split(path)
    m = re.match(r'^(.*)-\d+\.md$', b)
    if not m:
        return False
    s = open(path).read()
    if '## Notes\n' not in s:
        return False
    heads = re.findall(r'^### gcloud (.+)$', s, re.M)
    bases = {re.sub(r'^(alpha|beta) ', '', h) for h in heads if h.startswith(('alpha ', 'beta '))}
    # GA の見出しが無く、alpha / beta のすべてに同じグループの別ページの GA があるページだけ（例があっても split_example() の 1 例だけ）
    if not bases or any(not h.startswith(('alpha ', 'beta ')) for h in heads) or not bases <= AR.ga_commands(path):
        return False
    hosts = []
    for f in sorted(os.listdir(d)):
        if f == b or not re.fullmatch(re.escape(m.group(1)) + r'-\d+\.md', f):
            continue
        fh = set(re.findall(r'^### gcloud (.+)$', open(os.path.join(d, f)).read(), re.M))
        if bases & fh:
            hosts.append(f)
    if not hosts:
        return False
    links = ', '.join(f'[{h}](./{h})' for h in sorted(hosts, key=lambda x: int(re.search(r'-(\d+)\.md$', x).group(1))))
    line = (f'- The alpha / beta commands on this page have GA versions; the help text and EXAMPLES of the GA commands (including their runnable '
            f'forms) are on {links}.\n')
    # add_runnable.py の runnable_refs() が、案内先に runnable form が無いときに「(including their runnable forms)」を外す（#1271 r18）。外した形も既にあるとみなす
    if line in s or line.replace(' (including their runnable forms)', '') in s:
        return False
    i = s.index('## Notes\n') + len('## Notes\n\n')
    ns = s[:i] + line + s[i:]
    if check:
        print(path)
    else:
        open(path, 'w').write(ns)
    return True


if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if a != '--check']
    check = '--check' in sys.argv
    n = sum(process(args[0], p, check) for p in args[1:])
    n += sum(split_example(args[0], p, check) for p in args[1:])
    n += sum(split_note(p, check) for p in args[1:])
    print(f'changed: {n}', file=sys.stderr)
