---
source: https://firebase.google.com/docs/cloud-messaging/fcm-bigquery-ai
---

# Query FCM BigQuery data with an AI agent

Use the BigQuery MCP Toolbox to ask questions about exported FCM data.

## Signature / Usage

The kind of aggregate an agent runs for "how many notifications were sent". Snippet taken from https://firebase.google.com/docs/cloud-messaging/understand-delivery

```sql
SELECT COUNT(1)
FROM `project ID.firebase_messaging.data`
WHERE
  _PARTITIONTIME = TIMESTAMP('date as YYYY-MM-DD')
  AND event = 'MESSAGE_ACCEPTED'
  AND message_type = 'DISPLAY_NOTIFICATION';
```

## Options / Props

| Item | Description |
| --- | --- |
| MCP tools | `execute_sql`, `get_dataset_info`, `get_table_info`, `list_dataset_ids`, `list_table_ids` |
| Prompt examples | "How many FCM notifications were sent in the last 7 days?", "Graph the data by date.", "What are some common errors for missing notifications?" |

## Notes

- AI tools and MCP are experimental and can make mistakes; check the data source. Consider turning off data tracking and model training on the agent.
- Prerequisite: BigQuery export enabled (see [delivery reports](./understand-delivery.md)); then install the toolbox following [Use BigQuery with agents](https://cloud.google.com/bigquery/docs/pre-built-tools-with-mcp-toolbox).
- The page has no code; the query above is borrowed.
- Source: https://firebase.google.com/docs/cloud-messaging/fcm-bigquery-ai (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Message delivery reports](./understand-delivery.md)
