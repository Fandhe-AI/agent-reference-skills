#!/bin/bash
# args: N:K ...
SS=<SCRATCH>
for p in "$@"; do N=${p%:*}; K=${p#*:}; echo "=== $N r$K"; gh pr view $N --json headRefOid,mergeStateStatus,state -q '.headRefOid[0:9]+" "+.mergeStateStatus+" "+.state'; gh pr checks $N | cut -f1,2 | grep -v 'pass$'; bash $SS/bin/openthreads.sh $N > $SS/rv/pr$N-r$K-latest.txt; python3 -I -c "
import sys,re
s=open(sys.argv[1],errors='replace').read()
print(re.sub(r'<div><a href.*?</div>','',s,flags=re.S))" $SS/rv/pr$N-r$K-latest.txt; done
