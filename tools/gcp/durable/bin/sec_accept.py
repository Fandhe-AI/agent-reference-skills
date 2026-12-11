"""受け入れ検査: try_all の ERR / SHLEX 行（sec-try2.tsv）をトリアージ・WARN・runnable form と突き合わせる。使い方: sec_accept.py <S>"""
import sys, glob, re, importlib.util
S = sys.argv[1]
sp = importlib.util.spec_from_file_location('ar', '_/tools/gcp/add_runnable.py'); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
pages = {p.rsplit('/', 1)[1]: open(p).read() for p in glob.glob('_/tools/gcp/out/gcp-security/references/gcloud/*/*.md')}
tri = [l.rstrip('\n').split('\t') for l in open(S + '/gcp/sec-examples-triage.tsv')][1:370]
run = {}
for l in open(S + '/gcp/sec-run2.tsv'):
    fn, c, r = l.rstrip('\n').split('\t'); run[(fn, c)] = r
for l in open(S + '/gcp/sec-run2-np.tsv'):
    fn, c, r = l.rstrip('\n').split('\t'); run[(fn, c)] = 'NP ' + r
CAT12 = re.compile(r'OK-auth|Failed to find attribute \[(project|organization|policy)\]|PROJECT_ID|IAP_IAM_RESOURCE|File is empty|crashed \(AttributeError\)|not a properly formatted|Expecting None')
errs = [l.rstrip('\n').split('\t') for l in open(S + '/gcp/sec-try2.tsv') if not l.rstrip('\n').split('\t')[3].startswith('OK')]
assert len(errs) == len(tri) == 369, (len(errs), len(tri))
bad = 0; how = {}
for (fn, cmd, c, res), t in zip(sorted(errs, key=lambda x: (x[0], x[2])), sorted(tri, key=lambda x: (x[0], x[1]))):
    assert fn == t[0] and c[:100] == t[1], (fn, t[0], c[:60], t[1][:60])
    cat = int(t[2]); warn = m.WARN.get(fn)
    if cat in (1, 2): k = 'cat%d' % cat
    elif warn and ('- ' + warn + '.') in pages[fn] and 'FILE_FIXES' not in t[3] and 'PRE' not in t[3]: k = 'WARN'
    else:
        ff = m.file_fixes(fn); pre = m.PRE.get(fn)
        cc = c
        if pre:
            for o, n in pre[0]: cc = cc.replace(o, n)
            cc = re.split(r'\s+\S+:\s+\$ ', cc)[0] if '$ gcloud' in cc else cc
            cc = cc.replace(' List all findings under organization 123456 across all sources and location=eu: $ gcloud scc findings list 123456 --location=eu', '')
        fixed = ' '.join(m.fix(cc, set(), ff).split())
        r = run.get((fn, fixed))
        if r is None:
            r = next((v for (f2, c2), v in run.items() if f2 == fn and c2.startswith(fixed[:90])), None)
        k = 'fixed:' + ('OK' if r and CAT12.search(r) else 'BAD ' + str(r)[:120] + ' :: ' + fixed[:120])
        if not k.startswith('fixed:OK'): bad += 1
    how[k.split(' ')[0]] = how.get(k.split(' ')[0], 0) + 1
    if 'BAD' in k: print(fn, k)
print(how, 'bad', bad)
