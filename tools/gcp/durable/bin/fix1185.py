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
g=P+'predict.md'
fence(g,"  { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }\n  STRUCT(\n    [THRESHOLD AS threshold]",
  [("  { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }\n  STRUCT(\n","  { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }\n  [, STRUCT(\n"),("    [, TRIAL_ID AS trial_id])\n)","    [, TRIAL_ID AS trial_id])]\n)")],
  "the `STRUCT` argument is written as an optional argument that starts with a comma, `[, STRUCT(...)]`.",
  "- Corrected from the official docs: the syntax has no comma between the table or query argument and `STRUCT(...)`, and shows `STRUCT` as required although the examples on this page call `ML.PREDICT` without it; it is written `[, STRUCT(...)]`.")
inline(g,"- `predicted_<label_column_name>`: a `STRING` value that contains the predicted value of the label.","- `predicted_<label_column_name>`: a numeric value that contains the predicted value of the label.",
  "- Corrected from the official docs: for regression models `predicted_<label_column_name>` is described as a `STRING` value; it is a numeric value (the `AI.PREDICT` page says the predicted numerical values have the same data type as the label column, and `ML.EXPLAIN_PREDICT` gives the raw regression prediction as `FLOAT64`).")
inline(g,"- The `predicted_<label_column_name>_probs`: a `FLOAT64` value that contains the probability for each class label,","- The `predicted_<label_column_name>_probs`: an `ARRAY<STRUCT>` value that contains the probability for each class label,",
  "- Corrected from the official docs: for multiclass classification models `predicted_<label_column_name>_probs` is described as a `FLOAT64` value that contains the probability for each class label; it is an `ARRAY<STRUCT>` value, as for binary-class models (the `AI.PREDICT` page gives `ARRAY<STRUCT<label STRING, prob FLOAT64>>`).")
noteonly(g,"- Conflicting official statements: `principal_component_<index>` (PCA) and `latent_col_<index>` (autoencoder) are described as `INT64` values, but projections onto principal components and latent space dimensions are real numbers, not integers. The source gives no other type for these columns; don't rely on `INT64`.")
fence(P+'recommend.md',"  [, { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }]\n  [, STRUCT(TRIAL_ID AS trial_id)])",
  [("  MODEL `PROJECT_ID.DATASET.MODEL_NAME`,\n  [, { TABLE","  MODEL `PROJECT_ID.DATASET.MODEL_NAME`\n  [, { TABLE")],
  "the comma after the model argument is removed, because each optional argument starts with its own comma.",
  "- Corrected from the official docs: the syntax ends the `MODEL` argument with a comma and then starts each optional argument with `[, ...]`, which gives a doubled or trailing comma; the comma after the model argument is removed.")
fence(P+'process-document.md',"   [, PROCESS_OPTIONS => ( JSON 'PROCESS_OPTIONS')]",
  [("(QUERY_STATEMENT) },\n   [, PROCESS_OPTIONS","(QUERY_STATEMENT) }\n   [, PROCESS_OPTIONS")],
  "the comma after the table or query argument is removed, because the optional argument starts with its own comma.",
  "- Corrected from the official docs: the syntax ends the table or query argument with a comma and then writes `[, PROCESS_OPTIONS => ...]`, which gives a doubled or trailing comma; the comma before the optional argument is removed.")
inline(P+'polynomial-expand.md',"`ML.POLYNOMIAL_EXPAND` returns a `STRUCT<STRING>` value that contain all","`ML.POLYNOMIAL_EXPAND` returns a `STRUCT` value that contain all",
  "- Corrected from the official docs: the output is described as a `STRUCT<STRING>` value, but its fields are polynomial combinations of numerical input features, so they are numbers, not strings (the quoted values in the JSON-formatted example output don't mean `STRING`); it is written as a `STRUCT` value. The source does not give the field type.")
gp='_/tools/gcp/gen_sqlref.py'; t=open(gp,encoding='utf-8').read()
j=t.index('\n]\n',t.index('SQL_FIXES = ['))
t=t[:j+1]+''.join('    (%r,\n     %r,\n     %r,\n     %r),\n'%x for x in E)+t[j+1:]
open(gp,'w',encoding='utf-8').write(t); print('entries',len(E))
