O='_/tools/gcp/out/gcp-bigquery/references/'
def rd(g): return open(O+g,encoding='utf-8').read()
E=[]
def inline(g,old,new,note):
    assert rd(g).count(old)==1,(g,old); E.append((g,old,new,note))
def noteonly(g,note): E.append((g,None,None,note))
def fence(g,anchor,reps,adapted,note):
    t=rd(g); assert t.count(anchor)==1,(g,anchor)
    i=t.index(anchor); s=t.rindex('```',0,i); s=t.rindex('\n',0,s)+1; e=t.index('```',i)
    pre=t[:s].rstrip('\n').rsplit('\n',1)[-1]
    assert not pre.startswith('Adapted'),(g,anchor)
    old=t[s:e]; assert t.count(old)==1; new=old
    for a,b in reps:
        assert new.count(a)==1,(g,a); new=new.replace(a,b)
    E.append((g,old,"Adapted (not in the official docs): "+adapted+"\n\n"+new,note))
P='bigqueryml-sql/'
fence(P+'correlation.md',"  [, dimension_cols => DIMENSION_COLS, ]",[("  [, dimension_cols => DIMENSION_COLS, ]","  [, dimension_cols => DIMENSION_COLS ]")],
  "the trailing comma inside `[, dimension_cols => DIMENSION_COLS, ]` is removed, as in the other optional arguments.",
  "- Corrected from the official docs: the syntax writes `[, dimension_cols => DIMENSION_COLS, ]` with a trailing comma; it is written `[, dimension_cols => DIMENSION_COLS ]` like `[, method => METHOD ]`.")
fence(P+'validate-data-drift.md',"    [, NUM_VALUES_HISTOGRAM_BUCKETS AS num_values_histogram_buckets,]",[("    [, NUM_VALUES_HISTOGRAM_BUCKETS AS num_values_histogram_buckets,]","    [, NUM_VALUES_HISTOGRAM_BUCKETS AS num_values_histogram_buckets]")],
  "the trailing comma inside `[, NUM_VALUES_HISTOGRAM_BUCKETS AS num_values_histogram_buckets,]` is removed, as in the other `STRUCT` fields.",
  "- Corrected from the official docs: the syntax writes `[, NUM_VALUES_HISTOGRAM_BUCKETS AS num_values_histogram_buckets,]` with a trailing comma; it is written without it like the other `STRUCT` fields.")
g=P+'tfdv-describe.md'; t=rd(g); assert t.count("- `BYTE`\n")==3
for i,anchor in enumerate(["- `BOOL`\n- `BYTE`\n- `DATE`\n- `DATETIME`\n- `TIME`\n- `TIMESTAMP`\n- `ARRAY<STRUCT<INT64, FLOAT64>>`","- `STRUCT` columns that contain any of the following types:\n  - Numeric types\n  - `STRING`\n  - `BOOL`\n  - `BYTE`\n","- `ARRAY` columns that contain any of the following types:\n  - Numeric types\n  - `STRING`\n  - `BOOL`\n  - `BYTE`\n"]):
    assert t.count(anchor)==1,anchor
    E.append((g,anchor,anchor.replace("`BYTE`","`BYTES`"),"- Corrected from the official docs: the lists of supported input column types name `BYTE`; the GoogleSQL type is `BYTES`." if i==0 else None))
fence('googlesql-functions/functions-reference.md',"CREATE `other_project`.other_dataset.other_function(x INT64, y INT64)",[("CREATE `other_project`.other_dataset.other_function(x INT64, y INT64)","CREATE FUNCTION `other_project`.other_dataset.other_function(x INT64, y INT64)")],
  "the `FUNCTION` keyword, which `CREATE` requires for a persistent UDF, is added.",
  "- Corrected from the official docs: the example that calls a persistent UDF from a different project writes `CREATE` followed by the function name without the `FUNCTION` keyword; it is written `CREATE FUNCTION`.")
gp='_/tools/gcp/gen_sqlref.py'; t=open(gp,encoding='utf-8').read()
j=t.index('\n]\n',t.index('SQL_FIXES = ['))
t=t[:j+1]+''.join('    (%r,\n     %r,\n     %r,\n     %r),\n'%x for x in E)+t[j+1:]
open(gp,'w',encoding='utf-8').write(t); print('entries',len(E))
