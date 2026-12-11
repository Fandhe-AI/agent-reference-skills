"""分割 PR のブランチ上の gcp-bigquery SQL 変換ページを、ブランチに実在するページだけをリンク先にして作り直す。
使い方（リポジトリルートで）: sqlref_branch.py <branch のスキルディレクトリ>
- 実在しないページへのリンクは公式 URL のまま（gen_sqlref.py --present）。全ページ揃えば生成物 out と同一
- 各 SQL グループの README は、実在しないページの行を落とす（関数索引の行は gen_sqlref が公式 URL に置き換え済み）"""
import os, re, sys, subprocess, shutil, tempfile
sk = sys.argv[1].rstrip('/')
S = '<SCRATCH>/gcp'
G = ['bigqueryml-sql', 'bq-cli', 'dataform-cli', 'googlesql-functions', 'googlesql-syntax', 'graph-gql', 'information-schema', 'legacy-sql']
refs = os.path.join(sk, 'references')
present = sorted(f'{g}/{f}' for g in G if os.path.isdir(os.path.join(refs, g))
                 for f in os.listdir(os.path.join(refs, g)) if f.endswith('.md') and f != 'README.md')
if not present:
    print('sqlref_branch: no SQL pages'); sys.exit(0)
tmp = tempfile.mkdtemp(dir=os.path.dirname(S))
pf = os.path.join(tmp, 'present.txt'); open(pf, 'w').write('\n'.join(present) + '\n')
subprocess.run([sys.executable, '-I', '_/tools/gcp/gen_sqlref.py', f'{S}/bigquery-tools/ref-out', f'{S}/sqlref-html',
                os.path.join(tmp, 'o'), '--present', pf], check=True, stdout=subprocess.DEVNULL)
gen = os.path.join(tmp, 'o', 'references')
pset = set(present); changed = 0
for rel in present:
    a, b = os.path.join(gen, rel), os.path.join(refs, rel)
    if open(a, 'rb').read() != open(b, 'rb').read():
        shutil.copyfile(a, b); changed += 1
for g in G:
    if not os.path.isdir(os.path.join(refs, g)):
        continue
    out = []
    for line in open(os.path.join(gen, g, 'README.md'), encoding='utf-8').read().split('\n'):
        m = re.search(r'\]\(\./([^)#]+)(#[^)]*)?\)', line)
        if line.startswith('|') and m and f'{g}/{m.group(1)}' not in pset:
            continue
        out.append(line)
    dst = os.path.join(refs, g, 'README.md'); new = '\n'.join(out)
    if not os.path.exists(dst) or open(dst, encoding='utf-8').read() != new:
        open(dst, 'w', encoding='utf-8').write(new); changed += 1
shutil.rmtree(tmp)
print(f'sqlref_branch: present {len(present)} / changed {changed}')
