"""usage: python3 -I borrow.py <sel.tsv> -> fence 無しの選定ページごとに、同じスキル・同じ製品で fence を持つ選定ページ（fence 数の多い順に 3 件、同じカテゴリを先に）"""
import sys, csv
rows = list(csv.DictReader(open(sys.argv[1]), delimiter="\t"))
print("skill\tcategory\tpage\tlines\tcandidates")
for r in rows:
    if r["fences"] != "0": continue
    c = [x for x in rows if x["skill"] == r["skill"] and x["product"] == r["product"] and x["fences"] != "0"]
    c.sort(key=lambda x: (x["category"] != r["category"], -int(x["fences"])))
    s = ", ".join(f"{x['path'][9:]}({x['fences']}{'' if x['category']==r['category'] else ' @' + x['category']})" for x in c[:3]) or "(候補なし)"
    print(f"{r['skill']}\t{r['category']}\t{r['path'][9:]}\t{r['lines']}\t{s}")
