O='_/tools/gcp/out/gcp-bigquery/references/'
def rd(g): return open(O+g,encoding='utf-8').read()
E=[]
def inline(g,old,new,note):
    assert rd(g).count(old)==1,(g,old); E.append((g,old,new,note))
def noteonly(g,note): E.append((g,None,None,note))
T='bigqueryml-sql/create-remote-model-tuned.md'; TS='bigqueryml-sql/create-time-series.md'; MV='bigqueryml-sql/create-multivariate-time-series.md'
inline(T,"`SELECT AS hint AS prompt, label FROM mydataset.mytable`","`SELECT hint AS prompt, label FROM mydataset.mytable`",
 "- Corrected from the official docs: the `prompt_column` and `label_column` alias examples are written `SELECT AS hint AS prompt, label ...` and `SELECT AS prompt, feature AS label ...`, which are not valid GoogleSQL; the extra `AS` after `SELECT` is removed.")
inline(T,"`SELECT AS prompt, feature AS label FROM mydataset.mytable`","`SELECT prompt, feature AS label FROM mydataset.mytable`",None)
inline(T,"  The first <var translate=\"no\">n</var> rows are used as evaluation data","  The last <var translate=\"no\">n</var> rows are used as evaluation data",
 "- Corrected from the official docs: the `SEQ` description under `DATA_SPLIT_METHOD` says the first n rows (sorted smallest to largest) are used as evaluation data, but the next sentence (rows smaller than the threshold are training data), the `DATA_SPLIT_COL` section and the other model pages say the last n rows; \"first\" is changed to \"last\". Here n is the number of rows that corresponds to the `DATA_SPLIT_EVAL_FRACTION` fraction.")
noteonly(T,"- Conflicting official statements: the `MAX_ITERATIONS` description says that for Gemini models the default is the number of rows in the input data (one epoch), but its Arguments give a default of `300`. The source does not say which models the `300` default applies to.")
fs=rd(TS)
old="        training_data AS (SELECT * FROM `mydataset`.timeseries_data`),"
assert fs.count(old)==1
i=fs.index(old); s=fs.rindex('```',0,i); s=fs.rindex('\n',0,s)+1; e=fs.index('```',i); fo=fs[s:e]
E.append((TS,fo,"Adapted (not in the official docs): the table name is written `` `mydataset.timeseries_data` `` with one pair of backticks.\n\n"+fo.replace(old,"        training_data AS (SELECT * FROM `mydataset.timeseries_data`),"),
 "- Corrected from the official docs: the custom holiday example writes ``FROM `mydataset`.timeseries_data` ``, whose backticks do not match; it is written ``FROM `mydataset.timeseries_data` ``."))
inline(TS,"[`HIERACHICAL_TIME_SERIES_ID_COLS`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-time-series#hierachical_time_series_id_cols) option",
 "[`HIERARCHICAL_TIME_SERIES_COLS`](#hierarchical_time_series_cols) option",
 "- Corrected from the official docs: the hierarchical time series section names the option `HIERACHICAL_TIME_SERIES_ID_COLS` and links to an anchor that does not exist; the option in the syntax and its section is `HIERARCHICAL_TIME_SERIES_COLS`.")
t=rd(TS); assert t.count("A `FLOAT_64` value")==2
E.append((TS,"A `FLOAT_64` value greater than or equal to","A `FLOAT64` value greater than or equal to",
 "- Corrected from the official docs: the `FORECAST_LIMIT_LOWER_BOUND` and `FORECAST_LIMIT_UPPER_BOUND` arguments are given the type `FLOAT_64`; the GoogleSQL type is `FLOAT64`."))
E.append((TS,"A `FLOAT_64` value less than or equal to","A `FLOAT64` value less than or equal to",None))
RN="- Corrected from the official docs: the query `SELECT * FROM bigquery-public-data.ml_datasets.holidays_and_events_for_forecasting WHERE region = region`, given for seeing the holidays of a region, compares the column with itself and returns every region; write a region code string on the right side, such as `region = 'US'`."
assert rd(TS).count("region = region")==2 and rd(MV).count("region = region")>=1
noteonly(TS,RN); noteonly(MV,RN)
noteonly('bigqueryml-sql/create-tensorflow.md',"- Corrected from the official docs: the list of functions that don't support TensorFlow models names `ML.CONFUSION` and `ML.FEATURE`, which are not BigQuery ML function names. `ML.CONFUSION` is read as `ML.CONFUSION_MATRIX`; `ML.FEATURE` matches no single function (`ML.FEATURE_INFO` and `ML.FEATURE_IMPORTANCE` both exist), and the source does not say which one is meant.")
g='_/tools/gcp/gen_sqlref.py'; t=open(g,encoding='utf-8').read()
j=t.index('\n]\n',t.index('SQL_FIXES = ['))
t=t[:j+1]+''.join('    (%r,\n     %r,\n     %r,\n     %r),\n'%x for x in E)+t[j+1:]
open(g,'w',encoding='utf-8').write(t); print('entries',len(E))
