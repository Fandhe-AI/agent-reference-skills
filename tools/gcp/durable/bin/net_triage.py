import re, sys, glob
sys.path.insert(0, '_/tools/gcp'); import add_runnable as m
S = sys.argv[1]
rows = [l.rstrip('\n').split('\t') for l in open(S + '/gcp/net-try2.tsv')]
err = [r for r in rows if not r[3].startswith('OK')]
assert len(err) == 118
run = {}
for l in open(S + '/gcp/net-runnable.tsv'):
    fn, c, res = l.rstrip('\n').split('\t'); run.setdefault(fn, {})[' '.join(c.split())] = res
pages = {p.rsplit('/', 1)[1]: p for p in glob.glob('_/tools/gcp/out/gcp-networking/references/gcloud/*/*.md')}
C1 = {}
for i in list(range(7, 17)) + [19, 20, 21, 27, 29, 32, 51, 52, 53, 54, 58, 59] + list(range(91, 100)) + [107, 108, 110, 111, 113, 114, 115, 116]:
    C1[i] = 'none: the example reads a local file that does not exist here (Unable to read file / record file or transaction not found)'
C1[22] = 'none: `--admin-users` is "Required if no account is active" (environment)'
C1[25] = C1[26] = 'none: failure is an artifact of the appended `--project=p` (org-scoped); parses without it'
for i in (41, 42, 43, 44): C1[i] = 'none: artifact of the appended `--project=p`; existing generic FIXES turn `<my-org-number>` into MY_ORG_NUMBER and it parses'
C1[57] = 'none: org-scoped command needs a billing project (environment: billing-project); arguments parse'
for i in (103, 104, 106): C1[i] = 'none: unexpanded `$PROJECT_ID`/`$PROJECT`; existing runnable form quotes the variables and parses with values'
WARNROWS = {1: 'dns-record-sets-changes.md', 2: 'dns-record-sets-changes.md', 3: 'dns-record-sets-changes.md', 23: 'edge-cloud-container-clusters-upgrade.md',
            80: 'network-security-security-profiles-delete.md', 39: 'network-connectivity-transports.md'}
C3FIX = set([28, 30, 31, 37] + list(range(45, 51)) + list(range(63, 72)) + [74, 75, 77, 78] + list(range(81, 91)) + [100, 101, 102, 109, 117, 118])
C4 = {4, 5, 6, 17, 18, 24, 33, 34, 35, 36, 38, 40, 55, 56, 60, 61, 62, 72, 73, 76, 79, 105, 112}
out = open(S + '/gcp/net-examples-triage.tsv', 'w')
out.write('file\texample(100)\tcategory\taction\tverified\n')
cnt = {}
for i, (fn, cmd, c, res) in enumerate(err, 1):
    page = open(pages[fn]).read()
    fixed = m.fix(c, set(), m.file_fixes(pages[fn]))
    rr = run.get(fn, {}).get(' '.join(fixed.split()))
    if i in C1: cat, act, ver = 1, C1[i], ('runnable form OK-auth' if rr == 'OK-auth' else '-')
    elif i in WARNROWS:
        cat = 3; w = m.WARN[WARNROWS[i]]; act = 'WARN: ' + w[:90]; ver = 'WARN present' if w in page else 'WARN MISSING'
    elif i in C3FIX:
        cat = 3; act = 'FILE_FIXES (value from the same page): ' + (fixed[len(cmd):][:120] if fixed != c else '?'); ver = 'runnable ' + str(rr)
    elif i in C4:
        cat = 4
        if i == 105:
            k = [x for x in run.get(fn, {}) if x.endswith('--mesh projects/-/locations/-/meshes/mesh1')]
            act = 'PRE: split the sentence out of the example'; ver = 'runnable ' + (run[fn][k[0]] if k else 'None')
        else:
            act = ('FILE_FIXES/generic FIXES' if fixed != c else '?') + ' -> ' + fixed[:110]; ver = 'runnable ' + str(rr)
            if fn == 'network-connectivity-transports.md':
                w = m.WARN[fn]; ver += '; WARN present (region)' if w in page else '; WARN MISSING'
    else: cat, act, ver = 0, 'UNCLASSIFIED', ''
    cnt[cat] = cnt.get(cat, 0) + 1
    out.write(f'{fn}\t{c[:100]}\t{cat}\t{act}\t{ver}\n')
    if ver not in ('-',) and ('MISSING' in ver or 'None' in ver or (ver.startswith('runnable') and 'OK-auth' not in ver and fn != 'network-connectivity-transports.md')):
        print('CHECK', i, fn, ver, fixed[:160])
    if fn == 'network-connectivity-transports.md' and 'WARN present' not in ver and cat != 3: print('CHECK', i, ver)
print(cnt)
