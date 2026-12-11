import os, sys, collections
H, cmdsf = sys.argv[1:3]
cmds = {l.strip() for l in open(cmdsf) if l.strip()}
groups = ['dataflow','dataproc','metastore','composer','datastream','datapipelines','data-fusion','orchestration-pipelines']
tot = collections.Counter()
for g in groups:
    row = []
    for tr in ('ga','beta','alpha'):
        base = os.path.join(H, g) if tr == 'ga' else os.path.join(H, tr, g)
        nc = ng = vis = 0
        if os.path.isdir(base):
            for r, ds, fs in os.walk(base):
                for f in fs:
                    rel = os.path.relpath(os.path.join(r, f), base).split(os.sep)
                    full = 'gcloud ' + ('' if tr == 'ga' else tr + ' ') + g + ('' if rel == ['GROUP'] else ' ' + ' '.join(rel if rel[-1] != 'GROUP' else rel[:-1]))
                    if f == 'GROUP': ng += 1
                    else:
                        nc += 1
                        if full in cmds: vis += 1
        row.append(f'{tr}: cmds={nc} (visible {vis}) groups={ng}')
        tot[tr, 'c'] += nc; tot[tr, 'v'] += vis; tot[tr, 'g'] += ng
    print(g, ' | '.join(row))
for tr in ('ga','beta','alpha'): print('TOTAL', tr, 'cmds', tot[tr,'c'], 'visible', tot[tr,'v'], 'groups', tot[tr,'g'])
