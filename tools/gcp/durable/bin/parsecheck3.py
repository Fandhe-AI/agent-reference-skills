"""手書きページの bash フェンス内の gcloud コマンドを同梱 gcloud でパース検査する。
使い方: python3 -I parsecheck3.py <g.sh> <root>  結果を OK / UNVERIFIED(プレースホルダーの列挙値) / ERR に分けて全件の件数を出す
parsecheck2 との違い: プレースホルダー値（--project=PROJECT_ID・--organization=ORG_ID・gs:// / *_URI / *_PATH の値）を実在形式に置き換えてから検査し、置き換えた件数を NORM として出す。"""
import re,glob,os,sys,shlex,subprocess,concurrent.futures as cf
G=sys.argv[1]; root=sys.argv[2]
def blocks(t):
  inb=False; buf=[]; lang=''
  for l in t.split('\n'):
    if l.startswith('```'):
      if inb: yield lang,'\n'.join(buf); buf=[]; inb=False
      else: inb=True; lang=l[3:].strip()
    elif inb: buf.append(l)
jobs=[]; skipped=0
for f in sorted(glob.glob(root+'/**/*.md',recursive=True)):
  for lang,b in blocks(open(f).read()):
    if lang not in ('bash','sh','shell',''): continue
    for cmd in re.split(r'\n(?=gcloud )',b.replace('\\\n','')):
      cmd=cmd.strip().split('\n')[0]
      if not cmd.startswith('gcloud '): continue
      if '$' in cmd or '<<' in cmd or '|' in cmd: skipped+=1; continue
      if re.match(r'gcloud (init|auth (application-default )?login)\b',cmd): skipped+=1; continue
      cmd=re.split(r'\s+[12]?>',cmd)[0]
      try: a=shlex.split(cmd)[1:]
      except ValueError: skipped+=1; continue
      jobs.append((os.path.relpath(f,root),cmd,a))
CAPS=r'[A-Z][A-Z0-9_]*'
def norm(a):
  out=[]
  for x in a:
    y=re.sub(r'^(--project=)'+CAPS+'$',r'\1my-project',x)
    y=re.sub(r'^(--(?:organization|folder)=)'+CAPS+'$',r'\g<1>123',y)
    y=re.sub(r'^(--[\w-]*(?:gcs|uri|path)[\w-]*=)'+CAPS+'$',r'\1gs://my-bucket/p/',y)
    y=re.sub(r'^gs://'+CAPS+r'(/.*)?$',lambda m:'gs://my-bucket'+(m.group(1) or ''),y)
    out.append(y)
  return out
NORM=[0]
def run(j):
  a=norm(j[2])
  if a!=j[2]: NORM[0]+=1
  j=(j[0],j[1],a)
  for _ in range(3):
    try: r=subprocess.run(['sh',G]+j[2],capture_output=True,text=True,timeout=120,stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired: return j,'TIMEOUT','TIMEOUT'
    out=(r.stderr+r.stdout)
    if 'ImportError' not in out: break
  return j,out.strip().split('\n')[-1][:220],out
OK=('authenticated account','No such file','Unable to read file','could not find default credentials','Reauthentication','not currently have an active')
res={'OK':0,'UNVERIFIED':0,'ERR':0}
with cf.ThreadPoolExecutor(4) as ex:
  for j,last,out in ex.map(run,jobs):
    if any(k in out for k in OK) and 'Valid choices' not in out and 'unrecognized arguments' not in out: res['OK']+=1; continue
    m=re.search(r'argument (--[\w-]+): Invalid choice: \'([A-Z0-9_]+)\'',out)
    if m and re.fullmatch(r'[A-Z][A-Z0-9_]*',m.group(2)) and m.group(2).lower().replace('_','-') not in out.split('Valid choices are')[-1].lower(): res['UNVERIFIED']+=1; print('UNVERIFIED',j[0],'|',j[1][:140],'\n   ->',m.group(1),m.group(2)); continue
    res['ERR']+=1; print('ERR',j[0],'|',j[1][:150],'\n   ->',last)
print('checked',len(jobs),'skipped(shell vars/pipes)',skipped,res,'NORM',NORM[0])
