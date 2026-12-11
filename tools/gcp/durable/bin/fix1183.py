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
for pg in ['decode-image.md','predict.md']:
    g=P+pg
    fence(g,"AS (SELECT ML.DECODE_IMAGE(data) AS decoded_image",[("AS (SELECT ML.DECODE_IMAGE(data) AS decoded_image","AS (SELECT uri, ML.DECODE_IMAGE(data) AS decoded_image")],
      "the table also keeps the `uri` column, which the inference query selects.",
      "- Corrected from the official docs: the decoded images tables in the examples that write `ML.DECODE_IMAGE` results to a table keep only `decoded_image`, but the inference queries select `uri`; the tables also keep `uri`. The resize example also lacks the comma after `ML.DECODE_IMAGE(data)` in `ML.RESIZE_IMAGE`, which is added.")
    fence(g,"AS (SELECT ML.RESIZE_IMAGE(ML.DECODE_IMAGE(data) 480, 480, FALSE) AS decoded_image",[("AS (SELECT ML.RESIZE_IMAGE(ML.DECODE_IMAGE(data) 480, 480, FALSE) AS decoded_image","AS (SELECT uri, ML.RESIZE_IMAGE(ML.DECODE_IMAGE(data), 480, 480, FALSE) AS decoded_image")],
      "the missing comma after `ML.DECODE_IMAGE(data)` is added, and the table also keeps the `uri` column, which the inference query selects.",None)
    fence(g,"ML.DECODE_IMAGE(my_dataset.my_object_table.data)",[("(SELECT uri, ML.RESIZE_IMAGE(ML.DECODE_IMAGE(my_dataset.my_object_table.data)","(SELECT object_table.uri, ML.RESIZE_IMAGE(ML.DECODE_IMAGE(object_table.data)"),("      my_dataset.image_description.description AS f_txt","      image_description.description AS f_txt")],
      "the columns are qualified with the table names used in `FROM` and `JOIN` (`object_table`, `image_description`), and `uri` is qualified because both tables have it.",
      "- Corrected from the official docs: the example that joins the object table with `my_dataset.image_description` qualifies the image column as `my_dataset.my_object_table.data` although the `FROM` clause reads `my_dataset.object_table`, and selects the unqualified `uri` that both joined tables have; the columns are qualified as `object_table.uri`, `object_table.data` and `image_description.description`.")
g=P+'create-wnd-models.md'
noteonly(g,"- Conflicting official statements: the `HIDDEN_UNITS` section says that the middle number of the array defines the latent space and that the number of layers must be odd, which describes autoencoder models (`create-autoencoder.md`); the same section gives the Wide-and-Deep examples `[256, 128, 64]` and the two-layer candidate `struct([8, 16])`. These two statements match the autoencoder page and are not confirmed for Wide-and-Deep models; the examples in this section, including the two-layer candidate, are the forms the source gives.")
g=P+'entity-feature-time.md'
fence(g,"   { TABLE `PROJECT_ID.DATASET.ENTITY_TIME_TABLE_NAME` | (ENTITY_TIME_QUERY_STATEMENT) },",[("(ENTITY_TIME_QUERY_STATEMENT) },","(ENTITY_TIME_QUERY_STATEMENT) }")],
  "the comma after the second argument is removed, because each optional argument starts with its own comma.",
  "- Corrected from the official docs: the syntax ends the second argument with a comma and then starts each optional argument with `[, ...]`, which gives a doubled or trailing comma; the comma after the second argument is removed (the `ML.FEATURES_AT_TIME` syntax in `feature-time.md` has the same form without it).")
fence(g,"CREATE OR REPLACE\n  `mydataset.mymodel` OPTIONS (WARM_START = TRUE)",[("CREATE OR REPLACE\n","CREATE OR REPLACE MODEL\n")],
  "the `MODEL` keyword, which `CREATE OR REPLACE` requires, is added.",
  "- Corrected from the official docs: the retraining example writes `CREATE OR REPLACE` followed by the model name without the `MODEL` keyword; it is written `CREATE OR REPLACE MODEL`.")
g=P+'feature-time.md'
fence(g,"CREATE OR REPLACE\n  `mydataset.mymodel` OPTIONS (WARM_START = TRUE)",[("CREATE OR REPLACE\n","CREATE OR REPLACE MODEL\n")],
  "the `MODEL` keyword, which `CREATE OR REPLACE` requires, is added.",
  "- Corrected from the official docs: the retraining example writes `CREATE OR REPLACE` followed by the model name without the `MODEL` keyword; it is written `CREATE OR REPLACE MODEL`.")
g=P+'describe-data.md'; t=rd(g); assert t.count("- `BYTE`\n")==4
E.append((g,"- `BYTE`\n- `DATE`\n- `DATETIME`\n- `TIME`\n- `TIMESTAMP`\n- `ARRAY<STRUCT<INT64, FLOAT64>>`","- `BYTES`\n- `DATE`\n- `DATETIME`\n- `TIME`\n- `TIMESTAMP`\n- `ARRAY<STRUCT<INT64, FLOAT64>>`",
  "- Corrected from the official docs: the lists of supported input column types name `BYTE`; the GoogleSQL type is `BYTES`."))
assert t.count("- `BYTE`\n- `DATE`\n- `DATETIME`\n- `TIME`\n- `TIMESTAMP`\n- `ARRAY<STRUCT<INT64, FLOAT64>>`")==1
t2=t.replace("- `BYTE`\n- `DATE`\n- `DATETIME`\n- `TIME`\n- `TIMESTAMP`\n- `ARRAY<STRUCT<INT64, FLOAT64>>`","X",1)
assert t2.count("  - `BYTE`\n")==3
# 入れ子の 3 箇所は 1 項目ずつ置換する（count==1 を満たすよう前後の行で区別する）
for anchor in ["return the same statistics as `STRING` columns:\n  - `BOOL`\n  - `BYTE`\n","- `STRUCT` columns that contain any of the following types:\n  - Numeric types\n  - `STRING`\n  - `BOOL`\n  - `BYTE`\n","- `ARRAY` columns that contain any of the following types:\n  - Numeric types\n  - `STRING`\n  - `BOOL`\n  - `BYTE`\n"]:
    assert t.count(anchor)==1,anchor; E.append((g,anchor,anchor.replace("  - `BYTE`\n","  - `BYTES`\n"),None))
g=P+'detect-anomalies.md'
inline(g,"- `time_series_timestamp`: a `STRING` value that contains the timestamp column","- `time_series_timestamp`: a `TIMESTAMP` value that contains the timestamp column",
  "- Corrected from the official docs: the `ARIMA_PLUS` output describes `time_series_timestamp` and `time_series_data` as `STRING` values and then says the columns have the types `TIMESTAMP` and `FLOAT64`; they are written as `TIMESTAMP` and `FLOAT64` values (the `AI.DETECT_ANOMALIES` page also gives `TIMESTAMP`).")
inline(g,"- `time_series_data`: a `STRING` value that contains the data column","- `time_series_data`: a `FLOAT64` value that contains the data column",None)
noteonly(P+'evaluate.md',"- Conflicting official statements: for `ARIMA_PLUS` and `ARIMA_PLUS_XREG` models with `perform_aggregation` set to `FALSE`, `time_series_timestamp_col`, `time_series_data_col` and `forecasted_time_series_data_col` are described as `STRING` values while their name and type are inherited from the `CREATE MODEL` options; the `STRING` type is not confirmed (`ML.DETECT_ANOMALIES` gives `TIMESTAMP` and `FLOAT64` for the same columns).")
g=P+'create.md'
fence(g,"    [, NUM_TRIALS = int64_value, ]",[("    [, NUM_TRIALS = int64_value, ]","    [, NUM_TRIALS = int64_value ]")],
  "the trailing comma inside `[, NUM_TRIALS = int64_value, ]` is removed, as in the other options.",
  "- Corrected from the official docs: the syntax writes `[, NUM_TRIALS = int64_value, ]` with a trailing comma; it is written `[, NUM_TRIALS = int64_value ]` like the other options.")
inline(g,"[ARIMA_PLUS_XREG](create-multivariate-time-series.md#horizon) |\n| HORIZON","[ARIMA_PLUS_XREG](create-multivariate-time-series.md#time_series_id_col) |\n| HORIZON",
  "- Corrected from the official docs: the `TIME_SERIES_ID_COL` row links its `ARIMA_PLUS_XREG` entry to the `HORIZON` section; it links to `TIME_SERIES_ID_COL`.")
assert rd(g).count("region = region")>=1
noteonly(g,"- Corrected from the official docs: the query `SELECT * FROM bigquery-public-data.ml_datasets.holidays_and_events_for_forecasting WHERE region = region`, given for seeing the holidays of a region, compares the column with itself and returns every region; write a region code string on the right side, such as `region = 'US'`.")
gp='_/tools/gcp/gen_sqlref.py'; t=open(gp,encoding='utf-8').read()
j=t.index('\n]\n',t.index('SQL_FIXES = ['))
t=t[:j+1]+''.join('    (%r,\n     %r,\n     %r,\n     %r),\n'%x for x in E)+t[j+1:]
open(gp,'w',encoding='utf-8').write(t); print('entries',len(E))
