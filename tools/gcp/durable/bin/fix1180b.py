import re,glob
O='_/tools/gcp/out/gcp-bigquery/references/'
A='Adapted (not in the official docs): '
def rd(g): return open(O+g,encoding='utf-8').read()
E=[]
# contribution analysis example 1 (out already has the Adapted line from the earlier fix; SQL_FIXES runs in order, so match the post-fix text)
g='bigqueryml-sql/create-contribution-analysis.md'
old="Adapted (not in the official docs): `CREATE (OR REPLACE) MODEL` is written `CREATE OR REPLACE MODEL`, as in the syntax of this page.\n\n```sql\nCREATE OR REPLACE MODEL `myproject.mydataset.ca_model`\n  OPTIONS(\n    MODEL_TYPE = 'CONTRIBUTION_ANALYSIS',\n    CONTRIBUTION_METRIC = 'SUM(house_price)',"
assert rd(g).count(old)==1
new=old.replace("as in the syntax of this page.","as in the syntax of this page; the input query selects only the columns that the options reference, as the `query_statement` section requires.")
E.append((g,old,new,None))
old2="SELECT * FROM mydataset.house_sales WHERE state = 'WA';"
assert rd(g).count(old2)==1
E.append((g,old2,"SELECT house_price, city, floor_space, dataset_type\nFROM mydataset.house_sales WHERE state = 'WA';","- Corrected from the official docs: example 1 selects `SELECT *` from `mydataset.house_sales`, which also returns `state` and any other columns; the `query_statement` section says the input must contain exactly the columns referenced in `CONTRIBUTION_METRIC`, `DIMENSION_ID_COLS` and `IS_TEST_COL`, so the example selects `house_price`, `city`, `floor_space` and `dataset_type`."))
# hparam values outside valid range
def parse_range(s):
    m=re.match(r'([\[\(])\s*([^,]+?)\s*,\s*([^\]\)]+?)\s*([\]\)])',s)
    v=lambda x: float(x.strip().replace('∞','inf'))
    return (m.group(1),v(m.group(2)),v(m.group(3)),m.group(4))
def inside(x,r):
    a,lo,hi,b=r
    return (x>lo if a=='(' else x>=lo) and (x<hi if b==')' else x<=hi)
for f in sorted(glob.glob(O+'bigqueryml-sql/*.md')):
    t=open(f,encoding='utf-8').read(); items=[]
    for s in re.split(r'(?m)^#### ',t):
        rm=re.search(r'valid range is `([^`]+)`',s)
        if not rm: continue
        r=parse_range(rm.group(1))
        for m in re.finditer(r'`(\w+) = HPARAM_(?:RANGE|CANDIDATES)\((\[?[^\)\]]*\]?)\)`',s):
            vals=[float(x) for x in re.findall(r'-?\d+(?:\.\d+)?',m.group(2))]
            bad=[x for x in vals if not inside(x,r)]
            if bad:
                items.append(f"`{m.group(0)[1:-1]}` (valid range `{rm.group(1)}`)")
    if items:
        g=f[len(O):]
        E.append((g,None,None,"- Conflicting official statements: these hyperparameter tuning examples include values outside the valid range that the same option section gives: "+"; ".join(items)+". Keep `HPARAM_RANGE` bounds and `HPARAM_CANDIDATES` values inside the stated valid range."))
        print(g,len(items))
g='_/tools/gcp/gen_sqlref.py'; t=open(g,encoding='utf-8').read()
j=t.index('\n]\n',t.index('SQL_FIXES = ['))
t=t[:j+1]+''.join('    (%r,\n     %r,\n     %r,\n     %r),\n'%x for x in E)+t[j+1:]
open(g,'w',encoding='utf-8').write(t); print('entries',len(E))
