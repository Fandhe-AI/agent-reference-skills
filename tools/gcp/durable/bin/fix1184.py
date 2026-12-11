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
g=P+'evaluate.md'
for k,anc in enumerate(["      [TASK_TYPE AS task_type]\n      [, MAX_OUTPUT_TOKENS AS max_output_tokens]\n      [, TEMPERATURE AS temperature]\n      [, TOP_P AS top_k])"]):
    pass
t=rd(g); import re
idx=[m.start() for m in re.finditer(re.escape("[, TOP_P AS top_k])"),t)]; assert len(idx)==3
for n,i in enumerate(idx):
    s=t.rindex('```',0,i); s=t.rindex('\n',0,s)+1; e=t.index('```',i); fo=t[s:e]
    c=s
    while t.count(t[c:e])>1: c=t.rindex('\n',0,c-1)+1
    pre=t[c:s]; old=t[c:e]; assert t.count(old)==1 and len(pre)<400,(n,pre)
    E.append((g,old,pre+"Adapted (not in the official docs): `TOP_P` is passed as `top_p`, not `top_k`.\n\n"+fo.replace("[, TOP_P AS top_k])","[, TOP_P AS top_p])"),
      "- Corrected from the official docs: the generative model syntax blocks pass `TOP_P AS top_k`, while the argument list describes `TOP_P` as the `FLOAT64` top-p value and the last syntax block writes `TOP_P AS top_p`; they are written `TOP_P AS top_p`." if n==0 else None))
g=P+'explain-predict.md'
fence(g,"  [MAX_OUTPUT_TOKENS AS max_output_tokens]\n  [, TOP_K_FEATURES AS top_k_features]",[("  [MAX_OUTPUT_TOKENS AS max_output_tokens]\n  [, TOP_K_FEATURES AS top_k_features]","  [TOP_K_FEATURES AS top_k_features]")],
  "the `MAX_OUTPUT_TOKENS` field, which the arguments of `ML.EXPLAIN_PREDICT` don't define, is removed.",
  "- Corrected from the official docs: the syntax includes `[MAX_OUTPUT_TOKENS AS max_output_tokens]`, a text generation option that the argument list of `ML.EXPLAIN_PREDICT` doesn't describe; it is removed, and `TOP_K_FEATURES` is the first field.")
noteonly(g,"- Conflicting official statements: `predicted_<label_column_name>` is described as a `STRING` value for both regression and classification models, while `prediction_value` for regression models is a `FLOAT64` value that contains the same value; for classification models `prediction_value` is described as an `INT` or `STRING` value that contains a logit, which is a number. The output types of these two columns are not confirmed.")
g=P+'forecast.md'
fence(g,"# ARIMA_PLUS models:",[("    STRUCT(\n      [, HORIZON AS horizon]","    STRUCT(\n      [HORIZON AS horizon]")],
  "the first `STRUCT` field is written `[HORIZON AS horizon]` without a leading comma, as in the `ARIMA_PLUS_XREG` syntax.",
  "- Corrected from the official docs: the `ARIMA_PLUS` syntax starts the `STRUCT` with `[, HORIZON AS horizon]`, which gives `STRUCT(, ...)`; it is written `[HORIZON AS horizon]` like the `ARIMA_PLUS_XREG` syntax.")
g=P+'ai-generate-embedding.md'
for n,(anc,a,b) in enumerate([("    [, TASK_TYPE AS task_type]\n    [, OUTPUT_DIMENSIONALITY AS output_dimensionality])","    [, TASK_TYPE AS task_type]","    [TASK_TYPE AS task_type]"),
    ("# Syntax for standard tables","    [, OUTPUT_DIMENSIONALITY AS output_dimensionality])","    [OUTPUT_DIMENSIONALITY AS output_dimensionality])"),
    ("# Syntax for object tables","    [, START_SECOND AS start_second]","    [START_SECOND AS start_second]")]):
    fence(g,anc,[(a,b)],"the first `STRUCT` field is written without a leading comma.",
      "- Corrected from the official docs: several syntax blocks start the `STRUCT` with a field that begins with a comma (for example `[, TASK_TYPE AS task_type]`), which gives `STRUCT(, ...)`; the first field is written without the comma." if n==0 else None)
noteonly(P+'explain-forecast.md',"- Conflicting official statements: `holiday_effect` is defined as the sum of the maximum positive individual holiday effect and the minimum negative individual holiday effect, while the `holiday_effect_holiday_name` description says `holiday_effect` is the sum of all `holiday_effect_holiday_name` values. The two differ when several holidays have effects of the same sign; the source does not say which one applies.")
noteonly(P+'generate-embedding.md',"- Conflicting official statements: for matrix factorization models, `ml_generate_embedding_result` is said to contain the feature weights and also the intercept as the last value, while its number of dimensions is said to equal `NUM_FACTORS`; with the intercept appended the length would be `NUM_FACTORS + 1`. The source does not say which one is right.")
inline(P+'generate-table.md',"- All columns specified in the `output_response` argument.","- All columns specified in the `output_schema` argument.",
  "- Corrected from the official docs: the output section refers to the `output_response` argument, which the syntax and argument list don't define; the argument is `output_schema`.")
gp='_/tools/gcp/gen_sqlref.py'; t=open(gp,encoding='utf-8').read()
j=t.index('\n]\n',t.index('SQL_FIXES = ['))
t=t[:j+1]+''.join('    (%r,\n     %r,\n     %r,\n     %r),\n'%x for x in E)+t[j+1:]
open(gp,'w',encoding='utf-8').write(t); print('entries',len(E))
