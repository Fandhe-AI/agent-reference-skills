import sys,re,textwrap,difflib
page,twin,line=sys.argv[1],sys.argv[2],int(sys.argv[3])
L=open(page).read().split('\n')
# find fence containing line
s=line-1
while not L[s].startswith('```'): s-=1
e=s+1
while not L[e].startswith('```'): e+=1
blk=L[s+1:e]
tw=open(twin).read().split('\n')
# find twin fence whose dedented body best matches
best=(0,None)
i=0
while i<len(tw):
    m=re.match(r'^(\s*)```',tw[i])
    if m:
        ind=len(m.group(1)); j=i+1
        while j<len(tw) and not re.match(r'^\s*```',tw[j]): j+=1
        body=[x[ind:] if x[:ind].strip()=='' else x for x in tw[i+1:j]]
        r=difflib.SequenceMatcher(None,blk,body).ratio()
        if r>best[0]: best=(r,(i+1,body))
        i=j+1
    else: i+=1
r,(ln,body)=best
print('page fence',s+1,'-',e+1,'best twin fence at',ln,'ratio',round(r,3))
for d in difflib.unified_diff(body,blk,'twin','page',lineterm='',n=1): print(d)
