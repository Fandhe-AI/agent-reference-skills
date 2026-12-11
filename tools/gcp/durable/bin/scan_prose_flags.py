import re,glob,sys,json,collections
root=sys.argv[1]
gw={'--project','--format','--quiet','--verbosity','--help','--account','--billing-project','--configuration','--flags-file','--flatten','--impersonate-service-account','--log-http','--trace-token','--user-output-enabled','--access-token-file','--filter','--limit','--page-size','--sort-by','--uri','--async'}
out=[]
for f in sorted(glob.glob(root+'/references/gcloud/**/*.md',recursive=True)):
    if f.endswith('README.md'): continue
    s=open(f).read()
    # all GA flags across the page (any GA command) for "other command" references
    blocks=list(re.finditer(r'^### (gcloud (?!alpha |beta )[^\n]+)\n\n```text\n(.*?)\n```',s,re.S|re.M))
    alt=set()
    for m in re.finditer(r'^### (gcloud (?:alpha|beta) [^\n]+)\n\n```text\n(.*?)\n```',s,re.S|re.M):
        alt|=set(re.findall(r'^\s+(?:\[)?(--(?:\[no-\])?[a-z0-9][a-z0-9-]*)',m.group(2),re.M))
    for m in blocks:
        cmd,body=m.group(1),m.group(2)
        defined=set()
        for d in re.findall(r'^ {5,7}(--(?:\[no-\])?[a-z0-9][a-z0-9-]*)',body,re.M):
            defined.add(d.replace('[no-]','')); 
        syn=body.split('\nDESCRIPTION')[0]
        defined|=set(x.replace('[no-]','') for x in re.findall(r'(--(?:\[no-\])?[a-z0-9][a-z0-9-]*)',syn))
        for ln in body.split('\n'):
            t=ln.strip()
            if t.startswith('$') or t.startswith('gcloud ') : continue
            if re.match(r'^ {4,}\S',ln) and ('gcloud ' in ln): continue
            for fl in re.findall(r'(?<![\w-])(--[a-z0-9][a-z0-9-]*[a-z0-9])',ln):
                b=fl[5:] if fl.startswith('--no-') else None
                if fl in defined or fl in gw or (b and '--'+b in defined): continue
                out.append((f.split('/')[-1],cmd,fl,'ALT' if fl in alt or fl.replace('[no-]','') in alt else '',t[:110]))
seen=set()
for o in out:
    k=o[:3]
    if k in seen: continue
    seen.add(k); print(' | '.join(o))
