#!/usr/bin/env python3
"""GoogleSQL / INFORMATION_SCHEMA / bq CLI / Dataform CLI のリファレンスを Markdown twin から機械変換する。

使い方: python3 -I gen_sqlref.py <twin_dir> <html_dir> <out_skill_dir> [--only <name,...>] [--fetched YYYY-MM-DD] [--write <file>] [--existing <references dir>]
  twin_dir: fetch_guides.sh の出力（<path を __ で連結>.md）
  html_dir: 同名の .html（docs.cloud.google.com のレンダリング済みページ。結果表の罫線の照合用）
  out_skill_dir: 例 _/tools/gcp/out/gcp-bigquery（references/<group>/ に書く）

変換（本文はこれ以外 verbatim）:
  1. 見出しを 1 段下げ、テンプレートの `## Signature / Usage` 配下に入れる（H6 は太字行）
  2. インデントのコードブロックと fence を、HTML の <pre> と順に照合し、一致したものを fence にして
     本文を HTML 側から取る（twin は結果表の罫線の `-` の連続を 3 個に潰している）
  3. docs.cloud.google.com の同じリファレンス群へのリンクは、アンカーが生成ページの見出しに
     実在するときだけローカルの相対リンクにする（それ以外は公式 URL のまま）
  4. LIMIT 行を超えるページは元の H2 境界（足りなければ H3）で <name>-<n>.md に分割する
"""
import html as H
import json
import os
import re
import sys

LIMIT = 2500
args = sys.argv[1:]
TW, HT, OUT = (args + ['', '', ''])[:3]  # import 時（検査スクリプトから）は空
ONLY = set(args[args.index('--only') + 1].split(',')) if '--only' in args else None
FETCHED = args[args.index('--fetched') + 1] if '--fetched' in args else '2026-11-19'
BASE = 'https://docs.cloud.google.com/'
# 分割 PR の途中: --present <file>（"<group>/<file>.md" を 1 行ずつ）を渡すと、そこに無いページへのリンクは
# 公式 URL のまま残し、Related の他パートへのリンクも実在するものだけにする（全ページ揃えば通常の出力と同じ）
PRESENT = (set(open(args[args.index('--present') + 1], encoding='utf-8').read().split())
           if '--present' in args else None)


# レビュー等で直す箇所（生成物やブランチを直接直すと、次の生成・分割 PR の作り直しで消えるため、必ずここに書く）。
# ('<group>/<file>.md', 置換前の文字列（1 回だけ出現）, 置換後, Notes に足す 1 行（'- ' 始まり）)
# 公式例を直すときは置換後の文字列にフェンス直前の `Adapted (not in the official docs): ...` 行を含める
# 公式の GoogleSQL 例は先頭行が `#GoogleSQL` だが、方言を選ぶ接頭辞として文書化されているのは `#standardSQL` / `#legacySQL` のみ
# （introduction-sql の SQL 節）。legacy SQL が既定の `bq query` 等でもそのまま動くよう、該当ページのフェンス先頭行を置き換える
STD_PREFIX_PAGES = {'legacy-sql/migrating-from-legacy-sql.md'}
_STD_ADD = 'The first line `#GoogleSQL` is changed to `#standardSQL`, a documented query prefix (see Enabling GoogleSQL).'


def std_prefix(text):
    def one(m):
        pre, ind, fence = m.group(1), m.group(2), m.group(3)
        if pre:  # 直前に Adapted 行がある例はその行に追記する
            return f'{pre} {_STD_ADD}\n\n{ind}{fence}\n{ind}#standardSQL\n'
        return f'{ind}Adapted (not in the official docs): {_STD_ADD[0].lower()}{_STD_ADD[1:]}\n\n{ind}{fence}\n{ind}#standardSQL\n'
    out, n = re.subn(r'^(?:([ \t]*Adapted \(not in the official docs\): [^\n]*)\n\n)?([ \t]*)(```(?:sql|googlesql))\n[ \t]*#GoogleSQL\n', one, text, flags=re.M)
    assert n > 0 and '\n#GoogleSQL\n' not in out
    return out


SQL_FIXES = [
    ('legacy-sql/legacy-sql-2.md',
     '(ROWS BETWEEN 5 PRECEDING AND CURRENT ROW)`. The set of rows typically includes the current row',
     '(ORDER BY record_seq ROWS BETWEEN 5 PRECEDING AND 1 PRECEDING)` (corrected; `record_seq` is an example column that has a unique, time-ordered value for each row; see Notes). The set of rows typically includes the current row',
     '- Corrected from the official docs: the `ROWS` example "to add a column showing the sum of the preceding 5 rows of salary values" is `SUM(salary) OVER (ROWS BETWEEN 5 PRECEDING AND CURRENT ROW)`, which sums 6 rows, the current row included, when enough rows precede it; the frame is changed to `ROWS BETWEEN 5 PRECEDING AND 1 PRECEDING`, which sums only the preceding 5 rows. The example also has no `ORDER BY`, and this page says that "If `ORDER BY` is absent, there is no guarantee of any default sorting order", so which rows precede the current row is not determined; `ORDER BY record_seq` is added, where `record_seq` is an example column name (a single key with a unique, time-ordered value for each row, because the window syntax on this page shows one `ORDER BY` expression), not a column named in the official docs.'),
    # F. CASE の構文は空行を含むため、コードスパンではなくコードブロックにする（コードスパンの途中の空行で段落が切れる）
    ('legacy-sql/legacy-sql-2.md',
     '`CASE WHEN when_expr1 THEN then_expr1\n\nWHEN when_expr2 THEN then_expr2 ...\n\nELSE else_expr END`\n:   Use CASE to choose',
     '**`CASE`**\n\n```sql\nCASE WHEN when_expr1 THEN then_expr1\nWHEN when_expr2 THEN then_expr2 ...\nELSE else_expr END\n```\n\nUse CASE to choose',
     '- Reformatted from the official docs: the `CASE` syntax is a multi-line term with blank lines between its lines, which GitHub Markdown does not render as one code span; it is shown as a code block with the same lines, followed by its description.'),
    ('bq-cli/bq-cli-reference-2.md', None, None,
     '- Source inconsistency (the text above is verbatim): this page says "don\'t add an extension to the filename" for schema and table definition files, but the `bq load` example on this page uses `./info_schema.json`, and the Specifying a schema page (https://docs.cloud.google.com/bigquery/docs/schemas) uses `./myschema.json`.'),
    ('bq-cli/bq-cli-reference-3.md', None, None,
     '- Source inconsistency (the text above is verbatim): this page says "don\'t add an extension to the filename" for schema and table definition files, but the `bq load` example of the bq command-line tool reference uses `./info_schema.json`, and the Specifying a schema page (https://docs.cloud.google.com/bigquery/docs/schemas) uses `./myschema.json`.'),
    ('bigqueryml-sql/ai-agg.md',
     "encounter an error during inference or input validation:\n\n```googlesql\nWITH sample_data AS (\n  SELECT *\n  FROM `bigquery-public-data.hacker_news.full` AS t\n  WHERE t.text IS NOT NULL\n    AND t.type = 'story'\n    AND t.by = 'kids_book'\n  LIMIT 30000\n  )\nSELECT\n  t.by,\n  AI.AGG(\n    t.text,\n    'These are the hacker news blog posts of a single user. Tell me what topics the user talks about the most. Keep it concise.',\n    max_error_ratio => 0.05\n    ) AS common_topic\nFROM sample_data AS t\n```",
     "encounter an error during inference or input validation:\n\nAdapted (not in the official docs): `GROUP BY t.by` is added, because the query selects the non-aggregated column `t.by` next to the aggregate `AI.AGG`.\n\n```googlesql\nWITH sample_data AS (\n  SELECT *\n  FROM `bigquery-public-data.hacker_news.full` AS t\n  WHERE t.text IS NOT NULL\n    AND t.type = 'story'\n    AND t.by = 'kids_book'\n  LIMIT 30000\n  )\nSELECT\n  t.by,\n  AI.AGG(\n    t.text,\n    'These are the hacker news blog posts of a single user. Tell me what topics the user talks about the most. Keep it concise.',\n    max_error_ratio => 0.05\n    ) AS common_topic\nFROM sample_data AS t\nGROUP BY t.by;\n```",
     '- Corrected from the official docs: the "Handle inference errors" example selects `t.by` with the aggregate `AI.AGG` but has no `GROUP BY`, which GoogleSQL rejects; `GROUP BY t.by;` is added as in the page\'s other `AI.AGG` examples.'),
    ('bigqueryml-sql/ai-forecast.md',
     "covariate because the day of the week is known in advance.\n\n```sql\nWITH data AS (\n  SELECT\n    DATE(starttime) AS dt,\n    -- Set target columns to NULL for future dates to be forecasted.\n    IF(MIN(starttime) < '2016-06-01', COUNTIF(usertype = 'Subscriber'), NULL) AS subscriber_trips,\n    IF(MIN(starttime) < '2016-06-01', COUNTIF(usertype = 'Customer'), NULL) AS casual_trips,\n    -- Define the past covariate on historical dates and assign it to NULL for future dates.\n    IF(MIN(starttime) < '2016-06-01', AVG(tripduration / 60.0), NULL) AS avg_duration_min,\n    -- Define the future covariate on historical and future dates.\n    IF(EXTRACT(DAYOFWEEK FROM MIN(starttime)) IN (1, 7), 1.0, 0.0) AS is_weekend\n  FROM `bigquery-public-data.new_york.citibike_trips`\n  WHERE starttime >= '2016-01-01' AND starttime < '2016-06-08'\n  GROUP BY dt\n)\nSELECT\n  FORMAT_DATE('%Y-%m-%d', dt) AS trip_date,\n  subscriber_trips.value AS total_subscriber_trips,\n  casual_trips.value AS total_casual_trips\nFROM\n  AI.FORECAST(\n    TABLE data,\n    MODEL => 'TimesFM 3.0',\n    TIMESTAMP_COL => 'dt',\n    TARGET_COLS => ['subscriber_trips', 'casual_trips'],\n    PAST_COVARIATE_COLS => ['avg_duration_min'],\n    FUTURE_COVARIATE_COLS => ['is_weekend']\n  );",
     "covariate because the day of the week is known in advance.\n\nAdapted (not in the official docs): `horizon => 7` is added, because the dates to forecast, for which the future covariate `is_weekend` must have values, run only from 2016-06-01 to 2016-06-07 in the input, and the default horizon is 10.\n\n```sql\nWITH data AS (\n  SELECT\n    DATE(starttime) AS dt,\n    -- Set target columns to NULL for future dates to be forecasted.\n    IF(MIN(starttime) < '2016-06-01', COUNTIF(usertype = 'Subscriber'), NULL) AS subscriber_trips,\n    IF(MIN(starttime) < '2016-06-01', COUNTIF(usertype = 'Customer'), NULL) AS casual_trips,\n    -- Define the past covariate on historical dates and assign it to NULL for future dates.\n    IF(MIN(starttime) < '2016-06-01', AVG(tripduration / 60.0), NULL) AS avg_duration_min,\n    -- Define the future covariate on historical and future dates.\n    IF(EXTRACT(DAYOFWEEK FROM MIN(starttime)) IN (1, 7), 1.0, 0.0) AS is_weekend\n  FROM `bigquery-public-data.new_york.citibike_trips`\n  WHERE starttime >= '2016-01-01' AND starttime < '2016-06-08'\n  GROUP BY dt\n)\nSELECT\n  FORMAT_DATE('%Y-%m-%d', dt) AS trip_date,\n  subscriber_trips.value AS total_subscriber_trips,\n  casual_trips.value AS total_casual_trips\nFROM\n  AI.FORECAST(\n    TABLE data,\n    MODEL => 'TimesFM 3.0',\n    TIMESTAMP_COL => 'dt',\n    TARGET_COLS => ['subscriber_trips', 'casual_trips'],\n    PAST_COVARIATE_COLS => ['avg_duration_min'],\n    FUTURE_COVARIATE_COLS => ['is_weekend'],\n    horizon => 7\n  );",
     '- Corrected from the official docs: the multivariate example with past and future covariates has input rows for the dates to forecast (with `is_weekend`) only from 2016-06-01 to 2016-06-07 and omits `HORIZON` (default `10`), although all input columns must span `CONTEXT_WINDOW` + `HORIZON`; `horizon => 7` is added, which also matches the seven rows of the example result.'),
    ('bigqueryml-sql/ai-forecast.md',
     "covariate column and forecast daily bike trips:\n\n```sql\nWITH\n  raw_data AS (\n    SELECT\n      DATE(starttime) AS dt,\n      -- Set the target column to NULL for future dates to be forecasted.\n      IF(MIN(starttime) < '2016-06-01', COUNT(*), NULL) AS num_trips,\n      FORMAT_DATE('%A', DATE(MIN(starttime))) AS day_of_week\n    FROM `bigquery-public-data.new_york.citibike_trips`\n    WHERE starttime >= '2016-01-01' AND starttime < '2016-06-08'\n    GROUP BY dt\n  ),\n  encoded_data AS (\n    SELECT\n      dt,\n      num_trips,\n      -- Encode the categorical STRING column to INT64 across all rows.\n      ML.LABEL_ENCODER(day_of_week) OVER () AS day_of_week_encoded\n    FROM raw_data\n  )\nSELECT\n  FORMAT_DATE('%Y-%m-%d', dt) AS trip_date,\n  num_trips.value AS forecast_trips,\n  num_trips.prediction_interval_lower_bound AS trips_lb,\n  num_trips.prediction_interval_upper_bound AS trips_ub\nFROM\n  AI.FORECAST(\n    TABLE encoded_data,\n    model => 'TimesFM 3.0',\n    timestamp_col => 'dt',\n    target_cols => ['num_trips'],\n    future_covariate_cols => ['day_of_week_encoded']\n  );",
     "covariate column and forecast daily bike trips:\n\nAdapted (not in the official docs): `horizon => 7` is added, because the dates to forecast, for which the future covariate `day_of_week_encoded` must have values, run only from 2016-06-01 to 2016-06-07 in the input, and the default horizon is 10.\n\n```sql\nWITH\n  raw_data AS (\n    SELECT\n      DATE(starttime) AS dt,\n      -- Set the target column to NULL for future dates to be forecasted.\n      IF(MIN(starttime) < '2016-06-01', COUNT(*), NULL) AS num_trips,\n      FORMAT_DATE('%A', DATE(MIN(starttime))) AS day_of_week\n    FROM `bigquery-public-data.new_york.citibike_trips`\n    WHERE starttime >= '2016-01-01' AND starttime < '2016-06-08'\n    GROUP BY dt\n  ),\n  encoded_data AS (\n    SELECT\n      dt,\n      num_trips,\n      -- Encode the categorical STRING column to INT64 across all rows.\n      ML.LABEL_ENCODER(day_of_week) OVER () AS day_of_week_encoded\n    FROM raw_data\n  )\nSELECT\n  FORMAT_DATE('%Y-%m-%d', dt) AS trip_date,\n  num_trips.value AS forecast_trips,\n  num_trips.prediction_interval_lower_bound AS trips_lb,\n  num_trips.prediction_interval_upper_bound AS trips_ub\nFROM\n  AI.FORECAST(\n    TABLE encoded_data,\n    model => 'TimesFM 3.0',\n    timestamp_col => 'dt',\n    target_cols => ['num_trips'],\n    future_covariate_cols => ['day_of_week_encoded'],\n    horizon => 7\n  );",
     '- Corrected from the official docs: the categorical covariate example has input rows for the dates to forecast (with `day_of_week_encoded`) only from 2016-06-01 to 2016-06-07 and omits `HORIZON` (default `10`), although all input columns must span `CONTEXT_WINDOW` + `HORIZON`; `horizon => 7` is added, which also matches the seven rows of the example result.'),
    ('bigqueryml-sql/ai-generate-text.md',
     "```googlesql\nSELECT\n  uri,\n  result\nFROM\n  AI.GENERATE_TEXT(\n    MODEL\n      `mydataset.dog_identifier_model`,\n    TABLE `mydataset.dogs`\n      STRUCT(\n        'What is the breed of the dog?' AS PROMPT,\n        .01 AS TEMPERATURE,\n        [STRUCT('HARM_CATEGORY_HATE_SPEECH' AS category,\n          'BLOCK_LOW_AND_ABOVE' AS threshold),\n        STRUCT('HARM_CATEGORY_DANGEROUS_CONTENT' AS category,\n          'BLOCK_MEDIUM_AND_ABOVE' AS threshold)] AS safety_settings));\n",
     "Adapted (not in the official docs): a comma is added between the `TABLE` argument and the `STRUCT` argument.\n\n```googlesql\nSELECT\n  uri,\n  result\nFROM\n  AI.GENERATE_TEXT(\n    MODEL\n      `mydataset.dog_identifier_model`,\n    TABLE `mydataset.dogs`,\n      STRUCT(\n        'What is the breed of the dog?' AS PROMPT,\n        .01 AS TEMPERATURE,\n        [STRUCT('HARM_CATEGORY_HATE_SPEECH' AS category,\n          'BLOCK_LOW_AND_ABOVE' AS threshold),\n        STRUCT('HARM_CATEGORY_DANGEROUS_CONTENT' AS category,\n          'BLOCK_MEDIUM_AND_ABOVE' AS threshold)] AS safety_settings));\n",
     '- Corrected from the official docs: the visual content analysis example (`mydataset.dogs`) has no comma between the `TABLE` and `STRUCT` arguments of `AI.GENERATE_TEXT`; the comma is added.'),
    ('bigqueryml-sql/ai-generate-text.md',
     "```googlesql\nSELECT\n  uri,\n  result\nFROM\n  AI.GENERATE_TEXT(\n    MODEL\n      `mydataset.classify_model`\n        TABLE `mydataset.documents`\n          STRUCT(\n          'Classify this document using the following categories: legal, tax-related, real estate' AS PROMPT,\n          .2 AS TEMPERATURE));\n",
     "Adapted (not in the official docs): commas are added between the `MODEL`, `TABLE` and `STRUCT` arguments.\n\n```googlesql\nSELECT\n  uri,\n  result\nFROM\n  AI.GENERATE_TEXT(\n    MODEL\n      `mydataset.classify_model`,\n        TABLE `mydataset.documents`,\n          STRUCT(\n          'Classify this document using the following categories: legal, tax-related, real estate' AS PROMPT,\n          .2 AS TEMPERATURE));\n",
     '- Corrected from the official docs: the document classification example (`mydataset.documents`) has no commas between the `MODEL`, `TABLE` and `STRUCT` arguments of `AI.GENERATE_TEXT`; the commas are added.'),
    ('bigqueryml-sql/generate-text.md',
     "```sql\nSELECT\n  uri,\n  ml_generate_text_llm_result\nFROM\n  ML.GENERATE_TEXT(\n    MODEL\n      `mydataset.dog_identifier_model`,\n    TABLE `mydataset.dogs`\n      STRUCT(\n        'What is the breed of the dog?' AS PROMPT,\n        .01 AS TEMPERATURE,\n        TRUE AS FLATTEN_JSON_OUTPUT,\n        [STRUCT('HARM_CATEGORY_HATE_SPEECH' AS category,\n          'BLOCK_LOW_AND_ABOVE' AS threshold),\n        STRUCT('HARM_CATEGORY_DANGEROUS_CONTENT' AS category,\n          'BLOCK_MEDIUM_AND_ABOVE' AS threshold)] AS safety_settings));\n",
     "Adapted (not in the official docs): a comma is added between the `TABLE` argument and the `STRUCT` argument.\n\n```sql\nSELECT\n  uri,\n  ml_generate_text_llm_result\nFROM\n  ML.GENERATE_TEXT(\n    MODEL\n      `mydataset.dog_identifier_model`,\n    TABLE `mydataset.dogs`,\n      STRUCT(\n        'What is the breed of the dog?' AS PROMPT,\n        .01 AS TEMPERATURE,\n        TRUE AS FLATTEN_JSON_OUTPUT,\n        [STRUCT('HARM_CATEGORY_HATE_SPEECH' AS category,\n          'BLOCK_LOW_AND_ABOVE' AS threshold),\n        STRUCT('HARM_CATEGORY_DANGEROUS_CONTENT' AS category,\n          'BLOCK_MEDIUM_AND_ABOVE' AS threshold)] AS safety_settings));\n",
     '- Corrected from the official docs: the visual content analysis example (`mydataset.dogs`) has no comma between the `TABLE` and `STRUCT` arguments of `ML.GENERATE_TEXT`; the comma is added.'),
    ('bigqueryml-sql/generate-text.md',
     "```sql\nSELECT\n  uri,\n  ml_generate_text_llm_result\nFROM\n  ML.GENERATE_TEXT(\n    MODEL\n      `mydataset.classify_model`\n        TABLE `mydataset.documents`\n          STRUCT(\n          'Classify this document using the following categories: legal, tax-related, real estate' AS PROMPT,\n          .2 AS TEMPERATURE,\n          TRUE AS FLATTEN_JSON_OUTPUT));\n",
     "Adapted (not in the official docs): commas are added between the `MODEL`, `TABLE` and `STRUCT` arguments.\n\n```sql\nSELECT\n  uri,\n  ml_generate_text_llm_result\nFROM\n  ML.GENERATE_TEXT(\n    MODEL\n      `mydataset.classify_model`,\n        TABLE `mydataset.documents`,\n          STRUCT(\n          'Classify this document using the following categories: legal, tax-related, real estate' AS PROMPT,\n          .2 AS TEMPERATURE,\n          TRUE AS FLATTEN_JSON_OUTPUT));\n",
     '- Corrected from the official docs: the document classification example (`mydataset.documents`) has no commas between the `MODEL`, `TABLE` and `STRUCT` arguments of `ML.GENERATE_TEXT`; the commas are added.'),
    ('bigqueryml-sql/ai-if.md',
     "```googlesql\nSELECT\n  title, body\nFROM\n  `bigquery-public-data.bbc_news.fulltext`\nWHERE\n  AI.IF(('The following news story is about a natural disaster: ', body)\n    max_error_ratio => 0.05);\n",
     "Adapted (not in the official docs): a comma is added before `max_error_ratio`.\n\n```googlesql\nSELECT\n  title, body\nFROM\n  `bigquery-public-data.bbc_news.fulltext`\nWHERE\n  AI.IF(('The following news story is about a natural disaster: ', body),\n    max_error_ratio => 0.05);\n",
     '- Corrected from the official docs: the "handle inference errors" example has no comma between the prompt argument and `max_error_ratio => 0.05` of `AI.IF`; the comma is added.'),
    ('bigqueryml-sql/ai-generate-text.md',
     '```googlesql\nSELECT\n  *\nFROM\n  AI.GENERATE_TEXT(MODEL mydataset.gemini_model,\n    (\n    SELECT\n      \'Extract the weather data from this sentence: It is 75 degrees Fahrenheit and sunny in Seattle.\' AS prompt\n    ),\n    STRUCT(\n      \'\'\'\n      {\n        "generation_config": {\n          "max_output_tokens": 200,\n          "thinking_config": {"thinking_budget": 0},\n          "response_mime_type": "application/json",\n          "response_schema": {\'type\': \'OBJECT\', \'properties\': {\'city_name\': {\'type\': \'STRING\'}, \'temperature\': {\'type\': \'INTEGER\'}}}\n        }\n      }\n      \'\'\' AS model_params\n    )\n  );\n',
     'Adapted (not in the official docs): the `response_schema` keys and values use double quotes, because `MODEL_PARAMS` must be a JSON-formatted string.\n\n```googlesql\nSELECT\n  *\nFROM\n  AI.GENERATE_TEXT(MODEL mydataset.gemini_model,\n    (\n    SELECT\n      \'Extract the weather data from this sentence: It is 75 degrees Fahrenheit and sunny in Seattle.\' AS prompt\n    ),\n    STRUCT(\n      \'\'\'\n      {\n        "generation_config": {\n          "max_output_tokens": 200,\n          "thinking_config": {"thinking_budget": 0},\n          "response_mime_type": "application/json",\n          "response_schema": {"type": "OBJECT", "properties": {"city_name": {"type": "STRING"}, "temperature": {"type": "INTEGER"}}}\n        }\n      }\n      \'\'\' AS model_params\n    )\n  );\n',
     '- Corrected from the official docs: the structured output example writes `response_schema` with single-quoted keys and values, which is not valid JSON; `MODEL_PARAMS` must be a JSON-formatted string, so double quotes are used.'),
    ('bigqueryml-sql/ai-generate.md',
     "  ```text\n  '''\n  name NOT NULL STRING,\n  state STRING OPTIONS(\n    description = 'The 2-letter abbreviation of the state name',\n    `enum` = ['CA', 'NY', 'WA'])\n  ''' AS output_schema\n  ",
     "  Adapted (not in the official docs): the field is written `name STRING NOT NULL` (name, type, then `NOT NULL`, as the argument description says), and the schema is passed as the named argument `output_schema =>` of the syntax.\n\n  ```text\n  output_schema => '''\n  name STRING NOT NULL,\n  state STRING OPTIONS(\n    description = 'The 2-letter abbreviation of the state name',\n    `enum` = ['CA', 'NY', 'WA'])\n  '''\n  ",
     "- Corrected from the official docs: the output schema example writes `name NOT NULL STRING` and `''' AS output_schema`; the argument description gives the order name, data type, optional `NOT NULL`, and `AI.GENERATE` takes `output_schema => 'OUTPUT_SCHEMA'`, so the example uses `name STRING NOT NULL` and the named argument."),
    ('bigqueryml-sql/generate-table.md',
     "  ```text\n  '''\n  name NOT NULL STRING,\n  state STRING OPTIONS(\n    description = 'The 2-letter abbreviation of the state name',\n    `enum` = ['CA', 'NY', 'WA'])\n  ''' AS output_schema\n  ",
     "  Adapted (not in the official docs): the field is written `name STRING NOT NULL` (name, type, then `NOT NULL`, as the argument description says).\n\n  ```text\n  '''\n  name STRING NOT NULL,\n  state STRING OPTIONS(\n    description = 'The 2-letter abbreviation of the state name',\n    `enum` = ['CA', 'NY', 'WA'])\n  ''' AS output_schema\n  ",
     '- Corrected from the official docs: the output schema example writes `name NOT NULL STRING`; the argument description gives the order name, data type, optional `NOT NULL`, so the example uses `name STRING NOT NULL`.'),
    ('bigqueryml-sql/ai-generate-text.md',
     '- `STOP_SEQUENCES`: an `ARRAY` value',
     '- `STOP_SEQUENCES`: an `ARRAY<STRING>` value',
     "- Corrected from the official docs (rendering): the page's HTML writes `ARRAY<STRING>` unescaped inside `<code>`, so the rendered page and its Markdown twin show `ARRAY`; the type is restored from the HTML source. (`STOP_SEQUENCES` for object tables)"),
    ('bigqueryml-sql/ai-generate-text.md',
     '- `SAFETY_SETTINGS`: an `ARRAY>` value',
     '- `SAFETY_SETTINGS`: an `ARRAY<STRUCT<STRING AS category, STRING AS threshold>>` value',
     "- Corrected from the official docs (rendering): the page's HTML writes `ARRAY<STRUCT<STRING AS category, STRING AS threshold>>` unescaped inside `<code>`, so the rendered page and its Markdown twin show `ARRAY>`; the type is restored from the HTML source. (`SAFETY_SETTINGS` for object tables)"),
    ('information-schema/routine-options.md',
     '| `library` | `ARRAY` |',
     '| `library` | `ARRAY<STRING>` |',
     "- Corrected from the official docs (rendering): the page's HTML writes `ARRAY<STRING>` unescaped inside `<code>`, so the rendered page and its Markdown twin show `ARRAY`; the type is restored from the HTML source. (`library`)"),
    ('information-schema/routine-options.md',
     '| `data_governance_type` | `DataGovernanceType` |',
     '| `data_governance_type` | `DataGovernanceType<STRING>` |',
     "- Corrected from the official docs (rendering): the page's HTML writes `DataGovernanceType<STRING>` unescaped inside `<code>`, so the rendered page and its Markdown twin show `DataGovernanceType`; the type is restored from the HTML source. (`data_governance_type`; the type name is as the source writes it)"),
    ('googlesql-syntax/data-definition-language-2.md',
     '| `lexical_search_columns` | `ARRAY` |',
     '| `lexical_search_columns` | `ARRAY<STRING>` |',
     "- Corrected from the official docs (rendering): the page's HTML writes `ARRAY<STRING>` unescaped inside `<code>`, so the rendered page and its Markdown twin show `ARRAY`; the type is restored from the HTML source. (`lexical_search_columns`)"),
    ('dataform-cli/dataform-core-reference.md',
     '| `name` | Returns the name of this table. |\n| `ref` | `(ref: Resolvable | string[], rest: string[]) => string` |',
     '| `name` | Returns the name of this table. |\n| `ref` | `(ref: Resolvable | string[], ...rest: string[]) => string` |',
     '- Corrected from the official docs: the page gives the signature of `ref` and `resolve` (in both tables) as `(ref: Resolvable | string[], rest: string[]) => string`, which would require a second argument of type `string[]` and does not match the calls `ref("name")` and `ref("schema", "name")` described on the same page. The Dataform core source declares `ref: (ref: Resolvable | string[], ...rest: string[]) => string;` and `resolve: (ref: Resolvable | string[], ...rest: string[]) => string;` (`core/contextables.ts` at tag `3.1.5`, commit `489ab2061`, https://github.com/dataform-co/dataform/blob/3.1.5/core/contextables.ts), so `rest` is a rest parameter and the signatures are changed to `...rest: string[]`.'),
    ('dataform-cli/dataform-core-reference.md',
     '| `resolve` | `(ref: Resolvable | string[], rest: string[]) => string` |\n| `resolve` | Similar to `ref`, but it does not add',
     '| `resolve` | `(ref: Resolvable | string[], ...rest: string[]) => string` |\n| `resolve` | Similar to `ref`, but it does not add',
     None),
    ('dataform-cli/dataform-core-reference.md',
     '| `name` | Returns the fully qualified name of this table. |\n| `ref` | `(ref: Resolvable | string[], rest: string[]) => string` |',
     '| `name` | Returns the fully qualified name of this table. |\n| `ref` | `(ref: Resolvable | string[], ...rest: string[]) => string` |',
     None),
    ('dataform-cli/dataform-core-reference.md',
     '| `resolve` | `(ref: Resolvable | string[], rest: string[]) => string` |\n| `resolve` | Similar to `ref`, but instead of adding',
     '| `resolve` | `(ref: Resolvable | string[], ...rest: string[]) => string` |\n| `resolve` | Similar to `ref`, but instead of adding',
     None),
    ('dataform-cli/dataform-core-reference.md',
     '| `(name: string, query?: AContextable)` |',
     '| `(name: string, query?: AContextable<string>)` |',
     "- Corrected from the official docs (rendering): the page's HTML writes `(name: string, query?: AContextable<string>)` unescaped inside `<code>`, so the rendered page and its Markdown twin show `(name: string, query?: AContextable)`; the type is restored from the HTML source."),
    ('dataform-cli/dataform-core-reference.md',
     '| `(name: string, queries?: Contextable)` |',
     '| `(name: string, queries?: Contextable<ICommonContext, string \\| string[]>)` |',
     "- Corrected from the official docs (rendering): the page's HTML writes `(name: string, queries?: Contextable<ICommonContext, string | string[]>)` unescaped inside `<code>`, so the rendered page and its Markdown twin show `(name: string, queries?: Contextable)`; the type is restored from the HTML source."),
    ('dataform-cli/dataform-core-reference.md',
     '| `(name: string, queryOrConfig?: Contextable | ITableConfig)` |',
     '| `(name: string, queryOrConfig?: Contextable<ITableContext, string> \\| ITableConfig)` |',
     "- Corrected from the official docs (rendering): the page's HTML writes `(name: string, queryOrConfig?: Contextable<ITableContext, string> | ITableConfig)` unescaped inside `<code>`, so the rendered page and its Markdown twin show `(name: string, queryOrConfig?: Contextable | ITableConfig)`; the type is restored from the HTML source."),
    ('bigqueryml-sql/ai-predict.md',
     None,
     None,
     '- The Output section says `AI.PREDICT` returns "the columns from the training table or query result"; the predictions are made for the second argument (`PREDICTION_TABLE` / `PREDICTION_QUERY`), so the returned input columns are read as those of the prediction table or query result. The source does not say this explicitly.'),
    ('bigqueryml-sql/ai-generate.md',
     None,
     None,
     '- The Provisioned Throughput steps refer to "the remote model that you reference in the `AI.GENERATE` function", but `AI.GENERATE` takes no model argument: it sends the request to the Gemini model given by `endpoint` (or the default model) through `connection_id`. Select that Gemini model when purchasing; the source does not state which region to select for this function.'),
    ('bigqueryml-sql/ai-generate-int.md',
     None,
     None,
     '- The Provisioned Throughput steps refer to "the remote model that you reference in the `AI.GENERATE_INT` function", but `AI.GENERATE_INT` takes no model argument: it sends the request to the Gemini model given by `endpoint` (or the default model) through `connection_id`. Select that Gemini model when purchasing; the source does not state which region to select for this function.'),
    ('bigqueryml-sql/ai-generate-double.md',
     None,
     None,
     '- The Provisioned Throughput steps refer to "the remote model that you reference in the `AI.GENERATE_DOUBLE` function", but `AI.GENERATE_DOUBLE` takes no model argument: it sends the request to the Gemini model given by `endpoint` (or the default model) through `connection_id`. Select that Gemini model when purchasing; the source does not state which region to select for this function.'),
    ('bigqueryml-sql/ai-generate-bool.md',
     None,
     None,
     '- The Provisioned Throughput steps refer to "the remote model that you reference in the `AI.GENERATE_BOOL` function", but `AI.GENERATE_BOOL` takes no model argument: it sends the request to the Gemini model given by `endpoint` (or the default model) through `connection_id`. Select that Gemini model when purchasing; the source does not state which region to select for this function.'),
    ('bigqueryml-sql/convert-color-space.md',
     "```sql\nCREATE OR REPLACE TABLE mydataset.model_output\nAS (\n  SELECT *\n  FROM\n    ML.PREDICT(\n      MODEL `mydataset.mymodel`,\n      SELECT\n        ML.CONVERT_COLOR_SPACE(ML.DECODE_IMAGE(data), 'GRAYSCALE')\n          AS image,\n        uri\n      FROM `mydataset.images`)\n);\n",
     "Adapted (not in the official docs): the input query of `ML.PREDICT` is enclosed in parentheses, as the `ML.PREDICT` syntax requires for a query argument.\n\n```sql\nCREATE OR REPLACE TABLE mydataset.model_output\nAS (\n  SELECT *\n  FROM\n    ML.PREDICT(\n      MODEL `mydataset.mymodel`,\n      (SELECT\n        ML.CONVERT_COLOR_SPACE(ML.DECODE_IMAGE(data), 'GRAYSCALE')\n          AS image,\n        uri\n      FROM `mydataset.images`))\n);\n",
     '- Corrected from the official docs: the `ML.PREDICT` example that calls `ML.CONVERT_COLOR_SPACE` passes `SELECT ... FROM` as the second argument without parentheses; the `ML.PREDICT` syntax takes ``{ TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }``, so the query is enclosed in parentheses.'),
    ('bigqueryml-sql/convert-image-type.md',
     '```sql\nCREATE OR REPLACE TABLE mydataset.detections\nAS (\n  SELECT uri, detection_scores\n  FROM\n    ML.PREDICT(\n      MODEL `mydataset.mobilenet`,\n      SELECT\n        ML.CONVERT_IMAGE_TYPE(ML.DECODE_IMAGE(data))\n          AS image,\n        uri\n      FROM `mydataset.images`)\n);\n',
     'Adapted (not in the official docs): the input query of `ML.PREDICT` is enclosed in parentheses, as the `ML.PREDICT` syntax requires for a query argument.\n\n```sql\nCREATE OR REPLACE TABLE mydataset.detections\nAS (\n  SELECT uri, detection_scores\n  FROM\n    ML.PREDICT(\n      MODEL `mydataset.mobilenet`,\n      (SELECT\n        ML.CONVERT_IMAGE_TYPE(ML.DECODE_IMAGE(data))\n          AS image,\n        uri\n      FROM `mydataset.images`))\n);\n',
     '- Corrected from the official docs: the `ML.PREDICT` example that calls `ML.CONVERT_IMAGE_TYPE` passes `SELECT ... FROM` as the second argument without parentheses; the `ML.PREDICT` syntax takes ``{ TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }``, so the query is enclosed in parentheses.'),
    ('bigqueryml-sql/resize-image.md',
     '```sql\nCREATE OR REPLACE TABLE `mydataset.results`\nAS (\n  SELECT uri, prediction_results\n  FROM\n    ML.PREDICT(\n      MODEL `mydataset.mymodel`,\n      SELECT\n        ML.RESIZE_IMAGE(ML.DECODE_IMAGE(data), 240, 240, FALSE)\n        AS image,\n        uri\n      FROM `mydataset.images`)\n);\n',
     'Adapted (not in the official docs): the input query of `ML.PREDICT` is enclosed in parentheses, as the `ML.PREDICT` syntax requires for a query argument.\n\n```sql\nCREATE OR REPLACE TABLE `mydataset.results`\nAS (\n  SELECT uri, prediction_results\n  FROM\n    ML.PREDICT(\n      MODEL `mydataset.mymodel`,\n      (SELECT\n        ML.RESIZE_IMAGE(ML.DECODE_IMAGE(data), 240, 240, FALSE)\n        AS image,\n        uri\n      FROM `mydataset.images`))\n);\n',
     '- Corrected from the official docs: the `ML.PREDICT` example (Example 1) that calls `ML.RESIZE_IMAGE` passes `SELECT ... FROM` as the second argument without parentheses; the `ML.PREDICT` syntax takes ``{ TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }``, so the query is enclosed in parentheses.'),
    ('bigqueryml-sql/resize-image.md',
     '```sql\nCREATE OR REPLACE TABLE `mydataset.results`\nAS (\n  SELECT uri, prediction_results\n  FROM\n    ML.PREDICT(\n      MODEL `mydataset.mymodel`,\n      SELECT\n        ML.RESIZE_IMAGE(ML.DECODE_IMAGE(data), 10, 120, TRUE)\n        AS image,\n        uri\n      FROM `mydataset.images`)\n);\n',
     'Adapted (not in the official docs): the input query of `ML.PREDICT` is enclosed in parentheses, as the `ML.PREDICT` syntax requires for a query argument.\n\n```sql\nCREATE OR REPLACE TABLE `mydataset.results`\nAS (\n  SELECT uri, prediction_results\n  FROM\n    ML.PREDICT(\n      MODEL `mydataset.mymodel`,\n      (SELECT\n        ML.RESIZE_IMAGE(ML.DECODE_IMAGE(data), 10, 120, TRUE)\n        AS image,\n        uri\n      FROM `mydataset.images`))\n);\n',
     '- Corrected from the official docs: the `ML.PREDICT` example (Example 2) that calls `ML.RESIZE_IMAGE` passes `SELECT ... FROM` as the second argument without parentheses; the `ML.PREDICT` syntax takes ``{ TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }``, so the query is enclosed in parentheses.'),
    ('bigqueryml-sql/create-autoencoder.md',
     "```sql\n{CREATE MODEL | CREATE MODEL IF NOT EXISTS | CREATE OR REPLACE MODEL} model_name\nOPTIONS(model_option_list)\nAS query_statement\n\nmodel_option_list:\nMODEL_TYPE = { 'AUTOENCODER' } ]\n    [, L1_REG_ACTIVATION = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, LEARN_RATE = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, OPTIMIZER = { { 'ADAGRAD' | 'ADAM' | 'FTRL' | 'RMSPROP' | 'SGD' } | HPARAM_CANDIDATES([candidates]) } ]\n    [, ACTIVATION_FN = { 'RELU' | 'RELU6' | 'ELU' | 'SELU' | 'SIGMOID' | 'TANH' } | HPARAM_CANDIDATES([candidates]) } ]\n    [, BATCH_SIZE = { int64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, DROPOUT = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, HIDDEN_UNITS = { int_array | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, EARLY_STOP = { TRUE | FALSE } ]\n    [, MIN_REL_PROGRESS = float64_value ]\n    [, MAX_ITERATIONS = int64_value ]\n    [, WARM_START = { TRUE | FALSE } ]\n    [, NUM_TRIALS = int64_value ]\n    [, MAX_PARALLEL_TRIALS = int64_value ]\n    [, HPARAM_TUNING_ALGORITHM = { 'VIZIER_DEFAULT' | 'RANDOM_SEARCH' | 'GRID_SEARCH' } ]\n    [, HPARAM_TUNING_OBJECTIVES = { MEAN_SQUARED_ERROR | ... } ]\n    [, KMS_KEY_NAME = string_value ]\n",
     "Adapted (not in the official docs): `HPARAM_RANGE(range)` is removed from `HIDDEN_UNITS`, because the `HIDDEN_UNITS` description allows only an integer array or `HPARAM_CANDIDATES` for hyperparameter tuning.\n\n```sql\n{CREATE MODEL | CREATE MODEL IF NOT EXISTS | CREATE OR REPLACE MODEL} model_name\nOPTIONS(model_option_list)\nAS query_statement\n\nmodel_option_list:\nMODEL_TYPE = { 'AUTOENCODER' } ]\n    [, L1_REG_ACTIVATION = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, LEARN_RATE = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, OPTIMIZER = { { 'ADAGRAD' | 'ADAM' | 'FTRL' | 'RMSPROP' | 'SGD' } | HPARAM_CANDIDATES([candidates]) } ]\n    [, ACTIVATION_FN = { 'RELU' | 'RELU6' | 'ELU' | 'SELU' | 'SIGMOID' | 'TANH' } | HPARAM_CANDIDATES([candidates]) } ]\n    [, BATCH_SIZE = { int64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, DROPOUT = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, HIDDEN_UNITS = { int_array | HPARAM_CANDIDATES([candidates]) } ]\n    [, EARLY_STOP = { TRUE | FALSE } ]\n    [, MIN_REL_PROGRESS = float64_value ]\n    [, MAX_ITERATIONS = int64_value ]\n    [, WARM_START = { TRUE | FALSE } ]\n    [, NUM_TRIALS = int64_value ]\n    [, MAX_PARALLEL_TRIALS = int64_value ]\n    [, HPARAM_TUNING_ALGORITHM = { 'VIZIER_DEFAULT' | 'RANDOM_SEARCH' | 'GRID_SEARCH' } ]\n    [, HPARAM_TUNING_OBJECTIVES = { MEAN_SQUARED_ERROR | ... } ]\n    [, KMS_KEY_NAME = string_value ]\n",
     '- Corrected from the official docs: the autoencoder syntax lists `HPARAM_RANGE(range)` for `HIDDEN_UNITS`, but the `HIDDEN_UNITS` section says that for hyperparameter tuning you must use the `HPARAM_CANDIDATES` keyword with an `ARRAY<STRUCT<ARRAY<INT64>>>` value; `HPARAM_RANGE` is removed from the syntax.'),
    ('bigqueryml-sql/create-dnn-models.md',
     "```sql\n{CREATE MODEL | CREATE MODEL IF NOT EXISTS | CREATE OR REPLACE MODEL} model_name\nOPTIONS(model_option_list)\nAS query_statement\n\nmodel_option_list:\nMODEL_TYPE = { 'DNN_CLASSIFIER' | 'DNN_REGRESSOR' }\n    [, LEARN_RATE = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, OPTIMIZER = { { 'ADAGRAD' | 'ADAM' | 'FTRL' | 'RMSPROP' | 'SGD' } | HPARAM_CANDIDATES([candidates]) } ]\n    [, L1_REG = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, L2_REG = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, ACTIVATION_FN = { { 'RELU' | 'RELU6' | 'CRELU' | 'ELU' | 'SELU' | 'SIGMOID' | 'TANH' } | HPARAM_CANDIDATES([candidates]) } ]\n    [, BATCH_SIZE = { int64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, DROPOUT = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, HIDDEN_UNITS = { int_array | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, AUTO_CLASS_WEIGHTS = { TRUE | FALSE } ]\n    [, CLASS_WEIGHTS = struct_array ]\n    [, EARLY_STOP = { TRUE | FALSE } ]\n    [, MIN_REL_PROGRESS = float64_value ]\n    [, INPUT_LABEL_COLS = string_array ]\n    [, MAX_ITERATIONS = int64_value ]\n    [, WARM_START = { TRUE | FALSE } ]\n    [, DATA_SPLIT_METHOD = { 'AUTO_SPLIT' | 'RANDOM' | 'CUSTOM' | 'SEQ' | 'NO_SPLIT' } ]\n    [, DATA_SPLIT_EVAL_FRACTION = float64_value ]\n    [, DATA_SPLIT_TEST_FRACTION = float64_value ]\n    [, DATA_SPLIT_COL = string_value ]\n    [, NUM_TRIALS = int64_value ]\n    [, MAX_PARALLEL_TRIALS = int64_value ]\n    [, HPARAM_TUNING_ALGORITHM = { 'VIZIER_DEFAULT' | 'RANDOM_SEARCH' | 'GRID_SEARCH' } ]\n    [, HPARAM_TUNING_OBJECTIVES = { 'ROC_AUC' | 'R2_SCORE' | ... } ]\n    [, MODEL_REGISTRY = { 'VERTEX_AI' } ]\n    [, VERTEX_AI_MODEL_ID = string_value ]\n    [, VERTEX_AI_MODEL_VERSION_ALIASES = string_array ]\n    [, KMS_KEY_NAME = string_value ]\n",
     "Adapted (not in the official docs): `HPARAM_RANGE(range)` is removed from `HIDDEN_UNITS`, because the `HIDDEN_UNITS` description allows only an integer array or `HPARAM_CANDIDATES` for hyperparameter tuning.\n\n```sql\n{CREATE MODEL | CREATE MODEL IF NOT EXISTS | CREATE OR REPLACE MODEL} model_name\nOPTIONS(model_option_list)\nAS query_statement\n\nmodel_option_list:\nMODEL_TYPE = { 'DNN_CLASSIFIER' | 'DNN_REGRESSOR' }\n    [, LEARN_RATE = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, OPTIMIZER = { { 'ADAGRAD' | 'ADAM' | 'FTRL' | 'RMSPROP' | 'SGD' } | HPARAM_CANDIDATES([candidates]) } ]\n    [, L1_REG = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, L2_REG = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, ACTIVATION_FN = { { 'RELU' | 'RELU6' | 'CRELU' | 'ELU' | 'SELU' | 'SIGMOID' | 'TANH' } | HPARAM_CANDIDATES([candidates]) } ]\n    [, BATCH_SIZE = { int64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, DROPOUT = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, HIDDEN_UNITS = { int_array | HPARAM_CANDIDATES([candidates]) } ]\n    [, AUTO_CLASS_WEIGHTS = { TRUE | FALSE } ]\n    [, CLASS_WEIGHTS = struct_array ]\n    [, EARLY_STOP = { TRUE | FALSE } ]\n    [, MIN_REL_PROGRESS = float64_value ]\n    [, INPUT_LABEL_COLS = string_array ]\n    [, MAX_ITERATIONS = int64_value ]\n    [, WARM_START = { TRUE | FALSE } ]\n    [, DATA_SPLIT_METHOD = { 'AUTO_SPLIT' | 'RANDOM' | 'CUSTOM' | 'SEQ' | 'NO_SPLIT' } ]\n    [, DATA_SPLIT_EVAL_FRACTION = float64_value ]\n    [, DATA_SPLIT_TEST_FRACTION = float64_value ]\n    [, DATA_SPLIT_COL = string_value ]\n    [, NUM_TRIALS = int64_value ]\n    [, MAX_PARALLEL_TRIALS = int64_value ]\n    [, HPARAM_TUNING_ALGORITHM = { 'VIZIER_DEFAULT' | 'RANDOM_SEARCH' | 'GRID_SEARCH' } ]\n    [, HPARAM_TUNING_OBJECTIVES = { 'ROC_AUC' | 'R2_SCORE' | ... } ]\n    [, MODEL_REGISTRY = { 'VERTEX_AI' } ]\n    [, VERTEX_AI_MODEL_ID = string_value ]\n    [, VERTEX_AI_MODEL_VERSION_ALIASES = string_array ]\n    [, KMS_KEY_NAME = string_value ]\n",
     '- Corrected from the official docs: the DNN syntax lists `HPARAM_RANGE(range)` for `HIDDEN_UNITS`, but the `HIDDEN_UNITS` section says that for hyperparameter tuning you must use the `HPARAM_CANDIDATES` keyword with an `ARRAY<STRUCT<ARRAY<INT64>>>` value; `HPARAM_RANGE` is removed from the syntax.'),
    ('bigqueryml-sql/create-autoencoder.md',
     None,
     None,
     '- Conflicting official statements: the `HIDDEN_UNITS` section says the number of layers must be odd, but its neural architecture search example includes the two-layer candidate `struct([8, 16])`. For an autoencoder, give only candidates with an odd number of layers, such as `struct([8])` and `struct([16, 32, 64])` from the same example.'),
    ('bigqueryml-sql/ai-similarity.md',
     None,
     None,
     "- Conflicting official statements: the comparison table says `AI.SIMILARITY` always generates embeddings with Agent Platform embedding LLMs, but the `MODEL` argument and the model table describe the built-in `embeddinggemma-300m` model, whose embedding location is the BigQuery query engine (it uses BigQuery slots, with no Agent Platform charges or setup). The table describes the `endpoint` case; with `model => 'embeddinggemma-300m'` the embeddings are generated by the built-in model."),
    ('bigqueryml-sql/bag-of-words.md',
     None,
     None,
     '- Conflicting official statements: the `frequency_threshold` description defines it as "the minimum number of documents a term must appear in", but its example says that with `3` "a term must appear at least three times in the tokenized document". The definition, the `ML.TF_IDF` page and this page\'s examples (`b` and `d` are excluded with `frequency_threshold` set to `2` because they appear in only one document) count documents, so with `3` a term must appear in at least three documents.'),
    ('bigqueryml-sql/create-contribution-analysis.md',
     "```sql\nCREATE (OR REPLACE) MODEL `myproject.mydataset.ca_model`\n  OPTIONS(\n    MODEL_TYPE = 'CONTRIBUTION_ANALYSIS',\n    CONTRIBUTION_METRIC = 'SUM(house_price)',\n    DIMENSION_ID_COLS = ['city', 'floor_space'],\n    IS_TEST_COL = 'dataset_type'\n) AS\nSELECT * FROM mydataset.house_sales WHERE state = 'WA';\n",
     "Adapted (not in the official docs): `CREATE (OR REPLACE) MODEL` is written `CREATE OR REPLACE MODEL`, as in the syntax of this page.\n\n```sql\nCREATE OR REPLACE MODEL `myproject.mydataset.ca_model`\n  OPTIONS(\n    MODEL_TYPE = 'CONTRIBUTION_ANALYSIS',\n    CONTRIBUTION_METRIC = 'SUM(house_price)',\n    DIMENSION_ID_COLS = ['city', 'floor_space'],\n    IS_TEST_COL = 'dataset_type'\n) AS\nSELECT * FROM mydataset.house_sales WHERE state = 'WA';\n",
     '- Corrected from the official docs: example 1 of the contribution analysis examples writes `CREATE (OR REPLACE) MODEL`, which is not valid SQL; the syntax is `CREATE MODEL` or `CREATE OR REPLACE MODEL`, so `CREATE OR REPLACE MODEL` is used.'),
    ('bigqueryml-sql/create-contribution-analysis.md',
     "```sql\nCREATE (OR REPLACE) MODEL `myproject.mydataset.ca_model`\n  OPTIONS(\n    MODEL_TYPE = 'CONTRIBUTION_ANALYSIS',\n    CONTRIBUTION_METRIC = 'SUM(concessions_sold)/SUM(attendee_count)',\n    DIMENSION_ID_COLS = ['venue_ID','event_date','concession_type'],\n    IS_TEST_COL = 'test_col',\n    MIN_APRIORI_SUPPORT = .08\n) AS\nSELECT concessions_sold, attendee_count, venue_ID,\n  event_date, concession_type, test_col\nFROM mydataset.regional_sales;\n",
     "Adapted (not in the official docs): `CREATE (OR REPLACE) MODEL` is written `CREATE OR REPLACE MODEL`, as in the syntax of this page.\n\n```sql\nCREATE OR REPLACE MODEL `myproject.mydataset.ca_model`\n  OPTIONS(\n    MODEL_TYPE = 'CONTRIBUTION_ANALYSIS',\n    CONTRIBUTION_METRIC = 'SUM(concessions_sold)/SUM(attendee_count)',\n    DIMENSION_ID_COLS = ['venue_ID','event_date','concession_type'],\n    IS_TEST_COL = 'test_col',\n    MIN_APRIORI_SUPPORT = .08\n) AS\nSELECT concessions_sold, attendee_count, venue_ID,\n  event_date, concession_type, test_col\nFROM mydataset.regional_sales;\n",
     '- Corrected from the official docs: example 2 of the contribution analysis examples writes `CREATE (OR REPLACE) MODEL`, which is not valid SQL; the syntax is `CREATE MODEL` or `CREATE OR REPLACE MODEL`, so `CREATE OR REPLACE MODEL` is used.'),
    ('bigqueryml-sql/create-contribution-analysis.md',
     "```googlesql\nCREATE (OR REPLACE) MODEL `myproject.mydataset.ca_model`\n  OPTIONS(\n    MODEL_TYPE = 'CONTRIBUTION_ANALYSIS',\n    CONTRIBUTION_METRIC = 'SUM(concessions_sold)/COUNT(DISTINCT sales_date)',\n    DIMENSION_ID_COLS = ['venue_ID','event_date', 'attendee_count', 'concession_type'],\n    IS_TEST_COL = 'test_col',\n    TOP_K_INSIGHTS_BY_APRIORI_SUPPORT = 25,\n    PRUNING_METHOD = 'PRUNE_REDUNDANT_INSIGHTS'\n) AS\nSELECT concessions_sold, attendee_count, venue_ID,\n  event_date, concession_type, test_col, sales_date\nFROM mydataset.regional_sales;\n",
     "Adapted (not in the official docs): `CREATE (OR REPLACE) MODEL` is written `CREATE OR REPLACE MODEL`, as in the syntax of this page.\n\n```googlesql\nCREATE OR REPLACE MODEL `myproject.mydataset.ca_model`\n  OPTIONS(\n    MODEL_TYPE = 'CONTRIBUTION_ANALYSIS',\n    CONTRIBUTION_METRIC = 'SUM(concessions_sold)/COUNT(DISTINCT sales_date)',\n    DIMENSION_ID_COLS = ['venue_ID','event_date', 'attendee_count', 'concession_type'],\n    IS_TEST_COL = 'test_col',\n    TOP_K_INSIGHTS_BY_APRIORI_SUPPORT = 25,\n    PRUNING_METHOD = 'PRUNE_REDUNDANT_INSIGHTS'\n) AS\nSELECT concessions_sold, attendee_count, venue_ID,\n  event_date, concession_type, test_col, sales_date\nFROM mydataset.regional_sales;\n",
     '- Corrected from the official docs: example 3 of the contribution analysis examples writes `CREATE (OR REPLACE) MODEL`, which is not valid SQL; the syntax is `CREATE MODEL` or `CREATE OR REPLACE MODEL`, so `CREATE OR REPLACE MODEL` is used.'),
    ('bigqueryml-sql/create-boosted-tree.md',
     "```sql\n{CREATE MODEL | CREATE MODEL IF NOT EXISTS | CREATE OR REPLACE MODEL} model_name\nOPTIONS(model_option_list)\nAS query_statement\n\nmodel_option_list:\nMODEL_TYPE = { 'BOOSTED_TREE_CLASSIFIER' | 'BOOSTED_TREE_REGRESSOR' }\n    [, APPROX_GLOBAL_FEATURE_CONTRIB = { TRUE | FALSE } ]\n    [, CATEGORY_ENCODING_METHOD = { 'ONE_HOT_ENCODING` | 'TARGET_ENCODING' | 'LABEL_ENCODING' } ]\n    [, BOOSTER_TYPE = { {'GBTREE' | 'DART'} | HPARAM_CANDIDATES([candidates]) } ]\n    [, DART_NORMALIZE_TYPE = { {'TREE' | 'FOREST'} | HPARAM_CANDIDATES([candidates]) } ]\n    [, NUM_PARALLEL_TREE = { int64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, MAX_TREE_DEPTH = { int64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, DROPOUT = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, L1_REG = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, L2_REG = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, LEARN_RATE = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, TREE_METHOD = { {'AUTO' | 'EXACT' | 'APPROX' | 'HIST'} | HPARAM_CANDIDATES([candidates]) } ]\n    [, MIN_TREE_CHILD_WEIGHT = { int64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, COLSAMPLE_BYTREE = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, COLSAMPLE_BYLEVEL = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, COLSAMPLE_BYNODE = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, MIN_SPLIT_LOSS = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, SUBSAMPLE = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, INSTANCE_WEIGHT_COL = string_value ]\n    [, AUTO_CLASS_WEIGHTS = { TRUE | FALSE } ]\n    [, CLASS_WEIGHTS = struct_array ]\n    [, ENABLE_GLOBAL_EXPLAIN = { TRUE | FALSE } ]\n    [, EARLY_STOP = { TRUE | FALSE } ]\n    [, MIN_REL_PROGRESS = float64_value ]\n    [, INPUT_LABEL_COLS = string_array ]\n    [, MAX_ITERATIONS = int64_value ]\n    [, DATA_SPLIT_METHOD = { 'AUTO_SPLIT' | 'RANDOM' | 'CUSTOM' | 'SEQ' | 'NO_SPLIT' } ]\n    [, DATA_SPLIT_EVAL_FRACTION = float64_value ]\n    [, DATA_SPLIT_TEST_FRACTION = float64_value ]\n    [, DATA_SPLIT_COL = string_value ]\n    [, NUM_TRIALS = int64_value ]\n    [, MAX_PARALLEL_TRIALS = int64_value ]\n    [, HPARAM_TUNING_ALGORITHM = { 'VIZIER_DEFAULT' | 'RANDOM_SEARCH' | 'GRID_SEARCH' } ]\n    [, HPARAM_TUNING_OBJECTIVES = { 'ROC_AUC' | 'R2_SCORE' | ... } ]\n    [, KMS_KEY_NAME = string_value ]\n",
     "Adapted (not in the official docs): the closing backtick of `'ONE_HOT_ENCODING'` is replaced with a single quote.\n\n```sql\n{CREATE MODEL | CREATE MODEL IF NOT EXISTS | CREATE OR REPLACE MODEL} model_name\nOPTIONS(model_option_list)\nAS query_statement\n\nmodel_option_list:\nMODEL_TYPE = { 'BOOSTED_TREE_CLASSIFIER' | 'BOOSTED_TREE_REGRESSOR' }\n    [, APPROX_GLOBAL_FEATURE_CONTRIB = { TRUE | FALSE } ]\n    [, CATEGORY_ENCODING_METHOD = { 'ONE_HOT_ENCODING' | 'TARGET_ENCODING' | 'LABEL_ENCODING' } ]\n    [, BOOSTER_TYPE = { {'GBTREE' | 'DART'} | HPARAM_CANDIDATES([candidates]) } ]\n    [, DART_NORMALIZE_TYPE = { {'TREE' | 'FOREST'} | HPARAM_CANDIDATES([candidates]) } ]\n    [, NUM_PARALLEL_TREE = { int64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, MAX_TREE_DEPTH = { int64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, DROPOUT = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, L1_REG = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, L2_REG = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, LEARN_RATE = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, TREE_METHOD = { {'AUTO' | 'EXACT' | 'APPROX' | 'HIST'} | HPARAM_CANDIDATES([candidates]) } ]\n    [, MIN_TREE_CHILD_WEIGHT = { int64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, COLSAMPLE_BYTREE = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, COLSAMPLE_BYLEVEL = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, COLSAMPLE_BYNODE = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, MIN_SPLIT_LOSS = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, SUBSAMPLE = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, INSTANCE_WEIGHT_COL = string_value ]\n    [, AUTO_CLASS_WEIGHTS = { TRUE | FALSE } ]\n    [, CLASS_WEIGHTS = struct_array ]\n    [, ENABLE_GLOBAL_EXPLAIN = { TRUE | FALSE } ]\n    [, EARLY_STOP = { TRUE | FALSE } ]\n    [, MIN_REL_PROGRESS = float64_value ]\n    [, INPUT_LABEL_COLS = string_array ]\n    [, MAX_ITERATIONS = int64_value ]\n    [, DATA_SPLIT_METHOD = { 'AUTO_SPLIT' | 'RANDOM' | 'CUSTOM' | 'SEQ' | 'NO_SPLIT' } ]\n    [, DATA_SPLIT_EVAL_FRACTION = float64_value ]\n    [, DATA_SPLIT_TEST_FRACTION = float64_value ]\n    [, DATA_SPLIT_COL = string_value ]\n    [, NUM_TRIALS = int64_value ]\n    [, MAX_PARALLEL_TRIALS = int64_value ]\n    [, HPARAM_TUNING_ALGORITHM = { 'VIZIER_DEFAULT' | 'RANDOM_SEARCH' | 'GRID_SEARCH' } ]\n    [, HPARAM_TUNING_OBJECTIVES = { 'ROC_AUC' | 'R2_SCORE' | ... } ]\n    [, KMS_KEY_NAME = string_value ]\n",
     "- Corrected from the official docs: the syntax list writes `CATEGORY_ENCODING_METHOD` value `ONE_HOT_ENCODING` with an opening single quote and a closing backtick; it is written `'ONE_HOT_ENCODING'`, as in the `CATEGORY_ENCODING_METHOD` section."),
    ('bigqueryml-sql/create-glm.md',
     "```sql\n{CREATE MODEL | CREATE MODEL IF NOT EXISTS | CREATE OR REPLACE MODEL} model_name\nOPTIONS(model_option_list)\nAS query_statement\n\nmodel_option_list:\nMODEL_TYPE = { 'LINEAR_REG' | 'LOGISTIC_REG' }\n    [, OPTIMIZE_STRATEGY = { 'AUTO_STRATEGY' | 'BATCH_GRADIENT_DESCENT' | 'NORMAL_EQUATION' } ]\n    [, LEARN_RATE_STRATEGY = { 'LINE_SEARCH' | 'CONSTANT' } ]\n    [, LEARN_RATE = float64_value ]\n    [, LS_INIT_LEARN_RATE = float64_value ]\n    [, CALCULATE_P_VALUES = { TRUE | FALSE } ]\n    [, FIT_INTERCEPT = { TRUE | FALSE } ]\n    [, CATEGORY_ENCODING_METHOD = { 'ONE_HOT_ENCODING` | 'DUMMY_ENCODING' } ]\n    [, AUTO_CLASS_WEIGHTS = { TRUE | FALSE } ]\n    [, CLASS_WEIGHTS = struct_array ]\n    [, ENABLE_GLOBAL_EXPLAIN = { TRUE | FALSE } ]\n    [, INPUT_LABEL_COLS = string_array ]\n    [, L1_REG = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, L2_REG = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, MAX_ITERATIONS = int64_value ]\n    [, WARM_START = { TRUE | FALSE } ]\n    [, EARLY_STOP = { TRUE | FALSE } ]\n    [, MIN_REL_PROGRESS = float64_value ]\n    [, DATA_SPLIT_METHOD = { 'AUTO_SPLIT' | 'RANDOM' | 'CUSTOM' | 'SEQ' | 'NO_SPLIT' } ]\n    [, DATA_SPLIT_EVAL_FRACTION = float64_value ]\n    [, DATA_SPLIT_TEST_FRACTION = float64_value ]\n    [, DATA_SPLIT_COL = string_value ]\n    [, NUM_TRIALS = int64_value ]\n    [, MAX_PARALLEL_TRIALS = int64_value ]\n    [, HPARAM_TUNING_ALGORITHM = { 'VIZIER_DEFAULT' | 'RANDOM_SEARCH' | 'GRID_SEARCH' } ]\n    [, HPARAM_TUNING_OBJECTIVES = { 'R2_SCORE' | 'ROC_AUC' | ... } ]\n    [, MODEL_REGISTRY = { 'VERTEX_AI' } ]\n    [, VERTEX_AI_MODEL_ID = string_value ]\n    [, VERTEX_AI_MODEL_VERSION_ALIASES = string_array ]\n    [, KMS_KEY_NAME = string_value ]\n",
     "Adapted (not in the official docs): the closing backtick of `'ONE_HOT_ENCODING'` is replaced with a single quote.\n\n```sql\n{CREATE MODEL | CREATE MODEL IF NOT EXISTS | CREATE OR REPLACE MODEL} model_name\nOPTIONS(model_option_list)\nAS query_statement\n\nmodel_option_list:\nMODEL_TYPE = { 'LINEAR_REG' | 'LOGISTIC_REG' }\n    [, OPTIMIZE_STRATEGY = { 'AUTO_STRATEGY' | 'BATCH_GRADIENT_DESCENT' | 'NORMAL_EQUATION' } ]\n    [, LEARN_RATE_STRATEGY = { 'LINE_SEARCH' | 'CONSTANT' } ]\n    [, LEARN_RATE = float64_value ]\n    [, LS_INIT_LEARN_RATE = float64_value ]\n    [, CALCULATE_P_VALUES = { TRUE | FALSE } ]\n    [, FIT_INTERCEPT = { TRUE | FALSE } ]\n    [, CATEGORY_ENCODING_METHOD = { 'ONE_HOT_ENCODING' | 'DUMMY_ENCODING' } ]\n    [, AUTO_CLASS_WEIGHTS = { TRUE | FALSE } ]\n    [, CLASS_WEIGHTS = struct_array ]\n    [, ENABLE_GLOBAL_EXPLAIN = { TRUE | FALSE } ]\n    [, INPUT_LABEL_COLS = string_array ]\n    [, L1_REG = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, L2_REG = { float64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, MAX_ITERATIONS = int64_value ]\n    [, WARM_START = { TRUE | FALSE } ]\n    [, EARLY_STOP = { TRUE | FALSE } ]\n    [, MIN_REL_PROGRESS = float64_value ]\n    [, DATA_SPLIT_METHOD = { 'AUTO_SPLIT' | 'RANDOM' | 'CUSTOM' | 'SEQ' | 'NO_SPLIT' } ]\n    [, DATA_SPLIT_EVAL_FRACTION = float64_value ]\n    [, DATA_SPLIT_TEST_FRACTION = float64_value ]\n    [, DATA_SPLIT_COL = string_value ]\n    [, NUM_TRIALS = int64_value ]\n    [, MAX_PARALLEL_TRIALS = int64_value ]\n    [, HPARAM_TUNING_ALGORITHM = { 'VIZIER_DEFAULT' | 'RANDOM_SEARCH' | 'GRID_SEARCH' } ]\n    [, HPARAM_TUNING_OBJECTIVES = { 'R2_SCORE' | 'ROC_AUC' | ... } ]\n    [, MODEL_REGISTRY = { 'VERTEX_AI' } ]\n    [, VERTEX_AI_MODEL_ID = string_value ]\n    [, VERTEX_AI_MODEL_VERSION_ALIASES = string_array ]\n    [, KMS_KEY_NAME = string_value ]\n",
     "- Corrected from the official docs: the syntax list writes `CATEGORY_ENCODING_METHOD` value `ONE_HOT_ENCODING` with an opening single quote and a closing backtick; it is written `'ONE_HOT_ENCODING'`, as in the `CATEGORY_ENCODING_METHOD` section."),
    ('bigqueryml-sql/create-kmeans.md',
     "```sql\n{CREATE MODEL | CREATE MODEL IF NOT EXISTS | CREATE OR REPLACE MODEL} model_name\nOPTIONS(model_option_list)\nAS query_statement\n\nmodel_option_list:\nMODEL_TYPE = { 'KMEANS' },\n    [, NUM_CLUSTERS = { int64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, KMEANS_INIT_METHOD = { 'RANDOM' | 'KMEANS++' | 'CUSTOM' } ]\n    [, KMEANS_INIT_COL = string_value ]\n    [, DISTANCE_TYPE = { 'EUCLIDEAN' | 'COSINE' } ]\n    [, STANDARDIZE_FEATURES = { TRUE | FALSE } ]\n    [, MAX_ITERATIONS = int64_value ]\n    [, EARLY_STOP = { TRUE | FALSE } ]\n    [, MIN_REL_PROGRESS = float64_value ]\n    [, WARM_START = { TRUE | FALSE } ]\n    [, NUM_TRIALS = int64_value ]\n    [, MAX_PARALLEL_TRIALS = int64_value ]\n    [, HPARAM_TUNING_ALGORITHM = { 'VIZIER_DEFAULT' | 'RANDOM_SEARCH' | 'GRID_SEARCH' } ]\n    [, HPARAM_TUNING_OBJECTIVES = 'DAVIES_BOULDIN_INDEX' ]\n    [, MODEL_REGISTRY = { 'VERTEX_AI' } ]\n    [, VERTEX_AI_MODEL_ID = string_value ]\n    [, VERTEX_AI_MODEL_VERSION_ALIASES = string_array ]\n    [, KMS_KEY_NAME = string_value ]\n",
     "Adapted (not in the official docs): the trailing comma after `MODEL_TYPE = { 'KMEANS' }` is removed, because each following option starts with `[,`.\n\n```sql\n{CREATE MODEL | CREATE MODEL IF NOT EXISTS | CREATE OR REPLACE MODEL} model_name\nOPTIONS(model_option_list)\nAS query_statement\n\nmodel_option_list:\nMODEL_TYPE = { 'KMEANS' }\n    [, NUM_CLUSTERS = { int64_value | HPARAM_RANGE(range) | HPARAM_CANDIDATES([candidates]) } ]\n    [, KMEANS_INIT_METHOD = { 'RANDOM' | 'KMEANS++' | 'CUSTOM' } ]\n    [, KMEANS_INIT_COL = string_value ]\n    [, DISTANCE_TYPE = { 'EUCLIDEAN' | 'COSINE' } ]\n    [, STANDARDIZE_FEATURES = { TRUE | FALSE } ]\n    [, MAX_ITERATIONS = int64_value ]\n    [, EARLY_STOP = { TRUE | FALSE } ]\n    [, MIN_REL_PROGRESS = float64_value ]\n    [, WARM_START = { TRUE | FALSE } ]\n    [, NUM_TRIALS = int64_value ]\n    [, MAX_PARALLEL_TRIALS = int64_value ]\n    [, HPARAM_TUNING_ALGORITHM = { 'VIZIER_DEFAULT' | 'RANDOM_SEARCH' | 'GRID_SEARCH' } ]\n    [, HPARAM_TUNING_OBJECTIVES = 'DAVIES_BOULDIN_INDEX' ]\n    [, MODEL_REGISTRY = { 'VERTEX_AI' } ]\n    [, VERTEX_AI_MODEL_ID = string_value ]\n    [, VERTEX_AI_MODEL_VERSION_ALIASES = string_array ]\n    [, KMS_KEY_NAME = string_value ]\n",
     "- Corrected from the official docs: the syntax list ends `MODEL_TYPE = { 'KMEANS' }` with a comma although each following option begins with `[,`, which would expand to `,,`; the trailing comma is removed."),
    ('bigqueryml-sql/create-kmeans.md',
     None,
     None,
     '- Corrected from the official docs: the "Train a k-means model" example says the default `distance_type` value is `euclidean_distance`; the `DISTANCE_TYPE` values are `\'EUCLIDEAN\'` and `\'COSINE\'`, and the default is `\'EUCLIDEAN\'`.'),
    ('bigqueryml-sql/create-boosted-tree.md',
     None,
     None,
     '- Corrected from the official docs: the `DATA_SPLIT_EVAL_FRACTION` and `DATA_SPLIT_TEST_FRACTION` sections give `20.00` and `8.0` as values for a training dataset of 72%; the options are fractions (`1 - eval_fraction - test_fraction`, default `0.2`), so those values are `0.20` and `0.08`.'),
    ('bigqueryml-sql/create-dnn-models.md',
     None,
     None,
     '- Corrected from the official docs: the `DATA_SPLIT_EVAL_FRACTION` and `DATA_SPLIT_TEST_FRACTION` sections give `20.00` and `8.0` as values for a training dataset of 72%; the options are fractions (`1 - eval_fraction - test_fraction`, default `0.2`), so those values are `0.20` and `0.08`.'),
    ('bigqueryml-sql/create-glm.md',
     None,
     None,
     '- Corrected from the official docs: the `DATA_SPLIT_EVAL_FRACTION` and `DATA_SPLIT_TEST_FRACTION` sections give `20.00` and `8.0` as values for a training dataset of 72%; the options are fractions (`1 - eval_fraction - test_fraction`, default `0.2`), so those values are `0.20` and `0.08`.'),
    ('bigqueryml-sql/create-matrix-factorization.md',
     None,
     None,
     '- Corrected from the official docs: the `DATA_SPLIT_EVAL_FRACTION` and `DATA_SPLIT_TEST_FRACTION` sections give `20.00` and `8.0` as values for a training dataset of 72%; the options are fractions (`1 - eval_fraction - test_fraction`, default `0.2`), so those values are `0.20` and `0.08`.'),
    ('bigqueryml-sql/create-wnd-models.md',
     None,
     None,
     '- Corrected from the official docs: the `DATA_SPLIT_EVAL_FRACTION` and `DATA_SPLIT_TEST_FRACTION` sections give `20.00` and `8.0` as values for a training dataset of 72%; the options are fractions (`1 - eval_fraction - test_fraction`, default `0.2`), so those values are `0.20` and `0.08`.'),
    ('bigqueryml-sql/create-random-forest.md',
     None,
     None,
     '- Corrected from the official docs: the `DATA_SPLIT_EVAL_FRACTION` and `DATA_SPLIT_TEST_FRACTION` sections give `20.00` and `8.0` as values for a training dataset of 72%; the options are fractions (`1 - eval_fraction - test_fraction`, default `0.2`), so those values are `0.20` and `0.08`.'),
    ('bigqueryml-sql/create-kmeans.md',
     None,
     None,
     "- Conflicting official statements: the syntax writes `HPARAM_TUNING_OBJECTIVES` as a single string value, but the hyperparameter tuning examples on the model pages (for example `create-kmeans.md`, `create-glm.md` and `create-dnn-models.md`) pass a one-element array such as `HPARAM_TUNING_OBJECTIVES=['ROC_AUC']`; only one objective is supported. Use the one-element array form of the examples."),
    ('bigqueryml-sql/create-matrix-factorization.md',
     None,
     None,
     "- Conflicting official statements: the syntax writes `HPARAM_TUNING_OBJECTIVES` as a single string value, but the hyperparameter tuning examples on the model pages (for example `create-kmeans.md`, `create-glm.md` and `create-dnn-models.md`) pass a one-element array such as `HPARAM_TUNING_OBJECTIVES=['ROC_AUC']`; only one objective is supported. Use the one-element array form of the examples."),
    ('bigqueryml-sql/create-glm.md',
     None,
     None,
     "- Conflicting official statements: the syntax writes `HPARAM_TUNING_OBJECTIVES` as a single string value, but the hyperparameter tuning examples on the model pages (for example `create-kmeans.md`, `create-glm.md` and `create-dnn-models.md`) pass a one-element array such as `HPARAM_TUNING_OBJECTIVES=['ROC_AUC']`; only one objective is supported. Use the one-element array form of the examples."),
    ('bigqueryml-sql/create.md',
     None,
     None,
     "- Conflicting official statements: the syntax writes `HPARAM_TUNING_OBJECTIVES` as a single string value, but the hyperparameter tuning examples on the model pages (for example `create-kmeans.md`, `create-glm.md` and `create-dnn-models.md`) pass a one-element array such as `HPARAM_TUNING_OBJECTIVES=['ROC_AUC']`; only one objective is supported. Use the one-element array form of the examples."),
    ('bigqueryml-sql/create-wnd-models.md',
     None,
     None,
     "- Conflicting official statements: the syntax writes `HPARAM_TUNING_OBJECTIVES` as a single string value, but the hyperparameter tuning examples on the model pages (for example `create-kmeans.md`, `create-glm.md` and `create-dnn-models.md`) pass a one-element array such as `HPARAM_TUNING_OBJECTIVES=['ROC_AUC']`; only one objective is supported. Use the one-element array form of the examples."),
    ('bigqueryml-sql/create-random-forest.md',
     None,
     None,
     "- Conflicting official statements: the syntax writes `HPARAM_TUNING_OBJECTIVES` as a single string value, but the hyperparameter tuning examples on the model pages (for example `create-kmeans.md`, `create-glm.md` and `create-dnn-models.md`) pass a one-element array such as `HPARAM_TUNING_OBJECTIVES=['ROC_AUC']`; only one objective is supported. Use the one-element array form of the examples."),
    ('bigqueryml-sql/create-autoencoder.md',
     None,
     None,
     "- Conflicting official statements: the syntax writes `HPARAM_TUNING_OBJECTIVES` as a single string value, but the hyperparameter tuning examples on the model pages (for example `create-kmeans.md`, `create-glm.md` and `create-dnn-models.md`) pass a one-element array such as `HPARAM_TUNING_OBJECTIVES=['ROC_AUC']`; only one objective is supported. Use the one-element array form of the examples. The syntax list also writes the value without quotes (`{ MEAN_SQUARED_ERROR | ... }`)."),
    ('bigqueryml-sql/create-boosted-tree.md',
     None,
     None,
     "- Conflicting official statements: the syntax writes `HPARAM_TUNING_OBJECTIVES` as a single string value, but the hyperparameter tuning examples on the model pages (for example `create-kmeans.md`, `create-glm.md` and `create-dnn-models.md`) pass a one-element array such as `HPARAM_TUNING_OBJECTIVES=['ROC_AUC']`; only one objective is supported. Use the one-element array form of the examples."),
    ('bigqueryml-sql/create-dnn-models.md',
     None,
     None,
     "- Conflicting official statements: the syntax writes `HPARAM_TUNING_OBJECTIVES` as a single string value, but the hyperparameter tuning examples on the model pages (for example `create-kmeans.md`, `create-glm.md` and `create-dnn-models.md`) pass a one-element array such as `HPARAM_TUNING_OBJECTIVES=['ROC_AUC']`; only one objective is supported. Use the one-element array form of the examples."),
    ('bigqueryml-sql/create-dnn-models.md',
     None,
     None,
     '- Conflicting official statements: the `HIDDEN_UNITS` section says that the middle number of the array defines the latent space and that the number of layers must be odd, which describes autoencoder models (`create-autoencoder.md`); the same section gives the DNN examples `[256, 128, 64]` and the two-layer candidate `struct([8, 16])`. These two statements match the autoencoder page and are not confirmed for DNN models; the examples in this section, including the two-layer candidate, are the DNN forms the source gives.'),
    ('bigqueryml-sql/create-glm.md',
     None,
     None,
     '- Corrected from the official docs: the class weights example says "The label columns are `label1`, `label2`, and `label3`"; these are the class labels (values) of the one label column, as each `CLASS_WEIGHTS` struct contains "a `STRING` value that specifies the class label" and a weight, and `INPUT_LABEL_COLS` is "The name of the label column in the training data".'),
    ('bigqueryml-sql/create-contribution-analysis.md',
     "Adapted (not in the official docs): `CREATE (OR REPLACE) MODEL` is written `CREATE OR REPLACE MODEL`, as in the syntax of this page.\n\n```sql\nCREATE OR REPLACE MODEL `myproject.mydataset.ca_model`\n  OPTIONS(\n    MODEL_TYPE = 'CONTRIBUTION_ANALYSIS',\n    CONTRIBUTION_METRIC = 'SUM(house_price)',",
     "Adapted (not in the official docs): `CREATE (OR REPLACE) MODEL` is written `CREATE OR REPLACE MODEL`, as in the syntax of this page; the input query selects only the columns that the options reference, as the `query_statement` section requires.\n\n```sql\nCREATE OR REPLACE MODEL `myproject.mydataset.ca_model`\n  OPTIONS(\n    MODEL_TYPE = 'CONTRIBUTION_ANALYSIS',\n    CONTRIBUTION_METRIC = 'SUM(house_price)',",
     None),
    ('bigqueryml-sql/create-contribution-analysis.md',
     "SELECT * FROM mydataset.house_sales WHERE state = 'WA';",
     "SELECT house_price, city, floor_space, dataset_type\nFROM mydataset.house_sales WHERE state = 'WA';",
     '- Corrected from the official docs: example 1 selects `SELECT *` from `mydataset.house_sales`, which also returns `state` and any other columns; the `query_statement` section says the input must contain exactly the columns referenced in `CONTRIBUTION_METRIC`, `DIMENSION_ID_COLS` and `IS_TEST_COL`, so the example selects `house_price`, `city`, `floor_space` and `dataset_type`.'),
    ('bigqueryml-sql/create-boosted-tree.md',
     None,
     None,
     '- Conflicting official statements: these hyperparameter tuning examples include values outside the valid range that the same option section gives: `NUM_PARALLEL_TREE = HPARAM_RANGE(1, 5)` (valid range `(1, ∞]`); `NUM_PARALLEL_TREE = HPARAM_CANDIDATES([0, 1, 3, 5])` (valid range `(1, ∞]`); `MAX_TREE_DEPTH = HPARAM_RANGE(0, 4)` (valid range `(1, 20]`); `MAX_TREE_DEPTH = HPARAM_CANDIDATES([1, 5, 10, 15])` (valid range `(1, 20]`); `DROPOUT = HPARAM_RANGE(0, 0.6)` (valid range `(0, 1.0]`); `DROPOUT = HPARAM_CANDIDATES([0, 0.1, 0.2, 0.6])` (valid range `(0, 1.0]`); `L2_REG = HPARAM_CANDIDATES([0, 1.0, 3.0, 5.0])` (valid range `(0, ∞)`); `LEARN_RATE = HPARAM_RANGE(0, 0.5)` (valid range `(0, ∞]`); `LEARN_RATE = HPARAM_CANDIDATES([0, 0.1, 0.3, 0.5])` (valid range `(0, ∞]`); `SUBSAMPLE = HPARAM_RANGE(0, 0.6)` (valid range `(0, 1.0]`); `SUBSAMPLE = HPARAM_CANDIDATES([0, 0.1, 0.2, 0.6])` (valid range `(0, 1.0]`). Keep `HPARAM_RANGE` bounds and `HPARAM_CANDIDATES` values inside the stated valid range.'),
    ('bigqueryml-sql/create-dnn-models.md',
     None,
     None,
     '- Conflicting official statements: these hyperparameter tuning examples include values outside the valid range that the same option section gives: `L2_REG = HPARAM_CANDIDATES([0, 1.0, 3.0, 5.0])` (valid range `(0, ∞)`). Keep `HPARAM_RANGE` bounds and `HPARAM_CANDIDATES` values inside the stated valid range.'),
    ('bigqueryml-sql/create-glm.md',
     None,
     None,
     '- Conflicting official statements: these hyperparameter tuning examples include values outside the valid range that the same option section gives: `L2_REG = HPARAM_CANDIDATES([0, 1.0, 3.0, 5.0])` (valid range `(0, ∞)`). Keep `HPARAM_RANGE` bounds and `HPARAM_CANDIDATES` values inside the stated valid range.'),
    ('bigqueryml-sql/create-matrix-factorization.md',
     None,
     None,
     '- Conflicting official statements: these hyperparameter tuning examples include values outside the valid range that the same option section gives: `WALS_ALPHA = HPARAM_RANGE(0, 5.0)` (valid range `(0, ∞]`); `WALS_ALPHA = HPARAM_CANDIDATES([0, 1.0, 3.0, 5.0])` (valid range `(0, ∞]`); `L2_REG = HPARAM_CANDIDATES([0, 1.0, 3.0, 5.0])` (valid range `(0, ∞)`). Keep `HPARAM_RANGE` bounds and `HPARAM_CANDIDATES` values inside the stated valid range.'),
    ('bigqueryml-sql/create-random-forest.md',
     None,
     None,
     '- Conflicting official statements: these hyperparameter tuning examples include values outside the valid range that the same option section gives: `MAX_TREE_DEPTH = HPARAM_RANGE(1, 4)` (valid range `(1, 20]`); `L2_REG = HPARAM_CANDIDATES([0, 1.0, 3.0, 5.0])` (valid range `(0, ∞)`); `SUBSAMPLE = HPARAM_RANGE(0, 0.6)` (valid range `(0, 1.0]`); `SUBSAMPLE = HPARAM_CANDIDATES([0, 0.1, 0.2, 0.6])` (valid range `(0, 1.0]`). Keep `HPARAM_RANGE` bounds and `HPARAM_CANDIDATES` values inside the stated valid range.'),
    ('bigqueryml-sql/create-wnd-models.md',
     None,
     None,
     '- Conflicting official statements: these hyperparameter tuning examples include values outside the valid range that the same option section gives: `L2_REG = HPARAM_CANDIDATES([0, 1.0, 3.0, 5.0])` (valid range `(0, ∞)`). Keep `HPARAM_RANGE` bounds and `HPARAM_CANDIDATES` values inside the stated valid range.'),
    ('bigqueryml-sql/create-multivariate-time-series.md',
     "```sql\nCREATE OR REPLACE MODEL mydataset.arima_model\n  OPTIONS (\n    model_type = 'ARIMA_PLUS_XREG',\n    -- Don't specify HOLIDAY_REGION\n    ...) AS (\n        training_data AS (SELECT * FROM mydataset.timeseries_data),\n        custom_holiday AS (\n            SELECT *\n            FROM bigquery-public-data.ml_datasets.holiday\n            WHERE\n              region = 'US'\n              AND (holiday_name != 'Christmas' OR holiday_name != 'NewYear')\n          )\n      );\n",
     "Adapted (not in the official docs): the query reads the `holidays_and_events_for_forecasting` public table that the text names, and the two conditions are joined with `AND` so that both holidays are excluded.\n\n```sql\nCREATE OR REPLACE MODEL mydataset.arima_model\n  OPTIONS (\n    model_type = 'ARIMA_PLUS_XREG',\n    -- Don't specify HOLIDAY_REGION\n    ...) AS (\n        training_data AS (SELECT * FROM mydataset.timeseries_data),\n        custom_holiday AS (\n            SELECT *\n            FROM bigquery-public-data.ml_datasets.holidays_and_events_for_forecasting\n            WHERE\n              region = 'US'\n              AND (holiday_name != 'Christmas' AND holiday_name != 'NewYear')\n          )\n      );\n",
     '- Corrected from the official docs: the "Model a subset of built-in holidays" example reads `bigquery-public-data.ml_datasets.holiday` and filters with `holiday_name != \'Christmas\' OR holiday_name != \'NewYear\'`, which is true for every holiday name; the text names the `bigquery-public-data.ml_datasets.holidays_and_events_for_forecasting` table, so the example reads that table and uses `AND`. The text says `NewYears`, while the code and the table\'s example rows use `NewYear`.'),
    ('bigqueryml-sql/create-time-series.md',
     "```googlesql\nCREATE OR REPLACE MODEL `mydataset.arima_model`\n  OPTIONS (\n    model_type = 'ARIMA_PLUS',\n    -- Don't specify HOLIDAY_REGION\n    ...) AS (\n        training_data AS (SELECT * FROM `mydataset.timeseries_data`),\n        custom_holiday AS (\n            SELECT *\n            FROM `bigquery-public-data.ml_datasets.holiday`\n            WHERE\n              region = 'US'\n              AND (holiday_name != 'Christmas' OR holiday_name != 'NewYear')\n          )\n      );\n",
     "Adapted (not in the official docs): the query reads the `holidays_and_events_for_forecasting` public table that the text names, and the two conditions are joined with `AND` so that both holidays are excluded.\n\n```googlesql\nCREATE OR REPLACE MODEL `mydataset.arima_model`\n  OPTIONS (\n    model_type = 'ARIMA_PLUS',\n    -- Don't specify HOLIDAY_REGION\n    ...) AS (\n        training_data AS (SELECT * FROM `mydataset.timeseries_data`),\n        custom_holiday AS (\n            SELECT *\n            FROM `bigquery-public-data.ml_datasets.holidays_and_events_for_forecasting`\n            WHERE\n              region = 'US'\n              AND (holiday_name != 'Christmas' AND holiday_name != 'NewYear')\n          )\n      );\n",
     '- Corrected from the official docs: the "Model a subset of built-in holidays" example reads `bigquery-public-data.ml_datasets.holiday` and filters with `holiday_name != \'Christmas\' OR holiday_name != \'NewYear\'`, which is true for every holiday name; the text names the `bigquery-public-data.ml_datasets.holidays_and_events_for_forecasting` table, so the example reads that table and uses `AND`. The text says `NewYears`, while the code and the table\'s example rows use `NewYear`.'),
    ('bigqueryml-sql/create-remote-model-tuned.md',
     '`SELECT AS hint AS prompt, label FROM mydataset.mytable`',
     '`SELECT hint AS prompt, label FROM mydataset.mytable`',
     '- Corrected from the official docs: the `prompt_column` and `label_column` alias examples are written `SELECT AS hint AS prompt, label ...` and `SELECT AS prompt, feature AS label ...`, which are not valid GoogleSQL; the extra `AS` after `SELECT` is removed.'),
    ('bigqueryml-sql/create-remote-model-tuned.md',
     '`SELECT AS prompt, feature AS label FROM mydataset.mytable`',
     '`SELECT prompt, feature AS label FROM mydataset.mytable`',
     None),
    ('bigqueryml-sql/create-remote-model-tuned.md',
     '  The first <var translate="no">n</var> rows are used as evaluation data',
     '  The last <var translate="no">n</var> rows are used as evaluation data',
     '- Corrected from the official docs: the `SEQ` description under `DATA_SPLIT_METHOD` says the first n rows (sorted smallest to largest) are used as evaluation data, but the next sentence (rows smaller than the threshold are training data), the `DATA_SPLIT_COL` section and the other model pages say the last n rows; "first" is changed to "last". Here n is the number of rows that corresponds to the `DATA_SPLIT_EVAL_FRACTION` fraction.'),
    ('bigqueryml-sql/create-remote-model-tuned.md',
     None,
     None,
     '- Conflicting official statements: the `MAX_ITERATIONS` description says that for Gemini models the default is the number of rows in the input data (one epoch), but its Arguments give a default of `300`. The source does not say which models the `300` default applies to.'),
    ('bigqueryml-sql/create-time-series.md',
     "```googlesql\nCREATE OR REPLACE MODEL `mydataset.arima_model`\n  OPTIONS (\n    model_type = 'ARIMA_PLUS',\n    holiday_region = 'US',...) AS (\n        training_data AS (SELECT * FROM `mydataset`.timeseries_data`),\n        custom_holiday AS (\n            SELECT\n              'US' AS region,\n              'members_day' AS holiday_name,\n              primary_date,\n              2 AS preholiday_days,\n              2 AS postholiday_days\n            FROM\n              UNNEST(\n                [\n                  DATE('2016-06-15'),\n                  DATE('2017-06-07'),\n                  DATE('2018-06-06')])\n                AS primary_date\n          )\n      );\n",
     "Adapted (not in the official docs): the table name is written `` `mydataset.timeseries_data` `` with one pair of backticks.\n\n```googlesql\nCREATE OR REPLACE MODEL `mydataset.arima_model`\n  OPTIONS (\n    model_type = 'ARIMA_PLUS',\n    holiday_region = 'US',...) AS (\n        training_data AS (SELECT * FROM `mydataset.timeseries_data`),\n        custom_holiday AS (\n            SELECT\n              'US' AS region,\n              'members_day' AS holiday_name,\n              primary_date,\n              2 AS preholiday_days,\n              2 AS postholiday_days\n            FROM\n              UNNEST(\n                [\n                  DATE('2016-06-15'),\n                  DATE('2017-06-07'),\n                  DATE('2018-06-06')])\n                AS primary_date\n          )\n      );\n",
     '- Corrected from the official docs: the custom holiday example writes ``FROM `mydataset`.timeseries_data` ``, whose backticks do not match; it is written ``FROM `mydataset.timeseries_data` ``.'),
    ('bigqueryml-sql/create-time-series.md',
     '[`HIERACHICAL_TIME_SERIES_ID_COLS`](https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-time-series#hierachical_time_series_id_cols) option',
     '[`HIERARCHICAL_TIME_SERIES_COLS`](#hierarchical_time_series_cols) option',
     '- Corrected from the official docs: the hierarchical time series section names the option `HIERACHICAL_TIME_SERIES_ID_COLS` and links to an anchor that does not exist; the option in the syntax and its section is `HIERARCHICAL_TIME_SERIES_COLS`.'),
    ('bigqueryml-sql/create-time-series.md',
     'A `FLOAT_64` value greater than or equal to',
     'A `FLOAT64` value greater than or equal to',
     '- Corrected from the official docs: the `FORECAST_LIMIT_LOWER_BOUND` and `FORECAST_LIMIT_UPPER_BOUND` arguments are given the type `FLOAT_64`; the GoogleSQL type is `FLOAT64`.'),
    ('bigqueryml-sql/create-time-series.md',
     'A `FLOAT_64` value less than or equal to',
     'A `FLOAT64` value less than or equal to',
     None),
    ('bigqueryml-sql/create-time-series.md',
     None,
     None,
     "- Corrected from the official docs: the query `SELECT * FROM bigquery-public-data.ml_datasets.holidays_and_events_for_forecasting WHERE region = region`, given for seeing the holidays of a region, compares the column with itself and returns every region; write a region code string on the right side, such as `region = 'US'`."),
    ('bigqueryml-sql/create-multivariate-time-series.md',
     None,
     None,
     "- Corrected from the official docs: the query `SELECT * FROM bigquery-public-data.ml_datasets.holidays_and_events_for_forecasting WHERE region = region`, given for seeing the holidays of a region, compares the column with itself and returns every region; write a region code string on the right side, such as `region = 'US'`."),
    ('bigqueryml-sql/create-tensorflow.md',
     None,
     None,
     "- Corrected from the official docs: the list of functions that don't support TensorFlow models names `ML.CONFUSION` and `ML.FEATURE`, which are not BigQuery ML function names. `ML.CONFUSION` is read as `ML.CONFUSION_MATRIX`; `ML.FEATURE` matches no single function (`ML.FEATURE_INFO` and `ML.FEATURE_IMPORTANCE` both exist), and the source does not say which one is meant."),
    ('bigqueryml-sql/decode-image.md',
     '```googlesql\nCREATE OR REPLACE TABLE `my_dataset.decoded_images`\n  AS (SELECT ML.DECODE_IMAGE(data) AS decoded_image\n  FROM `my_dataset.object_table`);\n',
     'Adapted (not in the official docs): the table also keeps the `uri` column, which the inference query selects.\n\n```googlesql\nCREATE OR REPLACE TABLE `my_dataset.decoded_images`\n  AS (SELECT uri, ML.DECODE_IMAGE(data) AS decoded_image\n  FROM `my_dataset.object_table`);\n',
     '- Corrected from the official docs: the decoded images tables in the examples that write `ML.DECODE_IMAGE` results to a table keep only `decoded_image`, but the inference queries select `uri`; the tables also keep `uri`. The resize example also lacks the comma after `ML.DECODE_IMAGE(data)` in `ML.RESIZE_IMAGE`, which is added.'),
    ('bigqueryml-sql/decode-image.md',
     '```googlesql\nCREATE OR REPLACE TABLE `my_dataset.decoded_images`\n  AS (SELECT ML.RESIZE_IMAGE(ML.DECODE_IMAGE(data) 480, 480, FALSE) AS decoded_image\n  FROM `my_dataset.object_table`);\n',
     'Adapted (not in the official docs): the missing comma after `ML.DECODE_IMAGE(data)` is added, and the table also keeps the `uri` column, which the inference query selects.\n\n```googlesql\nCREATE OR REPLACE TABLE `my_dataset.decoded_images`\n  AS (SELECT uri, ML.RESIZE_IMAGE(ML.DECODE_IMAGE(data), 480, 480, FALSE) AS decoded_image\n  FROM `my_dataset.object_table`);\n',
     None),
    ('bigqueryml-sql/decode-image.md',
     '```googlesql\nSELECT * FROM\n  ML.PREDICT(\n    MODEL `my_dataset.mixed_model`,\n    (SELECT uri, ML.RESIZE_IMAGE(ML.DECODE_IMAGE(my_dataset.my_object_table.data), 224, 224, FALSE) AS f_img,\n      my_dataset.image_description.description AS f_txt\n    FROM `my_dataset.object_table`\n    JOIN `my_dataset.image_description`\n    ON object_table.uri = image_description.uri)\n  );\n',
     'Adapted (not in the official docs): the columns are qualified with the table names used in `FROM` and `JOIN` (`object_table`, `image_description`), and `uri` is qualified because both tables have it.\n\n```googlesql\nSELECT * FROM\n  ML.PREDICT(\n    MODEL `my_dataset.mixed_model`,\n    (SELECT object_table.uri, ML.RESIZE_IMAGE(ML.DECODE_IMAGE(object_table.data), 224, 224, FALSE) AS f_img,\n      image_description.description AS f_txt\n    FROM `my_dataset.object_table`\n    JOIN `my_dataset.image_description`\n    ON object_table.uri = image_description.uri)\n  );\n',
     '- Corrected from the official docs: the example that joins the object table with `my_dataset.image_description` qualifies the image column as `my_dataset.my_object_table.data` although the `FROM` clause reads `my_dataset.object_table`, and selects the unqualified `uri` that both joined tables have; the columns are qualified as `object_table.uri`, `object_table.data` and `image_description.description`.'),
    ('bigqueryml-sql/predict.md',
     '```googlesql\nCREATE OR REPLACE TABLE `my_dataset.decoded_images`\n  AS (SELECT ML.DECODE_IMAGE(data) AS decoded_image\n  FROM `my_dataset.object_table`);\n',
     'Adapted (not in the official docs): the table also keeps the `uri` column, which the inference query selects.\n\n```googlesql\nCREATE OR REPLACE TABLE `my_dataset.decoded_images`\n  AS (SELECT uri, ML.DECODE_IMAGE(data) AS decoded_image\n  FROM `my_dataset.object_table`);\n',
     '- Corrected from the official docs: the decoded images tables in the examples that write `ML.DECODE_IMAGE` results to a table keep only `decoded_image`, but the inference queries select `uri`; the tables also keep `uri`. The resize example also lacks the comma after `ML.DECODE_IMAGE(data)` in `ML.RESIZE_IMAGE`, which is added.'),
    ('bigqueryml-sql/predict.md',
     '```googlesql\nCREATE OR REPLACE TABLE `my_dataset.decoded_images`\n  AS (SELECT ML.RESIZE_IMAGE(ML.DECODE_IMAGE(data) 480, 480, FALSE) AS decoded_image\n  FROM `my_dataset.object_table`);\n',
     'Adapted (not in the official docs): the missing comma after `ML.DECODE_IMAGE(data)` is added, and the table also keeps the `uri` column, which the inference query selects.\n\n```googlesql\nCREATE OR REPLACE TABLE `my_dataset.decoded_images`\n  AS (SELECT uri, ML.RESIZE_IMAGE(ML.DECODE_IMAGE(data), 480, 480, FALSE) AS decoded_image\n  FROM `my_dataset.object_table`);\n',
     None),
    ('bigqueryml-sql/predict.md',
     '```googlesql\nSELECT * FROM\n  ML.PREDICT(\n    MODEL `my_dataset.mixed_model`,\n    (SELECT uri, ML.RESIZE_IMAGE(ML.DECODE_IMAGE(my_dataset.my_object_table.data), 224, 224, FALSE) AS f_img,\n      my_dataset.image_description.description AS f_txt\n    FROM `my_dataset.object_table`\n    JOIN `my_dataset.image_description`\n    ON object_table.uri = image_description.uri)\n  );\n',
     'Adapted (not in the official docs): the columns are qualified with the table names used in `FROM` and `JOIN` (`object_table`, `image_description`), and `uri` is qualified because both tables have it.\n\n```googlesql\nSELECT * FROM\n  ML.PREDICT(\n    MODEL `my_dataset.mixed_model`,\n    (SELECT object_table.uri, ML.RESIZE_IMAGE(ML.DECODE_IMAGE(object_table.data), 224, 224, FALSE) AS f_img,\n      image_description.description AS f_txt\n    FROM `my_dataset.object_table`\n    JOIN `my_dataset.image_description`\n    ON object_table.uri = image_description.uri)\n  );\n',
     '- Corrected from the official docs: the example that joins the object table with `my_dataset.image_description` qualifies the image column as `my_dataset.my_object_table.data` although the `FROM` clause reads `my_dataset.object_table`, and selects the unqualified `uri` that both joined tables have; the columns are qualified as `object_table.uri`, `object_table.data` and `image_description.description`.'),
    ('bigqueryml-sql/create-wnd-models.md',
     None,
     None,
     '- Conflicting official statements: the `HIDDEN_UNITS` section says that the middle number of the array defines the latent space and that the number of layers must be odd, which describes autoencoder models (`create-autoencoder.md`); the same section gives the Wide-and-Deep examples `[256, 128, 64]` and the two-layer candidate `struct([8, 16])`. These two statements match the autoencoder page and are not confirmed for Wide-and-Deep models; the examples in this section, including the two-layer candidate, are the forms the source gives.'),
    ('bigqueryml-sql/entity-feature-time.md',
     '```sql\nML.ENTITY_FEATURES_AT_TIME(\n   { TABLE `PROJECT_ID.DATASET.FEATURE_TABLE_NAME` | (FEATURE_QUERY_STATEMENT) },\n   { TABLE `PROJECT_ID.DATASET.ENTITY_TIME_TABLE_NAME` | (ENTITY_TIME_QUERY_STATEMENT) },\n   [, NUM_ROWS => INT64][, IGNORE_FEATURE_NULLS => BOOL])\n',
     'Adapted (not in the official docs): the comma after the second argument is removed, because each optional argument starts with its own comma.\n\n```sql\nML.ENTITY_FEATURES_AT_TIME(\n   { TABLE `PROJECT_ID.DATASET.FEATURE_TABLE_NAME` | (FEATURE_QUERY_STATEMENT) },\n   { TABLE `PROJECT_ID.DATASET.ENTITY_TIME_TABLE_NAME` | (ENTITY_TIME_QUERY_STATEMENT) }\n   [, NUM_ROWS => INT64][, IGNORE_FEATURE_NULLS => BOOL])\n',
     '- Corrected from the official docs: the syntax ends the second argument with a comma and then starts each optional argument with `[, ...]`, which gives a doubled or trailing comma; the comma after the second argument is removed (the `ML.FEATURES_AT_TIME` syntax in `feature-time.md` has the same form without it).'),
    ('bigqueryml-sql/entity-feature-time.md',
     '```sql\nCREATE OR REPLACE\n  `mydataset.mymodel` OPTIONS (WARM_START = TRUE)\nAS\nSELECT * EXCEPT (feature_timestamp, entity_id)\nFROM\n  ML.ENTITY_FEATURES_AT_TIME(\n    TABLE `mydataset.feature_table`,\n    TABLE `mydataset.entity_time_table`,\n    num_rows => 1,\n    ignore_feature_nulls => TRUE);\n',
     'Adapted (not in the official docs): the `MODEL` keyword, which `CREATE OR REPLACE` requires, is added.\n\n```sql\nCREATE OR REPLACE MODEL\n  `mydataset.mymodel` OPTIONS (WARM_START = TRUE)\nAS\nSELECT * EXCEPT (feature_timestamp, entity_id)\nFROM\n  ML.ENTITY_FEATURES_AT_TIME(\n    TABLE `mydataset.feature_table`,\n    TABLE `mydataset.entity_time_table`,\n    num_rows => 1,\n    ignore_feature_nulls => TRUE);\n',
     '- Corrected from the official docs: the retraining example writes `CREATE OR REPLACE` followed by the model name without the `MODEL` keyword; it is written `CREATE OR REPLACE MODEL`.'),
    ('bigqueryml-sql/feature-time.md',
     "```sql\nCREATE OR REPLACE\n  `mydataset.mymodel` OPTIONS (WARM_START = TRUE)\nAS\nSELECT * EXCEPT (feature_timestamp, entity_id)\nFROM\n  ML.FEATURES_AT_TIME(\n    TABLE `mydataset.feature_table`,\n    time => '2023-01-01 12:00:00+00',\n    num_rows => 1,\n    ignore_feature_nulls => TRUE);\n",
     "Adapted (not in the official docs): the `MODEL` keyword, which `CREATE OR REPLACE` requires, is added.\n\n```sql\nCREATE OR REPLACE MODEL\n  `mydataset.mymodel` OPTIONS (WARM_START = TRUE)\nAS\nSELECT * EXCEPT (feature_timestamp, entity_id)\nFROM\n  ML.FEATURES_AT_TIME(\n    TABLE `mydataset.feature_table`,\n    time => '2023-01-01 12:00:00+00',\n    num_rows => 1,\n    ignore_feature_nulls => TRUE);\n",
     '- Corrected from the official docs: the retraining example writes `CREATE OR REPLACE` followed by the model name without the `MODEL` keyword; it is written `CREATE OR REPLACE MODEL`.'),
    ('bigqueryml-sql/describe-data.md',
     '- `BYTE`\n- `DATE`\n- `DATETIME`\n- `TIME`\n- `TIMESTAMP`\n- `ARRAY<STRUCT<INT64, FLOAT64>>`',
     '- `BYTES`\n- `DATE`\n- `DATETIME`\n- `TIME`\n- `TIMESTAMP`\n- `ARRAY<STRUCT<INT64, FLOAT64>>`',
     '- Corrected from the official docs: the lists of supported input column types name `BYTE`; the GoogleSQL type is `BYTES`.'),
    ('bigqueryml-sql/describe-data.md',
     'return the same statistics as `STRING` columns:\n  - `BOOL`\n  - `BYTE`\n',
     'return the same statistics as `STRING` columns:\n  - `BOOL`\n  - `BYTES`\n',
     None),
    ('bigqueryml-sql/describe-data.md',
     '- `STRUCT` columns that contain any of the following types:\n  - Numeric types\n  - `STRING`\n  - `BOOL`\n  - `BYTE`\n',
     '- `STRUCT` columns that contain any of the following types:\n  - Numeric types\n  - `STRING`\n  - `BOOL`\n  - `BYTES`\n',
     None),
    ('bigqueryml-sql/describe-data.md',
     '- `ARRAY` columns that contain any of the following types:\n  - Numeric types\n  - `STRING`\n  - `BOOL`\n  - `BYTE`\n',
     '- `ARRAY` columns that contain any of the following types:\n  - Numeric types\n  - `STRING`\n  - `BOOL`\n  - `BYTES`\n',
     None),
    ('bigqueryml-sql/detect-anomalies.md',
     '- `time_series_timestamp`: a `STRING` value that contains the timestamp column',
     '- `time_series_timestamp`: a `TIMESTAMP` value that contains the timestamp column',
     '- Corrected from the official docs: the `ARIMA_PLUS` output describes `time_series_timestamp` and `time_series_data` as `STRING` values and then says the columns have the types `TIMESTAMP` and `FLOAT64`; they are written as `TIMESTAMP` and `FLOAT64` values (the `AI.DETECT_ANOMALIES` page also gives `TIMESTAMP`).'),
    ('bigqueryml-sql/detect-anomalies.md',
     '- `time_series_data`: a `STRING` value that contains the data column',
     '- `time_series_data`: a `FLOAT64` value that contains the data column',
     None),
    ('bigqueryml-sql/evaluate.md',
     None,
     None,
     '- Conflicting official statements: for `ARIMA_PLUS` and `ARIMA_PLUS_XREG` models with `perform_aggregation` set to `FALSE`, `time_series_timestamp_col`, `time_series_data_col` and `forecasted_time_series_data_col` are described as `STRING` values while their name and type are inherited from the `CREATE MODEL` options; the `STRING` type is not confirmed (`ML.DETECT_ANOMALIES` gives `TIMESTAMP` and `FLOAT64` for the same columns).'),
    ('bigqueryml-sql/create.md',
     "```sql\n{CREATE MODEL | CREATE MODEL IF NOT EXISTS | CREATE OR REPLACE MODEL}\nmodel_name\n[TRANSFORM (select_list)]\n[INPUT (field_name field_type)\n OUTPUT (field_name field_type)]\n[REMOTE WITH CONNECTION {`connection_name` | DEFAULT}]\n[OPTIONS(model_option_list)]\n[AS {query_statement |\n  (\n    training_data AS (query_statement),\n    custom_holiday AS (holiday_statement)\n  )}]\n\nmodel_option_list:\n    MODEL_TYPE = { 'LINEAR_REG' |\n      'LOGISTIC_REG' |\n      'KMEANS' |\n      'MATRIX_FACTORIZATION' |\n      'PCA' |\n      'AUTOENCODER' |\n      'AUTOML_CLASSIFIER' |\n      'AUTOML_REGRESSOR' |\n      'BOOSTED_TREE_CLASSIFIER' |\n      'BOOSTED_TREE_REGRESSOR' |\n      'RANDOM_FOREST_CLASSIFIER' |\n      'RANDOM_FOREST_REGRESSOR' |\n      'DNN_CLASSIFIER' |\n      'DNN_REGRESSOR' |\n      'DNN_LINEAR_COMBINED_CLASSIFIER' |\n      'DNN_LINEAR_COMBINED_REGRESSOR' |\n      'ARIMA_PLUS' |\n      'ARIMA_PLUS_XREG' |\n      'TENSORFLOW' |\n      'TENSORFLOW_LITE' |\n      'ONNX' |\n      'XGBOOST' |\n      'CONTRIBUTION_ANALYSIS'}\n    [, MODEL_REGISTRY = { 'VERTEX_AI' } ]\n    [, VERTEX_AI_MODEL_ID = string_value ]\n    [, VERTEX_AI_MODEL_VERSION_ALIASES = string_array ]\n    [, INPUT_LABEL_COLS = string_array ]\n    [, MAX_ITERATIONS = int64_value ]\n    [, EARLY_STOP = { TRUE | FALSE } ]\n    [, MIN_REL_PROGRESS = float64_value ]\n    [, DATA_SPLIT_METHOD = { 'AUTO_SPLIT' | 'RANDOM' | 'CUSTOM' | 'SEQ' | 'NO_SPLIT' } ]\n    [, DATA_SPLIT_EVAL_FRACTION = float64_value ]\n    [, DATA_SPLIT_TEST_FRACTION = float64_value ]\n    [, DATA_SPLIT_COL = string_value ]\n    [, OPTIMIZE_STRATEGY = { 'AUTO_STRATEGY' | 'BATCH_GRADIENT_DESCENT' | 'NORMAL_EQUATION' } ]\n    [, L1_REG = float64_value ]\n    [, L2_REG = float64_value ]\n    [, LEARN_RATE_STRATEGY = { 'LINE_SEARCH' | 'CONSTANT' } ]\n    [, LEARN_RATE = float64_value ]\n    [, LS_INIT_LEARN_RATE = float64_value ]\n    [, WARM_START = { TRUE | FALSE } ]\n    [, AUTO_CLASS_WEIGHTS = { TRUE | FALSE } ]\n    [, CLASS_WEIGHTS = struct_array ]\n    [, INSTANCE_WEIGHT_COL = string_value ]\n    [, NUM_CLUSTERS = int64_value ]\n    [, KMEANS_INIT_METHOD = { 'RANDOM' | 'KMEANS++' | 'CUSTOM' } ]\n    [, KMEANS_INIT_COL = string_value ]\n    [, DISTANCE_TYPE = { 'EUCLIDEAN' | 'COSINE' } ]\n    [, STANDARDIZE_FEATURES = { TRUE | FALSE } ]\n    [, MODEL_PATH = string_value ]\n    [, BUDGET_HOURS = float64_value ]\n    [, OPTIMIZATION_OBJECTIVE = { string_value | struct_value } ]\n    [, FEEDBACK_TYPE = {'EXPLICIT' | 'IMPLICIT'} ]\n    [, NUM_FACTORS = int64_value ]\n    [, USER_COL = string_value ]\n    [, ITEM_COL = string_value ]\n    [, RATING_COL = string_value ]\n    [, WALS_ALPHA = float64_value ]\n    [, BOOSTER_TYPE = { 'gbtree' | 'dart'} ]\n    [, NUM_PARALLEL_TREE = int64_value ]\n    [, DART_NORMALIZE_TYPE = { 'tree' | 'forest'} ]\n    [, TREE_METHOD = { 'auto' | 'exact' | 'approx' | 'hist'} ]\n    [, MIN_TREE_CHILD_WEIGHT = float64_value ]\n    [, COLSAMPLE_BYTREE = float64_value ]\n    [, COLSAMPLE_BYLEVEL = float64_value ]\n    [, COLSAMPLE_BYNODE = float64_value ]\n    [, MIN_SPLIT_LOSS = float64_value ]\n    [, MAX_TREE_DEPTH = int64_value ]\n    [, SUBSAMPLE = float64_value ]\n    [, ACTIVATION_FN = { 'RELU' | 'RELU6' | 'CRELU' | 'ELU' | 'SELU' | 'SIGMOID' | 'TANH' } ]\n    [, BATCH_SIZE = int64_value ]\n    [, DROPOUT = float64_value ]\n    [, HIDDEN_UNITS = int_array ]\n    [, OPTIMIZER = { 'ADAGRAD' | 'ADAM' | 'FTRL' | 'RMSPROP' | 'SGD' } ]\n    [, TIME_SERIES_TIMESTAMP_COL = string_value ]\n    [, TIME_SERIES_DATA_COL = string_value ]\n    [, TIME_SERIES_ID_COL = { string_value | string_array } ]\n    [, HORIZON = int64_value ]\n    [, AUTO_ARIMA = { TRUE | FALSE } ]\n    [, AUTO_ARIMA_MAX_ORDER = int64_value ]\n    [, AUTO_ARIMA_MIN_ORDER = int64_value ]\n    [, NON_SEASONAL_ORDER = (int64_value, int64_value, int64_value) ]\n    [, DATA_FREQUENCY = { 'AUTO_FREQUENCY' | 'PER_MINUTE' | 'HOURLY' | 'DAILY' | 'WEEKLY' | ... } ]\n    [, FORECAST_LIMIT_LOWER_BOUND = float64_value  ]\n    [, FORECAST_LIMIT_UPPER_BOUND = float64_value  ]\n    [, INCLUDE_DRIFT = { TRUE | FALSE } ]\n    [, HOLIDAY_REGION = { 'GLOBAL' | 'NA' | 'JAPAC' | 'EMEA' | 'LAC' | 'AE' | ... } ]\n    [, CLEAN_SPIKES_AND_DIPS = { TRUE | FALSE } ]\n    [, ADJUST_STEP_CHANGES = { TRUE | FALSE } ]\n    [, DECOMPOSE_TIME_SERIES = { TRUE | FALSE } ]\n    [, HIERARCHICAL_TIME_SERIES_COLS = { string_array } ]\n    [, ENABLE_GLOBAL_EXPLAIN = { TRUE | FALSE } ]\n    [, APPROX_GLOBAL_FEATURE_CONTRIB = { TRUE | FALSE }]\n    [, CALCULATE_P_VALUES = { TRUE | FALSE } ]\n    [, FIT_INTERCEPT = { TRUE | FALSE } ]\n    [, CATEGORY_ENCODING_METHOD = { 'ONE_HOT_ENCODING' | 'DUMMY_ENCODING' |\n      'LABEL_ENCODING' | 'TARGET_ENCODING' } ]\n    [, { ENDPOINT = string_value |\n      HUGGING_FACE_MODEL_ID = string_value |\n      MODEL_GARDEN_MODEL_NAME = string_value} ]\n    [, HUGGING_FACE_TOKEN = string_value ]\n    [, MACHINE_TYPE = string_value ]\n    [, MIN_REPLICA_COUNT = int64_value ]\n    [, MAX_REPLICA_COUNT = int64_value ]\n    [, RESERVATION_AFFINITY_TYPE = { 'NO_RESERVATION' | 'ANY_RESERVATION' | 'SPECIFIC_RESERVATION' } ]\n    [, RESERVATION_AFFINITY_KEY = string_value ]\n    [, RESERVATION_AFFINITY_VALUES = string_array ]\n    [, ENDPOINT_IDLE_TTL = interval_value ]\n    [, REMOTE_SERVICE_TYPE = { 'CLOUD_AI_VISION_V1' | 'CLOUD_AI_NATURAL_LANGUAGE_V1' |\n      'CLOUD_AI_TRANSLATE_V3' } ]\n    [, NUM_TRIALS = int64_value, ]\n    [, MAX_PARALLEL_TRIALS = int64_value ]\n    [, HPARAM_TUNING_ALGORITHM = { 'VIZIER_DEFAULT' | 'RANDOM_SEARCH' | 'GRID_SEARCH' } ]\n    [, HPARAM_TUNING_OBJECTIVES = { 'R2_SCORE' | 'ROC_AUC' | ... } ]\n    [, NUM_PRINCIPAL_COMPONENTS = int64_value ]\n    [, PCA_EXPLAINED_VARIANCE_RATIO = float64_value ]\n    [, SCALE_FEATURES = { TRUE | FALSE } ]\n    [, PCA_SOLVER = { 'FULL' | 'RANDOMIZED' | 'AUTO' } ]\n    [, TIME_SERIES_LENGTH_FRACTION = float64_value ]\n    [, MIN_TIME_SERIES_LENGTH = int64_value ]\n    [, MAX_TIME_SERIES_LENGTH = int64_value ]\n    [, TREND_SMOOTHING_WINDOW_SIZE = int64_value ]\n    [, SEASONALITIES = string_array ]\n    [, PROMPT_COL = string_value ]\n    [, LEARNING_RATE_MULTIPLIER = float64_value ]\n    [, ACCELERATOR_TYPE = { 'GPU' | 'TPU' } ]\n    [, EVALUATION_TASK = { 'TEXT_GENERATION' | 'CLASSIFICATION' | 'SUMMARIZATION' |\n      'QUESTION_ANSWERING' | 'UNSPECIFIED' } ]\n    [, DOCUMENT_PROCESSOR = string_value ]\n    [, SPEECH_RECOGNIZER = string_value ]\n    [, KMS_KEY_NAME = string_value ]\n    [, CONTRIBUTION_METRIC = string_value ]\n    [, DIMENSION_ID_COLS = string_array ]\n    [, IS_TEST_COL = string_value ]\n    [, MIN_APRIORI_SUPPORT = float64_value ]\n    [, PRUNING_METHOD = {'NO_PRUNING', 'PRUNE_REDUNDANT_INSIGHTS'}  ]\n    [, TOP_K_INSIGHTS_BY_APRIORI_SUPPORT = int64_value ]\n",
     "Adapted (not in the official docs): the trailing comma inside `[, NUM_TRIALS = int64_value, ]` is removed, as in the other options.\n\n```sql\n{CREATE MODEL | CREATE MODEL IF NOT EXISTS | CREATE OR REPLACE MODEL}\nmodel_name\n[TRANSFORM (select_list)]\n[INPUT (field_name field_type)\n OUTPUT (field_name field_type)]\n[REMOTE WITH CONNECTION {`connection_name` | DEFAULT}]\n[OPTIONS(model_option_list)]\n[AS {query_statement |\n  (\n    training_data AS (query_statement),\n    custom_holiday AS (holiday_statement)\n  )}]\n\nmodel_option_list:\n    MODEL_TYPE = { 'LINEAR_REG' |\n      'LOGISTIC_REG' |\n      'KMEANS' |\n      'MATRIX_FACTORIZATION' |\n      'PCA' |\n      'AUTOENCODER' |\n      'AUTOML_CLASSIFIER' |\n      'AUTOML_REGRESSOR' |\n      'BOOSTED_TREE_CLASSIFIER' |\n      'BOOSTED_TREE_REGRESSOR' |\n      'RANDOM_FOREST_CLASSIFIER' |\n      'RANDOM_FOREST_REGRESSOR' |\n      'DNN_CLASSIFIER' |\n      'DNN_REGRESSOR' |\n      'DNN_LINEAR_COMBINED_CLASSIFIER' |\n      'DNN_LINEAR_COMBINED_REGRESSOR' |\n      'ARIMA_PLUS' |\n      'ARIMA_PLUS_XREG' |\n      'TENSORFLOW' |\n      'TENSORFLOW_LITE' |\n      'ONNX' |\n      'XGBOOST' |\n      'CONTRIBUTION_ANALYSIS'}\n    [, MODEL_REGISTRY = { 'VERTEX_AI' } ]\n    [, VERTEX_AI_MODEL_ID = string_value ]\n    [, VERTEX_AI_MODEL_VERSION_ALIASES = string_array ]\n    [, INPUT_LABEL_COLS = string_array ]\n    [, MAX_ITERATIONS = int64_value ]\n    [, EARLY_STOP = { TRUE | FALSE } ]\n    [, MIN_REL_PROGRESS = float64_value ]\n    [, DATA_SPLIT_METHOD = { 'AUTO_SPLIT' | 'RANDOM' | 'CUSTOM' | 'SEQ' | 'NO_SPLIT' } ]\n    [, DATA_SPLIT_EVAL_FRACTION = float64_value ]\n    [, DATA_SPLIT_TEST_FRACTION = float64_value ]\n    [, DATA_SPLIT_COL = string_value ]\n    [, OPTIMIZE_STRATEGY = { 'AUTO_STRATEGY' | 'BATCH_GRADIENT_DESCENT' | 'NORMAL_EQUATION' } ]\n    [, L1_REG = float64_value ]\n    [, L2_REG = float64_value ]\n    [, LEARN_RATE_STRATEGY = { 'LINE_SEARCH' | 'CONSTANT' } ]\n    [, LEARN_RATE = float64_value ]\n    [, LS_INIT_LEARN_RATE = float64_value ]\n    [, WARM_START = { TRUE | FALSE } ]\n    [, AUTO_CLASS_WEIGHTS = { TRUE | FALSE } ]\n    [, CLASS_WEIGHTS = struct_array ]\n    [, INSTANCE_WEIGHT_COL = string_value ]\n    [, NUM_CLUSTERS = int64_value ]\n    [, KMEANS_INIT_METHOD = { 'RANDOM' | 'KMEANS++' | 'CUSTOM' } ]\n    [, KMEANS_INIT_COL = string_value ]\n    [, DISTANCE_TYPE = { 'EUCLIDEAN' | 'COSINE' } ]\n    [, STANDARDIZE_FEATURES = { TRUE | FALSE } ]\n    [, MODEL_PATH = string_value ]\n    [, BUDGET_HOURS = float64_value ]\n    [, OPTIMIZATION_OBJECTIVE = { string_value | struct_value } ]\n    [, FEEDBACK_TYPE = {'EXPLICIT' | 'IMPLICIT'} ]\n    [, NUM_FACTORS = int64_value ]\n    [, USER_COL = string_value ]\n    [, ITEM_COL = string_value ]\n    [, RATING_COL = string_value ]\n    [, WALS_ALPHA = float64_value ]\n    [, BOOSTER_TYPE = { 'gbtree' | 'dart'} ]\n    [, NUM_PARALLEL_TREE = int64_value ]\n    [, DART_NORMALIZE_TYPE = { 'tree' | 'forest'} ]\n    [, TREE_METHOD = { 'auto' | 'exact' | 'approx' | 'hist'} ]\n    [, MIN_TREE_CHILD_WEIGHT = float64_value ]\n    [, COLSAMPLE_BYTREE = float64_value ]\n    [, COLSAMPLE_BYLEVEL = float64_value ]\n    [, COLSAMPLE_BYNODE = float64_value ]\n    [, MIN_SPLIT_LOSS = float64_value ]\n    [, MAX_TREE_DEPTH = int64_value ]\n    [, SUBSAMPLE = float64_value ]\n    [, ACTIVATION_FN = { 'RELU' | 'RELU6' | 'CRELU' | 'ELU' | 'SELU' | 'SIGMOID' | 'TANH' } ]\n    [, BATCH_SIZE = int64_value ]\n    [, DROPOUT = float64_value ]\n    [, HIDDEN_UNITS = int_array ]\n    [, OPTIMIZER = { 'ADAGRAD' | 'ADAM' | 'FTRL' | 'RMSPROP' | 'SGD' } ]\n    [, TIME_SERIES_TIMESTAMP_COL = string_value ]\n    [, TIME_SERIES_DATA_COL = string_value ]\n    [, TIME_SERIES_ID_COL = { string_value | string_array } ]\n    [, HORIZON = int64_value ]\n    [, AUTO_ARIMA = { TRUE | FALSE } ]\n    [, AUTO_ARIMA_MAX_ORDER = int64_value ]\n    [, AUTO_ARIMA_MIN_ORDER = int64_value ]\n    [, NON_SEASONAL_ORDER = (int64_value, int64_value, int64_value) ]\n    [, DATA_FREQUENCY = { 'AUTO_FREQUENCY' | 'PER_MINUTE' | 'HOURLY' | 'DAILY' | 'WEEKLY' | ... } ]\n    [, FORECAST_LIMIT_LOWER_BOUND = float64_value  ]\n    [, FORECAST_LIMIT_UPPER_BOUND = float64_value  ]\n    [, INCLUDE_DRIFT = { TRUE | FALSE } ]\n    [, HOLIDAY_REGION = { 'GLOBAL' | 'NA' | 'JAPAC' | 'EMEA' | 'LAC' | 'AE' | ... } ]\n    [, CLEAN_SPIKES_AND_DIPS = { TRUE | FALSE } ]\n    [, ADJUST_STEP_CHANGES = { TRUE | FALSE } ]\n    [, DECOMPOSE_TIME_SERIES = { TRUE | FALSE } ]\n    [, HIERARCHICAL_TIME_SERIES_COLS = { string_array } ]\n    [, ENABLE_GLOBAL_EXPLAIN = { TRUE | FALSE } ]\n    [, APPROX_GLOBAL_FEATURE_CONTRIB = { TRUE | FALSE }]\n    [, CALCULATE_P_VALUES = { TRUE | FALSE } ]\n    [, FIT_INTERCEPT = { TRUE | FALSE } ]\n    [, CATEGORY_ENCODING_METHOD = { 'ONE_HOT_ENCODING' | 'DUMMY_ENCODING' |\n      'LABEL_ENCODING' | 'TARGET_ENCODING' } ]\n    [, { ENDPOINT = string_value |\n      HUGGING_FACE_MODEL_ID = string_value |\n      MODEL_GARDEN_MODEL_NAME = string_value} ]\n    [, HUGGING_FACE_TOKEN = string_value ]\n    [, MACHINE_TYPE = string_value ]\n    [, MIN_REPLICA_COUNT = int64_value ]\n    [, MAX_REPLICA_COUNT = int64_value ]\n    [, RESERVATION_AFFINITY_TYPE = { 'NO_RESERVATION' | 'ANY_RESERVATION' | 'SPECIFIC_RESERVATION' } ]\n    [, RESERVATION_AFFINITY_KEY = string_value ]\n    [, RESERVATION_AFFINITY_VALUES = string_array ]\n    [, ENDPOINT_IDLE_TTL = interval_value ]\n    [, REMOTE_SERVICE_TYPE = { 'CLOUD_AI_VISION_V1' | 'CLOUD_AI_NATURAL_LANGUAGE_V1' |\n      'CLOUD_AI_TRANSLATE_V3' } ]\n    [, NUM_TRIALS = int64_value ]\n    [, MAX_PARALLEL_TRIALS = int64_value ]\n    [, HPARAM_TUNING_ALGORITHM = { 'VIZIER_DEFAULT' | 'RANDOM_SEARCH' | 'GRID_SEARCH' } ]\n    [, HPARAM_TUNING_OBJECTIVES = { 'R2_SCORE' | 'ROC_AUC' | ... } ]\n    [, NUM_PRINCIPAL_COMPONENTS = int64_value ]\n    [, PCA_EXPLAINED_VARIANCE_RATIO = float64_value ]\n    [, SCALE_FEATURES = { TRUE | FALSE } ]\n    [, PCA_SOLVER = { 'FULL' | 'RANDOMIZED' | 'AUTO' } ]\n    [, TIME_SERIES_LENGTH_FRACTION = float64_value ]\n    [, MIN_TIME_SERIES_LENGTH = int64_value ]\n    [, MAX_TIME_SERIES_LENGTH = int64_value ]\n    [, TREND_SMOOTHING_WINDOW_SIZE = int64_value ]\n    [, SEASONALITIES = string_array ]\n    [, PROMPT_COL = string_value ]\n    [, LEARNING_RATE_MULTIPLIER = float64_value ]\n    [, ACCELERATOR_TYPE = { 'GPU' | 'TPU' } ]\n    [, EVALUATION_TASK = { 'TEXT_GENERATION' | 'CLASSIFICATION' | 'SUMMARIZATION' |\n      'QUESTION_ANSWERING' | 'UNSPECIFIED' } ]\n    [, DOCUMENT_PROCESSOR = string_value ]\n    [, SPEECH_RECOGNIZER = string_value ]\n    [, KMS_KEY_NAME = string_value ]\n    [, CONTRIBUTION_METRIC = string_value ]\n    [, DIMENSION_ID_COLS = string_array ]\n    [, IS_TEST_COL = string_value ]\n    [, MIN_APRIORI_SUPPORT = float64_value ]\n    [, PRUNING_METHOD = {'NO_PRUNING', 'PRUNE_REDUNDANT_INSIGHTS'}  ]\n    [, TOP_K_INSIGHTS_BY_APRIORI_SUPPORT = int64_value ]\n",
     '- Corrected from the official docs: the syntax writes `[, NUM_TRIALS = int64_value, ]` with a trailing comma; it is written `[, NUM_TRIALS = int64_value ]` like the other options.'),
    ('bigqueryml-sql/create.md',
     '[ARIMA_PLUS_XREG](create-multivariate-time-series.md#horizon) |\n| HORIZON',
     '[ARIMA_PLUS_XREG](create-multivariate-time-series.md#time_series_id_col) |\n| HORIZON',
     '- Corrected from the official docs: the `TIME_SERIES_ID_COL` row links its `ARIMA_PLUS_XREG` entry to the `HORIZON` section; it links to `TIME_SERIES_ID_COL`.'),
    ('bigqueryml-sql/create.md',
     None,
     None,
     "- Corrected from the official docs: the query `SELECT * FROM bigquery-public-data.ml_datasets.holidays_and_events_for_forecasting WHERE region = region`, given for seeing the holidays of a region, compares the column with itself and returns every region; write a region code string on the right side, such as `region = 'US'`."),
    ('bigqueryml-sql/correlation.md',
     '```googlesql\nML.CORRELATION(\n  { TABLE TABLE_NAME | (QUERY_STATEMENT) },\n  target_col => TARGET_COL,\n  target_correlation_cols => TARGET_CORRELATION_COLS\n  [, dimension_cols => DIMENSION_COLS, ]\n  [, method => METHOD ]\n);\n',
     'Adapted (not in the official docs): the trailing comma inside `[, dimension_cols => DIMENSION_COLS, ]` is removed, as in the other optional arguments.\n\n```googlesql\nML.CORRELATION(\n  { TABLE TABLE_NAME | (QUERY_STATEMENT) },\n  target_col => TARGET_COL,\n  target_correlation_cols => TARGET_CORRELATION_COLS\n  [, dimension_cols => DIMENSION_COLS ]\n  [, method => METHOD ]\n);\n',
     '- Corrected from the official docs: the syntax writes `[, dimension_cols => DIMENSION_COLS, ]` with a trailing comma; it is written `[, dimension_cols => DIMENSION_COLS ]` like `[, method => METHOD ]`.'),
    ('bigqueryml-sql/validate-data-drift.md',
     '```sql\nML.VALIDATE_DATA_DRIFT(\n  { TABLE `PROJECT_ID.DATASET.BASE_TABLE_NAME` | (BASE_QUERY_STATEMENT) },\n  { TABLE `PROJECT_ID.DATASET.STUDY_TABLE_NAME` | (STUDY_QUERY_STATEMENT) },\n  STRUCT(\n    [NUM_HISTOGRAM_BUCKETS AS num_histogram_buckets]\n    [, NUM_QUANTILES_HISTOGRAM_BUCKETS AS num_quantiles_histogram_buckets]\n    [, NUM_VALUES_HISTOGRAM_BUCKETS AS num_values_histogram_buckets,]\n    [, NUM_RANK_HISTOGRAM_BUCKETS AS num_rank_histogram_buckets]\n    [, CATEGORICAL_DEFAULT_THRESHOLD AS categorical_default_threshold]\n    [, CATEGORICAL_METRIC_TYPE AS categorical_metric_type]\n    [, NUMERICAL_DEFAULT_THRESHOLD AS numerical_default_threshold]\n    [, NUMERICAL_METRIC_TYPE AS numerical_metric_type]\n    [, THRESHOLDS AS thresholds])\n    [, MODEL `PROJECT_ID.DATASET.MODEL_NAME`]\n)\n',
     'Adapted (not in the official docs): the trailing comma inside `[, NUM_VALUES_HISTOGRAM_BUCKETS AS num_values_histogram_buckets,]` is removed, as in the other `STRUCT` fields.\n\n```sql\nML.VALIDATE_DATA_DRIFT(\n  { TABLE `PROJECT_ID.DATASET.BASE_TABLE_NAME` | (BASE_QUERY_STATEMENT) },\n  { TABLE `PROJECT_ID.DATASET.STUDY_TABLE_NAME` | (STUDY_QUERY_STATEMENT) },\n  STRUCT(\n    [NUM_HISTOGRAM_BUCKETS AS num_histogram_buckets]\n    [, NUM_QUANTILES_HISTOGRAM_BUCKETS AS num_quantiles_histogram_buckets]\n    [, NUM_VALUES_HISTOGRAM_BUCKETS AS num_values_histogram_buckets]\n    [, NUM_RANK_HISTOGRAM_BUCKETS AS num_rank_histogram_buckets]\n    [, CATEGORICAL_DEFAULT_THRESHOLD AS categorical_default_threshold]\n    [, CATEGORICAL_METRIC_TYPE AS categorical_metric_type]\n    [, NUMERICAL_DEFAULT_THRESHOLD AS numerical_default_threshold]\n    [, NUMERICAL_METRIC_TYPE AS numerical_metric_type]\n    [, THRESHOLDS AS thresholds])\n    [, MODEL `PROJECT_ID.DATASET.MODEL_NAME`]\n)\n',
     '- Corrected from the official docs: the syntax writes `[, NUM_VALUES_HISTOGRAM_BUCKETS AS num_values_histogram_buckets,]` with a trailing comma; it is written without it like the other `STRUCT` fields.'),
    ('bigqueryml-sql/tfdv-describe.md',
     '- `BOOL`\n- `BYTE`\n- `DATE`\n- `DATETIME`\n- `TIME`\n- `TIMESTAMP`\n- `ARRAY<STRUCT<INT64, FLOAT64>>`',
     '- `BOOL`\n- `BYTES`\n- `DATE`\n- `DATETIME`\n- `TIME`\n- `TIMESTAMP`\n- `ARRAY<STRUCT<INT64, FLOAT64>>`',
     '- Corrected from the official docs: the lists of supported input column types name `BYTE`; the GoogleSQL type is `BYTES`.'),
    ('bigqueryml-sql/tfdv-describe.md',
     '- `STRUCT` columns that contain any of the following types:\n  - Numeric types\n  - `STRING`\n  - `BOOL`\n  - `BYTE`\n',
     '- `STRUCT` columns that contain any of the following types:\n  - Numeric types\n  - `STRING`\n  - `BOOL`\n  - `BYTES`\n',
     None),
    ('bigqueryml-sql/tfdv-describe.md',
     '- `ARRAY` columns that contain any of the following types:\n  - Numeric types\n  - `STRING`\n  - `BOOL`\n  - `BYTE`\n',
     '- `ARRAY` columns that contain any of the following types:\n  - Numeric types\n  - `STRING`\n  - `BOOL`\n  - `BYTES`\n',
     None),
    ('googlesql-functions/functions-reference.md',
     '```sql\nCREATE `other_project`.other_dataset.other_function(x INT64, y INT64)\n  AS (x * y * 2);\n\nSELECT `other_project`.other_dataset.other_function(3, 4); --returns 24\n',
     'Adapted (not in the official docs): the `FUNCTION` keyword, which `CREATE` requires for a persistent UDF, is added.\n\n```sql\nCREATE FUNCTION `other_project`.other_dataset.other_function(x INT64, y INT64)\n  AS (x * y * 2);\n\nSELECT `other_project`.other_dataset.other_function(3, 4); --returns 24\n',
     '- Corrected from the official docs: the example that calls a persistent UDF from a different project writes `CREATE` followed by the function name without the `FUNCTION` keyword; it is written `CREATE FUNCTION`.'),
    ('bigqueryml-sql/evaluate.md',
     '<br />\n\n```sql\nML.EVALUATE(\n  MODEL `PROJECT_ID.DATASET.MODEL`\n  [, { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }],\n    STRUCT(\n      [TASK_TYPE AS task_type]\n      [, MAX_OUTPUT_TOKENS AS max_output_tokens]\n      [, TEMPERATURE AS temperature]\n      [, TOP_P AS top_k])\n)\n',
     '<br />\n\nAdapted (not in the official docs): `TOP_P` is passed as `top_p`, not `top_k`.\n\n```sql\nML.EVALUATE(\n  MODEL `PROJECT_ID.DATASET.MODEL`\n  [, { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }],\n    STRUCT(\n      [TASK_TYPE AS task_type]\n      [, MAX_OUTPUT_TOKENS AS max_output_tokens]\n      [, TEMPERATURE AS temperature]\n      [, TOP_P AS top_p])\n)\n',
     '- Corrected from the official docs: the generative model syntax blocks pass `TOP_P AS top_k`, while the argument list describes `TOP_P` as the `FLOAT64` top-p value and the last syntax block writes `TOP_P AS top_p`; they are written `TOP_P AS top_p`.'),
    ('bigqueryml-sql/evaluate.md',
     '```googlesql\nML.EVALUATE(\n  MODEL `PROJECT_ID.DATASET.MODEL`\n  [, { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }],\n    STRUCT(\n      [TASK_TYPE AS task_type]\n      [, MAX_OUTPUT_TOKENS AS max_output_tokens]\n      [, TOP_K AS top_k]\n      [, TOP_P AS top_k])\n)\n',
     'Adapted (not in the official docs): `TOP_P` is passed as `top_p`, not `top_k`.\n\n```googlesql\nML.EVALUATE(\n  MODEL `PROJECT_ID.DATASET.MODEL`\n  [, { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }],\n    STRUCT(\n      [TASK_TYPE AS task_type]\n      [, MAX_OUTPUT_TOKENS AS max_output_tokens]\n      [, TOP_K AS top_k]\n      [, TOP_P AS top_p])\n)\n',
     None),
    ('bigqueryml-sql/evaluate.md',
     '#### Remote over Llama or Mistral AI\n\n```sql\nML.EVALUATE(\n  MODEL `PROJECT_ID.DATASET.MODEL`\n  [, { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }],\n    STRUCT(\n      [TASK_TYPE AS task_type]\n      [, MAX_OUTPUT_TOKENS AS max_output_tokens]\n      [, TEMPERATURE AS temperature]\n      [, TOP_P AS top_k])\n)\n',
     '#### Remote over Llama or Mistral AI\n\nAdapted (not in the official docs): `TOP_P` is passed as `top_p`, not `top_k`.\n\n```sql\nML.EVALUATE(\n  MODEL `PROJECT_ID.DATASET.MODEL`\n  [, { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }],\n    STRUCT(\n      [TASK_TYPE AS task_type]\n      [, MAX_OUTPUT_TOKENS AS max_output_tokens]\n      [, TEMPERATURE AS temperature]\n      [, TOP_P AS top_p])\n)\n',
     None),
    ('bigqueryml-sql/explain-predict.md',
     '```sql\nML.EXPLAIN_PREDICT(\n  MODEL `PROJECT_ID.DATASET.MODEL`,\n  { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) },\n  STRUCT(\n  [MAX_OUTPUT_TOKENS AS max_output_tokens]\n  [, TOP_K_FEATURES AS top_k_features]\n  [, THRESHOLD AS threshold]\n  [, APPROX_FEATURE_CONTRIB AS approx_feature_contrib])\n)\n',
     "Adapted (not in the official docs): the `MAX_OUTPUT_TOKENS` field, which the arguments of `ML.EXPLAIN_PREDICT` don't define, is removed.\n\n```sql\nML.EXPLAIN_PREDICT(\n  MODEL `PROJECT_ID.DATASET.MODEL`,\n  { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) },\n  STRUCT(\n  [TOP_K_FEATURES AS top_k_features]\n  [, THRESHOLD AS threshold]\n  [, APPROX_FEATURE_CONTRIB AS approx_feature_contrib])\n)\n",
     "- Corrected from the official docs: the syntax includes `[MAX_OUTPUT_TOKENS AS max_output_tokens]`, a text generation option that the argument list of `ML.EXPLAIN_PREDICT` doesn't describe; it is removed, and `TOP_K_FEATURES` is the first field."),
    ('bigqueryml-sql/explain-predict.md',
     None,
     None,
     '- Conflicting official statements: `predicted_<label_column_name>` is described as a `STRING` value for both regression and classification models, while `prediction_value` for regression models is a `FLOAT64` value that contains the same value; for classification models `prediction_value` is described as an `INT` or `STRING` value that contains a logit, which is a number. The output types of these two columns are not confirmed.'),
    ('bigqueryml-sql/forecast.md',
     '```text\n# ARIMA_PLUS models:\nML.FORECAST(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`,\n    STRUCT(\n      [, HORIZON AS horizon]\n      [, CONFIDENCE_LEVEL AS confidence_level])\n)\n\n# ARIMA_PLUS_XREG model:\nML.FORECAST(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`,\n    STRUCT(\n      [HORIZON AS horizon]\n      [, CONFIDENCE_LEVEL AS confidence_level]),\n    { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }\n)\n',
     'Adapted (not in the official docs): the first `STRUCT` field is written `[HORIZON AS horizon]` without a leading comma, as in the `ARIMA_PLUS_XREG` syntax.\n\n```text\n# ARIMA_PLUS models:\nML.FORECAST(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`,\n    STRUCT(\n      [HORIZON AS horizon]\n      [, CONFIDENCE_LEVEL AS confidence_level])\n)\n\n# ARIMA_PLUS_XREG model:\nML.FORECAST(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`,\n    STRUCT(\n      [HORIZON AS horizon]\n      [, CONFIDENCE_LEVEL AS confidence_level]),\n    { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }\n)\n',
     '- Corrected from the official docs: the `ARIMA_PLUS` syntax starts the `STRUCT` with `[, HORIZON AS horizon]`, which gives `STRUCT(, ...)`; it is written `[HORIZON AS horizon]` like the `ARIMA_PLUS_XREG` syntax.'),
    ('bigqueryml-sql/ai-generate-embedding.md',
     '```googlesql\nAI.GENERATE_EMBEDDING(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`,\n  { TABLE `PROJECT_ID.DATASET.TABLE_NAME` | (QUERY_STATEMENT) },\n  STRUCT(\n    [, TASK_TYPE AS task_type]\n    [, OUTPUT_DIMENSIONALITY AS output_dimensionality])\n)\n',
     'Adapted (not in the official docs): the first `STRUCT` field is written without a leading comma.\n\n```googlesql\nAI.GENERATE_EMBEDDING(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`,\n  { TABLE `PROJECT_ID.DATASET.TABLE_NAME` | (QUERY_STATEMENT) },\n  STRUCT(\n    [TASK_TYPE AS task_type]\n    [, OUTPUT_DIMENSIONALITY AS output_dimensionality])\n)\n',
     '- Corrected from the official docs: several syntax blocks start the `STRUCT` with a field that begins with a comma (for example `[, TASK_TYPE AS task_type]`), which gives `STRUCT(, ...)`; the first field is written without the comma.'),
    ('bigqueryml-sql/ai-generate-embedding.md',
     '```googlesql\n# Syntax for standard tables\nAI.GENERATE_EMBEDDING(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`,\n  { TABLE `PROJECT_ID.DATASET.TABLE_NAME` | (QUERY_STATEMENT) },\n  STRUCT(\n    [, OUTPUT_DIMENSIONALITY AS output_dimensionality])\n)\n',
     'Adapted (not in the official docs): the first `STRUCT` field is written without a leading comma.\n\n```googlesql\n# Syntax for standard tables\nAI.GENERATE_EMBEDDING(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`,\n  { TABLE `PROJECT_ID.DATASET.TABLE_NAME` | (QUERY_STATEMENT) },\n  STRUCT(\n    [OUTPUT_DIMENSIONALITY AS output_dimensionality])\n)\n',
     None),
    ('bigqueryml-sql/ai-generate-embedding.md',
     '```googlesql\n# Syntax for object tables\nAI.GENERATE_EMBEDDING(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`,\n  { TABLE `PROJECT_ID.DATASET.TABLE_NAME` | (QUERY_STATEMENT) },\n  STRUCT(\n    [, START_SECOND AS start_second]\n    [, END_SECOND AS end_second]\n    [, INTERVAL_SECONDS AS interval_seconds]\n    [, OUTPUT_DIMENSIONALITY AS output_dimensionality])\n)\n',
     'Adapted (not in the official docs): the first `STRUCT` field is written without a leading comma.\n\n```googlesql\n# Syntax for object tables\nAI.GENERATE_EMBEDDING(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`,\n  { TABLE `PROJECT_ID.DATASET.TABLE_NAME` | (QUERY_STATEMENT) },\n  STRUCT(\n    [START_SECOND AS start_second]\n    [, END_SECOND AS end_second]\n    [, INTERVAL_SECONDS AS interval_seconds]\n    [, OUTPUT_DIMENSIONALITY AS output_dimensionality])\n)\n',
     None),
    ('bigqueryml-sql/explain-forecast.md',
     None,
     None,
     '- Conflicting official statements: `holiday_effect` is defined as the sum of the maximum positive individual holiday effect and the minimum negative individual holiday effect, while the `holiday_effect_holiday_name` description says `holiday_effect` is the sum of all `holiday_effect_holiday_name` values. The two differ when several holidays have effects of the same sign; the source does not say which one applies.'),
    ('bigqueryml-sql/generate-embedding.md',
     None,
     None,
     '- Conflicting official statements: for matrix factorization models, `ml_generate_embedding_result` is said to contain the feature weights and also the intercept as the last value, while its number of dimensions is said to equal `NUM_FACTORS`; with the intercept appended the length would be `NUM_FACTORS + 1`. The source does not say which one is right.'),
    ('bigqueryml-sql/generate-table.md',
     '- All columns specified in the `output_response` argument.',
     '- All columns specified in the `output_schema` argument.',
     "- Corrected from the official docs: the output section refers to the `output_response` argument, which the syntax and argument list don't define; the argument is `output_schema`."),
    ('bigqueryml-sql/predict.md',
     '```sql\nML.PREDICT(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`,\n  { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }\n  STRUCT(\n    [THRESHOLD AS threshold]\n    [, KEEP_ORIGINAL_COLUMNS AS keep_original_columns]\n    [, TRIAL_ID AS trial_id])\n)\n',
     'Adapted (not in the official docs): the `STRUCT` argument is written as an optional argument that starts with a comma, `[, STRUCT(...)]`.\n\n```sql\nML.PREDICT(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`,\n  { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }\n  [, STRUCT(\n    [THRESHOLD AS threshold]\n    [, KEEP_ORIGINAL_COLUMNS AS keep_original_columns]\n    [, TRIAL_ID AS trial_id])]\n)\n',
     '- Corrected from the official docs: the syntax has no comma between the table or query argument and `STRUCT(...)`, and shows `STRUCT` as required although the examples on this page call `ML.PREDICT` without it; it is written `[, STRUCT(...)]`.'),
    ('bigqueryml-sql/predict.md',
     '- `predicted_<label_column_name>`: a `STRING` value that contains the predicted value of the label.',
     '- `predicted_<label_column_name>`: a numeric value that contains the predicted value of the label.',
     '- Corrected from the official docs: for regression models `predicted_<label_column_name>` is described as a `STRING` value; it is a numeric value (the `AI.PREDICT` page says the predicted numerical values have the same data type as the label column, and `ML.EXPLAIN_PREDICT` gives the raw regression prediction as `FLOAT64`).'),
    ('bigqueryml-sql/predict.md',
     '- The `predicted_<label_column_name>_probs`: a `FLOAT64` value that contains the probability for each class label,',
     '- The `predicted_<label_column_name>_probs`: an `ARRAY<STRUCT>` value that contains the probability for each class label,',
     '- Corrected from the official docs: for multiclass classification models `predicted_<label_column_name>_probs` is described as a `FLOAT64` value that contains the probability for each class label; it is an `ARRAY<STRUCT>` value, as for binary-class models (the `AI.PREDICT` page gives `ARRAY<STRUCT<label STRING, prob FLOAT64>>`).'),
    ('bigqueryml-sql/predict.md',
     None,
     None,
     "- Conflicting official statements: `principal_component_<index>` (PCA) and `latent_col_<index>` (autoencoder) are described as `INT64` values, but projections onto principal components and latent space dimensions are real numbers, not integers. The source gives no other type for these columns; don't rely on `INT64`."),
    ('bigqueryml-sql/recommend.md',
     '```sql\nML.RECOMMEND(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`,\n  [, { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }]\n  [, STRUCT(TRIAL_ID AS trial_id)])\n',
     'Adapted (not in the official docs): the comma after the model argument is removed, because each optional argument starts with its own comma.\n\n```sql\nML.RECOMMEND(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`\n  [, { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }]\n  [, STRUCT(TRIAL_ID AS trial_id)])\n',
     '- Corrected from the official docs: the syntax ends the `MODEL` argument with a comma and then starts each optional argument with `[, ...]`, which gives a doubled or trailing comma; the comma after the model argument is removed.'),
    ('bigqueryml-sql/process-document.md',
     "```sql\nML.PROCESS_DOCUMENT(\n  MODEL `PROJECT_ID.DATASET.MODEL`,\n  { TABLE `PROJECT_ID.DATASET.OBJECT_TABLE` | (QUERY_STATEMENT) },\n   [, PROCESS_OPTIONS => ( JSON 'PROCESS_OPTIONS')]\n)\n",
     "Adapted (not in the official docs): the comma after the table or query argument is removed, because the optional argument starts with its own comma.\n\n```sql\nML.PROCESS_DOCUMENT(\n  MODEL `PROJECT_ID.DATASET.MODEL`,\n  { TABLE `PROJECT_ID.DATASET.OBJECT_TABLE` | (QUERY_STATEMENT) }\n   [, PROCESS_OPTIONS => ( JSON 'PROCESS_OPTIONS')]\n)\n",
     '- Corrected from the official docs: the syntax ends the table or query argument with a comma and then writes `[, PROCESS_OPTIONS => ...]`, which gives a doubled or trailing comma; the comma before the optional argument is removed.'),
    ('bigqueryml-sql/polynomial-expand.md',
     '`ML.POLYNOMIAL_EXPAND` returns a `STRUCT<STRING>` value that contain all',
     '`ML.POLYNOMIAL_EXPAND` returns a `STRUCT` value that contain all',
     "- Corrected from the official docs: the output is described as a `STRUCT<STRING>` value, but its fields are polynomial combinations of numerical input features, so they are numbers, not strings (the quoted values in the JSON-formatted example output don't mean `STRING`); it is written as a `STRUCT` value. The source does not give the field type."),
    ('bigqueryml-sql/generate-text.md',
     '```googlesql\nML.GENERATE_TEXT(\nMODEL `PROJECT_ID.DATASET.MODEL`,\n{ TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) },\nSTRUCT(\n  {\n    {\n      [MAX_OUTPUT_TOKENS AS max_output_tokens]\n      [, TOP_P AS top_p]\n      [, TEMPERATURE AS temperature]\n      [, STOP_SEQUENCES AS stop_sequences]\n      [, GROUND_WITH_GOOGLE_SEARCH AS ground_with_google_search]\n      [, SAFETY_SETTINGS AS safety_settings]\n    }\n    |\n    [, MODEL_PARAMS AS model_params]\n  }\n  [, FLATTEN_JSON_OUTPUT AS flatten_json_output]\n  [, REQUEST_TYPE AS request_type])\n)\n',
     'Adapted (not in the official docs): `MODEL_PARAMS` is written without a leading comma, because it is the only field in its alternative.\n\n```googlesql\nML.GENERATE_TEXT(\nMODEL `PROJECT_ID.DATASET.MODEL`,\n{ TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) },\nSTRUCT(\n  {\n    {\n      [MAX_OUTPUT_TOKENS AS max_output_tokens]\n      [, TOP_P AS top_p]\n      [, TEMPERATURE AS temperature]\n      [, STOP_SEQUENCES AS stop_sequences]\n      [, GROUND_WITH_GOOGLE_SEARCH AS ground_with_google_search]\n      [, SAFETY_SETTINGS AS safety_settings]\n    }\n    |\n    [MODEL_PARAMS AS model_params]\n  }\n  [, FLATTEN_JSON_OUTPUT AS flatten_json_output]\n  [, REQUEST_TYPE AS request_type])\n)\n',
     '- Corrected from the official docs: in the syntax for standard tables with Gemini models, partner models and open models, the `MODEL_PARAMS` alternative is written `[, MODEL_PARAMS AS model_params]`; choosing it gives `STRUCT(, ... AS model_params)`. It is written `[MODEL_PARAMS AS model_params]`, as in the Llama and Mistral AI syntax on this page. In the object table syntax the comma stays, because `PROMPT` comes first.'),
    ('bigqueryml-sql/generate-text.md',
     '```googlesql\nML.GENERATE_TEXT(\nMODEL `PROJECT_ID.DATASET.MODEL`,\n{ TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) },\nSTRUCT(\n  {\n    {\n      [MAX_OUTPUT_TOKENS AS max_output_tokens]\n      [, TOP_K AS top_k]\n      [, TOP_P AS top_p]\n    }\n    |\n    [, MODEL_PARAMS AS model_params]\n  }\n  [, FLATTEN_JSON_OUTPUT AS flatten_json_output])\n)\n',
     'Adapted (not in the official docs): `MODEL_PARAMS` is written without a leading comma, because it is the only field in its alternative.\n\n```googlesql\nML.GENERATE_TEXT(\nMODEL `PROJECT_ID.DATASET.MODEL`,\n{ TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) },\nSTRUCT(\n  {\n    {\n      [MAX_OUTPUT_TOKENS AS max_output_tokens]\n      [, TOP_K AS top_k]\n      [, TOP_P AS top_p]\n    }\n    |\n    [MODEL_PARAMS AS model_params]\n  }\n  [, FLATTEN_JSON_OUTPUT AS flatten_json_output])\n)\n',
     None),
    ('bigqueryml-sql/generate-text.md',
     '```sql\nML.GENERATE_TEXT(\nMODEL `PROJECT_ID.DATASET.MODEL`,\n{ TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) },\nSTRUCT(\n  {\n    {\n      [MAX_OUTPUT_TOKENS AS max_output_tokens]\n      [, TOP_K AS top_k]\n      [, TOP_P AS top_p]\n      [, TEMPERATURE AS temperature]\n      [, USE_CHAT_MODE AS use_chat_mode]\n    }\n    |\n    [, MODEL_PARAMS AS model_params]\n  }\n  [, FLATTEN_JSON_OUTPUT AS flatten_json_output])\n)\n',
     'Adapted (not in the official docs): `MODEL_PARAMS` is written without a leading comma, because it is the only field in its alternative.\n\n```sql\nML.GENERATE_TEXT(\nMODEL `PROJECT_ID.DATASET.MODEL`,\n{ TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) },\nSTRUCT(\n  {\n    {\n      [MAX_OUTPUT_TOKENS AS max_output_tokens]\n      [, TOP_K AS top_k]\n      [, TOP_P AS top_p]\n      [, TEMPERATURE AS temperature]\n      [, USE_CHAT_MODE AS use_chat_mode]\n    }\n    |\n    [MODEL_PARAMS AS model_params]\n  }\n  [, FLATTEN_JSON_OUTPUT AS flatten_json_output])\n)\n',
     None),
    ('bigqueryml-sql/label-encoder.md',
     '\n- For information about the supported SQL statements and functions for each',
     '',
     '- The source page\'s last "What\'s next" item stops after "For information about the supported SQL statements and functions for each" with no link; it is omitted.'),
    ('bigqueryml-sql/roc.md',
     '```sql\nML.ROC_CURVE(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`,\n  { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) },\n  [, GENERATE_ARRAY(THRESHOLDS)]\n  [, STRUCT(TRIAL_ID AS trial_id)])\n',
     'Adapted (not in the official docs): the trailing comma after `(QUERY_STATEMENT) }` is removed, because the optional `[, GENERATE_ARRAY(THRESHOLDS)]` already starts with a comma.\n\n```sql\nML.ROC_CURVE(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`,\n  { TABLE `PROJECT_ID.DATASET.TABLE` | (QUERY_STATEMENT) }\n  [, GENERATE_ARRAY(THRESHOLDS)]\n  [, STRUCT(TRIAL_ID AS trial_id)])\n',
     '- Corrected from the official docs: the syntax block has `(QUERY_STATEMENT) },` followed by `[, GENERATE_ARRAY(THRESHOLDS)]`, which expands to a doubled comma when the optional argument is given. The comma after `}` is removed, because the optional part carries its own leading comma.'),
    ('bigqueryml-sql/roc.md',
     None,
     None,
     '- Caution: the example text says you can graph the `recall` and `false_positive_rate` values, but the Output list on this page has no `false_positive_rate` column (only `threshold`, `recall`, `true_positives`, `false_positives`, `true_negatives`, `false_negatives`). The official text is kept as published.'),
    ('bigqueryml-sql/transcribe.md',
     "```sql\nML.TRANSCRIBE(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`,\n  TABLE `PROJECT_ID.DATASET.OBJECT_TABLE`,\n  [RECOGNITION_CONFIG => ( JSON 'RECOGNITION_CONFIG')]\n)\n",
     "Adapted (not in the official docs): the comma after the `TABLE` argument is moved inside the optional brackets, so no trailing comma remains when `RECOGNITION_CONFIG` is omitted.\n\n```sql\nML.TRANSCRIBE(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`,\n  TABLE `PROJECT_ID.DATASET.OBJECT_TABLE`\n  [, RECOGNITION_CONFIG => ( JSON 'RECOGNITION_CONFIG')]\n)\n",
     '- Corrected from the official docs: the syntax block has `TABLE ...OBJECT_TABLE`,` before the optional `[RECOGNITION_CONFIG => ...]`, which leaves a trailing comma when the argument is omitted (the first example on this page has none). The comma is moved to `[, RECOGNITION_CONFIG => ...]`.'),
    ('bigqueryml-sql/transcribe.md',
     "```sql\n# Create model\nCREATE OR REPLACE MODEL\n`myproject.mydataset.transcribe_model`\nREMOTE WITH CONNECTION `myproject.myregion.myconnection`\nOPTIONS (remote_service_type = 'CLOUD_AI_SPEECH_TO_TEXT_V2',\nspeech_recognizer = 'projects/project_number/locations/recognizer_location/recognizer/recognizer_id');\n",
     "Adapted (not in the official docs): the resource path segment `recognizer` is changed to `recognizers`.\n\n```sql\n# Create model\nCREATE OR REPLACE MODEL\n`myproject.mydataset.transcribe_model`\nREMOTE WITH CONNECTION `myproject.myregion.myconnection`\nOPTIONS (remote_service_type = 'CLOUD_AI_SPEECH_TO_TEXT_V2',\nspeech_recognizer = 'projects/project_number/locations/recognizer_location/recognizers/recognizer_id');\n",
     "- Corrected from the official docs: the example has `speech_recognizer = 'projects/project_number/locations/recognizer_location/recognizer/recognizer_id'`. It is changed to `.../recognizers/recognizer_id`, the form given for the same argument in `create-remote-model-service.md` (`projects/PROJECT_NUMBER/locations/LOCATION/recognizers/RECOGNIZER_ID`)."),
    ('bigqueryml-sql/train.md',
     '```sql\nML.TRAINING_INFO(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`,\n)\n',
     'Adapted (not in the official docs): the trailing comma after the only argument is removed.\n\n```sql\nML.TRAINING_INFO(\n  MODEL `PROJECT_ID.DATASET.MODEL_NAME`\n)\n',
     '- Corrected from the official docs: the syntax block has a trailing comma after the `MODEL` argument, which is the only argument. It is removed, as in the example on this page (`ML.TRAINING_INFO(MODEL `mydataset.linear_regression`)`).'),
    ('bigqueryml-sql/train.md',
     None,
     None,
     '- Caution: the `iteration` column is described as incremented "for each additional training run", but the `training_run` column above it is the one incremented by retraining, and the example shows iterations `1` and `0` inside training run `0`. The official text is kept as published.'),
    ('bigqueryml-sql/weights.md',
     '```sql\nML.WEIGHTS(\n  MODEL `PROJECT_ID.DATASET.MODEL`,\n  STRUCT([, STANDARDIZE AS standardize]))\n',
     'Adapted (not in the official docs): the optional `STRUCT` argument is bracketed as a whole, and the stray comma inside `STRUCT(...)` is removed.\n\n```sql\nML.WEIGHTS(\n  MODEL `PROJECT_ID.DATASET.MODEL`\n  [, STRUCT(STANDARDIZE AS standardize)])\n',
     '- Corrected from the official docs: the syntax block has `STRUCT([, STANDARDIZE AS standardize])`, which expands to `STRUCT(, STANDARDIZE ...)` and makes the `STRUCT` argument look required, although the first example on this page calls `ML.WEIGHTS(MODEL `mydataset.mymodel`)`. It is changed to `[, STRUCT(STANDARDIZE AS standardize)]`.'),
    ('bigqueryml-sql/understand-text.md',
     'recognized entities in the input document. This column is returned when `flattened_json_output`',
     'recognized entities in the input document. This column is returned when `flatten_json_output`',
     '- Corrected from the official docs: six `Output` bullets say `flattened_json_output`. The argument is named `flatten_json_output` elsewhere on this page (the `FLATTEN_JSON_OUTPUT` argument and the `ml_understand_text_result` bullet), so the name is changed in all six bullets.'),
    ('bigqueryml-sql/understand-text.md',
     'gives the language of the text. This column is returned when `flattened_json_output`',
     'gives the language of the text. This column is returned when `flatten_json_output`',
     None),
    ('bigqueryml-sql/understand-text.md',
     'overall sentiment of the input document. This column is returned when `flattened_json_output`',
     'overall sentiment of the input document. This column is returned when `flatten_json_output`',
     None),
    ('bigqueryml-sql/understand-text.md',
     'sentiment for all sentences in the document. This column is returned when `flattened_json_output`',
     'sentiment for all sentences in the document. This column is returned when `flatten_json_output`',
     None),
    ('bigqueryml-sql/understand-text.md',
     'syntactic information, in the input document. This column is returned when `flattened_json_output`',
     'syntactic information, in the input document. This column is returned when `flatten_json_output`',
     None),
    ('bigqueryml-sql/understand-text.md',
     'representing the input document. This column is returned when `flattened_json_output`',
     'representing the input document. This column is returned when `flatten_json_output`',
     None),
    ('bigqueryml-sql/understand-text.md',
     "  ```sql\n  SELECT * from ML.UNDERSTAND_TEXT(\n    mydataset.mymodel,\n    (SELECT comment AS text_content from mydataset.mytable),\n    STRUCT('ANALYZE_SYNTAX' AS nlu_option)\n  );\n  ",
     "  Adapted (not in the official docs): the model argument is written as `MODEL `mydataset.mymodel``, as in the syntax block.\n\n  ```sql\n  SELECT * from ML.UNDERSTAND_TEXT(\n    MODEL `mydataset.mymodel`,\n    (SELECT comment AS text_content from mydataset.mytable),\n    STRUCT('ANALYZE_SYNTAX' AS nlu_option)\n  );\n  ",
     '- Corrected from the official docs: the example passes `mydataset.mymodel` without the `MODEL` keyword or backticks, but the syntax block on this page is `MODEL `PROJECT_ID.DATASET.MODEL`,`. The example is changed to `MODEL `mydataset.mymodel``.'),
    ('bigqueryml-sql/validate-data-skew.md',
     'the `ML.VALIDATE_DATA_DRIFT` output includes',
     'the `ML.VALIDATE_DATA_SKEW` output includes',
     '- Corrected from the official docs: the `ENABLE_VISUALIZATION_LINK` bullet names `ML.VALIDATE_DATA_DRIFT` on the `ML.VALIDATE_DATA_SKEW` page. It is changed to `ML.VALIDATE_DATA_SKEW`.'),
    ('bigqueryml-sql/validate-data-drift.md',
     '```text\n+------------------+--------------------------+-----------+--------+------------+\n| input            | metric                   | threshold |  value | is_anomaly |\n+------------------+--------------------------+-----------+--------+------------+\n| dropoff_latitude | JENSEN_SHANNON_DIVERGENCE| 0.2       | 0.7    | true       |\n+------------------+--------------------------+-----------+--------+------------+\n| payment_type     | L_INTFY                  | 0.3       | 0.2    | false      |\n+------------------+--------------------------+-----------+--------+------------+\n',
     'Adapted (not in the official docs): the metric name `L_INTFY` is changed to `L_INFTY`.\n\n```text\n+------------------+--------------------------+-----------+--------+------------+\n| input            | metric                   | threshold |  value | is_anomaly |\n+------------------+--------------------------+-----------+--------+------------+\n| dropoff_latitude | JENSEN_SHANNON_DIVERGENCE| 0.2       | 0.7    | true       |\n+------------------+--------------------------+-----------+--------+------------+\n| payment_type     | L_INFTY                  | 0.3       | 0.2    | false      |\n+------------------+--------------------------+-----------+--------+------------+\n',
     '- Corrected from the official docs: both example outputs show the metric `L_INTFY`. The valid value, as defined in the `CATEGORICAL_METRIC_TYPE` argument on this page, is `L_INFTY`, so the name is changed in both outputs.'),
    ('bigqueryml-sql/validate-data-drift.md',
     '```text\n+------------------+--------------------------+-----------+--------+------------+--------------------------------------------------------+\n| input            | metric                   | threshold |  value | is_anomaly | visualization_link                                     |\n+------------------+--------------------------+-----------+--------+------------+--------------------------------------------------------+\n| dropoff_latitude | JENSEN_SHANNON_DIVERGENCE| 0.2       | 0.7    | true       | https://console.cloud.google.com/vertex-ai/            |\n|                  |                          |           |        |            | model-monitoring/locations/us-central1/model-monitors/ |\n|                  |                          |           |        |            | bq1111222233334444555/model-monitoring-jobs/           |\n|                  |                          |           |        |            | bqjob1234512345123451234/feature-drift?project=        |\n|                  |                          |           |        |            | myproject&featureName=dropoff_latitude                 |\n+------------------+--------------------------+-----------+--------+------------+--------------------------------------------------------+\n| payment_type     | L_INTFY                  | 0.3       | 0.2    | false      | https://console.cloud.google.com/vertex-ai/            |\n|                  |                          |           |        |            | model-monitoring/locations/us-central1/model-monitors/ |\n|                  |                          |           |        |            | bq1111222233334444555/model-monitoring-jobs/           |\n|                  |                          |           |        |            | bqjob1234512345123451234/feature-drift?project=        |\n|                  |                          |           |        |            | myproject&featureName=payment_type                     |\n+------------------+--------------------------+-----------+--------+------------+--------------------------------------------------------+\n',
     'Adapted (not in the official docs): the metric name `L_INTFY` is changed to `L_INFTY`.\n\n```text\n+------------------+--------------------------+-----------+--------+------------+--------------------------------------------------------+\n| input            | metric                   | threshold |  value | is_anomaly | visualization_link                                     |\n+------------------+--------------------------+-----------+--------+------------+--------------------------------------------------------+\n| dropoff_latitude | JENSEN_SHANNON_DIVERGENCE| 0.2       | 0.7    | true       | https://console.cloud.google.com/vertex-ai/            |\n|                  |                          |           |        |            | model-monitoring/locations/us-central1/model-monitors/ |\n|                  |                          |           |        |            | bq1111222233334444555/model-monitoring-jobs/           |\n|                  |                          |           |        |            | bqjob1234512345123451234/feature-drift?project=        |\n|                  |                          |           |        |            | myproject&featureName=dropoff_latitude                 |\n+------------------+--------------------------+-----------+--------+------------+--------------------------------------------------------+\n| payment_type     | L_INFTY                  | 0.3       | 0.2    | false      | https://console.cloud.google.com/vertex-ai/            |\n|                  |                          |           |        |            | model-monitoring/locations/us-central1/model-monitors/ |\n|                  |                          |           |        |            | bq1111222233334444555/model-monitoring-jobs/           |\n|                  |                          |           |        |            | bqjob1234512345123451234/feature-drift?project=        |\n|                  |                          |           |        |            | myproject&featureName=payment_type                     |\n+------------------+--------------------------+-----------+--------+------------+--------------------------------------------------------+\n',
     None),
    ('bigqueryml-sql/validate-data-drift.md',
     None,
     None,
     '- Caution: in the example outputs the `threshold` values look swapped. The query sets only `categorical_default_threshold` to `0.2` and the numerical default is `0.3`, yet the `payment_type` row (metric `L_INFTY`, a categorical metric) shows threshold `0.3` and `dropoff_latitude` shows `0.2`. The official outputs are kept as published.'),
    ('bigqueryml-sql/validate-data-skew.md',
     '```text\n+------------------+--------------------------+-----------+--------+------------+\n| input            | metric                   | threshold |  value | is_anomaly |\n+------------------+--------------------------+-----------+--------+------------+\n| dropoff_latitude | JENSEN_SHANNON_DIVERGENCE| 0.2       | 0.7    | true       |\n+------------------+--------------------------+-----------+--------+------------+\n| payment_type     | L_INTFY                  | 0.3       | 0.2    | false      |\n+------------------+--------------------------+-----------+--------+------------+\n',
     'Adapted (not in the official docs): the metric name `L_INTFY` is changed to `L_INFTY`.\n\n```text\n+------------------+--------------------------+-----------+--------+------------+\n| input            | metric                   | threshold |  value | is_anomaly |\n+------------------+--------------------------+-----------+--------+------------+\n| dropoff_latitude | JENSEN_SHANNON_DIVERGENCE| 0.2       | 0.7    | true       |\n+------------------+--------------------------+-----------+--------+------------+\n| payment_type     | L_INFTY                  | 0.3       | 0.2    | false      |\n+------------------+--------------------------+-----------+--------+------------+\n',
     '- Corrected from the official docs: both example outputs show the metric `L_INTFY`. The valid value, as defined in the `CATEGORICAL_METRIC_TYPE` argument on this page, is `L_INFTY`, so the name is changed in both outputs.'),
    ('bigqueryml-sql/validate-data-skew.md',
     '```text\n+------------------+--------------------------+-----------+--------+------------+--------------------------------------------------------+\n| input            | metric                   | threshold |  value | is_anomaly | visualization_link                                     |\n+------------------+--------------------------+-----------+--------+------------+--------------------------------------------------------+\n| dropoff_latitude | JENSEN_SHANNON_DIVERGENCE| 0.2       | 0.7    | true       | https://console.cloud.google.com/vertex-ai/            |\n|                  |                          |           |        |            | model-monitoring/locations/us-central1/model-monitors/ |\n|                  |                          |           |        |            | bq1111222233334444555/model-monitoring-jobs/           |\n|                  |                          |           |        |            | bqjob1234512345123451234/feature-drift?project=        |\n|                  |                          |           |        |            | myproject&featureName=dropoff_latitude                 |\n+------------------+--------------------------+-----------+--------+------------+--------------------------------------------------------+\n| payment_type     | L_INTFY                  | 0.3       | 0.2    | false      | https://console.cloud.google.com/vertex-ai/            |\n|                  |                          |           |        |            | model-monitoring/locations/us-central1/model-monitors/ |\n|                  |                          |           |        |            | bq1111222233334444555/model-monitoring-jobs/           |\n|                  |                          |           |        |            | bqjob1234512345123451234/feature-drift?project=        |\n|                  |                          |           |        |            | myproject&featureName=payment_type                     |\n+------------------+--------------------------+-----------+--------+------------+--------------------------------------------------------+\n',
     'Adapted (not in the official docs): the metric name `L_INTFY` is changed to `L_INFTY`.\n\n```text\n+------------------+--------------------------+-----------+--------+------------+--------------------------------------------------------+\n| input            | metric                   | threshold |  value | is_anomaly | visualization_link                                     |\n+------------------+--------------------------+-----------+--------+------------+--------------------------------------------------------+\n| dropoff_latitude | JENSEN_SHANNON_DIVERGENCE| 0.2       | 0.7    | true       | https://console.cloud.google.com/vertex-ai/            |\n|                  |                          |           |        |            | model-monitoring/locations/us-central1/model-monitors/ |\n|                  |                          |           |        |            | bq1111222233334444555/model-monitoring-jobs/           |\n|                  |                          |           |        |            | bqjob1234512345123451234/feature-drift?project=        |\n|                  |                          |           |        |            | myproject&featureName=dropoff_latitude                 |\n+------------------+--------------------------+-----------+--------+------------+--------------------------------------------------------+\n| payment_type     | L_INFTY                  | 0.3       | 0.2    | false      | https://console.cloud.google.com/vertex-ai/            |\n|                  |                          |           |        |            | model-monitoring/locations/us-central1/model-monitors/ |\n|                  |                          |           |        |            | bq1111222233334444555/model-monitoring-jobs/           |\n|                  |                          |           |        |            | bqjob1234512345123451234/feature-drift?project=        |\n|                  |                          |           |        |            | myproject&featureName=payment_type                     |\n+------------------+--------------------------+-----------+--------+------------+--------------------------------------------------------+\n',
     None),
    ('bigqueryml-sql/validate-data-skew.md',
     None,
     None,
     '- Caution: in the example outputs the `threshold` values look swapped. The query sets only `categorical_default_threshold` to `0.2` and the numerical default is `0.3`, yet the `payment_type` row (metric `L_INFTY`, a categorical metric) shows threshold `0.3` and `dropoff_latitude` shows `0.2`. The official outputs are kept as published.'),
    ('bigqueryml-sql/tfdv-validate.md',
     "for the `categorical_default_threshold` or `numerical_default_threshold` argument, the feature isn't included in the final anomaly report.\n- If you specify `L_INFTY` for the `categorical_default_threshold` argument,",
     "for the `categorical_metric_type` or `numerical_metric_type` argument, the feature isn't included in the final anomaly report.\n- If you specify `L_INFTY` for the `categorical_metric_type` argument,",
     '- Corrected from the official docs: the two bullets about `JENSEN_SHANNON_DIVERGENCE` and `L_INFTY` say they are specified for the `categorical_default_threshold` / `numerical_default_threshold` argument. Those arguments take a `FLOAT64` threshold; the metric names are values of `categorical_metric_type` and `numerical_metric_type`, so the argument names are changed.'),
    ('bigqueryml-sql/validate-data-drift.md',
     "for the `categorical_default_threshold` or `numerical_default_threshold`argument, the feature isn't included in the final anomaly report.\n  - If you specify `L_INFTY` for the `categorical_default_threshold` argument,",
     "for the `categorical_metric_type` or `numerical_metric_type` argument, the feature isn't included in the final anomaly report.\n  - If you specify `L_INFTY` for the `categorical_metric_type` argument,",
     '- Corrected from the official docs: the two bullets about `JENSEN_SHANNON_DIVERGENCE` and `L_INFTY` say they are specified for the `categorical_default_threshold` / `numerical_default_threshold` argument. Those arguments take a `FLOAT64` threshold; the metric names are values of `categorical_metric_type` and `numerical_metric_type`, so the argument names are changed.'),
    ('bigqueryml-sql/validate-data-skew.md',
     "for the `categorical_default_threshold` or `numerical_default_threshold` argument, the feature isn't included in the final anomaly report.\n  - If you specify `L_INFTY` for the `categorical_default_threshold` argument,",
     "for the `categorical_metric_type` or `numerical_metric_type` argument, the feature isn't included in the final anomaly report.\n  - If you specify `L_INFTY` for the `categorical_metric_type` argument,",
     '- Corrected from the official docs: the two bullets about `JENSEN_SHANNON_DIVERGENCE` and `L_INFTY` say they are specified for the `categorical_default_threshold` / `numerical_default_threshold` argument. Those arguments take a `FLOAT64` threshold; the metric names are values of `categorical_metric_type` and `numerical_metric_type`, so the argument names are changed.'),
    ('bigqueryml-sql/transform.md',
     None,
     None,
     '- Caution: the example output has a `culmen_depth_mm` column, but the `TRANSFORM` clause of the model created above (`species`, `island`, `culmen_length_mm`, `flipper_length_mm`, `sex`, `body_mass_g`) does not produce it, and `ML.TRANSFORM` returns the columns of the `TRANSFORM` clause. Either the output or the clause is wrong; the official text is kept as published.'),
    ('bigqueryml-sql/translate.md',
     '```bash\nOriginal Language  | Original Text | Destination Language | Translation  |  Status  |\n------- | -------- | -------- | -------- | --------\nen  |  apple  |  zh-cn. |  苹果   | |\n',
     'Adapted (not in the official docs): the destination language in the result row is changed from `zh-cn.` to `zh-CN`.\n\n```bash\nOriginal Language  | Original Text | Destination Language | Translation  |  Status  |\n------- | -------- | -------- | -------- | --------\nen  |  apple  |  zh-CN |  苹果   | |\n',
     '- Corrected from the official docs: the example result shows `zh-cn.` as the destination language, but the query on this page sets `"zh-CN" AS `Destination Language``. The result is changed to `zh-CN`.'),
    ('bigqueryml-sql/seasonality.md',
     None,
     None,
     '- Caution: the `HORIZON` default is `0`, but the stated valid input range is `[1, 10000]`, which does not contain `0`. The official text is kept as published.'),
    ('bigqueryml-sql/trend.md',
     None,
     None,
     '- Caution: the `HORIZON` default is `0`, but the stated valid input range is `[1, 10000]`, which does not contain `0`. The official text is kept as published.'),
    ('bigqueryml-sql/seasonality.md',
     None,
     None,
     '- Caution: the introduction refers to a "more detailed explanation of the trend component" on the `ML.SEASONALITY` page; the sentence is identical on the `ML.TREND` page, where it fits. The official text is kept as published.'),
    ('bigqueryml-sql/tf-idf.md',
     None,
     None,
     '- Caution: the Output section says `ML.TF_IDF` returns "the following two columns" but lists a single column type, `ARRAY<STRUCT<index INT64, value FLOAT64>>`. The official text is kept as published.'),
    ('bigqueryml-sql/seasonality.md',
     '```text\n+------------+------------------+--------------+--------+-----------+---------+--------------------+-------+--------+\n| visit_date | time_series_type | total_visits | yearly | quarterly | monthly | weekly             | daily | status |\n+------------+------------------+--------------+--------+-----------+---------+--------------------+-------+--------+\n| 2016-08-01 | history          | 1711.0       | null   | null      | null    | 169.61193783007687 | null  |        |\n| 2016-08-02 | history          | 2140.0       | null   | null      | null    | 287.0332731997334  | null  |        |\n| 2016-08-03 | history          | 2890.0       | null   | null      | null    | 445.14087763116709 | null  |        |\n| ...        | ...              | ...          | ...    | ...       | ...     | ...                | ...   | ...    |\n+------------+------------------+--------------+--------+-----------+---------+--------------------+-------+--------+\n',
     'Adapted (not in the official docs): the first column header is changed from `visit_date` to `visit_timestamp`, and the column is widened to match.\n\n```text\n+-----------------+------------------+--------------+--------+-----------+---------+--------------------+-------+--------+\n| visit_timestamp | time_series_type | total_visits | yearly | quarterly | monthly | weekly             | daily | status |\n+-----------------+------------------+--------------+--------+-----------+---------+--------------------+-------+--------+\n| 2016-08-01      | history          | 1711.0       | null   | null      | null    | 169.61193783007687 | null  |        |\n| 2016-08-02      | history          | 2140.0       | null   | null      | null    | 287.0332731997334  | null  |        |\n| 2016-08-03      | history          | 2890.0       | null   | null      | null    | 445.14087763116709 | null  |        |\n| ...             | ...              | ...          | ...    | ...       | ...     | ...                | ...   | ...    |\n+-----------------+------------------+--------------+--------+-----------+---------+--------------------+-------+--------+\n',
     '- Corrected from the official docs: the example output names the first column `visit_date`, but the query on this page selects `*` from a table whose timestamp column is `visit_timestamp` (and `ML.SEASONALITY` returns the input timestamp column). The header is changed to `visit_timestamp`, as in the `ML.TREND` example output. The row values are kept as published.'),
    ('bq-cli/bq-cli-reference-2.md',
     '- `AVRO`\n- `DATASTORE_BACKUP` (use this value for Filestore)',
     '- `AVRO`\n- `DATASTORE_BACKUP` (use this value for Firestore)',
     '- Corrected from the official docs: three `DATASTORE_BACKUP` bullets say `(use this value for Filestore)`. Firestore is the product whose exports use this value, as the same page says for the `--source_format` flag ("Load data from Firestore exports"), so `Filestore` is changed to `Firestore`.'),
    ('bq-cli/bq-cli-reference-2.md',
     '  - `CSV`\n  - `DATASTORE_BACKUP` (use this value for Filestore)',
     '  - `CSV`\n  - `DATASTORE_BACKUP` (use this value for Firestore)',
     None),
    ('bq-cli/bq-cli-reference-2.md',
     '- `CSV`\n- `DATASTORE_BACKUP` (use this value for Filestore)',
     '- `CSV`\n- `DATASTORE_BACKUP` (use this value for Firestore)',
     None),
    ('bq-cli/bq-cli-reference-2.md',
     '```text\n   --filter labels.dataSourceIds:dcm_dt\n\n',
     'Adapted (not in the official docs): the filter key in the transfer configuration example is changed from `labels.dataSourceIds` to `dataSourceIds`.\n\n```text\n   --filter dataSourceIds:dcm_dt\n\n',
     '- Corrected from the official docs: the transfer configuration example uses `--filter labels.dataSourceIds:dcm_dt`, but the text just above says to use `dataSourceIds` as the key for transfer configurations (the `labels.` prefix is for datasets). The example is changed to `--filter dataSourceIds:dcm_dt`.'),
    ('bq-cli/bq-cli-reference-2.md',
     'Example: `"arn:aws:iam::0123456789AB:policy/s3-read-role"`',
     'Example: `"arn:aws:iam::0123456789AB:role/s3-read-role"`',
     '- Corrected from the official docs: the AWS role ARN format on this page is `arn:aws:iam::AWS_ACCOUNT_ID:role/POLICY_NAME`, but its example uses `policy/`. The example is changed to `role/s3-read-role` to match the format.'),
    ('bq-cli/bq-cli-reference-2.md',
     '**`--table={true|false}` or `--t={true|false}`**',
     '**`--table={true|false}` or `-t={true|false}`**',
     '- Corrected from the official docs: the short form of `--table` is written `--t`. The same flag is `-t` in the `bq head`, `bq set-iam-policy` and `bq rm` sections of this reference, so it is changed to `-t`.'),
    ('bq-cli/bq-cli-reference-2.md',
     None,
     None,
     '- Caution: the `--start_time` and `--end_time` text says timestamps use RFC3339 UTC "Zulu", but the example passes `2020-12-19T16:39:57-08:00`, which has a UTC offset rather than `Z`. The official text is kept as published.'),
    ('bq-cli/bq-cli-reference-2.md',
     None,
     None,
     '- Caution: the `CUSTOM` hive partitioning prefixes are shown as `gs://bucket/path_to_table/{dt:DATE}/{country:STRING}/{id:INTEGER}`, while the sample path above them is `gs://bucket/path_to_table/dt=2019-06-01/country=USA/id=7/file.avro` (with the `dt=`, `country=` and `id=` keys). The official text is kept as published.'),
    ('bq-cli/bq-cli-reference-3.md',
     '**`--recursive={true|false}` or `-r{true|false}`**',
     '**`--recursive={true|false}` or `-r={true|false}`**',
     '- Corrected from the official docs: the short form of `--recursive` is written `-r{true|false}`, without the `=` that every other `-x={true|false}` short form on this page has. It is changed to `-r={true|false}`.'),
    ('bq-cli/bq-cli-reference-1.md',
     None,
     None,
     '- Caution: the `--bigqueryrc` flag text says that if the environment variable is not set, `$HOME/.bigqueryrc` is used, and if that file does not exist, `~/.bigqueryrc` is used. These are the same path, so the fallback is redundant. The official text is kept as published.'),
    ('bq-cli/bq-cli-reference-1.md',
     None,
     None,
     '- Caution: the `--format` text says "If `none` is specified, then the command produces no output", but `none` is not in the list of values above it (`pretty`, `sparse`, `prettyjson`, `json`, `csv`). The official text is kept as published.'),
    ('dataform-cli/dataform-core-reference.md',
     '` additionalOptions: {numeric_option: "5"`, `string_option: \'"string-value"\'}`',
     '`additionalOptions: {numeric_option: "5", string_option: \'"string-value"\'}`',
     '- Corrected from the official docs: the `additionalOptions` example is split into two code spans, ` additionalOptions: {numeric_option: "5"` and `string_option: \'"string-value"\'}`, so the braces are unbalanced. The two spans are joined into one.'),
    ('dataform-cli/dataform-core-reference.md',
     'A sub-folder within the `tableFolderRoot`.',
     'A sub-folder within the `table_folder_root`.',
     '- Corrected from the official docs: the `table_folder_subpath` row refers to `tableFolderRoot`, but the property defined in the row above it on this page is `table_folder_root`. The reference is changed to `table_folder_root`.'),
    ('dataform-cli/dataform-core-reference.md',
     None,
     None,
     '- Caution: the section heading is `CommonContext`, while the `operate` signature refers to `ICommonContext` (the other context types on this page use the `I` prefix, and `ICommonContext` is not defined here). The official text is kept as published.'),
    ('dataform-cli/dataform-core-reference.md',
     None,
     None,
     '- Caution: the `when` method is listed as `(cond: boolean, trueCase: string, falseCase: string) => string`, but its description says `falseCase` is optional and defaults to an empty string. The official text is kept as published.'),
    ('legacy-sql/legacy-sql-1.md',
     'the function returns `1274259481071200`, the microsecond representation of `2010-01-01 00:00`.',
     'the function returns `1262304000000000`, the microsecond representation of `2010-01-01 00:00`.',
     '- Corrected from the official docs: the `UTC_USEC_TO_YEAR` description says the function returns `1274259481071200`, which is the input value of the example below it (a timestamp in May 2010). That example shows `1262304000000000` as the result, the microsecond value of `2010-01-01 00:00`, so the description is changed to match.'),
    ('legacy-sql/legacy-sql-1.md',
     '| [`TOP() ... COUNT(*)`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#top) | Returns the top max_records records by frequency. |\n| [`UNIQUE()`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#unique) | Returns the set of unique, non-NULL values ... |\n| [`VARIANCE()`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#variance) | Computes the variance of the values ... |\n| [`VAR_POP()`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#var_pop) | Computes the population variance of the values ... |\n| [`VAR_SAMP()`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#var_samp) | Computes the sample variance of the values ... |\n\n| Arithmetic operators ||\n|---|---|',
     '| [`TOP() ... COUNT(*)`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#top) | Returns the top max_values records by frequency. |\n| [`UNIQUE()`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#unique) | Returns the set of unique, non-NULL values ... |\n| [`VARIANCE()`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#variance) | Computes the variance of the values ... |\n| [`VAR_POP()`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#var_pop) | Computes the population variance of the values ... |\n| [`VAR_SAMP()`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#var_samp) | Computes the sample variance of the values ... |\n\n| Arithmetic operators ||\n|---|---|',
     '- Corrected from the official docs: the `TOP()` summary rows in both aggregate-function tables, and the `TOP` description, say "top max_records records". The syntax on this page is `TOP(field|alias[, max_values][,multiplier])` and the parameter is `max_values`, so `max_records` is changed to `max_values`.'),
    ('legacy-sql/legacy-sql-1.md',
     '| [`TOP() ... COUNT(*)`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#top) | Returns the top max_records records by frequency. |\n| [`UNIQUE()`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#unique) | Returns the set of unique, non-NULL values ... |\n| [`VARIANCE()`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#variance) | Computes the variance of the values ... |\n| [`VAR_POP()`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#var_pop) | Computes the population variance of the values ... |\n| [`VAR_SAMP()`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#var_samp) | Computes the sample variance of the values ... |\n\n`AVG(numeric_expr)`\n:   Returns the average of the values for a group of rows computed by',
     '| [`TOP() ... COUNT(*)`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#top) | Returns the top max_values records by frequency. |\n| [`UNIQUE()`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#unique) | Returns the set of unique, non-NULL values ... |\n| [`VARIANCE()`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#variance) | Computes the variance of the values ... |\n| [`VAR_POP()`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#var_pop) | Computes the population variance of the values ... |\n| [`VAR_SAMP()`](https://docs.cloud.google.com/bigquery/docs/reference/legacy-sql#var_samp) | Computes the sample variance of the values ... |\n\n`AVG(numeric_expr)`\n:   Returns the average of the values for a group of rows computed by',
     None),
    ('legacy-sql/legacy-sql-1.md',
     'Returns the top *max_records* records by frequency.',
     'Returns the top *max_values* records by frequency.',
     None),
    ('legacy-sql/legacy-sql-1.md',
     None,
     None,
     '- Conflicting official statements: the `GROUP BY` text says expressions computed in the `SELECT` clause (and their results) cannot be used as group keys, but the examples on this page group by the alias of a computed `IF(...)` expression (`GROUP BY state, sex`) and by the alias of a computed distance, and the introduction says aliases can be used in `GROUP BY`. The official text is kept as published.'),
    ('legacy-sql/legacy-sql-1.md',
     None,
     None,
     '- Caution: the n-gram example text says terms occur "at most 10,000 times", but the query tests `ngram_count < 10000`, which excludes exactly 10,000. The official text is kept as published.'),
    ('legacy-sql/legacy-sql-1.md',
     None,
     None,
     '- Caution: the `join_type` grammar contains `[ FULL ] [ OUTER ]`, which also allows an empty join type, while the text on this page lists `INNER`, `[FULL|RIGHT|LEFT] OUTER` and `CROSS JOIN`. The official text is kept as published.'),
    ('legacy-sql/legacy-sql-1.md',
     None,
     None,
     '- Caution: the bounding-box example is described as "centered around San Francisco (37.46, -122.50)", but the query bounds latitude from 37.46 to 37.65 and longitude from -122.50 to -122.30, so that point is a corner rather than the center. The official text is kept as published.'),
    ('legacy-sql/legacy-sql-2.md',
     'have a length greater than 4**',
     'have a length of at least 4**',
     '- Corrected from the official docs: the table-wildcard example heading says names "have a length greater than 4", but the query uses `length(table_id) >= 4` and the result lists `mydata.ooze`, whose name has length 4. The heading is changed to "a length of at least 4".'),
    ('legacy-sql/legacy-sql-2.md',
     "```sql\n#legacySQL\nSELECT\n  TLD(repository_homepage) AS user_tld,\n  COUNT(*) AS activity_count\nFROM\n  [bigquery-public-data:samples.github_timeline]\nGROUP BY\n  user_tld\nHAVING\n  /* Only consider TLDs that are NOT NULL */\n  /* or in our list of common TLDs */\n  user_tld IS NOT NULL AND NOT user_tld\n  IN ('','.com','.net','.org','.info','.edu')\nORDER BY\n  activity_count DESC\nLIMIT 5;\n",
     "Adapted (not in the official docs): the second comment is changed to say that TLDs in the list are also excluded (both conditions must hold).\n\n```sql\n#legacySQL\nSELECT\n  TLD(repository_homepage) AS user_tld,\n  COUNT(*) AS activity_count\nFROM\n  [bigquery-public-data:samples.github_timeline]\nGROUP BY\n  user_tld\nHAVING\n  /* Only consider TLDs that are NOT NULL */\n  /* and not in our list of common TLDs */\n  user_tld IS NOT NULL AND NOT user_tld\n  IN ('','.com','.net','.org','.info','.edu')\nORDER BY\n  activity_count DESC\nLIMIT 5;\n",
     '- Corrected from the official docs: the `HAVING` clause has the comments "Only consider TLDs that are NOT NULL" and "or in our list of common TLDs", but the condition `user_tld IS NOT NULL AND NOT user_tld IN (...)` excludes the listed TLDs, as the text above the query says ("TLDs that are not in a list of common examples"). The comment is changed to "and not in our list of common TLDs", matching the `AND` of the condition.'),
    ('legacy-sql/legacy-sql-2.md', "  ```sql\n  #legacySQL\n  SELECT\n    title,\n    HASH(title) AS hash_value,\n    IF(ABS(HASH(title)) % 2 == 1, 'True', 'False')\n      AS included_in_sample\n  FROM\n    [bigquery-public-data:samples.wikipedia]\n  WHERE\n    wp_namespace = 0\n  LIMIT 5;\n  ", "  Adapted (not in the official docs): the comparison is changed from `== 1` to `== 0`, so the query tests that the modulo is zero, and `ABS` is removed, because a zero remainder is zero for a negative hash value too.\n\n  ```sql\n  #legacySQL\n  SELECT\n    title,\n    HASH(title) AS hash_value,\n    IF(HASH(title) % 2 == 0, 'True', 'False')\n      AS included_in_sample\n  FROM\n    [bigquery-public-data:samples.wikipedia]\n  WHERE\n    wp_namespace = 0\n  LIMIT 5;\n  ", '- Corrected from the official docs: the text says the query checks whether the hash modulo `2` is zero ("the modulo n of the hash equals zero"), but the query tests `ABS(HASH(title)) % 2 == 1`. The comparison is changed to `== 0` to match the text. The text also explains `ABS` by "`HASH` can return negative values, and the modulo operator on a negative value yields a negative value"; a test for a zero remainder doesn\'t depend on the sign, so `ABS` is removed from the query and the explanation is changed to say so.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     None,
     None,
     '- Caution: the error message example gives the valid timestamp range as `[0001-01-1 00:00:00, 9999-12-31 23:59:59.999999]`, while the same page writes the minimum as `0001-01-01 00:00:00.000000`. The official text is kept as published.'),
    ('googlesql-functions/aead_encryption_functions.md',
     "```sql\nDECLARE kms_resource_name STRING;\nDECLARE first_level_keyset BYTES;\nSET kms_resource_name = 'gcp-kms://projects/my-project/locations/us/keyRings/my-key-ring/cryptoKeys/my-crypto-key';\nSET first_level_keyset = b'\\012\\044\\000\\107\\275\\360\\176\\264\\206\\332\\235\\215\\304...';\n\nCREATE TABLE daead.EncryptedCustomerData AS\nSELECT\n  customer_id,\n  DETERMINISTC_ENCRYPT(\n    KEYS.KEYSET_CHAIN(kms_resource_name, first_level_keyset),\n    favorite_animal,\n    CAST(CAST(customer_id AS STRING) AS BYTES)\n  ) AS encrypted_animal\nFROM\n  daead.RawCustomerData;\n",
     "Adapted (not in the official docs): corrected the misspelled function name `DETERMINISTC_ENCRYPT` to `DETERMINISTIC_ENCRYPT`, and the input table `daead.RawCustomerData`, which this page never creates, is changed to `aead.RawCustomerData`, the table created at the start of this example.\n\n```sql\nDECLARE kms_resource_name STRING;\nDECLARE first_level_keyset BYTES;\nSET kms_resource_name = 'gcp-kms://projects/my-project/locations/us/keyRings/my-key-ring/cryptoKeys/my-crypto-key';\nSET first_level_keyset = b'\\012\\044\\000\\107\\275\\360\\176\\264\\206\\332\\235\\215\\304...';\n\nCREATE TABLE daead.EncryptedCustomerData AS\nSELECT\n  customer_id,\n  DETERMINISTIC_ENCRYPT(\n    KEYS.KEYSET_CHAIN(kms_resource_name, first_level_keyset),\n    favorite_animal,\n    CAST(CAST(customer_id AS STRING) AS BYTES)\n  ) AS encrypted_animal\nFROM\n  aead.RawCustomerData;\n",
     '- Corrected from the official docs: the example called `DETERMINISTC_ENCRYPT`, which is a misspelling; it is changed to `DETERMINISTIC_ENCRYPT`, the name given in the `DETERMINISTIC_ENCRYPT` syntax on the same page. It also reads `daead.RawCustomerData`, which no step on this page creates; the input is changed to `aead.RawCustomerData`, the table that the first statement of this example creates.'),
    ('googlesql-functions/aead_encryption_functions.md',
     "```sql\nDECLARE kms_resource_name STRING;\nDECLARE first_level_keyset BYTES;\nSET kms_resource_name = 'gcp-kms://projects/my-project/locations/us/keyRings/my-key-ring/cryptoKeys/my-crypto-key';\nSET first_level_keyset = b'\\012\\044\\000\\107\\275\\360\\176\\264\\206\\332\\235\\215\\304...';\n\nSELECT\n  customer_id,\n  DETERMINISTIC_DECRYPT_BYTES(\n    KEYS.KEYSET_CHAIN(kms_resource_name, first_level_keyset),\n    encrypted_animal,\n    CAST(CAST(customer_id AS STRING) AS BYTES)\n  ) AS favorite_animal\nFROM dead.EncryptedCustomerData;\n",
     "Adapted (not in the official docs): corrected the dataset name `dead` to `daead`.\n\n```sql\nDECLARE kms_resource_name STRING;\nDECLARE first_level_keyset BYTES;\nSET kms_resource_name = 'gcp-kms://projects/my-project/locations/us/keyRings/my-key-ring/cryptoKeys/my-crypto-key';\nSET first_level_keyset = b'\\012\\044\\000\\107\\275\\360\\176\\264\\206\\332\\235\\215\\304...';\n\nSELECT\n  customer_id,\n  DETERMINISTIC_DECRYPT_BYTES(\n    KEYS.KEYSET_CHAIN(kms_resource_name, first_level_keyset),\n    encrypted_animal,\n    CAST(CAST(customer_id AS STRING) AS BYTES)\n  ) AS favorite_animal\nFROM daead.EncryptedCustomerData;\n",
     '- Corrected from the official docs: the decrypt query read from `dead.EncryptedCustomerData`, but the previous example creates `daead.EncryptedCustomerData`; the dataset name is changed to `daead`.'),
    ('googlesql-functions/aead_encryption_functions.md',
     None,
     None,
     '- Caution: the official example `json_keyset` repeats the `"key"` member twice in one JSON object (one per key) although the text says it contains two keys. A JSON object with duplicate names keeps only the first in a JSON value (see the "No strict validation" note in the JSON functions page). The intended form (for example one `"key"` array with two elements) is not stated, so the example is kept as published.'),
    ('googlesql-functions/aggregate_functions.md',
     'the `customers` and `vendor` tables:',
     'the `customers` and `vendors` tables:',
     '- Corrected from the official docs: the text named the table `vendor`, but the example defines and reads `vendors`; the name is changed to `vendors`.'),
    ('googlesql-functions/compression-functions.md',
     "```sql\nSELECT ZSTD_COMPRESS(b'bytes_value', level => 1);\n\n/*------------------------------+\n | result                       |\n +------------------------------+\n | KLUv/SALWQAAYnl0ZXNfdmFsdWU= |\n +------------------------------*/\n",
     "Adapted (not in the official docs): added the missing `AS result` alias so the query matches the `result` column shown.\n\n```sql\nSELECT ZSTD_COMPRESS(b'bytes_value', level => 1) AS result;\n\n/*------------------------------+\n | result                       |\n +------------------------------+\n | KLUv/SALWQAAYnl0ZXNfdmFsdWU= |\n +------------------------------*/\n",
     '- Corrected from the official docs: the query had no alias although the result shows a column named `result` (the other examples use `AS result`); `AS result` is added.'),
    ('googlesql-functions/conversion_functions.md',
     '```sql\n-- This example shows how a string with a decimal point is parsed.\nSELECT PARSE_BIGNUMERIC("123.45") AS parsed;\n\n/*--------+\n | parsed |\n +--------+\n | 123.45 |\n +--------*/\n\n-- This example shows how a string with an exponent is parsed.\nSELECT PARSE_BIGNUMERIC("123.456E37") AS parsed;\n\n/*-----------------------------------------+\n | parsed                                  |\n +-----------------------------------------+\n | 123400000000000000000000000000000000000 |\n +-----------------------------------------*/\n\n-- This example shows the rounding when digits after the decimal point exceeds 38.\nSELECT PARSE_BIGNUMERIC("1.123456789012345678901234567890123456789") as parsed;\n\n/*------------------------------------------+\n | parsed                                   |\n +------------------------------------------+\n | 1.12345678901234567890123456789012345679 |\n +------------------------------------------*/\n',
     'Adapted (not in the official docs): changed the input `123.456E37` to `12.34E37` so it matches the result shown.\n\n```sql\n-- This example shows how a string with a decimal point is parsed.\nSELECT PARSE_BIGNUMERIC("123.45") AS parsed;\n\n/*--------+\n | parsed |\n +--------+\n | 123.45 |\n +--------*/\n\n-- This example shows how a string with an exponent is parsed.\nSELECT PARSE_BIGNUMERIC("12.34E37") AS parsed;\n\n/*-----------------------------------------+\n | parsed                                  |\n +-----------------------------------------+\n | 123400000000000000000000000000000000000 |\n +-----------------------------------------*/\n\n-- This example shows the rounding when digits after the decimal point exceeds 38.\nSELECT PARSE_BIGNUMERIC("1.123456789012345678901234567890123456789") as parsed;\n\n/*------------------------------------------+\n | parsed                                   |\n +------------------------------------------+\n | 1.12345678901234567890123456789012345679 |\n +------------------------------------------*/\n',
     '- Corrected from the official docs: the input `123.456E37` is 1.23456e39, which is outside the BIGNUMERIC range and cannot give the 39-digit result `1234` followed by zeros that is shown. The input is changed to `12.34E37`, which gives that result (the NUMERIC example uses the same pattern, `12.34E27`).'),
    ('googlesql-functions/conversion_functions.md',
     'range\nof `BIGNUMERIC`:\n\n```sql\nSELECT PARSE_NUMERIC("12.34E100',
     'range\nof `NUMERIC`:\n\n```sql\nSELECT PARSE_NUMERIC("12.34E100',
     '- Corrected from the official docs: the invalid `PARSE_NUMERIC` example said the value falls outside the range of `BIGNUMERIC`; `PARSE_NUMERIC` returns `NUMERIC` (the same sentence is correct for `PARSE_BIGNUMERIC`), so it is changed to `NUMERIC`.'),
    ('googlesql-functions/conversion_functions.md',
     '```sql\nSELECT CAST("2020-06-02 17:00:53.110+00:00" AS TIMESTAMP) AS as_timestamp\n\n-- Results depend upon where this query was executed.\n/*-----------------------------+\n | as_timestamp                |\n +-----------------------------+\n | 2020-06-03 00:00:53.110 UTC |\n +-----------------------------*/\n',
     'Adapted (not in the official docs): changed the shown result to `2020-06-02 17:00:53.110 UTC`, the instant the input string denotes.\n\n```sql\nSELECT CAST("2020-06-02 17:00:53.110+00:00" AS TIMESTAMP) AS as_timestamp\n\n-- Results depend upon where this query was executed.\n/*-----------------------------+\n | as_timestamp                |\n +-----------------------------+\n | 2020-06-02 17:00:53.110 UTC |\n +-----------------------------*/\n',
     '- Corrected from the official docs: the input `2020-06-02 17:00:53.110+00:00` has offset 0, so the result is `2020-06-02 17:00:53.110 UTC`, not `2020-06-03 00:00:53.110 UTC`. The next paragraph says the `FORMAT` examples return the same output, and they parse 17:00:53.110 at offset 0.'),
    ('googlesql-functions/conversion_functions.md',
     None,
     None,
     "- Conflicting official statements: in the `RANGE<TIMESTAMP>` example the two inputs are both written with `+08`, but the result shows the lower bound as `TIMESTAMP '2014-09-27 12:30:00+08'` and the upper bound as `TIMESTAMP '2016-10-17 11:15:00 UTC'`. The two bounds use different forms, and the page does not say which is right; the result is kept as published."),
    ('googlesql-functions/conversion_functions.md',
     None,
     None,
     "- Conflicting official statements: the text says the default time zone is UTC when `AT TIME ZONE` is omitted, but the `TZH:TZM` example for `TIMESTAMP '2008-12-25 00:00:00+00:00'` shows `2008-12-24 16:00:00 -08:00`, and its comment says results depend on where the query was run. The page does not say which applies; the result is kept as published."),
    ('googlesql-functions/federated_query_functions.md',
     '`uuid`, `boxer`, and others',
     '`uuid`, `box`, and others',
     '- Corrected from the official docs: the list of unsupported PostgreSQL types named `boxer`, which is not a PostgreSQL type; the type mapping table on the same page lists `box` (NOT SUPPORTED), so it is changed to `box`.'),
    ('googlesql-functions/functions-reference.md',
     "```sql\nFUNC(named_argument=>x).  # Some function\n(x).FUNC()  # Error: The first argument can't be a named argument.\n\nCAST(x AS INT64)\n(x).CAST(AS INT64)  # Error: CAST syntax isn't supported in chained function calls.\n\nGROUPING(x)\n(x).GROUPING()  # Error: The argument isn't an expression.\n",
     "Adapted (not in the official docs): removed a stray trailing period after `FUNC(named_argument=>x)`.\n\n```sql\nFUNC(named_argument=>x)  # Some function\n(x).FUNC()  # Error: The first argument can't be a named argument.\n\nCAST(x AS INT64)\n(x).CAST(AS INT64)  # Error: CAST syntax isn't supported in chained function calls.\n\nGROUPING(x)\n(x).GROUPING()  # Error: The argument isn't an expression.\n",
     '- Corrected from the official docs: the first line of the error examples ended with a stray `.` after `FUNC(named_argument=>x)`; the other lines in the block have none, so it is removed.'),
    ('googlesql-functions/geography_functions-1.md',
     'This takes a WKB-formatted hexadecimal-encoded string and returns a\n`GEOGRAPHY` point:\n\n```sql\nSELECT ST_GEOGFROM(FROM_HEX',
     'This takes WKB-formatted bytes and returns a `GEOGRAPHY` point:\n\n```sql\nSELECT ST_GEOGFROM(FROM_HEX',
     '- Corrected from the official docs: the descriptions of the second and third `ST_GEOGFROM` WKB examples were swapped. `FROM_HEX(...)` returns `BYTES`, and the quoted literal is a hexadecimal `STRING`, as the argument description on the same page defines, so the two descriptions are exchanged.'),
    ('googlesql-functions/geography_functions-1.md',
     "This takes WKB-formatted bytes and returns a `GEOGRAPHY` point:\n\n```sql\nSELECT ST_GEOGFROM('0101",
     "This takes a WKB-formatted hexadecimal-encoded string and returns a\n`GEOGRAPHY` point:\n\n```sql\nSELECT ST_GEOGFROM('0101",
     None),
    ('googlesql-functions/geography_functions-1.md',
     'reads the WKT string `POLYGON((0 0, 0 2, 2 2, 0 2, 0 0))`',
     'reads the WKT string `POLYGON((0 0, 0 2, 2 2, 2 0, 0 0))`',
     '- Corrected from the official docs: the text gave the polygon as `POLYGON((0 0, 0 2, 2 2, 0 2, 0 0))` (repeating `0 2`), but the query on the same page reads `POLYGON((0 0, 0 2, 2 2, 2 0, 0 0))`; the text is changed to match.'),
    ('googlesql-functions/geography_functions-1.md',
     "second geography.\n- `directed`: A named argument with a `BOOL` value. Represents the type of\n  computation to use on the input geographies. If this argument isn't\n  specified, `directed => FALSE` is used by default.\n\n  - `FALSE`: The largest Hausdorff distance found in\n    (`geography_1`, `geography_2`) and\n    (`geography_2`, `geography_1`).\n\n  - `TRUE` (default): The Hausdorff distance for",
     "second geography.\n- `directed`: A named argument with a `BOOL` value. Represents the type of\n  computation to use on the input geographies. If this argument isn't\n  specified, `directed => FALSE` is used by default.\n\n  - `FALSE` (default): The largest Hausdorff distance found in\n    (`geography_1`, `geography_2`) and\n    (`geography_2`, `geography_1`).\n\n  - `TRUE`: The Hausdorff distance for",
     '- Corrected from the official docs: the `directed` bullets marked `TRUE` as the default, but the sentence above them says `directed => FALSE` is used by default. The `(default)` label is moved from `TRUE` to `FALSE`.'),
    ('googlesql-functions/geography_functions-1.md',
     "meters on the surface of the Earth.\n- `directed`: A named argument with a `BOOL` value. Represents the type of\n  computation to use on the input geographies. If this argument isn't\n  specified, `directed => FALSE` is used by default.\n\n  - `FALSE`: The largest Hausdorff distance found in\n    (`geography_1`, `geography_2`) and\n    (`geography_2`, `geography_1`).\n\n  - `TRUE` (default): The Hausdorff distance for",
     "meters on the surface of the Earth.\n- `directed`: A named argument with a `BOOL` value. Represents the type of\n  computation to use on the input geographies. If this argument isn't\n  specified, `directed => FALSE` is used by default.\n\n  - `FALSE` (default): The largest Hausdorff distance found in\n    (`geography_1`, `geography_2`) and\n    (`geography_2`, `geography_1`).\n\n  - `TRUE`: The Hausdorff distance for",
     None),
    ('googlesql-functions/geography_functions-1.md',
     'If `geometry_1` is completely contained in `geometry_2`',
     'If `geography_1` is completely contained in `geography_2`',
     '- Corrected from the official docs: the text named the arguments `geometry_1` and `geometry_2`, but the `ST_DIFFERENCE` syntax defines `geography_1` and `geography_2`; the names are changed.'),
    ('googlesql-functions/geography_functions-1.md',
     'appear in both input `geometry_1` and `geometry_2`,',
     'appear in both input `geography_1` and `geography_2`,',
     '- Corrected from the official docs: the text named the arguments `geometry_1` and `geometry_2`, but the `ST_INTERSECTION` syntax defines `geography_1` and `geography_2`; the names are changed.'),
    ('googlesql-functions/geography_functions-1.md',
     "```sql\nWITH example AS (\n  SELECT ST_GEOGFROMTEXT('POINT(0 0)') AS geography\n  UNION ALL\n  SELECT ST_GEOGFROMTEXT('MULTIPOINT(0 0, 1 1)') AS geography\n  UNION ALL\n  SELECT ST_GEOGFROMTEXT('GEOMETRYCOLLECTION(POINT(0 0), LINESTRING(1 2, 2 1))'))\nSELECT\n  geography AS original_geography,\n  ST_DUMP(geography) AS dumped_geographies\nFROM example\n\n/*-------------------------------------+------------------------------------+\n |         original_geographies        |      dumped_geographies            |\n +-------------------------------------+------------------------------------+\n | POINT(0 0)                          | [POINT(0 0)]                       |\n | MULTIPOINT(0 0, 1 1)                | [POINT(0 0), POINT(1 1)]           |\n | GEOMETRYCOLLECTION(POINT(0 0),      | [POINT(0 0), LINESTRING(1 2, 2 1)] |\n |   LINESTRING(1 2, 2 1))             |                                    |\n +-------------------------------------+------------------------------------*/\n",
     "Adapted (not in the official docs): changed the result header `original_geographies` to `original_geography`, the alias used in the query.\n\n```sql\nWITH example AS (\n  SELECT ST_GEOGFROMTEXT('POINT(0 0)') AS geography\n  UNION ALL\n  SELECT ST_GEOGFROMTEXT('MULTIPOINT(0 0, 1 1)') AS geography\n  UNION ALL\n  SELECT ST_GEOGFROMTEXT('GEOMETRYCOLLECTION(POINT(0 0), LINESTRING(1 2, 2 1))'))\nSELECT\n  geography AS original_geography,\n  ST_DUMP(geography) AS dumped_geographies\nFROM example\n\n/*-------------------------------------+------------------------------------+\n |         original_geography         |      dumped_geographies            |\n +-------------------------------------+------------------------------------+\n | POINT(0 0)                          | [POINT(0 0)]                       |\n | MULTIPOINT(0 0, 1 1)                | [POINT(0 0), POINT(1 1)]           |\n | GEOMETRYCOLLECTION(POINT(0 0),      | [POINT(0 0), LINESTRING(1 2, 2 1)] |\n |   LINESTRING(1 2, 2 1))             |                                    |\n +-------------------------------------+------------------------------------*/\n",
     '- Corrected from the official docs: the result header showed `original_geographies`, but the query aliases the column `original_geography`; the header is changed to match (both `ST_DUMP` examples).'),
    ('googlesql-functions/geography_functions-1.md',
     "```sql\nWITH example AS (\n  SELECT ST_GEOGFROMTEXT('GEOMETRYCOLLECTION(POINT(0 0), LINESTRING(1 2, 2 1))') AS geography)\nSELECT\n  geography AS original_geography,\n  ST_DUMP(geography, 1) AS dumped_geographies\nFROM example\n\n/*-------------------------------------+------------------------------+\n |         original_geographies        |      dumped_geographies      |\n +-------------------------------------+------------------------------+\n | GEOMETRYCOLLECTION(POINT(0 0),      | [LINESTRING(1 2, 2 1)]       |\n |   LINESTRING(1 2, 2 1))             |                              |\n +-------------------------------------+------------------------------*/\n",
     "Adapted (not in the official docs): changed the result header `original_geographies` to `original_geography`, the alias used in the query.\n\n```sql\nWITH example AS (\n  SELECT ST_GEOGFROMTEXT('GEOMETRYCOLLECTION(POINT(0 0), LINESTRING(1 2, 2 1))') AS geography)\nSELECT\n  geography AS original_geography,\n  ST_DUMP(geography, 1) AS dumped_geographies\nFROM example\n\n/*-------------------------------------+------------------------------+\n |         original_geography         |      dumped_geographies      |\n +-------------------------------------+------------------------------+\n | GEOMETRYCOLLECTION(POINT(0 0),      | [LINESTRING(1 2, 2 1)]       |\n |   LINESTRING(1 2, 2 1))             |                              |\n +-------------------------------------+------------------------------*/\n",
     None),
    ('googlesql-functions/geography_functions-1.md',
     "```sql\nSELECT\n  ST_DIFFERENCE(\n      ST_GEOGFROMTEXT('POLYGON((0 0, 10 0, 10 10, 0 0))'),\n      ST_GEOGFROMTEXT('POLYGON((4 2, 6 2, 8 6, 4 2))')\n  );\n\n/*--------------------------------------------------------+\n | difference_of_geog1_and_geog2                          |\n +--------------------------------------------------------+\n | POLYGON((0 0, 10 0, 10 10, 0 0), (8 6, 6 2, 4 2, 8 6)) |\n +--------------------------------------------------------*/\n",
     "Adapted (not in the official docs): added the missing `AS difference_of_geog1_and_geog2` alias so the query matches the column shown.\n\n```sql\nSELECT\n  ST_DIFFERENCE(\n      ST_GEOGFROMTEXT('POLYGON((0 0, 10 0, 10 10, 0 0))'),\n      ST_GEOGFROMTEXT('POLYGON((4 2, 6 2, 8 6, 4 2))')\n  ) AS difference_of_geog1_and_geog2;\n\n/*--------------------------------------------------------+\n | difference_of_geog1_and_geog2                          |\n +--------------------------------------------------------+\n | POLYGON((0 0, 10 0, 10 10, 0 0), (8 6, 6 2, 4 2, 8 6)) |\n +--------------------------------------------------------*/\n",
     '- Corrected from the official docs: the query had no alias although the result shows a column named `difference_of_geog1_and_geog2`; the alias is added.'),
    ('googlesql-functions/geography_functions-2.md',
     None,
     None,
     '- Conflicting official statements: the `ST_REGIONSTATS` syntax names the optional argument `band` (`[ , [band => ] value ]`), but the text refers to "the raster band named `band_name`" and documents the argument as `band_name`. The page does not say which name is right, so both are kept as published.'),
    ('googlesql-functions/geography_functions-2.md',
     None,
     None,
     '- Caution: the official `ST_REGIONSTATS` return type lists the first field as `count ,` with no data type, while the other fields have types. The type is not stated on any page, so it is kept as published.'),
    ('googlesql-functions/interval_functions.md',
     '**Return Data Type**\n\n`INTERVAL`\n\n**Examples**\n\nIn the following example, different parts of two intervals',
     '**Return Data Type**\n\n`INT64`\n\n**Examples**\n\nIn the following example, different parts of two intervals',
     '- Corrected from the official docs: the return type of `EXTRACT(part FROM interval_expression)` was given as `INTERVAL`, but the description says it returns the value of the date part and every example result is a plain integer; it is changed to `INT64`.'),
    ('googlesql-functions/json_functions-1.md',
     '```googlesql\n-- An error is thrown if you provide an invalid JSONPath.\nSELECT JSON_EXTRACT_STRING_ARRAY(\'["foo", "bar", "baz"]\', \'INVALID_JSONPath\') AS result;\n\n-- If the JSON formatted string is invalid, then NULL is returned.\nSELECT JSON_EXTRACT_STRING_ARRAY(\'}}\', \'$\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If the JSON document is NULL, then NULL is returned.\nSELECT JSON_EXTRACT_STRING_ARRAY(NULL, \'$\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath doesn\'t match anything, then the output is NULL.\nSELECT JSON_EXTRACT_STRING_ARRAY(\'{"a": ["foo", "bar", "baz"]}\', \'$.b\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath matches an object that isn\'t an array, then the output is NULL.\nSELECT JSON_EXTRACT_STRING_ARRAY(\'{"a": "foo"}\', \'$\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath matches an array of non-scalar objects, then the output is NULL.\nSELECT JSON_EXTRACT_STRING_ARRAY(\'{"a": [{"b": "foo", "c": 1}, {"b": "bar", "c":2}], "d": "baz"}\', \'$.a\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath matches an array of mixed scalar and non-scalar objects, then the output is NULL.\nSELECT JSON_EXTRACT_STRING_ARRAY(\'{"a": [10, {"b": 20}]\', \'$.a\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath matches an empty JSON array, then the output is an empty array instead of NULL.\nSELECT JSON_EXTRACT_STRING_ARRAY(\'{"a": "foo", "b": []}\', \'$.b\') AS result;\n\n/*--------+\n | result |\n +--------+\n | []     |\n +--------*/\n\n-- The following query produces and error because the final output can\'t be an\n-- array with NULLs.\nSELECT JSON_EXTRACT_STRING_ARRAY(\'["world", 1, null]\') AS result;\n',
     'Adapted (not in the official docs): added the missing closing `}` of the JSON object in the input string.\n\n```googlesql\n-- An error is thrown if you provide an invalid JSONPath.\nSELECT JSON_EXTRACT_STRING_ARRAY(\'["foo", "bar", "baz"]\', \'INVALID_JSONPath\') AS result;\n\n-- If the JSON formatted string is invalid, then NULL is returned.\nSELECT JSON_EXTRACT_STRING_ARRAY(\'}}\', \'$\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If the JSON document is NULL, then NULL is returned.\nSELECT JSON_EXTRACT_STRING_ARRAY(NULL, \'$\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath doesn\'t match anything, then the output is NULL.\nSELECT JSON_EXTRACT_STRING_ARRAY(\'{"a": ["foo", "bar", "baz"]}\', \'$.b\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath matches an object that isn\'t an array, then the output is NULL.\nSELECT JSON_EXTRACT_STRING_ARRAY(\'{"a": "foo"}\', \'$\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath matches an array of non-scalar objects, then the output is NULL.\nSELECT JSON_EXTRACT_STRING_ARRAY(\'{"a": [{"b": "foo", "c": 1}, {"b": "bar", "c":2}], "d": "baz"}\', \'$.a\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath matches an array of mixed scalar and non-scalar objects, then the output is NULL.\nSELECT JSON_EXTRACT_STRING_ARRAY(\'{"a": [10, {"b": 20}]}\', \'$.a\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath matches an empty JSON array, then the output is an empty array instead of NULL.\nSELECT JSON_EXTRACT_STRING_ARRAY(\'{"a": "foo", "b": []}\', \'$.b\') AS result;\n\n/*--------+\n | result |\n +--------+\n | []     |\n +--------*/\n\n-- The following query produces and error because the final output can\'t be an\n-- array with NULLs.\nSELECT JSON_EXTRACT_STRING_ARRAY(\'["world", 1, null]\') AS result;\n',
     '- Corrected from the official docs: the input string `\'{"a": [10, {"b": 20}]\'` was missing the closing `}` of the outer object; it is changed to `\'{"a": [10, {"b": 20}]}\'`, a valid JSON object as in the neighboring examples.'),
    ('googlesql-functions/json_functions-2.md',
     '```googlesql\n-- An error is thrown if you provide an invalid JSONPath.\nSELECT JSON_VALUE_ARRAY(\'["foo", "bar", "baz"]\', \'INVALID_JSONPath\') AS result;\n\n-- If the JSON-formatted string is invalid, then NULL is returned.\nSELECT JSON_VALUE_ARRAY(\'}}\', \'$\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If the JSON document is NULL, then NULL is returned.\nSELECT JSON_VALUE_ARRAY(NULL, \'$\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath doesn\'t match anything, then the output is NULL.\nSELECT JSON_VALUE_ARRAY(\'{"a": ["foo", "bar", "baz"]}\', \'$.b\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath matches an object that isn\'t an array, then the output is NULL.\nSELECT JSON_VALUE_ARRAY(\'{"a": "foo"}\', \'$\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath matches an array of non-scalar objects, then the output is NULL.\nSELECT JSON_VALUE_ARRAY(\'{"a": [{"b": "foo", "c": 1}, {"b": "bar", "c": 2}], "d": "baz"}\', \'$.a\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath matches an array of mixed scalar and non-scalar objects,\n-- then the output is NULL.\nSELECT JSON_VALUE_ARRAY(\'{"a": [10, {"b": 20}]\', \'$.a\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath matches an empty JSON array, then the output is an empty array instead of NULL.\nSELECT JSON_VALUE_ARRAY(\'{"a": "foo", "b": []}\', \'$.b\') AS result;\n\n/*--------+\n | result |\n +--------+\n | []     |\n +--------*/\n\n-- The following query produces and error because the final output can\'t be an\n-- array with NULLs.\nSELECT JSON_VALUE_ARRAY(\'["world", 1, null]\') AS result;\n',
     'Adapted (not in the official docs): added the missing closing `}` of the JSON object in the input string.\n\n```googlesql\n-- An error is thrown if you provide an invalid JSONPath.\nSELECT JSON_VALUE_ARRAY(\'["foo", "bar", "baz"]\', \'INVALID_JSONPath\') AS result;\n\n-- If the JSON-formatted string is invalid, then NULL is returned.\nSELECT JSON_VALUE_ARRAY(\'}}\', \'$\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If the JSON document is NULL, then NULL is returned.\nSELECT JSON_VALUE_ARRAY(NULL, \'$\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath doesn\'t match anything, then the output is NULL.\nSELECT JSON_VALUE_ARRAY(\'{"a": ["foo", "bar", "baz"]}\', \'$.b\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath matches an object that isn\'t an array, then the output is NULL.\nSELECT JSON_VALUE_ARRAY(\'{"a": "foo"}\', \'$\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath matches an array of non-scalar objects, then the output is NULL.\nSELECT JSON_VALUE_ARRAY(\'{"a": [{"b": "foo", "c": 1}, {"b": "bar", "c": 2}], "d": "baz"}\', \'$.a\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath matches an array of mixed scalar and non-scalar objects,\n-- then the output is NULL.\nSELECT JSON_VALUE_ARRAY(\'{"a": [10, {"b": 20}]}\', \'$.a\') AS result;\n\n/*--------+\n | result |\n +--------+\n | NULL   |\n +--------*/\n\n-- If a JSONPath matches an empty JSON array, then the output is an empty array instead of NULL.\nSELECT JSON_VALUE_ARRAY(\'{"a": "foo", "b": []}\', \'$.b\') AS result;\n\n/*--------+\n | result |\n +--------+\n | []     |\n +--------*/\n\n-- The following query produces and error because the final output can\'t be an\n-- array with NULLs.\nSELECT JSON_VALUE_ARRAY(\'["world", 1, null]\') AS result;\n',
     '- Corrected from the official docs: the input string `\'{"a": [10, {"b": 20}]\'` was missing the closing `}` of the outer object; it is changed to `\'{"a": [10, {"b": 20}]}\'`, a valid JSON object as in the neighboring examples.'),
    ('googlesql-functions/json_functions-1.md',
     '```googlesql\nSELECT JSON_ARRAY_APPEND(JSON \'{"a": null}\', \'$.a\', 10)\n\n/*------------+\n | json_data  |\n +------------+\n | {"a":[10]} |\n +------------*/\n',
     'Adapted (not in the official docs): added the missing `AS json_data` alias so the query matches the column shown.\n\n```googlesql\nSELECT JSON_ARRAY_APPEND(JSON \'{"a": null}\', \'$.a\', 10) AS json_data\n\n/*------------+\n | json_data  |\n +------------+\n | {"a":[10]} |\n +------------*/\n',
     '- Corrected from the official docs: the query had no alias although the result shows a column named `json_data`; `AS json_data` is added.'),
    ('googlesql-functions/json_functions-2.md',
     '```googlesql\nSELECT JSON_SET(JSON \'null\', \'$[0][3]\', "foo")\n\n/*--------------------------+\n | json_data                |\n +--------------------------+\n | [[null,null,null,"foo"]] |\n +--------------------------*/\n',
     'Adapted (not in the official docs): added the missing `AS json_data` alias so the query matches the column shown.\n\n```googlesql\nSELECT JSON_SET(JSON \'null\', \'$[0][3]\', "foo") AS json_data\n\n/*--------------------------+\n | json_data                |\n +--------------------------+\n | [[null,null,null,"foo"]] |\n +--------------------------*/\n',
     '- Corrected from the official docs: the query had no alias although the result shows a column named `json_data`; `AS json_data` is added.'),
    ('googlesql-functions/json_functions-2.md',
     '```googlesql\nSELECT JSON_SET(\n  JSON \'{"a": 1}\',\n  "$.a", 999,\n  create_if_missing => false) AS json_data\n\n/*--------------+\n | json_data    |\n +--------------+\n | \'{"a": 999}\' |\n +--------------*/\n',
     'Adapted (not in the official docs): changed `create_if_missing => false` to `true` to match the description.\n\n```googlesql\nSELECT JSON_SET(\n  JSON \'{"a": 1}\',\n  "$.a", 999,\n  create_if_missing => true) AS json_data\n\n/*--------------+\n | json_data    |\n +--------------+\n | \'{"a": 999}\' |\n +--------------*/\n',
     '- Corrected from the official docs: the example is described as the `create_if_missing` is `TRUE` case, but the code passed `false`; it is changed to `true`. The result shown, `{"a": 999}`, is the replaced value.'),
    ('googlesql-functions/json_functions-2.md',
     None,
     None,
     '- Caution: in the `TO_JSON` / `TO_JSON_STRING` encoding table, the `FLOAT64` row lists the SQL input `9007199254740993` with JSON output `9007199254740993`, but this value is an `INT64` literal that `FLOAT64` cannot hold exactly (the `TO_JSON` supertype example on the same page converts it to `9.007199254740992e+15`). The intended input is not stated, so the row is kept as published.'),
    ('googlesql-functions/dlp_functions.md',
     None,
     None,
     '- Caution: the first `DLP_DETERMINISTIC_ENCRYPT` example uses the KMS key name `.../cryptoKeys/test-KEK`, while the other examples on this page use `test-Kek`. Both examples show the same ciphertext. The page does not say which spelling is right, so it is kept as published.'),
    ('googlesql-functions/kll_functions.md',
     'extracts the minimum value (`0`), the maximum value',
     'extracts the minimum value (`1`), the maximum value',
     '- Corrected from the official docs: The text gives the minimum as `0`, but the example data is `GENERATE_ARRAY(1, 100)` and the result shows `1` as the lowest value, so the text is changed to `1`.'),
    ('googlesql-functions/net_functions.md',
     '"Example.Co.UK |',
     '"Example.Co.UK" |',
     '- Corrected from the official docs: One result cell has an unclosed quote (`"Example.Co.UK`). It is closed to match the identical result cells elsewhere on this page.'),
    ('googlesql-functions/net_functions.md',
     '`prefix_len` is negative or greater than',
     '`prefix_length` is negative or greater than',
     '- Corrected from the official docs: The error condition names `prefix_len`, but the `NET.IP_TRUNC` signature on this page names the parameter `prefix_length`, so the name is changed.'),
    ('googlesql-functions/objectref_functions.md',
     "```sql\nCREATE OR REPLACE TABLE `mydataset.movies` AS (\n  SELECT\n    f.title,\n    f.director\n    OBJ.MAKE_REF(p.uri, 'asia-south2.storage_connection') AS movie_poster\n  FROM mydataset.movie_posters p\n  join mydataset.films f\n  using(title)\n  where region = 'US'\n  and release_year = 2024\n);\n",
     "Adapted (not in the official docs): Added the missing comma after `f.director` in the SELECT list.\n\n```sql\nCREATE OR REPLACE TABLE `mydataset.movies` AS (\n  SELECT\n    f.title,\n    f.director,\n    OBJ.MAKE_REF(p.uri, 'asia-south2.storage_connection') AS movie_poster\n  FROM mydataset.movie_posters p\n  join mydataset.films f\n  using(title)\n  where region = 'US'\n  and release_year = 2024\n);\n",
     '- Corrected from the official docs: The SELECT list has no comma between `f.director` and `OBJ.MAKE_REF(...)`, which does not parse. A comma is added.'),
    ('googlesql-functions/objectref_functions.md',
     '  ```text\n  obj_ref json {\n    uri string,\n    [, authorizer string ]\n    [, version string]\n    [, details gcs_metadata_json ]\n  }\n  ',
     '  Adapted (not in the official docs): Removed the comma after `uri string` because each optional field already starts with a comma.\n\n  ```text\n  obj_ref json {\n    uri string\n    [, authorizer string ]\n    [, version string]\n    [, details gcs_metadata_json ]\n  }\n  ',
     '- Corrected from the official docs: The `obj_ref` schema writes `uri string,` followed by `[, authorizer string ]`, so the expanded text would contain a doubled comma. The comma after `uri string` is removed.'),
    ('googlesql-functions/search_functions.md',
     '```sql\nSELECT\n  -- TRUE: A whitespace is an implicit AND.\n  -- Both `foo` and `bar` are in `foo bar baz`.\n  SEARCH(R\'foo bar baz\', R\'foo bar\') AS a,\n\n  -- TRUE: Similar to previous case\n  -- `foo` and `bar` are in `foo bar baz`.\n  SEARCH(R\'foo bar baz\', R\'foo AND bar\') AS b,\n\n  -- TRUE: Only one of `foo` or `bar` should be in `foo`.\n  SEARCH(R\'foo\', R\'foo OR bar\') AS c,\n\n  -- TRUE: `foo` and one of `bar` or `baz` should be in `foo bar`.\n  SEARCH(R\'foo bar\', R\'"foo AND (bar OR baz)"\') AS d,\n\n  -- FALSE: Neither `bar` or `baz` are in `foo`.\n  SEARCH(R\'foo\', R\'foo AND (bar OR baz)\') AS c,\n\n/*-------+-------+-------+-------+-------+\n | a     | b     | c     | d     | e     |\n +-------+-------+-------+-------+-------+\n | true  | true  | true  | true  | false |\n +-------+-------+-------+-------+-------+/\n',
     'Adapted (not in the official docs): Renamed the last select item alias from `c` to `e`, removed the trailing comma, and closed the result comment with `*/`.\n\n```sql\nSELECT\n  -- TRUE: A whitespace is an implicit AND.\n  -- Both `foo` and `bar` are in `foo bar baz`.\n  SEARCH(R\'foo bar baz\', R\'foo bar\') AS a,\n\n  -- TRUE: Similar to previous case\n  -- `foo` and `bar` are in `foo bar baz`.\n  SEARCH(R\'foo bar baz\', R\'foo AND bar\') AS b,\n\n  -- TRUE: Only one of `foo` or `bar` should be in `foo`.\n  SEARCH(R\'foo\', R\'foo OR bar\') AS c,\n\n  -- TRUE: `foo` and one of `bar` or `baz` should be in `foo bar`.\n  SEARCH(R\'foo bar\', R\'"foo AND (bar OR baz)"\') AS d,\n\n  -- FALSE: Neither `bar` or `baz` are in `foo`.\n  SEARCH(R\'foo\', R\'foo AND (bar OR baz)\') AS e\n\n/*-------+-------+-------+-------+-------+\n | a     | b     | c     | d     | e     |\n +-------+-------+-------+-------+-------+\n | true  | true  | true  | true  | false |\n +-------+-------+-------+-------+-------*/\n',
     '- Corrected from the official docs: The last select item reuses the alias `c`, but the result table has columns `a` to `e`. The alias is changed to `e` and the trailing comma before the end of the query is removed. The result comment ends with `+/` instead of `*/`, which leaves the `/*` comment unterminated; it is closed with `*/`.'),
    ('googlesql-functions/search_functions.md',
     '```sql\nSELECT\n  -- TRUE: The phrase `foo bar` is in `foo bar baz`.\n  -- The tokens in `data_to_search` are `foo`, `bar`, and `baz`.\n  -- The searchable tokens in `query_string` are `foo` and `bar`\n  -- and because they appear in that exact order in `data_to_search`,\n  -- the function returns TRUE.\n  SEARCH(R\'foo bar baz\', R\'"foo bar"\') AS a,\n\n  -- TRUE: Case is ignored.\n  -- The tokens in `data_to_search` are `foo`, `bar`, and `baz`.\n  -- The searchable tokens in `query_string` are `foo` and `bar`\n  -- and because they appear in that exact order in `data_to_search`,\n  -- the function return TRUE.\n  SEARCH(R\'Foo bar baz\', R\'"foo Bar"\') AS b,\n\n  -- TRUE: Both `-` and `&` are delimiters used during tokenization.\n  -- The tokens in `data_to_search` are `foo`, `bar`, and `baz`.\n  -- The searchable tokens in `query_string` are `foo` and `bar`\n  -- and because they appear in that exact order in `data_to_search`,\n  -- the function returns TRUE.\n  SEARCH(R\'foo-bar baz\', R\'"foo&bar"\') AS c,\n\n  -- FALSE: Backticks in a phrase are treated as normal characters.\n  -- The tokens in `data_to_search` are `foo`, `bar`, and `baz`.\n  -- The searchable tokens in `query_string` are:\n  -- `foo\n  -- bar`\n  -- Because these searchable tokens don\'t appear in `data_to_search`,\n  -- the function returns FALSE.\n  SEARCH(R\'foo bar baz\', R\'"`foo bar`"\') AS d,\n\n  -- FALSE: `foo bar` isn\'t in `foo else bar`.\n  -- The tokens in `data_to_search` are `foo`, `else`, and `bar`.\n  -- The searchable tokens in `query_string` are `foo` and `bar`.\n  -- Even though they appear in `data_to_search`, but because they\n  -- don\'t appear in that exact order (`foo` before `bar`),\n  -- the function returns FALSE.\n  SEARCH(R\'foo else bar\', R\'"foo bar"\') AS e,\n\n  -- FALSE: `foo baz` isn\'t in `foo bar baz`.\n  -- The `search_query` produces two terms. The first term is `bar`, which\n  -- matches with the similar token in `data_to_search`. However, the second\n  -- term is the phrase "foo&baz" with two tokens, `foo` and `baz`. Because\n  -- `foo` and `baz` don\'t appear next to each other in `data_to_search`\n  -- (`bar` is in between), the function returns FALSE.\n  SEARCH(R\'foo-bar-baz\', R\'bar "foo&baz"\') AS f;\n\n/*-------+-------+-------+-------+-------+-------+\n | a     | b     | c     | d     | e     | f     |\n +-------+-------+-------+-------+-------+-------+\n | true  | true  | false | false | false | false |\n +-------+-------+-------+-------+-------+-------*/\n',
     'Adapted (not in the official docs): Changed result column `c` from false to true to match the comment for `c`.\n\n```sql\nSELECT\n  -- TRUE: The phrase `foo bar` is in `foo bar baz`.\n  -- The tokens in `data_to_search` are `foo`, `bar`, and `baz`.\n  -- The searchable tokens in `query_string` are `foo` and `bar`\n  -- and because they appear in that exact order in `data_to_search`,\n  -- the function returns TRUE.\n  SEARCH(R\'foo bar baz\', R\'"foo bar"\') AS a,\n\n  -- TRUE: Case is ignored.\n  -- The tokens in `data_to_search` are `foo`, `bar`, and `baz`.\n  -- The searchable tokens in `query_string` are `foo` and `bar`\n  -- and because they appear in that exact order in `data_to_search`,\n  -- the function return TRUE.\n  SEARCH(R\'Foo bar baz\', R\'"foo Bar"\') AS b,\n\n  -- TRUE: Both `-` and `&` are delimiters used during tokenization.\n  -- The tokens in `data_to_search` are `foo`, `bar`, and `baz`.\n  -- The searchable tokens in `query_string` are `foo` and `bar`\n  -- and because they appear in that exact order in `data_to_search`,\n  -- the function returns TRUE.\n  SEARCH(R\'foo-bar baz\', R\'"foo&bar"\') AS c,\n\n  -- FALSE: Backticks in a phrase are treated as normal characters.\n  -- The tokens in `data_to_search` are `foo`, `bar`, and `baz`.\n  -- The searchable tokens in `query_string` are:\n  -- `foo\n  -- bar`\n  -- Because these searchable tokens don\'t appear in `data_to_search`,\n  -- the function returns FALSE.\n  SEARCH(R\'foo bar baz\', R\'"`foo bar`"\') AS d,\n\n  -- FALSE: `foo bar` isn\'t in `foo else bar`.\n  -- The tokens in `data_to_search` are `foo`, `else`, and `bar`.\n  -- The searchable tokens in `query_string` are `foo` and `bar`.\n  -- Even though they appear in `data_to_search`, but because they\n  -- don\'t appear in that exact order (`foo` before `bar`),\n  -- the function returns FALSE.\n  SEARCH(R\'foo else bar\', R\'"foo bar"\') AS e,\n\n  -- FALSE: `foo baz` isn\'t in `foo bar baz`.\n  -- The `search_query` produces two terms. The first term is `bar`, which\n  -- matches with the similar token in `data_to_search`. However, the second\n  -- term is the phrase "foo&baz" with two tokens, `foo` and `baz`. Because\n  -- `foo` and `baz` don\'t appear next to each other in `data_to_search`\n  -- (`bar` is in between), the function returns FALSE.\n  SEARCH(R\'foo-bar-baz\', R\'bar "foo&baz"\') AS f;\n\n/*-------+-------+-------+-------+-------+-------+\n | a     | b     | c     | d     | e     | f     |\n +-------+-------+-------+-------+-------+-------+\n | true  | true  | true  | false | false | false |\n +-------+-------+-------+-------+-------+-------*/\n',
     '- Corrected from the official docs: The comment for `SEARCH(R\'foo-bar baz\', R\'"foo&bar"\') AS c` says the function returns TRUE because `-` and `&` are both delimiters, but the result row shows false. The result for `c` is changed to true.'),
    ('googlesql-functions/search_functions.md',
     '```sql\nSELECT\n  -- TRUE: exact match\n  SEARCH(\'foobar\', \'foobar\', analyzer=>\'NO_OP_ANALYZER\') AS a,\n\n  -- FALSE: Backticks aren\'t special characters for `NO_OP_ANALYZER`.\n  SEARCH(\'foobar\', \'\\`foobar\\`\', analyzer=>\'NO_OP_ANALYZER\') AS b,\n\n  -- FALSE: The capitalization doesn\'t match.\n  SEARCH(\'foobar\', \'Foobar\', analyzer=>\'NO_OP_ANALYZER\') AS c,\n\n  -- FALSE: There are no delimiters for `NO_OP_ANALYZER`.\n  SEARCH(\'foobar example\', \'foobar\', analyzer=>\'NO_OP_ANALYZER\') AS d,\n\n  -- TRUE: An exact match is found.\n  SEARCH(\'\', \'\', analyzer=>\'NO_OP_ANALYZER\') AS e,\n\n  -- FALSE: \'foo bar\' and "foo bar" aren\'t considered an exact match.\n  SEARCH( R\'foo bar baz\', R\'"foo bar"\', analyzer=>\'NO_OP_ANALYZER\') AS f,\n\n  -- TRUE: "foo bar" and "foo Bar" are considered an exact match because the\n  -- analysis is case-insensitive.\n  SEARCH( R\'"foo bar"\', R\'"foo Bar"\', analyzer=>\'NO_OP_ANALYZER\') AS g;\n\n  -- FALSE: With NO_OP_ANALYZER the query string is analyzed as "foo OR bar"\n  -- which is not an exact match with "foo".\n  SEARCH( R\'foo\', R\'foo OR bar\', analyzer=>\'NO_OP_ANALYZER\') AS h;\n\n/*-------+-------+-------+-------+-------+-------+-------+-------+\n | a     | b     | c     | d     | e     | f     | g     | h     |\n +-------+-------+-------+-------+-------+-------+-------+-------+\n | true  | false | false | false | true  | false | true  | false |\n +-------+-------+-------+-------+-------+-------+-------+-------*/\n',
     'Adapted (not in the official docs): Changed the comment and result for `g` to FALSE because `NO_OP_ANALYZER` applies no normalization, and replaced the `;` after `AS g` with a comma so that `h` is part of the same query.\n\n```sql\nSELECT\n  -- TRUE: exact match\n  SEARCH(\'foobar\', \'foobar\', analyzer=>\'NO_OP_ANALYZER\') AS a,\n\n  -- FALSE: Backticks aren\'t special characters for `NO_OP_ANALYZER`.\n  SEARCH(\'foobar\', \'\\`foobar\\`\', analyzer=>\'NO_OP_ANALYZER\') AS b,\n\n  -- FALSE: The capitalization doesn\'t match.\n  SEARCH(\'foobar\', \'Foobar\', analyzer=>\'NO_OP_ANALYZER\') AS c,\n\n  -- FALSE: There are no delimiters for `NO_OP_ANALYZER`.\n  SEARCH(\'foobar example\', \'foobar\', analyzer=>\'NO_OP_ANALYZER\') AS d,\n\n  -- TRUE: An exact match is found.\n  SEARCH(\'\', \'\', analyzer=>\'NO_OP_ANALYZER\') AS e,\n\n  -- FALSE: \'foo bar\' and "foo bar" aren\'t considered an exact match.\n  SEARCH( R\'foo bar baz\', R\'"foo bar"\', analyzer=>\'NO_OP_ANALYZER\') AS f,\n\n  -- FALSE: The capitalization doesn\'t match.\n  SEARCH( R\'"foo bar"\', R\'"foo Bar"\', analyzer=>\'NO_OP_ANALYZER\') AS g,\n\n  -- FALSE: With NO_OP_ANALYZER the query string is analyzed as "foo OR bar"\n  -- which is not an exact match with "foo".\n  SEARCH( R\'foo\', R\'foo OR bar\', analyzer=>\'NO_OP_ANALYZER\') AS h;\n\n/*-------+-------+-------+-------+-------+-------+-------+-------+\n | a     | b     | c     | d     | e     | f     | g     | h     |\n +-------+-------+-------+-------+-------+-------+-------+-------+\n | true  | false | false | false | true  | false | false | false |\n +-------+-------+-------+-------+-------+-------+-------+-------*/\n',
     '- Corrected from the official docs: The `g` example says `"foo bar"` and `"foo Bar"` match because the analysis is case-insensitive, but this page says `NO_OP_ANALYZER` extracts a single token without normalization and an earlier example marks a capitalization mismatch as FALSE. The comment and result for `g` are changed to FALSE. The `;` after `AS g` is also changed to a comma, because `AS h` follows and the result table has an `h` column.'),
    ('googlesql-functions/search_functions.md',
     '```sql\nWITH data AS ( SELECT \'Please use foobar@EXAMPLE.com as your email.\' AS email )\nSELECT\n  SEARCH(email, \'EXAMPLE\', analyzer=>\'PATTERN_ANALYZER\', analyzer_options=>\'{"patterns": ["[A-Z]*"]}\') AS a,\n  SEARCH(email, \'example\', analyzer=>\'PATTERN_ANALYZER\', analyzer_options=>\'{"patterns": ["[a-z]*"]}\') AS b,\n  SEARCH(email, \'example.com\', analyzer=>\'PATTERN_ANALYZER\', analyzer_options=>\'{"patterns": ["[a-z]*"]}\') AS c,\n  SEARCH(email, \'example.com\', analyzer=>\'PATTERN_ANALYZER\', analyzer_options=>\'{"patterns": ["[a-zA-Z.]*"]}\') AS d\nFROM data;\n\n/*-------+-------+-------+-------+-------+\n | a     | b     | c     | d     | e     |\n +-------+-------+-------+-------+-------+\n | true  | false | false | true  | false |\n +-------+-------+-------+-------+-------*/\n',
     'Adapted (not in the official docs): Removed the nonexistent column `e` from the result table.\n\n```sql\nWITH data AS ( SELECT \'Please use foobar@EXAMPLE.com as your email.\' AS email )\nSELECT\n  SEARCH(email, \'EXAMPLE\', analyzer=>\'PATTERN_ANALYZER\', analyzer_options=>\'{"patterns": ["[A-Z]*"]}\') AS a,\n  SEARCH(email, \'example\', analyzer=>\'PATTERN_ANALYZER\', analyzer_options=>\'{"patterns": ["[a-z]*"]}\') AS b,\n  SEARCH(email, \'example.com\', analyzer=>\'PATTERN_ANALYZER\', analyzer_options=>\'{"patterns": ["[a-z]*"]}\') AS c,\n  SEARCH(email, \'example.com\', analyzer=>\'PATTERN_ANALYZER\', analyzer_options=>\'{"patterns": ["[a-zA-Z.]*"]}\') AS d\nFROM data;\n\n/*-------+-------+-------+-------+\n | a     | b     | c     | d     |\n +-------+-------+-------+-------+\n | true  | false | false | true  |\n +-------+-------+-------+-------*/\n',
     '- Corrected from the official docs: The query selects four columns (`a` to `d`), but the result table has a fifth column `e`. The column is removed from the result table.'),
    ('googlesql-functions/search_functions.md',
     '```sql\nVECTOR_SEARCH(\n  { TABLE base_table | (base_table_query) },\n  column_to_search,\n  { TABLE query_table | (query_table_query) },\n  [, query_column_to_search => query_column_to_search_value]\n  [, top_k => top_k_value ]\n  [, distance_type => distance_type_value ]\n  [, options => options_value ]\n)\n',
     'Adapted (not in the official docs): Removed the comma before the optional argument, which already starts with a comma.\n\n```sql\nVECTOR_SEARCH(\n  { TABLE base_table | (base_table_query) },\n  column_to_search,\n  { TABLE query_table | (query_table_query) }\n  [, query_column_to_search => query_column_to_search_value]\n  [, top_k => top_k_value ]\n  [, distance_type => distance_type_value ]\n  [, options => options_value ]\n)\n',
     '- Corrected from the official docs: The batch `VECTOR_SEARCH` syntax has a comma after the query table argument and another at the start of the optional `[, query_column_to_search => ...]`, which gives a doubled comma. The first comma is removed.'),
    ('googlesql-functions/search_functions.md',
     '```sql\nVECTOR_SEARCH(\n  { TABLE base_table | (base_table_query) },\n  column_to_search,\n  query_value => single_query_value,\n  [, lexical_search_columns => lexical_search_columns_value]\n  [, lexical_search_query_value => single_lexical_search_query_value]\n  [, top_k => top_k_value ]\n  [, distance_type => distance_type_value ]\n  [, options => options_value ]\n)\n',
     'Adapted (not in the official docs): Removed the comma before the optional argument, which already starts with a comma.\n\n```sql\nVECTOR_SEARCH(\n  { TABLE base_table | (base_table_query) },\n  column_to_search,\n  query_value => single_query_value\n  [, lexical_search_columns => lexical_search_columns_value]\n  [, lexical_search_query_value => single_lexical_search_query_value]\n  [, top_k => top_k_value ]\n  [, distance_type => distance_type_value ]\n  [, options => options_value ]\n)\n',
     '- Corrected from the official docs: The single-search `VECTOR_SEARCH` syntax has a comma after `query_value => single_query_value` and another at the start of the optional `[, lexical_search_columns => ...]`, which gives a doubled comma. The first comma is removed.'),
    ('googlesql-functions/search_functions.md',
     None,
     None,
     '- Caution: The `SEARCH(R\'foo bar\', R\'"foo AND (bar OR baz)"\') AS d` example is commented as TRUE (`foo` and one of `bar` or `baz` are in `foo bar`), but the query text is wrapped in double quotes, which this page describes as a phrase search, so `AND` and `OR` would not act as operators. The official docs do not say which is intended; the example is kept as published.'),
    ('googlesql-functions/statistical_aggregate_functions.md',
     '| --1.3333333333333333 |',
     '| -1.3333333333333333  |',
     '- Corrected from the official docs: The result shows `--1.3333333333333333` with a doubled minus sign. The same four non-NULL pairs give `-1.3333333333333333` in the preceding window example on this page, so the sign is corrected.'),
    ('googlesql-functions/string_functions-1.md',
     "```sql\nSELECT CONTAINS_SUBSTR(('abc', ['def', 'ghi', 'jkl'], 'mno'), 'jk');\n\n/*--------+\n | result |\n +--------+\n | true   |\n +--------*/\n",
     "Adapted (not in the official docs): Added the missing `AS result` alias so that the column matches the result table header.\n\n```sql\nSELECT CONTAINS_SUBSTR(('abc', ['def', 'ghi', 'jkl'], 'mno'), 'jk') AS result;\n\n/*--------+\n | result |\n +--------+\n | true   |\n +--------*/\n",
     '- Corrected from the official docs: The result table has a column named `result`, but the select item has no alias. `AS result` is added, as in the neighboring examples.'),
    ('googlesql-functions/string_functions-1.md',
     '/*-------------------+-------------------------+------------------+\n | Breakfast         | Lunch                   | Dinner           |\n +-------------------+-------------------------+------------------+\n | Bluberry pancakes | Egg salad sandwich      | Potato dumplings |\n | Potato pancakes   | Toasted cheese sandwich | Beef stroganoff  |\n | Ham scramble      | Steak avocado salad     | Tomato pasta     |\n | Avocado toast     | Tomato soup             | Blueberry samon  |\n | Corned beef hash  | Lentil potato soup      | Glazed ham       |\n +-------------------+-------------------------+------------------*/',
     '/*--------------------+-------------------------+------------------+\n | Breakfast          | Lunch                   | Dinner           |\n +--------------------+-------------------------+------------------+\n | Blueberry pancakes | Egg salad sandwich      | Potato dumplings |\n | Potato pancakes    | Toasted cheese sandwich | Beef stroganoff  |\n | Ham scramble       | Steak avocado salad     | Tomato pasta     |\n | Avocado toast      | Tomato soup             | Blueberry salmon |\n | Corned beef hash   | Lentil potato soup      | Glazed ham       |\n +--------------------+-------------------------+------------------*/',
     '- Corrected from the official docs: The result tables for the `Recipes` queries spell `Bluberry pancakes` and `Blueberry samon`, but the `WITH Recipes` setup on the same page defines `Blueberry pancakes` and `Blueberry salmon`. The result values are changed to match the setup, and the table borders are re-padded.'),
    ('googlesql-functions/string_functions-1.md',
     '/*-------------------+-------------------------+------------------+\n | Breakfast         | Lunch                   | Dinner           |\n +-------------------+-------------------------+------------------+\n | Potato pancakes   | Toasted cheese sandwich | Beef stroganoff  |\n | Avocado toast     | Tomato soup             | Blueberry samon  |\n +-------------------+-------------------------+------------------*/',
     '/*-------------------+-------------------------+------------------+\n | Breakfast         | Lunch                   | Dinner           |\n +-------------------+-------------------------+------------------+\n | Potato pancakes   | Toasted cheese sandwich | Beef stroganoff  |\n | Avocado toast     | Tomato soup             | Blueberry salmon |\n +-------------------+-------------------------+------------------*/',
     None),
    ('googlesql-functions/string_functions-1.md',
     '/*-------------------+-------------------------+------------------+\n | Breakfast         | Lunch                   | Dinner           |\n +-------------------+-------------------------+------------------+\n | Bluberry pancakes | Egg salad sandwich      | Potato dumplings |\n | Corned beef hash  | Lentil potato soup      | Glazed ham       |\n +-------------------+-------------------------+------------------*/',
     '/*--------------------+-------------------------+------------------+\n | Breakfast          | Lunch                   | Dinner           |\n +--------------------+-------------------------+------------------+\n | Blueberry pancakes | Egg salad sandwich      | Potato dumplings |\n | Corned beef hash   | Lentil potato soup      | Glazed ham       |\n +--------------------+-------------------------+------------------*/',
     None),
    ('googlesql-functions/string_functions-2.md',
     '```sql\nREGEXP_INSTR(source_value, regexp [, position[, occurrence, [occurrence_position]]])\n',
     'Adapted (not in the official docs): Moved the comma inside the brackets of the optional `occurrence_position`.\n\n```sql\nREGEXP_INSTR(source_value, regexp [, position[, occurrence[, occurrence_position]]])\n',
     '- Corrected from the official docs: The syntax writes `occurrence, [occurrence_position]`, which leaves a trailing comma when `occurrence_position` is omitted. The comma is moved inside the brackets, matching the examples on this page that pass `occurrence, occurrence_position` as plain arguments.'),
    ('googlesql-functions/string_functions-2.md',
     "```sql\nSELECT b'apple', TRIM(b'apple', b'na\\xab') AS example\n\n-- Note that the result of TRIM is of type BYTES, displayed as a base64-encoded string.\n/*----------------------+------------------+\n | item                 | example          |\n +----------------------+------------------+\n | YXBwbGU=             | cHBsZQ==         |\n +----------------------+------------------*/\n",
     "Adapted (not in the official docs): Added the missing `AS item` alias to the first select item.\n\n```sql\nSELECT b'apple' AS item, TRIM(b'apple', b'na\\xab') AS example\n\n-- Note that the result of TRIM is of type BYTES, displayed as a base64-encoded string.\n/*----------------------+------------------+\n | item                 | example          |\n +----------------------+------------------+\n | YXBwbGU=             | cHBsZQ==         |\n +----------------------+------------------*/\n",
     '- Corrected from the official docs: The first select item has no alias, but the text and the result table header call that column `item`. `AS item` is added.'),
    ('googlesql-functions/time_functions.md',
     '```sql\n1. TIME(hour, minute, second)\n2. TIME(timestamp, [time_zone])\n3. TIME(datetime)\n',
     'Adapted (not in the official docs): Moved the comma inside the brackets of the optional `time_zone`.\n\n```sql\n1. TIME(hour, minute, second)\n2. TIME(timestamp[, time_zone])\n3. TIME(datetime)\n',
     '- Corrected from the official docs: The second `TIME` signature writes the comma outside the brackets, so omitting `time_zone` leaves a trailing comma. The comma is moved inside the brackets, as in `CURRENT_TIME([time_zone])`.'),
    ('googlesql-functions/text-analysis-functions.md',
     'up to three terms that appear at\nleast once in a set',
     'up to three terms that appear in at\nleast two of a set',
     '- Corrected from the official docs: The text says terms that appear at least once, but the call is `TF_IDF(f, 3, 2)` and the previous example on this page explains that `2` is `frequency_threshold`, which counts the documents a term appears in. The text is changed to "in at least two of a set" of tokenized documents.'),
    ('googlesql-functions/text-analysis-functions.md',
     '`ARRAY<STRUCT<term STRING, tf_idf DOUBLE>>`',
     '`ARRAY<STRUCT<term STRING, tf_idf FLOAT64>>`',
     '- Corrected from the official docs: The return type uses `DOUBLE`, which is not a GoogleSQL type. It is changed to `FLOAT64`, the name used for floating-point values elsewhere in these references.'),
    ('googlesql-functions/text-analysis-functions.md',
     None,
     None,
     '- Caution: The `TF_IDF` return type is `ARRAY<STRUCT<term STRING, tf_idf FLOAT64>>`, but the example results print the fields as `index` and `value`. The official docs do not explain the difference (it may be a JSON rendering); the results are kept as published.'),
    ('googlesql-functions/time-series-functions.md',
     "```sql\nWITH some_dates AS (\n  SELECT DATE '2000-12-20' AS my_date UNION ALL\n  SELECT DATE '2000-12-21' UNION ALL\n  SELECT DATE '2000-12-22' UNION ALL\n  SELECT DATE '2000-12-23' UNION ALL\n  SELECT DATE '2000-12-24' UNION ALL\n  SELECT DATE '2000-12-25'\n)\nSELECT DATE_BUCKET(\n  my_date,\n  INTERVAL 7 DAY,\n  DATE '2000-12-24') AS bucket_lower_bound\nFROM some_dates;\n\n/*--------------------+\n | bucket_lower_bound |\n +--------------------+\n | 2000-12-17         |\n | 2000-12-17         |\n | 2000-12-17         |\n | 2000-12-17         |\n | 2000-12-24         |\n | 2000-12-24         |\n +--------------------*/\n\n-- Some date buckets that originate from 2000-12-24:\n-- + Bucket: ...\n-- + Bucket: [2000-12-10, 2000-12-17)\n-- + Bucket: [2000-12-17, 2000-12-24)\n-- + Origin: [2000-12-24]\n-- + Bucket: [2000-12-24, 2000-12-31)\n-- + Bucket: [2000-12-31, 2000-01-07)\n-- + Bucket: ...\n",
     "Adapted (not in the official docs): Changed the end of the last bucket from 2000-01-07 to 2001-01-07.\n\n```sql\nWITH some_dates AS (\n  SELECT DATE '2000-12-20' AS my_date UNION ALL\n  SELECT DATE '2000-12-21' UNION ALL\n  SELECT DATE '2000-12-22' UNION ALL\n  SELECT DATE '2000-12-23' UNION ALL\n  SELECT DATE '2000-12-24' UNION ALL\n  SELECT DATE '2000-12-25'\n)\nSELECT DATE_BUCKET(\n  my_date,\n  INTERVAL 7 DAY,\n  DATE '2000-12-24') AS bucket_lower_bound\nFROM some_dates;\n\n/*--------------------+\n | bucket_lower_bound |\n +--------------------+\n | 2000-12-17         |\n | 2000-12-17         |\n | 2000-12-17         |\n | 2000-12-17         |\n | 2000-12-24         |\n | 2000-12-24         |\n +--------------------*/\n\n-- Some date buckets that originate from 2000-12-24:\n-- + Bucket: ...\n-- + Bucket: [2000-12-10, 2000-12-17)\n-- + Bucket: [2000-12-17, 2000-12-24)\n-- + Origin: [2000-12-24]\n-- + Bucket: [2000-12-24, 2000-12-31)\n-- + Bucket: [2000-12-31, 2001-01-07)\n-- + Bucket: ...\n",
     '- Corrected from the official docs: The bucket comment `[2000-12-31, 2000-01-07)` ends before it starts. With a seven-day bucket width it is changed to `[2000-12-31, 2001-01-07)`.'),
    ('googlesql-functions/time-series-functions.md',
     "```sql\nWITH some_datetimes AS (\n  SELECT DATETIME '2000-12-20 00:00:00' AS my_datetime UNION ALL\n  SELECT DATETIME '2000-12-21 00:00:00' UNION ALL\n  SELECT DATETIME '2000-12-22 00:00:00' UNION ALL\n  SELECT DATETIME '2000-12-23 00:00:00' UNION ALL\n  SELECT DATETIME '2000-12-24 00:00:00' UNION ALL\n  SELECT DATETIME '2000-12-25 00:00:00'\n)\nSELECT DATETIME_BUCKET(\n  my_datetime,\n  INTERVAL 7 DAY,\n  DATETIME '2000-12-22 12:00:00') AS bucket_lower_bound\nFROM some_datetimes;\n\n/*--------------------+\n | bucket_lower_bound |\n +--------------------+\n | 2000-12-15T12:00:00 |\n | 2000-12-15T12:00:00 |\n | 2000-12-15T12:00:00 |\n | 2000-12-22T12:00:00 |\n | 2000-12-22T12:00:00 |\n | 2000-12-22T12:00:00 |\n +--------------------*/\n\n-- Some datetime buckets that originate from 2000-12-22 12:00:00:\n-- + Bucket: ...\n-- + Bucket: [2000-12-08 12:00:00, 2000-12-15 12:00:00)\n-- + Bucket: [2000-12-15 12:00:00, 2000-12-22 12:00:00)\n-- + Origin: [2000-12-22 12:00:00]\n-- + Bucket: [2000-12-22 12:00:00, 2000-12-29 12:00:00)\n-- + Bucket: [2000-12-29 12:00:00, 2000-01-05 12:00:00)\n-- + Bucket: ...\n",
     "Adapted (not in the official docs): Changed the end of the last bucket from 2000-01-05 to 2001-01-05.\n\n```sql\nWITH some_datetimes AS (\n  SELECT DATETIME '2000-12-20 00:00:00' AS my_datetime UNION ALL\n  SELECT DATETIME '2000-12-21 00:00:00' UNION ALL\n  SELECT DATETIME '2000-12-22 00:00:00' UNION ALL\n  SELECT DATETIME '2000-12-23 00:00:00' UNION ALL\n  SELECT DATETIME '2000-12-24 00:00:00' UNION ALL\n  SELECT DATETIME '2000-12-25 00:00:00'\n)\nSELECT DATETIME_BUCKET(\n  my_datetime,\n  INTERVAL 7 DAY,\n  DATETIME '2000-12-22 12:00:00') AS bucket_lower_bound\nFROM some_datetimes;\n\n/*--------------------+\n | bucket_lower_bound |\n +--------------------+\n | 2000-12-15T12:00:00 |\n | 2000-12-15T12:00:00 |\n | 2000-12-15T12:00:00 |\n | 2000-12-22T12:00:00 |\n | 2000-12-22T12:00:00 |\n | 2000-12-22T12:00:00 |\n +--------------------*/\n\n-- Some datetime buckets that originate from 2000-12-22 12:00:00:\n-- + Bucket: ...\n-- + Bucket: [2000-12-08 12:00:00, 2000-12-15 12:00:00)\n-- + Bucket: [2000-12-15 12:00:00, 2000-12-22 12:00:00)\n-- + Origin: [2000-12-22 12:00:00]\n-- + Bucket: [2000-12-22 12:00:00, 2000-12-29 12:00:00)\n-- + Bucket: [2000-12-29 12:00:00, 2001-01-05 12:00:00)\n-- + Bucket: ...\n",
     '- Corrected from the official docs: The bucket comment `[2000-12-29 12:00:00, 2000-01-05 12:00:00)` ends before it starts. With a seven-day bucket width it is changed to end at `2001-01-05 12:00:00`.'),
    ('googlesql-functions/time-series-functions.md',
     "```sql\nWITH some_timestamps AS (\n  SELECT TIMESTAMP '2000-12-20 00:00:00.00' AS my_timestamp UNION ALL\n  SELECT TIMESTAMP '2000-12-21 00:00:00.00' UNION ALL\n  SELECT TIMESTAMP '2000-12-22 00:00:00.00' UNION ALL\n  SELECT TIMESTAMP '2000-12-23 00:00:00.00' UNION ALL\n  SELECT TIMESTAMP '2000-12-24 00:00:00.00' UNION ALL\n  SELECT TIMESTAMP '2000-12-25 00:00:00.00'\n)\nSELECT TIMESTAMP_BUCKET(\n  my_timestamp,\n  INTERVAL 7 DAY,\n  TIMESTAMP '2000-12-22 12:00:00.00') AS bucket_lower_bound\nFROM some_timestamps;\n\n-- Display of results may differ, depending upon the environment and\n-- time zone where this query was executed.\n /*------------------------+\n | bucket_lower_bound      |\n +-------------------------+\n | 2000-12-15 12:00:00 UTC |\n | 2000-12-15 12:00:00 UTC |\n | 2000-12-15 12:00:00 UTC |\n | 2000-12-22 12:00:00 UTC |\n | 2000-12-22 12:00:00 UTC |\n | 2000-12-22 12:00:00 UTC |\n +-------------------------*/\n\n-- Some timestamp buckets that originate from 2000-12-22 12:00:00:\n-- + Bucket: ...\n-- + Bucket: [2000-12-08 12:00:00.00 UTC, 2000-12-15 12:00:00.00 UTC)\n-- + Bucket: [2000-12-15 12:00:00.00 UTC, 2000-12-22 12:00:00.00 UTC)\n-- + Origin: [2000-12-22 12:00:00.00 UTC]\n-- + Bucket: [2000-12-22 12:00:00.00 UTC, 2000-12-29 12:00:00.00 UTC)\n-- + Bucket: [2000-12-29 12:00:00.00 UTC, 2000-01-05 12:00:00.00 UTC)\n-- + Bucket: ...\n",
     "Adapted (not in the official docs): Changed the end of the last bucket from 2000-01-05 to 2001-01-05.\n\n```sql\nWITH some_timestamps AS (\n  SELECT TIMESTAMP '2000-12-20 00:00:00.00' AS my_timestamp UNION ALL\n  SELECT TIMESTAMP '2000-12-21 00:00:00.00' UNION ALL\n  SELECT TIMESTAMP '2000-12-22 00:00:00.00' UNION ALL\n  SELECT TIMESTAMP '2000-12-23 00:00:00.00' UNION ALL\n  SELECT TIMESTAMP '2000-12-24 00:00:00.00' UNION ALL\n  SELECT TIMESTAMP '2000-12-25 00:00:00.00'\n)\nSELECT TIMESTAMP_BUCKET(\n  my_timestamp,\n  INTERVAL 7 DAY,\n  TIMESTAMP '2000-12-22 12:00:00.00') AS bucket_lower_bound\nFROM some_timestamps;\n\n-- Display of results may differ, depending upon the environment and\n-- time zone where this query was executed.\n /*------------------------+\n | bucket_lower_bound      |\n +-------------------------+\n | 2000-12-15 12:00:00 UTC |\n | 2000-12-15 12:00:00 UTC |\n | 2000-12-15 12:00:00 UTC |\n | 2000-12-22 12:00:00 UTC |\n | 2000-12-22 12:00:00 UTC |\n | 2000-12-22 12:00:00 UTC |\n +-------------------------*/\n\n-- Some timestamp buckets that originate from 2000-12-22 12:00:00:\n-- + Bucket: ...\n-- + Bucket: [2000-12-08 12:00:00.00 UTC, 2000-12-15 12:00:00.00 UTC)\n-- + Bucket: [2000-12-15 12:00:00.00 UTC, 2000-12-22 12:00:00.00 UTC)\n-- + Origin: [2000-12-22 12:00:00.00 UTC]\n-- + Bucket: [2000-12-22 12:00:00.00 UTC, 2000-12-29 12:00:00.00 UTC)\n-- + Bucket: [2000-12-29 12:00:00.00 UTC, 2001-01-05 12:00:00.00 UTC)\n-- + Bucket: ...\n",
     '- Corrected from the official docs: The bucket comment `[2000-12-29 12:00:00.00 UTC, 2000-01-05 12:00:00.00 UTC)` ends before it starts. With a seven-day bucket width it is changed to end at `2001-01-05 12:00:00.00 UTC`.'),
    ('googlesql-functions/time-series-functions.md',
     "```sql\nWITH some_datetimes AS (\n  SELECT DATETIME '1949-12-30 13:00:00' AS my_datetime UNION ALL\n  SELECT DATETIME '1949-12-31 00:00:00' UNION ALL\n  SELECT DATETIME '1949-12-31 13:00:00' UNION ALL\n  SELECT DATETIME '1950-01-01 00:00:00' UNION ALL\n  SELECT DATETIME '1950-01-01 13:00:00' UNION ALL\n  SELECT DATETIME '1950-01-02 00:00:00'\n)\nSELECT DATETIME_BUCKET(my_datetime, INTERVAL 12 HOUR) AS bucket_lower_bound\nFROM some_datetimes;\n\n/*---------------------+\n | bucket_lower_bound  |\n +---------------------+\n | 1949-12-30T12:00:00 |\n | 1949-12-31T00:00:00 |\n | 1949-12-31T12:00:00 |\n | 1950-01-01T00:00:00 |\n | 1950-01-01T12:00:00 |\n | 1950-01-02T00:00:00 |\n +---------------------*/\n\n-- Some datetime buckets that originate from 1950-01-01 00:00:00:\n-- + Bucket: ...\n-- + Bucket: [1949-12-30 00:00:00, 1949-12-30 12:00:00)\n-- + Bucket: [1949-12-30 12:00:00, 1950-01-01 00:00:00)\n-- + Origin: [1950-01-01 00:00:00]\n-- + Bucket: [1950-01-01 00:00:00, 1950-01-01 12:00:00)\n-- + Bucket: [1950-01-01 12:00:00, 1950-02-00 00:00:00)\n-- + Bucket: ...\n",
     "Adapted (not in the official docs): Changed two bucket bounds so that each bucket is 12 hours wide: the end `1950-01-01 00:00:00` to `1949-12-31 00:00:00`, and the invalid `1950-02-00` to `1950-01-02`.\n\n```sql\nWITH some_datetimes AS (\n  SELECT DATETIME '1949-12-30 13:00:00' AS my_datetime UNION ALL\n  SELECT DATETIME '1949-12-31 00:00:00' UNION ALL\n  SELECT DATETIME '1949-12-31 13:00:00' UNION ALL\n  SELECT DATETIME '1950-01-01 00:00:00' UNION ALL\n  SELECT DATETIME '1950-01-01 13:00:00' UNION ALL\n  SELECT DATETIME '1950-01-02 00:00:00'\n)\nSELECT DATETIME_BUCKET(my_datetime, INTERVAL 12 HOUR) AS bucket_lower_bound\nFROM some_datetimes;\n\n/*---------------------+\n | bucket_lower_bound  |\n +---------------------+\n | 1949-12-30T12:00:00 |\n | 1949-12-31T00:00:00 |\n | 1949-12-31T12:00:00 |\n | 1950-01-01T00:00:00 |\n | 1950-01-01T12:00:00 |\n | 1950-01-02T00:00:00 |\n +---------------------*/\n\n-- Some datetime buckets that originate from 1950-01-01 00:00:00:\n-- + Bucket: ...\n-- + Bucket: [1949-12-30 00:00:00, 1949-12-30 12:00:00)\n-- + Bucket: [1949-12-30 12:00:00, 1949-12-31 00:00:00)\n-- + Origin: [1950-01-01 00:00:00]\n-- + Bucket: [1950-01-01 00:00:00, 1950-01-01 12:00:00)\n-- + Bucket: [1950-01-01 12:00:00, 1950-01-02 00:00:00)\n-- + Bucket: ...\n",
     '- Corrected from the official docs: The text says each bucket is 12 hours wide, but the bucket `[1949-12-30 12:00:00, 1950-01-01 00:00:00)` spans 36 hours and `1950-02-00` is not a valid date. The bounds are changed to `1949-12-31 00:00:00` and `1950-01-02 00:00:00`.'),
    ('googlesql-functions/time-series-functions.md',
     "```sql\nWITH some_timestamps AS (\n  SELECT TIMESTAMP '1949-12-30 13:00:00.00' AS my_timestamp UNION ALL\n  SELECT TIMESTAMP '1949-12-31 00:00:00.00' UNION ALL\n  SELECT TIMESTAMP '1949-12-31 13:00:00.00' UNION ALL\n  SELECT TIMESTAMP '1950-01-01 00:00:00.00' UNION ALL\n  SELECT TIMESTAMP '1950-01-01 13:00:00.00' UNION ALL\n  SELECT TIMESTAMP '1950-01-02 00:00:00.00'\n)\nSELECT TIMESTAMP_BUCKET(my_timestamp, INTERVAL 12 HOUR) AS bucket_lower_bound\nFROM some_timestamps;\n\n-- Display of results may differ, depending upon the environment and\n-- time zone where this query was executed.\n /*------------------------+\n | bucket_lower_bound      |\n +-------------------------+\n | 1949-12-30 12:00:00 UTC |\n | 1949-12-31 00:00:00 UTC |\n | 1949-12-31 12:00:00 UTC |\n | 1950-01-01 00:00:00 UTC |\n | 1950-01-01 12:00:00 UTC |\n | 1950-01-02 00:00:00 UTC |\n +-------------------------*/\n\n-- Some timestamp buckets that originate from 1950-01-01 00:00:00:\n-- + Bucket: ...\n-- + Bucket: [1949-12-30 00:00:00.00 UTC, 1949-12-30 12:00:00.00 UTC)\n-- + Bucket: [1949-12-30 12:00:00.00 UTC, 1950-01-01 00:00:00.00 UTC)\n-- + Origin: [1950-01-01 00:00:00.00 UTC]\n-- + Bucket: [1950-01-01 00:00:00.00 UTC, 1950-01-01 12:00:00.00 UTC)\n-- + Bucket: [1950-01-01 12:00:00.00 UTC, 1950-02-00 00:00:00.00 UTC)\n-- + Bucket: ...\n",
     "Adapted (not in the official docs): Changed two bucket bounds so that each bucket is 12 hours wide: the end `1950-01-01 00:00:00.00 UTC` to `1949-12-31 00:00:00.00 UTC`, and the invalid `1950-02-00` to `1950-01-02`.\n\n```sql\nWITH some_timestamps AS (\n  SELECT TIMESTAMP '1949-12-30 13:00:00.00' AS my_timestamp UNION ALL\n  SELECT TIMESTAMP '1949-12-31 00:00:00.00' UNION ALL\n  SELECT TIMESTAMP '1949-12-31 13:00:00.00' UNION ALL\n  SELECT TIMESTAMP '1950-01-01 00:00:00.00' UNION ALL\n  SELECT TIMESTAMP '1950-01-01 13:00:00.00' UNION ALL\n  SELECT TIMESTAMP '1950-01-02 00:00:00.00'\n)\nSELECT TIMESTAMP_BUCKET(my_timestamp, INTERVAL 12 HOUR) AS bucket_lower_bound\nFROM some_timestamps;\n\n-- Display of results may differ, depending upon the environment and\n-- time zone where this query was executed.\n /*------------------------+\n | bucket_lower_bound      |\n +-------------------------+\n | 1949-12-30 12:00:00 UTC |\n | 1949-12-31 00:00:00 UTC |\n | 1949-12-31 12:00:00 UTC |\n | 1950-01-01 00:00:00 UTC |\n | 1950-01-01 12:00:00 UTC |\n | 1950-01-02 00:00:00 UTC |\n +-------------------------*/\n\n-- Some timestamp buckets that originate from 1950-01-01 00:00:00:\n-- + Bucket: ...\n-- + Bucket: [1949-12-30 00:00:00.00 UTC, 1949-12-30 12:00:00.00 UTC)\n-- + Bucket: [1949-12-30 12:00:00.00 UTC, 1949-12-31 00:00:00.00 UTC)\n-- + Origin: [1950-01-01 00:00:00.00 UTC]\n-- + Bucket: [1950-01-01 00:00:00.00 UTC, 1950-01-01 12:00:00.00 UTC)\n-- + Bucket: [1950-01-01 12:00:00.00 UTC, 1950-01-02 00:00:00.00 UTC)\n-- + Bucket: ...\n",
     '- Corrected from the official docs: The text says each bucket is 12 hours wide, but the bucket `[1949-12-30 12:00:00.00 UTC, 1950-01-01 00:00:00.00 UTC)` spans 36 hours and `1950-02-00` is not a valid date. The bounds are changed to `1949-12-31 00:00:00.00 UTC` and `1950-01-02 00:00:00.00 UTC`.'),
    ('googlesql-functions/time-series-functions.md',
     'the origin has been changed to `2000-12-24 12:00:00`,\nand all buckets expand in both directions from this point. The size of each\nbucket is seven days. The lower bound',
     'the origin has been changed to `2000-12-22 12:00:00`,\nand all buckets expand in both directions from this point. The size of each\nbucket is seven days. The lower bound',
     "- Corrected from the official docs: The text says the origin is `2000-12-24 12:00:00`, but the example code passes `DATETIME '2000-12-22 12:00:00'` and its comments say the buckets originate from `2000-12-22 12:00:00`. The text is changed to match."),
    ('googlesql-functions/time-series-functions.md',
     'the origin has been changed to `2000-12-24 12:00:00`,\nand all buckets expand in both directions from this point. The size of each\nbucket is seven days. The default time zone',
     'the origin has been changed to `2000-12-22 12:00:00`,\nand all buckets expand in both directions from this point. The size of each\nbucket is seven days. The default time zone',
     "- Corrected from the official docs: The text says the origin is `2000-12-24 12:00:00`, but the example code passes `TIMESTAMP '2000-12-22 12:00:00.00'` and its comments say the buckets originate from `2000-12-22 12:00:00`. The text is changed to match."),
    ('googlesql-functions/time-series-functions.md',
     '```sql\nGAP_FILL (\n  TABLE time_series_table,\n  time_series_column,\n  bucket_width,\n  [, partitioning_columns => value ]\n  [, value_columns => value ]\n  [, origin => value ]\n  [, ignore_null_values => { TRUE | FALSE } ]\n)\n',
     'Adapted (not in the official docs): Removed the comma after `bucket_width`, because the optional argument already starts with a comma.\n\n```sql\nGAP_FILL (\n  TABLE time_series_table,\n  time_series_column,\n  bucket_width\n  [, partitioning_columns => value ]\n  [, value_columns => value ]\n  [, origin => value ]\n  [, ignore_null_values => { TRUE | FALSE } ]\n)\n',
     '- Corrected from the official docs: The `GAP_FILL` syntax has a comma after `bucket_width` and another at the start of the optional `[, partitioning_columns => ...]`, which gives a doubled comma. The first comma is removed.'),
    ('googlesql-functions/time-series-functions.md',
     '```sql\nGAP_FILL (\n  (time_series_subquery),\n  time_series_column,\n  bucket_width,\n  [, partitioning_columns => values ]\n  [, value_columns => value ]\n  [, origin => value ]\n  [, ignore_null_values => { TRUE | FALSE } ]\n)\n',
     'Adapted (not in the official docs): Removed the comma after `bucket_width`, because the optional argument already starts with a comma.\n\n```sql\nGAP_FILL (\n  (time_series_subquery),\n  time_series_column,\n  bucket_width\n  [, partitioning_columns => values ]\n  [, value_columns => value ]\n  [, origin => value ]\n  [, ignore_null_values => { TRUE | FALSE } ]\n)\n',
     '- Corrected from the official docs: The `GAP_FILL` subquery syntax has a comma after `bucket_width` and another at the start of the optional `[, partitioning_columns => ...]`, which gives a doubled comma. The first comma is removed.'),
    ('googlesql-functions/time-series-functions.md',
     None,
     None,
     "- Conflicting official statements: The `GAP_FILL` syntax blocks name the second argument `time_series_column` (positional), but every `GAP_FILL` example passes it as `ts_column => 'time'`. The official docs do not say which spelling is accepted; both are kept as published."),
    ('googlesql-functions/time-series-functions.md',
     None,
     None,
     '- Caution: In the `GAP_FILL` example with `linear` and `ignore_null_values => FALSE`, the result shows `NULL` for the `09:38` row although the input row for that bucket has the value 80 (`09:38:01`). The description only says the output is `NULL` when an endpoint is `NULL`; the official docs do not explain this row, and the result is kept as published.'),
    ('googlesql-functions/mathematical_functions.md',
     '| [`LOG10`](#log10) | Computes the natural logarithm of `X` to base 10. |',
     '| [`LOG10`](#log10) | Computes the logarithm of `X` to base 10. |',
     '- Corrected from the official docs: The function list calls `LOG10` the "natural logarithm of `X` to base 10", which contradicts itself and the `LOG10` description ("computes logarithm to base 10"). The word "natural" is removed.'),
    ('googlesql-functions/string_functions-1.md',
     '| [`CODE_POINTS_TO_STRING`](#code_points_to_string) | Converts an array of extended ASCII code points to a `STRING` value. |',
     '| [`CODE_POINTS_TO_STRING`](#code_points_to_string) | Converts an array of Unicode code points to a `STRING` value. |',
     '- Corrected from the official docs: The function list says `CODE_POINTS_TO_STRING` takes extended ASCII code points, but its description on this page says it takes Unicode code points and the example uses values such as 1024. The summary is changed to "Unicode".'),
    ('googlesql-functions/window-function-calls.md',
     "```sql\nWITH Produce AS\n (SELECT 'kale' as item, 23 as purchases, 'vegetable' as category\n  UNION ALL SELECT 'banana', 2, 'fruit'\n  UNION ALL SELECT 'cabbage', 9, 'vegetable'\n  UNION ALL SELECT 'apple', 8, 'fruit'\n  UNION ALL SELECT 'leek', 2, 'vegetable'\n  UNION ALL SELECT 'lettuce', 10, 'vegetable')\nSELECT * FROM Produce\n\n/*-------------------------------------+\n | item      | category   | purchases  |\n +-------------------------------------+\n | kale      | vegetable  | 23         |\n | banana    | fruit      | 2          |\n | cabbage   | vegetable  | 9          |\n | apple     | fruit      | 8          |\n | leek      | vegetable  | 2          |\n | lettuce   | vegetable  | 10         |\n +-------------------------------------*/\n",
     "Adapted (not in the official docs): Reordered the result columns to `item`, `purchases`, `category`, the order that `SELECT *` returns for the CTE.\n\n```sql\nWITH Produce AS\n (SELECT 'kale' as item, 23 as purchases, 'vegetable' as category\n  UNION ALL SELECT 'banana', 2, 'fruit'\n  UNION ALL SELECT 'cabbage', 9, 'vegetable'\n  UNION ALL SELECT 'apple', 8, 'fruit'\n  UNION ALL SELECT 'leek', 2, 'vegetable'\n  UNION ALL SELECT 'lettuce', 10, 'vegetable')\nSELECT * FROM Produce\n\n/*-------------------------------------+\n | item      | purchases  | category   |\n +-------------------------------------+\n | kale      | 23         | vegetable  |\n | banana    | 2          | fruit      |\n | cabbage   | 9          | vegetable  |\n | apple     | 8          | fruit      |\n | leek      | 2          | vegetable  |\n | lettuce   | 10         | vegetable  |\n +-------------------------------------*/\n",
     '- Corrected from the official docs: The `Produce` result table lists the columns as `item`, `category`, `purchases`, but `SELECT *` over the CTE returns `item`, `purchases`, `category` (the order of the CTE select list), and the later examples print that order. The columns of the result table are reordered.'),
    ('googlesql-functions/window-function-calls.md',
     "```sql\nWITH Farm AS\n (SELECT 'cat' as animal, 23 as population, 'mammal' as category\n  UNION ALL SELECT 'duck', 3, 'bird'\n  UNION ALL SELECT 'dog', 2, 'mammal'\n  UNION ALL SELECT 'goose', 1, 'bird'\n  UNION ALL SELECT 'ox', 2, 'mammal'\n  UNION ALL SELECT 'goat', 2, 'mammal')\nSELECT * FROM Farm\n\n/*-------------------------------------+\n | animal    | category   | population |\n +-------------------------------------+\n | cat       | mammal     | 23         |\n | duck      | bird       | 3          |\n | dog       | mammal     | 2          |\n | goose     | bird       | 1          |\n | ox        | mammal     | 2          |\n | goat      | mammal     | 2          |\n +-------------------------------------*/\n",
     "Adapted (not in the official docs): Reordered the result columns to `animal`, `population`, `category`, the order that `SELECT *` returns for the CTE.\n\n```sql\nWITH Farm AS\n (SELECT 'cat' as animal, 23 as population, 'mammal' as category\n  UNION ALL SELECT 'duck', 3, 'bird'\n  UNION ALL SELECT 'dog', 2, 'mammal'\n  UNION ALL SELECT 'goose', 1, 'bird'\n  UNION ALL SELECT 'ox', 2, 'mammal'\n  UNION ALL SELECT 'goat', 2, 'mammal')\nSELECT * FROM Farm\n\n/*-------------------------------------+\n | animal    | population | category   |\n +-------------------------------------+\n | cat       | 23         | mammal     |\n | duck      | 3          | bird       |\n | dog       | 2          | mammal     |\n | goose     | 1          | bird       |\n | ox        | 2          | mammal     |\n | goat      | 2          | mammal     |\n +-------------------------------------*/\n",
     '- Corrected from the official docs: The `Farm` result table lists the columns as `animal`, `category`, `population`, but `SELECT *` over the CTE returns `animal`, `population`, `category` (the order of the CTE select list). The columns of the result table are reordered.'),
    ('googlesql-functions/range-functions.md',
     'upper bound in `range_value` is `UNBOUNDED`.\n\nReturns `NULL` if `range_to_check` is `NULL`.\n\n**Return type**\n\n`T` in `range_value`',
     'upper bound in `range_to_check` is `UNBOUNDED`.\n\nReturns `NULL` if `range_to_check` is `NULL`.\n\n**Return type**\n\n`T` in `range_to_check`',
     '- Corrected from the official docs: The `RANGE_END` details use `range_value`, a name that is not defined; the argument is `range_to_check`. Both occurrences are changed.'),
    ('googlesql-functions/range-functions.md',
     'lower bound of `range_value` is `UNBOUNDED`.\n\nReturns `NULL` if `range_to_check` is `NULL`.\n\n**Return type**\n\n`T` in `range_value`',
     'lower bound of `range_to_check` is `UNBOUNDED`.\n\nReturns `NULL` if `range_to_check` is `NULL`.\n\n**Return type**\n\n`T` in `range_to_check`',
     '- Corrected from the official docs: The `RANGE_START` details use `range_value`, a name that is not defined; the argument is `range_to_check`. Both occurrences are changed.'),
    ('googlesql-functions/range-functions.md',
     ' |  [2020-01-05, 2020-01-06), |\n | ]                          |',
     ' |  [2020-01-05, 2020-01-06)  |\n | ]                          |',
     '- Corrected from the official docs: The first `GENERATE_RANGE_ARRAY` result prints a trailing comma after its last subrange, unlike the other array results on this page. The comma is removed.'),
    ('googlesql-functions/timestamp_functions.md',
     None,
     None,
     '- Caution: In the `EXTRACT(WEEK(MONDAY) ...)` example for `2017-11-06`, the result shows `week_monday` as 44. By the `WEEK(<WEEKDAY>)` rule above (weeks begin on `WEEKDAY`, earlier days are in week 0), 2017-01-02 is the first Monday of the year and 2017-11-06 is exactly 44 weeks later, which would be week 45. The official docs do not explain this value, and it is kept as published.'),
    ('googlesql-syntax/export-statements.md',
     'columns `cbtFeld2`,',
     'columns `cbtField2`,',
     '- Corrected from the official docs: the official text names the column `cbtFeld2`; changed to `cbtField2`, the `qualifierString` used for `field2` in the example below it on the same page.'),
    ('googlesql-syntax/export-statements.md',
     '```sql\nEXPORT DATA OPTIONS (\nuri="https://bigtable.googleapis.com/projects/my-project/instances/my-instance/tables/my-table",\nformat="CLOUD_BIGTABLE",\nbigtable_options="""{\n   "columnFamilies" : [\n      {\n        "familyId": "column_family",\n        "columns": [\n           {"qualifierString": "cbtField2", "fieldName": "field2"},\n           {"qualifierString": "cbtField3", "fieldName": "field3"},\n           {"qualifierString": "cbtField4", "fieldName": "field4"},\n        ]\n      }\n   ]\n}"""\n) AS\nSELECT\nCAST(field1 as STRING) as rowkey,\nSTRUCT(field2, field3, field4) as column_family\nFROM `bigquery_table`\n',
     'Adapted (not in the official docs): removed the trailing comma after the last array element so the `bigtable_options` JSON is valid.\n\n```sql\nEXPORT DATA OPTIONS (\nuri="https://bigtable.googleapis.com/projects/my-project/instances/my-instance/tables/my-table",\nformat="CLOUD_BIGTABLE",\nbigtable_options="""{\n   "columnFamilies" : [\n      {\n        "familyId": "column_family",\n        "columns": [\n           {"qualifierString": "cbtField2", "fieldName": "field2"},\n           {"qualifierString": "cbtField3", "fieldName": "field3"},\n           {"qualifierString": "cbtField4", "fieldName": "field4"}\n        ]\n      }\n   ]\n}"""\n) AS\nSELECT\nCAST(field1 as STRING) as rowkey,\nSTRUCT(field2, field3, field4) as column_family\nFROM `bigquery_table`\n',
     '- Corrected from the official docs: the `bigtable_options` JSON array ends with a trailing comma before `]`, which is not valid JSON; the comma after the `cbtField4` element was removed.'),
    ('googlesql-syntax/format-elements.md',
     "Input: DATE '2020-12-31' Output: 4 |",
     "Input: DATE '2020-12-31' Output: 5 |",
     "- Corrected from the official docs: the `D` example shows `Output: 4` for `DATE '2020-12-31'`; changed to `5`. The `DAY` example on the same page shows that date is a Thursday, and `D` counts Sunday as 1."),
    ('googlesql-syntax/format-elements.md',
     "Sets the year part to the matched number. | Input for MM-DD-YYYY: '03-12-2018' Output as DATE: 2018-12-03",
     "Sets the year part to the matched number. | Input for MM-DD-YYYY: '03-12-2018' Output as DATE: 2018-03-12",
     "- Corrected from the official docs: the `YYYY` and `MM` examples show `'03-12-2018'` parsed with `MM-DD-YYYY` as `2018-12-03`; changed to `2018-03-12` (month 03, day 12) in both rows."),
    ('googlesql-syntax/format-elements.md',
     "Sets the month part to the matched number. | Input for MM-DD-YYYY: '03-12-2018' Output as DATE: 2018-12-03",
     "Sets the month part to the matched number. | Input for MM-DD-YYYY: '03-12-2018' Output as DATE: 2018-03-12",
     None),
    ('googlesql-syntax/format-elements.md',
     "Input for Y,YYY-MM-DD: '2,018-12-03' Output as DATE: 2008-12-03",
     "Input for Y,YYY-MM-DD: '2,018-12-03' Output as DATE: 2018-12-03",
     "- Corrected from the official docs: the `Y,YYY` example shows `'2,018-12-03'` parsed as `2008-12-03`; changed to `2018-12-03`, since the row says the year part is set to the matched number (2,018)."),
    ('googlesql-syntax/format-elements.md',
     "Input for RR-MM-DD: '50-12-03' Output as DATE: 2050-12-03 (executed in the year 2021)",
     "Input for RR-MM-DD: '50-12-03' Output as DATE: 1950-12-03 (executed in the year 2021)",
     "- Corrected from the official docs: the `RR` example shows `'50-12-03'` run in 2021 giving `2050-12-03`; changed to `1950-12-03`. The rule in the same cell says that for an input of 50-99 and a current year ending in 00-49, the first 2 digits are 1 less than the current year's."),
    ('googlesql-syntax/format-elements.md',
     "Input for HH24:MI:SS.FF3: 'FF3: 01:05:07.16'",
     "Input for HH24:MI:SS.FF3: '01:05:07.16'",
     '- Corrected from the official docs: the `FFn` example input contains the stray text `FF3: ` inside the quoted value; removed, matching the FF1 and FF2 inputs in the same cell.'),
    ('googlesql-syntax/format-elements.md',
     "```sql\nSELECT CAST('2020.06.03 00:00:53+00' AS TIMESTAMP FORMAT 'YYYY.MM.DD HH:MI:SSTZH') AS string_to_date_time\n\n/*-----------------------------+\n | as_timestamp                |\n +-----------------------------+\n | 2020-06-03 00:00:53.110 UTC |\n +-----------------------------*/\n",
     "Adapted (not in the official docs): changed the result column header from `as_timestamp` to `string_to_date_time` to match the alias in the query.\n\n```sql\nSELECT CAST('2020.06.03 00:00:53+00' AS TIMESTAMP FORMAT 'YYYY.MM.DD HH:MI:SSTZH') AS string_to_date_time\n\n/*-----------------------------+\n | string_to_date_time         |\n +-----------------------------+\n | 2020-06-03 00:00:53.110 UTC |\n +-----------------------------*/\n",
     '- Corrected from the official docs: the result header `as_timestamp` does not match the query alias `string_to_date_time`; the header was changed to the alias.'),
    ('googlesql-syntax/format-elements.md',
     "Input: `20` Format: `'9.99EEEE'` Output: `' 2.0E+01'`",
     "Input: `20` Format: `'9.99EEEE'` Output: `' 2.00E+01'`",
     "- Corrected from the official docs: the `EEEE` example shows `' 2.0E+01'` for format `'9.99EEEE'`; changed to `' 2.00E+01'` so the output has the two decimal digits of the format, consistent with the three-digit `'9.999EEEE'` examples on the same page."),
    ('googlesql-syntax/format-elements.md',
     '```sql\nSELECT CAST(-123456 AS STRING FORMAT \'9.999EEEE\') as a;"\n\n/*------------+\n | a          |\n +------------+\n | -1.235E+05 |\n +------------*/\n',
     "Adapted (not in the official docs): removed the stray double quote after the statement terminator.\n\n```sql\nSELECT CAST(-123456 AS STRING FORMAT '9.999EEEE') as a;\n\n/*------------+\n | a          |\n +------------+\n | -1.235E+05 |\n +------------*/\n",
     '- Corrected from the official docs: the example statement ends with a stray `"` after the semicolon; removed.'),
    ('googlesql-syntax/lexical.md',
     'RANGE<DATE> \'[2014-01-01,\' /*comment*/ "2015-01-01)"',
     'RANGE<DATE> \'[2014-01-01, \' /*comment*/ "2015-01-01)"',
     '- Corrected from the official docs: the range literal example is shown as `\'[2014-01-01,\' /*comment*/ "2015-01-01)"` with the equivalent `\'[2014-01-01 2015-01-01)\'`, which has no comma. Changed to `\'[2014-01-01, \' ...` (space after the comma, which the page requires in range literals) and `\'[2014-01-01, 2015-01-01)\'`.'),
    ('googlesql-syntax/lexical.md',
     "RANGE<DATE> '[2014-01-01 2015-01-01)'",
     "RANGE<DATE> '[2014-01-01, 2015-01-01)'",
     None),
    ('googlesql-syntax/lexical.md',
     '[Construct an interval with a datetime part range](data-types.md#construct-an-interval-with-a-single-datetime-part)',
     '[Construct an interval with a datetime part range](data-types.md#construct-an-interval-with-a-datetime-part-range)',
     '- Corrected from the official docs: the link text "Construct an interval with a datetime part range" pointed to the anchor of the single datetime part section (`#single_datetime_part_interval` in the official HTML); changed to `#construct-an-interval-with-a-datetime-part-range`, the anchor already used earlier on this page.'),
    ('googlesql-syntax/data-definition-language-1.md',
     '```java\nimport com.google.cloud.bigquery.BigQuery;\nimport com.google.cloud.bigquery.BigQueryException;\nimport com.google.cloud.bigquery.BigQueryOptions;\nimport com.google.cloud.bigquery.Job;\nimport com.google.cloud.bigquery.JobInfo;\nimport com.google.cloud.bigquery.QueryJobConfiguration;\n\n// Sample to create a view using DDL\npublic class DDLCreateView {\n\n  public static void runDDLCreateView() {\n    // TODO(developer): Replace these variables before running the sample.\n    String projectId = "MY_PROJECT_ID";\n    String datasetId = "MY_DATASET_ID";\n    String tableId = "MY_VIEW_ID";\n    String ddl =\n        "CREATE VIEW "\n            + "`"\n            + projectId\n            + "."\n            + datasetId\n            + "."\n            + tableId\n            + "`"\n            + " OPTIONS("\n            + " expiration_timestamp=TIMESTAMP_ADD("\n            + " CURRENT_TIMESTAMP(), INTERVAL 48 HOUR),"\n            + " friendly_name=\\"new_view\\","\n            + " description=\\"a view that expires in 2 days\\","\n            + " labels=[(\\"org_unit\\", \\"development\\")]"\n            + " )"\n            + " AS SELECT name, state, year, number"\n            + " FROM `bigquery-public-data.usa_names.usa_1910_current`"\n            + " WHERE state LIKE \'W%\'`";\n    ddlCreateView(ddl);\n  }\n\n  public static void ddlCreateView(String ddl) {\n    try {\n      // Initialize client that will be used to send requests. This client only needs to be created\n      // once, and can be reused for multiple requests.\n      BigQuery bigquery = BigQueryOptions.getDefaultInstance().getService();\n\n      QueryJobConfiguration config = QueryJobConfiguration.newBuilder(ddl).build();\n\n      // create a view using query and it will wait to complete job.\n      Job job = bigquery.create(JobInfo.of(config));\n      job = job.waitFor();\n      if (job.isDone()) {\n        System.out.println("View created successfully");\n      } else {\n        System.out.println("View was not created");\n      }\n    } catch (BigQueryException | InterruptedException e) {\n      System.out.println("View was not created. \\n" + e.toString());\n    }\n  }\n}\n',
     'Adapted (not in the official docs): removed the stray backtick before the closing quote of the SQL string, and checked the job error after `waitFor()` instead of `isDone()`, so that a failed job is not reported as success.\n\n```java\nimport com.google.cloud.bigquery.BigQuery;\nimport com.google.cloud.bigquery.BigQueryException;\nimport com.google.cloud.bigquery.BigQueryOptions;\nimport com.google.cloud.bigquery.Job;\nimport com.google.cloud.bigquery.JobInfo;\nimport com.google.cloud.bigquery.QueryJobConfiguration;\n\n// Sample to create a view using DDL\npublic class DDLCreateView {\n\n  public static void runDDLCreateView() {\n    // TODO(developer): Replace these variables before running the sample.\n    String projectId = "MY_PROJECT_ID";\n    String datasetId = "MY_DATASET_ID";\n    String tableId = "MY_VIEW_ID";\n    String ddl =\n        "CREATE VIEW "\n            + "`"\n            + projectId\n            + "."\n            + datasetId\n            + "."\n            + tableId\n            + "`"\n            + " OPTIONS("\n            + " expiration_timestamp=TIMESTAMP_ADD("\n            + " CURRENT_TIMESTAMP(), INTERVAL 48 HOUR),"\n            + " friendly_name=\\"new_view\\","\n            + " description=\\"a view that expires in 2 days\\","\n            + " labels=[(\\"org_unit\\", \\"development\\")]"\n            + " )"\n            + " AS SELECT name, state, year, number"\n            + " FROM `bigquery-public-data.usa_names.usa_1910_current`"\n            + " WHERE state LIKE \'W%\'";\n    ddlCreateView(ddl);\n  }\n\n  public static void ddlCreateView(String ddl) {\n    try {\n      // Initialize client that will be used to send requests. This client only needs to be created\n      // once, and can be reused for multiple requests.\n      BigQuery bigquery = BigQueryOptions.getDefaultInstance().getService();\n\n      QueryJobConfiguration config = QueryJobConfiguration.newBuilder(ddl).build();\n\n      // create a view using query and it will wait to complete job.\n      Job job = bigquery.create(JobInfo.of(config));\n      job = job.waitFor();\n      if (job == null) {\n        System.out.println("View was not created. Job no longer exists");\n      } else if (job.getStatus().getError() != null) {\n        System.out.println("View was not created. \\n" + job.getStatus().getError().toString());\n      } else {\n        System.out.println("View created successfully");\n      }\n    } catch (BigQueryException | InterruptedException e) {\n      System.out.println("View was not created. \\n" + e.toString());\n    }\n  }\n}\n',
     "- Corrected from the official docs: the Java example's SQL string ends with `'W%'` followed by a stray backtick; removed, matching the Python and Node.js versions of the same query. The sample also reported \"View created successfully\" whenever `job.isDone()` was true after `waitFor()`, but a finished job can have failed. The `Job.waitFor` Javadoc of the BigQuery Java client (googleapis/java-bigquery commit a1327bbb, `Job.java`) checks `completedJob == null` (the job no longer exists) and then `completedJob.getStatus().getError() != null` (the job failed), and `JobStatus.getError()` is documented as present when the job completed and was unsuccessful; the sample now follows that pattern."),
    ('googlesql-syntax/data-definition-language-1.md',
     "```googlesql\nCREATE TABLE mydataset.newtable (\n  a STRING,\n  b STRING,\n  c STRUCT <\n    x FLOAT64\n    y ARRAY <STRING>\n  >\n)\nDEFAULT COLLATE 'und:ci';\n",
     "Adapted (not in the official docs): added the comma between the struct fields `x` and `y`.\n\n```googlesql\nCREATE TABLE mydataset.newtable (\n  a STRING,\n  b STRING,\n  c STRUCT <\n    x FLOAT64,\n    y ARRAY <STRING>\n  >\n)\nDEFAULT COLLATE 'und:ci';\n",
     '- Corrected from the official docs: the two `STRUCT` examples under `DEFAULT COLLATE` / `COLLATE` list the fields `x FLOAT64` and `y ARRAY <STRING>` without a comma between them; a comma was added in both, since `field_list` in the syntax is comma-separated.'),
    ('googlesql-syntax/data-definition-language-1.md',
     "```googlesql\nCREATE TABLE mydataset.newtable (\n  a STRING,\n  b STRING COLLATE 'und:ci',\n  c STRUCT <\n    x FLOAT64\n    y ARRAY <STRING COLLATE 'und:ci'>\n  >\n);\n",
     "Adapted (not in the official docs): added the comma between the struct fields `x` and `y`.\n\n```googlesql\nCREATE TABLE mydataset.newtable (\n  a STRING,\n  b STRING COLLATE 'und:ci',\n  c STRUCT <\n    x FLOAT64,\n    y ARRAY <STRING COLLATE 'und:ci'>\n  >\n);\n",
     None),
    ('googlesql-syntax/data-definition-language-1.md',
     'The table schema contains 2 columns:\n\n- **date:**',
     'The table schema contains 3 columns:\n\n- **date:**',
     '- Corrected from the official docs: the text says the table schema contains 2 columns but lists three (`date`, `station_name`, `prcp`); changed to 3.'),
    ('googlesql-syntax/data-definition-language-1.md',
     'specified by `timestamp_expression`',
     'specified by `time_expression`',
     '- Corrected from the official docs: the `FOR SYSTEM_TIME AS OF` argument is called `timestamp_expression`, but the syntax block on the same page names it `time_expression`; changed to match the syntax.'),
    ('googlesql-syntax/data-definition-language-1.md',
     '```googlesql\nCREATE SNAPSHOT TABLE IF NOT EXISTS `myproject.mydataset.mytablesnapshot`\nCLONE `myproject.mydataset.mytable`\nOPTIONS(\n  expiration_timestamp=TIMESTAMP_ADD(CURRENT_TIMESTAMP(), INTERVAL 48 HOUR),\n  friendly_name="my_table_snapshot",\n  description="A table snapshot that expires in 2 days"\n  labels=[("org_unit", "development")]\n)\n',
     'Adapted (not in the official docs): added the missing comma between the `description` and `labels` options.\n\n```googlesql\nCREATE SNAPSHOT TABLE IF NOT EXISTS `myproject.mydataset.mytablesnapshot`\nCLONE `myproject.mydataset.mytable`\nOPTIONS(\n  expiration_timestamp=TIMESTAMP_ADD(CURRENT_TIMESTAMP(), INTERVAL 48 HOUR),\n  friendly_name="my_table_snapshot",\n  description="A table snapshot that expires in 2 days",\n  labels=[("org_unit", "development")]\n)\n',
     '- Corrected from the official docs: the `CREATE SNAPSHOT TABLE` example has no comma between `description=...` and `labels=...`; added, since options are comma-separated.'),
    ('googlesql-syntax/data-definition-language-1.md',
     '[`CREATE TABLE COPY`](#create-snapshot-table-statement)',
     '[`CREATE TABLE COPY`](#create-table-copy-statement)',
     '- Corrected from the official docs: the link for `CREATE TABLE COPY` pointed to `#create-snapshot-table-statement`; changed to `#create-table-copy-statement`, the anchor of the `CREATE TABLE COPY` statement section on this page.'),
    ('googlesql-syntax/data-definition-language-1.md',
     '"join_condition": \'JOIN_ANY\', "join_allowed_columns": [\'col1\', \'col2\']}}\'',
     '"join_condition": "JOIN_ANY", "join_allowed_columns": ["col1", "col2"]}}\'',
     '- Corrected from the official docs: the `join_restriction_policy` example puts single-quoted strings inside the single-quoted JSON literal, which ends the literal early and is not valid JSON; the inner strings were changed to double quotes, as in the other policy examples.'),
    ('googlesql-syntax/data-definition-language-2.md',
     '`myproject.mydataset.new_mv` ``.\n\nThe materialized view is defined using the following GoogleSQL query:\n\n`` SELECT column_1, column_2, column_3 FROM `myproject.mydataset.mytable` ``',
     '`myproject.mydataset.new_mv` ``.\n\nThe materialized view is defined using the following GoogleSQL query:\n\n`` SELECT column_1, SUM(column_2) AS sum_2, AVG(column_3) AS avg_3 FROM `myproject.mydataset.mytable` GROUP BY column_1 ``',
     '- Corrected from the official docs: the sentence after the `new_mv` example says the view is defined by `SELECT column_1, column_2, column_3 FROM ...`, but the example above it uses `SUM(column_2)` and `AVG(column_3)` with `GROUP BY column_1`; the stated query was changed to match the example.'),
    ('googlesql-syntax/data-definition-language-2.md',
     '```googlesql\nCREATE [ OR REPLACE ] [ TEMPORARY | TEMP ] FUNCTION [ IF NOT EXISTS ]\n    [[project_name.]dataset_name.]function_name\n    ([named_parameter[, ...]])\n     ([named_parameter[, ...]])\n  [RETURNS data_type]\n  AS (sql_expression)\n  [OPTIONS (function_option_list)]\n\nnamed_parameter:\n  param_name param_type\n',
     'Adapted (not in the official docs): removed the duplicated parameter list line.\n\n```googlesql\nCREATE [ OR REPLACE ] [ TEMPORARY | TEMP ] FUNCTION [ IF NOT EXISTS ]\n    [[project_name.]dataset_name.]function_name\n    ([named_parameter[, ...]])\n  [RETURNS data_type]\n  AS (sql_expression)\n  [OPTIONS (function_option_list)]\n\nnamed_parameter:\n  param_name param_type\n',
     '- Corrected from the official docs: the SQL UDF syntax block lists `([named_parameter[, ...]])` twice; the duplicate line was removed, as the other SQL UDF syntax blocks show it once.'),
    ('googlesql-syntax/data-definition-language-2.md',
     '- `IF NOT EXISTS`: If any dataset exists with the same name, the `CREATE`\n  statement has no effect. Cannot appear with `OR REPLACE`.',
     '- `IF NOT EXISTS`: If any function exists with the same name, the `CREATE`\n  statement has no effect. Cannot appear with `OR REPLACE`.',
     '- Corrected from the official docs: `IF NOT EXISTS` in the function statements says "If any dataset exists with the same name"; changed to "function" in the three function statements (SQL UDF, SQL UDAF, JavaScript UDAF). `OR REPLACE` in the same lists says "any function", and the table function statement says "any table function".'),
    ('googlesql-syntax/data-definition-language-2.md',
     "- `IF NOT EXISTS`: If any dataset exists with the same name, the `CREATE` statement has no effect. `IF NOT EXISTS` can't appear with `OR REPLACE`.\n- `TEMP` or `TEMPORARY`: The function is temporary; that is, it exists for the lifetime of a single query, script, session, or procedure. A temporary function can't have the same name as a built-in function. If the names match, an error is produced. If `TEMP` or `TEMPORARY` is not included, a persistent function is created. You can reuse persistent functions across multiple queries.\n- `function_path`: The path where the function must be created and the name of the function.\n  - `project_name`: For persistent functions, the name of the project where you are creating the function. Defaults to the project that runs the DDL query. Don't include the project name for temporary functions.\n  - `dataset_name`: For persistent functions, the name of the dataset where you are creating the function. Defaults to `defaultDataset` in the request. Don't include the dataset name for temporary functions.\n  - `function_name`: The name of the function. Function names must contain only letters, numbers, and underscores, and be at most 256 characters long.\n- `function_parameter`: A parameter for the function.\n  - `parameter_name`: The name of the function parameter.\n  - `parameter_data_type`: The GoogleSQL [data type](data-types.md) for the function parameter.\n  - `NOT AGGREGATE`: The function parameter is not an aggregate. A non-aggregate function parameter can appear anywhere in the function definition.",
     "- `IF NOT EXISTS`: If any function exists with the same name, the `CREATE` statement has no effect. `IF NOT EXISTS` can't appear with `OR REPLACE`.\n- `TEMP` or `TEMPORARY`: The function is temporary; that is, it exists for the lifetime of a single query, script, session, or procedure. A temporary function can't have the same name as a built-in function. If the names match, an error is produced. If `TEMP` or `TEMPORARY` is not included, a persistent function is created. You can reuse persistent functions across multiple queries.\n- `function_path`: The path where the function must be created and the name of the function.\n  - `project_name`: For persistent functions, the name of the project where you are creating the function. Defaults to the project that runs the DDL query. Don't include the project name for temporary functions.\n  - `dataset_name`: For persistent functions, the name of the dataset where you are creating the function. Defaults to `defaultDataset` in the request. Don't include the dataset name for temporary functions.\n  - `function_name`: The name of the function. Function names must contain only letters, numbers, and underscores, and be at most 256 characters long.\n- `function_parameter`: A parameter for the function.\n  - `parameter_name`: The name of the function parameter.\n  - `parameter_data_type`: The GoogleSQL [data type](data-types.md) for the function parameter.\n  - `NOT AGGREGATE`: The function parameter is not an aggregate. A non-aggregate function parameter can appear anywhere in the function definition.",
     None),
    ('googlesql-syntax/data-definition-language-2.md',
     "- `IF NOT EXISTS`: If any dataset exists with the same name, the `CREATE` statement has no effect. `IF NOT EXISTS` can't appear with `OR REPLACE`.\n- `TEMP` or `TEMPORARY`: The function is temporary; that is, it exists for the lifetime of a single query, script, session, or procedure. A temporary function can't have the same name as a built-in function. If the names match, an error is produced. If `TEMP` or `TEMPORARY` is not included, a persistent function is created. You can reuse persistent functions across multiple queries.\n- `function_path`: The path where the function must be created and the name of the function.\n  - `project_name`: For persistent functions, the name of the project where you are creating the function. Defaults to the project that runs the DDL query. Don't include the project name for temporary functions.\n  - `dataset_name`: For persistent functions, the name of the dataset where you are creating the function. Defaults to `defaultDataset` in the request. Don't include the dataset name for temporary functions.\n  - `function_name`: The name of the function. Function names must contain only letters, numbers, and underscores, and be at most 256 characters long.\n- `function_parameter`: A parameter for the function.\n  - `parameter_name`: The name of the function parameter.\n  - `parameter_data_type`: The GoogleSQL [data type](data-types.md) for the function parameter.\n  - `NOT AGGREGATE`: The function parameter is not an aggregate. Only one non-aggregate function parameter is allowed per JavaScript UDAF, and it must be the last parameter in the list.",
     "- `IF NOT EXISTS`: If any function exists with the same name, the `CREATE` statement has no effect. `IF NOT EXISTS` can't appear with `OR REPLACE`.\n- `TEMP` or `TEMPORARY`: The function is temporary; that is, it exists for the lifetime of a single query, script, session, or procedure. A temporary function can't have the same name as a built-in function. If the names match, an error is produced. If `TEMP` or `TEMPORARY` is not included, a persistent function is created. You can reuse persistent functions across multiple queries.\n- `function_path`: The path where the function must be created and the name of the function.\n  - `project_name`: For persistent functions, the name of the project where you are creating the function. Defaults to the project that runs the DDL query. Don't include the project name for temporary functions.\n  - `dataset_name`: For persistent functions, the name of the dataset where you are creating the function. Defaults to `defaultDataset` in the request. Don't include the dataset name for temporary functions.\n  - `function_name`: The name of the function. Function names must contain only letters, numbers, and underscores, and be at most 256 characters long.\n- `function_parameter`: A parameter for the function.\n  - `parameter_name`: The name of the function parameter.\n  - `parameter_data_type`: The GoogleSQL [data type](data-types.md) for the function parameter.\n  - `NOT AGGREGATE`: The function parameter is not an aggregate. Only one non-aggregate function parameter is allowed per JavaScript UDAF, and it must be the last parameter in the list.",
     None),
    ('googlesql-syntax/data-definition-language-2.md',
     '| `container_cpu` | `DOUBLE` |',
     '| `container_cpu` | `FLOAT64` |',
     '- Corrected from the official docs: the `container_cpu` option type is `DOUBLE`, which is not a GoogleSQL data type; changed to `FLOAT64` (see data-types.md).'),
    ('googlesql-syntax/data-definition-language-2.md',
     '```sql\nCREATE FUNCTION mydataset.multiplyInputs(x FLOAT64, y FLOAT64)\nRETURNS FLOAT64\nLANGUAGE python\nOPTIONS(entry_point=\'multiply\', runtime_version=\'python-3.11\' packages=[\'pandas==2.2\'])\nAS r"""\nimport pandas as pd\n\ndef multiply(df: pd.DataFrame):\n  return df[\'x\'] * df[\'y\']\n\n""";\n',
     'Adapted (not in the official docs): added the missing comma between the `runtime_version` and `packages` options.\n\n```sql\nCREATE FUNCTION mydataset.multiplyInputs(x FLOAT64, y FLOAT64)\nRETURNS FLOAT64\nLANGUAGE python\nOPTIONS(entry_point=\'multiply\', runtime_version=\'python-3.11\', packages=[\'pandas==2.2\'])\nAS r"""\nimport pandas as pd\n\ndef multiply(df: pd.DataFrame):\n  return df[\'x\'] * df[\'y\']\n\n""";\n',
     "- Corrected from the official docs: the Python UDF example has no comma between `runtime_version='python-3.11'` and `packages=[...]`; added, since options are comma-separated."),
    ('googlesql-syntax/data-definition-language-2.md',
     '```googlesql\nCREATE\n  [ OR REPLACE ]\n  [ { TEMPORARY | TEMP } ]\n  AGGREGATE FUNCTION\n  [ IF NOT EXISTS ]\n  function_path ( [ function_parameter[, ...] ] )\n  [ RETURNS data_type ]\n  AS ( sql_function_body )\n  [ OPTIONS ( function_option_list ) ]\n\nfunction_path:\n  [[project_name.]dataset_name.]function_name\n\nfunction_parameter:\n  parameter_name\n  data_type\n  [ NOT AGGREGATE ]\n',
     'Adapted (not in the official docs): renamed `data_type` / `sql_function_body` in the SQL UDAF syntax to the argument names defined below it.\n\n```googlesql\nCREATE\n  [ OR REPLACE ]\n  [ { TEMPORARY | TEMP } ]\n  AGGREGATE FUNCTION\n  [ IF NOT EXISTS ]\n  function_path ( [ function_parameter[, ...] ] )\n  [ RETURNS return_data_type ]\n  AS ( function_body )\n  [ OPTIONS ( function_option_list ) ]\n\nfunction_path:\n  [[project_name.]dataset_name.]function_name\n\nfunction_parameter:\n  parameter_name parameter_data_type [ NOT AGGREGATE ]\n',
     '- Corrected from the official docs: the SQL UDAF syntax uses `data_type` (return type and parameter) and `sql_function_body`, but the arguments define `return_data_type`, `parameter_data_type` and `function_body`; the syntax was changed to those names, as in the JavaScript UDAF syntax.'),
    ('googlesql-syntax/data-definition-language-2.md',
     'Next, it inserts a new row into `TargetTable`, passing the\nvalue of `target_date` as one of the column names.',
     'Next, it selects the rows of `DataForTargetDate` together with\n`target_date`, which is a parameter.',
     '- Corrected from the official docs: the description says the procedure inserts a row into `TargetTable` with `target_date` as a column name, but the code has no `TargetTable` and runs `SELECT id, x, y, target_date -- note that target_date is a parameter FROM DataForTargetDate`; the description was changed to match the code.'),
    ('googlesql-syntax/data-definition-language-2.md',
     '- `project_id`: The project ID of the administration project where the capacity commitment was created.\n- `location`: The [location](https://docs.cloud.google.com/bigquery/docs/locations#supported_locations) of the reservation.',
     '- `project_id`: The project ID of the administration project where the capacity commitment was created.\n- `location_id`: The [location](https://docs.cloud.google.com/bigquery/docs/locations#supported_locations) of the reservation.',
     '- Corrected from the official docs: the reservation and assignment arguments are named `location`, but the syntax uses `location_id`; changed to `location_id`.'),
    ('googlesql-syntax/data-definition-language-2.md',
     '- `project_id`: The project ID of the administration project where the reservation was created.\n- `location`: The [location](https://docs.cloud.google.com/bigquery/docs/locations#supported_locations) of the reservation.',
     '- `project_id`: The project ID of the administration project where the reservation was created.\n- `location_id`: The [location](https://docs.cloud.google.com/bigquery/docs/locations#supported_locations) of the reservation.',
     None),
    ('googlesql-syntax/data-definition-language-2.md',
     '##### `reservation_option_list`\n\nThe option list specifies options for the dataset.',
     '##### `reservation_option_list`\n\nThe option list specifies options for the reservation.',
     '- Corrected from the official docs: the option lists of `CREATE RESERVATION`, `CREATE ASSIGNMENT`, `ALTER CAPACITY` and `ALTER RESERVATION` say "options for the dataset", copied from `CREATE SCHEMA`; changed to the reservation, assignment or capacity commitment the statement works on.'),
    ('googlesql-syntax/data-definition-language-2.md',
     '#### `assignment_option_list`\n\nThe option list specifies options for the dataset.',
     '#### `assignment_option_list`\n\nThe option list specifies options for the assignment.',
     None),
    ('googlesql-syntax/data-definition-language-3.md',
     '#### `alter_capacity_commitment_option_list`\n\nThe option list specifies options for the dataset.',
     '#### `alter_capacity_commitment_option_list`\n\nThe option list specifies options for the capacity commitment.',
     None),
    ('googlesql-syntax/data-definition-language-3.md',
     '#### `alter_reservation_option_list`\n\nThe option list specifies options for the dataset.',
     '#### `alter_reservation_option_list`\n\nThe option list specifies options for the reservation.',
     None),
    ('googlesql-syntax/data-definition-language-2.md',
     '`leaf_node_embedding_node`',
     '`leaf_node_embedding_count`',
     '- Corrected from the official docs: the `tree_ah_options` text lists the option `leaf_node_embedding_node`, but the same cell describes `leaf_node_embedding_count` and the example uses it; changed to `leaf_node_embedding_count`.'),
    ('googlesql-syntax/data-definition-language-3.md',
     '[`add_replica_option_list`](#add_replica_options_list)',
     '[`add_replica_options_list`](#add_replica_options_list)',
     '- Corrected from the official docs: the link text `add_replica_option_list` differs from the syntax and heading name `add_replica_options_list`; changed.'),
    ('googlesql-syntax/data-definition-language-3.md',
     '- `dataset_name`: The name of the table to alter. See [Table path\n  syntax]',
     '- `dataset_name`: The name of the dataset to alter. See [Table path\n  syntax]',
     '- Corrected from the official docs: the `ADD REPLICA` and `DROP REPLICA` argument `dataset_name` is described as "The name of the table to alter"; changed to "dataset", since both are `ALTER SCHEMA` statements.'),
    ('googlesql-syntax/data-definition-language-3.md',
     '- `dataset_name`: The name of the table to alter. See [Table path syntax]',
     '- `dataset_name`: The name of the dataset to alter. See [Table path syntax]',
     None),
    ('googlesql-syntax/data-definition-language-3.md',
     '```googlesql\nALTER SCHEMA cross_region_dataset\nADD REPLICA `EU` OPTIONS(location=`eu`);\n',
     "Adapted (not in the official docs): changed the `location` option value from a backticked identifier to a string literal.\n\n```googlesql\nALTER SCHEMA cross_region_dataset\nADD REPLICA `EU` OPTIONS(location='eu');\n",
     "- Corrected from the official docs: the `ADD REPLICA` example passes `location=`eu``, a backticked identifier, but the `location` option is a `STRING`; changed to the string literal `'eu'`."),
    ('googlesql-syntax/data-definition-language-3.md',
     '```googlesql\nALTER SCHEMA [IF EXISTS] cross_region_dataset\nDROP REPLICA `us-east4`\n',
     'Adapted (not in the official docs): removed the syntax brackets around `IF EXISTS`.\n\n```googlesql\nALTER SCHEMA IF EXISTS cross_region_dataset\nDROP REPLICA `us-east4`\n',
     '- Corrected from the official docs: the `DROP REPLICA` example contains `[IF EXISTS]`, which is syntax notation for an optional clause, not SQL; the brackets were removed.'),
    ('googlesql-syntax/data-definition-language-3.md',
     '[`ALTER TABLE ALTER COLUMN`](#alter-column-set-data-type-statement)',
     '[`ALTER TABLE ALTER COLUMN`](#alter-column-set-options-statement)',
     '- Corrected from the official docs: the link for `ALTER TABLE ALTER COLUMN` pointed to the `SET DATA TYPE` section; the `=` / `+=` option setting it describes is in the `ALTER COLUMN SET OPTIONS` statement section, so the anchor was changed to `#alter-column-set-options-statement` (here and in the same data_policies row of the CREATE TABLE option list).'),
    ('googlesql-syntax/data-definition-language-1.md',
     '[`ALTER TABLE ALTER COLUMN`](data-definition-language-3.md#alter-column-set-data-type-statement)',
     '[`ALTER TABLE ALTER COLUMN`](data-definition-language-3.md#alter-column-set-options-statement)',
     '- Corrected from the official docs: the link for `ALTER TABLE ALTER COLUMN` in the `data_policies` row pointed to the `SET DATA TYPE` section; changed to `#alter-column-set-options-statement`, the section that describes the `=` and `+=` operators.'),
    ('googlesql-syntax/data-definition-language-3.md',
     '```googlesql\nALTER TABLE [IF EXISTS] table_name\nALTER COLUMN [IF EXISTS] column DROP NOT NULL\n',
     'Adapted (not in the official docs): renamed `column` to `column_name` to match the argument defined below the syntax.\n\n```googlesql\nALTER TABLE [IF EXISTS] table_name\nALTER COLUMN [IF EXISTS] column_name DROP NOT NULL\n',
     '- Corrected from the official docs: the `DROP NOT NULL` syntax uses `column`, but the arguments define `column_name`; changed to `column_name`.'),
    ('googlesql-syntax/data-definition-language-3.md',
     'data-definition-language#organziation_set_options_list)',
     'data-definition-language#organization_set_options_list)',
     '- Corrected from the official docs: the anchor `#organziation_set_options_list` is misspelled; changed to `#organization_set_options_list`, matching the heading below.'),
    ('googlesql-syntax/data-definition-language-3.md',
     '```googlesql\nALTER ORGANIZATION\nSET OPTIONS (\n  `region-us.default_time_zone` = "America/Chicago",\n  `region-us.default_job_query_timeout_ms` = 3600000\n);\n',
     'Adapted (not in the official docs): renamed the option `default_job_query_timeout_ms` to `default_query_job_timeout_ms`.\n\n```googlesql\nALTER ORGANIZATION\nSET OPTIONS (\n  `region-us.default_time_zone` = "America/Chicago",\n  `region-us.default_query_job_timeout_ms` = 3600000\n);\n',
     '- Corrected from the official docs: the `ALTER ORGANIZATION` and `ALTER PROJECT` examples use `default_job_query_timeout_ms`, but the option tables on the same page define `default_query_job_timeout_ms`; changed in both examples.'),
    ('googlesql-syntax/data-definition-language-3.md',
     '```googlesql\nALTER PROJECT project_id\nSET OPTIONS (\n  `region-us.default_time_zone` = "America/New_York",\n  `region-us.default_job_query_timeout_ms` = 1800000\n);\n',
     'Adapted (not in the official docs): renamed the option `default_job_query_timeout_ms` to `default_query_job_timeout_ms`.\n\n```googlesql\nALTER PROJECT project_id\nSET OPTIONS (\n  `region-us.default_time_zone` = "America/New_York",\n  `region-us.default_query_job_timeout_ms` = 1800000\n);\n',
     None),
    ('googlesql-syntax/data-definition-language-3.md',
     'columns of `my_table`. In this case',
     'columns of `complex_table`. In this case',
     '- Corrected from the official docs: the search index example text says the index is on `my_table`, but the statement that follows uses `dataset.complex_table`; changed.'),
    ('googlesql-syntax/data-definition-language-4.md',
     '```googlesql\nDROP PROCEDURE `other-project`.sample_dataset.myprocedure;\n',
     'Adapted (not in the official docs): changed the project to `other_project` and the procedure name to `myProcedure`, as named in the text above the example.\n\n```googlesql\nDROP PROCEDURE `other_project`.sample_dataset.myProcedure;\n',
     '- Corrected from the official docs: the `DROP PROCEDURE` example uses `other-project` and `myprocedure`, but the text above names the project `other_project` and the procedure `myProcedure` (the `DROP FUNCTION` example also uses `other_project`); changed.'),
    ('googlesql-syntax/data-definition-language-4.md',
     '```googlesql\nDROP DATA_POLICY [ IF EXISTS ] `myproject.region-us.data_policy_name`;\n',
     'Adapted (not in the official docs): replaced the literal example names in the syntax with the placeholders defined in the arguments.\n\n```googlesql\nDROP DATA_POLICY [ IF EXISTS ] `project_id.region-location_id.data_policy_id`;\n',
     '- Corrected from the official docs: the `DROP DATA_POLICY` syntax uses literal names (`myproject.region-us.data_policy_name`), but the arguments define `project_id`, `location_id` and `data_policy_id`; changed to the placeholder form used in the `ALTER DATA_POLICY` syntax.'),
    ('googlesql-syntax/data-definition-language-2.md',
     '`DELTA_LAKE` ([preview](https://cloud.google.com/products/#product-launch-stages)) `NEWLINE_DELIMITED_JSON`',
     '`DELTA_LAKE` ([preview](https://cloud.google.com/products/#product-launch-stages)), `NEWLINE_DELIMITED_JSON`',
     '- Corrected from the official docs: the `LOAD DATA` list of `format` values has no comma after the `DELTA_LAKE` preview link; added, as in the `CREATE EXTERNAL TABLE` list above it.'),
    ('googlesql-syntax/data-definition-language-3.md',
     '- `IF EXISTS`: If no primary key exists in the defined table, the statement has no effect.\n- `constraint_name`',
     '- `IF EXISTS`: If no constraint with that name exists in the defined table, the statement has no effect.\n- `constraint_name`',
     '- Corrected from the official docs: `IF EXISTS` of `DROP CONSTRAINT` says "If no primary key exists"; changed to "If no constraint with that name exists", since the syntax is `DROP CONSTRAINT [IF EXISTS] constraint_name`. The same sentence for `DROP PRIMARY KEY` is correct and unchanged.'),
    ('googlesql-syntax/data-definition-language-3.md',
     '#### `view_column_set_options_list`\n\nThe `view_column_option_list` lets',
     '#### `view_column_set_options_list`\n\nThe `view_column_set_options_list` lets',
     '- Corrected from the official docs: the section `view_column_set_options_list` describes "the `view_column_option_list`"; changed to `view_column_set_options_list`, the name in its heading and in the syntax.'),
    ('googlesql-syntax/data-definition-language-4.md',
     '`` `project_id.dataset.materialized_view`, ``',
     '`` `project_id.dataset.materialized_view` ``,',
     '- Corrected from the official docs: in the `DROP MATERIALIZED VIEW` text the comma after the format is inside the code span (the same sentence under `CREATE` and earlier in this section has no comma); moved outside the code span.'),
    ('googlesql-syntax/data-definition-language-4.md',
     '- `project_id`: The project ID of the administration project where the reservation was created.\n- `location`: The [location](https://docs.cloud.google.com/bigquery/docs/locations#supported_locations) of the commitment.',
     '- `project_id`: The project ID of the administration project where the capacity commitment was created.\n- `location`: The [location](https://docs.cloud.google.com/bigquery/docs/locations#supported_locations) of the commitment.',
     '- Corrected from the official docs: the `DROP CAPACITY` argument `project_id` says "where the reservation was created", copied from `DROP RESERVATION`; changed to "capacity commitment", which is what the statement deletes.'),
    ('googlesql-syntax/data-definition-language-4.md',
     'The user or service account that creates a data policy must have the\n`bigquery.dataPolicies.delete` permission.',
     'The user or service account that deletes a data policy must have the\n`bigquery.dataPolicies.delete` permission.',
     '- Corrected from the official docs: the `DROP DATA_POLICY` permission sentence says the account "creates a data policy" but requires `bigquery.dataPolicies.delete`; changed to "deletes".'),
    ('googlesql-syntax/collation-concepts.md',
     None,
     None,
     "- Conflicting official statements: The Caveats say `ẞ` is considered equal to `'SS'` and that `COLLATE('ẞ', 'und:ci') > COLLATE('SS', 'und:ci')` evaluates to `TRUE`, but for values that compare equal `>` is `FALSE`; the second expression (`<` with the suffixes `1` and `2`) fits equality. The intended operator is not stated."),
    ('googlesql-syntax/conversion_rules.md',
     None,
     None,
     '- Caution: The first example row (`INT64` literal and `UINT64` expression) uses `UINT64`, which is not a GoogleSQL data type (it is in neither data-types.md nor the supertype table of this page). The official page gives no replacement example.'),
    ('googlesql-syntax/data-types.md',
     None,
     None,
     '- Caution: The `Point` example `POINT(32 210)` has a latitude of 210, outside the range [-90, 90] that googlesql-functions/geography_functions-1.md states for latitudes. The official example is kept as is.'),
    ('googlesql-syntax/data-types.md',
     None,
     None,
     '- Caution: The `MultiPolygon` example has an inner ring `(2 2, 3 4, 2 4, 1 9)` that does not end at its first point, unlike the closed ring `(2 2, 3 4, 2 4, 2 2)` in the `Polygon` example on this page. The official example is kept as is.'),
    ('googlesql-syntax/format-elements.md',
     None,
     None,
     '- Caution: The note under the bytes `FORMAT` elements says the output "is displayed as a base64-encoded string", but its example `0001efff` is hexadecimal (the `HEX` format element). The official wording is kept as is.'),
    ('googlesql-syntax/format-elements.md',
     None,
     None,
     "- Caution: The `YYYY`, `YYY` and `YY` examples use `DATE '76-01-30'`, `DATE '98-01-30'`, `DATE '8-01-30'` and `DATE '10000-01-30'`, which do not fit the `YYYY-[M]M-[D]D` DATE literal form (four-digit year, 0001 to 9999) given in data-types.md. The official examples are kept as is."),
    ('googlesql-syntax/format-elements.md',
     None,
     None,
     '- Conflicting official statements: The `FFn` row of the TIME formatting table says the fractional part "is rounded to fit", but its example formats `TIME \'01:05:07.16\'` with `FF1` as `1` (truncation; rounding would give `2`). The parsing table\'s `FF1` example turns `.16` into `.2`.'),
    ('googlesql-syntax/format-elements.md',
     None,
     None,
     '- Caution: The `HH` parsing rule sets `temp = n` (`0` if `n` is `12`) and then, for P.M., `temp = n + 12`; read literally, 12 P.M. gives 24. The intended rule (probably `temp + 12`) is not stated.'),
    ('googlesql-syntax/format-elements.md',
     None,
     None,
     "- Caution: The `TIMESTAMP FORMAT` example uses `'YYYY.MM.DD HH:MI:SSTZH'` with `HH` and no meridian indicator, which the `HH` rule on this page requires, and its result shows `.110` although the input `'2020.06.03 00:00:53+00'` has no fractional part. The official example is kept as is."),
    ('googlesql-syntax/data-definition-language-1.md',
     None,
     None,
     '- Caution: The join example selects `orders.l_orderkey` twice in a row; the intended second column is not stated.'),
    ('googlesql-syntax/data-definition-language-1.md',
     None,
     None,
     '- Conflicting official statements: This page says a table name can have "up to 1,024 characters" here, while the `CREATE TABLE` naming rules in data-definition-language-4.md say "up to 1,024 UTF-8 bytes". The correct unit is not stated.'),
    ('googlesql-syntax/data-definition-language-2.md',
     None,
     None,
     "- Caution: The external table example uses `metadata_cache_mode = 'AUTOMATIC'`, which is not in the `external_table_option_list` of this statement; whether it is supported as an SQL option is not stated."),
    ('googlesql-syntax/data-definition-language-2.md',
     None,
     None,
     '- Conflicting official statements: `CREATE SEARCH INDEX` says BigQuery returns an error if any `column_name` is not a `STRING` or does not contain a `STRING` field, but the supported column types listed above it include `INT64` and `TIMESTAMP`.'),
    ('googlesql-syntax/data-definition-language-3.md',
     None,
     None,
     '- Caution: The `SET GENERATED` example writes `SET GENERATED AS IDENTITY (`, while the syntax shows `SET GENERATED { ALWAYS | BY DEFAULT } AS IDENTITY (` as a required choice; which of the two is intended is not stated.'),
    ('googlesql-syntax/data-definition-language-3.md',
     None,
     None,
     '- Caution: The `ALTER PROJECT` syntax shows `project_id` as a required token, while the argument description says it is optional and defaults to the project that runs the query. The valid form without it is not shown.'),
    ('googlesql-syntax/data-definition-language-3.md',
     None,
     None,
     '- Conflicting official statements: In the `ALTER SEARCH INDEX` syntax `[ REBUILD ]` is on its own line, while the example ends `SET OPTIONS(...),\\n  REBUILD;` with a comma before `REBUILD`. Which is correct is not stated.'),
    ('googlesql-syntax/data-definition-language-4.md',
     None,
     None,
     '- Conflicting official statements: The table name rules here say up to 1,024 UTF-8 bytes, while `CREATE TABLE` in data-definition-language-1.md says up to 1,024 characters. The correct unit is not stated.'),
    ('googlesql-syntax/load-statements.md',
     None,
     None,
     '- Conflicting official statements: the page says "You can\'t use the `LOAD DATA` statement to load data into a temporary table", but the `{TEMP|TEMPORARY} TABLE` clause is documented as creating or writing to a temporary table, and an example uses `LOAD DATA INTO TEMP TABLE mydataset.table1`. The official docs do not say which is correct.'),
    ('googlesql-syntax/load-statements.md',
     'into the `test_parquet` table with an auto-detect schema',
     'into the `testparquet` table with an auto-detect schema',
     '- Corrected from the official docs: Example 1 and Example 3 text names the table `test_parquet`, but the example statements load `mydataset.testparquet` (`LOAD DATA INTO` and `LOAD DATA OVERWRITE`). The text is changed to `testparquet` to match the code.'),
    ('googlesql-syntax/load-statements.md',
     'overwrites the existing table `test_parquet` with',
     'overwrites the existing table `testparquet` with',
     None),
    ('googlesql-syntax/load-statements.md',
     '[`ALTER TABLE ALTER COLUMN`](data-definition-language-3.md#alter-column-set-data-type-statement)',
     '[`ALTER TABLE ALTER COLUMN`](data-definition-language-3.md#alter-column-set-options-statement)',
     '- Corrected from the official docs: the `data_policies` link target is `#alter-column-set-data-type-statement`. It is changed to `#alter-column-set-options-statement`, the `ALTER COLUMN SET OPTIONS` statement, whose column option table defines `data_policies`.'),
    ('googlesql-syntax/load-statements.md',
     '`DELTA_LAKE` ([preview](https://cloud.google.com/products/#product-launch-stages)) `NEWLINE_DELIMITED_JSON`',
     '`DELTA_LAKE` ([preview](https://cloud.google.com/products/#product-launch-stages)), `NEWLINE_DELIMITED_JSON`',
     '- Corrected from the official docs: the `LOAD DATA` list of supported `format` values has no comma after the `DELTA_LAKE` preview link. A comma is added, as in the `CREATE EXTERNAL TABLE` list on the same row.'),
    ('googlesql-syntax/operators.md',
     '```sql\nsearch_value [NOT] LIKE quantifier patterns\n\nquantifier:\n { ANY | SOME | ALL }\n\npatterns:\n  {\n    (expression[, ...])\n    UNNEST(array_expression)\n  }\n',
     'Adapted (not in the official docs): added the missing `|` separator between the two `patterns` alternatives.\n\n```sql\nsearch_value [NOT] LIKE quantifier patterns\n\nquantifier:\n { ANY | SOME | ALL }\n\npatterns:\n  {\n    (expression[, ...])\n    | UNNEST(array_expression)\n  }\n',
     '- Corrected from the official docs: the `patterns` syntax of the quantified `LIKE` operator lists `(expression[, ...])` and `UNNEST(array_expression)` with no `|` between them. A `|` is added, matching the `value_set` syntax of the `IN` operator on the same page, which separates its alternatives with `|`.'),
    ('googlesql-syntax/operators.md',
     '[quantified `LIKE` operator](#like-operator)',
     '[quantified `LIKE` operator](#quantified-like-operator)',
     '- Corrected from the official docs: the link text "quantified `LIKE` operator" points to `#like-operator`, the plain `LIKE` section. It is changed to `#quantified-like-operator`, the `Quantified LIKE operator` heading on the same page.'),
    ('googlesql-syntax/operators.md',
     "```sql\nSELECT 'a' FROM entry_table WHERE entry = 'a'\n\n-- a => 'a' = 'a' => TRUE\n-- b => 'b' = 'a' => FALSE\n-- NULL => NULL = 'a' => NULL\n\n/*-------+\n | entry |\n +-------+\n | a     |\n +-------*/\n",
     "Adapted (not in the official docs): changed the selected expression from `'a'` to the column `entry`.\n\n```sql\nSELECT entry FROM entry_table WHERE entry = 'a'\n\n-- a => 'a' = 'a' => TRUE\n-- b => 'b' = 'a' => FALSE\n-- NULL => NULL = 'a' => NULL\n\n/*-------+\n | entry |\n +-------+\n | a     |\n +-------*/\n",
     "- Corrected from the official docs: the first `entry_table` example selects the literal `'a'`, but its result table has an `entry` column and the following examples use `SELECT entry`. The query is changed to `SELECT entry`."),
    ('googlesql-syntax/operators.md',
     None,
     None,
     '- Conflicting official statements: the examples for `SELECT NULL LIKE \'a%\'` and `SELECT \'apple\' LIKE NULL` are commented "Produces an error", but the page states that unless otherwise specified all operators return `NULL` when an operand is `NULL`, and the quantified `LIKE` rules return `NULL` for a `NULL` search value. The official docs do not say which is correct.'),
    ('googlesql-syntax/operators.md',
     None,
     None,
     '- Conflicting official statements: the rule says an error is produced when an underscore is not escaped "if the collator isn\'t `und:ci`", but the example `COLLATE(\'Foo\', \'und:ci\') LIKE COLLATE(\'%f_o%\', \'und:ci\')` is commented "Produces an error" while using `und:ci`. The official docs do not say which side is correct.'),
    ('googlesql-syntax/operators.md',
     None,
     None,
     '- Caution: the quantified `NOT LIKE` rules with `ALL` list "1. Returns `TRUE` if `patterns` is empty" and "2. For `pattern_array`, returns `TRUE` if `patterns` is empty". `pattern_array` is not defined on this page, and rule 2 repeats rule 1. The intended meaning is not stated.'),
    ('googlesql-syntax/pipe-syntax.md',
     '```sql\n-- Window function with a named window\nFROM Produce\n|> EXTEND SUM(sales) OVER item_window AS category_total\n   WINDOW item_window AS (PARTITION BY category);\n\n/*-----------+-----------+----------------+\n | item      | category  | category_total |\n +----------------------------------------+\n | apples    | fruit     | 14             |\n | apples    | fruit     | 14             |\n | bananas   | fruit     | 14             |\n | carrots   | vegetable | 8              |\n +----------------------------------------*/\n',
     'Adapted (not in the official docs): added the `sales` column to the `EXTEND` result.\n\n```sql\n-- Window function with a named window\nFROM Produce\n|> EXTEND SUM(sales) OVER item_window AS category_total\n   WINDOW item_window AS (PARTITION BY category);\n\n/*---------+-------+-----------+----------------+\n | item    | sales | category  | category_total |\n +---------+-------+-----------+----------------+\n | apples  | 2     | fruit     | 14             |\n | apples  | 7     | fruit     | 14             |\n | bananas | 5     | fruit     | 14             |\n | carrots | 8     | vegetable | 8              |\n +---------+-------+-----------+----------------*/\n',
     '- Corrected from the official docs: the `EXTEND` named-window result omits the `sales` column. `EXTEND` keeps all input columns, and the equivalent `SELECT item, sales, category, ...` example on the same page lists `sales` with values 2, 7, 5 and 8. The `sales` column is added.'),
    ('googlesql-syntax/procedural-language.md',
     'along with the value of `default_product_id`; if not,',
     'along with the value of `target_product_id`; if not,',
     '- Corrected from the official docs: the description of the `IF` example refers to `default_product_id`, but the example declares `target_product_id`. Both mentions are changed to `target_product_id`.'),
    ('googlesql-syntax/procedural-language.md',
     'also with the\nvalue of `default_product_id`.',
     'also with the\nvalue of `target_product_id`.',
     None),
    ('googlesql-syntax/procedural-language.md',
     '```sql\nlabel_1: LOOP\n  WHILE x < 1 DO\n    IF y < 1 THEN\n      CONTINUE label_1;\n    ELSE\n      BREAK label_1;\n  END WHILE;\nEND LOOP label_1\n',
     'Adapted (not in the official docs): added the missing `END IF;` and the final semicolon.\n\n```sql\nlabel_1: LOOP\n  WHILE x < 1 DO\n    IF y < 1 THEN\n      CONTINUE label_1;\n    ELSE\n      BREAK label_1;\n    END IF;\n  END WHILE;\nEND LOOP label_1;\n',
     '- Corrected from the official docs: the nested `IF ... THEN ... ELSE` has no `END IF;`, and the last line `END LOOP label_1` has no semicolon. Both are added, following the `IF` syntax on the same page, which ends with `END IF;`.'),
    ('googlesql-syntax/procedural-language.md',
     None,
     None,
     '- Caution: under `EXECUTE IMMEDIATE ... INTO`, the bullet "If one row is returned from `query_statement`, including from zero-row value tables, values are assigned by position" repeats "zero-row value tables" from the previous bullet about zero rows. The intended wording is not stated.'),
    ('googlesql-syntax/query-syntax-1.md',
     None,
     None,
     '- Conflicting official statements: the `PIVOT` column-name rule for a named `STRUCT` field is `<field_name>_<pivot_column_name_for_field_name>`, which gives `a_one_b_two` for `STRUCT("one" AS a, "two" AS b)`, but the example in the same cell shows `one_a_two_b`. The official docs do not say which is correct.'),
    ('googlesql-syntax/query-syntax-2.md',
     "```sql\n-- GROUP BY with ROLLUP\nWITH\n  Products AS (\n    SELECT 'shirt' AS product_type, 't-shirt' AS product_name, 3 AS product_count UNION ALL\n    SELECT 'shirt', 't-shirt', 8 UNION ALL\n    SELECT 'shirt', 'polo', 25 UNION ALL\n    SELECT 'pants', 'jeans', 6\n  )\nSELECT product_type, product_name, SUM(product_count) AS product_sum\nFROM Products\nGROUP BY ROLLUP (product_type, product_name)\nORDER BY product_type, product_name;\n\n/*--------------+--------------+-------------+\n | product_type | product_name | product_sum |\n +--------------+--------------+-------------+\n | NULL         | NULL         | 42          |\n | pants        | NULL         | 6           |\n | pants        | jeans        | 6           |\n | shirt        | NULL         | 36          |\n | shirt        | t-shirt      | 11          |\n | shirt        | polo         | 25          |\n +--------------+--------------+-------------*/\n",
     "Adapted (not in the official docs): swapped the `polo` and `t-shirt` rows to follow the `ORDER BY`.\n\n```sql\n-- GROUP BY with ROLLUP\nWITH\n  Products AS (\n    SELECT 'shirt' AS product_type, 't-shirt' AS product_name, 3 AS product_count UNION ALL\n    SELECT 'shirt', 't-shirt', 8 UNION ALL\n    SELECT 'shirt', 'polo', 25 UNION ALL\n    SELECT 'pants', 'jeans', 6\n  )\nSELECT product_type, product_name, SUM(product_count) AS product_sum\nFROM Products\nGROUP BY ROLLUP (product_type, product_name)\nORDER BY product_type, product_name;\n\n/*--------------+--------------+-------------+\n | product_type | product_name | product_sum |\n +--------------+--------------+-------------+\n | NULL         | NULL         | 42          |\n | pants        | NULL         | 6           |\n | pants        | jeans        | 6           |\n | shirt        | NULL         | 36          |\n | shirt        | polo         | 25          |\n | shirt        | t-shirt      | 11          |\n +--------------+--------------+-------------*/\n",
     '- Corrected from the official docs: the `ROLLUP` result lists `t-shirt` before `polo`, but the query has `ORDER BY product_type, product_name`, and the other results for the same data on this page list `polo` first. The two rows are swapped.'),
    ('googlesql-syntax/query-syntax-2.md',
     '```sql\nWITH\n  TeamStats AS (\n    SELECT\n      ARRAY<STRUCT<last_name STRING, first_name STRING, age INT64>>[\n        (\'Adams\', \'Noam\', 20), (\'Buchanan\', \'Jie\', 19)] AS Team,\n      3 AS PointsScored\n    UNION ALL\n    SELECT [(\'Coolidge\', \'Kiran\', 21), (\'Yang\', \'Jason\', 22)], 4\n    UNION ALL\n    SELECT [(\'Adams\', \'Noam\', 20), (\'Buchanan\', \'Jie\', 19)], 10\n    UNION ALL\n    SELECT [(\'Coolidge\', \'Kiran\', 21), (\'Yang\', \'Jason\', 22)], 7\n  )\nSELECT\n  SUM(PointsScored) AS total_points,\n  Team\nFROM TeamStats\nGROUP BY Team;\n\n/*--------------+--------------------------+\n | total_points | teams                    |\n +--------------+--------------------------+\n | 13           | [{                       |\n |              |    last_name: "Adams",   |\n |              |    first_name: "Noam",   |\n |              |    age: 20               |\n |              |  },{                     |\n |              |    last_name: "Buchanan",|\n |              |    first_name: "Jie",    |\n |              |    age: 19               |\n |              |  }]                      |\n +-----------------------------------------+\n | 11           | [{                       |\n |              |    last_name: "Coolidge",|\n |              |    first_name: "Kiran",  |\n |              |    age: 21               |\n |              |  },{                     |\n |              |    last_name: "Yang",    |\n |              |    first_name: "Jason",  |\n |              |    age: 22               |\n |              |  }]                      |\n +--------------+--------------------------*/\n',
     'Adapted (not in the official docs): changed the result column name from `teams` to `Team`.\n\n```sql\nWITH\n  TeamStats AS (\n    SELECT\n      ARRAY<STRUCT<last_name STRING, first_name STRING, age INT64>>[\n        (\'Adams\', \'Noam\', 20), (\'Buchanan\', \'Jie\', 19)] AS Team,\n      3 AS PointsScored\n    UNION ALL\n    SELECT [(\'Coolidge\', \'Kiran\', 21), (\'Yang\', \'Jason\', 22)], 4\n    UNION ALL\n    SELECT [(\'Adams\', \'Noam\', 20), (\'Buchanan\', \'Jie\', 19)], 10\n    UNION ALL\n    SELECT [(\'Coolidge\', \'Kiran\', 21), (\'Yang\', \'Jason\', 22)], 7\n  )\nSELECT\n  SUM(PointsScored) AS total_points,\n  Team\nFROM TeamStats\nGROUP BY Team;\n\n/*--------------+--------------------------+\n | total_points | Team                     |\n +--------------+--------------------------+\n | 13           | [{                       |\n |              |    last_name: "Adams",   |\n |              |    first_name: "Noam",   |\n |              |    age: 20               |\n |              |  },{                     |\n |              |    last_name: "Buchanan",|\n |              |    first_name: "Jie",    |\n |              |    age: 19               |\n |              |  }]                      |\n +-----------------------------------------+\n | 11           | [{                       |\n |              |    last_name: "Coolidge",|\n |              |    first_name: "Kiran",  |\n |              |    age: 21               |\n |              |  },{                     |\n |              |    last_name: "Yang",    |\n |              |    first_name: "Jason",  |\n |              |    age: 22               |\n |              |  }]                      |\n +--------------+--------------------------*/\n',
     '- Corrected from the official docs: the `GROUP BY` struct example selects `SUM(PointsScored) AS total_points, Team`, but its result header names the second column `teams`. The header is changed to `Team`.'),
    ('googlesql-syntax/query-syntax-2.md',
     'path expression used in\n`x_coordinate`:',
     'path expression used in\n`coordinates`:',
     '- Corrected from the official docs: the text says `x_coordinate` and `y_coordinate` are prefixes of the path expression used in `x_coordinate`. The expression that contains them is `[Values.x, Values.y] AS coordinates`, so the name is changed to `coordinates`.'),
    ('googlesql-syntax/query-syntax-2.md',
     '```sql\nSELECT LastName\nFROM Roster\nGROUP BY LastName\nHAVING SUM(PointsScored) > 15;\n',
     'Adapted (not in the official docs): changed the table from `Roster` to `PlayerStats`.\n\n```sql\nSELECT LastName\nFROM PlayerStats\nGROUP BY LastName\nHAVING SUM(PointsScored) > 15;\n',
     '- Corrected from the official docs: the two `HAVING` examples (with and without a `SELECT` alias) read `PointsScored` from `Roster`, but `Roster` has only `LastName` and `SchoolID`; `PointsScored` is a `PlayerStats` column, and the next `HAVING` examples use `PlayerStats`. Both are changed to `FROM PlayerStats`.'),
    ('googlesql-syntax/query-syntax-2.md',
     '```sql\nSELECT LastName, SUM(PointsScored) AS ps\nFROM Roster\nGROUP BY LastName\nHAVING ps > 0;\n',
     'Adapted (not in the official docs): changed the table from `Roster` to `PlayerStats`.\n\n```sql\nSELECT LastName, SUM(PointsScored) AS ps\nFROM PlayerStats\nGROUP BY LastName\nHAVING ps > 0;\n',
     None),
    ('googlesql-syntax/query-syntax-2.md',
     None,
     None,
     '- Caution: the `ORDER BY SchoolID, LastName` example selects from `PlayerStats`, which has the columns `LastName`, `OpponentID` and `PointsScored` but no `SchoolID`, while the text says the result is ordered first by `SchoolID`. The official docs do not say whether the query should use `OpponentID` or select from `Roster`.'),
    ('googlesql-syntax/query-syntax-2.md',
     None,
     None,
     '- Caution: the example `SELECT * FROM Roster UNION ALL SELECT * FROM TeamMascot ORDER BY SchoolID` combines `Roster` (`LastName`, `SchoolID`) with `TeamMascot` (`SchoolID`, `Mascot`). Set operations match columns by position, so the first columns are STRING and INT64. The intended example is not stated.'),
    ('googlesql-syntax/query-syntax-3.md',
     '```text\nWITH DIFFERENTIAL_PRIVACY OPTIONS( privacy_parameters )\n\nprivacy_parameters:\n  epsilon = expression,\n  delta = expression,\n  [ max_groups_contributed = expression ],\n  privacy_unit_column = column_name\n',
     'Adapted (not in the official docs): moved the comma inside the optional `max_groups_contributed` part.\n\n```text\nWITH DIFFERENTIAL_PRIVACY OPTIONS( privacy_parameters )\n\nprivacy_parameters:\n  epsilon = expression,\n  delta = expression,\n  [ max_groups_contributed = expression, ]\n  privacy_unit_column = column_name\n',
     '- Corrected from the official docs: the `WITH DIFFERENTIAL_PRIVACY` syntax puts the comma after the optional `[ max_groups_contributed = expression ]`, so omitting it leaves two commas in a row. The comma is moved inside the brackets.'),
    ('googlesql-syntax/query-syntax-3.md',
     None,
     None,
     '- Caution: the `WITH AGGREGATION_THRESHOLD OPTIONS (...)` syntax lists `[ threshold = threshold_amount ],` and `[ privacy_unit_column = column_name ]` as separate optional items, so omitting one leaves a dangling comma. The official docs do not show the intended comma placement.'),
    ('googlesql-syntax/query-syntax-3.md',
     'the threshold is adjusted from `last_name` in the view\nto `test_id` in the query',
     'the privacy unit column is adjusted from `last_name` in the view\nto `test_id` in the query',
     '- Corrected from the official docs: the text says the threshold is adjusted from `last_name` to `test_id`, but the example sets `OPTIONS(privacy_unit_column=test_id)` and its comment says the privacy unit column set in the view can\'t be overridden. "threshold" is changed to "privacy unit column".'),
    ('googlesql-syntax/query-syntax-3.md',
     None,
     None,
     '- Caution: in the `max_groups_contributed` examples, the comment "The privacy unit column 123 was only included in the pen group in this example" is followed by the same result values (pencil 40, pen 18.5, scissors 8) as the earlier example where 123 contributes to both groups. The correct values are not stated.'),
    ('googlesql-syntax/text-analysis.md',
     '```text\n\'{\n  "token_filters": [\n    "normalizer": {\n      "mode": "NONE"\n    }\n  ]\n}\'\n',
     'Adapted (not in the official docs): wrapped the filter in `{ }` so the array holds an object.\n\n```text\n\'{\n  "token_filters": [\n    {\n      "normalizer": {\n        "mode": "NONE"\n      }\n    }\n  ]\n}\'\n',
     '- Corrected from the official docs: the ten `token_filters` syntax blocks (No normalization through Remove words) put a bare `"normalizer": {...}` or `"stop_words": ...` pair directly inside the JSON array. A JSON array holds values, and the Token filters syntax and every example on this page wrap each filter in `{ }`. The element is wrapped in braces.'),
    ('googlesql-syntax/text-analysis.md',
     '```text\n\'{\n  "token_filters": [\n    "normalizer": {\n      "mode": "LOWER"\n    }\n  ]\n}\'\n',
     'Adapted (not in the official docs): wrapped the filter in `{ }` so the array holds an object.\n\n```text\n\'{\n  "token_filters": [\n    {\n      "normalizer": {\n        "mode": "LOWER"\n      }\n    }\n  ]\n}\'\n',
     None),
    ('googlesql-syntax/text-analysis.md',
     '```text\n\'{\n  "token_filters": [\n    "normalizer": {\n      "mode": "UNICODE_LOWER"\n    }\n  ]\n}\'\n',
     'Adapted (not in the official docs): wrapped the filter in `{ }` so the array holds an object.\n\n```text\n\'{\n  "token_filters": [\n    {\n      "normalizer": {\n        "mode": "UNICODE_LOWER"\n      }\n    }\n  ]\n}\'\n',
     None),
    ('googlesql-syntax/text-analysis.md',
     '```text\n\'{\n  "token_filters": [\n    "normalizer": {\n      "mode": "ICU_NORMALIZE",\n      "icu_case_folding": true\n    }\n  ]\n}\'\n',
     'Adapted (not in the official docs): wrapped the filter in `{ }` so the array holds an object.\n\n```text\n\'{\n  "token_filters": [\n    {\n      "normalizer": {\n        "mode": "ICU_NORMALIZE",\n        "icu_case_folding": true\n      }\n    }\n  ]\n}\'\n',
     None),
    ('googlesql-syntax/text-analysis.md',
     '```text\n\'{\n  "token_filters": [\n    "normalizer": {\n      "mode": "ICU_NORMALIZE",\n      "icu_case_folding": false\n    }\n  ]\n}\'\n',
     'Adapted (not in the official docs): wrapped the filter in `{ }` so the array holds an object.\n\n```text\n\'{\n  "token_filters": [\n    {\n      "normalizer": {\n        "mode": "ICU_NORMALIZE",\n        "icu_case_folding": false\n      }\n    }\n  ]\n}\'\n',
     None),
    ('googlesql-syntax/text-analysis.md',
     '```text\n\'{\n  "token_filters": [\n    "normalizer": {\n      "mode": "ICU_NORMALIZE",\n      "icu_normalize_mode": "NFC"\n    }\n  ]\n}\'\n',
     'Adapted (not in the official docs): wrapped the filter in `{ }` so the array holds an object.\n\n```text\n\'{\n  "token_filters": [\n    {\n      "normalizer": {\n        "mode": "ICU_NORMALIZE",\n        "icu_normalize_mode": "NFC"\n      }\n    }\n  ]\n}\'\n',
     None),
    ('googlesql-syntax/text-analysis.md',
     '```text\n\'{\n  "token_filters": [\n    "normalizer": {\n      "mode": "ICU_NORMALIZE",\n      "icu_normalize_mode": "NFKC"\n    }\n  ]\n}\'\n',
     'Adapted (not in the official docs): wrapped the filter in `{ }` so the array holds an object.\n\n```text\n\'{\n  "token_filters": [\n    {\n      "normalizer": {\n        "mode": "ICU_NORMALIZE",\n        "icu_normalize_mode": "NFKC"\n      }\n    }\n  ]\n}\'\n',
     None),
    ('googlesql-syntax/text-analysis.md',
     '```text\n\'{\n  "token_filters": [\n    "normalizer": {\n      "mode": "ICU_NORMALIZE",\n      "icu_normalize_mode": "NFD"\n    }\n  ]\n}\'\n',
     'Adapted (not in the official docs): wrapped the filter in `{ }` so the array holds an object.\n\n```text\n\'{\n  "token_filters": [\n    {\n      "normalizer": {\n        "mode": "ICU_NORMALIZE",\n        "icu_normalize_mode": "NFD"\n      }\n    }\n  ]\n}\'\n',
     None),
    ('googlesql-syntax/text-analysis.md',
     '```text\n\'{\n  "token_filters": [\n    "stop_words": array_of_stop_words\n  ]\n}\'\n',
     'Adapted (not in the official docs): wrapped the filter in `{ }` so the array holds an object.\n\n```text\n\'{\n  "token_filters": [\n    {\n      "stop_words": array_of_stop_words\n    }\n  ]\n}\'\n',
     None),
    ('googlesql-syntax/text-analysis.md',
     '```sql\nSELECT TEXT_ANALYZE(\n  \'I like pie, you like-pie, they like 2 PIEs.\',\n  analyzer=>\'LOG_ANALYZER\',\n  analyzer_options=>\'{"delimiters": [",", ".", "-"]}\'\n) AS results\n\n/*-------------------------------------------------------+\n | results                                               |\n +-------------------------------------------------------+\n | [\'i like pie\', \'you like\', \'pie\', \'they like 2 pies]\' |\n +-------------------------------------------------------*/\n',
     'Adapted (not in the official docs): moved the misplaced closing quote and bracket in the result array.\n\n```sql\nSELECT TEXT_ANALYZE(\n  \'I like pie, you like-pie, they like 2 PIEs.\',\n  analyzer=>\'LOG_ANALYZER\',\n  analyzer_options=>\'{"delimiters": [",", ".", "-"]}\'\n) AS results\n\n/*-------------------------------------------------------+\n | results                                               |\n +-------------------------------------------------------+\n | [\'i like pie\', \'you like\', \'pie\', \'they like 2 pies\' ] |\n +-------------------------------------------------------*/\n',
     "- Corrected from the official docs: the `LOG_ANALYZER` result is `['i like pie', 'you like', 'pie', 'they like 2 pies]' ]` with the closing bracket inside the last quoted element. The quote and bracket are put in the order every other result array uses."),
    ('googlesql-syntax/text-analysis.md',
     '```sql\nSELECT TEXT_ANALYZE(\n  \'I like pie, you like-pie, they like 2 PIEs.\',\n  analyzer=>\'PATTERN_ANALYZER\',\n  analyzer_options=>\'\'\'\n  {\n    "patterns": ["[a-zA-Z]*"],\n    "token_filters": [\n      {\n        "normalizer": {\n          "mode": "LOWER"\n        }\n      },\n      {\n        "stop_words": ["they", "pie"]\n      }\n    ]\n  }\n  \'\'\'\n) AS results\n\n/*----------------------------------------------+\n | results                                      |\n +----------------------------------------------+\n | [\'i\', \'like\', \'you\', \'like\', \'like, \'pies\' ] |\n +----------------------------------------------*/\n',
     'Adapted (not in the official docs): added the missing closing quote.\n\n```sql\nSELECT TEXT_ANALYZE(\n  \'I like pie, you like-pie, they like 2 PIEs.\',\n  analyzer=>\'PATTERN_ANALYZER\',\n  analyzer_options=>\'\'\'\n  {\n    "patterns": ["[a-zA-Z]*"],\n    "token_filters": [\n      {\n        "normalizer": {\n          "mode": "LOWER"\n        }\n      },\n      {\n        "stop_words": ["they", "pie"]\n      }\n    ]\n  }\n  \'\'\'\n) AS results\n\n/*----------------------------------------------+\n | results                                      |\n +----------------------------------------------+\n | [\'i\', \'like\', \'you\', \'like\', \'like\', \'pies\' ] |\n +----------------------------------------------*/\n',
     "- Corrected from the official docs: two results contain `'like, 'pies'` with an unbalanced quote. The closing quote is added so the token is `'like'`."),
    ('googlesql-syntax/text-analysis.md',
     '```sql\nSELECT TEXT_ANALYZE(\n  \'I like pie, you like-pie, they like 2 PIEs.\',\n  analyzer=>\'LOG_ANALYZER\',\n  analyzer_options=>\'\'\'\n  {\n    "token_filters": [\n      {\n        "stop_words": ["they", "pie"]\n      }\n    ]\n  }\n  \'\'\'\n) AS results\n\n/*---------------------------------------------------+\n | results                                           |\n +---------------------------------------------------+\n | [\'I\', \'like\', \'you\', \'like\', \'like, \'2\', \'PIEs\' ] |\n +---------------------------------------------------*/\n',
     'Adapted (not in the official docs): added the missing closing quote.\n\n```sql\nSELECT TEXT_ANALYZE(\n  \'I like pie, you like-pie, they like 2 PIEs.\',\n  analyzer=>\'LOG_ANALYZER\',\n  analyzer_options=>\'\'\'\n  {\n    "token_filters": [\n      {\n        "stop_words": ["they", "pie"]\n      }\n    ]\n  }\n  \'\'\'\n) AS results\n\n/*---------------------------------------------------+\n | results                                           |\n +---------------------------------------------------+\n | [\'I\', \'like\', \'you\', \'like\', \'like\', \'2\', \'PIEs\' ] |\n +---------------------------------------------------*/\n',
     None),
    ('googlesql-syntax/text-analysis.md',
     '```sql\nSELECT TEXT_ANALYZE(\n  \'I like ❶ ② pies, you like Ño PIEs\',\n  analyzer=>\'LOG_ANALYZER\',\n  analyzer_options=>\'\'\'\n  {\n    "token_filters": [\n      {\n        "normalizer": {\n          "mode": "ICU_NORMALIZE",\n          "icu_case_folding": true\n        }\n      }\n    ]\n  }\n  \'\'\'\n) AS results\n\n/*--------------------------------------------------------------+\n | results                                                      |\n +--------------------------------------------------------------+\n | [\'i\', \'like\', \'❶\', \'2\' \'pies\', \'you\', \'like\', \'ño\', \'pies\' ] |\n +--------------------------------------------------------------*/\n',
     'Adapted (not in the official docs): added the missing comma between result elements.\n\n```sql\nSELECT TEXT_ANALYZE(\n  \'I like ❶ ② pies, you like Ño PIEs\',\n  analyzer=>\'LOG_ANALYZER\',\n  analyzer_options=>\'\'\'\n  {\n    "token_filters": [\n      {\n        "normalizer": {\n          "mode": "ICU_NORMALIZE",\n          "icu_case_folding": true\n        }\n      }\n    ]\n  }\n  \'\'\'\n) AS results\n\n/*--------------------------------------------------------------+\n | results                                                      |\n +--------------------------------------------------------------+\n | [\'i\', \'like\', \'❶\', \'2\', \'pies\', \'you\', \'like\', \'ño\', \'pies\' ] |\n +--------------------------------------------------------------*/\n',
     "- Corrected from the official docs: six results in the token-filter examples (ICU normalization modes) have no comma between `'2'` or `'②'` and `'pies'`. A comma is added. Where the row has a double space after `'like',`, one space is removed so the table border still lines up."),
    ('googlesql-syntax/text-analysis.md',
     '```sql\nSELECT TEXT_ANALYZE(\n  \'I like ❶ ② pies, you like Ño PIEs\',\n  analyzer=>\'LOG_ANALYZER\',\n  analyzer_options=>\'\'\'\n  {\n    "token_filters": [\n      {\n        "normalizer": {\n          "mode": "ICU_NORMALIZE",\n          "icu_case_folding": false\n        }\n      }\n    ]\n  }\n  \'\'\'\n) AS results\n\n/*---------------------------------------------------------------+\n | results                                                       |\n +---------------------------------------------------------------+\n | [\'I\', \'like\', \'❶\', \'2\' \'pies\', \'you\', \'like\',  \'Ño\', \'PIEs\' ] |\n +---------------------------------------------------------------*/\n',
     'Adapted (not in the official docs): added the missing comma between result elements.\n\n```sql\nSELECT TEXT_ANALYZE(\n  \'I like ❶ ② pies, you like Ño PIEs\',\n  analyzer=>\'LOG_ANALYZER\',\n  analyzer_options=>\'\'\'\n  {\n    "token_filters": [\n      {\n        "normalizer": {\n          "mode": "ICU_NORMALIZE",\n          "icu_case_folding": false\n        }\n      }\n    ]\n  }\n  \'\'\'\n) AS results\n\n/*---------------------------------------------------------------+\n | results                                                       |\n +---------------------------------------------------------------+\n | [\'I\', \'like\', \'❶\', \'2\', \'pies\', \'you\', \'like\', \'Ño\', \'PIEs\' ] |\n +---------------------------------------------------------------*/\n',
     None),
    ('googlesql-syntax/text-analysis.md',
     '```sql\nSELECT TEXT_ANALYZE(\n  \'I like ❶ ② pies, you like Ño PIEs\',\n  analyzer=>\'LOG_ANALYZER\',\n  analyzer_options=>\'\'\'\n  {\n    "token_filters": [\n      {\n        "normalizer": {\n          "mode": "ICU_NORMALIZE",\n          "icu_normalize_mode": "NFC"\n        }\n      }\n    ]\n  }\n  \'\'\'\n) AS results\n\n/*---------------------------------------------------------------+\n | results                                                       |\n +---------------------------------------------------------------+\n | [\'i\', \'like\', \'❶\', \'②\' \'pies\', \'you\', \'like\',  \'ño\', \'pies\' ] |\n +---------------------------------------------------------------*/\n',
     'Adapted (not in the official docs): added the missing comma between result elements.\n\n```sql\nSELECT TEXT_ANALYZE(\n  \'I like ❶ ② pies, you like Ño PIEs\',\n  analyzer=>\'LOG_ANALYZER\',\n  analyzer_options=>\'\'\'\n  {\n    "token_filters": [\n      {\n        "normalizer": {\n          "mode": "ICU_NORMALIZE",\n          "icu_normalize_mode": "NFC"\n        }\n      }\n    ]\n  }\n  \'\'\'\n) AS results\n\n/*---------------------------------------------------------------+\n | results                                                       |\n +---------------------------------------------------------------+\n | [\'i\', \'like\', \'❶\', \'②\', \'pies\', \'you\', \'like\', \'ño\', \'pies\' ] |\n +---------------------------------------------------------------*/\n',
     None),
    ('googlesql-syntax/text-analysis.md',
     '```sql\nSELECT TEXT_ANALYZE(\n  \'I like ❶ ② pies, you like Ño PIEs\',\n  analyzer=>\'LOG_ANALYZER\',\n  analyzer_options=>\'\'\'\n  {\n    "token_filters": [\n      {\n        "normalizer": {\n          "mode": "ICU_NORMALIZE",\n          "icu_normalize_mode": "NFKC"\n        }\n      }\n    ]\n  }\'\'\'\n) AS results\n\n/*---------------------------------------------------------------+\n | results                                                       |\n +---------------------------------------------------------------+\n | [\'i\', \'like\', \'❶\', \'2\' \'pies\', \'you\', \'like\',  \'ño\', \'pies\' ] |\n +---------------------------------------------------------------*/\n',
     'Adapted (not in the official docs): added the missing comma between result elements.\n\n```sql\nSELECT TEXT_ANALYZE(\n  \'I like ❶ ② pies, you like Ño PIEs\',\n  analyzer=>\'LOG_ANALYZER\',\n  analyzer_options=>\'\'\'\n  {\n    "token_filters": [\n      {\n        "normalizer": {\n          "mode": "ICU_NORMALIZE",\n          "icu_normalize_mode": "NFKC"\n        }\n      }\n    ]\n  }\'\'\'\n) AS results\n\n/*---------------------------------------------------------------+\n | results                                                       |\n +---------------------------------------------------------------+\n | [\'i\', \'like\', \'❶\', \'2\', \'pies\', \'you\', \'like\', \'ño\', \'pies\' ] |\n +---------------------------------------------------------------*/\n',
     None),
    ('googlesql-syntax/text-analysis.md',
     '```sql\nSELECT TEXT_ANALYZE(\n  \'I like ❶ ② pies, you like Ño PIEs\',\n  analyzer=>\'LOG_ANALYZER\',\n  analyzer_options=>\'\'\'\n  {\n    "token_filters": [\n      {\n        "normalizer": {\n          "mode": "ICU_NORMALIZE",\n          "icu_normalize_mode": "NFD"\n        }\n      }\n    ]\n  }\n  \'\'\'\n) AS results\n\n/*---------------------------------------------------------------+\n | results                                                       |\n +---------------------------------------------------------------+\n | [\'i\', \'like\', \'❶\', \'2\' \'pies\', \'you\', \'like\',  \'ño\', \'pies\' ] |\n +---------------------------------------------------------------*/\n',
     'Adapted (not in the official docs): added the missing comma between result elements.\n\n```sql\nSELECT TEXT_ANALYZE(\n  \'I like ❶ ② pies, you like Ño PIEs\',\n  analyzer=>\'LOG_ANALYZER\',\n  analyzer_options=>\'\'\'\n  {\n    "token_filters": [\n      {\n        "normalizer": {\n          "mode": "ICU_NORMALIZE",\n          "icu_normalize_mode": "NFD"\n        }\n      }\n    ]\n  }\n  \'\'\'\n) AS results\n\n/*---------------------------------------------------------------+\n | results                                                       |\n +---------------------------------------------------------------+\n | [\'i\', \'like\', \'❶\', \'2\', \'pies\', \'you\', \'like\', \'ño\', \'pies\' ] |\n +---------------------------------------------------------------*/\n',
     None),
    ('googlesql-syntax/text-analysis.md',
     '```sql\nSELECT TEXT_ANALYZE(\n  \'I like ❶ ② pies, you like Ño PIEs\',\n  analyzer=>\'LOG_ANALYZER\',\n  analyzer_options=>\'\'\'\n  {\n    "token_filters": [\n      {"normalizer": {\n        "mode": "ICU_NORMALIZE",\n        "icu_normalize_mode": "NFKD"\n        }\n      }\n    ]\n  }\'\'\'\n) AS results\n\n/*---------------------------------------------------------------+\n | results                                                       |\n +---------------------------------------------------------------+\n | [\'i\', \'like\', \'❶\', \'2\' \'pies\', \'you\', \'like\',  \'ño\', \'pies\' ] |\n +---------------------------------------------------------------*/\n',
     'Adapted (not in the official docs): added the missing comma between result elements.\n\n```sql\nSELECT TEXT_ANALYZE(\n  \'I like ❶ ② pies, you like Ño PIEs\',\n  analyzer=>\'LOG_ANALYZER\',\n  analyzer_options=>\'\'\'\n  {\n    "token_filters": [\n      {"normalizer": {\n        "mode": "ICU_NORMALIZE",\n        "icu_normalize_mode": "NFKD"\n        }\n      }\n    ]\n  }\'\'\'\n) AS results\n\n/*---------------------------------------------------------------+\n | results                                                       |\n +---------------------------------------------------------------+\n | [\'i\', \'like\', \'❶\', \'2\', \'pies\', \'you\', \'like\', \'ño\', \'pies\' ] |\n +---------------------------------------------------------------*/\n',
     None),
    ('googlesql-syntax/text-analysis.md',
     None,
     None,
     "- Caution: the `[a-zA-Z]*` pattern example returns `['like', 'pie', 'you', ...]` without `'i'`, although `[a-zA-Z]*` matches the single letter `I`. The page explains the missing `'i'` only for the default pattern `\\b\\w{2,}\\b`. The expected output is not stated."),
    ('googlesql-syntax/text-analysis.md',
     None,
     None,
     "- Caution: the `NFD` example result shows `'2'`, while the `NFC` example keeps `'②'`. The page describes `NFD` as canonical decomposition only, and shows `'2'` in the `NFKC` and `NFKD` results. Which output is correct is not stated."),
    ('graph-gql/subqueries.md',
     '[`VALUE` subquery](#array-subquery)',
     '[`VALUE` subquery](#value-subquery)',
     '- Corrected from the official docs: The subquery list row for `VALUE` linked to the `ARRAY` subquery section (`#array-subquery`). It now links to the `VALUE` subquery section on this page (`#value-subquery`), whose heading exists below.'),
    ('graph-gql/query-statements.md',
     ' | 6          | Lee        | 3                      |',
     ' | 16         | Lee        | 3                      |',
     '- Corrected from the official docs: The `account_id` of Lee in the incoming-transfers example result (the `FinGraph` query with `NEXT`) was 6. It is now 16, because the schema statements page inserts account 16 as owned by person 3 (Lee) and no account 6 exists.'),
    ('graph-gql/query-statements.md',
     '```sql\nGRAPH graph_db.FinGraph\nMATCH (n:Person)\nOPTIONAL MATCH (n:Person)-[:Owns]->(a:Account {is_blocked: TRUE})\nRETURN n.name, a.id AS blocked_account_id\n\n/*--------------+\n | name  | id   |\n +--------------+\n | Lee   | 16   |\n | Alex  | NULL |\n | Dana  | NULL |\n +--------------*/\n',
     'Adapted (not in the official docs): The result header `id` is renamed to `blocked_account_id` to match the `RETURN` alias, and the table borders are widened.\n\n```sql\nGRAPH graph_db.FinGraph\nMATCH (n:Person)\nOPTIONAL MATCH (n:Person)-[:Owns]->(a:Account {is_blocked: TRUE})\nRETURN n.name, a.id AS blocked_account_id\n\n/*----------------------------+\n | name  | blocked_account_id |\n +----------------------------+\n | Lee   | 16                 |\n | Alex  | NULL               |\n | Dana  | NULL               |\n +----------------------------*/\n',
     '- Corrected from the official docs: The `OPTIONAL MATCH` example result header was `id`, but the query returns `a.id AS blocked_account_id`. The header is now `blocked_account_id`, and the borders and rows were widened to fit.'),
    ('graph-gql/query-statements.md',
     None,
     None,
     '- Caution: In the example that finds "the account and its owner with the most outgoing transfers to a blocked account", the query orders by `total_transfers` ascending with `LIMIT 1`, which returns the account with the fewest such transfers. The shown result (Dana, account 20) matches the ascending query, while the text says "most". The official docs are unchanged here; the intended behavior is not stated.'),
    ('graph-gql/patterns.md',
     '  ```sql\n  GRAPH graph_db.FinGraph\n  MATCH ANY CHEAPEST (a)-[e:Transfer COST e.amount]->{1,3}(b)\n  RETURN a.id, b.id\n  ',
     '  Adapted (not in the official docs): The edge label `Transfer` is changed to `Transfers`.\n\n  ```sql\n  GRAPH graph_db.FinGraph\n  MATCH ANY CHEAPEST (a)-[e:Transfers COST e.amount]->{1,3}(b)\n  RETURN a.id, b.id\n  ',
     '- Corrected from the official docs: The `ANY CHEAPEST` example matched the label `Transfer`, but the property graph defines the edge label `Transfers` (see the schema statements page and the other `COST` example on this page). The label is now `Transfers`.'),
    ('graph-gql/patterns.md',
     '  ```sql\n  -[Transfers]->        -- Matches all Transfers edges in a property graph.\n  ',
     '  Adapted (not in the official docs): A `:` is added so `Transfers` is a label filter.\n\n  ```sql\n  -[:Transfers]->       -- Matches all Transfers edges in a property graph.\n  ',
     '- Corrected from the official docs: The edge pattern `-[Transfers]->` was described as matching all `Transfers` edges, but without `:` or `IS` the name is a pattern variable, not a label (the label expression syntax on this page requires `IS` or `:`). It is now `-[:Transfers]->`.'),
    ('graph-gql/patterns.md',
     '```sql\nGRAPH graph_db.FinGraph\nMATCH p=(account:Account {is_blocked: false})-[transfer:Transfers]-(dst:Account)\nRETURN TO_JSON(p) as results\n\n/*---------------------------------------------------------------------------------------+\n | results                                                                               |\n +---------------------------------------------------------------------------------------+\n | [{...,"properties":{...,"id":20,"is_blocked":false,"nick_name":"Rainy Day Fund"}},... |\n | [{...,"properties":{...,"id":7,"is_blocked":false,"nick_name":"Vacation Fund"}},...   |\n | [{...,"properties":{...,"id":7,"is_blocked":false,"nick_name":"Vacation Fund"}},...   |\n | [{...,"properties":{...,"id":20,"is_blocked":false,"nick_name":"Rainy Day Fund"}},... |\n | [{...,"properties":{...,"id":20,"is_blocked":false,"nick_name":"Rainy Day Fund"}},... |\n | [{...,"properties":{...,"id":7,"is_blocked":false,"nick_name":"Vacation Fund"}},...   |\n +---------------------------------------------------------------------------------------/*\n',
     'Adapted (not in the official docs): The result comment is closed with `*/` instead of `/*`.\n\n```sql\nGRAPH graph_db.FinGraph\nMATCH p=(account:Account {is_blocked: false})-[transfer:Transfers]-(dst:Account)\nRETURN TO_JSON(p) as results\n\n/*---------------------------------------------------------------------------------------+\n | results                                                                               |\n +---------------------------------------------------------------------------------------+\n | [{...,"properties":{...,"id":20,"is_blocked":false,"nick_name":"Rainy Day Fund"}},... |\n | [{...,"properties":{...,"id":7,"is_blocked":false,"nick_name":"Vacation Fund"}},...   |\n | [{...,"properties":{...,"id":7,"is_blocked":false,"nick_name":"Vacation Fund"}},...   |\n | [{...,"properties":{...,"id":20,"is_blocked":false,"nick_name":"Rainy Day Fund"}},... |\n | [{...,"properties":{...,"id":20,"is_blocked":false,"nick_name":"Rainy Day Fund"}},... |\n | [{...,"properties":{...,"id":7,"is_blocked":false,"nick_name":"Vacation Fund"}},...   |\n +---------------------------------------------------------------------------------------*/\n',
     '- Corrected from the official docs: The last line of one result comment ended with `/*` instead of `*/`, leaving the comment unterminated. It now ends with `*/`, like every other result block.'),
    ('graph-gql/patterns.md',
     None,
     None,
     '- Caution: The minimum node count and minimum path length formulas for quantified paths use `lower_quantifier`, a name this page never defines. The syntax defines `bound` and `lower_bound`, and the text just below refers to "`bound` or `lower_bound`". The official docs are unchanged here; read `lower_quantifier` as the lower bound of the quantifier.'),
    ('graph-gql/patterns.md',
     None,
     None,
     '- Caution: In the example for any-direction `Transfers` edges (`MATCH (src:Account)-[transfer:Transfers]-(dst:Account)`), the result should contain each of the five edges of the directed example in both orientations (10 rows). Four of the listed rows do not match any edge: `20, 300, 7`, `7, 500, 16`, `7, 200, 16` and `20, 100, 16`. The correct rows `7, 300, 16`, `7, 100, 16`, `20, 500, 7` and `20, 200, 16` are missing. The official docs are unchanged here.'),
    ('graph-gql/query-statements.md',
     '```text\nlinear_query_statement\nset_operator\nlinear_query_statement\n[\n  set_operator\n  linear_graph_query\n][...]\n\nset_operator:\n  { \n    UNION ALL\n    | UNION DISTINCT\n    | INTERSECT DISTINCT\n    | EXCEPT DISTINCT\n  }\n',
     'Adapted (not in the official docs): The name `linear_graph_query` is changed to `linear_query_statement`.\n\n```text\nlinear_query_statement\nset_operator\nlinear_query_statement\n[\n  set_operator\n  linear_query_statement\n][...]\n\nset_operator:\n  { \n    UNION ALL\n    | UNION DISTINCT\n    | INTERSECT DISTINCT\n    | EXCEPT DISTINCT\n  }\n',
     '- Corrected from the official docs: The set operation syntax repeated `linear_graph_query`, a name that is not defined on this page. Only `linear_query_statement` is defined, and the first lines of the same block use it, so it is used here too.'),
    ('graph-gql/schema-statements.md',
     '`label_name` is the same as `element_table_alias`.',
     '`label_name` is the same as `element_alias`.',
     '- Corrected from the official docs: The `DEFAULT LABEL` description referred to `element_table_alias`, which is not a name in the syntax. The syntax and the definitions on this page use `element_alias`, so the description now uses it.'),
    ('graph-gql/gql-functions.md',
     '```sql\nGRAPH graph_db.FinGraph\nMATCH (src:Account)-[e:Transfers]->{1, 3}(dst:Account)\nWHERE src != dst\nLET num_transfers = COUNT(e)\nLET unique_amount_transfers = COUNT(DISTINCT e.amount)\nFILTER unique_amount_transfers != num_transfers\nRETURN src.id as src_id, num_transfers, unique_amount_transfers, dst.id AS destination_account_id\n\n/*---------------------------------------------------------------------------+\n | src_id | num_transfers | unique_transfers_amount | destination_account_id |\n +---------------------------------------------------------------------------+\n | 7      | 3             | 2                       | 16                     |\n | 20     | 3             | 2                       | 16                     |\n | 7      | 2             | 1                       | 20                     |\n | 16     | 3             | 2                       | 20                     |\n +---------------------------------------------------------------------------*/\n',
     'Adapted (not in the official docs): The result header `unique_transfers_amount` is renamed to `unique_amount_transfers` to match the query.\n\n```sql\nGRAPH graph_db.FinGraph\nMATCH (src:Account)-[e:Transfers]->{1, 3}(dst:Account)\nWHERE src != dst\nLET num_transfers = COUNT(e)\nLET unique_amount_transfers = COUNT(DISTINCT e.amount)\nFILTER unique_amount_transfers != num_transfers\nRETURN src.id as src_id, num_transfers, unique_amount_transfers, dst.id AS destination_account_id\n\n/*---------------------------------------------------------------------------+\n | src_id | num_transfers | unique_amount_transfers | destination_account_id |\n +---------------------------------------------------------------------------+\n | 7      | 3             | 2                       | 16                     |\n | 20     | 3             | 2                       | 16                     |\n | 7      | 2             | 1                       | 20                     |\n | 16     | 3             | 2                       | 20                     |\n +---------------------------------------------------------------------------*/\n',
     '- Corrected from the official docs: The `COUNT(DISTINCT e.amount)` example result header was `unique_transfers_amount`, but the query returns the column `unique_amount_transfers`. The header now matches the query; the column width is unchanged.'),
    ('information-schema/key-column-usage.md',
     '```googlesql\nCREATE TABLE table composite_fk (x int64, y string, z string,  primary key (x, y)\nNOT ENFORCED, CONSTRAINT composite_fk foreign key (z, x)\nREFERENCES composite_pk (y, x) NOT ENFORCED);\n',
     'Adapted (not in the official docs): The doubled keyword `table` is removed from the `CREATE TABLE` statement.\n\n```googlesql\nCREATE TABLE composite_fk (x int64, y string, z string,  primary key (x, y)\nNOT ENFORCED, CONSTRAINT composite_fk foreign key (z, x)\nREFERENCES composite_pk (y, x) NOT ENFORCED);\n',
     '- Corrected from the official docs: The foreign key DDL read `CREATE TABLE table composite_fk (...)`, which repeats the `table` keyword. It is now `CREATE TABLE composite_fk (...)`, like the primary key statement above it.'),
    ('information-schema/write-api-by-organization.md',
     "```googlesql\nSELECT\n  start_timestamp,\n  SUM(total_requests) AS total_requests,\n  SUM(total_rows) AS total_rows,\n  SUM(total_input_bytes) AS total_input_bytes,\n  SUM(\n    IF(\n      error_code IN (\n        'INVALID_ARGUMENT', 'NOT_FOUND', 'CANCELLED', 'RESOURCE_EXHAUSTED',\n        'ALREADY_EXISTS', 'PERMISSION_DENIED', 'UNAUTHENTICATED',\n        'FAILED_PRECONDITION', 'OUT_OF_RANGE'),\n      total_requests,\n      0)) AS user_error,\n  SUM(\n    IF(\n      error_code IN (\n        'DEADLINE_EXCEEDED','ABORTED', 'INTERNAL', 'UNAVAILABLE',\n        'DATA_LOSS', 'UNKNOWN'),\n      total_requests,\n      0)) AS server_error,\n  SUM(IF(error_code = 'OK', 0, total_requests)) AS total_error,\nFROM\n  `region-us`.INFORMATION_SCHEMA.WRITE_API_TIMELINE_BY_FOLDER\nGROUP BY\n  start_timestamp\nORDER BY\n  start_timestamp DESC;\n",
     "Adapted (not in the official docs): The view `WRITE_API_TIMELINE_BY_FOLDER` is changed to `WRITE_API_TIMELINE_BY_ORGANIZATION`.\n\n```googlesql\nSELECT\n  start_timestamp,\n  SUM(total_requests) AS total_requests,\n  SUM(total_rows) AS total_rows,\n  SUM(total_input_bytes) AS total_input_bytes,\n  SUM(\n    IF(\n      error_code IN (\n        'INVALID_ARGUMENT', 'NOT_FOUND', 'CANCELLED', 'RESOURCE_EXHAUSTED',\n        'ALREADY_EXISTS', 'PERMISSION_DENIED', 'UNAUTHENTICATED',\n        'FAILED_PRECONDITION', 'OUT_OF_RANGE'),\n      total_requests,\n      0)) AS user_error,\n  SUM(\n    IF(\n      error_code IN (\n        'DEADLINE_EXCEEDED','ABORTED', 'INTERNAL', 'UNAVAILABLE',\n        'DATA_LOSS', 'UNKNOWN'),\n      total_requests,\n      0)) AS server_error,\n  SUM(IF(error_code = 'OK', 0, total_requests)) AS total_error,\nFROM\n  `region-us`.INFORMATION_SCHEMA.WRITE_API_TIMELINE_BY_ORGANIZATION\nGROUP BY\n  start_timestamp\nORDER BY\n  start_timestamp DESC;\n",
     '- Corrected from the official docs: Example 2 reads `WRITE_API_TIMELINE_BY_FOLDER`, but this page documents the organization view and the example text says "in the project\'s organization". The query now reads `WRITE_API_TIMELINE_BY_ORGANIZATION`, as the other examples on this page do.'),
    ('information-schema/parameters.md',
     "```googlesql\nSELECT\n  * EXCEPT(is_typed)\nFROM\n  mydataset.INFORMATION_SCHEMA.PARAMETERS\nWHERE\n  table_type = 'BASE TABLE';\n",
     "Adapted (not in the official docs): The `EXCEPT(is_typed)` and `WHERE table_type = 'BASE TABLE'` parts are removed because the PARAMETERS view has no such columns.\n\n```googlesql\nSELECT\n  *\nFROM\n  mydataset.INFORMATION_SCHEMA.PARAMETERS;\n",
     "- Corrected from the official docs: The example used `* EXCEPT(is_typed)` and `table_type = 'BASE TABLE'`, but the PARAMETERS schema on this page has no `is_typed` or `table_type` column, and the shown result has all ten columns. The query now selects all columns without a filter."),
    ('graph-gql/query-statements.md',
     '```sql\nGRAPH graph_db.FinGraph\nMATCH (p:Person)\nCALL (p) {\n  MATCH (p)-[:Owns]->(a:Account)\n  RETURN count(a) AS num_accounts\n}\nRETURN p.name, num_accounts\nORDER BY num_accounts DESC, p.name;\n\n/*-----------------------+\n | name   | num_accounts |\n +-----------------------+\n | Dana   | 1            |\n | Alex   | 1            |\n | Lee    | 1            |\n +-----------------------*/\n',
     'Adapted (not in the official docs): The Dana and Alex rows are swapped so the result follows the ORDER BY.\n\n```sql\nGRAPH graph_db.FinGraph\nMATCH (p:Person)\nCALL (p) {\n  MATCH (p)-[:Owns]->(a:Account)\n  RETURN count(a) AS num_accounts\n}\nRETURN p.name, num_accounts\nORDER BY num_accounts DESC, p.name;\n\n/*-----------------------+\n | name   | num_accounts |\n +-----------------------+\n | Alex   | 1            |\n | Dana   | 1            |\n | Lee    | 1            |\n +-----------------------*/\n',
     '- Corrected from the official docs: The example result listed Dana, Alex, Lee, but all three rows have `num_accounts` = 1 and the query orders by `p.name` as the tie-breaker. The rows are now ordered Alex, Dana, Lee.'),
    ('graph-gql/gql-functions.md',
     None,
     None,
     '- Caution: The `NODES` example result lists 8 rows (4 "Vacation Fund" and 4 "Rainy Day Fund"), but the same `MATCH` returns 7 paths, as the `PATH_LENGTH` and `PATH_FIRST` examples show (4 "Vacation Fund" and 3 "Rainy Day Fund"). The official docs are unchanged here; which row is extra is not stated.'),
    ('graph-gql/sql-functions.md',
     None,
     None,
     '- Caution: The `NODES` example result lists 8 rows (4 "Vacation Fund" and 4 "Rainy Day Fund"), but the same `MATCH` returns 7 paths, as the `PATH_LENGTH` and `PATH_FIRST` examples show (4 "Vacation Fund" and 3 "Rainy Day Fund"). The official docs are unchanged here; which row is extra is not stated.'),
    ('graph-gql/query-statements.md',
     None,
     None,
     '- Conflicting official statements: The `WITH` syntax block has no `*` form, but the Definitions list `*` ("Returns all columns in the current working table") and an example uses `WITH *, dst.id`. The official docs are unchanged here; the grammar for `*` is not stated.'),
    ('information-schema/jobs-timeline-by-folder.md',
     None,
     None,
     '- Caution: The two example queries filter on `my_folder_number = f`. `my_folder_number` is not a column of the view and is not defined on this page; treat it as a placeholder for the folder number to filter on. The official docs are unchanged here.'),
    ('bigqueryml-sql/transcribe.md',
     '```sql\nSELECT *\nFROM ML.TRANSCRIBE(\n  MODEL `myproject.mydataset.transcribe_model`,\n  TABLE `myproject.mydataset.audio`,\n  recognition_config => ( JSON \'{"language_codes": ["en-US" ],"model": "chirp","auto_decoding_config": {}}\')\n);\n',
     'Adapted (not in the official docs): the example is run against a model created without `speech_recognizer`, because a `RECOGNITION_CONFIG` value can\'t be given for a model that has a recognizer.\n\n```sql\nCREATE OR REPLACE MODEL\n`myproject.mydataset.transcribe_model_default`\nREMOTE WITH CONNECTION `myproject.myregion.myconnection`\nOPTIONS (remote_service_type = \'CLOUD_AI_SPEECH_TO_TEXT_V2\');\n\nSELECT *\nFROM ML.TRANSCRIBE(\n  MODEL `myproject.mydataset.transcribe_model_default`,\n  TABLE `myproject.mydataset.audio`,\n  recognition_config => ( JSON \'{"language_codes": ["en-US" ],"model": "chirp","auto_decoding_config": {}}\')\n);\n',
     "- Corrected from the official docs: the override example passes `recognition_config` to `transcribe_model`, which the example above creates with `speech_recognizer`. The Arguments section says that a `RECOGNITION_CONFIG` value can't be specified when a recognizer is set, and must be specified when none is set. The example therefore first creates `transcribe_model_default` without the `speech_recognizer` option (the remaining options are those of the example above) and runs against it."),
    ('googlesql-syntax/data-definition-language-2.md',
     '`[-253, 253]`',
     '`[-2^53, 2^53]`',
     '- The Markdown twin drops the superscript of `[-2<sup>53</sup>, 2<sup>53</sup>]` (rendered page) and shows `[-253, 253]`; it is written here as `[-2^53, 2^53]`.'),
    ('bq-cli/bq-cli-reference-1.md',
     "`default_sql_dialect_option` to 'default_legacy_sql' at the project or organization level.",
     "`default_sql_dialect_option` to 'default_google_sql' at the project or organization level.",
     '- Corrected from the official docs: the note says the `--nouse_legacy_sql` flag can be omitted if `default_sql_dialect_option` is set to `\'default_legacy_sql\'`. That value makes legacy SQL the default; the option table in `googlesql-syntax/data-definition-language-3.md` gives `\'default_google_sql\'` ("Use GoogleSQL if the query dialect isn\'t specified at the job level"), so the value is changed to `\'default_google_sql\'`.'),
    ('bigqueryml-sql/validate-data-drift.md',
     'monitoring output for the `ML.VALIDATE_DATA_DRIFT function](',
     'monitoring output for the `ML.VALIDATE_DATA_DRIFT` function](',
     '- Corrected from the official docs: the alt text of the bar-chart image opens a backtick before `ML.VALIDATE_DATA_DRIFT` and does not close it; the closing backtick is added, as in the alt text of the graph image above it.'),
    ('bigqueryml-sql/tfdv-validate.md',
     "```sql\nDECLARE stats1 JSON;\nDECLARE stats2 JSON;\n\nSET stats1 = (SELECT * FROM ML.TFDV_DESCRIBE(TABLE `myproject.mydataset.training`));\n\nSET stats2 = (SELECT * FROM ML.TFDV_DESCRIBE(TABLE `myproject.mydataset.serving`));\n\nSELECT ML.TFDV_VALIDATE(\n  stats1, stats2, 'SKEW', .3, 'L_INFTY', .3, 'JENSEN_SHANNON_DIVERGENCE', [('feature1', 0.2), ('feature2', 0.5)]\n);\n\nINSERT `myproject.mydataset.serve_stats`\n  (t, dataset_feature_statistics_list)\nSELECT CURRENT_TIMESTAMP() AS t, stats1;\n",
     "Adapted (not in the official docs): the statistics saved into `serve_stats` are changed from `stats1` (training data) to `stats2` (serving data).\n\n```sql\nDECLARE stats1 JSON;\nDECLARE stats2 JSON;\n\nSET stats1 = (SELECT * FROM ML.TFDV_DESCRIBE(TABLE `myproject.mydataset.training`));\n\nSET stats2 = (SELECT * FROM ML.TFDV_DESCRIBE(TABLE `myproject.mydataset.serving`));\n\nSELECT ML.TFDV_VALIDATE(\n  stats1, stats2, 'SKEW', .3, 'L_INFTY', .3, 'JENSEN_SHANNON_DIVERGENCE', [('feature1', 0.2), ('feature2', 0.5)]\n);\n\nINSERT `myproject.mydataset.serve_stats`\n  (t, dataset_feature_statistics_list)\nSELECT CURRENT_TIMESTAMP() AS t, stats2;\n",
     '- Corrected from the official docs: the example stores `stats1` into `myproject.mydataset.serve_stats`, but in the same example `stats1` is computed from the `training` table and `stats2` from the `serving` table. The saved value is changed to `stats2`, so that the serving-statistics table holds serving statistics.'),
    ('googlesql-functions/aead_encryption_functions.md',
     'Given an identical `keyset` and `plaintext`, this function returns the same\nciphertext each time',
     'Given an identical `keyset`, `plaintext` and `additional_data`, this function returns the same\nciphertext each time',
     '- Corrected from the official docs: the `DETERMINISTIC_ENCRYPT` description says the same ciphertext is returned for an identical `keyset` and `plaintext`. The same description says that `additional_data` binds the ciphertext to its context and must be passed again to decrypt it, so `additional_data` must also be identical; it is added to the condition.'),
    ('googlesql-functions/fpe_functions.md',
     'plaintext `favorite_animal` using the first_level_keyset provided. You can see\nthat the ciphertext for `favorite_animal` is the same for customers 2 and 3\nsince their plaintext `favorite_animal` is the same.\n',
     'plaintext `favorite_animal` using the first_level_keyset provided. The\nciphertext is the same only when the keyset, the plaintext, and\n`additional_data` are all identical. This example passes `customer_id` as\n`additional_data`, so the ciphertexts for customers 2 and 3 differ although\ntheir plaintext `favorite_animal` is the same.\n\nAdapted (not in the official docs): the input table `daead.RawCustomerData`, which this page never creates, is changed to `aead.RawCustomerData`, the table created at the start of this example.\n',
     "- Corrected from the official docs: the text before the `daead.EncryptedCustomerData` example says the ciphertext is the same for customers 2 and 3 because their plaintext is the same. The example passes each row's `customer_id` as `additional_data`, which is bound to the ciphertext, and customers 2 and 3 have different IDs, so their ciphertexts differ; the sentence is changed accordingly."),
    ('googlesql-functions/fpe_functions.md',
     '  daead.RawCustomerData;',
     '  aead.RawCustomerData;',
     '- Corrected from the official docs: the `DETERMINISTIC_ENCRYPT` example reads `daead.RawCustomerData`, which no step on this page creates; the input is changed to `aead.RawCustomerData`, the table that the first statement of this example creates.'),
    ('googlesql-functions/aead_encryption_functions.md',
     None,
     None,
     "- Caution: the text before the `daead.EncryptedCustomerData` example says the ciphertext is the same for customers 2 and 3 because their plaintext is the same. The example passes each row's `customer_id` as `additional_data`, and customers 2 and 3 have different IDs, so their ciphertexts differ; the same ciphertext is produced only when `keyset`, `plaintext` and `additional_data` are all identical. The official text is kept as published."),
    ('googlesql-functions/aead_encryption_functions.md',
     'Like [`AEAD.DECRYPT_BYTES`](#aeaddecrypt_bytes), but where `additional_data` is\nof type `STRING`.',
     'Like [`AEAD.DECRYPT_BYTES`](#aeaddecrypt_bytes), but where `plaintext` is\nof type `STRING`.',
     '- Corrected from the official docs: the `AEAD.DECRYPT_STRING` description says it differs from `AEAD.DECRYPT_BYTES` in that `additional_data` is of type `STRING`. `AEAD.DECRYPT_BYTES` already accepts `additional_data` as `STRING` or `BYTES`, and `AEAD.DECRYPT_STRING` returns `STRING`; the parallel `DETERMINISTIC_DECRYPT_STRING` description on this page says "where `plaintext` is of type `STRING`". The sentence is changed to `plaintext`.'),
    ('googlesql-functions/aggregate_functions.md',
     "```sql\nCREATE OR REPLACE TABLE mydataset.Stores (\n  name STRING PRIMARY KEY NOT ENFORCED,\n  location_id INT64 REFERENCES mydataset.Locations(id) NOT ENFORCED\n) AS (\n  SELECT 'Store 1' AS name, 101 AS location_id\n  UNION ALL\n  SELECT 'Store 2' AS name, 101 AS location_id\n);\n\nCREATE OR REPLACE TABLE mydataset.Locations (\n  id INT64 PRIMARY KEY NOT ENFORCED,\n  name STRING,\n  population INT64\n) AS (\n  SELECT 101 AS id, 'Anytown' AS name, 1000 AS population\n);\n\nCREATE OR REPLACE PROPERTY GRAPH mydataset.StoreGraph\n  NODE TABLES (\n    mydataset.Stores AS S,\n    mydataset.Locations AS L\n    PROPERTIES(id, name, population, MEASURE(SUM(population)) AS total_population)\n  )\n  EDGE TABLES (\n    mydataset.Stores AS SL\n    SOURCE KEY (location_id) REFERENCES L (id)\n    DESTINATION KEY (name) REFERENCES S (name)\n  );\n",
     "Adapted (not in the official docs): the `Locations` table is created before the `Stores` table, whose foreign key references it.\n\n```sql\nCREATE OR REPLACE TABLE mydataset.Locations (\n  id INT64 PRIMARY KEY NOT ENFORCED,\n  name STRING,\n  population INT64\n) AS (\n  SELECT 101 AS id, 'Anytown' AS name, 1000 AS population\n);\n\nCREATE OR REPLACE TABLE mydataset.Stores (\n  name STRING PRIMARY KEY NOT ENFORCED,\n  location_id INT64 REFERENCES mydataset.Locations(id) NOT ENFORCED\n) AS (\n  SELECT 'Store 1' AS name, 101 AS location_id\n  UNION ALL\n  SELECT 'Store 2' AS name, 101 AS location_id\n);\n\nCREATE OR REPLACE PROPERTY GRAPH mydataset.StoreGraph\n  NODE TABLES (\n    mydataset.Stores AS S,\n    mydataset.Locations AS L\n    PROPERTIES(id, name, population, MEASURE(SUM(population)) AS total_population)\n  )\n  EDGE TABLES (\n    mydataset.Stores AS SL\n    SOURCE KEY (location_id) REFERENCES L (id)\n    DESTINATION KEY (name) REFERENCES S (name)\n  );\n",
     '- Corrected from the official docs: the `AGG` example creates `mydataset.Stores`, whose `location_id` column `REFERENCES mydataset.Locations(id)`, before `mydataset.Locations` exists. The two `CREATE TABLE` statements are swapped so that the referenced table is created first, the order that the same `StoreGraph` example uses in `graph-gql/sql-queries.md`.'),
    ('googlesql-functions/date_functions.md',
     None,
     None,
     "- Conflicting official statements: the `DATE_DIFF` description says it returns the number of unit boundaries between the two dates, and the `WEEK` and `YEAR` examples on this page explain their results the same way (Saturday 2017-10-14 to Sunday 2017-10-15 returns 1 `WEEK` although the dates are one day apart). The Details paragraph and the 3.9 / 3.1 years example instead describe the result as an elapsed fraction truncated toward zero. The two readings agree only when `start_date` falls on a unit boundary, as it does in that example (`2020-01-01`); when it doesn't, the result is the boundary count. The official text is kept as published."),
    ('googlesql-functions/datetime_functions.md',
     None,
     None,
     "- Conflicting official statements: the `DATETIME_DIFF` description says it returns the number of unit boundaries between the two values, and the `WEEK` and `YEAR` examples on this page explain their results the same way (Saturday `2017-10-14 00:00:00` to Sunday `2017-10-15 00:00:00` returns 1 `WEEK` although the values are 24 hours apart). The Details paragraph and the 3.9 / 3.1 hours example instead describe the result as an elapsed fraction truncated toward zero. The two readings agree only when `start_datetime` falls on a unit boundary, as it does in that example; when it doesn't, the result is the boundary count. The official text is kept as published."),
    ('googlesql-functions/dlp_functions.md',
     "- `key`: A serialized `BYTES` value that's returned by [`DLP_KEY_CHAIN`](#dlp_key_chain).",
     "- `key`: The `STRUCT` value that's returned by [`DLP_KEY_CHAIN`](#dlp_key_chain).",
     '- Corrected from the official docs: the `DLP_DETERMINISTIC_ENCRYPT` definition of `key` says it is a serialized `BYTES` value returned by `DLP_KEY_CHAIN`, but the `DLP_KEY_CHAIN` section on this page gives its return data type as `STRUCT`, and every example passes the `DLP_KEY_CHAIN(...)` call itself; the type is changed to `STRUCT`.'),
    ('googlesql-functions/dlp_functions.md',
     '- `key`: A serialized `BYTES` value returned by [`DLP_KEY_CHAIN`](#dlp_key_chain).',
     '- `key`: The `STRUCT` value returned by [`DLP_KEY_CHAIN`](#dlp_key_chain).',
     '- Corrected from the official docs: the `DLP_DETERMINISTIC_DECRYPT` definition of `key` has the same `BYTES` statement; it is changed to `STRUCT`, the return data type of `DLP_KEY_CHAIN` on this page.'),
    ('googlesql-functions/dlp_functions.md',
     'You can use `surrogate` to prepend the decryption\nresult.',
     "Pass the `surrogate` that `DLP_DETERMINISTIC_ENCRYPT` prepended to\n`ciphertext`; it isn't added to the decryption result.",
     "- Corrected from the official docs: the `DLP_DETERMINISTIC_DECRYPT` description and its `surrogate` definition say `surrogate` is prepended to the decryption result. In this section's base64 example the ciphertext is `'your_surrogate(36):AWDeSznl9C7+NzTaCgiqiEAZ8Y55fZSuvCQ='`, `surrogate` is `'your_surrogate'`, and the result is `Plaintext` with no prefix; the encryption examples show that `DLP_DETERMINISTIC_ENCRYPT` adds that prefix. Both sentences are changed to describe `surrogate` as the value that identifies the prefix on `ciphertext`."),
    ('googlesql-functions/dlp_functions.md',
     '- `ciphertext`: The `STRING` value to decrypt.\n- `surrogate`: A `STRING` value that you can prepend to output. If you don\'t want to use `surrogate`, pass an empty string (enclosed in `""`).',
     '- `ciphertext`: The `STRING` value to decrypt.\n- `surrogate`: The `STRING` value that was passed as `surrogate` to `DLP_DETERMINISTIC_ENCRYPT` and prepended to `ciphertext`. If no `surrogate` was used, pass an empty string (enclosed in `""`).',
     None),
    ('googlesql-functions/dlp_functions.md',
     '- `wrapped_key`: A `BYTES` literal that represents a secret text chosen by the\n  user. This secret text can be 16, 24, or 32 bytes.',
     '- `wrapped_key`: A `BYTES` literal that represents a secret text chosen by the\n  user, wrapped (encrypted) with the Cloud KMS key. The secret text before\n  wrapping can be 16, 24, or 32 bytes; the wrapped value is longer.',
     "- Corrected from the official docs: the `wrapped_key` definition says the argument is the user's secret text of 16, 24, or 32 bytes. The argument is that secret after it is wrapped with the Cloud KMS key (the definition links to `gcloud kms encrypt` for generating it, and the function is described as avoiding plaintext keys in a query); the wrapped key in this page's base64 example decodes to 97 bytes. The length limit is moved to the secret before wrapping."),
    ('googlesql-functions/json_functions-2.md',
     '```googlesql\nGRAPH graph_db.FinGraph\nMATCH p=(src:Account)-[t1:Transfers]->(dst:Account)\nRETURN TO_JSON(p) AS json_array\n\n/*--------------------------------------------------------------------+\n | json_array                                                         |\n +--------------------------------------------------------------------+\n | [{                                                                 |\n |    "identifier":"mUZpbkdyYXBoLkFjY291bnQAeJEg",                    |\n |    "kind":"node",                                                  |\n |    "labels":["Account"],                                           |\n |    "properties":{                                                  |\n |      "create_time":"2020-01-28T01:55:09.206Z",                     |\n |      "id":16,                                                      |\n |      "is_blocked":true,                                            |\n |      "nick_name":"Vacation Fund"                                   |\n |    }                                                               |\n |  },                                                                |\n |  {                                                                 |\n |    "destination_node_identifier":"mUZpbkdyYXBoLkFjY291bnQAeJEo",   |\n |    "identifier":"mUZpbkdyYXBoLkFjY291...",                         |\n |    "kind":"edge",                                                  |\n |    "labels":["Transfers"],                                         |\n |    "properties":{                                                  |\n |      "amount":300.0,                                               |\n |      "create_time":"2020-09-25T09:36:14.926Z",                     |\n |      "id":16,                                                      |\n |      "order_number":"103650009791820",                             |\n |      "to_id":20                                                    |\n |    },                                                              |\n |    "source_node_identifier":"mUZpbkdyYXBoLkFjY291bnQAeJEg"         |\n |  },                                                                |\n |  {                                                                 |\n |    "identifier":"mUZpbkdyYXBoLkFjY291bnQAeJEo",                    |\n |    "kind":"node",                                                  |\n |    "labels":["Account"],                                           |\n |    "properties":{                                                  |\n |      "create_time":"2020-02-18T13:44:20.655Z",                     |\n |      "id":20,                                                      |\n |      "is_blocked":false,                                           |\n |      "nick_name":"Vacation Fund"                                   |\n |    }                                                               |\n |  }                                                                 |\n |  ...                                                               |\n | ]                                                                  |\n +--------------------------------------------------------------------/*\n',
     'Adapted (not in the official docs): closed the result comment with `*/`.\n\n```googlesql\nGRAPH graph_db.FinGraph\nMATCH p=(src:Account)-[t1:Transfers]->(dst:Account)\nRETURN TO_JSON(p) AS json_array\n\n/*--------------------------------------------------------------------+\n | json_array                                                         |\n +--------------------------------------------------------------------+\n | [{                                                                 |\n |    "identifier":"mUZpbkdyYXBoLkFjY291bnQAeJEg",                    |\n |    "kind":"node",                                                  |\n |    "labels":["Account"],                                           |\n |    "properties":{                                                  |\n |      "create_time":"2020-01-28T01:55:09.206Z",                     |\n |      "id":16,                                                      |\n |      "is_blocked":true,                                            |\n |      "nick_name":"Vacation Fund"                                   |\n |    }                                                               |\n |  },                                                                |\n |  {                                                                 |\n |    "destination_node_identifier":"mUZpbkdyYXBoLkFjY291bnQAeJEo",   |\n |    "identifier":"mUZpbkdyYXBoLkFjY291...",                         |\n |    "kind":"edge",                                                  |\n |    "labels":["Transfers"],                                         |\n |    "properties":{                                                  |\n |      "amount":300.0,                                               |\n |      "create_time":"2020-09-25T09:36:14.926Z",                     |\n |      "id":16,                                                      |\n |      "order_number":"103650009791820",                             |\n |      "to_id":20                                                    |\n |    },                                                              |\n |    "source_node_identifier":"mUZpbkdyYXBoLkFjY291bnQAeJEg"         |\n |  },                                                                |\n |  {                                                                 |\n |    "identifier":"mUZpbkdyYXBoLkFjY291bnQAeJEo",                    |\n |    "kind":"node",                                                  |\n |    "labels":["Account"],                                           |\n |    "properties":{                                                  |\n |      "create_time":"2020-02-18T13:44:20.655Z",                     |\n |      "id":20,                                                      |\n |      "is_blocked":false,                                           |\n |      "nick_name":"Vacation Fund"                                   |\n |    }                                                               |\n |  }                                                                 |\n |  ...                                                               |\n | ]                                                                  |\n +--------------------------------------------------------------------*/\n',
     '- Corrected from the official docs: the result comment of the graph path `TO_JSON` example ends with `/*` instead of `*/`, which leaves the comment unterminated; it is closed with `*/`.'),
    ('googlesql-functions/statistical_aggregate_functions.md',
     '```sql\nSELECT COVAR_SAMP(y, x) AS results\nFROM\n  UNNEST(\n    [\n      STRUCT(1.0 AS y, 1.0 AS x),\n      (2.0, 6.0),\n      (9.0, 3.0),\n      (2.0, 6.0),\n      (NULL, 3.0)])\n\n/*----------------------+\n | results              |\n +----------------------+\n | -1.3333333333333333  |',
     'Adapted (not in the official docs): corrected the doubled minus sign in the result to `-1.3333333333333333`.\n\n```sql\nSELECT COVAR_SAMP(y, x) AS results\nFROM\n  UNNEST(\n    [\n      STRUCT(1.0 AS y, 1.0 AS x),\n      (2.0, 6.0),\n      (9.0, 3.0),\n      (2.0, 6.0),\n      (NULL, 3.0)])\n\n/*----------------------+\n | results              |\n +----------------------+\n | -1.3333333333333333  |',
     None),
    ('googlesql-functions/string_functions-1.md',
     "```sql\nWITH Recipes AS\n (SELECT 'Blueberry pancakes' as Breakfast, 'Egg salad sandwich' as Lunch, 'Potato dumplings' as Dinner UNION ALL\n  SELECT 'Potato pancakes', 'Toasted cheese sandwich', 'Beef stroganoff' UNION ALL\n  SELECT 'Ham scramble', 'Steak avocado salad', 'Tomato pasta' UNION ALL\n  SELECT 'Avocado toast', 'Tomato soup', 'Blueberry salmon' UNION ALL\n  SELECT 'Corned beef hash', 'Lentil potato soup', 'Glazed ham')\nSELECT * FROM Recipes;\n\n/*--------------------+-------------------------+------------------+\n | Breakfast          | Lunch                   | Dinner           |\n +--------------------+-------------------------+------------------+\n | Blueberry pancakes | Egg salad sandwich      | Potato dumplings |\n | Potato pancakes    | Toasted cheese sandwich | Beef stroganoff  |\n | Ham scramble       | Steak avocado salad     | Tomato pasta     |\n | Avocado toast      | Tomato soup             | Blueberry salmon |\n | Corned beef hash   | Lentil potato soup      | Glazed ham       |\n +--------------------+-------------------------+------------------*/",
     "Adapted (not in the official docs): corrected the misspelled result values to match the `WITH Recipes` setup.\n\n```sql\nWITH Recipes AS\n (SELECT 'Blueberry pancakes' as Breakfast, 'Egg salad sandwich' as Lunch, 'Potato dumplings' as Dinner UNION ALL\n  SELECT 'Potato pancakes', 'Toasted cheese sandwich', 'Beef stroganoff' UNION ALL\n  SELECT 'Ham scramble', 'Steak avocado salad', 'Tomato pasta' UNION ALL\n  SELECT 'Avocado toast', 'Tomato soup', 'Blueberry salmon' UNION ALL\n  SELECT 'Corned beef hash', 'Lentil potato soup', 'Glazed ham')\nSELECT * FROM Recipes;\n\n/*--------------------+-------------------------+------------------+\n | Breakfast          | Lunch                   | Dinner           |\n +--------------------+-------------------------+------------------+\n | Blueberry pancakes | Egg salad sandwich      | Potato dumplings |\n | Potato pancakes    | Toasted cheese sandwich | Beef stroganoff  |\n | Ham scramble       | Steak avocado salad     | Tomato pasta     |\n | Avocado toast      | Tomato soup             | Blueberry salmon |\n | Corned beef hash   | Lentil potato soup      | Glazed ham       |\n +--------------------+-------------------------+------------------*/",
     None),
    ('googlesql-functions/string_functions-1.md',
     "```sql\nSELECT * FROM Recipes WHERE CONTAINS_SUBSTR(Recipes, 'toast');\n\n/*-------------------+-------------------------+------------------+\n | Breakfast         | Lunch                   | Dinner           |\n +-------------------+-------------------------+------------------+\n | Potato pancakes   | Toasted cheese sandwich | Beef stroganoff  |\n | Avocado toast     | Tomato soup             | Blueberry salmon |\n +-------------------+-------------------------+------------------*/",
     "Adapted (not in the official docs): corrected the misspelled result values to match the `WITH Recipes` setup.\n\n```sql\nSELECT * FROM Recipes WHERE CONTAINS_SUBSTR(Recipes, 'toast');\n\n/*-------------------+-------------------------+------------------+\n | Breakfast         | Lunch                   | Dinner           |\n +-------------------+-------------------------+------------------+\n | Potato pancakes   | Toasted cheese sandwich | Beef stroganoff  |\n | Avocado toast     | Tomato soup             | Blueberry salmon |\n +-------------------+-------------------------+------------------*/",
     None),
    ('googlesql-functions/string_functions-1.md',
     "```sql\nSELECT * FROM Recipes WHERE CONTAINS_SUBSTR((Lunch, Dinner), 'potato');\n\n/*--------------------+-------------------------+------------------+\n | Breakfast          | Lunch                   | Dinner           |\n +--------------------+-------------------------+------------------+\n | Blueberry pancakes | Egg salad sandwich      | Potato dumplings |\n | Corned beef hash   | Lentil potato soup      | Glazed ham       |\n +--------------------+-------------------------+------------------*/",
     "Adapted (not in the official docs): corrected the misspelled result values to match the `WITH Recipes` setup.\n\n```sql\nSELECT * FROM Recipes WHERE CONTAINS_SUBSTR((Lunch, Dinner), 'potato');\n\n/*--------------------+-------------------------+------------------+\n | Breakfast          | Lunch                   | Dinner           |\n +--------------------+-------------------------+------------------+\n | Blueberry pancakes | Egg salad sandwich      | Potato dumplings |\n | Corned beef hash   | Lentil potato soup      | Glazed ham       |\n +--------------------+-------------------------+------------------*/",
     None),
    ('googlesql-functions/range-functions.md',
     "```sql\nSELECT GENERATE_RANGE_ARRAY(\n  RANGE(DATE '2020-01-01', DATE '2020-01-06'),\n  INTERVAL 1 DAY) AS results;\n\n/*----------------------------+\n | results                    |\n +----------------------------+\n | [                          |\n |  [2020-01-01, 2020-01-02), |\n |  [2020-01-02, 2020-01-03), |\n |  [2020-01-03, 2020-01-04), |\n |  [2020-01-04, 2020-01-05), |\n |  [2020-01-05, 2020-01-06)  |\n | ]                          |",
     "Adapted (not in the official docs): removed the trailing comma after the last subrange in the result.\n\n```sql\nSELECT GENERATE_RANGE_ARRAY(\n  RANGE(DATE '2020-01-01', DATE '2020-01-06'),\n  INTERVAL 1 DAY) AS results;\n\n/*----------------------------+\n | results                    |\n +----------------------------+\n | [                          |\n |  [2020-01-01, 2020-01-02), |\n |  [2020-01-02, 2020-01-03), |\n |  [2020-01-03, 2020-01-04), |\n |  [2020-01-04, 2020-01-05), |\n |  [2020-01-05, 2020-01-06)  |\n | ]                          |",
     None),
    ('graph-gql/query-statements.md',
     '```sql\nGRAPH graph_db.FinGraph\nMATCH (:Account)-[:Transfers]->(account:Account)\nRETURN account, COUNT(*) AS num_incoming_transfers\nGROUP BY account\n\nNEXT\n\nMATCH (account:Account)<-[:Owns]-(owner:Person)\nRETURN\n  account.id AS account_id, owner.name AS owner_name,\n  num_incoming_transfers\n\n/*--------------------------------------------------+\n | account_id | owner_name | num_incoming_transfers |\n +--------------------------------------------------+\n | 7          | Alex       | 1                      |\n | 20         | Dana       | 1                      |\n | 16         | Lee        | 3                      |',
     "Adapted (not in the official docs): corrected Lee's `account_id` in the result from 6 to 16.\n\n```sql\nGRAPH graph_db.FinGraph\nMATCH (:Account)-[:Transfers]->(account:Account)\nRETURN account, COUNT(*) AS num_incoming_transfers\nGROUP BY account\n\nNEXT\n\nMATCH (account:Account)<-[:Owns]-(owner:Person)\nRETURN\n  account.id AS account_id, owner.name AS owner_name,\n  num_incoming_transfers\n\n/*--------------------------------------------------+\n | account_id | owner_name | num_incoming_transfers |\n +--------------------------------------------------+\n | 7          | Alex       | 1                      |\n | 20         | Dana       | 1                      |\n | 16         | Lee        | 3                      |",
     None),
    ('googlesql-functions/text-analysis-functions.md',
     'that represents the minimum number of times a term must appear in a\n  tokenized document to be included in the dictionary. So, if this value is\n  `3`, a term must appear at least three times in the tokenized document to\n  be added to the dictionary.',
     'that represents the minimum number of tokenized documents a term must\n  appear in to be included in the dictionary. So, if this value is\n  `3`, a term must appear in at least three tokenized documents to\n  be added to the dictionary.',
     '- Corrected from the official docs: the `frequency_threshold` definition says it is the minimum number of times a term must appear in a tokenized document. The `TF_IDF(f, 3, 2)` example on this page includes `I` and `like`, which appear only once in each document but in two documents each, and the `ML.TF_IDF` page (`bigqueryml-sql/tf-idf.md`) defines the same argument as the minimum number of documents a term must appear in. The definition is changed to count documents.'),
    ('googlesql-functions/text-analysis-functions.md',
     'terms that appear at\nleast twice in a set of tokenized documents. In this example,',
     'terms that appear in at\nleast two of a set of tokenized documents. In this example,',
     '- Corrected from the official docs: the first `TF_IDF` example says the terms appear "at least twice"; because `frequency_threshold` counts documents, it is changed to "in at least two of a set" of tokenized documents.'),
    ('googlesql-functions/string_functions-1.md',
     "the result is padded with trailing zeros. The value isn't truncated even if the result is longer.",
     "the result is padded with leading zeros. The value isn't truncated even if the result is longer.",
     "- Corrected from the official docs: the precision row says integer values shorter than the precision are padded with trailing zeros. They are padded on the left: the GoogleSQL compliance tests (google/zetasql commit 762ca7a16f2b, `googlesql/compliance/functions_testlib_format_integral.cc`) expect `FORMAT('%.3d', 5)` to return `005` and `FORMAT('%.4X', 1)` to return `0001`, as in C `printf`. The text is changed to leading zeros."),
    ('googlesql-functions/string_functions-1.md',
     'For integer specifiers \\`%d\\`, \\`%i\\`, \\`%o\\`, \\`%u\\`, \\`%x\\`, and \\`%X\\`:',
     'For integer specifiers \\`%d\\`, \\`%i\\`, \\`%o\\`, \\`%x\\`, and \\`%X\\`:',
     '- Corrected from the official docs: the precision row lists `%u`, `%a` and `%A`, which are not in the Format specifiers table on this page; the same section says an invalid format specifier produces an error. The three specifiers are removed from the row.'),
    ('googlesql-functions/string_functions-1.md',
     'For specifiers \\`%a\\`, \\`%A\\`, \\`%e\\`, \\`%E\\`, \\`%f\\`, and \\`%F\\`:',
     'For specifiers \\`%e\\`, \\`%E\\`, \\`%f\\`, and \\`%F\\`:',
     None),
    ('googlesql-functions/string_functions-2.md',
     "```sql\nSELECT\n  TRIM('abaW̊', 'Y̊') AS a,\n  TRIM('W̊aba', 'Y̊') AS b,\n  TRIM('abaŪ̊', 'Y̊') AS c,\n  TRIM('Ū̊aba', 'Y̊') AS d\n\n/*------+------+------+------+\n | a    | b    | c    | d    |\n +------+------+------+------+\n | abaW | W̊aba | abaŪ | Ūaba |\n +------+------+------+------*/\n",
     "Adapted (not in the official docs): kept the combining ring above (U+030A) after the leading `Ū` in the result of column `d`.\n\n```sql\nSELECT\n  TRIM('abaW̊', 'Y̊') AS a,\n  TRIM('W̊aba', 'Y̊') AS b,\n  TRIM('abaŪ̊', 'Y̊') AS c,\n  TRIM('Ū̊aba', 'Y̊') AS d\n\n/*------+------+------+------+\n | a    | b    | c    | d    |\n +------+------+------+------+\n | abaW | W̊aba | abaŪ | Ū̊aba |\n +------+------+------+------*/\n",
     "- Corrected from the official docs: in the combining-mark `TRIM` example, column `d` trims `'Ū̊aba'` (U+016A, then U+030A, then `aba`) with the set `'Y̊'`. The first character `Ū` is not in the set, so nothing is removed from the start, and the last character `a` is not in the set either; the published result `Ūaba` drops the U+030A inside the string. Column `b` of the same example keeps the ring in `W̊aba` for the same reason. The result is changed to `Ū̊aba`."),
    ('googlesql-functions/string_functions-1.md',
     None,
     None,
     '- Caution: the example writes non-ASCII characters directly inside a bytes literal (`b\'абвгд\'`). A bytes literal holds the UTF-8 bytes of its source text: the GoogleSQL parser accepts any bytes in a bytes literal and checks UTF-8 only in string literals (google/zetasql commit 762ca7a16f2b, `googlesql/parser/testdata/literals_structurally_invalid.test`, case "Structurally invalid bytes string is OK."), which matches the published result. `CAST(\'абвгд\' AS BYTES)` produces the same value without depending on how the query text is encoded.'),
    ('googlesql-functions/string_functions-2.md',
     None,
     None,
     '- Caution: the example writes non-ASCII characters directly inside a bytes literal (`b\'Ā\'`). A bytes literal holds the UTF-8 bytes of its source text: the GoogleSQL parser accepts any bytes in a bytes literal and checks UTF-8 only in string literals (google/zetasql commit 762ca7a16f2b, `googlesql/parser/testdata/literals_structurally_invalid.test`, case "Structurally invalid bytes string is OK."), which matches the published result. `CAST(\'Ā\' AS BYTES)` produces the same value without depending on how the query text is encoded.'),
    ('googlesql-functions/window-function-calls.md',
     None,
     None,
     "- Conflicting official statements: the `argument_list` description says the `DISTINCT` clause can't be used with the `OVER` clause, but the `COUNT` and `SUM` sections of the aggregate functions page (`aggregate_functions.md`) show `[ DISTINCT ]` together with `[ OVER over_clause ]` in their syntax and give the examples `COUNT(DISTINCT x) OVER (PARTITION BY MOD(x, 3))` and `SUM(DISTINCT x) OVER (PARTITION BY MOD(x, 3))` with results. Whether `DISTINCT` is allowed with `OVER` therefore depends on the function, and the official pages don't say which window specifications (`ORDER BY`, window frame) it can be combined with; check the syntax block of the specific function."),
    ('googlesql-functions/aggregate-function-calls.md',
     None,
     None,
     "- Conflicting official statements: the `OVER` description says aggregate function clauses such as `DISTINCT` aren't supported when the `OVER` clause is used, but the `COUNT` and `SUM` sections of the aggregate functions page (`aggregate_functions.md`) show `[ DISTINCT ]` together with `[ OVER over_clause ]` in their syntax and give the examples `COUNT(DISTINCT x) OVER (PARTITION BY MOD(x, 3))` and `SUM(DISTINCT x) OVER (PARTITION BY MOD(x, 3))` with results. Whether `DISTINCT` is allowed with `OVER` therefore depends on the function, and the official pages don't say which window specifications (`ORDER BY`, window frame) it can be combined with; check the syntax block of the specific function."),
    ('googlesql-functions/timestamp_functions.md',
     '- If `part` is `DATE`, the function returns a `DATE` object.\n\n**Examples**',
     '- If `part` is `DATE`, the function returns a `DATE` object.\n- If `part` is `DATETIME`, the function returns a `DATETIME` object.\n- If `part` is `TIME`, the function returns a `TIME` object.\n\n**Examples**',
     '- Corrected from the official docs: the return type says `EXTRACT` returns `INT64` except for `DATE`, although `DATETIME` and `TIME` are listed as allowed parts. The GoogleSQL reference implementation (google/zetasql commit 762ca7a16f2b, `googlesql/common/builtin_function_internal_2.cc`) registers `$extract_datetime` as `DATETIME` from `TIMESTAMP` and `$extract_time` as `TIME` from `TIMESTAMP`, and the datetime functions page states that `EXTRACT` with `TIME` returns a `TIME` object. The two cases are added.'),
    ('googlesql-functions/timestamp_functions.md',
     '```sql\nSELECT\n  TIMESTAMP("2007-12-31 12:00:00+00") AS timestamp_value,\n  EXTRACT(ISOYEAR FROM TIMESTAMP("2007-12-31 12:00:00+00")) AS isoyear,\n  EXTRACT(ISOWEEK FROM TIMESTAMP("2007-12-31 12:00:00+00")) AS isoweek,\n  EXTRACT(YEAR FROM TIMESTAMP("2007-12-31 12:00:00+00")) AS year,\n  EXTRACT(WEEK FROM TIMESTAMP("2007-12-31 12:00:00+00")) AS week\n\n-- Display of results may differ, depending upon the environment and time zone\n-- where this query was executed.\n/*---------+---------+------+------+\n | isoyear | isoweek | year | week |\n +---------+---------+------+------+\n | 2008    | 1       | 2007 | 52    |\n +---------+---------+------+------*/\n',
     'Adapted (not in the official docs): removed the `timestamp_value` select item, which the result table doesn\'t show.\n\n```sql\nSELECT\n  EXTRACT(ISOYEAR FROM TIMESTAMP("2007-12-31 12:00:00+00")) AS isoyear,\n  EXTRACT(ISOWEEK FROM TIMESTAMP("2007-12-31 12:00:00+00")) AS isoweek,\n  EXTRACT(YEAR FROM TIMESTAMP("2007-12-31 12:00:00+00")) AS year,\n  EXTRACT(WEEK FROM TIMESTAMP("2007-12-31 12:00:00+00")) AS week\n\n-- Display of results may differ, depending upon the environment and time zone\n-- where this query was executed.\n/*---------+---------+------+------+\n | isoyear | isoweek | year | week |\n +---------+---------+------+------+\n | 2008    | 1       | 2007 | 52    |\n +---------+---------+------+------*/\n',
     '- Corrected from the official docs: in the `EXTRACT` example for 2007-12-31, the query selects `timestamp_value` as its first column, but the result table shows only `isoyear`, `isoweek`, `year` and `week`. The `timestamp_value` select item is removed so that the query matches its result.'),
    ('googlesql-functions/timestamp_functions.md',
     '```sql\nSELECT\n  TIMESTAMP("2009-01-01 12:00:00+00") AS timestamp_value,\n  EXTRACT(ISOYEAR FROM TIMESTAMP("2009-01-01 12:00:00+00")) AS isoyear,\n  EXTRACT(ISOWEEK FROM TIMESTAMP("2009-01-01 12:00:00+00")) AS isoweek,\n  EXTRACT(YEAR FROM TIMESTAMP("2009-01-01 12:00:00+00")) AS year,\n  EXTRACT(WEEK FROM TIMESTAMP("2009-01-01 12:00:00+00")) AS week\n\n-- Display of results may differ, depending upon the environment and time zone\n-- where this query was executed.\n/*---------+---------+------+------+\n | isoyear | isoweek | year | week |\n +---------+---------+------+------+\n | 2009    | 1       | 2009 | 0    |\n +---------+---------+------+------*/\n',
     'Adapted (not in the official docs): removed the `timestamp_value` select item, which the result table doesn\'t show.\n\n```sql\nSELECT\n  EXTRACT(ISOYEAR FROM TIMESTAMP("2009-01-01 12:00:00+00")) AS isoyear,\n  EXTRACT(ISOWEEK FROM TIMESTAMP("2009-01-01 12:00:00+00")) AS isoweek,\n  EXTRACT(YEAR FROM TIMESTAMP("2009-01-01 12:00:00+00")) AS year,\n  EXTRACT(WEEK FROM TIMESTAMP("2009-01-01 12:00:00+00")) AS week\n\n-- Display of results may differ, depending upon the environment and time zone\n-- where this query was executed.\n/*---------+---------+------+------+\n | isoyear | isoweek | year | week |\n +---------+---------+------+------+\n | 2009    | 1       | 2009 | 0    |\n +---------+---------+------+------*/\n',
     '- Corrected from the official docs: in the `EXTRACT` example for 2009-01-01, the query selects `timestamp_value` as its first column, but the result table shows only `isoyear`, `isoweek`, `year` and `week`. The `timestamp_value` select item is removed so that the query matches its result.'),
    ('googlesql-functions/timestamp_functions.md',
     '```sql\nSELECT\n  TIMESTAMP("2009-12-31 12:00:00+00") AS timestamp_value,\n  EXTRACT(ISOYEAR FROM TIMESTAMP("2009-12-31 12:00:00+00")) AS isoyear,\n  EXTRACT(ISOWEEK FROM TIMESTAMP("2009-12-31 12:00:00+00")) AS isoweek,\n  EXTRACT(YEAR FROM TIMESTAMP("2009-12-31 12:00:00+00")) AS year,\n  EXTRACT(WEEK FROM TIMESTAMP("2009-12-31 12:00:00+00")) AS week\n\n-- Display of results may differ, depending upon the environment and time zone\n-- where this query was executed.\n/*---------+---------+------+------+\n | isoyear | isoweek | year | week |\n +---------+---------+------+------+\n | 2009    | 53      | 2009 | 52   |\n +---------+---------+------+------*/\n',
     'Adapted (not in the official docs): removed the `timestamp_value` select item, which the result table doesn\'t show.\n\n```sql\nSELECT\n  EXTRACT(ISOYEAR FROM TIMESTAMP("2009-12-31 12:00:00+00")) AS isoyear,\n  EXTRACT(ISOWEEK FROM TIMESTAMP("2009-12-31 12:00:00+00")) AS isoweek,\n  EXTRACT(YEAR FROM TIMESTAMP("2009-12-31 12:00:00+00")) AS year,\n  EXTRACT(WEEK FROM TIMESTAMP("2009-12-31 12:00:00+00")) AS week\n\n-- Display of results may differ, depending upon the environment and time zone\n-- where this query was executed.\n/*---------+---------+------+------+\n | isoyear | isoweek | year | week |\n +---------+---------+------+------+\n | 2009    | 53      | 2009 | 52   |\n +---------+---------+------+------*/\n',
     '- Corrected from the official docs: in the `EXTRACT` example for 2009-12-31, the query selects `timestamp_value` as its first column, but the result table shows only `isoyear`, `isoweek`, `year` and `week`. The `timestamp_value` select item is removed so that the query matches its result.'),
    ('googlesql-functions/timestamp_functions.md',
     '```sql\nSELECT\n  TIMESTAMP("2017-01-02 12:00:00+00") AS timestamp_value,\n  EXTRACT(ISOYEAR FROM TIMESTAMP("2017-01-02 12:00:00+00")) AS isoyear,\n  EXTRACT(ISOWEEK FROM TIMESTAMP("2017-01-02 12:00:00+00")) AS isoweek,\n  EXTRACT(YEAR FROM TIMESTAMP("2017-01-02 12:00:00+00")) AS year,\n  EXTRACT(WEEK FROM TIMESTAMP("2017-01-02 12:00:00+00")) AS week\n\n-- Display of results may differ, depending upon the environment and time zone\n-- where this query was executed.\n/*---------+---------+------+------+\n | isoyear | isoweek | year | week |\n +---------+---------+------+------+\n | 2017    | 1       | 2017 | 1    |\n +---------+---------+------+------*/\n',
     'Adapted (not in the official docs): removed the `timestamp_value` select item, which the result table doesn\'t show.\n\n```sql\nSELECT\n  EXTRACT(ISOYEAR FROM TIMESTAMP("2017-01-02 12:00:00+00")) AS isoyear,\n  EXTRACT(ISOWEEK FROM TIMESTAMP("2017-01-02 12:00:00+00")) AS isoweek,\n  EXTRACT(YEAR FROM TIMESTAMP("2017-01-02 12:00:00+00")) AS year,\n  EXTRACT(WEEK FROM TIMESTAMP("2017-01-02 12:00:00+00")) AS week\n\n-- Display of results may differ, depending upon the environment and time zone\n-- where this query was executed.\n/*---------+---------+------+------+\n | isoyear | isoweek | year | week |\n +---------+---------+------+------+\n | 2017    | 1       | 2017 | 1    |\n +---------+---------+------+------*/\n',
     '- Corrected from the official docs: in the `EXTRACT` example for 2017-01-02, the query selects `timestamp_value` as its first column, but the result table shows only `isoyear`, `isoweek`, `year` and `week`. The `timestamp_value` select item is removed so that the query matches its result.'),
    ('googlesql-functions/timestamp_functions.md',
     '```sql\nSELECT\n  TIMESTAMP("2017-05-26 12:00:00+00") AS timestamp_value,\n  EXTRACT(ISOYEAR FROM TIMESTAMP("2017-05-26 12:00:00+00")) AS isoyear,\n  EXTRACT(ISOWEEK FROM TIMESTAMP("2017-05-26 12:00:00+00")) AS isoweek,\n  EXTRACT(YEAR FROM TIMESTAMP("2017-05-26 12:00:00+00")) AS year,\n  EXTRACT(WEEK FROM TIMESTAMP("2017-05-26 12:00:00+00")) AS week\n\n-- Display of results may differ, depending upon the environment and time zone\n-- where this query was executed.\n/*---------+---------+------+------+\n | isoyear | isoweek | year | week |\n +---------+---------+------+------+\n | 2017    | 21      | 2017 | 21   |\n +---------+---------+------+------*/\n',
     'Adapted (not in the official docs): removed the `timestamp_value` select item, which the result table doesn\'t show.\n\n```sql\nSELECT\n  EXTRACT(ISOYEAR FROM TIMESTAMP("2017-05-26 12:00:00+00")) AS isoyear,\n  EXTRACT(ISOWEEK FROM TIMESTAMP("2017-05-26 12:00:00+00")) AS isoweek,\n  EXTRACT(YEAR FROM TIMESTAMP("2017-05-26 12:00:00+00")) AS year,\n  EXTRACT(WEEK FROM TIMESTAMP("2017-05-26 12:00:00+00")) AS week\n\n-- Display of results may differ, depending upon the environment and time zone\n-- where this query was executed.\n/*---------+---------+------+------+\n | isoyear | isoweek | year | week |\n +---------+---------+------+------+\n | 2017    | 21      | 2017 | 21   |\n +---------+---------+------+------*/\n',
     '- Corrected from the official docs: in the `EXTRACT` example for 2017-05-26, the query selects `timestamp_value` as its first column, but the result table shows only `isoyear`, `isoweek`, `year` and `week`. The `timestamp_value` select item is removed so that the query matches its result.'),
    ('googlesql-syntax/collation-concepts.md',
     "```sql\n-- Assume there's a table with this column declaration:\nCREATE TABLE table_a\n(\n    col_a STRING COLLATE 'und:ci',\n    col_b STRING COLLATE '',\n    col_c STRING,\n    col_d STRING COLLATE 'und:ci'\n);\n\n-- This runs. Column 'b' has a collation specification and the\n-- column 'c' doesn't.\nSELECT STARTS_WITH(col_b_expression, col_c_expression)\nFROM table_a;\n\n-- This runs. Column 'a' and 'd' have the same collation specification.\nSELECT STARTS_WITH(col_a_expression, col_d_expression)\nFROM table_a;\n\n-- This runs. Even though column 'a' and 'b' have different\n-- collation specifications, column 'b' is considered the default collation\n-- because it's assigned to an empty collation specification.\nSELECT STARTS_WITH(col_a_expression, col_b_expression)\nFROM table_a;\n\n-- This works. Even though column 'a' and 'b' have different\n-- collation specifications, column 'b' is updated to use the same\n-- collation specification as column 'a'.\nSELECT STARTS_WITH(col_a_expression, COLLATE(col_b_expression, 'und:ci'))\nFROM table_a;\n\n-- This runs. Column 'c' doesn't have a collation specification, so it uses the\n-- collation specification of column 'd'.\nSELECT STARTS_WITH(col_c_expression, col_d_expression)\nFROM table_a;\n",
     "Adapted (not in the official docs): replaced the `col_a_expression` to `col_d_expression` placeholders with the column names `col_a` to `col_d` defined by the `CREATE TABLE` statement.\n\n```sql\n-- Assume there's a table with this column declaration:\nCREATE TABLE table_a\n(\n    col_a STRING COLLATE 'und:ci',\n    col_b STRING COLLATE '',\n    col_c STRING,\n    col_d STRING COLLATE 'und:ci'\n);\n\n-- This runs. Column 'b' has a collation specification and the\n-- column 'c' doesn't.\nSELECT STARTS_WITH(col_b, col_c)\nFROM table_a;\n\n-- This runs. Column 'a' and 'd' have the same collation specification.\nSELECT STARTS_WITH(col_a, col_d)\nFROM table_a;\n\n-- This runs. Even though column 'a' and 'b' have different\n-- collation specifications, column 'b' is considered the default collation\n-- because it's assigned to an empty collation specification.\nSELECT STARTS_WITH(col_a, col_b)\nFROM table_a;\n\n-- This works. Even though column 'a' and 'b' have different\n-- collation specifications, column 'b' is updated to use the same\n-- collation specification as column 'a'.\nSELECT STARTS_WITH(col_a, COLLATE(col_b, 'und:ci'))\nFROM table_a;\n\n-- This runs. Column 'c' doesn't have a collation specification, so it uses the\n-- collation specification of column 'd'.\nSELECT STARTS_WITH(col_c, col_d)\nFROM table_a;\n",
     "- Corrected from the official docs: the collation example defines `table_a` with the columns `col_a`, `col_b`, `col_c` and `col_d`, but its five `STARTS_WITH` queries, each described as running, refer to `col_a_expression`, `col_b_expression`, `col_c_expression` and `col_d_expression`, which the table doesn't have. They are replaced with the defined column names."),
    ('googlesql-syntax/data-definition-language-2.md',
     '```googlesql\nCREATE OR REPLACE EXTERNAL TABLE mydataset.newtable (x INT64, y STRING, z BOOL)\n  WITH CONNECTION myconnection\n  OPTIONS(\n    format ="PARQUET",\n    max_staleness = STALENESS_INTERVAL,\n    metadata_cache_mode = \'AUTOMATIC\');\n',
     'Adapted (not in the official docs): added the required `uris` option with the example value `[\'gs://bucket/path1/*\']` from the `uris` row of the option table.\n\n```googlesql\nCREATE OR REPLACE EXTERNAL TABLE mydataset.newtable (x INT64, y STRING, z BOOL)\n  WITH CONNECTION myconnection\n  OPTIONS(\n    format ="PARQUET",\n    uris = [\'gs://bucket/path1/*\'],\n    max_staleness = STALENESS_INTERVAL,\n    metadata_cache_mode = \'AUTOMATIC\');\n',
     "- Corrected from the official docs: the BigLake table example sets only `format`, `max_staleness` and `metadata_cache_mode`, but the `external_table_option_list` section says the `format` and `uris` options are required. A `uris` option is added, using `['gs://bucket/path1/*']`, one of the valid values shown in the `uris` row of the option table; replace it with the location of your data."),
    ('googlesql-syntax/data-definition-language-2.md',
     '```googlesql\nCREATE AGGREGATE FUNCTION myProject.myDataset.ScaledSum(\n  dividend FLOAT64,\n  divisor FLOAT64 NOT AGGREGATE)\nRETURNS FLOAT64\nAS (\n  SUM(dividend) / divisor\n);\n\n-- Call the SQL UDAF.\nSELECT ScaledSum(col1, 2) AS scaled_sum\nFROM (\n  SELECT 1 AS col1 UNION ALL\n  SELECT 3 AS col1 UNION ALL\n  SELECT 5 AS col1\n);\n\n/*------------*\n | scaled_sum |\n +------------+\n | 4.5        |\n *------------*/\n',
     'Adapted (not in the official docs): qualified the call to the persistent UDAF with its project and dataset.\n\n```googlesql\nCREATE AGGREGATE FUNCTION myProject.myDataset.ScaledSum(\n  dividend FLOAT64,\n  divisor FLOAT64 NOT AGGREGATE)\nRETURNS FLOAT64\nAS (\n  SUM(dividend) / divisor\n);\n\n-- Call the SQL UDAF.\nSELECT myProject.myDataset.ScaledSum(col1, 2) AS scaled_sum\nFROM (\n  SELECT 1 AS col1 UNION ALL\n  SELECT 3 AS col1 UNION ALL\n  SELECT 5 AS col1\n);\n\n/*------------*\n | scaled_sum |\n +------------+\n | 4.5        |\n *------------*/\n',
     '- Corrected from the official docs: the SQL UDAF example creates the persistent function `myProject.myDataset.ScaledSum` but calls it as `ScaledSum(col1, 2)`. The BigQuery guide to user-defined aggregate functions (https://docs.cloud.google.com/bigquery/docs/user-defined-aggregates#call-udaf-persist, retrieved 2026-11-20) says that you must include the dataset in the function path when you call a persistent UDAF, and calls `my_project.my_dataset.WeightedAverage(...)`. The call is qualified the same way.'),
    ('googlesql-syntax/data-definition-language-2.md',
     'first invocation, and then the return value of the previous call to\n    `aggregate` thereafter.',
     'first invocation, and then the state updated by the previous call to\n    `aggregate` thereafter.',
     '- Corrected from the official docs: the `state` parameter of `aggregate` was described as the return value of the previous call to `aggregate`, and the final aggregation state as returned by `merge` or `aggregate`, although the same section says that `aggregate` and `merge` don\'t return a value and update the state instead (the user-defined aggregates guide says the same and refers to the value "left in the `state` argument after the `aggregate` or `merge` function is called"). Both sentences now describe the updated state.'),
    ('googlesql-syntax/data-definition-language-2.md',
     'The final aggregation state is returned by the `merge` function',
     'The final aggregation state is the state updated by the `merge` function',
     None),
    ('googlesql-syntax/data-definition-language-2.md',
     None,
     None,
     '- Caution: in the `WeightedAverage` JavaScript UDAF example, `initialState` puts `initialSum` into `sum`, and `merge` adds the `sum` of each partial state. The `merge` description on this page says the engine calls it only when it aggregates sections of the data in parallel, so when it does, `initialSum` is counted once per partial aggregation and the result depends on how the data is split. To add the initial value exactly once, start `sum` at `0` in `initialState` and add the non-aggregate parameter in `finalize`, which receives it as `nonAggregateParam`.'),
    ('googlesql-syntax/dml-syntax.md',
     "```sql\nUPDATE dataset.DetailedInventory\nSET comments = ARRAY(\n  SELECT comment FROM UNNEST(comments) AS comment\n  UNION ALL\n  SELECT (CAST('2016-01-01' AS DATE), 'comment2')\n)\nWHERE true\n\nSELECT product, comments FROM dataset.DetailedInventory\n",
     "Adapted (not in the official docs): ended the `UPDATE` and `SELECT` statements with semicolons.\n\n```sql\nUPDATE dataset.DetailedInventory\nSET comments = ARRAY(\n  SELECT comment FROM UNNEST(comments) AS comment\n  UNION ALL\n  SELECT (CAST('2016-01-01' AS DATE), 'comment2')\n)\nWHERE true;\n\nSELECT product, comments FROM dataset.DetailedInventory;\n",
     "- Corrected from the official docs: the example that appends a second `comments` entry runs an `UPDATE` statement and then a `SELECT` statement in one block without a semicolon between them, so the block doesn't parse as a multi-statement query. Semicolons are added after both statements."),
    ('googlesql-syntax/data-types.md',
     "```sql\nSELECT TIMESTAMP '2014-09-27T12:30:00.45Z'\nSELECT TIMESTAMP '2014-09-27 12:30:00.45z'\nSELECT TIMESTAMP '2014-09-27T12:30:00.45 Etc/UTC'\n",
     "Adapted (not in the official docs): ended each `SELECT` statement with a semicolon.\n\n```sql\nSELECT TIMESTAMP '2014-09-27T12:30:00.45Z';\nSELECT TIMESTAMP '2014-09-27 12:30:00.45z';\nSELECT TIMESTAMP '2014-09-27T12:30:00.45 Etc/UTC';\n",
     "- Corrected from the official docs: the `Z` suffix and `Etc/UTC` example lists three `SELECT` statements in one block without semicolons between them, so the block doesn't run as written. A semicolon is added after each statement."),
    ('googlesql-syntax/export-statements.md',
     None,
     None,
     "- Conflicting official statements: the `connection_name` argument says that connections aren't required to export to Google Cloud services and describes the connection only as holding Amazon S3 credentials, but the AlloyDB example on this page uses `WITH CONNECTION`. The BigQuery guide to exporting data to AlloyDB (https://docs.cloud.google.com/bigquery/docs/export-to-alloydb, retrieved 2026-11-20) lists creating a BigQuery connection to the AlloyDB instance as a prerequisite and says that only username and password authentication through a BigQuery connection is supported, so an export to AlloyDB needs `WITH CONNECTION`. The Amazon S3 export example on this page also uses `WITH CONNECTION`."),
    ('googlesql-syntax/lexical.md',
     '```sql\nJSON \'\n{\n  "id": 10,\n  "type": "fruit",\n  "name": "apple",\n  "on_menu": true,\n  "recipes":\n    {\n      "salads":\n      [\n        { "id": 2001, "type": "Walnut Apple Salad" },\n        { "id": 2002, "type": "Apple Spinach Salad" }\n      ],\n      "desserts":\n      [\n        { "id": 3001, "type": "Apple Pie" },\n        { "id": 3002, "type": "Apple Scones" },\n        { "id": 3003, "type": "Apple Crumble" }\n      ]\n    }\n}\n\'\n',
     'Adapted (not in the official docs): enclosed the multi-line JSON literal in triple quotes.\n\n```sql\nJSON \'\'\'\n{\n  "id": 10,\n  "type": "fruit",\n  "name": "apple",\n  "on_menu": true,\n  "recipes":\n    {\n      "salads":\n      [\n        { "id": 2001, "type": "Walnut Apple Salad" },\n        { "id": 2002, "type": "Apple Spinach Salad" }\n      ],\n      "desserts":\n      [\n        { "id": 3001, "type": "Apple Pie" },\n        { "id": 3002, "type": "Apple Scones" },\n        { "id": 3003, "type": "Apple Crumble" }\n      ]\n    }\n}\n\'\'\'\n',
     '- Corrected from the official docs: the JSON literal example encloses a multi-line JSON value in single quotes, but the quoted-string row of the "Formats for quoted literals" table on this page says that quoted strings can\'t contain newlines. The example now uses triple quotes (`\'\'\'`), which the same table says allow embedded newlines.'),
    ('googlesql-syntax/format-elements.md',
     "TIME '01:05:07.16' Output: 016 |",
     "TIME '01:05:07.16' Output: 160 |",
     "- Corrected from the official docs: the `FFn` formatting example shows `016` as the `FF3` output for `TIME '01:05:07.16'`. Three digits of the fractional part `.16` are `160` (`016` would mean `.016`), which matches the parsing table's `FF3` example that turns `.16` into `01:05:07.160`. The output was changed to `160`."),
    ('googlesql-syntax/text-analysis.md',
     '```text\n\'{\n  "token_filters": [\n    "normalizer": {\n      "mode": "ICU_NORMALIZE",\n      "icu_normalize_mode": "NFKD"\n    }\n  ]\n}\'\n',
     'Adapted (not in the official docs): wrapped the filter in `{ }` so the array holds an object.\n\n```text\n\'{\n  "token_filters": [\n    {\n      "normalizer": {\n        "mode": "ICU_NORMALIZE",\n        "icu_normalize_mode": "NFKD"\n      }\n    }\n  ]\n}\'\n',
     None),
    ('information-schema/assignments-changes.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/assignments.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/capacity-commitment-changes.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/capacity-commitments.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/jobs-timeline-by-folder.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/jobs-timeline-by-organization.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/jobs-timeline-by-user.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/jobs-timeline.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/reservation-changes.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/reservation-timeline.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/sessions-by-project.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/sessions-by-user.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/streaming-by-folder.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/streaming-by-organization.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/streaming.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/table-storage-usage-by-folder.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/table-storage-usage-by-organization.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/write-api-by-folder.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/write-api-by-organization.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/write-api.md',
     None,
     None,
     "- Conflicting official statements: the Scope and syntax section says that queries against this view must include a region qualifier, and then that metadata is retrieved from all regions if you don't specify one. The INFORMATION_SCHEMA introduction (https://docs.cloud.google.com/bigquery/docs/information-schema-intro#syntax, retrieved 2026-11-20) says that if neither a region qualifier nor a dataset qualifier is specified, you receive an error. Include a region qualifier when you query this view."),
    ('information-schema/assignments-changes.md',
     "```googlesql\nSELECT\n    reservation_name,\n    assignee_id,\n    assignee_type,\n    job_type\nFROM\n    `region-REGION`.INFORMATION_SCHEMA.ASSIGNMENT_CHANGES\nWHERE\n    reservation_name = RESERVATION_NAME\n    AND change_timestamp < TIMESTAMP\nQUALIFY ROW_NUMBER() OVER(PARTITION BY assignee_id, job_type ORDER BY change_timestamp DESC) = 1\nAND action != 'DELETE';\n",
     "Adapted (not in the official docs): moved the `reservation_name` condition from `WHERE` to `QUALIFY`, so that it is checked after the latest change of each assignment is found, and limited the rows to reservation-selection assignments.\n\n```googlesql\nSELECT\n    reservation_name,\n    assignee_id,\n    assignee_type,\n    job_type\nFROM\n    `region-REGION`.INFORMATION_SCHEMA.ASSIGNMENT_CHANGES\nWHERE\n    change_timestamp < TIMESTAMP\n    AND (assignment_type IS NULL OR assignment_type = 'RESERVATION_SELECTION')\nQUALIFY ROW_NUMBER() OVER(PARTITION BY assignee_id, job_type ORDER BY change_timestamp DESC) = 1\nAND action != 'DELETE'\nAND reservation_name = RESERVATION_NAME;\n",
     '- Corrected from the official docs: the two examples that list the assignments of a reservation at a point in time filter on `reservation_name` in `WHERE`, before `QUALIFY` picks the latest change for each `assignee_id` and `job_type`. If an assignment later moved to another reservation, that later change is filtered out, and the older change in the requested reservation is returned as the latest. The condition is moved to `QUALIFY`, after the latest change is picked. The examples also partition by `assignee_id` and `job_type` only, but the schema says that `job_type` is `JOB_TYPE_UNSPECIFIED` for `SCHEDULING_POLICY` assignments, which exist per project within each reservation, so the policies of one project in two reservations would share one history. The rows are limited to `RESERVATION_SELECTION` assignments, and to `NULL`, which the schema uses for reservation-selection changes made before `assignment_type` was tracked.'),
    ('information-schema/assignments-changes.md',
     "```googlesql\nSELECT\n    reservation_name,\n    assignee_id,\n    assignee_type,\n    job_type\nFROM\n    `region-REGION`.INFORMATION_SCHEMA.ASSIGNMENT_CHANGES\nWHERE\n    reservation_name = RESERVATION_NAME\n    AND change_timestamp < (SELECT creation_time FROM PROJECT_ID.`region-REGION`.INFORMATION_SCHEMA.JOBS WHERE job_id = JOB_ID)\nQUALIFY ROW_NUMBER() OVER(PARTITION BY assignee_id, job_type ORDER BY change_timestamp DESC) = 1\nAND action != 'DELETE';\n",
     "Adapted (not in the official docs): moved the `reservation_name` condition from `WHERE` to `QUALIFY`, so that it is checked after the latest change of each assignment is found, and limited the rows to reservation-selection assignments.\n\n```googlesql\nSELECT\n    reservation_name,\n    assignee_id,\n    assignee_type,\n    job_type\nFROM\n    `region-REGION`.INFORMATION_SCHEMA.ASSIGNMENT_CHANGES\nWHERE\n    change_timestamp < (SELECT creation_time FROM PROJECT_ID.`region-REGION`.INFORMATION_SCHEMA.JOBS WHERE job_id = JOB_ID)\n    AND (assignment_type IS NULL OR assignment_type = 'RESERVATION_SELECTION')\nQUALIFY ROW_NUMBER() OVER(PARTITION BY assignee_id, job_type ORDER BY change_timestamp DESC) = 1\nAND action != 'DELETE'\nAND reservation_name = RESERVATION_NAME;\n",
     None),
    ('information-schema/assignments-changes.md',
     None,
     None,
     "- Caution: those two examples are described as returning active assignments, but `action != 'DELETE'` alone also returns assignments whose latest change has `state` `PENDING`; the schema on this page lists `PENDING` and `ACTIVE`. The page doesn't say whether the change from `PENDING` to `ACTIVE` is recorded as a separate change, so no `state` condition is added to the examples. Check the `state` column of the results."),
    ('information-schema/constraint-column-usage.md',
     '```googlesql\nSELECT *\nFROM PROJECT_ID.DATASET.INFORMATION_SCHEMA.CONSTRAINT_COLUMN_USAGE\nWHERE table_name = TABLE;\n',
     "Adapted (not in the official docs): enclosed the `TABLE` placeholder in quotes, so that the table name is compared as a string.\n\n```googlesql\nSELECT *\nFROM PROJECT_ID.DATASET.INFORMATION_SCHEMA.CONSTRAINT_COLUMN_USAGE\nWHERE table_name = 'TABLE';\n",
     "- Corrected from the official docs: the single-table example compares `table_name` with the unquoted placeholder `TABLE`. `table_name` is a `STRING` column, and an unquoted table name such as `orders` is read as a column name, so the query fails. The placeholder is enclosed in quotes (`'TABLE'`)."),
    ('information-schema/key-column-usage.md',
     '```googlesql\nSELECT *\nFROM PROJECT_ID.DATASET.INFORMATION_SCHEMA.KEY_COLUMN_USAGE\nWHERE table_name = TABLE;\n',
     "Adapted (not in the official docs): enclosed the `TABLE` placeholder in quotes, so that the table name is compared as a string.\n\n```googlesql\nSELECT *\nFROM PROJECT_ID.DATASET.INFORMATION_SCHEMA.KEY_COLUMN_USAGE\nWHERE table_name = 'TABLE';\n",
     "- Corrected from the official docs: the single-table example compares `table_name` with the unquoted placeholder `TABLE`. `table_name` is a `STRING` column, and an unquoted table name such as `orders` is read as a column name, so the query fails. The placeholder is enclosed in quotes (`'TABLE'`)."),
    ('information-schema/table-constraints.md',
     '```googlesql\nSELECT *\nFROM PROJECT_ID.DATASET.INFORMATION_SCHEMA.TABLE_CONSTRAINTS\nWHERE table_name = TABLE;\n',
     "Adapted (not in the official docs): enclosed the `TABLE` placeholder in quotes, so that the table name is compared as a string.\n\n```googlesql\nSELECT *\nFROM PROJECT_ID.DATASET.INFORMATION_SCHEMA.TABLE_CONSTRAINTS\nWHERE table_name = 'TABLE';\n",
     "- Corrected from the official docs: the single-table example compares `table_name` with the unquoted placeholder `TABLE`. `table_name` is a `STRING` column, and an unquoted table name such as `orders` is read as a column name, so the query fails. The placeholder is enclosed in quotes (`'TABLE'`)."),
    ('information-schema/effective-project-options.md',
     None,
     None,
     '- Caution: the Data retention section says that this view contains currently running sessions and the history of sessions completed in the past 180 days. This view holds configuration option values, as its description and schema show, not sessions; the sentence appears to come from a sessions view. The page states no retention period for configuration options.'),
    ('information-schema/organization-options.md',
     None,
     None,
     '- Caution: the Data retention section says that this view contains currently running sessions and the history of sessions completed in the past 180 days. This view holds configuration option values, as its description and schema show, not sessions; the sentence appears to come from a sessions view. The page states no retention period for configuration options.'),
    ('information-schema/project-options.md',
     None,
     None,
     '- Caution: the Data retention section says that this view contains currently running sessions and the history of sessions completed in the past 180 days. This view holds configuration option values, as its description and schema show, not sessions; the sentence appears to come from a sessions view. The page states no retention period for configuration options.'),
    ('information-schema/insights.md',
     None,
     None,
     '- Conflicting official statements: the schema lists `target_resources` and `associated_recommendation_ids` as `STRING`, but the example query uses `UNNEST(associated_recommendation_ids)`, which needs an array, and the example result shows `target_resources` values as arrays such as `["table_resource1"]`. Treat both columns as arrays of strings when you write queries.'),
    ('information-schema/recommendations.md',
     None,
     None,
     '- Conflicting official statements: the schema lists `target_resources` as `STRING`, but the example result shows its values as arrays such as `["project_resource"]`. The `INSIGHTS` view page also queries the similar `associated_recommendation_ids` column with `UNNEST`. Treat `target_resources` and `associated_insight_ids` as arrays of strings when you write queries.'),
    ('information-schema/recommendations-by-org.md',
     None,
     None,
     '- Conflicting official statements: the schema lists `target_resources` and `associated_insight_ids` as `STRING`, but the `RECOMMENDATIONS` view page (recommendations.md) shows `target_resources` values as arrays such as `["project_resource"]`. Treat both columns as arrays of strings when you write queries.'),
    ('information-schema/jobs-timeline-by-folder.md',
     None,
     None,
     '- Conflicting official statements: the scope table gives the resource scope as `Project level`, but the description says that the view contains the jobs submitted in the parent folder of the current project, including its subfolders, and the other `*_BY_FOLDER` views give `Folder that contains the specified project`. The view covers the folder, not only the specified project.'),
    ('information-schema/bi-capacity-changes.md',
     '```sql\nSELECT\n  change_timestamp,\n  size,\n  user_email,\n  preferred_tables\nFROM `my-project-id.region-us`.INFORMATION_SCHEMA.BI_CAPACITY_CHANGES\nWHERE change_timestamp > TIMESTAMP_SUB(CURRENT_DATE(), INTERVAL 7 DAY)\n',
     'Adapted (not in the official docs): replaced `CURRENT_DATE()` with `CURRENT_TIMESTAMP()` as the first argument of `TIMESTAMP_SUB`.\n\n```sql\nSELECT\n  change_timestamp,\n  size,\n  user_email,\n  preferred_tables\nFROM `my-project-id.region-us`.INFORMATION_SCHEMA.BI_CAPACITY_CHANGES\nWHERE change_timestamp > TIMESTAMP_SUB(CURRENT_TIMESTAMP(), INTERVAL 7 DAY)\n',
     "- Corrected from the official docs: the example that gets the changes of the last seven days passes `CURRENT_DATE()`, a `DATE`, to `TIMESTAMP_SUB`, which takes a `TIMESTAMP`. The conversion rules (googlesql-syntax/conversion_rules.md) list `DATETIME` as the only type that `DATE` coerces to, so the call doesn't type-check. The argument is changed to `CURRENT_TIMESTAMP()`."),
    ('information-schema/jobs.md',
     "```googlesql\nWITH job_metadata AS (\n SELECT creation_time, end_time, job_type\n FROM `region-REGION_NAME`.INFORMATION_SCHEMA.JOBS_BY_PROJECT\n WHERE job_id = 'JOB_ID'\n-- If you know the date the job was created, add the following line to speed up the query by providing the date in UTC:\n-- AND DATE(creation_time) = 'YYYY-MM-DD'\n),\nintervals AS (\n SELECT TIMESTAMP_ADD(creation_time, INTERVAL (seconds_offset) SECOND) AS ts,\n job_type\n FROM job_metadata,\n UNNEST (GENERATE_ARRAY(0, IF(TIMESTAMP_DIFF(end_time, creation_time, SECOND) > 0, TIMESTAMP_DIFF(end_time, creation_time, SECOND), 1))) as seconds_offset\n),\nconcurrent_jobs AS (\n SELECT int.ts, COUNT(*) as concurrent_jobs_count\n FROM intervals int JOIN\n `region-REGION_NAME`.INFORMATION_SCHEMA.JOBS_BY_PROJECT j\n ON int.ts BETWEEN j.creation_time and j.end_time\n WHERE job_id != 'JOB_ID'\n AND j.job_type = int.job_type\n GROUP BY int.ts)\n\nSELECT ROUND(AVG(concurrent_jobs_count),1) as average_concurrent_jobs FROM concurrent_jobs\n",
     "Adapted (not in the official docs): used `start_time` instead of `creation_time` for both jobs, and changed the join to a `LEFT JOIN` with the conditions in `ON` and `COUNT(j.job_id)`, so that seconds with no other running job count as zero, and generated the sample times only up to `end_time`.\n\n```googlesql\nWITH job_metadata AS (\n SELECT start_time, end_time, job_type\n FROM `region-REGION_NAME`.INFORMATION_SCHEMA.JOBS_BY_PROJECT\n WHERE job_id = 'JOB_ID'\n-- If you know the date the job was created, add the following line to speed up the query by providing the date in UTC:\n-- AND DATE(creation_time) = 'YYYY-MM-DD'\n),\nintervals AS (\n SELECT TIMESTAMP_ADD(start_time, INTERVAL (seconds_offset) SECOND) AS ts,\n job_type\n FROM job_metadata,\n UNNEST (GENERATE_ARRAY(0, TIMESTAMP_DIFF(end_time, start_time, SECOND))) as seconds_offset\n),\nconcurrent_jobs AS (\n SELECT int.ts, COUNT(j.job_id) as concurrent_jobs_count\n FROM intervals int LEFT JOIN\n `region-REGION_NAME`.INFORMATION_SCHEMA.JOBS_BY_PROJECT j\n ON int.ts BETWEEN j.start_time and j.end_time\n AND j.job_id != 'JOB_ID'\n AND j.job_type = int.job_type\n GROUP BY int.ts)\n\nSELECT ROUND(AVG(concurrent_jobs_count),1) as average_concurrent_jobs FROM concurrent_jobs\n",
     '- Corrected from the official docs: the example that averages the jobs running at the same time as a job had two problems. It sampled from `creation_time` and matched other jobs from their `creation_time`, so time spent waiting in the queue counted as running; the schema on this page lists `creation_time` and `start_time` as separate columns. It also used an inner join, so seconds with no other job were dropped from the average instead of counting as zero, and the result was `NULL` when no other job overlapped. The example now uses `start_time`, a `LEFT JOIN` with the conditions in `ON`, and `COUNT(j.job_id)`. The official example also generated at least two sample times, one second apart, for a job shorter than one second, so the second sample fell after the job had ended; the sample offsets now run from 0 to the whole seconds between `start_time` and `end_time`.'),
    ('information-schema/reservation-timeline.md',
     None,
     None,
     '- Caution: the two examples that show the per-second slot usage of the last day filter `jobs.job_creation_time` to the last day. Jobs that were created before that window but still ran during it are left out, so the slot usage near the start of the window can be lower than the actual usage. To include them, start the `job_creation_time` range earlier than the `period_start` range.'),
    ('information-schema/organization-options-changes.md',
     None,
     None,
     '- Caution: the Data retention section says that this view contains running sessions and the history of sessions completed in the past 180 days. This view holds changes to configuration options, as its description and schema show, not sessions; the sentence appears to come from a sessions view. The page states no retention period for configuration changes.'),
    ('information-schema/project-options-changes.md',
     None,
     None,
     '- Caution: the Data retention section says that this view contains running sessions and the history of sessions completed in the past 180 days. This view holds changes to configuration options, as its description and schema show, not sessions; the sentence appears to come from a sessions view. The page states no retention period for configuration changes.'),
    ('information-schema/parameters.md',
     'For example, `example-project.mydataset.INFORMATION_SCHEMA.JOBS_BY_PROJECT`.',
     'For example, `example-project.mydataset.INFORMATION_SCHEMA.PARAMETERS`.',
     '- Corrected from the official docs: the example of a fully qualified name for querying another project names `example-project.mydataset.INFORMATION_SCHEMA.JOBS_BY_PROJECT`. This page is about the `PARAMETERS` view, and the format given just above it is `PROJECT_ID`.`DATASET_ID`.INFORMATION_SCHEMA.PARAMETERS, so the example is changed to `example-project.mydataset.INFORMATION_SCHEMA.PARAMETERS`.'),
    ('information-schema/recommendations-by-org.md',
     None,
     None,
     '- Conflicting official statements: the Scope and syntax table names the view `RECOMMENDATIONS[_BY_ORGANIZATION]`, so the suffix looks optional, and gives the resource scope as `Project level`. The description says that `RECOMMENDATIONS_BY_ORGANIZATION` contains the recommendations for all projects in the current organization, and the `RECOMMENDATIONS` view page (recommendations.md) covers only the current project. To query the whole organization, write the full name `RECOMMENDATIONS_BY_ORGANIZATION`.'),
    ('information-schema/property-graphs.md',
     None,
     None,
     '- Caution: the Required permissions section asks you to grant the following IAM roles, which reads as if all four were needed. Each of the four roles alone includes both `bigquery.propertyGraphs.get` and `bigquery.propertyGraphs.list` (see the BigQuery roles in iam/bigquery-1.md), so one of them is enough. To only query this view, grant `roles/bigquery.metadataViewer` or `roles/bigquery.dataViewer` rather than Data Editor or Admin.'),
    ('information-schema/row-access-policies.md',
     None,
     None,
     '- Caution: the Required permissions section asks you to grant the following IAM roles, which reads as if all three were needed. Each of the three roles alone includes both `bigquery.rowAccessPolicies.get` and `bigquery.rowAccessPolicies.list` (see the BigQuery roles in iam/bigquery-1.md), so one of them is enough.'),
    ('information-schema/object-privileges.md',
     None,
     None,
     '- Caution: the example result shows the role ID `roles/bigquery.dataViwer`, a misspelling in the official example. The role ID is `roles/bigquery.dataViewer`.'),
    ('information-schema/jobs.md',
     None,
     None,
     '- Caution: the schema says that `query_dialect` will be available sometime in May, 2025. That sentence is out of date: the JOBS view page (jobs.md) says, in the example that counts legacy SQL query jobs, that the field has been available since May 2025.'),
    ('information-schema/jobs-by-user.md',
     None,
     None,
     '- Caution: the schema says that `query_dialect` will be available sometime in May, 2025. That sentence is out of date: the JOBS view page (jobs.md) says, in the example that counts legacy SQL query jobs, that the field has been available since May 2025.'),
    ('information-schema/jobs-by-folder.md',
     None,
     None,
     '- Caution: the schema says that `query_dialect` will be available sometime in May, 2025. That sentence is out of date: the JOBS view page (jobs.md) says, in the example that counts legacy SQL query jobs, that the field has been available since May 2025.'),
    ('information-schema/jobs-by-organization.md',
     None,
     None,
     '- Caution: the schema says that `query_dialect` will be available sometime in May, 2025. That sentence is out of date: the JOBS view page (jobs.md) says, in the example that counts legacy SQL query jobs, that the field has been available since May 2025.'),
    ('information-schema/jobs-timeline.md',
     None,
     None,
     "- Caution: the example that returns the percentage of a job's execution time with non-zero `period_estimated_runnable_units` suggests adding `DATE(period_start) = 'YYYY-MM-DD'`. For a job that ran across midnight UTC, that condition drops the seconds on the other date, so the percentage covers only part of the job. This view is partitioned by `job_creation_time`, as the note under the schema says; to reduce the bytes processed without changing the result, filter on the date the job was created, for example `DATE(job_creation_time) = 'YYYY-MM-DD'`."),
    ('information-schema/jobs.md',
     'The following example returns the top 10 slowest jobs over the past 7 days that',
     'The following example returns the top 3 slowest jobs over the past 7 days that',
     '- Corrected from the official docs: the text before the example that analyzes the performance of identical queries says that it returns the top 10 slowest jobs, but the query ends with `LIMIT 3`. The text is changed to the top 3 slowest jobs, so that it matches the query.'),
    ('information-schema/jobs.md',
     '  10;\n```\n\nReplace `REGION_NAME` with the region for your project.\nFor example, `region-us`.',
     '  10;\n```\n\nReplace `REGION_NAME` with the region for your project.\nFor example, `us`.',
     '- Corrected from the official docs: the two Connected Sheets examples write the qualifier as `region-REGION_NAME`, but the text after each of them gives `region-us` as an example value for `REGION_NAME`, which would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/jobs.md',
     '  creation_time DESC;\n```\n\nReplace `REGION_NAME` with the region for your project.\nFor example, `region-us`.',
     '  creation_time DESC;\n```\n\nReplace `REGION_NAME` with the region for your project.\nFor example, `us`.',
     None),
    ('information-schema/jobs-by-organization.md',
     '  total_bytes_billed DESC;\n```\n\nReplace `REGION_NAME` with the region for your project.\nFor example, `region-us`.',
     '  total_bytes_billed DESC;\n```\n\nReplace `REGION_NAME` with the region for your project.\nFor example, `us`.',
     '- Corrected from the official docs: the two Connected Sheets examples write the qualifier as `region-REGION_NAME`, but the text after each of them gives `region-us` as an example value for `REGION_NAME`, which would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/jobs-by-organization.md',
     '  creation_time DESC;\n```\n\nReplace `REGION_NAME` with the region for your project.\nFor example, `region-us`.',
     '  creation_time DESC;\n```\n\nReplace `REGION_NAME` with the region for your project.\nFor example, `us`.',
     None),
    ('information-schema/jobs.md',
     '```googlesql\nSELECT\n  destination_table.table_id,\n  SUM(total_modified_partitions) AS total_modified_partitions\nFROM\n  `region-REGION_NAME`.INFORMATION_SCHEMA.JOBS\nWHERE\n  DATE(creation_time, "America/Los_Angeles") = CURRENT_DATE()\nGROUP BY\n  table_id\nORDER BY\n  total_modified_partitions DESC\n',
     'Adapted (not in the official docs): passed the same time zone to `CURRENT_DATE`, so that both sides of the comparison are dates in America/Los_Angeles, and grouped by the project, dataset and table IDs of the destination table.\n\n```googlesql\nSELECT\n  destination_table.project_id,\n  destination_table.dataset_id,\n  destination_table.table_id,\n  SUM(total_modified_partitions) AS total_modified_partitions\nFROM\n  `region-REGION_NAME`.INFORMATION_SCHEMA.JOBS\nWHERE\n  DATE(creation_time, "America/Los_Angeles") = CURRENT_DATE("America/Los_Angeles")\nGROUP BY\n  destination_table.project_id,\n  destination_table.dataset_id,\n  destination_table.table_id\nORDER BY\n  total_modified_partitions DESC\n',
     '- Corrected from the official docs: the example that counts the partitions modified per table compares `DATE(creation_time, "America/Los_Angeles")` with `CURRENT_DATE()`, which returns the date in UTC by default. While the dates in UTC and Los Angeles differ, the query selects the wrong day. The right side is changed to `CURRENT_DATE("America/Los_Angeles")`. The example also selected and grouped by `destination_table.table_id` only, so tables with the same name in different datasets were added together; the query now selects and groups by `destination_table.project_id`, `destination_table.dataset_id` and `destination_table.table_id`.'),
    ('information-schema/assignments-changes.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/assignments.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/bi-capacities.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/bi-capacity-changes.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/capacity-commitment-changes.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/capacity-commitments.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/column-field-paths.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/columns.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/datasets-schemata-links.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/datasets-schemata-options.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/datasets-schemata.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/failover-history.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/insights.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/jobs-by-folder.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/jobs-by-organization.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/jobs-by-user.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/jobs-timeline-by-folder.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/jobs-timeline-by-organization.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/jobs-timeline-by-user.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/jobs-timeline.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/jobs.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/materialized-views.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/object-privileges.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/parameters.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/property-graphs.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/recommendations-by-org.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/recommendations.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/reservation-changes.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/reservation-timeline.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/reservations.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/routine-options.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/routines.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/row-access-policies.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/schemata-replicas-by-failover-reservation.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/schemata-replicas.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/sessions-by-project.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/sessions-by-user.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/shared-dataset-usage.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/snapshots.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/streaming-by-folder.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/streaming-by-organization.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/streaming.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/table-options.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/table-storage-by-folder.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/table-storage-by-organization.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/table-storage-usage-by-folder.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/table-storage-usage-by-organization.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/table-storage-usage.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/table-storage.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/tables.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/views.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/write-api-by-folder.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/write-api-by-organization.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/write-api.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `` `region-us` ``.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `` `region-us` ``, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/effective-project-options.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `region-us`.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `region-us`, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/organization-options.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `region-us`.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `region-us`, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/project-options.md',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `region-us`.',
     '`REGION`: any [dataset region name](https://docs.cloud.google.com/bigquery/docs/locations). For example, `us`.',
     '- Corrected from the official docs: the example value for `REGION` is `region-us`, but the view name on this page already has the prefix (`region-REGION`), so that value would produce `region-region-us`. The example value is changed to `us`.'),
    ('information-schema/jobs.md',
     None,
     None,
     "- Caution: in the example that estimates slot usage and cost for queries, the comments call `jobstage_max_slots` the maximum number of slots used at any stage, and the text says that the example computes max slots. The column is `MAX(SAFE_DIVIDE(slot_ms, end_ms - start_ms))` over the stages, which is the largest of the stage averages: each stage's `slot_ms` divided by its duration. A stage that used 2,000 slots for half of its duration and none for the other half gives 1,000. The peak slot usage of a stage can't be computed from this formula, so don't read `jobstage_max_slots` as the peak when you decide how many slots to purchase."),
    ('information-schema/routines.md',
     '```bash\n`PROJECT_ID`.INFORMATION_SCHEMA.ROUTINES\n',
     'Adapted (not in the official docs): added the `DATASET_ID` qualifier, as the dataset-level form in the Scope and syntax table shows.\n\n```bash\n`PROJECT_ID`.DATASET_ID.INFORMATION_SCHEMA.ROUTINES\n',
     '- Corrected from the official docs: the format for querying a project other than the default project is given as `PROJECT_ID`.INFORMATION_SCHEMA.ROUTINES, with the example `` `myproject`.INFORMATION_SCHEMA.ROUTINES ``. The Scope and syntax table on this page gives `[PROJECT_ID.]DATASET_ID.INFORMATION_SCHEMA.ROUTINES` and ``[PROJECT_ID.]`region-REGION`.INFORMATION_SCHEMA.ROUTINES``, and the text says to add the project ID to the dataset, so the format and the example now include the dataset (`` `myproject`.mydataset.INFORMATION_SCHEMA.ROUTINES ``).'),
    ('information-schema/routines.md',
     '. For example, `` `myproject`.INFORMATION_SCHEMA.ROUTINES ``.',
     '. For example, `` `myproject`.mydataset.INFORMATION_SCHEMA.ROUTINES ``.',
     None),
    ('information-schema/write-api-by-organization.md',
     None,
     None,
     "- Caution: the result shown for Example 2 has a `quota_error` column, but the query doesn't compute one; its columns are `start_timestamp`, `total_requests`, `total_rows`, `total_input_bytes`, `user_error`, `server_error` and `total_error`. The same result, with `quota_error`, appears in the example of the `STREAMING_TIMELINE_BY_ORGANIZATION` view (streaming-by-organization.md), whose query computes `quota_error` separately. In this query, `RESOURCE_EXHAUSTED` is counted in `user_error`, and `total_error` counts every request whose `error_code` isn't `OK`, including codes in neither list. Read the result only as an example of the output shape, without the `quota_error` column."),
    ('information-schema/column-field-paths.md',
     None,
     None,
     '- Conflicting official statements: the note on this page says that you must use a region qualifier to query `INFORMATION_SCHEMA` views. The Scope and syntax table on this page also lists the dataset-level form `[PROJECT_ID.]DATASET_ID.INFORMATION_SCHEMA.COLUMN_FIELD_PATHS`, whose region scope is the dataset location. Query the dataset-level form with a dataset qualifier, and run the query in the location of the dataset.'),
    ('information-schema/columns.md',
     None,
     None,
     '- Conflicting official statements: the note on this page says that you must use a region qualifier to query `INFORMATION_SCHEMA` views. The Scope and syntax table on this page also lists the dataset-level form `[PROJECT_ID.]DATASET_ID.INFORMATION_SCHEMA.COLUMNS`, whose region scope is the dataset location. Query the dataset-level form with a dataset qualifier, and run the query in the location of the dataset.'),
    ('information-schema/materialized-views.md',
     None,
     None,
     '- Conflicting official statements: the note on this page says that you must use a region qualifier to query `INFORMATION_SCHEMA` views. The Scope and syntax table on this page also lists the dataset-level form `[PROJECT_ID.]DATASET_ID.INFORMATION_SCHEMA.MATERIALIZED_VIEWS`, whose region scope is the dataset location. Query the dataset-level form with a dataset qualifier, and run the query in the location of the dataset.'),
    ('information-schema/parameters.md',
     None,
     None,
     '- Conflicting official statements: the note on this page says that you must use a region qualifier to query `INFORMATION_SCHEMA` views. The Scope and syntax table on this page also lists the dataset-level form `[PROJECT_ID.]DATASET_ID.INFORMATION_SCHEMA.PARAMETERS`, whose region scope is the dataset location. Query the dataset-level form with a dataset qualifier, and run the query in the location of the dataset.'),
    ('information-schema/property-graphs.md',
     None,
     None,
     '- Conflicting official statements: the note on this page says that you must use a region qualifier to query `INFORMATION_SCHEMA` views. The Scope and syntax table on this page also lists the dataset-level form `[PROJECT_ID.]DATASET_ID.INFORMATION_SCHEMA.PROPERTY_GRAPHS`, whose region scope is the dataset location. Query the dataset-level form with a dataset qualifier, and run the query in the location of the dataset.'),
    ('information-schema/routines.md',
     None,
     None,
     '- Conflicting official statements: the note on this page says that you must use a region qualifier to query `INFORMATION_SCHEMA` views. The Scope and syntax table on this page also lists the dataset-level form `[PROJECT_ID.]DATASET_ID.INFORMATION_SCHEMA.ROUTINES`, whose region scope is the dataset location. Query the dataset-level form with a dataset qualifier, and run the query in the location of the dataset.'),
    ('information-schema/row-access-policies.md',
     None,
     None,
     '- Conflicting official statements: the note on this page says that you must use a region qualifier to query `INFORMATION_SCHEMA` views. The Scope and syntax table on this page also lists the dataset-level form `[PROJECT_ID.]DATASET_ID.INFORMATION_SCHEMA.ROW_ACCESS_POLICIES`, whose region scope is the dataset location. Query the dataset-level form with a dataset qualifier, and run the query in the location of the dataset.'),
    ('information-schema/routine-options.md',
     None,
     None,
     '- Conflicting official statements: the note on this page says that you must use a region qualifier to query `INFORMATION_SCHEMA` views. The Scope and syntax table on this page also lists the dataset-level form `[PROJECT_ID.]DATASET_ID.INFORMATION_SCHEMA.ROUTINE_OPTIONS`, whose region scope is the dataset location. Query the dataset-level form with a dataset qualifier, and run the query in the location of the dataset.'),
    ('information-schema/table-options.md',
     None,
     None,
     '- Conflicting official statements: the note on this page says that you must use a region qualifier to query `INFORMATION_SCHEMA` views. The Scope and syntax table on this page also lists the dataset-level form `[PROJECT_ID.]DATASET_ID.INFORMATION_SCHEMA.TABLE_OPTIONS`, whose region scope is the dataset location. Query the dataset-level form with a dataset qualifier, and run the query in the location of the dataset.'),
    ('information-schema/vector-index-columns.md',
     None,
     None,
     "- Conflicting official statements: the note on this page says that you must use a region qualifier to query `INFORMATION_SCHEMA` views. The Scope and syntax table on this page also lists the dataset-level form `[PROJECT_ID.]DATASET_ID.INFORMATION_SCHEMA.VECTOR_INDEX_COLUMNS`, whose region scope is the dataset location. The table lists no region-level form for this view, so a region qualifier can't be used here. Query the dataset-level form with a dataset qualifier, and run the query in the location of the dataset."),
    ('information-schema/tables.md',
     None,
     None,
     '- Conflicting official statements: the note on this page says that you must use a region qualifier to query `INFORMATION_SCHEMA` views. The Scope and syntax table on this page also lists the dataset-level form `[PROJECT_ID.]DATASET_ID.INFORMATION_SCHEMA.TABLES`, whose region scope is the dataset location. Query the dataset-level form with a dataset qualifier, and run the query in the location of the dataset.'),
    ('information-schema/vector-index-options.md',
     None,
     None,
     "- Conflicting official statements: the note on this page says that you must use a region qualifier to query `INFORMATION_SCHEMA` views. The Scope and syntax table on this page also lists the dataset-level form `[PROJECT_ID.]DATASET_ID.INFORMATION_SCHEMA.VECTOR_INDEX_OPTIONS`, whose region scope is the dataset location. The table lists no region-level form for this view, so a region qualifier can't be used here. Query the dataset-level form with a dataset qualifier, and run the query in the location of the dataset."),
    ('information-schema/vector-indexes.md',
     None,
     None,
     "- Conflicting official statements: the note on this page says that you must use a region qualifier to query `INFORMATION_SCHEMA` views. The Scope and syntax table on this page also lists the dataset-level form `[PROJECT_ID.]DATASET_ID.INFORMATION_SCHEMA.VECTOR_INDEXES`, whose region scope is the dataset location. The table lists no region-level form for this view, so a region qualifier can't be used here. Query the dataset-level form with a dataset qualifier, and run the query in the location of the dataset."),
    ('information-schema/views.md',
     None,
     None,
     '- Conflicting official statements: the note on this page says that you must use a region qualifier to query `INFORMATION_SCHEMA` views. The Scope and syntax table on this page also lists the dataset-level form `[PROJECT_ID.]DATASET_ID.INFORMATION_SCHEMA.VIEWS`, whose region scope is the dataset location. Query the dataset-level form with a dataset qualifier, and run the query in the location of the dataset.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '```sql\n#GoogleSQL\nSELECT *, EXTRACT(DAY FROM timestamp_col) AS day\nFROM MyTable;\n',
     'Adapted (not in the official docs): replaced `EXTRACT(DAY FROM timestamp_col)` with the `UTC_USEC_TO_DAY` equivalent from the function comparison table on this page, which takes `timestamp_col` as a UNIX timestamp in microseconds (`INT64`). If `timestamp_col` is a `TIMESTAMP` column, use `UNIX_MICROS(TIMESTAMP_TRUNC(timestamp_col, DAY)) AS day` instead, because `TIMESTAMP_MICROS` takes an `INT64` value.\n\n```sql\n#GoogleSQL\nSELECT *, UNIX_MICROS(TIMESTAMP_TRUNC(TIMESTAMP_MICROS(timestamp_col), DAY)) AS day\nFROM MyTable;\n',
     '- Corrected from the official docs: the GoogleSQL view `V2` that replaces the legacy SQL view `V` computes `day` as `EXTRACT(DAY FROM timestamp_col)`, which is the day of the month (1 to 31), so the same day number in different months and years would be grouped together. `V` uses `UTC_USEC_TO_DAY(timestamp_col)`, which shifts a UNIX timestamp in microseconds to the beginning of its day (legacy-sql-1.md). The view now uses `UNIX_MICROS(TIMESTAMP_TRUNC(TIMESTAMP_MICROS(timestamp_col), DAY))`, the equivalent given in the function comparison table on this page. The page does not state the type of `timestamp_col`: this form follows `UTC_USEC_TO_DAY`, whose argument is a UNIX timestamp in microseconds (`INT64`), while `EXTRACT` in the official view needs a date or time type. If `timestamp_col` is a `TIMESTAMP` column, `TIMESTAMP_MICROS` fails on it; use `UNIX_MICROS(TIMESTAMP_TRUNC(timestamp_col, DAY))` instead. The Adapted line before the example says so.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '```sql\n#GoogleSQL\nWITH MissingTables AS (\n  SELECT\n    STRING_AGG(FORMAT_DATE(\'%Y%m%d\', day), \', \') AS missing_suffixes\n  FROM\n    UNNEST(GENERATE_DATE_ARRAY(DATE \'2016-05-01\', DATE \'2016-05-09\')) AS day\n  WHERE\n    FORMAT_DATE(\'%Y%m%d\', day) NOT IN (\n      SELECT _TABLE_SUFFIX\n      FROM `mydataset.sea_weather_*`\n      WHERE _TABLE_SUFFIX BETWEEN \'20160501\' AND \'20160509\'\n    )\n)\nSELECT\n  IF(missing_suffixes IS NOT NULL,\n    ERROR(FORMAT("Not found suffixes: %s", missing_suffixes)),\n    (\n      SELECT ROUND(AVG(TemperatureF),1)\n      FROM `mydataset.sea_weather_*`\n      WHERE _TABLE_SUFFIX BETWEEN \'20160501\' AND \'20160509\'\n    )\n  ) AS AVG_TEMP_F\nFROM MissingTables\n',
     'Adapted (not in the official docs): checked which tables exist with the `table_name` column of `INFORMATION_SCHEMA.TABLES`, instead of the `_TABLE_SUFFIX` values of the rows that the wildcard table returns, counted only base tables, and listed the suffixes of the dates in a literal `IN` condition in the wildcard filter.\n\n```sql\n#GoogleSQL\nWITH MissingTables AS (\n  SELECT\n    STRING_AGG(FORMAT_DATE(\'%Y%m%d\', day), \', \') AS missing_suffixes\n  FROM\n    UNNEST(GENERATE_DATE_ARRAY(DATE \'2016-05-01\', DATE \'2016-05-09\')) AS day\n  WHERE\n    FORMAT_DATE(\'%Y%m%d\', day) NOT IN (\n      SELECT SUBSTR(table_name, LENGTH(\'sea_weather_\') + 1)\n      FROM mydataset.INFORMATION_SCHEMA.TABLES\n      WHERE STARTS_WITH(table_name, \'sea_weather_\')\n        AND table_type = \'BASE TABLE\'\n    )\n)\nSELECT\n  IF(missing_suffixes IS NOT NULL,\n    ERROR(FORMAT("Not found suffixes: %s", missing_suffixes)),\n    (\n      SELECT ROUND(AVG(TemperatureF),1)\n      FROM `mydataset.sea_weather_*`\n      WHERE _TABLE_SUFFIX IN (\'20160501\', \'20160502\', \'20160503\', \'20160504\', \'20160505\',\n          \'20160506\', \'20160507\', \'20160508\', \'20160509\')\n    )\n  ) AS AVG_TEMP_F\nFROM MissingTables\n',
     '- Corrected from the official docs: the two `TABLE_DATE_RANGE_STRICT` migration examples find missing tables by selecting `_TABLE_SUFFIX` from the wildcard table `mydataset.sea_weather_*`. A table that exists but has no rows returns no `_TABLE_SUFFIX` value, so it was reported as missing and the query raised an error. Both examples now take the suffixes from the `table_name` column of `mydataset.INFORMATION_SCHEMA.TABLES` (information-schema/tables.md), and report a date whose table has a `table_type` other than `BASE TABLE` separately from a missing date, because the view also lists views and other table types.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '```sql\n#GoogleSQL\nBEGIN\n  DECLARE missing_suffixes STRING;\n\n  SET missing_suffixes = (\n    SELECT STRING_AGG(FORMAT_DATE(\'%Y%m%d\', day), \', \')\n    FROM UNNEST(GENERATE_DATE_ARRAY(DATE \'2016-05-01\', DATE \'2016-05-09\')) AS day\n    WHERE FORMAT_DATE(\'%Y%m%d\', day) NOT IN (\n      SELECT _TABLE_SUFFIX\n      FROM `mydataset.sea_weather_*`\n      WHERE _TABLE_SUFFIX BETWEEN \'20160501\' AND \'20160509\'\n    )\n  );\n\n  -- Raise error or run query\n  IF missing_suffixes IS NOT NULL THEN\n    SELECT ERROR(FORMAT("Not found suffixes: %s", missing_suffixes));\n  ELSE\n    SELECT\n      ROUND(AVG(TemperatureF),1) AS AVG_TEMP_F\n    FROM\n      `mydataset.sea_weather_*`\n    WHERE\n      _TABLE_SUFFIX BETWEEN \'20160501\' AND \'20160509\';\n  END IF;\nEND;\n',
     'Adapted (not in the official docs): checked which tables exist with the `table_name` column of `INFORMATION_SCHEMA.TABLES`, instead of the `_TABLE_SUFFIX` values of the rows that the wildcard table returns, counted only base tables, and listed the suffixes of the dates in a literal `IN` condition in the wildcard filter.\n\n```sql\n#GoogleSQL\nBEGIN\n  DECLARE missing_suffixes STRING;\n\n  SET missing_suffixes = (\n    SELECT STRING_AGG(FORMAT_DATE(\'%Y%m%d\', day), \', \')\n    FROM UNNEST(GENERATE_DATE_ARRAY(DATE \'2016-05-01\', DATE \'2016-05-09\')) AS day\n    WHERE FORMAT_DATE(\'%Y%m%d\', day) NOT IN (\n      SELECT SUBSTR(table_name, LENGTH(\'sea_weather_\') + 1)\n      FROM mydataset.INFORMATION_SCHEMA.TABLES\n      WHERE STARTS_WITH(table_name, \'sea_weather_\')\n        AND table_type = \'BASE TABLE\'\n    )\n  );\n\n  -- Raise error or run query\n  IF missing_suffixes IS NOT NULL THEN\n    SELECT ERROR(FORMAT("Not found suffixes: %s", missing_suffixes));\n  ELSE\n    SELECT\n      ROUND(AVG(TemperatureF),1) AS AVG_TEMP_F\n    FROM\n      `mydataset.sea_weather_*`\n    WHERE\n      _TABLE_SUFFIX IN (\'20160501\', \'20160502\', \'20160503\', \'20160504\', \'20160505\',\n        \'20160506\', \'20160507\', \'20160508\', \'20160509\');\n  END IF;\nEND;\n',
     None),
    ('legacy-sql/migrating-from-legacy-sql.md',
     'Use `SAFE_CAST(bool AS INT64)` or `SAFE_CAST(bool AS FLOAT64)`',
     'Use `SAFE_CAST(bool AS INT64)` or `SAFE_CAST(SAFE_CAST(bool AS INT64) AS FLOAT64)`',
     '- Corrected from the official docs: the coercion table translates `BOOLEAN` to `FLOAT64` as `SAFE_CAST(bool AS FLOAT64)`, but `BOOL` can be cast only to `BOOL`, `INT64` and `STRING` (googlesql-syntax/conversion_rules.md). The translation is changed to `SAFE_CAST(SAFE_CAST(bool AS INT64) AS FLOAT64)`.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '| `RIGHT(s, len)` | [`SUBSTR(s, -len)`](../googlesql-functions/string_functions-2.md#substr) |',
     '| `RIGHT(s, len)` | [`RIGHT(s, len)`](../googlesql-functions/string_functions-2.md#right) |',
     '- Corrected from the official docs: the function comparison table translates `RIGHT(s, len)` as `SUBSTR(s, -len)`. When `len` is `0`, that is `SUBSTR(s, 0)`, and a `position` of `0` is set to `1` (googlesql-functions/string_functions-2.md), so the whole string is returned instead of an empty string. The translation is changed to the GoogleSQL `RIGHT(s, len)` function.'),
    ('legacy-sql/legacy-sql-2.md',
     '```sql\n#legacySQL\nSELECT\n  speed\nFROM\n  TABLE_QUERY([myproject-1234:mydata],\n               \'REGEXP_MATCH(table_id, r"^boo[\\d]{3,5}")\')\n',
     'Adapted (not in the official docs): changed the regular expression so that it matches the listed tables, and wrote the digit class as `[0-9]`, because the outer argument is a single-quoted string and the escapes listed for legacy SQL strings do not include `\\d`.\n\n```sql\n#legacySQL\nSELECT\n  speed\nFROM\n  TABLE_QUERY([myproject-1234:mydata],\n               \'REGEXP_MATCH(table_id, r"^boo[a-z]?[0-9]{3,5}$")\')\n',
     '- Corrected from the official docs: the `TABLE_QUERY` example that matches table names starting with `boo` followed by 3 to 5 digits uses `^boo[\\d]{3,5}`, which needs the digits right after `boo`, so it matches none of the listed tables (`book418` and `boom12345` have a letter after `boo`), and without `$` it also matches a name with more digits by its prefix. The expression is changed to `^boo[a-z]?[0-9]{3,5}$`, which matches `book418` and `boom12345` and not `book4`, `boom123456789` or `taboo999`. The digit class is written as `[0-9]` because the second argument of `TABLE_QUERY` is a single-quoted string, which is read before the inner `r"..."` expression, and the escapes listed for legacy SQL strings are `\\xDD`, a backslash before a slash or quote, and the C-style sequences (Escaping special characters in strings, on this page), which do not include `\\d`.'),
    ('legacy-sql/legacy-sql-2.md',
     "```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   FIRST_VALUE(word) OVER (PARTITION BY corpus ORDER BY word_count DESC) fv,\nFROM\n   [bigquery-public-data:samples.shakespeare]\nWHERE\n   corpus='othello' and length(word) > 10\nLIMIT 1\n",
     "Adapted (not in the official docs): added an outer `ORDER BY word_count DESC`, so that `LIMIT 1` returns a fixed row.\n\n```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   FIRST_VALUE(word) OVER (PARTITION BY corpus ORDER BY word_count DESC) fv,\nFROM\n   [bigquery-public-data:samples.shakespeare]\nWHERE\n   corpus='othello' and length(word) > 10\nORDER BY\n   word_count DESC\nLIMIT 1\n",
     '- Corrected from the official docs: the `FIRST_VALUE` example orders the window by `word_count DESC`, so `fv` is the word with the largest `word_count` in the partition, but the shown result has `imperfectly` (`word_count` 1) as `fv`; the query also uses `LIMIT 1` without an outer `ORDER BY`, so the returned row is not fixed. The query now orders the output by `word_count DESC`, and the result row is changed to `handkerchief`, `29`, `handkerchief`, the first row of the `DENSE_RANK` example with the same data and filter on this page.'),
    ('legacy-sql/legacy-sql-2.md',
     '| word | word_count | fv |\n|---|---|---|\n| imperfectly | 1 | imperfectly |',
     '| word | word_count | fv |\n|---|---|---|\n| handkerchief | 29 | handkerchief |',
     None),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '```sql\n#GoogleSQL\nSELECT\n  repository.url\nFROM\n  `bigquery-public-data.samples.github_nested`\nWHERE\n  ARRAY_LENGTH(payload.pages) > 80;\n',
     'Adapted (not in the official docs): counted the non-`NULL` page names in an `UNNEST` subquery instead of the array length, as the legacy SQL query counts `payload.pages.page_name`.\n\n```sql\n#GoogleSQL\nSELECT\n  repository.url\nFROM\n  `bigquery-public-data.samples.github_nested`\nWHERE\n  (SELECT COUNT(page_name) FROM UNNEST(payload.pages)) > 80;\n',
     '- Corrected from the official docs: the example that migrates `OMIT RECORD IF COUNT(payload.pages.page_name) <= 80` used `ARRAY_LENGTH(payload.pages) > 80`. `COUNT(payload.pages.page_name)` counts only the pages whose `page_name` is not `NULL`, while `ARRAY_LENGTH` counts every element, so a record with more than 80 pages of which some have a `NULL` `page_name` was kept by the GoogleSQL query and omitted by the legacy SQL query. The filter is changed to `(SELECT COUNT(page_name) FROM UNNEST(payload.pages)) > 80`, and the two sentences around the example that described `ARRAY_LENGTH` are changed to match.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     'In this case, you can use a filter with `ARRAY_LENGTH` in GoogleSQL:',
     'In this case, you can use a filter that counts the page names in an `UNNEST` subquery in GoogleSQL:',
     None),
    ('legacy-sql/migrating-from-legacy-sql.md',
     'Note that the `ARRAY_LENGTH` function applies to the repeated `payload.pages`\nfield directly rather than the nested field `payload.pages.page_name` as in the\nlegacy SQL query.',
     'Note that `COUNT(page_name)` counts only the pages whose nested field\n`page_name` is not `NULL`, as `COUNT(payload.pages.page_name)` does in the\nlegacy SQL query.',
     None),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '| `COUNT(arr) WITHIN RECORD` | [`ARRAY_LENGTH(arr)`](../googlesql-functions/array_functions.md#array_length) |   |',
     '| `COUNT(arr) WITHIN RECORD` | [`ARRAY_LENGTH(arr)`](../googlesql-functions/array_functions.md#array_length) | `ARRAY_LENGTH` counts every element, including `NULL` elements; to count only the non-`NULL` values, use `(SELECT COUNT(x) FROM UNNEST(arr) AS x)` for an array of scalar values, or `(SELECT COUNT(field) FROM UNNEST(record))` for a field in a repeated record. Use `ARRAY_LENGTH` only when no element can be `NULL`, and write `COALESCE(ARRAY_LENGTH(arr), 0)` when `arr` itself can be `NULL`, because `ARRAY_LENGTH` returns `NULL` for a `NULL` array while the `COUNT` forms return 0 |',
     '- Corrected from the official docs: the function comparison table maps `COUNT(arr) WITHIN RECORD` to `ARRAY_LENGTH(arr)` with no note. `COUNT` counts only non-`NULL` values, while `ARRAY_LENGTH` counts every element, so for a field in a repeated record, such as `payload.pages.page_name`, and for an array of scalar values that has `NULL` elements, such as `[1, NULL]` (1 for `COUNT`, 2 for `ARRAY_LENGTH`), the results differ. `ARRAY_LENGTH` also returns `NULL` when the array expression is `NULL` (googlesql-functions/array_functions.md), while counting the rows of `UNNEST` returns 0. A note with the subquery forms for both cases, and `COALESCE(ARRAY_LENGTH(arr), 0)` for an array that can be `NULL`, is added to the row.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     'To migrate a query that uses `__PARTITIONS_SUMMARY__` and keep the output schema and error handling consistent, use the following GoogleSQL query:',
     "To migrate a query that uses `__PARTITIONS_SUMMARY__` with the same output column names and types, use the following GoogleSQL query. It doesn't keep everything (corrected; see Notes): `creation_time` is always `NULL`, because partition-level creation time isn't available in the view (see the warning after the query), and the query returns no rows instead of an error when the table doesn't exist, so if you need that error, check first that the table exists in `INFORMATION_SCHEMA.TABLES`. It keeps the error for a table that is not partitioned:",
     "- Corrected from the official docs: the text says that the GoogleSQL query that replaces `__PARTITIONS_SUMMARY__` keeps the error handling consistent. It keeps the error for a table that is not partitioned, but the legacy SQL meta-table reads the table directly and fails when it doesn't exist, while the GoogleSQL query filters `INFORMATION_SCHEMA.PARTITIONS` by `table_name` and returns no rows for a missing table. The text also said that the query keeps the output schema, while `creation_time` is always `NULL` (as the warning after the query says). The introduction now says that the query keeps the column names and types, and names both differences."),
    ('legacy-sql/legacy-sql-2.md',
     '**Example: match tables whose names start with "boo", followed by 3-5 numeric digits**',
     '**Example: match tables whose names start with "boo", followed by an optional lowercase letter and 3-5 numeric digits at the end**',
     '- Corrected from the official docs: the heading of the `TABLE_QUERY` example said that the names start with `boo` followed by 3-5 numeric digits. It is changed to match the corrected expression `^boo[a-z]?[0-9]{3,5}$`: an optional lowercase letter after `boo`, and 3-5 digits at the end of the name.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '| `STRING` to `INT64`, `FLOAT64`, or `BOOL` | Mostly supported by GoogleSQL. For corner cases use `SAFE_CAST(str AS INT64)`, `SAFE_CAST(str AS FLOAT64)`, or `SAFE_CAST(str AS BOOL)` |\n| `STRING` to `TIMESTAMP` | Mostly supported by GoogleSQL. For corner cases use `TIMESTAMP(str)` or `SAFE_CAST(str AS TIMESTAMP)` |',
     '| `STRING` to `INT64`, `FLOAT64`, or `BOOL` | Use `SAFE_CAST(str AS INT64)`, `SAFE_CAST(str AS FLOAT64)`, or `SAFE_CAST(str AS BOOL)` |\n| `STRING` to `TIMESTAMP` | Supported by GoogleSQL for `STRING` literals and `STRING` query parameters. For other `STRING` expressions, such as columns, use `TIMESTAMP(str)` or `SAFE_CAST(str AS TIMESTAMP)` |',
     '- Corrected from the official docs: the coercion table said that `STRING` to `INT64`, `FLOAT64` or `BOOL`, and `STRING` to `TIMESTAMP`, are mostly supported by GoogleSQL. In googlesql-syntax/conversion_rules.md, `STRING` coerces to no other type, and only `STRING` literals and `STRING` query parameters coerce, to `DATE`, `DATETIME`, `TIME` and `TIMESTAMP` (Literal coercion and Query parameter coercion). The first row now says to cast explicitly, and the second says that only literals and query parameters are coerced, and that other `STRING` expressions such as columns need an explicit conversion.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '| `INTEGER(x)` | [`SAFE_CAST(x AS INT64)`](../googlesql-functions/conversion_functions.md#safe_cast) |   |',
     '| `INTEGER(x)` | [`SAFE_CAST(x AS INT64)`](../googlesql-functions/conversion_functions.md#safe_cast) | for a `TIMESTAMP` input, use [`UNIX_MICROS(x)`](../googlesql-functions/timestamp_functions.md#unix_micros) |',
     '- Corrected from the official docs: the function comparison table maps `INTEGER(x)` to `SAFE_CAST(x AS INT64)` with no note. Legacy SQL `INTEGER` returns the number of microseconds since the Unix epoch for a timestamp (legacy-sql/legacy-sql-1.md), while GoogleSQL cannot cast `TIMESTAMP` to `INT64` (googlesql-syntax/conversion_rules.md). A note that points to `UNIX_MICROS` for a `TIMESTAMP` input is added to the row.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '`NOT IN` with GoogleSQL, which returns `NULL` if any value on the right hand\nside is `NULL`.',
     '`NOT IN` with GoogleSQL, which returns `NULL` if the value on the left matches no\nvalue on the right hand side and any value on the right hand side is `NULL`.',
     '- Corrected from the official docs: the text said that GoogleSQL `NOT IN` returns `NULL` if any value on the right hand side is `NULL`. In googlesql-syntax/operators.md, `NOT IN` returns `FALSE` first when the value set contains an equal value, so `1 NOT IN (1, NULL)` is `FALSE`; it returns `NULL` only when no value matches and a comparison produces `NULL`. The sentence is changed to that condition.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     'Translated query using [`WITH` clause](#composability-using-with-clauses) and conditional `ERROR`:',
     'Translated query using [`WITH` clause](#composability-using-with-clauses) and conditional `ERROR`. This query references the wildcard table in the same statement as the check, so if no table matches the wildcard, or if a matching table breaks a limitation of wildcard tables (for example, a view with one of the expected names, which the check would otherwise report as \"Not base tables\"), it can fail on that reference before it returns the errors of the check. To get those errors in these cases too, use the scripting version that follows, which runs the check and the query as separate statements. Both versions read `INFORMATION_SCHEMA.TABLES` to check which tables exist, so in addition to read access to the tables, they need the permissions that\n[Required permissions](../information-schema/tables.md#required-permissions) of that view lists, such as `bigquery.tables.list` on the dataset\n(for example, from `roles/bigquery.metadataViewer`):',
     '- Corrected from the official docs: the `TABLE_DATE_RANGE_STRICT` example that uses a `WITH` clause references the wildcard table `mydataset.sea_weather_*` in the same query as the check. If no table matches the wildcard, that reference can fail before the `IF` is evaluated, so the query may not return the `Not found suffixes` error. A sentence that says so and points to the scripting example, which runs the wildcard query only in the `ELSE` branch after the check, is added before the example. Because the existence check of both versions reads `INFORMATION_SCHEMA.TABLES`, the sentence also says that they need the permissions of that view (information-schema/tables.md), such as `bigquery.tables.list`, which access granted on the tables alone does not give.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     "```sql\n#GoogleSQL\nSELECT\n  ROUND(AVG(TemperatureF),1) AS AVG_TEMP_F\nFROM\n  `mydataset.sea_weather_*`\nWHERE\n  _TABLE_SUFFIX BETWEEN '20160501' AND '20160509'\n",
     "Adapted (not in the official docs): listed the suffixes of the dates in the range in a literal `IN` condition, so that the filter is a constant expression and limits the tables scanned to the tables for those dates.\n\n```sql\n#GoogleSQL\nSELECT\n  ROUND(AVG(TemperatureF),1) AS AVG_TEMP_F\nFROM\n  `mydataset.sea_weather_*`\nWHERE\n  _TABLE_SUFFIX IN ('20160501', '20160502', '20160503', '20160504', '20160505',\n    '20160506', '20160507', '20160508', '20160509')\n",
     "- Corrected from the official docs: the GoogleSQL examples that replace `TABLE_DATE_RANGE` and `TABLE_DATE_RANGE_STRICT` filter the wildcard table with `_TABLE_SUFFIX BETWEEN '20160501' AND '20160509'`. That is a string comparison, so a table such as `sea_weather_20160501_backup` (suffix `20160501_backup`) is also read, while the legacy SQL functions read only the tables for the dates in the range. The three examples now list the nine suffixes `20160501` to `20160509` in a literal `IN` condition instead. A condition such as `LENGTH(_TABLE_SUFFIX) = 8` added to `BETWEEN` would remove the other rows from the result, but the official docs say that a `_TABLE_SUFFIX` filter limits the tables scanned only when its condition is a constant expression (https://docs.cloud.google.com/bigquery/docs/querying-wildcard-tables , retrieved 2026-11-20), so it would not keep `sea_weather_20160501_backup` from being read; a literal `IN` list has only constant values, like the official example `_TABLE_SUFFIX = '0' OR _TABLE_SUFFIX = '4'`. The same page says that every matching table is still matched, even with `=`, so the `IN` list doesn't keep a matching table that breaks a wildcard limitation from failing the query; the paragraph before the first example says so. The sentence before the first example keeps the official text, which names `BETWEEN`, and adds that the example lists the suffixes in a literal `IN` condition instead, because `BETWEEN` also matches suffixes such as `20160501_backup`."),
    ('legacy-sql/migrating-from-legacy-sql.md',
     "use the simpler `_TABLE_SUFFIX BETWEEN 'YYYYMMDD' AND 'YYYYMMDD'` filter, as shown",
     'use the simpler `_TABLE_SUFFIX` filter, as shown',
     None),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '| `COUNT(DISTINCT x)` | [`APPROX_COUNT_DISTINCT(x)`](../googlesql-functions/approximate_aggregate_functions.md#approx_count_distinct) | see [notes below](#count-function-comparison) |',
     '| `COUNT(DISTINCT x)` | [`COUNT(DISTINCT x)`](../googlesql-functions/aggregate_functions.md#count) for an exact count, or [`APPROX_COUNT_DISTINCT(x)`](../googlesql-functions/approximate_aggregate_functions.md#approx_count_distinct) for an approximate count | see [notes below](#count-function-comparison) |',
     '- Corrected from the official docs: the function comparison table mapped legacy SQL `COUNT(DISTINCT x)` only to `APPROX_COUNT_DISTINCT(x)`, and the `COUNT` comparison said that the legacy SQL function returns an approximate count. In legacy-sql/legacy-sql-1.md, legacy SQL `COUNT(DISTINCT)` is exact up to a threshold, 1,000 by default or the second parameter `n` (that page calls `n` the threshold below which exact results are guaranteed and also says that results are exact up to that value; the comparison follows the second statement, which includes `n`). The row now gives GoogleSQL `COUNT(DISTINCT x)` for an exact count and `APPROX_COUNT_DISTINCT(x)` for an approximate count, and the comparison states the threshold.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     'In legacy SQL, `COUNT(DISTINCT x)` returns an approximate count. In standard\nSQL, it returns an exact count.',
     'In legacy SQL, `COUNT(DISTINCT x)` returns an approximate count, which is exact\nup to a threshold: 1,000 distinct values by default, or the value of the\noptional second parameter `n`. In standard SQL, it returns an exact count, so\nuse `COUNT(DISTINCT x)` to keep exact results when you migrate.',
     None),
    ('legacy-sql/legacy-sql-2.md', 'Note that the regular expressions are global matches; to start matching at the beginning of a word you must use the \\^ character.', 'A regular expression is not anchored: without an anchor, a pattern can match anywhere in the string. To anchor it to the beginning of the string, use `^` or `\\A`; with the `m` flag (`(?m)`), `^` also matches at the beginning of each line, while `\\A` matches only at the beginning of the text. To match at a word boundary, use `\\b` (corrected; see Notes). What a function does with a match is described for each function below: `REGEXP_MATCH` returns whether the string matches, `REGEXP_EXTRACT` returns the portion that the capturing group matches, and `REGEXP_REPLACE` replaces any substring that matches. (Added; see Notes.)', '- Corrected from the official docs: the text says "Note that the regular expressions are global matches; to start matching at the beginning of a word you must use the ^ character." In the RE2 syntax linked above, `^` matches at the beginning of the text (or of a line with the `m` flag), `\\A` matches at the beginning of the text, so `^foo` does not match the `foo` in `bar foo`, and `\\b` matches at an ASCII word boundary; "global matches" can also be read as "all matches are processed", which depends on the function. The sentence now says that a pattern is not anchored, how to anchor it with `^` or `\\A`, and `\\b` for a word boundary, and what each function does with a match is described separately.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '| `PARSE_IP(addr_string)` | [`NET.IPV4_TO_INT64`](../googlesql-functions/net_functions.md#netipv4_to_int64)`(`[`NET.IP_FROM_STRING`](../googlesql-functions/net_functions.md#netip_from_string)`(addr_string))` |   |',
     '| `PARSE_IP(addr_string)` | `IF(BYTE_LENGTH(`[`NET.SAFE_IP_FROM_STRING`](../googlesql-functions/net_functions.md#netsafe_ip_from_string)`(addr_string)) = 4, `[`NET.IPV4_TO_INT64`](../googlesql-functions/net_functions.md#netipv4_to_int64)`(NET.SAFE_IP_FROM_STRING(addr_string)), NULL)` | returns `NULL` for an input that is not a valid IPv4 address, as `PARSE_IP` does |',
     "- Corrected from the official docs: the function comparison table translated `PARSE_IP(addr_string)` as `NET.IPV4_TO_INT64(NET.IP_FROM_STRING(addr_string))` and `PARSE_PACKED_IP(addr_string)` as `NET.IP_FROM_STRING(addr_string)`. The legacy SQL functions return `NULL` for an invalid address (legacy-sql/legacy-sql-1.md), while `NET.IP_FROM_STRING` produces an error and `NET.IPV4_TO_INT64` throws an error when the input length isn't 4 (googlesql-functions/net_functions.md). The rows now use `NET.SAFE_IP_FROM_STRING`, and the `PARSE_IP` row calls `NET.IPV4_TO_INT64` only for a 4-byte address inside `IF`, whose unchosen branch is not evaluated (googlesql-functions/conditional_expressions.md)."),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '| `PARSE_PACKED_IP(addr_string)` | [`NET.IP_FROM_STRING(addr_string)`](../googlesql-functions/net_functions.md#netip_from_string) |   |',
     '| `PARSE_PACKED_IP(addr_string)` | [`NET.SAFE_IP_FROM_STRING(addr_string)`](../googlesql-functions/net_functions.md#netsafe_ip_from_string) | returns `NULL` for an invalid address, as `PARSE_PACKED_IP` does |',
     None),
    ('legacy-sql/migrating-from-legacy-sql.md',
     r'''| `FORMAT_PACKED_IP(addr_bytes)` | [`NET.IP_TO_STRING(addr_bytes)`](../googlesql-functions/net_functions.md#netip_to_string) |   |''',
     r'''| `FORMAT_PACKED_IP(addr_bytes)` | [`NET.IP_TO_STRING(addr_bytes)`](../googlesql-functions/net_functions.md#netip_to_string) | `NET.IP_TO_STRING` takes the packed address as `BYTES` in network byte order (4 bytes for IPv4, 16 bytes for IPv6), so pass a `BYTES` value, such as one returned by `NET.SAFE_IP_FROM_STRING`, as is. The legacy SQL examples write the octets as a string, such as `FORMAT_PACKED_IP('0123')`; in GoogleSQL, write them as a bytes literal, such as `b"0123"` in the [`NET.IP_TO_STRING` example](../googlesql-functions/net_functions.md#netip_to_string), and write an octet above `0x7F` with a `\x` escape, such as `\xc0` in the same example. Don't convert octets kept as characters with [`CAST(... AS BYTES)`](../googlesql-functions/conversion_functions.md#cast-as-bytes): it encodes the string as UTF-8, so a character above U+007F, such as U+00C0 for the octet `0xC0`, becomes 2 bytes (`C3 80`) and the address changes or has the wrong length. If the octets are stored as hexadecimal text, convert them with [`FROM_HEX`](../googlesql-functions/string_functions-1.md#from_hex) first |''',
     r'''- Corrected from the official docs: the function comparison table maps `FORMAT_PACKED_IP(addr_bytes)` to `NET.IP_TO_STRING(addr_bytes)` with no note, while the legacy SQL reference gives string inputs such as `FORMAT_PACKED_IP('0123')` (legacy-sql/legacy-sql-1.md) and `NET.IP_TO_STRING` takes `BYTES` (googlesql-functions/net_functions.md). A note is added to the row: pass a `BYTES` value as is, write the string octets of the legacy examples as a bytes literal (`b"..."`, with `\x` escapes for octets above `0x7F`, as in the `NET.IP_TO_STRING` example of googlesql-functions/net_functions.md; bytes literal syntax: googlesql-syntax/lexical.md), convert hexadecimal text with `FROM_HEX` (googlesql-functions/string_functions-1.md), and don't use `CAST(... AS BYTES)`, which encodes the string as UTF-8 (googlesql-functions/conversion_functions.md) and so changes every octet above `0x7F`.'''),
    ('legacy-sql/legacy-sql-2.md',
     "  ```sql\n  #legacySQL\n  SELECT\n    page_title,\n    /* Populate these columns as True or False, */\n    /*  depending on the condition */\n",
     "  Adapted (not in the official docs): the comments are changed to describe `search` and `geo` as revision counts and the title filter as a prefix match.\n\n  ```sql\n  #legacySQL\n  SELECT\n    page_title,\n    /* Populate these columns with the revision count or 0, */\n    /*  depending on the condition */\n",
     r'''- Corrected from the official docs: in the pivot example, the comments say that the columns are populated "as True or False", but `search` and `geo` return `INTEGER(total)` or `0`, the revision count; and the subselect comment says the titles contain "Google", followed by additional text, but the regular expression `^Google.+` matches only the titles that start with `Google` and have at least one more character. The comments are changed to "Populate these columns with the revision count or 0," and "whose titles start with 'Google', followed by additional text."; the query is unchanged.'''),
    ('legacy-sql/legacy-sql-2.md',
     "    /* Subselect to return top revised Wikipedia articles */\n    /* containing 'Google', followed by additional text. */\n",
     "    /* Subselect to return top revised Wikipedia articles */\n    /* whose titles start with 'Google', followed by additional text. */\n", None),
    ('legacy-sql/legacy-sql-2.md',
     'on a negative value yields a negative value.',
     'on a negative value yields a negative value. Because all the rows with the same\n  title have the same hash value, the "about 50%" applies to the distinct titles,\n  not to the rows.',
     None),
    ('legacy-sql/migrating-from-legacy-sql.md',
     'indicating that there are 163,716 words\nthat don\'t appear as locations in the GitHub table.',
     'indicating that 163,716 rows of the `shakespeare` table have a word\nthat doesn\'t appear as a location in the GitHub table. `COUNT(*)` counts the\nmatching rows, not distinct words: the same word can appear in more than one\nrow, for example once for each corpus that contains it.',
     '- Corrected from the official docs: the `NOT IN` example says that the count 163,716 is the number of words that don\'t appear as locations, but `COUNT(*)` counts the matching rows of the `shakespeare` table, and the same word can be in more than one row, for example once for each `corpus` (the window function examples in legacy-sql/legacy-sql-2.md partition the same table by `corpus`). The sentence with the count and the introduction of the example are changed to describe the count as the number of matching rows; the queries and the count are kept.'),
    ('legacy-sql/legacy-sql-2.md', None, None,
     r'''- Caution: the `HASH` sampling example labels rows by `HASH(title)`, so all the rows with the same title get the same label: the sample is reproducible and selects about half of the distinct titles, not about half of the rows, when titles have different numbers of rows. To sample rows, hash a value that is unique for each row. A sentence before the example says that the "about 50%" applies to the distinct titles; the sampling by `HASH(title)` is unchanged.'''),
    ('legacy-sql/migrating-from-legacy-sql.md',
     'the following query finds the maximum temperatures across\nall years that end in the number `0`:',
     'the following query returns the individual readings above 100 degrees\nFahrenheit from the tables for years that end in the number `0`, sorted by\ntemperature in descending order. It does not aggregate, so a year can appear in\nmany rows and a year with no such reading does not appear:',
     '- Corrected from the official docs: the two `TABLE_QUERY` examples (Filter in the WHERE clause; Differences between table_id and _TABLE_SUFFIX) are described as finding the maximum temperatures across all years that end in `0`, but the legacy SQL queries and their GoogleSQL equivalents keep only the readings with `max > 100`, do not group by year and sort by `max DESC`, so they return individual readings. Both introductions are changed to say so; the queries are kept, except for the regular expressions corrected below.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     'regular expression to find the maximum temperatures across all years that end\nin the number `0`:',
     'regular expression to return the individual readings above 100 degrees\nFahrenheit from the tables for years that end in the number `0`, sorted by\ntemperature in descending order:', None),
    ('legacy-sql/migrating-from-legacy-sql.md',
     r'''or using the `--udf_resource` flag in
[the bq command-line tool](../bq-cli/bq-cli-reference-1.md).''',
     r'''or using the `--udf_resource` flag of `bq query` in
[the bq command-line tool](../bq-cli/bq-cli-reference-2.md#bq-query), which applies
only to legacy SQL queries.''',
     None),
    ('legacy-sql/migrating-from-legacy-sql.md',
     'In GoogleSQL, an equivalent query uses a table wildcard and the `BETWEEN`\nclause.',
     "In GoogleSQL, an equivalent query uses a table wildcard and lists the suffixes\nof the dates in a literal `IN` condition. (The official example uses the `BETWEEN`\nclause, which compares strings, so it also matches suffixes such as\n`20160501_backup`.) The wildcard `mydataset.sea_weather_*` still matches\nevery table whose name starts with `sea_weather_`, including the tables that the\n`_TABLE_SUFFIX` filter excludes, and BigQuery uses the schema of the most\nrecently created matching table. The query fails if any matching table breaks a\n[limitation of wildcard tables](https://docs.cloud.google.com/bigquery/docs/querying-wildcard-tables#limitations):\nfor example, if it is a view or an external table, is protected by a\ncustomer-managed encryption key (CMEK), has a column with the same name but a\ndifferent type, has different partitioning or clustering (or some tables are\npartitioned and others are not), or has a different set of tags. So this\nexample and the `TABLE_DATE_RANGE_STRICT` and `TABLE_QUERY` examples that follow\nassume that every matching table meets these limitations. If one doesn't, list\nthe tables for the dates explicitly and combine them with `UNION ALL`. `UNION ALL` matches the\ncolumns by position, while the wildcard table matches them by name, so select the needed columns\nby name in the same order and with the same types in every query of the union, or use\n`UNION ALL BY NAME` (see [set operators](../googlesql-syntax/query-syntax-3.md#set-operators)). (Added; see Notes.)",
     '- Corrected from the official docs: the `TABLE_DATE_RANGE`, `TABLE_DATE_RANGE_STRICT` and `TABLE_QUERY` examples query wildcard tables, and every table that matches the wildcard is matched even when the `_TABLE_SUFFIX` filter excludes it ("All tables are matched even if you are using the equality operator `=`", in the Limitations section of https://docs.cloud.google.com/bigquery/docs/querying-wildcard-tables , retrieved 2026-11-20). That section also says that wildcard tables do not support views, external tables or tables protected by CMEK, that the tables need compatible partitioning and identical clustering specifications and the same set of tag keys and values, and that a column with the same name and a different type makes the query fail; the Schema used for query evaluation section of the same page says that the schema of the most recently created matching table is used (views: tables-schemas-views/views-intro.md; external tables: external-tables-federated-queries/external-tables.md). A paragraph that lists these limitations once, with the `UNION ALL` alternative, is added before the first example, and the `TABLE_QUERY` section points to it.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '```sql\n#GoogleSQL\nSELECT\n  repository.url,\n  ARRAY(SELECT page_name FROM UNNEST(payload.pages)) AS page_names\nFROM\n  `bigquery-public-data.samples.github_nested`\nLIMIT 5;\n',
     "Adapted (not in the official docs): excluded `NULL` page names, because a query result can't contain an array with `NULL` elements, and kept the order of the pages with `WITH OFFSET`.\n\n```sql\n#GoogleSQL\nSELECT\n  repository.url,\n  ARRAY(SELECT page_name FROM UNNEST(payload.pages) WITH OFFSET AS pos\n        WHERE page_name IS NOT NULL ORDER BY pos) AS page_names\nFROM\n  `bigquery-public-data.samples.github_nested`\nLIMIT 5;\n",
     '- Corrected from the official docs: the two `ARRAY` subquery examples that return `page_names` and `title` could put `NULL` elements in an array of the query result, and GoogleSQL raises an error if the query result has an array which contains `NULL` elements (googlesql-syntax/data-types.md). Both examples now exclude `NULL` values in the subquery, so the arrays hold only the non-`NULL` values. Because `UNNEST` destroys the order of elements in the input array (googlesql-syntax/query-syntax-1.md, `WITH OFFSET`), both subqueries also take the offset with `WITH OFFSET` and order by it, so the arrays keep the order of the repeated field. In the `title` example, the rows are kept with an `EXISTS` test on `page_name` instead of `ARRAY_LENGTH(title) > 0`, so a row whose matching pages all have a `NULL` title is not dropped; the sentence after the example says so.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     "```sql\n#GoogleSQL\nSELECT\n  title\nFROM (\n  SELECT\n    ARRAY(SELECT title FROM UNNEST(payload.pages)\n          WHERE page_name IN ('db_jobskill', 'Profession')) AS title\n  FROM\n    `bigquery-public-data.samples.github_nested`)\nWHERE ARRAY_LENGTH(title) > 0;\n",
     "Adapted (not in the official docs): excluded `NULL` titles, because a query result can't contain an array with `NULL` elements, kept the order of the pages with `WITH OFFSET`, and kept the rows with an `EXISTS` test on `page_name`.\n\n```sql\n#GoogleSQL\nSELECT\n  title\nFROM (\n  SELECT\n    ARRAY(SELECT title FROM UNNEST(payload.pages) WITH OFFSET AS pos\n          WHERE page_name IN ('db_jobskill', 'Profession')\n            AND title IS NOT NULL\n          ORDER BY pos) AS title,\n    EXISTS(SELECT 1 FROM UNNEST(payload.pages)\n           WHERE page_name IN ('db_jobskill', 'Profession')) AS has_page\n  FROM\n    `bigquery-public-data.samples.github_nested`)\nWHERE has_page;\n",
     None),
    ('legacy-sql/migrating-from-legacy-sql.md',
     'In GoogleSQL, an equivalent query uses a table wildcard and places the\nregular expression function, `REGEXP_CONTAINS`, in the `WHERE` clause:',
     "In GoogleSQL, an equivalent query uses a table wildcard and places the\nregular expression function, `REGEXP_CONTAINS`, in the `WHERE` clause. A filter on\n`_TABLE_SUFFIX` limits the tables scanned only when its condition is a constant\nexpression, and the official docs don't say that a `REGEXP_CONTAINS` condition\nqualifies. So assume that this example and the next one can scan every table that\nmatches the prefix `gsod`, which can read and bill more data than `TABLE_QUERY`,\nwhich selects the tables first. To read only the tables that you need, list every\nsuffix that you need in a literal `IN` condition instead, for example\n`_TABLE_SUFFIX IN ('1930', '1940', '1950')` for those three years. The wildcard table limitations described before the\n`TABLE_DATE_RANGE` example also apply to every table whose name starts with\n`gsod`. The example with `REGEXP_CONTAINS`:",
     "- Corrected from the official docs: `TABLE_QUERY` selects the tables before reading them, while the GoogleSQL examples filter `_TABLE_SUFFIX` with `REGEXP_CONTAINS`. The official docs say that a `_TABLE_SUFFIX` filter limits the tables scanned only when its condition is a constant expression (https://docs.cloud.google.com/bigquery/docs/querying-wildcard-tables , retrieved 2026-11-20) and don't say that a `REGEXP_CONTAINS` condition qualifies (the page has no mention of `REGEXP_CONTAINS`), so a sentence is added that says the examples can scan every table that matches the prefix, and so read more data than `TABLE_QUERY`, and that suggests a literal `IN` condition listing every needed suffix; the `REGEXP_CONTAINS` filters are kept, with their regular expressions corrected as noted in the other items. The same paragraph points to the wildcard table limitations described before the `TABLE_DATE_RANGE` example, because a wildcard table matches the names that the `_TABLE_SUFFIX` filter excludes, while `TABLE_QUERY` selects the tables first."),
    ('legacy-sql/migrating-from-legacy-sql.md',
     "```googlesql\n#GoogleSQL\nSELECT\n  IF(partition_id IS NOT NULL, partition_id, ERROR('Table is not partitioned')) AS partition_id,\n  table_catalog AS project_id,\n  table_schema AS dataset_id,\n  table_name AS table_id,\n  NULL AS creation_time, -- Partition creation time not available\n  UNIX_MILLIS(last_modified_time) AS last_modified_time\nFROM\n  `DATASET_ID.INFORMATION_SCHEMA.PARTITIONS`\nWHERE\n  table_name = 'TABLE_NAME';\n",
     "Adapted (not in the official docs): grouped the rows by partition and took the latest `last_modified_time`, because the view can return two rows for the `__UNPARTITIONED__` partition, and typed the `creation_time` placeholder as `INT64`, like `last_modified_time`.\n\n```googlesql\n#GoogleSQL\nSELECT\n  IF(partition_id IS NOT NULL, partition_id, ERROR('Table is not partitioned')) AS partition_id,\n  table_catalog AS project_id,\n  table_schema AS dataset_id,\n  table_name AS table_id,\n  CAST(NULL AS INT64) AS creation_time, -- Partition creation time not available\n  UNIX_MILLIS(MAX(last_modified_time)) AS last_modified_time\nFROM\n  `DATASET_ID.INFORMATION_SCHEMA.PARTITIONS`\nWHERE\n  table_name = 'TABLE_NAME'\nGROUP BY 1, 2, 3, 4;\n",
     '- Corrected from the official docs: `INFORMATION_SCHEMA.PARTITIONS` returns two rows for the `__UNPARTITIONED__` partition when it has both long-term and active storage tier data, one for each storage tier (information-schema/partitions.md), so the migrated `__PARTITIONS_SUMMARY__` query could return that partition twice. The query now groups the rows by partition and returns the latest `last_modified_time` of the tiers. The `NULL` placeholder for `creation_time` is cast to `INT64`, so the column keeps an integer type like `last_modified_time`, which is milliseconds since the epoch from `UNIX_MILLIS`.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     "This query creates an array of `title`s where the `page_name` is either\n`'db_jobskill'` or `'Profession'`, then filters any rows where the array did not\nmatch that condition using `ARRAY_LENGTH(title) > 0`.",
     "This query creates an array of `title`s where the `page_name` is either\n`'db_jobskill'` or `'Profession'`, in the order of the pages, then keeps only the\nrows that have such a page, using `EXISTS`. `NULL` titles are left out of the\narray, so a row whose matching pages all have a `NULL` title has an empty array.\nBecause of that, the array can have fewer elements than the matching pages, and\nthe position of a title in the array can differ from the position of its page\namong them. To keep one element for each matching page, including a page with a\n`NULL` title, return an array of `STRUCT`s instead, for example\n`ARRAY(SELECT AS STRUCT title FROM UNNEST(payload.pages) WITH OFFSET AS pos WHERE page_name IN ('db_jobskill', 'Profession') ORDER BY pos)`:\nan element is a `STRUCT` that is not `NULL`, even when its `title` field is.",
     '- Corrected from the official docs: the `ARRAY` subquery that returns `title` now leaves out `NULL` titles (see the note on the two `ARRAY` subquery examples), so its array can have fewer elements than the matching pages, and positions no longer match them. A sentence that says so and shows an array of `STRUCT`s (`SELECT AS STRUCT`, googlesql-syntax/query-syntax-1.md), whose elements are not `NULL` even when the `title` field is, is added for the case that needs one element for each page.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '| `NEST(x)` | [`ARRAY_AGG(x)`](../googlesql-functions/aggregate_functions.md#array_agg) |   |',
     '| `NEST(x)` | [`ARRAY_AGG(x)`](../googlesql-functions/aggregate_functions.md#array_agg) | `ARRAY_AGG` returns an array also in the top-level query result, while legacy SQL flattens the repeated field that a top-level `NEST` produces; use `ARRAY_AGG` where `NEST` builds an intermediate result in a subselect, and expand the array with `UNNEST` where the legacy output rows are needed. A query result cannot contain an array with `NULL` elements (see [`NULL` elements and `NULL` arrays](#null-elements-and-null-arrays)), so if `x` can be `NULL` and the array is returned, use `ARRAY_AGG(x IGNORE NULLS)` to drop the `NULL` values, or aggregate a `STRUCT`, such as `ARRAY_AGG(STRUCT(x))`, to keep them |',
     '- Corrected from the official docs: the function comparison table maps `NEST(x)` to `ARRAY_AGG(x)` without a condition, but legacy SQL automatically flattens query results, so a `NEST` in the top-level query returns no repeated field, and `NEST` is meant for subselects that produce intermediate results (legacy-sql/legacy-sql-1.md). `ARRAY_AGG` returns an array in the result, so the row now says where it matches `NEST` and that `UNNEST` gives the flattened rows. It also says, as the section on `NULL` elements and `NULL` arrays on this page does, that an array with `NULL` elements in the query result raises an error, and gives `IGNORE NULLS` or an array of `STRUCT`s as the alternatives.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '| `TOP(x, num), COUNT(*)` | [`APPROX_TOP_COUNT(x, num)`](../googlesql-functions/approximate_aggregate_functions.md#approx_top_count) |   |',
     '| `TOP(x, num), COUNT(*)` | [`APPROX_TOP_COUNT(x, num)`](../googlesql-functions/approximate_aggregate_functions.md#approx_top_count) | `APPROX_TOP_COUNT` returns one `ARRAY<STRUCT>` value whose fields are `value` and `count`, while the legacy SQL query returns one row for each value; to get those rows, expand the array with `UNNEST`, select its `value` and `count` fields, and add `ORDER BY count DESC`, because the rows of a query without an outer `ORDER BY` have no fixed order |',
     '- Corrected from the official docs: the function comparison table maps `TOP(x, num), COUNT(*)`, which returns the values and their counts as rows, to `APPROX_TOP_COUNT(x, num)` with no note. `APPROX_TOP_COUNT` returns an array of `STRUCT`s with the fields `value` and `count` (googlesql-functions/approximate_aggregate_functions.md), so a note that says to expand it with `UNNEST` to get the rows is added. The legacy SQL reference compares `TOP` with a query that orders the counts with `ORDER BY ... DESC` and `LIMIT`, so the note also says to order the expanded rows with `ORDER BY count DESC`.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '```sql\n#legacySQL\nSELECT\n  max,\n  ROUND((max-32)*5/9,1) celsius,\n  year\nFROM\n  TABLE_QUERY([bigquery-public-data:noaa_gsod], \'REGEXP_MATCH(table_id, r"gsod\\d{3}0")\')\nWHERE\n  max != 9999.9 # code for missing data\n  AND max > 100 # to improve ORDER BY performance\nORDER BY\n  max DESC\n',
     'Adapted (not in the official docs): anchored the regular expression to the whole table name, so that only the tables for years that end in `0` match, and wrote the digit class as `[0-9]`, because the outer argument is a single-quoted string and the escapes listed for legacy SQL strings do not include `\\d`.\n\n```sql\n#legacySQL\nSELECT\n  max,\n  ROUND((max-32)*5/9,1) celsius,\n  year\nFROM\n  TABLE_QUERY([bigquery-public-data:noaa_gsod], \'REGEXP_MATCH(table_id, r"^gsod[0-9]{3}0$")\')\nWHERE\n  max != 9999.9 # code for missing data\n  AND max > 100 # to improve ORDER BY performance\nORDER BY\n  max DESC\n',
     '- Corrected from the official docs: the `TABLE_QUERY` example that uses the entire table name and its GoogleSQL equivalent matched `gsod\\d{3}0` and `\\d{3}0` anywhere in the name, so a table such as `gsod2020_backup` also matched. The expressions are anchored as `^gsod[0-9]{3}0$` and `^\\d{3}0$`, to match the years that end in `0` that the text describes. In the legacy SQL query, the digit class is written as `[0-9]`, because the second argument of `TABLE_QUERY` is a single-quoted string, which is read before the inner `r"..."` expression, and the escapes listed for legacy SQL strings do not include `\\d` (legacy-sql/legacy-sql-2.md, Escaping special characters in strings); the GoogleSQL query uses a raw string, which keeps `\\d`.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '```sql\n#GoogleSQL\nSELECT\n  max,\n  ROUND((max-32)*5/9,1) celsius,\n  year\nFROM\n  `bigquery-public-data.noaa_gsod.gsod*`\nWHERE\n  max != 9999.9 # code for missing data\n  AND max > 100 # to improve ORDER BY performance\n  AND REGEXP_CONTAINS(_TABLE_SUFFIX, r"\\d{3}0")\nORDER BY\n  max DESC\n',
     'Adapted (not in the official docs): anchored the regular expression to the whole suffix, so that only the tables for years that end in `0` match.\n\n```sql\n#GoogleSQL\nSELECT\n  max,\n  ROUND((max-32)*5/9,1) celsius,\n  year\nFROM\n  `bigquery-public-data.noaa_gsod.gsod*`\nWHERE\n  max != 9999.9 # code for missing data\n  AND max > 100 # to improve ORDER BY performance\n  AND REGEXP_CONTAINS(_TABLE_SUFFIX, r"^\\d{3}0$")\nORDER BY\n  max DESC\n',
     None),
    ('legacy-sql/legacy-sql-2.md',
     'based on a number of rows or a range of values, such as a time interval.',
     'based on a number of rows or a range of values, such as a time interval.\n\nThe `CUME_DIST`, `DENSE_RANK`, `LAG`, `LEAD`, `NTILE`, `PERCENT_RANK`,\n`PERCENTILE_CONT`, `PERCENTILE_DISC`, `RANK`, `RATIO_TO_REPORT` and `ROW_NUMBER`\nexamples below read the 5 rows that their results show, defined by `SELECT`\nstatements, because `LIMIT 5` limits the rows in the result, not the rows in the\nwindow. The `LAST_VALUE` example reads the same rows and `imperfectly`. Two of\nthe rows, `displeasure` and `instruments`, have the same `word_count`, and their order\nin the window is not fixed, so the `LAG`, `LEAD`, `NTILE` and `ROW_NUMBER` results\nshown are one possible output. If `instruments` comes first in the window, `LAG`\nreturns `satisfaction` for `instruments`, `instruments` for `displeasure` and\n`displeasure` for `circumstance`, `LEAD` returns `instruments` for `satisfaction`, `displeasure` for `instruments` and\n`circumstance` for `displeasure`, `NTILE` puts `instruments` in bucket 1 and\n`displeasure` in bucket 2, and `ROW_NUMBER` gives 3 to `instruments` and 4 to\n`displeasure`. The `CUME_DIST` to `ROW_NUMBER` examples listed at the start of this paragraph have no\n`ORDER BY` outside the `OVER` clause, so the order of their result rows, as opposed to the\norder of the rows in the window, is not fixed either.',
     '- Corrected from the official docs: the `CUME_DIST`, `DENSE_RANK`, `LAG`, `LEAD`, `NTILE`, `PERCENT_RANK`, `PERCENTILE_CONT`, `PERCENTILE_DISC`, `RANK`, `RATIO_TO_REPORT` and `ROW_NUMBER` examples read `[bigquery-public-data:samples.shakespeare]` with `LIMIT 5`, but `LIMIT 5` limits only the result rows, and the same `WHERE` clause also matches `imperfectly` (the `LAST_VALUE` example), while the shown results are computed over the 5 shown rows only (the `RATIO_TO_REPORT` values add up to 1, and `LEAD` returns `null` for the fifth row). The examples now read those 5 rows from `SELECT` statements, as the running-total example on this page does, so the shown results match the queries. The `LAST_VALUE` example used `LIMIT 1` without an outer `ORDER BY`, so the returned row was not fixed, and its one shown row, `imperfectly`, is the last row of the window, where the default frame and the whole partition end at the same row. It now reads those 5 rows and `imperfectly` (`word_count` 1, as its shown result has), sets the frame to `ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING` (the window frame syntax on this page), and returns every row ordered by `word_count DESC, word` (the `ORDER BY` syntax of the query reference), so each row shows `imperfectly`, the last value of the partition. With the default frame, `RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` when the window has `ORDER BY` (as this page says), `LAST_VALUE` returns the last value of the rows up to the current row and the rows with the same `word_count`, not of the whole partition. The window syntax on this page shows one `ORDER BY` expression, so no tie-breaker is added, and a sentence before the examples says that the order of `displeasure` and `instruments`, which have the same `word_count`, is not fixed.'),
    ('legacy-sql/legacy-sql-2.md',
     "```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   CUME_DIST() OVER (PARTITION BY corpus ORDER BY word_count DESC) cume_dist,\nFROM\n   [bigquery-public-data:samples.shakespeare]\nWHERE\n   corpus='othello' and length(word) > 10\nLIMIT 5\n",
     'Adapted (not in the official docs): replaced the table with the 5 rows that the result shows, defined by `SELECT` statements, so that the window reads the same rows as the shown result.\n\n```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   CUME_DIST() OVER (PARTITION BY corpus ORDER BY word_count DESC) cume_dist,\nFROM\n   (SELECT "othello" AS corpus, "handkerchief" AS word, 29 AS word_count),\n   (SELECT "othello" AS corpus, "satisfaction" AS word, 5 AS word_count),\n   (SELECT "othello" AS corpus, "displeasure" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "instruments" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "circumstance" AS word, 3 AS word_count)\nWHERE\n   corpus=\'othello\' and length(word) > 10\nLIMIT 5\n',
     None),
    ('legacy-sql/legacy-sql-2.md',
     "```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   LEAD(word, 1) OVER (PARTITION BY corpus ORDER BY word_count DESC) lead,\nFROM\n   [bigquery-public-data:samples.shakespeare]\nWHERE\n   corpus='othello' and length(word) > 10\nLIMIT 5\n",
     'Adapted (not in the official docs): replaced the table with the 5 rows that the result shows, defined by `SELECT` statements, so that the window reads the same rows as the shown result. Because `displeasure` and `instruments` have the same `word_count`, the result below is one possible output.\n\n```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   LEAD(word, 1) OVER (PARTITION BY corpus ORDER BY word_count DESC) lead,\nFROM\n   (SELECT "othello" AS corpus, "handkerchief" AS word, 29 AS word_count),\n   (SELECT "othello" AS corpus, "satisfaction" AS word, 5 AS word_count),\n   (SELECT "othello" AS corpus, "displeasure" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "instruments" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "circumstance" AS word, 3 AS word_count)\nWHERE\n   corpus=\'othello\' and length(word) > 10\nLIMIT 5\n',
     None),
    ('legacy-sql/legacy-sql-2.md',
     "```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   NTILE(2) OVER (PARTITION BY corpus ORDER BY word_count DESC) ntile,\nFROM\n   [bigquery-public-data:samples.shakespeare]\nWHERE\n   corpus='othello' and length(word) > 10\nLIMIT 5\n",
     'Adapted (not in the official docs): replaced the table with the 5 rows that the result shows, defined by `SELECT` statements, so that the window reads the same rows as the shown result. Because `displeasure` and `instruments` have the same `word_count`, the result below is one possible output.\n\n```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   NTILE(2) OVER (PARTITION BY corpus ORDER BY word_count DESC) ntile,\nFROM\n   (SELECT "othello" AS corpus, "handkerchief" AS word, 29 AS word_count),\n   (SELECT "othello" AS corpus, "satisfaction" AS word, 5 AS word_count),\n   (SELECT "othello" AS corpus, "displeasure" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "instruments" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "circumstance" AS word, 3 AS word_count)\nWHERE\n   corpus=\'othello\' and length(word) > 10\nLIMIT 5\n',
     None),
    ('legacy-sql/legacy-sql-2.md',
     "```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   PERCENT_RANK() OVER (PARTITION BY corpus ORDER BY word_count DESC) p_rank,\nFROM\n   [bigquery-public-data:samples.shakespeare]\nWHERE\n   corpus='othello' and length(word) > 10\nLIMIT 5\n",
     'Adapted (not in the official docs): replaced the table with the 5 rows that the result shows, defined by `SELECT` statements, so that the window reads the same rows as the shown result.\n\n```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   PERCENT_RANK() OVER (PARTITION BY corpus ORDER BY word_count DESC) p_rank,\nFROM\n   (SELECT "othello" AS corpus, "handkerchief" AS word, 29 AS word_count),\n   (SELECT "othello" AS corpus, "satisfaction" AS word, 5 AS word_count),\n   (SELECT "othello" AS corpus, "displeasure" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "instruments" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "circumstance" AS word, 3 AS word_count)\nWHERE\n   corpus=\'othello\' and length(word) > 10\nLIMIT 5\n',
     None),
    ('legacy-sql/legacy-sql-2.md',
     "```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   RATIO_TO_REPORT(word_count) OVER (PARTITION BY corpus ORDER BY word_count DESC) r_to_r,\nFROM\n   [bigquery-public-data:samples.shakespeare]\nWHERE\n   corpus='othello' and length(word) > 10\nLIMIT 5\n",
     'Adapted (not in the official docs): replaced the table with the 5 rows that the result shows, defined by `SELECT` statements, so that the window reads the same rows as the shown result.\n\n```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   RATIO_TO_REPORT(word_count) OVER (PARTITION BY corpus ORDER BY word_count DESC) r_to_r,\nFROM\n   (SELECT "othello" AS corpus, "handkerchief" AS word, 29 AS word_count),\n   (SELECT "othello" AS corpus, "satisfaction" AS word, 5 AS word_count),\n   (SELECT "othello" AS corpus, "displeasure" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "instruments" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "circumstance" AS word, 3 AS word_count)\nWHERE\n   corpus=\'othello\' and length(word) > 10\nLIMIT 5\n',
     None),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '| `SOME(x)` | `IFNULL(`[`LOGICAL_OR(x)`](../googlesql-syntax/operators.md#logical-operators)`, false)` |',
     '| `SOME(x)` | `IFNULL(`[`LOGICAL_OR(x)`](../googlesql-functions/aggregate_functions.md#logical_or)`, false)` |',
     None),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '| `EVERY(x)` | `IFNULL(`[`LOGICAL_AND(x)`](../googlesql-syntax/operators.md#logical-operators)`, true)` |',
     '| `EVERY(x)` | `IFNULL(`[`LOGICAL_AND(x)`](../googlesql-functions/aggregate_functions.md#logical_and)`, true)` |',
     '- Corrected from the official docs: the function comparison table linked `LOGICAL_OR` and `LOGICAL_AND`, which replace `SOME` and `EVERY`, to the logical operators (`AND`, `OR`, `NOT`) in googlesql-syntax/operators.md. The links now point to the aggregate functions `LOGICAL_OR` and `LOGICAL_AND` in googlesql-functions/aggregate_functions.md.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     'Another option is to filter on the `_TABLE_SUFFIX` pseudocolumn. For more information, see',
     'If the data is in a separate table for each date (date-sharded tables) instead of one\npartitioned table, query them through a wildcard table and filter on the `_TABLE_SUFFIX`\npseudocolumn instead. `_TABLE_SUFFIX` is the part of a table name that the wildcard\nmatches, so it does not select a partition of one table. For more information, see',
     '- Corrected from the official docs: after the partition example, the text offered filtering on `_TABLE_SUFFIX` as another option. `_TABLE_SUFFIX` contains the values matched by the table wildcard (https://docs.cloud.google.com/bigquery/docs/querying-wildcard-tables , retrieved 2026-11-20), so it cannot select a partition of the single partitioned table in the example. The sentence now limits it to date-sharded tables queried through a wildcard table.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     'Legacy SQL associates columns by name instead of by position. To get the same behavior in GoogleSQL, use `UNION ALL BY NAME`.',
     'Legacy SQL associates columns by name instead of by position. To get the same behavior in GoogleSQL, use `UNION ALL BY NAME` when both inputs have the same set of column names, in any order.\n`UNION ALL BY NAME` raises an error if a column of one input is missing from the other. For inputs with different columns, use `FULL OUTER UNION ALL BY NAME`, which returns the columns of both inputs and adds `NULL` for a column that an input lacks.',
     '- Corrected from the official docs: the comma operator section translates the legacy SQL comma between tables to `UNION ALL BY NAME` without a condition. In googlesql-syntax/query-syntax-3.md, `BY NAME` requires both inputs to have the same set of column names and raises an error otherwise, while `FULL [OUTER]` with `BY NAME` returns all columns and adds `NULL` for the missing ones. A sentence that says which form to use for inputs with different columns is added.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '```sql\n#legacySQL\nSELECT\n  max,\n  ROUND((max-32)*5/9,1) celsius,\n  year\nFROM\n  TABLE_QUERY([bigquery-public-data:noaa_gsod],\n               \'REGEXP_MATCH(table_id, r"0$")\')\nWHERE\n  max != 9999.9 # code for missing data\n  AND max > 100 # to improve ORDER BY performance\nORDER BY\n  max DESC\n',
     'Adapted (not in the official docs): matched the whole table name, so that only the tables for years that end in `0` match.\n\n```sql\n#legacySQL\nSELECT\n  max,\n  ROUND((max-32)*5/9,1) celsius,\n  year\nFROM\n  TABLE_QUERY([bigquery-public-data:noaa_gsod],\n               \'REGEXP_MATCH(table_id, r"^gsod[0-9]{3}0$")\')\nWHERE\n  max != 9999.9 # code for missing data\n  AND max > 100 # to improve ORDER BY performance\nORDER BY\n  max DESC\n',
     '- Corrected from the official docs: the example that finds the maximum temperatures across all years that end in `0` matched `0$` against the table name in legacy SQL and against `_TABLE_SUFFIX` in GoogleSQL, so a table such as `gsod2021_backup0` also matched. The expressions are changed to `^gsod[0-9]{3}0$` (legacy SQL, with `[0-9]` because the escapes listed for legacy SQL strings do not include `\\d`) and `^[0-9]{3}0$` (GoogleSQL), as in the following example.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '```sql\n#GoogleSQL\nSELECT\n  max,\n  ROUND((max-32)*5/9,1) celsius,\n  year\nFROM\n  `bigquery-public-data.noaa_gsod.gsod*`\nWHERE\n  max != 9999.9 # code for missing data\n  AND max > 100 # to improve ORDER BY performance\n  AND REGEXP_CONTAINS(_TABLE_SUFFIX, r"0$")\nORDER BY\n  max DESC\n',
     'Adapted (not in the official docs): matched the whole suffix, so that only the tables for years that end in `0` match.\n\n```sql\n#GoogleSQL\nSELECT\n  max,\n  ROUND((max-32)*5/9,1) celsius,\n  year\nFROM\n  `bigquery-public-data.noaa_gsod.gsod*`\nWHERE\n  max != 9999.9 # code for missing data\n  AND max > 100 # to improve ORDER BY performance\n  AND REGEXP_CONTAINS(_TABLE_SUFFIX, r"^[0-9]{3}0$")\nORDER BY\n  max DESC\n',
     None),
    ('legacy-sql/migrating-from-legacy-sql.md',
     "```sql\n#GoogleSQL\nWITH SeattleWeather AS (\n  SELECT *\n  FROM `bigquery-public-data.noaa_gsod.gsod2015`\n  WHERE stn = '994014'\n)\nSELECT\n  COUNTIF(max >= 70) /\n    (SELECT COUNT(*) FROM SeattleWeather) AS warm_days_fraction\nFROM SeattleWeather;\n",
     "Adapted (not in the official docs): left out the days whose `max` is the missing-data code `9999.9`, so that the warm days and the total both count only the days with a reading, and used `SAFE_DIVIDE`, so that the query returns `NULL` instead of failing when no day has a reading.\n\n```sql\n#GoogleSQL\nWITH SeattleWeather AS (\n  SELECT *\n  FROM `bigquery-public-data.noaa_gsod.gsod2015`\n  WHERE stn = '994014'\n    AND max != 9999.9\n)\nSELECT\n  SAFE_DIVIDE(COUNTIF(max >= 70),\n    (SELECT COUNT(*) FROM SeattleWeather)) AS warm_days_fraction\nFROM SeattleWeather;\n",
     '- Corrected from the official docs: the query that computes the fraction of warm days in Seattle counted every row of the station, including rows whose `max` is `9999.9`, which the GSOD examples on this page mark as the code for missing data. Those days were in the total, and `COUNTIF(max >= 70)` counted them as warm. The `SeattleWeather` subquery now keeps only the rows with `max != 9999.9`, which also leaves out `NULL` values, so both counts use the same observed days. If no day of the station has a reading, both counts are 0 and the division `/` fails, so the query now divides with `SAFE_DIVIDE`, which is equivalent to the division operator but returns `NULL` if an error occurs (see `SAFE_DIVIDE` in [Mathematical functions](../googlesql-functions/mathematical_functions.md#safe_divide)).'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     'These functions are not supported in GoogleSQL, but they can be migrated using a filter on `_TABLE_SUFFIX` pseudocolumn.',
     'These functions are not supported in GoogleSQL, but they can be migrated using a filter on `_TABLE_SUFFIX` pseudocolumn. A filter on `_TABLE_SUFFIX` reads only the tables that exist, so a query migrated from `TABLE_DATE_RANGE_STRICT`, which fails when a daily table in the range is missing, also has to check that every table exists, as in [The TABLE_DATE_RANGE_STRICT function](#the-table_date_range_strict-function) below.',
     '- Corrected from the official docs: the text said that the table wildcard functions, `TABLE_DATE_RANGE_STRICT` among them, can be migrated with a filter on `_TABLE_SUFFIX`. `TABLE_DATE_RANGE_STRICT` fails when a daily table in the range is missing (legacy-sql/legacy-sql-2.md), while a wildcard table with a `_TABLE_SUFFIX` filter reads the tables that exist, so the sentence now points to the existence check in the `TABLE_DATE_RANGE_STRICT` section of this page.'),
    ('legacy-sql/legacy-sql-2.md',
     "```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   DENSE_RANK() OVER (PARTITION BY corpus ORDER BY word_count DESC) dense_rank,\nFROM\n   [bigquery-public-data:samples.shakespeare]\nWHERE\n   corpus='othello' and length(word) > 10\nLIMIT 5\n",
     'Adapted (not in the official docs): replaced the table with the 5 rows that the result shows, defined by `SELECT` statements, so that the window reads the same rows as the shown result.\n\n```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   DENSE_RANK() OVER (PARTITION BY corpus ORDER BY word_count DESC) dense_rank,\nFROM\n   (SELECT "othello" AS corpus, "handkerchief" AS word, 29 AS word_count),\n   (SELECT "othello" AS corpus, "satisfaction" AS word, 5 AS word_count),\n   (SELECT "othello" AS corpus, "displeasure" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "instruments" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "circumstance" AS word, 3 AS word_count)\nWHERE\n   corpus=\'othello\' and length(word) > 10\nLIMIT 5\n',
     None),
    ('legacy-sql/legacy-sql-2.md',
     "```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   LAG(word, 1) OVER (PARTITION BY corpus ORDER BY word_count DESC) lag,\nFROM\n   [bigquery-public-data:samples.shakespeare]\nWHERE\n   corpus='othello' and length(word) > 10\nLIMIT 5\n",
     'Adapted (not in the official docs): replaced the table with the 5 rows that the result shows, defined by `SELECT` statements, so that the window reads the same rows as the shown result. Because `displeasure` and `instruments` have the same `word_count`, the result below is one possible output.\n\n```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   LAG(word, 1) OVER (PARTITION BY corpus ORDER BY word_count DESC) lag,\nFROM\n   (SELECT "othello" AS corpus, "handkerchief" AS word, 29 AS word_count),\n   (SELECT "othello" AS corpus, "satisfaction" AS word, 5 AS word_count),\n   (SELECT "othello" AS corpus, "displeasure" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "instruments" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "circumstance" AS word, 3 AS word_count)\nWHERE\n   corpus=\'othello\' and length(word) > 10\nLIMIT 5\n',
     None),
    ('legacy-sql/legacy-sql-2.md',
     "```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   PERCENTILE_CONT(0.5) OVER (PARTITION BY corpus ORDER BY word_count DESC) p_cont,\nFROM\n   [bigquery-public-data:samples.shakespeare]\nWHERE\n   corpus='othello' and length(word) > 10\nLIMIT 5\n",
     'Adapted (not in the official docs): replaced the table with the 5 rows that the result shows, defined by `SELECT` statements, so that the window reads the same rows as the shown result.\n\n```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   PERCENTILE_CONT(0.5) OVER (PARTITION BY corpus ORDER BY word_count DESC) p_cont,\nFROM\n   (SELECT "othello" AS corpus, "handkerchief" AS word, 29 AS word_count),\n   (SELECT "othello" AS corpus, "satisfaction" AS word, 5 AS word_count),\n   (SELECT "othello" AS corpus, "displeasure" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "instruments" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "circumstance" AS word, 3 AS word_count)\nWHERE\n   corpus=\'othello\' and length(word) > 10\nLIMIT 5\n',
     None),
    ('legacy-sql/legacy-sql-2.md',
     "```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   PERCENTILE_DISC(0.5) OVER (PARTITION BY corpus ORDER BY word_count DESC) p_disc,\nFROM\n   [bigquery-public-data:samples.shakespeare]\nWHERE\n   corpus='othello' and length(word) > 10\nLIMIT 5\n",
     'Adapted (not in the official docs): replaced the table with the 5 rows that the result shows, defined by `SELECT` statements, so that the window reads the same rows as the shown result.\n\n```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   PERCENTILE_DISC(0.5) OVER (PARTITION BY corpus ORDER BY word_count DESC) p_disc,\nFROM\n   (SELECT "othello" AS corpus, "handkerchief" AS word, 29 AS word_count),\n   (SELECT "othello" AS corpus, "satisfaction" AS word, 5 AS word_count),\n   (SELECT "othello" AS corpus, "displeasure" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "instruments" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "circumstance" AS word, 3 AS word_count)\nWHERE\n   corpus=\'othello\' and length(word) > 10\nLIMIT 5\n',
     None),
    ('legacy-sql/legacy-sql-2.md',
     "```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   RANK() OVER (PARTITION BY corpus ORDER BY word_count DESC) rank,\nFROM\n   [bigquery-public-data:samples.shakespeare]\nWHERE\n   corpus='othello' and length(word) > 10\nLIMIT 5\n",
     'Adapted (not in the official docs): replaced the table with the 5 rows that the result shows, defined by `SELECT` statements, so that the window reads the same rows as the shown result.\n\n```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   RANK() OVER (PARTITION BY corpus ORDER BY word_count DESC) rank,\nFROM\n   (SELECT "othello" AS corpus, "handkerchief" AS word, 29 AS word_count),\n   (SELECT "othello" AS corpus, "satisfaction" AS word, 5 AS word_count),\n   (SELECT "othello" AS corpus, "displeasure" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "instruments" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "circumstance" AS word, 3 AS word_count)\nWHERE\n   corpus=\'othello\' and length(word) > 10\nLIMIT 5\n',
     None),
    ('legacy-sql/legacy-sql-2.md',
     "```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   ROW_NUMBER() OVER (PARTITION BY corpus ORDER BY word_count DESC) row_num,\nFROM\n   [bigquery-public-data:samples.shakespeare]\nWHERE\n   corpus='othello' and length(word) > 10\nLIMIT 5\n",
     'Adapted (not in the official docs): replaced the table with the 5 rows that the result shows, defined by `SELECT` statements, so that the window reads the same rows as the shown result. Because `displeasure` and `instruments` have the same `word_count`, the result below is one possible output.\n\n```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   ROW_NUMBER() OVER (PARTITION BY corpus ORDER BY word_count DESC) row_num,\nFROM\n   (SELECT "othello" AS corpus, "handkerchief" AS word, 29 AS word_count),\n   (SELECT "othello" AS corpus, "satisfaction" AS word, 5 AS word_count),\n   (SELECT "othello" AS corpus, "displeasure" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "instruments" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "circumstance" AS word, 3 AS word_count)\nWHERE\n   corpus=\'othello\' and length(word) > 10\nLIMIT 5\n',
     None),
    ('legacy-sql/legacy-sql-2.md',
     "```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   LAST_VALUE(word) OVER (PARTITION BY corpus ORDER BY word_count DESC) lv,\nFROM\n   [bigquery-public-data:samples.shakespeare]\nWHERE\n   corpus='othello' and length(word) > 10\nLIMIT 1\n",
     'Adapted (not in the official docs): replaced the table with the 5 rows that the other window examples show and `imperfectly`, defined by `SELECT` statements, set the window frame to the whole partition, and returned every row in a fixed order, so that each row shows the last value of the partition.\n\n```sql\n#legacySQL\nSELECT\n   word,\n   word_count,\n   LAST_VALUE(word) OVER (PARTITION BY corpus ORDER BY word_count DESC\n      ROWS BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING) lv,\nFROM\n   (SELECT "othello" AS corpus, "handkerchief" AS word, 29 AS word_count),\n   (SELECT "othello" AS corpus, "satisfaction" AS word, 5 AS word_count),\n   (SELECT "othello" AS corpus, "displeasure" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "instruments" AS word, 4 AS word_count),\n   (SELECT "othello" AS corpus, "circumstance" AS word, 3 AS word_count),\n   (SELECT "othello" AS corpus, "imperfectly" AS word, 1 AS word_count)\nWHERE\n   corpus=\'othello\' and length(word) > 10\nORDER BY\n   word_count DESC,\n   word\n',
     None),
    ('legacy-sql/migrating-from-legacy-sql.md',
     "```sql\n#GoogleSQL\nWITH WashingtonStations AS (\n  SELECT weather.stn AS station_id, ANY_VALUE(station.name) AS name\n  FROM `bigquery-public-data.noaa_gsod.stations` AS station\n  INNER JOIN `bigquery-public-data.noaa_gsod.gsod2015` AS weather\n  ON station.usaf = weather.stn\n  WHERE station.state = 'WA' AND station.usaf != '999999'\n  GROUP BY station_id\n)\nSELECT washington_stations.name,\n  (SELECT COUNT(*)\n   FROM `bigquery-public-data.noaa_gsod.gsod2015` AS weather\n   WHERE washington_stations.station_id = weather.stn\n   AND max >= 70) AS warm_days\nFROM WashingtonStations AS washington_stations\nORDER BY warm_days DESC;\n",
     "Adapted (not in the official docs): left out the days whose `max` is the missing-data code `9999.9`, so that they are not counted as warm days.\n\n```sql\n#GoogleSQL\nWITH WashingtonStations AS (\n  SELECT weather.stn AS station_id, ANY_VALUE(station.name) AS name\n  FROM `bigquery-public-data.noaa_gsod.stations` AS station\n  INNER JOIN `bigquery-public-data.noaa_gsod.gsod2015` AS weather\n  ON station.usaf = weather.stn\n  WHERE station.state = 'WA' AND station.usaf != '999999'\n  GROUP BY station_id\n)\nSELECT washington_stations.name,\n  (SELECT COUNT(*)\n   FROM `bigquery-public-data.noaa_gsod.gsod2015` AS weather\n   WHERE washington_stations.station_id = weather.stn\n   AND max >= 70\n   AND max != 9999.9) AS warm_days\nFROM WashingtonStations AS washington_stations\nORDER BY warm_days DESC;\n",
     '- Corrected from the official docs: the correlated subquery that counts the warm days of each Washington station counted the rows with `max >= 70`, which include the rows whose `max` is `9999.9`, the code for missing data in the GSOD examples on this page. The subquery now also requires `max != 9999.9`, so `warm_days` and the order of the stations count only days with a reading.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '```sql\n#GoogleSQL\nSELECT COUNT(*)\nFROM `bigquery-public-data.noaa_gsod.*`\nWHERE _TABLE_SUFFIX IN ("gsod2010", "gsod2011");\n',
     'Adapted (not in the official docs): narrowed the wildcard to the tables whose names start with `gsod`, so that it does not also match other tables of the dataset, such as `stations`.\n\n```sql\n#GoogleSQL\nSELECT COUNT(*)\nFROM `bigquery-public-data.noaa_gsod.gsod*`\nWHERE _TABLE_SUFFIX IN ("2010", "2011");\n',
     '- Corrected from the official docs: the GoogleSQL query that counts the rows of `gsod2010` and `gsod2011` used the wildcard table `bigquery-public-data.noaa_gsod.*`, which also matches other tables of the dataset, such as `stations`, used in other examples on this page. The official page on wildcard tables says that all tables that match the wildcard are matched even with an equality filter on `_TABLE_SUFFIX`, so a table with a different schema can make the query fail, and that BigQuery uses the schema of the most recently created table that matches the wildcard (https://docs.cloud.google.com/bigquery/docs/querying-wildcard-tables, retrieved 2026-11-20). The query now uses `noaa_gsod.gsod*` with `_TABLE_SUFFIX IN ("2010", "2011")`, as the later examples on this page do.'),
    ('legacy-sql/migrating-from-legacy-sql.md',
     '| NET.PUBLIC _SUFFIX |',
     '| NET.PUBLIC_SUFFIX |',
     '- Corrected from the official docs: a column heading of the URL function comparison table read `NET.PUBLIC _SUFFIX`, with a space, while the function is `NET.PUBLIC_SUFFIX`, as the text before the table names it.'),
    ('legacy-sql/legacy-sql-2.md',
     ':   Returns the ratio of each value to the sum of the values, as a double between 0 and 1.',
     ':   Returns the ratio of each value to the sum of the values, as a double.',
     '- Corrected from the official docs: the description of `RATIO_TO_REPORT` said that the ratio is a double between 0 and 1. Each value is divided by the sum of the values, so a negative value can give a ratio outside that range (for the values 3 and -1, the sum is 2 and the ratios are 1.5 and -0.5). The range is left out of the description; in the example, every `word_count` is positive, so the ratios are between 0 and 1 and add up to 1.'),
    ('legacy-sql/legacy-sql-2.md',
     '| word | word_count | lv |\n|---|---|---|\n| imperfectly | 1 | imperfectly |',
     '| word | word_count | lv |\n|---|---|---|\n| handkerchief | 29 | imperfectly |\n| satisfaction | 5 | imperfectly |\n| displeasure | 4 | imperfectly |\n| instruments | 4 | imperfectly |\n| circumstance | 3 | imperfectly |\n| imperfectly | 1 | imperfectly |',
     None),
    ('legacy-sql/migrating-from-legacy-sql.md',
     'In the following table, gray text color indicates results\nthat are the same between legacy and GoogleSQL.',
     'The following table compares the results of the legacy SQL and GoogleSQL functions for each URL.',
     '- Adapted from the official docs: the sentence before the URL function comparison table said that gray text color marks the results that are the same in legacy SQL and GoogleSQL. Colors are not kept in this Markdown table, so the sentence now only says what the table compares; compare `HOST` with `NET.HOST`, `TLD` with `NET.PUBLIC_SUFFIX` and `DOMAIN` with `NET.REG_DOMAIN` to see which results are the same.'),
    ('legacy-sql/migrating-from-legacy-sql.md', 'Adapted (not in the official docs): checked which tables exist with the `table_name` column of `INFORMATION_SCHEMA.TABLES`, instead of the `_TABLE_SUFFIX` values of the rows that the wildcard table returns, counted only base tables, and listed the suffixes of the dates in a literal `IN` condition in the wildcard filter.\n\n```sql\n#GoogleSQL\nWITH MissingTables AS (\n  SELECT\n    STRING_AGG(FORMAT_DATE(\'%Y%m%d\', day), \', \') AS missing_suffixes\n  FROM\n    UNNEST(GENERATE_DATE_ARRAY(DATE \'2016-05-01\', DATE \'2016-05-09\')) AS day\n  WHERE\n    FORMAT_DATE(\'%Y%m%d\', day) NOT IN (\n      SELECT SUBSTR(table_name, LENGTH(\'sea_weather_\') + 1)\n      FROM mydataset.INFORMATION_SCHEMA.TABLES\n      WHERE STARTS_WITH(table_name, \'sea_weather_\')\n        AND table_type = \'BASE TABLE\'\n    )\n)\nSELECT\n  IF(missing_suffixes IS NOT NULL,\n    ERROR(FORMAT("Not found suffixes: %s", missing_suffixes)),\n    (\n      SELECT ROUND(AVG(TemperatureF),1)\n      FROM `mydataset.sea_weather_*`\n      WHERE _TABLE_SUFFIX IN (\'20160501\', \'20160502\', \'20160503\', \'20160504\', \'20160505\',\n          \'20160506\', \'20160507\', \'20160508\', \'20160509\')\n    )\n  ) AS AVG_TEMP_F\nFROM MissingTables\n```\n', 'Adapted (not in the official docs): checked which tables exist with the `table_name` column of `INFORMATION_SCHEMA.TABLES`, instead of the `_TABLE_SUFFIX` values of the rows that the wildcard table returns, and listed the suffixes of the dates in a literal `IN` condition in the wildcard filter. The example assumes that the daily tables are standard tables (`table_type` `BASE TABLE`): it reports the dates that have no table and the dates whose table has another table type, such as `CLONE` or `SNAPSHOT`, in separate errors.\n\n```sql\n#GoogleSQL\nWITH Days AS (\n  SELECT FORMAT_DATE(\'%Y%m%d\', day) AS suffix\n  FROM UNNEST(GENERATE_DATE_ARRAY(DATE \'2016-05-01\', DATE \'2016-05-09\')) AS day\n),\nCheckedTables AS (\n  SELECT\n    STRING_AGG(IF(t.table_name IS NULL, d.suffix, NULL), \', \' ORDER BY d.suffix)\n      AS missing_suffixes,\n    STRING_AGG(IF(t.table_type != \'BASE TABLE\', d.suffix, NULL), \', \' ORDER BY d.suffix)\n      AS non_base_table_suffixes\n  FROM Days AS d\n  LEFT JOIN mydataset.INFORMATION_SCHEMA.TABLES AS t\n    ON t.table_name = CONCAT(\'sea_weather_\', d.suffix)\n)\nSELECT\n  CASE\n    WHEN missing_suffixes IS NOT NULL THEN\n      ERROR(FORMAT("Not found suffixes: %s", missing_suffixes))\n    WHEN non_base_table_suffixes IS NOT NULL THEN\n      ERROR(FORMAT("Not base tables: %s", non_base_table_suffixes))\n    ELSE (\n      SELECT ROUND(AVG(TemperatureF),1)\n      FROM `mydataset.sea_weather_*`\n      WHERE _TABLE_SUFFIX IN (\'20160501\', \'20160502\', \'20160503\', \'20160504\', \'20160505\',\n          \'20160506\', \'20160507\', \'20160508\', \'20160509\')\n    )\n  END AS AVG_TEMP_F\nFROM CheckedTables\n```\n', '- Adapted (not in the official docs): the two `TABLE_DATE_RANGE_STRICT` migration examples assume that the daily tables are standard tables. `INFORMATION_SCHEMA.TABLES` gives other table types, such as `CLONE` and `SNAPSHOT`, their own `table_type` values (information-schema/tables.md), so the examples join the dates to all the tables of the dataset and report a missing table ("Not found suffixes") and a table of another type ("Not base tables") in separate errors, instead of reporting both as missing.'),
    ('legacy-sql/migrating-from-legacy-sql.md', 'Adapted (not in the official docs): checked which tables exist with the `table_name` column of `INFORMATION_SCHEMA.TABLES`, instead of the `_TABLE_SUFFIX` values of the rows that the wildcard table returns, counted only base tables, and listed the suffixes of the dates in a literal `IN` condition in the wildcard filter.\n\n```sql\n#GoogleSQL\nBEGIN\n  DECLARE missing_suffixes STRING;\n\n  SET missing_suffixes = (\n    SELECT STRING_AGG(FORMAT_DATE(\'%Y%m%d\', day), \', \')\n    FROM UNNEST(GENERATE_DATE_ARRAY(DATE \'2016-05-01\', DATE \'2016-05-09\')) AS day\n    WHERE FORMAT_DATE(\'%Y%m%d\', day) NOT IN (\n      SELECT SUBSTR(table_name, LENGTH(\'sea_weather_\') + 1)\n      FROM mydataset.INFORMATION_SCHEMA.TABLES\n      WHERE STARTS_WITH(table_name, \'sea_weather_\')\n        AND table_type = \'BASE TABLE\'\n    )\n  );\n\n  -- Raise error or run query\n  IF missing_suffixes IS NOT NULL THEN\n    SELECT ERROR(FORMAT("Not found suffixes: %s", missing_suffixes));\n  ELSE\n    SELECT\n      ROUND(AVG(TemperatureF),1) AS AVG_TEMP_F\n    FROM\n      `mydataset.sea_weather_*`\n    WHERE\n      _TABLE_SUFFIX IN (\'20160501\', \'20160502\', \'20160503\', \'20160504\', \'20160505\',\n        \'20160506\', \'20160507\', \'20160508\', \'20160509\');\n  END IF;\nEND;\n```\n', 'Adapted (not in the official docs): checked which tables exist with the `table_name` column of `INFORMATION_SCHEMA.TABLES`, instead of the `_TABLE_SUFFIX` values of the rows that the wildcard table returns, and listed the suffixes of the dates in a literal `IN` condition in the wildcard filter. The example assumes that the daily tables are standard tables (`table_type` `BASE TABLE`): it reports the dates that have no table and the dates whose table has another table type, such as `CLONE` or `SNAPSHOT`, in separate errors.\n\n```sql\n#GoogleSQL\nBEGIN\n  DECLARE missing_suffixes STRING;\n  DECLARE non_base_table_suffixes STRING;\n\n  SET (missing_suffixes, non_base_table_suffixes) = (\n    SELECT AS STRUCT\n      STRING_AGG(IF(t.table_name IS NULL, d.suffix, NULL), \', \' ORDER BY d.suffix),\n      STRING_AGG(IF(t.table_type != \'BASE TABLE\', d.suffix, NULL), \', \' ORDER BY d.suffix)\n    FROM (\n      SELECT FORMAT_DATE(\'%Y%m%d\', day) AS suffix\n      FROM UNNEST(GENERATE_DATE_ARRAY(DATE \'2016-05-01\', DATE \'2016-05-09\')) AS day\n    ) AS d\n    LEFT JOIN mydataset.INFORMATION_SCHEMA.TABLES AS t\n      ON t.table_name = CONCAT(\'sea_weather_\', d.suffix)\n  );\n\n  -- Raise error or run query\n  IF missing_suffixes IS NOT NULL THEN\n    SELECT ERROR(FORMAT("Not found suffixes: %s", missing_suffixes));\n  ELSEIF non_base_table_suffixes IS NOT NULL THEN\n    SELECT ERROR(FORMAT("Not base tables: %s", non_base_table_suffixes));\n  ELSE\n    SELECT\n      ROUND(AVG(TemperatureF),1) AS AVG_TEMP_F\n    FROM\n      `mydataset.sea_weather_*`\n    WHERE\n      _TABLE_SUFFIX IN (\'20160501\', \'20160502\', \'20160503\', \'20160504\', \'20160505\',\n        \'20160506\', \'20160507\', \'20160508\', \'20160509\');\n  END IF;\nEND;\n```\n', None),
    ('legacy-sql/migrating-from-legacy-sql.md', 'see\n[BigQuery SQL dialects](https://docs.cloud.google.com/bigquery/docs/introduction-sql#bigquery-sql-dialects).\n', "see\n[BigQuery SQL dialects](https://docs.cloud.google.com/bigquery/docs/introduction-sql#bigquery-sql-dialects).\n\nIn the official docs, the GoogleSQL examples on this page start with the line `#GoogleSQL`. The SQL section of [BigQuery SQL dialects](https://docs.cloud.google.com/bigquery/docs/introduction-sql#bigquery-sql-dialects) lists `#standardSQL` and `#legacySQL` as the query prefixes that set the dialect and does not list `#GoogleSQL`, so on this page the first line of those examples is changed to `#standardSQL`. You can also select GoogleSQL in the request, such as with `bq query --use_legacy_sql=false` (for `bq query`, the default value of `--use_legacy_sql` is `true` if the configuration setting is not specified). (Added; see Notes.)\n", '- Added (not in the official docs): a paragraph under Enabling GoogleSQL says that the `#GoogleSQL` first line of the GoogleSQL examples is not one of the query prefixes that https://docs.cloud.google.com/bigquery/docs/introduction-sql lists in its SQL section (`#standardSQL` and `#legacySQL`, "not case-sensitive, must precede the query, and must be separated from the query by a newline character"; fetched 2026-11-20 UTC), and that GoogleSQL can also be selected with `--use_legacy_sql=false`, whose `bq query` default is `true` when the configuration setting is not specified (bq-cli/bq-cli-reference-2.md). The first line of every GoogleSQL example on this page is changed from `#GoogleSQL` to `#standardSQL`, with an Adapted line before each example; the rest of each example is as in the official docs or as noted.'),
    ('legacy-sql/migrating-from-legacy-sql.md', 'so that they are not counted as warm days.\n\n```sql\n#GoogleSQL\nWITH WashingtonStations AS (\n  SELECT weather.stn AS station_id, ANY_VALUE(station.name) AS name\n', 'so that they are not counted as warm days. A GSOD station is identified by the pair of its USAF and WBAN numbers, so the join, the grouping and the correlated condition use both `usaf` / `stn` and `wban`.\n\n```sql\n#GoogleSQL\nWITH WashingtonStations AS (\n  SELECT weather.stn AS station_id, weather.wban AS station_wban,\n    ANY_VALUE(station.name) AS name\n', '- Corrected from the official docs: the correlated subquery example identifies the Washington stations by `usaf` / `stn` only: it joins `stations` to `gsod2015` on `station.usaf = weather.stn`, groups by that ID and counts the warm days with `washington_stations.station_id = weather.stn`. GSOD stations are identified by the pair of USAF and WBAN numbers (both tables have a `wban` column), so the days of other stations with the same USAF number could be counted under one name. The join, the `GROUP BY` and the correlated condition now also compare `wban`.'),
    ('legacy-sql/migrating-from-legacy-sql.md', "  ON station.usaf = weather.stn\n  WHERE station.state = 'WA' AND station.usaf != '999999'\n  GROUP BY station_id\n)", "  ON station.usaf = weather.stn AND station.wban = weather.wban\n  WHERE station.state = 'WA' AND station.usaf != '999999'\n  GROUP BY station_id, station_wban\n)", None),
    ('legacy-sql/migrating-from-legacy-sql.md', '   WHERE washington_stations.station_id = weather.stn\n   AND max >= 70', '   WHERE washington_stations.station_id = weather.stn\n   AND washington_stations.station_wban = weather.wban\n   AND max >= 70', None),
    ('legacy-sql/legacy-sql-2.md', 'All of the URL parsing functions expect lower-case characters. Upper-case characters in the URL will result in a NULL or otherwise incorrect result. Consider passing input to this function through LOWER() if your data has mixed casing.\n', 'The URL parsing functions expect lower-case characters, and upper-case characters affect them differently (corrected; see Notes): in the comparison table of the migration guide, for `"http://x.Co.uk"`, `HOST` keeps the case of the input and returns `"x.Co.uk"`, while `TLD` returns `".uk"` and `DOMAIN` returns `"Co.uk"`, because they don\'t recognize the upper-case suffix `.Co.uk`. Pass the input through LOWER() if your data has mixed casing and the result depends on recognizing the suffix, as with `TLD` and `DOMAIN`, or when you compare host names.\n', '- Corrected from the official docs: the URL function notes say "All of the URL parsing functions expect lower-case characters. Upper-case characters in the URL will result in a NULL or otherwise incorrect result. Consider passing input to this function through LOWER() if your data has mixed casing.", but the comparison table in legacy-sql/migrating-from-legacy-sql.md gives, for `"http://x.Co.uk"`, `HOST` `"x.Co.uk"` (the host with its original case), `TLD` `".uk"` and `DOMAIN` `"Co.uk"` (the two-part suffix `.co.uk` is not recognized, compare `TLD(\'http://www.google.co.uk:80/index.html\')`, which returns `\'.co.uk\'`). The note is changed to describe the effect for each function and when to use `LOWER()`.'),
    ('legacy-sql/migrating-from-legacy-sql.md', 'the subquery references `washington_stations.station_id`\nfrom the outer scope', 'the subquery references `washington_stations.station_id`\n(and `washington_stations.station_wban`) from the outer scope', None),
    ('legacy-sql/migrating-from-legacy-sql.md', "SQL query, which finds the number of words that don't appear in the GitHub\nsample table as locations:", "SQL query, which counts the rows of the `shakespeare` table whose word doesn't\nappear in the GitHub sample table as a location:", None),
    ('legacy-sql/migrating-from-legacy-sql.md', "instead of failing when no day has a reading.\n\n```sql\n#GoogleSQL\nWITH SeattleWeather AS (\n  SELECT *\n  FROM `bigquery-public-data.noaa_gsod.gsod2015`\n  WHERE stn = '994014'\n", "instead of failing when no day has a reading. Filtered the station by both its USAF number (`stn`) and its WBAN number (`wban`), which together identify a GSOD station.\n\n```sql\n#GoogleSQL\nWITH SeattleWeather AS (\n  SELECT *\n  FROM `bigquery-public-data.noaa_gsod.gsod2015`\n  WHERE stn = '994014' AND wban = '99999'\n", '- Corrected from the official docs: the Seattle warm-days example filters the station by `stn = \'994014\'` only, while a GSOD station is identified by the pair of its USAF and WBAN numbers. The NOAA NCEI station history (https://www.ncei.noaa.gov/pub/data/noaa/isd-history.csv, fetched 2026-11-20 UTC) lists USAF `994014` with WBAN `99999` ("SEATTLE", WA), so the filter is changed to `stn = \'994014\' AND wban = \'99999\'` and the description names both numbers.'),
    ('legacy-sql/migrating-from-legacy-sql.md', "The Seattle weather station has an ID of `'994014'`.", "The Seattle weather station has the USAF ID `'994014'` and the WBAN ID `'99999'`.", None),
    ('legacy-sql/legacy-sql-2.md', 'rows\\>`. Tied values return the same cumulative distribution\nvalue.', 'rows\\>`. Tied values return the same cumulative distribution\nvalue. The number of rows in the numerator includes the current row itself, every row before it and every row tied with it, each counted once; in the example, the first row is 1 of 5 rows (`0.2`) and the two tied rows are 4 of 5 (`0.8`). (Added; see Notes.)', '- Added (not in the official docs): the `CUME_DIST` formula `<number of rows preceding or tied with the current row> / <total rows>` does not say whether the current row is counted; the shown result (`handkerchief` `0.2`, the tied `displeasure` and `instruments` `0.8`, of 5 rows) counts the current row, the rows before it and the rows tied with it once each. A sentence that says so is added after the formula.'),
    ('legacy-sql/migrating-from-legacy-sql.md', '| `s CONTAINS "foo"` | [`STRPOS(s, "foo") > 0`](../googlesql-functions/string_functions-2.md#strpos) or [`s LIKE \'%foo%\'`](../googlesql-syntax/operators.md#comparison-operators) |   |', '| `s CONTAINS "foo"` | [`STRPOS(s, "foo") > 0`](../googlesql-functions/string_functions-2.md#strpos) or [`s LIKE \'%foo%\'`](../googlesql-syntax/operators.md#comparison-operators) | `CONTAINS` searches for the literal string, while `LIKE` treats `%` and `_` in the pattern as wildcards, so `s LIKE \'%a_b%\'` also matches `axb`. Use `STRPOS` for a general translation; with `LIKE`, escape `\\`, `_` and `%` in the search string with two backslashes, or one backslash in a raw string, such as `r\'%a\\_b%\'` (see the `LIKE` rules in [comparison operators](../googlesql-syntax/operators.md#comparison-operators)) |', '- Added (not in the official docs): the function comparison table gives `STRPOS(s, "foo") > 0` or `s LIKE \'%foo%\'` for `s CONTAINS "foo"` with no note; a note is added to the row that `LIKE` treats `%` and `_` as wildcards, so the search string must be escaped (escaping rules from the `LIKE` operator in googlesql-syntax/operators.md), and that `STRPOS` is the general translation.'),
    ('legacy-sql/migrating-from-legacy-sql.md', 'Consider the following legacy SQL query that filters records with 80 or fewer\npages:', 'Consider the following legacy SQL query that filters records with 80 or fewer\npage names that are not `NULL` (`COUNT` counts only the non-`NULL` values):', '- Corrected from the official docs: the `OMIT RECORD IF` example is introduced as filtering records with 80 or fewer pages, but `COUNT(payload.pages.page_name)` counts only the pages whose `page_name` is not `NULL`; the introduction now says so.'),
    ('legacy-sql/migrating-from-legacy-sql.md', 'However, longer prefixes perform better than empty prefixes, so the following\nexample uses a longer prefix,', 'However, longer prefixes perform better than empty prefixes. An empty prefix also matches every\nother table of the dataset, such as `stations`, which the `_TABLE_SUFFIX` filter excludes but\nwhich the wildcard table limitations still apply to, so the query can fail (see the wildcard table limitations\ndescribed before the `TABLE_DATE_RANGE` example). (Added; see Notes.) The following\nexample uses a longer prefix,', '- Added (not in the official docs): the text suggests an empty prefix (`bigquery-public-data.noaa_gsod.*`) for the `TABLE_QUERY` migration; a sentence is added that the empty prefix also matches the other tables of the dataset, such as `stations` (used by the correlated subquery example on this page), which the wildcard table limitations apply to even when the `_TABLE_SUFFIX` filter excludes them, so the example keeps the `gsod*` prefix.'),
    ('legacy-sql/migrating-from-legacy-sql.md', 'The following legacy SQL coercions are not supported in GoogleSQL and need to be explicitly cast to the correct type:', 'The following legacy SQL coercions need an explicit cast to the correct type in GoogleSQL, except where a row says otherwise: the `STRING` to `TIMESTAMP` coercion is supported for `STRING` literals and `STRING` query parameters, and needs a cast only for other `STRING` expressions, such as columns. (Corrected; see Notes.)', '- Corrected from the official docs: the introduction of the coercion table says that all the listed coercions "are not supported in GoogleSQL and need to be explicitly cast", while the `STRING` to `TIMESTAMP` row (corrected on this page) says that the coercion is supported for `STRING` literals and `STRING` query parameters. The introduction now says that a cast is needed except where a row says otherwise, and names that exception.'),
    ('legacy-sql/migrating-from-legacy-sql.md', '```sql\n#GoogleSQL\nSELECT\n  1 + SAFE_CAST(true AS INT64) as boolean_coercion,\n', 'Adapted (not in the official docs): the alias `boolean_coercion` is changed to `boolean_int_coercion`, the column name of the legacy SQL query, so that queries that read the result can keep the same name.\n\n```sql\n#GoogleSQL\nSELECT\n  1 + SAFE_CAST(true AS INT64) as boolean_int_coercion,\n', '- Corrected from the official docs: the GoogleSQL version of the implicit coercion example names its first column `boolean_coercion`, while the legacy SQL query names it `boolean_int_coercion`; the alias is changed to `boolean_int_coercion`, so that the translation keeps the output column names.'),
    ('legacy-sql/migrating-from-legacy-sql.md', "Use `STRPOS` for a general translation; with `LIKE`, escape `\\`, `_` and `%` in the search string with two backslashes, or one backslash in a raw string, such as `r'%a\\_b%'` (see the `LIKE` rules in [comparison operators](../googlesql-syntax/operators.md#comparison-operators)) |", 'Use `STRPOS` for a general translation; with `LIKE`, escape `\\`, `_` and `%` in the search string with two backslashes, or one backslash in a raw string, such as `r\'%a\\_b%\'` (see the `LIKE` rules in [comparison operators](../googlesql-syntax/operators.md#comparison-operators)). These translations keep the case-sensitive default; if the legacy SQL query ends with `IGNORE CASE`, which works only on ASCII characters and only at the top level of the query (legacy-sql/legacy-sql-2.md, String functions), compare both sides of the comparisons at the top level of the query, not in its subqueries, after lower-casing only the ASCII letters with [`TRANSLATE`](../googlesql-functions/string_functions-2.md#translate), such as `STRPOS(TRANSLATE(s, \'ABCDEFGHIJKLMNOPQRSTUVWXYZ\', \'abcdefghijklmnopqrstuvwxyz\'), TRANSLATE("foo", \'ABCDEFGHIJKLMNOPQRSTUVWXYZ\', \'abcdefghijklmnopqrstuvwxyz\')) > 0`. Don\'t use `LOWER`, which also lower-cases non-ASCII letters, so that, for example, a search for `é` would match `É`, which `IGNORE CASE` doesn\'t match. |', '- Added (not in the official docs): the `CONTAINS` and `INSTR` rows of the function comparison table translate to `STRPOS` or `LIKE`, which are case-sensitive, while legacy SQL queries can end with `IGNORE CASE` for ASCII case-insensitive matching (legacy-sql/legacy-sql-2.md). A note is added to both rows: the translations keep the case-sensitive default, and with `IGNORE CASE`, which applies only at the top level of the query, compare both sides of the top-level comparisons after mapping only `A` to `Z` to `a` to `z` with `TRANSLATE` (googlesql-functions/string_functions-2.md), not with `LOWER`, which also lower-cases non-ASCII letters.'),
    ('legacy-sql/migrating-from-legacy-sql.md', '| `INSTR(s, "foo")` | [`STRPOS(s, "foo")`](../googlesql-functions/string_functions-2.md#strpos) |   |', '| `INSTR(s, "foo")` | [`STRPOS(s, "foo")`](../googlesql-functions/string_functions-2.md#strpos) | This translation keeps the case-sensitive default; if the legacy SQL query ends with `IGNORE CASE`, which works only on ASCII characters and only at the top level of the query (legacy-sql/legacy-sql-2.md, String functions), compare both sides of the comparisons at the top level of the query, not in its subqueries, after lower-casing only the ASCII letters with [`TRANSLATE`](../googlesql-functions/string_functions-2.md#translate), such as `STRPOS(TRANSLATE(s, \'ABCDEFGHIJKLMNOPQRSTUVWXYZ\', \'abcdefghijklmnopqrstuvwxyz\'), TRANSLATE("foo", \'ABCDEFGHIJKLMNOPQRSTUVWXYZ\', \'abcdefghijklmnopqrstuvwxyz\'))`. Don\'t use `LOWER`, which also lower-cases non-ASCII letters, so that, for example, a search for `é` would match `É`, which `IGNORE CASE` doesn\'t match. |', None),
    ('legacy-sql/legacy-sql-2.md', "                    DATE_ADD(CURRENT_TIMESTAMP(), -2, 'DAY'),\n                    CURRENT_TIMESTAMP()))\nWHERE\n  age >= 35\n```\n", "                    DATE_ADD(CURRENT_TIMESTAMP(), -2, 'DAY'),\n                    CURRENT_TIMESTAMP()))\nWHERE\n  age >= 35\n```\n\nThe range of this example depends on the time when the query runs: it starts two days before\n`CURRENT_TIMESTAMP()` and ends at it, so the query reads the three tables listed above only when\nit runs on 2014-03-25 (UTC); on another day it reads the tables of that day and the two days\nbefore it. (Added; see Notes.)\n", '- Added (not in the official docs): the "two-day range up to now" example lists the tables `mydata.people20140323` to `mydata.people20140325` and uses `CURRENT_TIMESTAMP()`, so it reads those tables only when it runs on 2014-03-25; a sentence after the query says that the range is relative to the time when the query runs. The query is kept as in the official docs.'),
    ('legacy-sql/migrating-from-legacy-sql.md', '| `QUANTILES(x, boundaries)` | [`APPROX_QUANTILES(x, boundaries-1)`](../googlesql-functions/approximate_aggregate_functions.md#approx_quantiles) | output needs to be [unnested](#removing-repetition-with-flatten) |', '| `QUANTILES(x, boundaries)` | [`APPROX_QUANTILES(x, boundaries-1)`](../googlesql-functions/approximate_aggregate_functions.md#approx_quantiles) | output needs to be [unnested](#removing-repetition-with-flatten). To select a quantile by its position, as in `NTH(11, QUANTILES(x, 21))`, use the [array subscript operator](../googlesql-syntax/operators.md#array-subscript-operator), such as `APPROX_QUANTILES(x, 20)[SAFE_ORDINAL(11)]`. If you expand the array into rows, keep the positions with `WITH OFFSET` and sort by the offset, because [`UNNEST` destroys the order of elements](../googlesql-syntax/query-syntax-1.md#unnest-operator) in the input array |', '- Added (not in the official docs): the `QUANTILES` row of the function comparison table says only that the output needs to be unnested; a note is added that a quantile chosen by position (`NTH(n, QUANTILES(...))` in legacy SQL) is taken with the array subscript operator (`[SAFE_ORDINAL(n)]`, googlesql-syntax/operators.md), and that expanded rows need `WITH OFFSET` and an `ORDER BY` on the offset, because "`UNNEST` destroys the order of elements in the input array" (googlesql-syntax/query-syntax-1.md).'),
    ('legacy-sql/legacy-sql-2.md', 'Respects `IGNORE CASE` for strings, returning case invariant values.\n', "Respects `IGNORE CASE` for strings, returning case invariant values.\n(The output matches the GoogleSQL `FARM_FINGERPRINT` when the function gets the same bytes. In a query\nwith `IGNORE CASE`, the official docs don't say how the case of the input is normalized, so the\nvalues for strings with upper-case ASCII letters can differ from the GoogleSQL values; don't join or\nsample against fingerprints stored from such a query without computing them again in GoogleSQL.\nAdded; see Notes.)\n", '- Added (not in the official docs): the `FARM_FINGERPRINT` description says that the output "matches the output of the `FARM_FINGERPRINT` function when using GoogleSQL" and that the function "Respects `IGNORE CASE` for strings, returning case invariant values". The GoogleSQL function hashes the bytes that it gets, and the official docs don\'t say how legacy SQL normalizes the case, so a sentence is added that the outputs match only for the same bytes, and that fingerprints from an `IGNORE CASE` query can\'t be assumed to match.'),
    ('legacy-sql/migrating-from-legacy-sql.md', 'This query also returns 163,716 as the count. For further reading, see the', 'This query also returns 163,716 as the count. (The `NOT IN` version, whose subquery leaves out\n`NULL` locations, and the `NOT EXISTS` version keep different rows only when `word` is `NULL` and\nthe right side has at least one location that is not `NULL` (the `NOT IN` subquery returns at\nleast one row): then `NOT IN` returns `NULL` and drops the row, while `NOT EXISTS` finds no\nmatching row and keeps it. When every location is `NULL` or there are no rows, the `NOT IN`\nsubquery returns no rows, and both keep every row. So if the left side can be `NULL`, use the\n`NOT IN` version, or add `t.word IS NOT NULL` to the `NOT EXISTS` version only when the right side\nhas at least one location that is not `NULL`. Added; see Notes.) For further reading, see the', '- Added (not in the official docs): the `NOT EXISTS` example is said to return the same count as the `NOT IN` example whose subquery leaves out `NULL`; a sentence is added that the two keep different rows only for a `NULL` left side when the right side has at least one value that is not `NULL`, that is, when the `NOT IN` subquery, which leaves out `NULL`, returns at least one row (`NOT IN` gives `NULL` and drops the row, `NOT EXISTS` keeps it), that both keep every row when that subquery returns no rows (all values `NULL`, or no rows), and that the `NOT IN` version is the general form (`t.word IS NOT NULL` added to `NOT EXISTS` matches it only when the right side has a value that is not `NULL`).'),
    ('legacy-sql/migrating-from-legacy-sql.md', None, None, '- Added (not in the official docs): the suggestion to list the tables for the dates and combine them with `UNION ALL` now says that `UNION ALL` matches columns by position, while wildcard tables match them by name, and that each query of the union selects the needed columns by name in the same order, or that the union uses `UNION ALL BY NAME` (googlesql-syntax/query-syntax-3.md).'),
    ('legacy-sql/migrating-from-legacy-sql.md', 'an `ARRAY` subquery instead:\n', 'an `ARRAY` subquery instead. (The array has the same elements and positions as the legacy SQL\nresult only when no matching page has a `NULL` title; otherwise see the text after the query,\nwhich shows an `ARRAY` of `STRUCT`s that keeps one element for each matching page. Added; see\nNotes.)\n', '- Added (not in the official docs): the `ARRAY` subquery example is introduced as achieving "the same semantics", but it leaves out `NULL` titles (a query result can\'t contain an array with `NULL` elements), so the elements and their positions match the legacy SQL result only when no matching page has a `NULL` title; a sentence that says so and points to the `ARRAY` of `STRUCT`s after the query is added to the introduction.'),
    ('legacy-sql/migrating-from-legacy-sql.md', '| `x % y` | [`MOD(x, y)`](../googlesql-functions/mathematical_functions.md#mod) |   |', '| `x % y` | [`MOD(x, y)`](../googlesql-functions/mathematical_functions.md#mod) | `MOD` generates an error if `y` is `0`, while the legacy SQL operator returns `NULL` for an undefined result, so if `y` can be `0`, use `MOD(x, NULLIF(y, 0))` to get `NULL` instead (added; see Notes) |', '- Added (not in the official docs): the `x % y` row of the function comparison table maps the operator to `MOD(x, y)` without a remark; legacy-sql/legacy-sql-1.md says that an arithmetic operation that "evaluates to an undefined result" returns `NULL`, and googlesql-functions/mathematical_functions.md says for `MOD` that "An error is generated if Y is 0.", so a remark with `MOD(x, NULLIF(y, 0))` is added.'),
    ('legacy-sql/migrating-from-legacy-sql.md', '#approx_quantiles) | output needs to be', '#approx_quantiles) | `number` must be an `INT64` literal or query parameter, so `boundaries-1` stands for the value, not an expression to write: pass it as a literal, such as `APPROX_QUANTILES(x, 20)` for `QUANTILES(x, 21)`, or compute it beforehand and pass it as a query parameter (added; see Notes). The output needs to be', '- Added (not in the official docs): the `QUANTILES(x, boundaries)` row maps the function to `APPROX_QUANTILES(x, boundaries-1)`, but googlesql-functions/approximate_aggregate_functions.md says that the `number` argument is an "`INT64` literal or query parameter."; a remark that the value is passed as a literal or as a query parameter is added.'),
    ('legacy-sql/migrating-from-legacy-sql.md', '| `SOME(x)` | `IFNULL(`[`LOGICAL_OR(x)`](../googlesql-functions/aggregate_functions.md#logical_or)`, false)` |   |', '| `SOME(x)` | `IFNULL(LOGICAL_OR(x), false)` | uses [`LOGICAL_OR`](../googlesql-functions/aggregate_functions.md#logical_or) |', None),
    ('legacy-sql/migrating-from-legacy-sql.md', '| `EVERY(x)` | `IFNULL(`[`LOGICAL_AND(x)`](../googlesql-functions/aggregate_functions.md#logical_and)`, true)` |   |', '| `EVERY(x)` | `IFNULL(LOGICAL_AND(x), true)` | uses [`LOGICAL_AND`](../googlesql-functions/aggregate_functions.md#logical_and) |', None),
    ('legacy-sql/migrating-from-legacy-sql.md', '| `PARSE_IP(addr_string)` | `IF(BYTE_LENGTH(`[`NET.SAFE_IP_FROM_STRING`](../googlesql-functions/net_functions.md#netsafe_ip_from_string)`(addr_string)) = 4, `[`NET.IPV4_TO_INT64`](../googlesql-functions/net_functions.md#netipv4_to_int64)`(NET.SAFE_IP_FROM_STRING(addr_string)), NULL)` | returns `NULL` for an input that is not a valid IPv4 address, as `PARSE_IP` does |', '| `PARSE_IP(addr_string)` | `IF(BYTE_LENGTH(NET.SAFE_IP_FROM_STRING(addr_string)) = 4, NET.IPV4_TO_INT64(NET.SAFE_IP_FROM_STRING(addr_string)), NULL)` | uses [`NET.SAFE_IP_FROM_STRING`](../googlesql-functions/net_functions.md#netsafe_ip_from_string) and [`NET.IPV4_TO_INT64`](../googlesql-functions/net_functions.md#netipv4_to_int64); returns `NULL` for an input that is not a valid IPv4 address, as `PARSE_IP` does |', None),
    ('legacy-sql/migrating-from-legacy-sql.md', '| `FORMAT_IP(addr_int64)` | [`NET.IP_TO_STRING`](../googlesql-functions/net_functions.md#netip_to_string)`(`[`NET.IPV4_FROM_INT64`](../googlesql-functions/net_functions.md#netipv4_from_int64)`(addr_int64 & 0xFFFFFFFF))` |   |', '| `FORMAT_IP(addr_int64)` | `NET.IP_TO_STRING(NET.IPV4_FROM_INT64(addr_int64 & 0xFFFFFFFF))` | uses [`NET.IP_TO_STRING`](../googlesql-functions/net_functions.md#netip_to_string) and [`NET.IPV4_FROM_INT64`](../googlesql-functions/net_functions.md#netipv4_from_int64) |', "- Changed from the official formatting: in the `SOME`, `EVERY`, `PARSE_IP` and `FORMAT_IP` rows of the function comparison table, the official page links function names inside the GoogleSQL expression; each expression is written as one code span and the links are moved to the remarks column, so that the code spans and the links don't overlap."),
    ('legacy-sql/migrating-from-legacy-sql.md', '[`TABLE_DATE_RANGE` migration example](#the-table_date_range-function).', '[`TABLE_DATE_RANGE` migration example](#the-table_date_range-function). That query still runs when only some of the daily tables are missing, but it can fail with an error if no table matches the wildcard (see the version with a `WITH` clause below). If the query must return a result even when no table exists, check in a separate statement whether `INFORMATION_SCHEMA.TABLES` lists any of the daily tables, and run the `_TABLE_SUFFIX` query only when it does, returning `NULL` as the average otherwise. The scripting example below shows how to check the tables in a separate statement, but it raises an error when any daily table is missing, as `TABLE_DATE_RANGE_STRICT` does (added; see Notes).', '- Added (not in the official docs): the note on `TABLE_DATE_RANGE_STRICT` recommends the simpler `_TABLE_SUFFIX` filter when the query need not fail for missing tables; a sentence is added that this query runs when only some daily tables are missing but can fail when no table matches the wildcard, as said for the version with a `WITH` clause, and that a separate statement that checks `INFORMATION_SCHEMA.TABLES` before the query can return `NULL` in that case; the scripting example checks the tables that way, but it raises an error for missing tables.'),
    ('legacy-sql/legacy-sql-2.md', 'order of the rows in the window, is not fixed either.', 'order of the rows in the window, is not fixed either: the result tables show one possible order of\nthe rows. To get the rows in a fixed order, add an `ORDER BY` clause outside the `OVER` clause.', None),
    ('legacy-sql/legacy-sql-2.md', 'The query uses the `ABS` function in\n  combination with `HASH`, because `HASH` can return\n  negative values, and the [modulo\n  operator](legacy-sql-1.md#arithmetic-operators) on a negative value yields a negative value.', '`HASH` can return negative values, and the [modulo\n  operator](legacy-sql-1.md#arithmetic-operators) on a negative value yields a negative value, but a\n  zero remainder is zero for either sign, so the query tests `HASH(title) % 2 == 0`\n  without `ABS` (corrected; see Notes).', None),
    ('legacy-sql/migrating-from-legacy-sql.md', 'GoogleSQL supports subqueries in the `SELECT` list, `WHERE` clause, and\nanywhere else in the query that expects an expression.', "GoogleSQL supports subqueries in the `SELECT` list, `WHERE` clause, and\nanywhere else in the query that expects an expression. (Some clauses take only constant\nexpressions: for example, the `count` of `LIMIT` and the `skip_rows` of `OFFSET` are `INT64`\nconstant expressions, see [`LIMIT` and `OFFSET` clause](../googlesql-syntax/query-syntax-3.md#limit-and-offset-clause),\nso a subquery that reads a table can't be used there. Added; see Notes.)", '- Added (not in the official docs): the text says that GoogleSQL supports subqueries "anywhere else in the query that expects an expression"; a sentence is added that some clauses take only constant expressions, such as the `count` of `LIMIT` and the `skip_rows` of `OFFSET` ("`INT64` constant expression", googlesql-syntax/query-syntax-3.md).'),
    ('legacy-sql/migrating-from-legacy-sql.md', 'when applied to tables. In GoogleSQL, the comma operator has the\nstandard meaning of `JOIN`.', 'when applied to tables. In GoogleSQL, the comma operator has the\nstandard meaning of `JOIN`. (`UNION ALL BY NAME` needs inputs with the same set of column names;\nfor inputs with different columns, use `FULL OUTER UNION ALL BY NAME`, as described after the\nexample below. Added; see Notes.)', '- Added (not in the official docs): the introduction of "Comma operator with tables" says that the legacy SQL comma operator means `UNION ALL BY NAME`; a sentence is added that `UNION ALL BY NAME` needs inputs with the same set of column names and that inputs with different columns use `FULL OUTER UNION ALL BY NAME`, as the text after the example says.'),
    ('legacy-sql/migrating-from-legacy-sql.md', '| `STRFTIME_UTC_USEC(ts_usec, fmt)` | [`FORMAT_TIMESTAMP(fmt, TIMESTAMP_MICROS(ts_usec))`](../googlesql-functions/timestamp_functions.md#format_timestamp) |   |', '| `STRFTIME_UTC_USEC(ts_usec, fmt)` | [`FORMAT_TIMESTAMP(fmt, TIMESTAMP_MICROS(ts_usec))`](../googlesql-functions/timestamp_functions.md#format_timestamp) | `fmt` can be passed unchanged only when it uses format elements that GoogleSQL also has (see [format elements](../googlesql-syntax/format-elements.md#format-elements-for-date-and-time-parts)): legacy SQL takes the format of the C++ `strftime` function, and GoogleSQL has no `%r`, the 12-hour clock time of `strftime`, so write it as `%I:%M:%S %p` (added; see Notes) |', '- Added (not in the official docs): the `STRFTIME_UTC_USEC` row passes `fmt` unchanged to `FORMAT_TIMESTAMP`; legacy-sql/legacy-sql-1.md points to the strftime function in C++ for the format, and the GoogleSQL format elements (googlesql-syntax/format-elements.md) have `%I`, `%M`, `%S` and `%p` but no `%r`, so a remark is added that `fmt` is unchanged only when GoogleSQL has its elements, and that `%r` is written as `%I:%M:%S %p`.'),
    ('legacy-sql/migrating-from-legacy-sql.md', 'optional second parameter `n`. In standard SQL,', 'optional second parameter `n`. This applies to `COUNT(DISTINCT x)` as an aggregate function: as a\nwindow function with an `OVER` clause, legacy SQL `COUNT(DISTINCT x)` returns an exact count, like\n`EXACT_COUNT_DISTINCT()` (legacy-sql/legacy-sql-2.md, Window functions), so keep an exact count\nthere too (added; see Notes). In standard SQL,', '- Added (not in the official docs): the text says that legacy SQL `COUNT(DISTINCT x)` returns an approximate count above a threshold; legacy-sql/legacy-sql-2.md says that the `COUNT([DISTINCT] field)` window function "produces exact results when used as a window function", so a sentence is added that the threshold applies to the aggregate function only.'),
    ('legacy-sql/migrating-from-legacy-sql.md', 'your queries that reference `V` or `W` to use GoogleSQL at the same time,\nhowever.', 'your queries that reference `V` or `W` to use GoogleSQL at the same time,\nhowever. (If `V` or `W` is an authorized view, deleting it removes its authorization on the source\ndataset, and the deleted view can take up to 24 hours to leave the authorized list, so wait 24 hours\nbefore you reuse its name, and authorize the recreated view again; see\n[Authorized views](../access-control-iam/authorized-views.md). Otherwise, create the GoogleSQL views\nunder new names, as above, authorize them on the source dataset, check that their users can query\nthem, and then switch the queries. Added; see Notes.)', '- Added (not in the official docs): the option to delete views `V` and `W` and recreate them under the same names now says what it means for authorized views, from access-control-iam/authorized-views.md: deleting the view removes its authorization, a deleted authorized view takes up to 24 hours to leave the list ("wait 24 hours before reusing its name or use a unique name"), and the recreated view needs to be authorized on the source dataset again; views with new names can be authorized and checked before the switch.'),
    ('legacy-sql/migrating-from-legacy-sql.md', '`UNION ALL BY NAME` (see [set operators](../googlesql-syntax/query-syntax-3.md#set-operators)). (Added; see Notes.)', '`UNION ALL BY NAME` (see [set operators](../googlesql-syntax/query-syntax-3.md#set-operators)). (Added; see Notes.)\n`TABLE_DATE_RANGE` skips the dates that have no daily table, while a reference to a missing table\nfails with the `Not Found: Table` error that `TABLE_DATE_RANGE_STRICT` returns for a missing date\n(legacy-sql/legacy-sql-2.md, Table wildcard functions). So, to keep the behavior of\n`TABLE_DATE_RANGE`, first find the daily tables that exist, for example in the\n[`INFORMATION_SCHEMA.TABLES` view](../information-schema/tables.md), and list only those tables in\nthe union; listing every date of the range, so that a missing table makes the query fail, matches\n`TABLE_DATE_RANGE_STRICT`. (Added; see Notes.)', '- Added (not in the official docs): the `UNION ALL` alternative to the wildcard table now says to list only the daily tables that exist when translating `TABLE_DATE_RANGE`, which skips missing dates, because a reference to a missing table fails with the `Not Found: Table` error that legacy-sql/legacy-sql-2.md describes for `TABLE_DATE_RANGE_STRICT`; listing every date matches `TABLE_DATE_RANGE_STRICT`.'),
    ('legacy-sql/migrating-from-legacy-sql.md', 'part of a `repository` record or struct. To return them as part of a struct, use\nthe `STRUCT` operator:', 'part of a `repository` record or struct. To return them as part of a struct, use\nthe `STRUCT` operator. Struct values can be `NULL` or can have `NULL` field values (see\n[typeless struct syntax](../googlesql-syntax/data-types.md#typeless-struct-syntax)), and the operator\nbuilds a struct from the two fields, so for a row whose `repository` is `NULL` the query returns a\nstruct with two `NULL` fields, not a `NULL` struct, and a later `repository IS NULL` test no longer\nmatches that row. If `repository` can be `NULL`, build the struct only for the other rows, such as\n`IF(repository IS NULL, NULL, STRUCT(repository.url, repository.has_downloads)) AS repository`; the\nexample below assumes that `repository` is not `NULL` (added; see Notes):', '- Added (not in the official docs): the `STRUCT` example for nested fields now says that the operator builds a struct with `NULL` fields, not a `NULL` struct, for a row whose `repository` is `NULL` (googlesql-syntax/data-types.md: "struct values can be `NULL`, or can have `NULL` field values"), and how to keep the `NULL`.'),
    ('legacy-sql/migrating-from-legacy-sql.md', 'without an outer `ORDER BY` have no fixed order |', 'without an outer `ORDER BY` have no fixed order. `num` must be an `INT64` literal or query parameter (see `APPROX_TOP_COUNT`). Both functions return approximate results (`TOP` "may only return approximate results", legacy-sql/legacy-sql-1.md, TOP() function), and their results need not match, so use `APPROX_TOP_COUNT` where an approximation is acceptable; where exact counts and ranks are needed, use `GROUP BY x`, `COUNT(*)`, `ORDER BY` the count `DESC` and `LIMIT num`, the query that `TOP` simplifies (added; see Notes) |', '- Added (not in the official docs): the `TOP(x, num), COUNT(*)` row now says that `num` of `APPROX_TOP_COUNT` must be an `INT64` literal or query parameter (googlesql-functions/approximate_aggregate_functions.md), that `TOP` and `APPROX_TOP_COUNT` both return approximate results, and that an exact translation uses `GROUP BY ... ORDER BY ... LIMIT`, which `TOP` simplifies (legacy-sql/legacy-sql-1.md).'),
    ('legacy-sql/migrating-from-legacy-sql.md', '`EXACT_COUNT_DISTINCT()` (legacy-sql/legacy-sql-2.md, Window functions), so keep an exact count\nthere too (added; see Notes).', "`EXACT_COUNT_DISTINCT()` (legacy-sql/legacy-sql-2.md, Window functions), so keep an exact count\nthere too (added; see Notes). The GoogleSQL examples of `COUNT(DISTINCT x)` with `OVER` count over a\nwhole partition, such as `COUNT(DISTINCT x) OVER (PARTITION BY MOD(x, 3))` (googlesql-functions/aggregate_functions.md,\n`COUNT`), and the official pages don't confirm that `DISTINCT` can be combined with `ORDER BY` or a\nwindow frame in the `OVER` clause (googlesql-functions/window-function-calls.md says that the\n`DISTINCT` clause can't be used with `OVER`). So translate a legacy SQL window with only\n`PARTITION BY` directly, and treat a window with `ORDER BY`, such as a running count of distinct\nvalues, as a query to rewrite and test rather than a direct translation (added; see Notes).", "- Added (not in the official docs): the window form of `COUNT(DISTINCT x)` now says that the GoogleSQL examples count over a whole partition (`COUNT(DISTINCT x) OVER (PARTITION BY MOD(x, 3))` in aggregate_functions.md), that the official pages do not confirm `DISTINCT` together with `ORDER BY` or a window frame (window-function-calls.md says `DISTINCT` can't be used with `OVER`), and that only a window with `PARTITION BY` alone is a direct translation."),
    ('legacy-sql/legacy-sql-2.md', '**Returns:**\n\n| corpus_date | corpus | word_count | annual_total |', '**Returns:**\n\nThe query has no `LIMIT` and returns a row for every row whose `word` is `love`; the table shows\nonly five of those rows (added; see Notes).\n\n| corpus_date | corpus | word_count | annual_total |', '- Added (not in the official docs): the result table of the `SUM()` window example (cumulative sum for each year) now says that it shows only five of the rows that the query returns, because the query has no `LIMIT` and does not restrict `corpus_date`.'),
    ('legacy-sql/migrating-from-legacy-sql.md', 'any value on the right hand side is `NULL`. To achieve', 'any value on the right hand side is `NULL`. (By the `NOT IN` rules in\n[operators](../googlesql-syntax/operators.md#in-operator), it also returns `NULL` when the value on the left is\n`NULL` and the right side has at least one value, and it returns `TRUE` when the right side is\nempty; added; see Notes.) To achieve', '- Added (not in the official docs): the explanation of the `NOT IN` result now also gives the cases from the `NOT IN` semantics in googlesql-syntax/operators.md ("Returns `TRUE` if `value_set` is empty"; "Returns `NULL` if the equality comparison between `search_value` and any value in `value_set` produces `NULL`"): a `NULL` value on the left returns `NULL` when the right side is not empty.'),
    ('legacy-sql/legacy-sql-2.md', 'extends from the beginning of the partition to the current row. In the', 'extends from the beginning of the partition to the current row (for the functions that compute\nover the window frame; see the window frame clause below; added; see Notes). In the', None),
    ('legacy-sql/legacy-sql-2.md', 'If you\nomit both `ORDER BY` and the `window-frame-clause`,\nthe default window frame is the entire partition.', 'If you\nomit both `ORDER BY` and the `window-frame-clause`,\nthe default window frame is the entire partition.\nThe frame limits the rows of the functions that compute over it, such as `SUM()` in the\ncumulative-sum example and `LAST_VALUE()`. Not every window function reads only the frame: the\n`PERCENTILE_CONT()` and `PERCENTILE_DISC()` examples below use `ORDER BY` without a window frame\nclause, and every row gets `4`, the median of the whole partition, including `handkerchief`, whose\n`word_count` is 29. Check the description and example of each function. (Added; see Notes.)', '- Added (not in the official docs): the default window frame (`RANGE BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW` with `ORDER BY`) is now described as the frame of the functions that compute over it, such as `SUM()`; the `PERCENTILE_CONT()` and `PERCENTILE_DISC()` examples on this page use `ORDER BY` without a frame and return `4`, the median of the whole partition, for every row, including the first row (`word_count` 29).'),
    ('legacy-sql/legacy-sql-2.md', 'before it. (Added; see Notes.)\n\nMatches the following tables:', 'before it. (Added; see Notes.)\n\nWhen the query runs on 2014-03-25 (UTC), it matches the following tables (added; see Notes):', '- Added (not in the official docs): the list of matched tables in the `TABLE_DATE_RANGE` example with `CURRENT_TIMESTAMP()` now says that it applies when the query runs on 2014-03-25 (UTC), as the sentence before it explains.'),
]


def is_present(group, fname):
    return PRESENT is None or f'{group}/{fname}' in PRESENT


# twin が古く描画ページと食い違うブロックの差し替え（形式は SQL_FIXES と同じ。SQL_FIXES の末尾に足す）
STALE_TWIN_FIXES = [
    ('bigqueryml-sql/ai-predict.md',
     '```text\n+---+---+---+---+---+---+\n| mean_absolute_error | mean_squared_error | mean_squared_log_error | median_absolute_error | r2_score            | explained_variance  |\n+---+---+---+---+---+---+\n| 158.33734939759032  | 46334.843373493975 | 0.0027285838904596953  | 104.0                 | 0.91609072642998024 | 0.91803270745448851 |\n+---+---+---+---+---+---+\n```',
     '```text\n+---------------------+--------------------+------------------------+-----------------------+--------------------+--------------------+\n| mean_absolute_error | mean_squared_error | mean_squared_log_error | median_absolute_error | r2_score           | explained_variance |\n+---------------------+--------------------+------------------------+-----------------------+--------------------+--------------------+\n| 242.77805937500003  | 94772.03591076749  | 0.006140187282635809   | 194.39579999999978    | 0.8714974322070121 | 0.8715847148416938 |\n+---------------------+--------------------+------------------------+-----------------------+--------------------+--------------------+\n```',
     '- Corrected from the official docs (Markdown twin): the twin is out of date for the result table of the `ML.METRICS` example; it shows the values that belong to a query that splits the data with `RAND()`, while the query on the rendered page splits it with `FARM_FINGERPRINT`. The table is taken from the rendered page.'),
]
SQL_FIXES += STALE_TWIN_FIXES
REPLACED_UNMATCHED_PAGES = {f[0] for f in STALE_TWIN_FIXES}  # 変換の Note の文言を変えるページ


# 部分更新: --write <file>（"<group>/<file>.md" を 1 行ずつ）のページだけを書く（README は書かない）。
# 入力は全ページを読んでリンク解決に使い、SQL_FIXES は書くページにだけ当てる。
# --existing <references dir>（--write では必須）: 書かないページへのリンクは実在する見出しだけをローカルに残し、
# 既存ページのフェンス名に合わせる（全ページの生成でも有効）
def option_value(name):
    """オプションの値。無ければ None、値が欠けていれば使い方を示して終了する。"""
    if name not in args:
        return None
    i = args.index(name) + 1
    if i >= len(args) or not args[i] or args[i].startswith('--'):
        sys.exit(f'{name} の値がありません\n\n{__doc__}')
    return args[i]


def read_names(fp):
    if not os.path.isfile(fp):
        sys.exit(f'--write のファイルがありません: {fp}')
    with open(fp, encoding='utf-8') as f:
        return set(f.read().split())


_write_list = option_value('--write')
WRITE = read_names(_write_list) if _write_list else None
EXISTING = option_value('--existing')
if WRITE is not None and EXISTING is None:
    sys.exit('--write には --existing <references dir> が必要です（無いと、書かないページへのリンクがすべて公式 URL になる）')
if EXISTING is not None and not os.path.isdir(EXISTING):
    sys.exit(f'--existing のディレクトリがありません: {EXISTING}')


def existing_text(group, fname):
    fp = os.path.join(EXISTING or '', group, fname)
    if not EXISTING or not os.path.isfile(fp):
        return None
    with open(fp, encoding='utf-8') as f:
        return f.read()


def is_linkable(group, fname, anchor):
    """ローカルリンクにしてよいか。"""
    if not is_present(group, fname):
        return False
    if WRITE is None or f'{group}/{fname}' in WRITE:
        return True
    text = existing_text(group, fname)
    if text is None:
        return False
    seen = {}
    return not anchor or anchor in {slug(tx, seen) for _, tx in headings_of(text.split('\n'))}
# 索引・案内だけのページ（本文に固有の内容が無い）。functions-all は googlesql-functions/README.md の行になる
SKIP = {'bigquery/docs/reference/standard-sql/functions-all',
        'bigquery/docs/reference/standard-sql/window-functions',
        'bigquery/docs/reference/standard-sql/graph-conditional-expressions'}
INDEX_PAGE = 'bigquery/docs/reference/standard-sql/functions-all'
# 公式ページにコードが無いページへ、同じリファレンス群の関連ページから verbatim で借りるコード
BORROW = {
    'bigquery/docs/reference/standard-sql/conversion_rules': (
        'https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/conversion_functions#cast',
        'sql', 'CAST(expression AS typename [format_clause])'),
    'dataform/docs/reference/dataform-cli-reference': (
        'https://docs.cloud.google.com/dataform/docs/use-dataform-cli#install-dataform-cli',
        'sh', 'npm i -g @dataform/cli'),
}
# 原文の文字列が markdownlint の誤検出になるファイル（本文は変えず、ファイル単位で規則を止める）
#  MD011: 表のセル内の正規表現 `(\+|\-| )[0-9]{2}` を逆向きリンクと誤認
#  MD037: `_PARTITIONTIME or _PARTITIONDATE` 等の先頭 `_` を強調と誤認
LINT_DISABLE = {'googlesql-syntax/format-elements.md': 'MD011',
                'information-schema/columns.md': 'MD037',
                'legacy-sql/migrating-from-legacy-sql.md': 'MD037'}
LANG = {'googlesql': 'sql', 'sql': 'sql', 'bash': 'sh', 'shell': 'sh', 'json': 'json', 'python': 'python',
        'javascript': 'js', 'js': 'js', 'yaml': 'yaml', 'none': 'text', 'text': 'text', 'console': 'sh',
        'proto': 'proto', 'protobuf': 'proto', 'sqlx': 'sql', 'java': 'java', 'go': 'go', 'xml': 'xml'}


def group_of(path):
    """docs のパス → (references 配下のディレクトリ, ファイル名の stem)。"""
    last = path.rsplit('/', 1)[1]
    if path.startswith('bigquery/docs/information-schema-'):
        return 'information-schema', last[len('information-schema-'):]
    if path == 'bigquery/docs/reference/bq-cli-reference':
        return 'bq-cli', 'bq-cli-reference'
    if path.startswith('dataform/docs/reference/'):
        return 'dataform-cli', last
    if last in ('legacy-sql', 'migrating-from-legacy-sql'):
        return 'legacy-sql', last
    if last.startswith('bigqueryml-syntax-'):
        return 'bigqueryml-sql', last[len('bigqueryml-syntax-'):]
    if last.startswith('graph-'):
        return 'graph-gql', last[len('graph-'):]
    if 'function' in last or last == 'conditional_expressions':
        return 'googlesql-functions', last
    return 'googlesql-syntax', last


def slug(text, seen):
    """GitHub / markdownlint MD051 と同じ規則のアンカー。"""
    t = re.sub(r'</?[A-Za-z][^<>]*>', '', text)
    t = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', t)
    t = t.strip().lower()
    t = re.sub(r'[^\w\- ]', '', t)
    t = t.replace(' ', '-')
    base = t
    n = seen.get(base, 0)
    seen[base] = n + 1
    return base if n == 0 else f'{base}-{n}'


def norm(code):
    """照合用の正規化: `-` の連続を 1 個、空白を詰める。"""
    # twin は … や ’ “ ” を ASCII に置き換えていることがある
    code = code.replace('\u2026', '...').replace('\u2019', "'").replace('\u2018', "'")
    code = code.replace('\u201c', '"').replace('\u201d', '"')
    s = re.sub(r'-{2,}', '-', code)
    return re.sub(r'\s+', ' ', s).strip()


def html_pres(p):
    """記事本文の <pre> を順に (text, lang) で返す。"""
    s = full = open(p, encoding='utf-8').read()
    a = s.find('devsite-article-body')
    if a < 0:
        a = 0
    e = s.find('devsite-content-footer', a)
    s = s[a:e if e > 0 else len(s)]
    out = []
    for m in re.finditer(r'<pre([^>]*)>(.*?)</pre>', s, re.S):
        attrs, body = m.group(1), m.group(2)
        lm = re.search(r'syntax="([^"]+)"', attrs)
        lang = LANG.get(lm.group(1).lower(), 'text') if lm else ''
        body = re.sub(r'<br\s*/?>', '\n', body)
        # 小文字の要素名だけをタグとして外す（生 HTML に `ARRAY<FLOAT64>` 等がエスケープされずに残るため）
        txt = H.unescape(re.sub(r'</?[a-z][a-z0-9-]*(?:\s[^<>]*)?/?>', '', body))
        out.append((txt.strip('\n'), lang))
    return out, full


def html_title(s_full):
    m = re.search(r'<title>(.*?)</title>', s_full, re.S)
    if not m:
        return None
    t = H.unescape(m.group(1)).replace('\xa0', ' ')
    return t.split(' | ')[0].strip() or None


def dedent_dl(lines, st):
    """定義リストの本文（`:` だけの行に続く、`:` より 4 字以上深い行）の字下げを 4 字外す。
    twin の定義リストは GitHub では本文がインデントのコードブロックになるため。"""
    out = []
    i, n = 0, len(lines)
    while i < n:
        l = lines[i]
        m = re.match(r'^(\s*):(\s*$|\s{1,4}\S)', l)  # `:` だけの行と `:   本文` の行
        out.append(l)
        i += 1
        if not m:
            continue
        base = len(m.group(1)) + 4
        st['dl'] = st.get('dl', 0) + 1
        while i < n:
            x = lines[i]
            if x.strip() == '':
                # 次の非空行がまだ本文の深さなら本文の続き
                j = i
                while j < n and lines[j].strip() == '':
                    j += 1
                if j < n and lines[j].startswith(' ' * base):
                    out.extend(lines[i:j])
                    i = j
                    continue
                break
            if not x.startswith(' ' * base):
                break
            out.append(x[4:])
            i += 1
    return out


def parse_blocks(lines):
    """twin を ('text', line) / ('code', {...}) の列にする。

    インデントのコードブロックの判定は CommonMark に合わせ、直前のリスト項目の本文インデント（list_ci）
    + 4 以上をコードとみなす（それ未満はリストの継続段落）。fence は list_ci の位置に置く。"""
    out = []
    i = 0
    n = len(lines)
    list_ci = 0
    mk = re.compile(r'^(\s*)([-*+]|\d+[.)])( +|$)')
    while i < n:
        l = lines[i]
        fm = re.match(r'^(\s*)(`{3,}|~{3,})(.*)$', l)
        if fm:
            ind, fch, lang = fm.group(1), fm.group(2), fm.group(3).strip()
            j = i + 1
            while j < n and not re.match(r'^\s*' + re.escape(fch[0]) + '{' + str(len(fch)) + r',}\s*$', lines[j]):
                j += 1
            body = [x[len(ind):] if x.startswith(ind) else x.lstrip() for x in lines[i + 1:j]]
            moved = len(ind) >= list_ci + 4
            out.append(('code', {'lines': body, 'indent': len(ind), 'fence': True, 'lang': lang,
                                 'raw': lines[i:j + 1], 'pre': ' ' * list_ci if moved else ind, 'moved': moved}))
            i = j + 1
            continue
        prev_blank = i == 0 or lines[i - 1].strip() == ''
        ind = len(l) - len(l.lstrip(' '))
        th = list_ci + 4
        if prev_blank and l.strip() and ind >= 4:
            # ind >= th は CommonMark 上のコード。4 <= ind < th はリストの継続段落だが、
            # twin がコードの字下げを浅くしていることがあるので HTML と一致したときだけコードにする
            w = th if ind >= th else ind
            j = i
            while j < n and (lines[j].strip() == '' or lines[j].startswith(' ' * w)):
                # 継続段落の途中に確実なコード（空行の後で th 以上の字下げ）が来たらそこで切る
                if w < th and j > i and lines[j - 1].strip() == '' and lines[j].startswith(' ' * th):
                    break
                j += 1
            while j > i and lines[j - 1].strip() == '':
                j -= 1
            blk = lines[i:j]
            out.append(('code', {'lines': [x[w:] for x in blk], 'indent': w, 'fence': False, 'lang': '',
                                 'raw': blk, 'pre': ' ' * (list_ci if ind >= th else min(list_ci, w)),
                                 'tentative': ind < th}))
            i = j
            continue
        if l.strip():
            m = mk.match(l)
            if m:
                sp = m.group(3)
                list_ci = len(m.group(1)) + len(m.group(2)) + (len(sp) if 0 < len(sp) <= 4 else 1)
            elif l.startswith('#') or (prev_blank and ind < list_ci):
                list_ci = 0
        out.append(('text', l))
        i += 1
    return out


FUZZY = []  # (path, ratio, twin 先頭行, html 先頭行)


def fz(s):
    """fuzzy 照合用: URL・バッククォート・罫線記号・空白を除く。"""
    s = re.sub(r'https?://\S+', '', s)
    return re.sub(r'[`+\-|\s]', '', s)


def restore_code_links(lines, full, path, st):
    """twin がリンク付きのコード表記（<code><a href=URL>TEXT</a></code>）を `URL` に置き換えた箇所を、
    HTML のリンク文字列で [`TEXT`](URL) に戻す。同じ URL に複数の文字列があるものは戻さない。"""
    m = {}
    for _q, h, tx in re.findall(r'<code[^>]*>\s*<a\s[^>]*?href=(["\x27])(.*?)\1[^>]*>(.*?)</a>\s*</code>', full, re.S):
        h = H.unescape(h)
        if h.startswith('#'):
            h = BASE + path + h
        elif h.startswith('/'):
            h = BASE.rstrip('/') + h
        tx = H.unescape(re.sub(r'<[^>]+>', '', tx)).strip()
        if tx and '`' not in tx:
            m.setdefault(h, set()).add(tx)
    done = st.setdefault('codelinks', [])
    wbr = bool(re.search(r'</code>\s*<wbr\s*/?>\s*<code', full))
    out, inf = [], False
    for ln in lines:
        if re.match(r'\s*(`{3,}|~{3,})', ln):
            inf = not inf
        elif not inf:
            def rep(mm):
                u = mm.group(1)
                v = m.get(u)
                if not v or len(v) != 1:
                    return mm.group(0)
                r = f'[`{next(iter(v))}`]({u})'
                done.append(r)
                return r + (' ' if ln[mm.end():mm.end() + 1] == '[' else '')
            ln = re.sub(r'`(https?://[^`\s]+)`', rep, ln)
            if wbr and re.search(r'[^\s`]``[^\s`]', ln):
                ln = re.sub(r'(?<=[^\s`])``(?=[^\s`])', '', ln)
                st.setdefault('wbr', []).append(ln.strip())
        out.append(ln)
    return out


def convert(path, twin_text, pres):
    """本文を変換し、(行のリスト, 統計) を返す。コードブロックはすべて fence にする。
    HTML の <pre> と一致したものは本文を HTML から取り、一致しないものは twin の本文のまま fence にする。"""
    st0 = {}
    lines = dedent_dl(twin_text.split('\n'), st0)
    blocks = parse_blocks(lines)
    used = [False] * len(pres)
    pn = [norm(t) for t, _ in pres]
    cur = 0
    st = {'fenced_twin': 0, 'indented_twin': 0, 'matched': 0, 'unmatched_fenced': 0, 'unmatched_indented': 0,
          'restored': 0, 'html_pres': len(pres)}
    st.update(st0)
    res = []

    def emit(pre, lang, txt):
        fch = '````' if '```' in txt else '```'  # ~~~ と混ぜると MD048
        res.append(pre + fch + lang)
        res.extend((pre + x) if x.strip() else '' for x in txt.split('\n'))
        res.append(pre + fch)

    for kind, v in blocks:
        if kind == 'text':
            res.append(v)
            continue
        st['fenced_twin' if v['fence'] else 'indented_twin'] += 1
        key = norm('\n'.join(v['lines']))
        hit, span = -1, 1
        order = list(range(cur, min(len(pres), cur + 80))) + list(range(0, len(pres)))
        for k in order:
            if not used[k] and pn[k] == key and key:
                hit = k
                break
        if hit < 0 and key:
            # twin は連続する <pre> を空行区切りの 1 つのインデントブロックに連結することがある
            for k in order:
                if used[k] or not key.startswith(pn[k]):
                    continue
                acc = pn[k]
                for m in range(k + 1, min(len(pres), k + 40)):
                    if used[m]:
                        break
                    acc = acc + ' ' + pn[m]
                    if acc == key:
                        hit, span = k, m - k + 1
                        break
                    if not key.startswith(acc):
                        break
                if hit >= 0:
                    break
        if hit < 0 and key and not v.get('tentative'):
            import difflib
            best, br = -1, 0.0
            # 公式 <pre> 自体に Markdown の ``` が混入しているもの（export-model）は採用しない
            for k in [k for k in range(cur, len(pres)) if not used[k] and '```' not in pres[k][0]][:4]:
                r = difflib.SequenceMatcher(None, fz(key), fz(pn[k]), autojunk=False).ratio()
                if r > br:
                    best, br = k, r
            if br >= 0.6:
                hit = best
                st['fuzzy'] = st.get('fuzzy', 0) + 1
                FUZZY.append((path, round(br, 3), v['lines'][0][:100] if v['lines'] else '', pres[best][0].split('\n')[0][:100]))
        if hit < 0:
            if v.get('tentative'):
                st['indented_twin'] -= 1
                res.extend(v['raw'])
            elif v['fence']:
                st['unmatched_fenced'] += 1
                if v.get('moved'):
                    emit(v['pre'], v['lang'], '\n'.join(v['lines']).strip('\n'))
                else:
                    res.extend(v['raw'])
            else:
                st['unmatched_indented'] += 1
                emit(v['pre'], 'text', '\n'.join(v['lines']).strip('\n'))
            continue
        if v.get('tentative'):
            st['tentative_code'] = st.get('tentative_code', 0) + 1
        st['matched'] += 1
        if span > 1:
            st['merged'] = st.get('merged', 0) + 1
        joined = '\n\n'.join(pres[k][0] for k in range(hit, hit + span))
        if joined != '\n'.join(v['lines']).strip('\n'):
            st['restored'] += 1
        for k in range(hit, hit + span):
            used[k] = True
            txt, lang = pres[k]
            if k > hit:
                res.append('')
            emit(v['pre'], v['lang'] or lang or 'text', txt)
        cur = hit + span
    return res, st


def shift_headings(lines):
    """コード外の ATX 見出しを 1 段下げる。H6 は太字行。最初の H1 はタイトルとして返す。"""
    out = []
    title = None
    infence = None
    for l in lines:
        fm = re.match(r'^\s*(`{3,}|~{3,})', l)
        if fm:
            if infence is None:
                infence = fm.group(1)
            elif l.strip().startswith(infence[0] * len(infence)) and l.strip().strip(infence[0]) == '':
                infence = None
            out.append(l)
            continue
        if infence is None:
            hm = re.match(r'^(#{1,6}) (.*)$', l)
            if hm:
                lv, tx = len(hm.group(1)), hm.group(2).strip()
                if lv == 1 and title is None:
                    title = tx
                    continue
                if lv == 1:
                    out.append('## ' + tx)
                elif lv == 6:
                    out.append(f'**{tx}**')
                else:
                    out.append('#' * (lv + 1) + ' ' + tx)
                continue
        out.append(l)
    while out and not out[0].strip():
        out.pop(0)
    return out, title


def escape_cell_pipes(text):
    """表のセル内のコード（`...`）にある `|` を `\\|` にする。GFM はコード内の `|` も列区切りと読むため、
    twin のままでは列がずれる。行の列数が見出し行と食い違うときだけ直し、直した結果が見出しの列数と
    一致しない行はそのまま残す（コードの区切りを読み違えた場合に本物の列区切りを壊さないため）。"""
    cnt = lambda l: len(re.findall(r'(?<!\\)\|', l))
    sep = re.compile(r'^\|[-:| ]+\|$')
    lines = text.split('\n')
    hdr = None
    for i, l in enumerate(lines):
        if not l.startswith('|'):
            hdr = None
            continue
        if hdr is None:
            if i + 1 < len(lines) and sep.match(lines[i + 1]):
                hdr = cnt(l)
            continue
        if sep.match(l) or cnt(l) == hdr:
            continue
        fixed = re.sub(r'(`+)(.+?)\1', lambda m: m.group(1) + re.sub(r'(?<!\\)\|', r'\\|', m.group(2)) + m.group(1), l)
        if cnt(fixed) == hdr:
            lines[i] = fixed
    return '\n'.join(lines)


def tidy(lines, st):
    """コード外の体裁だけを直す（文言は変えない）。
    - 連続する空行を 1 行に（MD012）
    - twin が表のセル内の <hr /> を変換した `*** ** * ** ***` を <hr> に戻す（MD037）
    - 定義リスト由来の単独の `-` 行の直前に空行を入れる（直前の段落の setext 見出し化を防ぐ、MD003）
    - 見出し行の無い表（twin が区切り行から始めた表）に空の見出し行を補う（GFM は見出し行が無いと表にしない）。
      1 行目が列名（短い語のみ・コード無し）の表は、その行を見出し行に上げる
    （原文由来の lint の誤検出は lint_disable.py がファイル単位で止める）"""
    out = []
    infence = None
    for l in lines:
        fm = re.match(r'^\s*(`{3,}|~{3,})', l)
        if fm:
            if infence is None:
                infence = fm.group(1)
            elif l.strip().strip(infence[0]) == '' and len(l.strip()) >= len(infence):
                infence = None
            out.append(l)
            continue
        if infence is None:
            if not l.strip() and out and not out[-1].strip():
                continue
            if '*** ** * ** ***' in l:
                l = l.replace(' *** ** * ** *** ', ' <hr> ').replace('*** ** * ** ***', '<hr>')
                st['hr'] = st.get('hr', 0) + 1
            if l.strip() == '-' and out and out[-1].strip():
                out.append('')
            if re.match(r'^\|(\s*:?-+:?\s*\|)+$', l.strip()) and not (out and out[-1].lstrip().startswith('|')):
                ind = l[:len(l) - len(l.lstrip())]
                out.append(ind + '|' + '   |' * len(re.findall(r'-+', l.strip())))
                st['hdrless'] = st.get('hdrless', 0) + 1
        out.append(l)
    # 補った空の見出し行の直後の 1 行目が列名（短い語のみ・コード無し）なら、それを見出し行に上げる
    i = 0
    while i + 2 < len(out):
        if (re.match(r'^\s*\|(\s+\|)+$', out[i]) and re.match(r'^\s*\|(\s*:?-+:?\s*\|)+$', out[i + 1])
                and out[i + 2].lstrip().startswith('|')):
            cells = [c.strip() for c in out[i + 2].strip().strip('|').split('|')]
            if (len(cells) == out[i].count('|') - 1 and all(cells) and '`' not in out[i + 2]
                    and all(len(c.strip('*')) <= 20 for c in cells)):
                out[i] = out[i + 2]
                del out[i + 2]
                st['hdr_promoted'] = st.get('hdr_promoted', 0) + 1
        i += 1
    return out


def sections(lines, level):
    """level の見出し（'### ' 等）で切った [(heading or None, lines)]。"""
    secs = [[None, []]]
    infence = False
    mark = '#' * level + ' '
    for l in lines:
        if re.match(r'^\s*(`{3,}|~{3,})', l):
            infence = not infence
        if not infence and l.startswith(mark):
            secs.append([l[len(mark):].strip(), [l]])
        else:
            secs[-1][1].append(l)
    if not secs[0][1]:
        secs.pop(0)
    return secs


def split_parts(lines, level=3):
    if len(lines) <= LIMIT or level > 5:
        return [lines]
    parts, cur = [], []
    for _, sl in sections(lines, level):
        if len(sl) > LIMIT:
            if cur:
                parts.append(cur)
                cur = []
            parts.extend(split_parts(sl, level + 1))
            continue
        if cur and len(cur) + len(sl) > LIMIT:
            parts.append(cur)
            cur = []
        cur += sl
    if cur:
        parts.append(cur)
    return parts


def headings_of(lines):
    """(level, text) の列（コード外）。"""
    out = []
    infence = False
    for l in lines:
        if re.match(r'^\s*(`{3,}|~{3,})', l):
            infence = not infence
            continue
        if not infence:
            m = re.match(r'^(#{2,6}) (.*)$', l)
            if m:
                out.append((len(m.group(1)), m.group(2).strip()))
    return out


def plain(text):
    """見出し照合用: タグ・リンク・バッククォートを外し小文字・空白 1 個に。"""
    s = re.sub(r'</?[A-Za-z][^<>]*>', '', text)
    s = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)
    s = H.unescape(s).replace('\xa0', ' ').replace('`', '')
    return re.sub(r'\s+', ' ', s).strip().lower()


def html_heading_ids(full):
    """記事本文の h2〜h6 の (id, 照合用テキスト) を順に返す。"""
    a = full.find('devsite-article-body')
    e = full.find('devsite-content-footer', max(a, 0))
    s = full[max(a, 0):e if e > 0 else len(full)]
    out = []
    for m in re.finditer(r'<h([2-6])\b([^>]*)>(.*?)</h\1>', s, re.S):
        im = re.search(r'\bid="([^"]+)"', m.group(2))
        if im:
            out.append((im.group(1), plain(m.group(3))))
    return out


def align_ids(hids, local):
    """公式 id → (fname, ローカル slug)。順序を保って同じ見出し文字列を対応付ける（先読み 40 件まで）。"""
    alias = {}
    j = 0
    for hid, ht in hids:
        for k in range(j, min(j + 40, len(local))):
            if local[k][2] == ht:
                alias[hid] = local[k][:2]
                j = k + 1
                break
    return alias


def resolve_anchor(b, a):
    """公式アンカー a → (fname, ローカル slug)。alias を優先し、無ければ slug の一致。"""
    if a in b['alias']:
        return b['alias'][a]
    if a in b['anchors']:
        return b['anchors'][a], a
    return None, None


def conversion_note(st, text='', edited=False):
    """そのページで実際に行った変換だけを列挙する Notes 行。"""
    did = ['headings are one level lower than on the page' +
           (' (level-6 headings become bold lines)' if st.get('h6') else '')]
    if st.get('dl'):
        did.append('definition-list bodies are un-indented by four spaces so that they are not read as code; '
                   'the `:` markers of the twin are kept (GitHub Markdown has no definition lists)')
    if st.get('indented_twin'):
        did.append('indented code blocks are fenced')
    m = st.get('matched', 0)
    u = st.get('unmatched_fenced', 0) + st.get('unmatched_indented', 0)
    if m and not u:
        did.append('the text of each code block is taken from the rendered page, because the twin shortens '
                   'the dashes in result-table borders')
    elif m:
        did.append(f'the text of {m} of the {m + u} code blocks is taken from the rendered page, because the twin '
                   'shortens the dashes in result-table borders (the other ' +
                   ('one has' if u == 1 else f'{u} have') + ' no matching block on the rendered page and ' +
                   ('is' if u == 1 else 'are') + ' kept as in the twin)')
    elif u:
        did.append('the code blocks have no matching block on the rendered page and are kept as in the twin')
    if st.get('fuzzy'):
        n = st['fuzzy']
        did.append(f'{n} code block' + ('' if n == 1 else 's') + ' whose twin text is damaged (links expanded into URLs, '
                   '`<...>` dropped, table borders shortened) ' + ('is' if n == 1 else 'are') +
                   ' matched to the rendered page by position and similarity, and the text is taken from the page')
    if any(x in text for x in st.get('wbr', [])):
        did.append('a code value that the rendered page splits into two code elements with a line-break hint (`<wbr>`) '
                   'is written as one code span (the twin leaves a doubled backtick in it)')
    cl = [x for x in st.get('codelinks', []) if x in text]
    if cl:
        did.append('inline code that the twin replaces with its link URL (' + ', '.join(sorted(set(cl))[:3]) +
                   (', ...' if len(set(cl)) > 3 else '') + ') is restored from the link text of the rendered page')
    if st.get('hr'):
        did.append('horizontal rules inside table cells are written as `<hr>`')
    out = ('- Converted mechanically from the official Markdown twin: ' + '; '.join(did[:-1]) +
           ('; and ' if len(did) > 1 else '') + did[-1] + '.' +
           # 訂正・補足で本文やコード例を書き換えたページは、その一覧が後続の Notes にあると書く
           (' The other changes to the text and the code examples, beyond this conversion, are listed in the Notes below.'
            if edited else ' The prose is otherwise unchanged.'))
    raw = [x for x in st.get('raw_lt', []) if f'<{x}>' in text]  # 分割したページでは該当ブロックのある部分だけ
    if raw:
        tags = ', '.join(f'`<{x}>`' for x in raw)
        out += (f'\n- The HTML of the rendered page leaves {tags} unescaped inside a code block, so a browser hides it; '
                'the text is kept here as written in the HTML source.')
    return out


def function_rows(index_twin, built):
    """functions-all の `| [`NAME`](URL#anchor) | Summary |` 行を README の行にする。
    Path はローカルの生成ページ（アンカーが実在するときだけアンカー付き）、無ければ公式 URL。"""
    rows = []
    for m in re.finditer(r'^\| \[`([^`]+)`\]\(' + re.escape(BASE) + r'([^)#\s]+)(?:#([^)\s]*))?\) \| (.*) \|\s*$',
                         index_twin, re.M):
        name, p, a, summ = m.group(1), m.group(2).rstrip('/'), m.group(3) or '', m.group(4)
        summ = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', summ)  # 説明文中のリンクは文字だけ残す
        b = built.get(p)
        tf, la = (resolve_anchor(b, a) if a else (b['files'][0][0], '')) if b else (None, None)
        if tf and is_present(b['group'], tf):
            rel = './' + tf if b['group'] == 'googlesql-functions' else f'../{b["group"]}/{tf}'  # 索引表は reference-template の ./x.md 形式
            path = f'[{tf}]({rel}' + (f'#{la}' if la else '') + ')'
        else:
            path = f'[official]({BASE}{p}' + (f'#{a}' if a else '') + ')'
        rows.append(f'| `{name}` | {summ} | {path} |')
    return rows


def main():
    names = sorted(f[:-3] for f in os.listdir(TW) if f.endswith('.md'))
    pages = {}
    for nm in names:
        path = nm.replace('__', '/')
        if ONLY and nm not in ONLY and path not in ONLY:
            continue
        pages[path] = nm
    index_twin = None
    if INDEX_PAGE in pages:
        index_twin = open(os.path.join(TW, pages[INDEX_PAGE] + '.md'), encoding='utf-8').read()
    for sp in SKIP:
        pages.pop(sp, None)
    report = {}
    built = {}  # path -> {'files': [(fname, lines)], 'anchors': {slug: fname}, 'title': ..., 'group': ...}
    for path, nm in pages.items():
        twin = open(os.path.join(TW, nm + '.md'), encoding='utf-8').read()
        hp = os.path.join(HT, nm + '.html')
        pres, full = html_pres(hp) if os.path.exists(hp) else ([], '')
        body, st = convert(path, twin, pres)
        body = restore_code_links(body, full, path, st)
        st['raw_lt'] = sorted({x for m in re.finditer(r'<pre[^>]*>(.*?)</pre>', full, re.S)
                               for x in re.findall(r'<([A-Z][A-Z0-9_]*)>', m.group(1))})
        st['h6'] = len(re.findall(r'^###### ', re.sub(r'^\s*(`{3,}|~{3,}).*?^\s*\1\s*$', '', twin,
                                                       flags=re.S | re.M), re.M))
        body, t1 = shift_headings(body)
        body = tidy(body, st)
        # twin の H1 は切れていることがある（create-remote-model-open）ため HTML の <title> を優先
        title = html_title(full) or t1 or path.rsplit('/', 1)[1]
        grp, stem = group_of(path)
        parts = split_parts(body)
        files = []
        for i, pl in enumerate(parts, 1):
            fname = f'{stem}.md' if len(parts) == 1 else f'{stem}-{i}.md'
            files.append((fname, pl))
        anchors = {}
        local = []
        for fname, pl in files:
            seen = {'signature--usage': 1, 'notes': 1, 'related': 1}
            for _, tx in headings_of(pl):
                sl = slug(tx, seen)
                anchors.setdefault(sl, fname)
                local.append((fname, sl, plain(tx)))
        alias = align_ids(html_heading_ids(full), local) if full else {}
        st['alias_ids'] = len(alias)
        st['alias_differs'] = sum(1 for k, v in alias.items() if k != v[1])
        built[path] = {'files': files, 'anchors': anchors, 'alias': alias, 'title': title, 'group': grp, 'stats': st}
        report[path] = dict(st, parts=len(files), lines=sum(len(p) for _, p in files))

    link_re = re.compile(r'\]\(' + re.escape(BASE) + r'([^)#\s]+)(#[^)\s]*)?\)')

    def relink(text, here_path, here_file, rev=None):
        # rev が渡されたときは未投入ページへのリンクもいったんローカルに張り、元のリンクを rev に記録する
        # （SQL_FIXES の old はすべて揃った状態の本文で書くため。適用後に unrelink で公式 URL に戻す）
        def rep(m):
            p, a = m.group(1).rstrip('/'), (m.group(2) or '')[1:]
            if p not in built:
                return m.group(0)
            b = built[p]
            if a:
                tf, a = resolve_anchor(b, a)
                if not tf:
                    return m.group(0)
            else:
                tf = b['files'][0][0]
            back = rev is not None and not is_linkable(b['group'], tf, a)
            if not back and not is_linkable(b['group'], tf, a):
                return m.group(0)
            if p == here_path and tf == here_file:
                return '](#' + a + ')' if a else m.group(0)
            rel = tf if b['group'] == built[here_path]['group'] else f'../{b["group"]}/{tf}'
            r = '](' + rel + ('#' + a if a else '') + ')'
            if back:
                rev.setdefault(r, []).append(m.group(0))
            return r
        return link_re.sub(rep, text)

    fidx = {(bb['group'], fn): pp for pp, bb in built.items() for fn, _ in bb['files']}
    loc_re = re.compile(r'\]\(((?:\.\./([a-z-]+)/)?([A-Za-z0-9_.-]+\.md))(?:#([^)\s]*))?\)')

    def unrelink(text, rev, here_group):
        """未投入ページへのローカルリンクを公式 URL に戻す。relink が張ったものは元のリンク、
        SQL_FIXES の new が足したものは alias の逆引きで公式アンカーにする。"""
        def rep(m):
            if m.group(0) in rev:
                return rev[m.group(0)][0]
            g, fn, a = m.group(2) or here_group, m.group(3), m.group(4)
            pp = fidx.get((g, fn))
            if pp is None or is_linkable(g, fn, a or ''):
                return m.group(0)
            if a:
                oa = next((k for k, v in built[pp]['alias'].items() if v == (fn, a)), a)
                return '](' + BASE + pp + '#' + oa + ')'
            return '](' + BASE + pp + ')'
        return loc_re.sub(rep, text)

    if WRITE is not None:
        unknown = sorted(WRITE - {f'{bb["group"]}/{fn}' for bb in built.values() for fn, _ in bb['files']})
        if unknown:
            sys.exit('--write に、入力から生成されないページがあります: ' + ', '.join(unknown))

    for path, b in built.items():
        d = os.path.join(OUT, 'references', b['group'])
        os.makedirs(d, exist_ok=True)
        n = len(b['files'])
        for i, (fname, pl) in enumerate(b['files'], 1):
            text = '\n'.join(pl).rstrip('\n')
            if WRITE is not None and f'{b["group"]}/{fname}' not in WRITE:
                continue
            # コード内はリンク置換しない
            segs = re.split(r'(^\s*(?:`{3,}|~{3,})[^\n]*\n.*?^\s*(?:`{3,}|~{3,})\s*$)', text, flags=re.S | re.M)
            rev = {}
            text = ''.join(s if k % 2 else relink(s, path, fname, rev) for k, s in enumerate(segs))
            old_page = existing_text(b['group'], fname)

            def normalize(s):
                # 既存ページの fence 名を保つ
                if old_page is not None and '```googlesql' not in old_page:
                    s = re.sub(r'^([ \t]*`{3,})googlesql$', r'\1sql', s, flags=re.M)
                # twin はコード表記の中に <var> を残す
                # 左から順にバッククォートを対にする（隣のコード表記との間の </var> は消さない）
                return re.sub(r'`[^`\n]*`', lambda m: re.sub(r'</?var>', '', m.group(0)), s)
            if EXISTING is not None:  # 全ページの生成でも、--existing を付ければ部分更新と同じ表記になる
                text = normalize(text)
            fixnotes = []
            edited = f'{b["group"]}/{fname}' in STD_PREFIX_PAGES  # 公式の本文・コードを書き換えたページ
            for fp, old, new, note in SQL_FIXES:
                if fp == f'{b["group"]}/{fname}':
                    if old is not None:  # None は Notes の追記のみ
                        # 本文を正規化したときは、正規化の前の表記で書かれた項目も同じ正規化で照合する
                        if EXISTING is not None and text.count(old) != 1:
                            old, new = normalize(old), normalize(new)
                        assert text.count(old) == 1, (fp, old)
                        text = text.replace(old, new)
                        edited = True
                    if note:  # None は本文の置換のみ（注記は同じページの別の項目に書く）
                        fixnotes.append(note)
            if f'{b["group"]}/{fname}' in STD_PREFIX_PAGES:
                text = std_prefix(text)
            if PRESENT is not None or WRITE is not None:
                segs = re.split(r'(^\s*(?:`{3,}|~{3,})[^\n]*\n.*?^\s*(?:`{3,}|~{3,})\s*$)', text, flags=re.S | re.M)
                text = ''.join(s if k % 2 else unrelink(s, rev, b['group']) for k, s in enumerate(segs))
            segs = re.split(r'(^\s*(?:`{3,}|~{3,})[^\n]*\n.*?^\s*(?:`{3,}|~{3,})\s*$)', text, flags=re.S | re.M)
            text = ''.join(s if k % 2 else escape_cell_pipes(s) for k, s in enumerate(segs))
            if path in BORROW and i == n:
                url, lang, code = BORROW[path]
                text += f'\n\nSnippet taken from {url}\n\n```{lang}\n{code}\n```'
            ld = LINT_DISABLE.get(f'{b["group"]}/{fname}')
            lint = f'<!-- markdownlint-disable {ld} -->\n\n' if ld else ''
            h1 = b['title'] if n == 1 else f'{b["title"]} (part {i} of {n})'
            notes = [f'- Source: {BASE}{path} (Markdown twin and rendered page fetched {FETCHED}).',
                     conversion_note(b['stats'], text, edited),
                     '- Links to other pages of this reference point to the local files when the target heading '
                     'exists here; all other links point to the official docs.']
            if n > 1:
                notes.append(f'- The official page is split into {n} files at section boundaries; this is part {i}.')
            if path in BORROW and i == n:
                notes.append('- The official page has no code example; the snippet is taken verbatim from a related '
                             f'page of the same reference ({BORROW[path][0]}).')
            notes += fixnotes
            if f'{b["group"]}/{fname}' in REPLACED_UNMATCHED_PAGES:  # 差し替えたブロックは「twin のまま」ではない
                kept = 'has no matching block on the rendered page and is kept as in the twin'
                assert notes[1].count(kept) == 1, (fname, notes[1])  # 文言が変わったら誤った注記を残さず止める
                notes[1] = notes[1].replace(kept, 'is replaced as described in the Notes below')
            if ld:
                notes.append(f'- `{ld}` is disabled for this file because a verbatim string in the official text '
                             'is a false positive for that rule.')
            rel = ['- [Index of this directory](./README.md)']
            for j, (fn2, _) in enumerate(b['files'], 1):
                if j != i and is_linkable(b['group'], fn2, ''):
                    rel.append(f'- [{b["title"]} (part {j} of {n})](./{fn2})')
            out = (f'---\nsource: {BASE}{path}\n---\n\n{lint}# {h1}\n\n## Signature / Usage\n\n{text}\n\n'
                   f'## Notes\n\n' + '\n'.join(notes) + '\n\n## Related\n\n' + '\n'.join(rel) + '\n')
            open(os.path.join(d, fname), 'w', encoding='utf-8').write(out)
    # README（H1 + 索引表）。Description は元の H2（= 生成ページの H3）の見出しを並べる
    groups = {}
    for path, b in built.items():
        groups.setdefault(b['group'], []).append((path, b))
    GT = {'googlesql-functions': 'GoogleSQL functions', 'googlesql-syntax': 'GoogleSQL syntax and statements',
          'bigqueryml-sql': 'BigQuery ML SQL', 'graph-gql': 'BigQuery Graph (GQL)',
          'information-schema': 'INFORMATION_SCHEMA views', 'bq-cli': 'bq command-line tool',
          'dataform-cli': 'Dataform CLI and Dataform core', 'legacy-sql': 'Legacy SQL'}
    for g, items in sorted(groups.items() if WRITE is None else []):
        rows = []
        for path, b in sorted(items, key=lambda x: x[1]['files'][0][0]):
            n = len(b['files'])
            for i, (fname, pl) in enumerate(b['files'], 1):
                hs = [re.sub(r'`', '', tx) for lv, tx in headings_of(pl) if lv == 3]
                desc = ', '.join(hs)
                if len(desc) > 600:
                    desc = desc[:600].rsplit(', ', 1)[0] + ', ...'
                desc = desc.replace('|', '\\|') or '—'
                name = b['title'] if n == 1 else f'{b["title"]} (part {i} of {n})'
                rows.append(f'| {name.replace("|", chr(92) + "|")} | {desc} | [{fname}](./{fname}) |')
        if g == 'googlesql-functions' and index_twin:
            rows = function_rows(index_twin, built) + rows
        readme = f'# {GT.get(g, g)}\n\n| Name | Description | Path |\n| --- | --- | --- |\n' + '\n'.join(rows) + '\n'
        open(os.path.join(OUT, 'references', g, 'README.md'), 'w', encoding='utf-8').write(readme)
    json.dump(report, open(os.path.join(OUT, 'sqlref-report.json'), 'w'), indent=1, ensure_ascii=False)
    json.dump(FUZZY, open(os.path.join(OUT, 'sqlref-fuzzy.json'), 'w'), indent=1, ensure_ascii=False)
    keys = sorted({k for r in report.values() for k in r} - {'parts'})
    tot = {k: sum(r.get(k, 0) for r in report.values() if isinstance(r.get(k, 0), int)) for k in keys if k != 'raw_lt'}
    print('pages', len(report), tot)


if __name__ == '__main__':
    main()
