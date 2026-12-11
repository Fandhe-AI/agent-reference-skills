import re
O='_/tools/gcp/out/gcp-bigquery/references/'
A='Adapted (not in the official docs): '
def rd(g): return open(O+g,encoding='utf-8').read()
E=[]
def fence(g, anchor, edits, adapted, note, indent=''):
    t=rd(g); i=t.index(anchor); s=t.rindex('```',0,i); s=t.rindex('\n',0,s)+1
    e=t.index('```',i); old=t[s:e]
    assert t.count(old)==1,(g,anchor)
    new=old
    for a,b in edits:
        assert new.count(a)==1,(g,a); new=new.replace(a,b)
    new=indent+A+adapted+'\n\n'+new
    E.append((g,old,new,note))
def inline(g, old, new, note):
    assert rd(g).count(old)==1,(g,old); E.append((g,old,new,note))
def noteonly(g,note): E.append((g,None,None,note))
REND="- Corrected from the official docs (rendering): the page's HTML writes `{raw}` unescaped inside `<code>`, so the rendered page and its Markdown twin show `{shown}`; the type is restored from the HTML source."
# comma fixes
for g,fn in [('bigqueryml-sql/ai-generate-text.md','AI.GENERATE_TEXT'),('bigqueryml-sql/generate-text.md','ML.GENERATE_TEXT')]:
    fence(g,"    TABLE `mydataset.dogs`\n      STRUCT(",[("    TABLE `mydataset.dogs`\n","    TABLE `mydataset.dogs`,\n")],
          "a comma is added between the `TABLE` argument and the `STRUCT` argument.",
          f"- Corrected from the official docs: the visual content analysis example (`mydataset.dogs`) has no comma between the `TABLE` and `STRUCT` arguments of `{fn}`; the comma is added.")
    fence(g,"      `mydataset.classify_model`\n        TABLE `mydataset.documents`",[("      `mydataset.classify_model`\n","      `mydataset.classify_model`,\n"),("        TABLE `mydataset.documents`\n","        TABLE `mydataset.documents`,\n")],
          "commas are added between the `MODEL`, `TABLE` and `STRUCT` arguments.",
          f"- Corrected from the official docs: the document classification example (`mydataset.documents`) has no commas between the `MODEL`, `TABLE` and `STRUCT` arguments of `{fn}`; the commas are added.")
fence('bigqueryml-sql/ai-if.md',"natural disaster: ', body)\n    max_error_ratio => 0.05);",[("natural disaster: ', body)\n    max_error_ratio","natural disaster: ', body),\n    max_error_ratio")],
      "a comma is added before `max_error_ratio`.",
      "- Corrected from the official docs: the \"handle inference errors\" example has no comma between the prompt argument and `max_error_ratio => 0.05` of `AI.IF`; the comma is added.")
fence('bigqueryml-sql/ai-generate-text.md','"response_schema": {\'type\'',[("{'type': 'OBJECT', 'properties': {'city_name': {'type': 'STRING'}, 'temperature': {'type': 'INTEGER'}}}",'{"type": "OBJECT", "properties": {"city_name": {"type": "STRING"}, "temperature": {"type": "INTEGER"}}}')],
      "the `response_schema` keys and values use double quotes, because `MODEL_PARAMS` must be a JSON-formatted string.",
      "- Corrected from the official docs: the structured output example writes `response_schema` with single-quoted keys and values, which is not valid JSON; `MODEL_PARAMS` must be a JSON-formatted string, so double quotes are used.")
fence('bigqueryml-sql/ai-generate.md',"  name NOT NULL STRING,",[("  '''\n  name NOT NULL STRING,","  output_schema => '''\n  name STRING NOT NULL,"),("  ''' AS output_schema","  '''")],
      "the field is written `name STRING NOT NULL` (name, type, then `NOT NULL`, as the argument description says), and the schema is passed as the named argument `output_schema =>` of the syntax.",
      "- Corrected from the official docs: the output schema example writes `name NOT NULL STRING` and `''' AS output_schema`; the argument description gives the order name, data type, optional `NOT NULL`, and `AI.GENERATE` takes `output_schema => 'OUTPUT_SCHEMA'`, so the example uses `name STRING NOT NULL` and the named argument.", indent='  ')
fence('bigqueryml-sql/generate-table.md',"  name NOT NULL STRING,",[("  name NOT NULL STRING,","  name STRING NOT NULL,")],
      "the field is written `name STRING NOT NULL` (name, type, then `NOT NULL`, as the argument description says).",
      "- Corrected from the official docs: the output schema example writes `name NOT NULL STRING`; the argument description gives the order name, data type, optional `NOT NULL`, so the example uses `name STRING NOT NULL`.", indent='  ')
# rendering losses
inline('bigqueryml-sql/ai-generate-text.md',"- `STOP_SEQUENCES`: an `ARRAY` value","- `STOP_SEQUENCES`: an `ARRAY<STRING>` value",REND.format(raw='ARRAY<STRING>',shown='ARRAY')+" (`STOP_SEQUENCES` for object tables)")
inline('bigqueryml-sql/ai-generate-text.md',"- `SAFETY_SETTINGS`: an `ARRAY>` value","- `SAFETY_SETTINGS`: an `ARRAY<STRUCT<STRING AS category, STRING AS threshold>>` value",REND.format(raw='ARRAY<STRUCT<STRING AS category, STRING AS threshold>>',shown='ARRAY>')+" (`SAFETY_SETTINGS` for object tables)")
inline('information-schema/routine-options.md',"| `library` | `ARRAY` |","| `library` | `ARRAY<STRING>` |",REND.format(raw='ARRAY<STRING>',shown='ARRAY')+" (`library`)")
inline('information-schema/routine-options.md',"| `data_governance_type` | `DataGovernanceType` |","| `data_governance_type` | `DataGovernanceType<STRING>` |",REND.format(raw='DataGovernanceType<STRING>',shown='DataGovernanceType')+" (`data_governance_type`; the type name is as the source writes it)")
inline('googlesql-syntax/data-definition-language-2.md',"| `lexical_search_columns` | `ARRAY` |","| `lexical_search_columns` | `ARRAY<STRING>` |",REND.format(raw='ARRAY<STRING>',shown='ARRAY')+" (`lexical_search_columns`)")
for o,n in [("| `(name: string, query?: AContextable)` |","| `(name: string, query?: AContextable<string>)` |"),
            ("| `(name: string, queries?: Contextable)` |","| `(name: string, queries?: Contextable<ICommonContext, string \\| string[]>)` |"),
            ("| `(name: string, queryOrConfig?: Contextable | ITableConfig)` |","| `(name: string, queryOrConfig?: Contextable<ITableContext, string> \\| ITableConfig)` |")]:
    inline('dataform-cli/dataform-core-reference.md',o,n,REND.format(raw=n.split('`')[1].replace('\\|','|'),shown=o.split('`')[1]))
# notes only
noteonly('bigqueryml-sql/ai-predict.md',"- The Output section says `AI.PREDICT` returns \"the columns from the training table or query result\"; the predictions are made for the second argument (`PREDICTION_TABLE` / `PREDICTION_QUERY`), so the returned input columns are read as those of the prediction table or query result. The source does not say this explicitly.")
for fn in ['AI.GENERATE','AI.GENERATE_INT','AI.GENERATE_DOUBLE','AI.GENERATE_BOOL']:
    g='bigqueryml-sql/'+fn.lower().replace('_','-').replace('.','-')+'.md'
    noteonly(g,f"- The Provisioned Throughput steps refer to \"the remote model that you reference in the `{fn}` function\", but `{fn}` takes no model argument: it sends the request to the Gemini model given by `endpoint` (or the default model) through `connection_id`. Select that Gemini model when purchasing; the source does not state which region to select for this function.")
g='_/tools/gcp/gen_sqlref.py'; t=open(g,encoding='utf-8').read()
j=t.index('\n]\n',t.index('SQL_FIXES = ['))
t=t[:j+1]+''.join('    (%r,\n     %r,\n     %r,\n     %r),\n'%x for x in E)+t[j+1:]
open(g,'w',encoding='utf-8').write(t); print('entries',len(E))
