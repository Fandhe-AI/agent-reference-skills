"""手書きページの bash フェンス内の gcloud コマンドを同梱 gcloud でパース検査する。
使い方: python3 -I parsecheck.py <g.sh> <root>  --project / --region / --location の大文字プレースホルダーは実在しうる値に置換する。結果を OK / UNVERIFIED(プレースホルダーの列挙値) / ERR に分けて全件の件数を出す"""
import re,glob,os,sys,shlex,subprocess,concurrent.futures as cf
G=sys.argv[1]; root=sys.argv[2]
def blocks(t):
  inb=False; buf=[]; lang=''
  for l in t.split('\n'):
    if l.startswith('```'):
      if inb: yield lang,'\n'.join(buf); buf=[]; inb=False
      else: inb=True; lang=l[3:].strip()
    elif inb: buf.append(l)
# --project / --region / --location の値が大文字のプレースホルダーのとき実在しうる値に置き換える
# （gcloud は不正な project 名・region を引数の解析より前に弾き、フラグの誤りを隠すため）
PH=re.compile(r'[A-Z][A-Z0-9_]*')
SUB={'--project':'my-project','--region':'us-central1','--location':'us-central1'}
def subst(a):
  out=[]; i=0
  while i<len(a):
    x=a[i]; k,eq,v=x.partition('=')
    if k in SUB and eq and PH.fullmatch(v): out.append(k+'='+SUB[k])
    elif x in SUB and i+1<len(a) and PH.fullmatch(a[i+1]): out+= [x,SUB[x]]; i+=1
    else: out.append(x)
    i+=1
  return out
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
      a=subst(a)
      jobs.append((os.path.relpath(f,root),cmd,a))
def run(j):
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
print('checked',len(jobs),'skipped(shell vars/pipes)',skipped,res)
