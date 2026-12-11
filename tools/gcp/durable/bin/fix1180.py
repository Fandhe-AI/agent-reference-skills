import re
O='_/tools/gcp/out/gcp-bigquery/references/'
A='Adapted (not in the official docs): '
def rd(g): return open(O+g,encoding='utf-8').read()
E=[]
def fences_with(g, needle):
    t=rd(g); out=[]; pos=0
    for m in re.finditer(r'(?m)^```[^\n]*\n.*?^```',t,re.S):
        if needle in m.group(0): out.append(m.group(0)[:-3])
    return out
def fixfence(g, old, edits, adapted, note):
    assert rd(g).count(old)==1,(g,old[:60])
    new=old
    for a,b in edits:
        assert new.count(a)==1,(g,a); new=new.replace(a,b)
    E.append((g,old,A+adapted+'\n\n'+new,note))
def noteonly(g,note): E.append((g,None,None,note))
B='bigqueryml-sql/'
# 1 CREATE (OR REPLACE)
fs=fences_with(B+'create-contribution-analysis.md','CREATE (OR REPLACE) MODEL'); assert len(fs)==3,len(fs)
for k,f in enumerate(fs):
    fixfence(B+'create-contribution-analysis.md',f,[('CREATE (OR REPLACE) MODEL','CREATE OR REPLACE MODEL')],
        "`CREATE (OR REPLACE) MODEL` is written `CREATE OR REPLACE MODEL`, as in the syntax of this page.",
        f"- Corrected from the official docs: example {k+1} of the contribution analysis examples writes `CREATE (OR REPLACE) MODEL`, which is not valid SQL; the syntax is `CREATE MODEL` or `CREATE OR REPLACE MODEL`, so `CREATE OR REPLACE MODEL` is used.")
# 2 ONE_HOT_ENCODING quote
for g in ['create-boosted-tree.md','create-glm.md']:
    fs=fences_with(B+g,"'ONE_HOT_ENCODING`"); assert len(fs)==1
    fixfence(B+g,fs[0],[("'ONE_HOT_ENCODING`","'ONE_HOT_ENCODING'")],
        "the closing backtick of `'ONE_HOT_ENCODING'` is replaced with a single quote.",
        "- Corrected from the official docs: the syntax list writes `CATEGORY_ENCODING_METHOD` value `ONE_HOT_ENCODING` with an opening single quote and a closing backtick; it is written `'ONE_HOT_ENCODING'`, as in the `CATEGORY_ENCODING_METHOD` section.")
# 3 kmeans comma
fs=fences_with(B+'create-kmeans.md',"MODEL_TYPE = { 'KMEANS' },"); assert len(fs)==1
fixfence(B+'create-kmeans.md',fs[0],[("MODEL_TYPE = { 'KMEANS' },\n","MODEL_TYPE = { 'KMEANS' }\n")],
    "the trailing comma after `MODEL_TYPE = { 'KMEANS' }` is removed, because each following option starts with `[,`.",
    "- Corrected from the official docs: the syntax list ends `MODEL_TYPE = { 'KMEANS' }` with a comma although each following option begins with `[,`, which would expand to `,,`; the trailing comma is removed.")
noteonly(B+'create-kmeans.md',"- Corrected from the official docs: the \"Train a k-means model\" example says the default `distance_type` value is `euclidean_distance`; the `DISTANCE_TYPE` values are `'EUCLIDEAN'` and `'COSINE'`, and the default is `'EUCLIDEAN'`.")
# 4 fractions
for g in ['create-boosted-tree.md','create-dnn-models.md','create-glm.md','create-matrix-factorization.md','create-wnd-models.md','create-random-forest.md']:
    assert rd(B+g).count("`20.00` for `DATA_SPLIT_EVAL_FRACTION`")>=1,g
    noteonly(B+g,"- Corrected from the official docs: the `DATA_SPLIT_EVAL_FRACTION` and `DATA_SPLIT_TEST_FRACTION` sections give `20.00` and `8.0` as values for a training dataset of 72%; the options are fractions (`1 - eval_fraction - test_fraction`, default `0.2`), so those values are `0.20` and `0.08`.")
# 5 HPARAM_TUNING_OBJECTIVES
for g in ['create-kmeans.md','create-matrix-factorization.md','create-glm.md','create.md','create-wnd-models.md','create-random-forest.md','create-autoencoder.md','create-boosted-tree.md','create-dnn-models.md']:
    extra=" The syntax list also writes the value without quotes (`{ MEAN_SQUARED_ERROR | ... }`)." if g=='create-autoencoder.md' else ""
    noteonly(B+g,"- Conflicting official statements: the syntax writes `HPARAM_TUNING_OBJECTIVES` as a single string value, but the hyperparameter tuning examples on the model pages (for example `create-kmeans.md`, `create-glm.md` and `create-dnn-models.md`) pass a one-element array such as `HPARAM_TUNING_OBJECTIVES=['ROC_AUC']`; only one objective is supported. Use the one-element array form of the examples."+extra)
# 6 DNN latent space
noteonly(B+'create-dnn-models.md',"- Conflicting official statements: the `HIDDEN_UNITS` section says that the middle number of the array defines the latent space and that the number of layers must be odd, which describes autoencoder models (`create-autoencoder.md`); the same section gives the DNN examples `[256, 128, 64]` and the two-layer candidate `struct([8, 16])`. For DNN models, the odd-layer and latent-space statements are not stated elsewhere in the DNN page and are treated as copied from the autoencoder page.")
# 7 GLM label values
noteonly(B+'create-glm.md',"- Corrected from the official docs: the class weights example says \"The label columns are `label1`, `label2`, and `label3`\"; these are the class labels (values) of the one label column, as `CLASS_WEIGHTS` takes `(label, weight)` pairs and `INPUT_LABEL_COLS` names a single label column.")
g='_/tools/gcp/gen_sqlref.py'; t=open(g,encoding='utf-8').read()
j=t.index('\n]\n',t.index('SQL_FIXES = ['))
t=t[:j+1]+''.join('    (%r,\n     %r,\n     %r,\n     %r),\n'%x for x in E)+t[j+1:]
open(g,'w',encoding='utf-8').write(t); print('entries',len(E))
