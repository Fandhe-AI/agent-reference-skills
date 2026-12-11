"""各オプション節の HPARAM_RANGE / HPARAM_CANDIDATES の例の値を、同じ節の valid range と照合する。"""
import re,glob,sys,math
def parse_range(s):
    m=re.match(r'([\[\(])\s*([^,]+?)\s*,\s*([^\]\)]+?)\s*([\]\)])',s)
    if not m: return None
    def v(x):
        x=x.strip().replace('∞','inf').replace('-inf','-inf')
        try: return float(x)
        except: return None
    lo,hi=v(m.group(2)),v(m.group(3))
    if lo is None or hi is None: return None
    return (m.group(1),lo,hi,m.group(4))
def inside(x,r):
    a,lo,hi,b=r
    ok1 = x>lo if a=='(' else x>=lo
    ok2 = x<hi if b==')' else x<=hi
    return ok1 and ok2
for f in sorted(glob.glob(sys.argv[1]+'/*.md')):
    t=open(f,encoding='utf-8').read()
    secs=re.split(r'(?m)^#### ',t)
    for s in secs:
        name=s.split('\n',1)[0].strip()
        rm=re.search(r'valid range is `([^`]+)`',s)
        if not rm: continue
        r=parse_range(rm.group(1))
        if not r: print('UNPARSED',f.split('/')[-1],name,rm.group(1)); continue
        for m in re.finditer(r'HPARAM_(RANGE|CANDIDATES)\((\[?[^\)\]]*\]?)\)',s):
            vals=[]
            for x in re.findall(r'-?\d+(?:\.\d+)?(?:[eE]-?\d+)?',m.group(2)): vals.append(float(x))
            bad=[x for x in vals if not inside(x,r)]
            if bad: print(f.split('/')[-1],name,m.group(0),'range',rm.group(1),'bad',bad)
