import sys,glob,os,re,subprocess,xml.dom.minidom
G,S=sys.argv[1],sys.argv[2]; cats=sys.argv[3:]
tw=sorted(glob.glob(G+'/durable/apimig/final/apimig-twin/*.md'))+sorted(x for x in glob.glob(G+'/durable/apimig/help/**/*',recursive=True) if os.path.isfile(x))
for c in cats:
    d=glob.glob(f'{G}/hand/*/references/{c}')[0]
    pages=sorted(p for p in glob.glob(d+'/*.md') if not p.endswith('README.md'))
    bad=0;nf=0;xb=0;lines=[]
    for p in pages:
        r=subprocess.run(['python3','-I',S+"/apimig/pilotchk/fv2.py",p]+tw,capture_output=True,text=True).stdout
        for l in r.splitlines():
            if l.startswith('NOT VERBATIM') or l.startswith('ADAPTED'): print('  ',os.path.basename(p),l[:160])
            m=re.search(r'fences (\d+) bad (\d+)',l)
            if m: nf+=int(m.group(1)); bad+=int(m.group(2))
            if m and int(m.group(1))==0: print('  NOFENCE',os.path.basename(p))
        t=open(p).read(); lines.append((os.path.basename(p),t.count('\n')))
        for m in re.finditer(r'^```xml\n(.*?)^```',t,re.S|re.M):
            b=m.group(1)
            try: xml.dom.minidom.parseString('<r>'+b+'</r>' if not b.lstrip().startswith('<?xml') else b)
            except Exception as e: xb+=1; print('  XMLBAD',os.path.basename(p),str(e)[:80])
    print(f'{c}: pages {len(pages)} fences {nf} notverbatim {bad} xmlbad {xb} maxlines {max(lines,key=lambda x:x[1])}')
