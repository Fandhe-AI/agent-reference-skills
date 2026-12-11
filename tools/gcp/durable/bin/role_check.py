import re,glob,sys
known=set()
for f in glob.glob('skills/*/references/iam/*.md')+glob.glob('_/tools/gcp/out/*/references/iam/*.md'):
    known|=set(re.findall(r'roles/[A-Za-z0-9_.]+[A-Za-z0-9]',open(f,encoding='utf-8').read()))
basic={'roles/owner','roles/editor','roles/viewer','roles/browser'}
for d in sys.argv[1:]:
    for f in sorted(glob.glob(d+'/**/*.md',recursive=True)):
        for i,l in enumerate(open(f,encoding='utf-8'),1):
            for r in re.findall(r'roles/[A-Za-z0-9_.]+[A-Za-z0-9]',l):
                if r not in known and r not in basic and 'Corrected' not in l: print(f'{f}:{i} {r}')
