"""Usage: python3 -I mapsnap.py <product_map.py> <group_map.py> <data dir> -> TSV kind\tname\tskill（IAM の P、Discovery の解決結果（P → D の順、skill_for_api と同じ）、gcloud の M）。ファイルを exec するだけで import しない"""
import sys
pm, gm, data = sys.argv[1:]
ns = {}; exec(open(pm, encoding="utf-8").read(), ns)
ng = {}; exec(open(gm, encoding="utf-8").read(), ng)
P, D, M = ns["P"], ns["D"], ng["M"]
api = sorted({l.split('.')[0] for l in open(f'{data}/discovery_names.txt')})
for k in sorted(P): print(f"iam\t{k}\t{P[k]}")
for k in sorted(D): print(f"disc-d\t{k}\t{D[k]}")
for k in api: print(f"api\t{k}\t{P.get(k) or D.get(k)}")
for k in sorted(M): print(f"gcloud\t{k}\t{M[k]}")
