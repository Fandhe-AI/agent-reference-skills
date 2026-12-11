#!/bin/bash
# usage: chain.sh SKILL NHAND FIRST LAST
SS=<SCRATCH>
SKILL=$1 NHAND=$2 bash $SS/bin/mkchain.sh $3 $4 >> $SS/chain-$1.log 2>&1
tail -n 15 $SS/chain-$1.log
