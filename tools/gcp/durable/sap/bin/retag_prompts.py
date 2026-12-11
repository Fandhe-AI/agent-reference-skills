"""decisions.md 8: twin のプロンプト付きコマンド（`# ` root / `$ ` user / `> ` SAP adm）だけから成る
bash フェンスの言語タグを `console` に付け替える。本文（フェンスの中身）は変えない。

判定: フェンス内の「コマンド行」（空行と、前行が `\\` で終わる継続行を除く行）がすべてプロンプト始まり。
bash のコメント行と区別がつかない `# 説明文` だけのブロックは、`# ` の後が英小文字・`/`・`.` で
始まるコマンドらしい語（例: `# pcs`, `# crm`, `# /usr/sap/...`）のときだけプロンプトとみなす。
usage: python3 -I retag_prompts.py [--apply] <hand-skill-dir>...   （_/tools/gcp から実行）
"""
import os
import re
import sys

PROMPT = re.compile(r'^(?:\$ |> |# (?=[a-z/._~]))')


def blocks(lines):
    i = 0
    while i < len(lines):
        m = re.match(r'^( *)```(bash|sh|shell)\s*$', lines[i])
        if m:
            ind = m.group(1)
            j = i + 1
            while j < len(lines) and lines[j] != ind + '```':
                j += 1
            yield i, j, ind
            i = j + 1
        else:
            i += 1


def is_prompt_block(body):
    cmd, prev_cont = [], False
    for l in body:
        s = l.rstrip()
        if not s.strip():
            prev_cont = False
            continue
        if not prev_cont:
            cmd.append(s.lstrip())
        prev_cont = s.endswith('\\')
    return bool(cmd) and all(PROMPT.match(c) for c in cmd)


def main():
    apply = '--apply' in sys.argv
    roots = [a for a in sys.argv[1:] if a != '--apply']
    total = 0
    for root in roots:
        for dp, _, fs in os.walk(root):
            for f in sorted(fs):
                if not f.endswith('.md') or f == 'README.md':
                    continue
                p = os.path.join(dp, f)
                L = open(p, encoding='utf-8').read().split('\n')
                hits = []
                for i, j, ind in blocks(L):
                    body = [l[len(ind):] if l.startswith(ind) else l for l in L[i + 1:j]]
                    if is_prompt_block(body):
                        hits.append(i)
                if hits:
                    total += len(hits)
                    print(f'{p}: {len(hits)}')
                    if apply:
                        for i in hits:
                            L[i] = re.sub(r'```(bash|sh|shell)', '```console', L[i])
                        open(p, 'w', encoding='utf-8').write('\n'.join(L))
    print('blocks', total, 'applied' if apply else '(dry run)')


main()
