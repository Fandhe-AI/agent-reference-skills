#!/usr/bin/env python3
"""構造検査。使い方: python -I check_gcp_skills.py <skills_root> <glob 例: gcp-*> [--expect-prefix 'Google Cloud (GCP)']
検査: frontmatter 3 キー / description 400 字以内 / 先頭 160 字に disambiguator / 禁止 lead word / 旧名併記 /
references の source: と fenced code / source: の .md.txt 残存 / スキルルート外へ出る相対リンク。
先頭 160 字の意味（主用途）は機械判定不可。description-optimizer の出力を人が確認する。"""
import sys, re, glob, os
root, pat = sys.argv[1], sys.argv[2]
prefix = sys.argv[sys.argv.index('--expect-prefix')+1] if '--expect-prefix' in sys.argv else None
BANNED_LEAD = ['Lambda', 'Workers', 'Storage', 'Queue', 'IAM', 'Functions']
OLD = {'Vertex AI':'Agent Platform','Cloud Functions':'Cloud Run functions','Dataplex Universal Catalog':'Knowledge Catalog'}
# 公式の設計ガイドがほぼ散文だけで借用元のコードも無いため、fenced code の必須を外すスキル
# （ユーザー決定 2026-11-30。理由は各スキルの SKILL.md と CLAUDE.md に明記）
NO_CODE_OK = {'gcp-architecture'}
err = 0
def bad(m):
    global err; err += 1; print('NG', m)
def fm(text):
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    return (m.group(1), text[m.end():]) if m else (None, text)
for d in sorted(glob.glob(os.path.join(root, pat))):
    if not os.path.isdir(d): continue
    name = os.path.basename(d)
    sk = os.path.join(d, 'SKILL.md')
    if not os.path.exists(sk): bad(f'{name}: SKILL.md なし'); continue
    f, _ = fm(open(sk, encoding='utf-8').read())
    if f is None: bad(f'{name}: frontmatter なし'); continue
    keys = re.findall(r'^([A-Za-z-]+):', f, re.M)
    if sorted(set(keys)) != ['description', 'name', 'user-invocable']: bad(f'{name}: frontmatter キー {sorted(set(keys))}')
    m = re.search(r'^description:\s*>?\s*\n?(.*?)(?=^\S|\Z)', f, re.S | re.M)
    desc = re.sub(r'\s+', ' ', m.group(1)).strip() if m else ''
    if not desc: bad(f'{name}: description 空')
    if len(desc) > 400: bad(f'{name}: description {len(desc)} 字 > 400')
    if prefix and not desc.startswith(prefix): bad(f'{name}: description の先頭が {prefix!r} でない')
    for w in BANNED_LEAD:
        if re.match(r'\s*' + w + r'\b', desc): bad(f'{name}: 禁止 lead word {w}')
    for old, new in OLD.items():
        if old in desc and new not in desc: bad(f'{name}: 旧名 {old} のみで新名 {new} なし')
    for p in glob.glob(os.path.join(d, '**', '*.md'), recursive=True):
        rel = os.path.relpath(p, d); t = open(p, encoding='utf-8').read()
        if os.path.basename(p) in ('README.md', 'SKILL.md'): continue
        if rel.split(os.sep)[0] in ('references', 'samples', 'scripts'):
            ff, body = fm(t)
            if ff is None or 'source:' not in ff: bad(f'{rel}: source: なし')
            elif '.md.txt' in ff: bad(f'{rel}: source: に .md.txt 残存')
            if name not in NO_CODE_OK and '```' not in body and '~~~' not in body: bad(f'{rel}: fenced code block なし')
        for link in re.findall(r'\]\(([^)#\s]+)', t):
            if link.startswith(('http', 'mailto')): continue
            tgt = os.path.normpath(os.path.join(os.path.dirname(p), link))
            if not tgt.startswith(d + os.sep) and tgt != d: bad(f'{rel}: ルート外リンク {link}')
print('skills checked:', len(glob.glob(os.path.join(root, pat))), 'findings:', err)
sys.exit(1 if err else 0)
