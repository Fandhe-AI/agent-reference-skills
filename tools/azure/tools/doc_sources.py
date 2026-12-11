"""Classify Learn pages by source repo license tier.
Usage: python3 -I doc_sources.py META_TXT PUBLIC_REPOS_TSV > doc_sources.tsv
META_TXT lines: path|http|effective_url|original_content_git_url|gitcommit
Tier 1 = public mirror with explicit license; 2 = no public mirror found; 3 = needs decision."""
import sys, re
pub = {}
for l in open(sys.argv[2], encoding='utf-8'):
    f = l.rstrip('\n').split('\t')
    if len(f) >= 2: pub[f[0]] = f[1]
DECIDE = {'entra-docs': 'LICENSE file MIT; README/ThirdPartyNotices say CC-BY-4.0 docs + MIT code'}
print('learn_path\teffective_url\tsource_repo\tpublic_mirror\tlicense\ttier\tnote')
for l in open(sys.argv[1], encoding='utf-8'):
    p = l.rstrip('\n').split('|')
    if len(p) < 5 or p[1] != '200': 
        print(f'{p[0]}\t\t\t\t\t-\tHTTP {p[1] if len(p)>1 else "?"}'); continue
    m = re.match(r'https://github.com/MicrosoftDocs/([^/]+)/', p[3])
    repo = m.group(1) if m else ''
    base = repo[:-3] if repo.endswith('-pr') else repo
    lic = pub.get(base, '')
    if base in DECIDE: tier, note = '3', DECIDE[base]
    elif lic and lic != 'none': tier, note = '1', ''
    else: tier, note = '2', 'no public mirror in MicrosoftDocs public repo list'
    print(f'{p[0]}\t{p[2]}\t{repo}\t{base if lic else "-"}\t{lic or "-"}\t{tier}\t{note}')
