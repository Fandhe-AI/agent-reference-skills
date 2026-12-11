#!/usr/bin/env python3
"""gcloud の機械生成 README のコマンド数を、コマンドとコマンドグループの見出しに分けて数え直す（冪等）。

gen_machine.py は、配下のコマンドがすべて hidden のグループ（`gcloud alpha agent-registry operations` 等）の help を
コマンドのページとして収録し、README の「N commands」にも 1 件として数える。#1266 r2 の Codex P2 が
「operations は GA の 5 コマンドと alpha のグループ見出しなのに 6 commands と数える」と指摘したため、
見出しがグループかどうかを同梱 gcloud の surface（`lib/surface/<group>/...` がディレクトリならグループ）で判定し、
グループ別の README の行（`N commands (tracks); ...`）と上位の `gcloud/README.md`（`N commands across release tracks`）を
「C commands and G command group(s)」に書き換える。グループ見出しが無い行は変えない。
gen_machine.py の出力（README）の後に当てる。help の再生成は不要で、ページの `### gcloud ...` 見出しだけを読む。
あわせて、ページの Notes の "Release tracks on this page: ..." と README の行の `(alpha, beta, ga)` を、ページの見出しに実際に載るトラックに
数え直す（gen_machine.py は分割前のグループ全体のトラックを書くため、分割ページで食い違う。#1268 r4）。
使い方: gcloud_readme_counts.py <surface dir> <references/gcloud dir> [--check]"""
import glob
import os
import re
import sys


def is_group(surface, full):
    parts = full.split()[1:]
    if parts and parts[0] in ('alpha', 'beta'):
        parts = parts[1:]
    if not parts:  # `gcloud alpha` / `gcloud beta` はトラックのルート（gcp-cli が意図して収録する）
        return False
    return os.path.isdir(os.path.join(surface, *[x.replace('-', '_') for x in parts]))


def headings(path):
    return re.findall(r'^### (gcloud [^\n]+)$', open(path, encoding='utf-8').read(), re.M)


def count_text(total, groups):
    c = total - groups
    return f'{c} command{"" if c == 1 else "s"} and {groups} command group{"" if groups == 1 else "s"}'


def fix_group_readme(surface, d):
    """グループ別の README の各行を数え直す。(新しい本文, 数え直したグループ見出しの数) を返す。"""
    p = os.path.join(d, 'README.md')
    s = open(p, encoding='utf-8').read()
    out, ngrp = [], 0
    for ln in s.split('\n'):
        m = re.match(r'^(\| [^|]+ \| )(\d+) commands (\([^)]*\);.*)(\| \[[^\]]+\]\(\./([^)]+)\) \|)$', ln)
        if m and os.path.exists(os.path.join(d, m.group(5))):
            hs = headings(os.path.join(d, m.group(5)))
            g = sum(is_group(surface, h) for h in hs)
            if g and len(hs) == int(m.group(2)):
                ln = m.group(1) + count_text(len(hs), g) + ' ' + m.group(3) + m.group(4)
                ngrp += g
            elif g:
                print(f'SKIP (count mismatch {len(hs)} != {m.group(2)}): {p}: {m.group(5)}', file=sys.stderr)
        out.append(ln)
    return '\n'.join(out), ngrp


def page_tracks(path):
    """ページの `### gcloud ...` 見出しに実際に載っているリリーストラック（alpha / beta / ga の昇順）。"""
    out = set()
    for h in headings(path):
        w = h.split()
        out.add(w[1] if len(w) > 1 and w[1] in ('alpha', 'beta') else 'ga')
    return sorted(out)


_TRACKS = re.compile(r'Release tracks on this page: (?:alpha|beta|ga)(?:, (?:alpha|beta|ga))*\.')
_ROW_TRACKS = re.compile(r'^(\| [^|]+ \| [^|]*?)\(((?:alpha|beta|ga)(?:, (?:alpha|beta|ga))*)\)(;[^|]*\| \[[^\]]+\]\(\./([^)]+)\) \|)$')


def fix_tracks(d):
    """gen_machine.py はページの Notes と README の行に、分割前のグループ全体のリリーストラックを書く。分割ページ（-1 / -2）では実際に載る
    トラックと食い違うため、ページの見出しから数え直す（#1268 r4 の Codex P2）。書き換えるファイルの (パス, 新しい本文) を返す。"""
    out = []
    for f in sorted(glob.glob(os.path.join(d, '*.md'))):
        if f.endswith('README.md'):
            continue
        s = open(f, encoding='utf-8').read()
        _pt = page_tracks(f)
        if not _pt:  # `### gcloud` だけのページ（gcloud 本体）は見出しから数えられない。gen_machine.py が書いた値のまま残す（空にしない。#2184）
            continue
        ns = _TRACKS.sub('Release tracks on this page: ' + ', '.join(_pt) + '.', s, count=1)
        if ns != s:
            out.append((f, ns))
    rp = os.path.join(d, 'README.md')
    if os.path.exists(rp):
        s = open(rp, encoding='utf-8').read()
        lines = []
        for ln in s.split('\n'):
            m = _ROW_TRACKS.match(ln)
            if m and os.path.exists(os.path.join(d, m.group(4))):
                ln = m.group(1) + '(' + ', '.join(page_tracks(os.path.join(d, m.group(4)))) + ')' + m.group(3)
            lines.append(ln)
        ns = '\n'.join(lines)
        if ns != s:
            out.append((rp, ns))
    return out


# 上位の gcloud/README.md の説明欄に 1 句を足すグループ（#1271 r12 の Codex P2）。README は H1 と索引表だけの規約なので、表の外には書かない
GROUP_NOTES = {
    'ai-platform': ('; command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), no longer available on Google Cloud '
                    'after January 31, 2025; for the current service, see `gcloud ai`'),
}


# グループ別の README の行（ページ単位）に足す 1 句（#1271 r19 の Codex P1: GA の CLI と機能の提供段階 Preview の取り違え）
ROW_NOTES = {
    'ai-semantic-governance-policies.md': '; the feature is in Preview although the commands are also in the GA track (see the Notes of the page)',
    'ai-semantic-governance-policy-engine.md': '; the feature is in Preview although the commands are also in the GA track (see the Notes of the page)',
}


def fix_row_notes(d):
    """グループ別の README の、ROW_NOTES のページへの行の説明欄の末尾に 1 句を足す（冪等）。(パス, 新しい本文) か None。"""
    p = os.path.join(d, 'README.md')
    if not os.path.exists(p):
        return None
    s = open(p, encoding='utf-8').read()
    out = []
    for ln in s.split('\n'):
        m = re.match(r'^(\| [^|]+ \| [^|]*?)( \| \[[^\]]+\]\(\./([^)]+)\) \|)$', ln)
        if m and m.group(3) in ROW_NOTES and ROW_NOTES[m.group(3)] not in ln:
            ln = m.group(1) + ROW_NOTES[m.group(3)] + m.group(2)
        out.append(ln)
    ns = '\n'.join(out)
    return (p, ns) if ns != s else None


def main():
    surface, root = sys.argv[1], sys.argv[2]
    check = '--check' in sys.argv
    changed = 0
    top = os.path.join(root, 'README.md')
    ts = open(top, encoding='utf-8').read()
    tout = []
    for ln in ts.split('\n'):
        m = re.match(r'^(\| [^|]+ \| )(\d+) commands across release tracks(?:; [^|]*)?( \| \[[^\]]+\]\(\./([^)/]+)/README\.md\) \|)$', ln)
        if m and m.group(4) in GROUP_NOTES:
            # 先に足した 1 句を外してから数え直し、最後に足し直す（冪等）
            ln = m.group(1) + m.group(2) + ' commands across release tracks' + m.group(3)
        if m and os.path.isdir(os.path.join(root, m.group(4))):
            d = os.path.join(root, m.group(4))
            hs = [h for f in glob.glob(os.path.join(d, '*.md')) if not f.endswith('README.md') for h in headings(f)]
            g = sum(is_group(surface, h) for h in hs)
            if g and len(hs) == int(m.group(2)):
                ln = m.group(1) + count_text(len(hs), g) + ' across release tracks' + m.group(3)
            elif g:
                print(f'SKIP (count mismatch {len(hs)} != {m.group(2)}): {top}: {m.group(4)}', file=sys.stderr)
        if m and m.group(4) in GROUP_NOTES:
            ln = re.sub(r'( across release tracks)( \| \[)', lambda x: x.group(1) + GROUP_NOTES[m.group(4)] + x.group(2), ln, count=1)
        tout.append(ln)
    targets = [(top, '\n'.join(tout))]
    for d in sorted(glob.glob(os.path.join(root, '*/'))):
        if os.path.exists(os.path.join(d, 'README.md')):
            targets.append((os.path.join(d, 'README.md'), fix_group_readme(surface, d.rstrip('/'))[0]))
    # README の数え直しを先に当てた本文に、トラックの数え直しを重ねる（同じ README を 2 回書かないよう、先に書いてから数え直す）
    for p, ns in targets:
        if ns != open(p, encoding='utf-8').read():
            changed += 1
            if check:
                print(p)
            else:
                open(p, 'w', encoding='utf-8').write(ns)
    targets = []
    for d in sorted(glob.glob(os.path.join(root, '*/'))):
        targets += fix_tracks(d.rstrip('/'))

    for p, ns in targets:
        if ns != open(p, encoding='utf-8').read():
            changed += 1
            if check:
                print(p)
            else:
                open(p, 'w', encoding='utf-8').write(ns)
    # トラックの数え直しを書いた後の README に、行の注記を重ねる（同じ README を古い本文から 2 回書かないように）
    for d in sorted(glob.glob(os.path.join(root, '*/'))):
        r = fix_row_notes(d.rstrip('/'))
        if r:
            changed += 1
            if check:
                print(r[0])
            else:
                open(r[0], 'w', encoding='utf-8').write(r[1])
    print(f'changed: {changed}', file=sys.stderr)


if __name__ == '__main__':
    main()
