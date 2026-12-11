#!/usr/bin/env python3
"""Azure 版（2026-12-02、AWS の simulate_units.py を複製。unit 名 <skill>-m<n>.txt、対象 azure-*）。
PR 単位の案（plan_units.py の出力）を、main の現状 + 開いている試行 PR + 各 PR を順に足したときに、各時点でページ内の
相対リンクがすべて解決するかを確かめる（2026-12-02、Task 8 の閉包の検証）。ファイルは書かない。

使い方: python3 -I simulate_units.py <gen root> <repo skills dir（読むだけ）> <units dir> <open PR name-only list> ... -- <skill> ...
- README は部分版で、その時点にあるページを指す行だけを持つ前提なので、README へのリンクは「そのディレクトリ（または下）に
  ページが 1 つでもあれば解決」とみなす。README の中の行は検査しない（行はその時点のページだけを指す）。
- SKILL.md と LICENSE.md へのリンクは、そのスキルのファイルが 1 つでもあれば解決とみなす（各 PR に入る）。
出力: PR ごとに検査したページ数と未解決のリンク数。1 件でもあれば終了コード 1。"""
import sys, os, re, glob


def links(path):
    t = open(path, encoding='utf-8').read()
    t = re.sub(r'```.*?```', '', t, flags=re.S)
    t = re.sub(r'`[^`\n]*`', '', t)
    return [l for l in re.findall(r'\]\(([^)#\s]+)', t) if not l.startswith(('http://', 'https://', 'mailto:'))]


def main():
    sep = sys.argv.index('--')
    gen, repo, units = sys.argv[1:4]
    lists, skills = sys.argv[4:sep], sys.argv[sep + 1:]
    present = set()
    for d, _, fs in os.walk(repo):
        for f in fs:
            rel = os.path.relpath(os.path.join(d, f), repo)
            if rel.split(os.sep)[0].startswith('azure-'):
                present.add(rel)
    for lst in lists:
        for l in open(lst, encoding='utf-8'):
            if l.startswith('skills/'):
                present.add(l.strip()[len('skills/'):])

    def ok(rel_from, link):
        tgt = os.path.normpath(os.path.join(os.path.dirname(rel_from), link))
        base = os.path.basename(tgt)
        if base == 'README.md':
            d = os.path.dirname(tgt)
            return any(p.startswith(d + os.sep) for p in present)
        if base in ('SKILL.md', 'LICENSE.md'):
            return any(p.startswith(tgt.split(os.sep)[0] + os.sep) for p in present)
        return tgt in present
    bad_total = 0
    for sk in skills:
        n = 1
        while os.path.exists(os.path.join(units, f'{sk}-m{n}.txt')):
            files = [l.strip()[len('skills/'):] for l in open(os.path.join(units, f'{sk}-m{n}.txt'), encoding='utf-8')
                     if l.startswith('skills/')]
            present.update(files)
            pages = [f for f in files if os.path.basename(f) not in ('README.md', 'SKILL.md')]
            bad = [(f, l) for f in pages if os.path.exists(os.path.join(gen, f)) for l in links(os.path.join(gen, f))
                   if not ok(f, l)]
            bad_total += len(bad)
            print(f'{sk}-{n}: pages {len(pages)} unresolved links {len(bad)}' + (f' e.g. {bad[:3]}' if bad else ''))
            n += 1
    print('unresolved links total', bad_total)
    sys.exit(1 if bad_total else 0)


if __name__ == '__main__':
    main()
