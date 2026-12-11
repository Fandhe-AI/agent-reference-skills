import json,sys
for p in sys.argv[1:]:
    d=json.load(open(p)); agg={}
    for sk,L in d.items():
        for x in L:
            k='gcloud' if x['cat'] in ('gcloud','commands') else x['cat']
            a=agg.setdefault(k,[0,0,0,0]); a[0]+=1; a[1]+=x['add']; a[2]+=x['rem']; a[3]+=x['dbytes']
    print(p.split('/')[-1], {k:[v[0],v[1],v[2],round(v[3]/1024)] for k,v in sorted(agg.items())})
