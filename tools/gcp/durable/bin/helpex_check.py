"""生成 gcloud ページの help（text フェンス）内の `$ gcloud` 例を継続行を結合して取り出し、同梱 gcloud でパース検査する。
使い方: python3 -I helpex_check.py <g1.sh> <root>。core/project 未設定で止まるものは OK 扱い"""
import re,glob,os,sys,shlex,subprocess,concurrent.futures as cf
G=sys.argv[1]; root=sys.argv[2]
jobs=[]; skipped=[]
for f in sorted(glob.glob(root+'/**/*.md',recursive=True)):
  inb=False; lang=''; lines=[]
  for l in open(f).read().split('\n'):
    if l.startswith('```'):
      if inb:
        i=0; sec=''
        while i<len(lines):
          if re.match(r'[A-Z][A-Z ]+$',lines[i]): sec=lines[i]
          m=re.match(r'\s*\$ (gcloud .*)',lines[i]) if sec=='EXAMPLES' else None
          if m:
            cmd=m.group(1)
            while cmd.endswith('\\') and i+1<len(lines):
              i+=1; cmd=cmd[:-1]+' '+lines[i].strip()
            cmd=cmd.strip()
            try: a=shlex.split(cmd)[1:]; jobs.append((os.path.relpath(f,root),cmd,a))
            except ValueError as e: skipped.append((os.path.relpath(f,root),cmd,str(e)))
          i+=1
        inb=False; lines=[]
      else: inb=True; lang=l[3:].strip()
    elif inb and lang=='text': lines.append(l)
def run(j):
  if j[2][:1] in (['components'],['config']): return j,'SKIP',''
  try: r=subprocess.run(['sh',G]+j[2],capture_output=True,text=True,timeout=120,stdin=subprocess.DEVNULL)
  except subprocess.TimeoutExpired: return j,'TIMEOUT',''
  out=r.stderr+r.stdout
  if r.returncode==0 or 'core/project' in out or re.search(r'PERMISSION_DENIED|not currently have an active account|credential|Reauthentication|You do not currently have|NOT_FOUND|INVALID_ARGUMENT',out): return j,'OK',''
  e=[x for x in out.split('\n') if x.startswith('ERROR')]
  return j,'ERR',(e[0] if e else out.strip().split('\n')[-1])[:300]
res=list(cf.ThreadPoolExecutor(8).map(run,jobs))
c={}
for j,s,m in res:
  c[s]=c.get(s,0)+1
  if s!='OK': print(s,j[0],'|',j[1][:250],'\n   ->',m)
for f,cmd,e in skipped: print('UNPARSEABLE',f,'|',cmd[:200],'->',e)
print('checked',len(jobs),'unparseable',len(skipped),c)
