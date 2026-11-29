---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/export-bq
---

# Export conversation history to BigQuery

Once configured, all live conversation history is written to your BigQuery table, giving advanced analysis tools to debug and improve the agent and discover patterns. At most 500 turns can be exported for each conversation.

## Signature / Usage

### Create the table

Create a dataset, then a table with this SQL definition (replace the dataset name), and enable BigQuery export in the agent settings with the dataset and table names. Conversation history must be enabled.

```sql
CREATE TABLE <your_dataset_name>.dialogflow_bigquery_export_data(
  project_id STRING,
  agent_id STRING,
  conversation_name STRING,
  turn_position INTEGER,
  request_time TIMESTAMP,
  language_code STRING,
  request JSON,
  response JSON,
  partial_responses JSON,
  derived_data JSON,
  conversation_signals JSON,
  bot_answer_feedback JSON
);
```

### Example query

```sql
SELECT
  request_time,
  conversation_name,
  turn_position,
  JSON_VALUE(request, '$.queryInput.text.text') AS input_text,
  JSON_VALUE(response, '$.queryResult.match.matchType') AS match_type,
  JSON_VALUE(response, '$.queryResult.currentPage.displayName') AS page_name,
  JSON_VALUE(response, '$.queryResult.responseMessages[0].text.text[0]') AS response_text
FROM
  `PROJECT_ID.DATASET_NAME.dialogflow_bigquery_export_data`
WHERE
  DATE(request_time) = CURRENT_DATE()
ORDER BY
  request_time DESC;
```

Replace `PROJECT_ID` with your project ID and `DATASET_NAME` with the BigQuery dataset name.

## Options / Props

### Table columns (one row per conversational turn)

| Column | Type | Description |
|---|---|---|
| project_id | STRING | The project ID. |
| agent_id | STRING | The agent ID. |
| conversation_name | STRING | Fully qualified resource name for the session. |
| turn_position | INTEGER | The conversational turn number. |
| request_time | TIMESTAMP | Time of the turn. |
| language_code | STRING | The language tag. |
| request | JSON | The detect intent request. |
| response | JSON | The detect intent response. |
| partial_responses | JSON | Partial responses if applicable. |
| derived_data | JSON | Additional metadata for the turn. |
| conversation_signals | JSON | NLU related analytics data (ConversationSignals schema). |
| bot_answer_feedback | JSON | Answer feedback if provided. |

## Notes

- If the agent is protected by a CMEK, a warning appears when the destination BigQuery table is not CMEK protected.
- Cross-project permissions: if the agent and BigQuery data are not in the same project, the service account associated with your Dialogflow project (format `service-<dialogflow-project-number>@gcp-sa-dialogflow.iam.gserviceaccount.com`) must also have the `roles/bigquery.dataEditor` IAM permission for the BigQuery dataset in your BigQuery project.
- The user configuring the export must have permissions on the BigQuery project, otherwise it does not appear as an option in the Dialogflow console. The minimum permission is `resourcemanager.projects.get`; alternatively `roles/browser` or `roles/bigquery.metadataViewer` include this permission without requiring access to the BigQuery dataset.
- Distance line: BigQuery datasets, tables and SQL belong to `gcp-bigquery`.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/export-bq (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [conversation-history.md](./conversation-history.md)
- [redaction.md](./redaction.md)
- [cmek.md](./cmek.md)
