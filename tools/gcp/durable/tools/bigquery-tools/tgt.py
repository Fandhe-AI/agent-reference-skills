"""bigquery の対象接頭辞（navcrawl / links / denom で共用）。COUNT_ONLY は候補数だけ数える（クロール・取得はしない）。
BigQuery 本体（bigquery/）・Knowledge Catalog（knowledge-catalog/、旧 dataplex/）・Data Catalog（data-catalog/）・
Google Cloud Lakehouse（lakehouse/、旧 biglake/）・Dataform（dataform/）・Conversational Analytics API / data agents（gemini/data-agents/、旧 gemini/docs/conversational-analytics-api/）・Dataprep（dataprep/）。"""
import re
TGT = re.compile(r"^(bigquery|knowledge-catalog|dataplex|data-catalog|lakehouse|biglake|dataform|dataprep|gemini/data-agents|gemini/docs/conversational-analytics-api)(/|$)")
COUNT_ONLY = re.compile(r"^$a")
