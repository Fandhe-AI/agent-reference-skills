import re,sys,subprocess,os,shlex
sys.path.insert(0,'_/tools/gcp'); import add_runnable as m
G=os.environ['G']; D='_/tools/gcp/out/gcp-compute/references/gcloud/'
import glob
for line in open(sys.argv[1]):
    fn,cmd=line.rstrip('\n').split('\t')
    f=glob.glob(D+'*/'+fn)[0]; s=open(f).read()
    mm=re.search(r'^### '+re.escape(cmd)+r'\n\n```text\n(.*?)\n```',s,re.S|re.M); body=mm.group(1)
    ex=re.search(r'^EXAMPLES\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)',body,re.S|re.M)
    for c,b in m.parse_examples(ex.group(1)):
        if not c.startswith(cmd): continue
        try: toks=shlex.split(c)
        except Exception as e: print(fn,'SHLEX',e); continue
        r=subprocess.run([G]+toks[1:]+['--project=p'],capture_output=True,text=True,timeout=60)
        err=[l for l in r.stderr.split('\n') if l.startswith('ERROR')]
        print(fn,'|',c[:90],'|',(err[0][:200] if err else 'OK/other'))
