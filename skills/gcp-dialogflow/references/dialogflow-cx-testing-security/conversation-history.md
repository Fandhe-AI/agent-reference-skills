---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/conversation-history
---

# Conversation history

The conversation history tool browses and analyzes actual production conversations between your agent and end-users, to evaluate performance or debug. Flow and page analysis shows traffic and escalations through the flow graph, helping find hotspots.

## Signature / Usage

Open it in the Conversational Agents console: select project and agent, then **Conversation history** in the navigation menu; optionally filter, then use the Conversations, **Flow Analysis - Table** or **Flow Analysis Graph** tabs.

- Download: up to 50 conversations to CSV (**Open conversation in preview panel** > **Export all conversations**). For larger batches use BigQuery export.
- Enable / disable: the **Enable conversation history** agent setting; retention via `retention_window_days` in security settings.
- Audio playback: enable in general settings before loading a conversation; uses signed URLs to audio in Cloud Storage buckets.
- API (V3beta1, Preview): conversation history reference under `google.cloud.dialogflow.cx.v3beta1#conversationhistory`.

Example query over exported turns (snippet taken from the BigQuery export page):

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

## Options / Props

### Conversation summary columns

| Item | Description |
|---|---|
| Conversation ID | Identifier. |
| Duration | Conversation duration. |
| Turns | Number of turns. |
| Channel | chat (text), voice, or undetermined (no end-user input yet). |
| Language | Conversation language. |
| Environment | The agent's environment. |
| Start time | Start time. |
| Flags | **Live Agent Handoff**, `Abandoned`, or **TU,TD** (answer got an end-user rating). |

### Filters (beyond metadata, except environment and duration)

| Filter | Meaning |
|---|---|
| Intent | The intent was matched at some point. |
| No Match | Some turns resulted in no-match. |
| Flow / Page | Final active flow / page at the end of some turn. |
| Is Live Agent Handoff / Is Abandoned | Flag is set. |
| Conversation ID / Start Time | A specific conversation / a date range. |
| Agent Utterance / User Utterance | Text is a substring of an utterance; must contain complete words bounded by spaces or string ends. |
| Has Thumbs Up / Down Feedback | **TU** / **TD** flag is set. |

### Flow analysis table: flow metrics

| Metric | Meaning |
|---|---|
| Flow name | The flow name for each flow in your agent. |
| Relative traffic | The number of conversations that went through this flow. |
| Escalation rate | Percentage of conversations that result in a request for human escalation, out of all conversations that went through this flow. |
| Exit rate | Percentage of conversations that ended after this flow or transitioned to `SESSION_END` from this flow, out of all conversations that went through this flow. |

### Flow analysis table: page metrics (drill-down into a flow)

| Metric | Meaning |
|---|---|
| Relative traffic | The number of conversations that visited this page. |
| Escalation rate | Percentage of conversations that result in a request for human escalation, out of all conversations that visited this page. |
| Exit rate | Percentage of conversations that exit the flow or exit the session (`END_SESSION`) directly after visiting this page, out of all conversations that visited this page. |
| No match rate | Percentage of conversations that resulted in a no match, out of all conversations that visited this page. |

## Notes

- **Detailed Stats** for a flow shows Next flow and Previous flow transition stats; for a page it shows Intent, Next page and Previous page stats. The **Flow Analysis Graph** tab offers the overlay metrics relative traffic, no match rate, escalation rate and exit rate; low volume paths are hidden at lower zoom levels, and very low volume paths are always hidden.
- Limits: a maximum of 500 turns is logged for each conversation. Flow table / graph views can be slow for large agents; use an intent filter and a date range of one week.
- Permission required: `dialogflow.conversations` (available in a custom role, the administrator role and other Dialogflow CX roles). Audio playback needs permission to generate signed audio URLs and voice conversations imported with audio URIs to Cloud Storage.
- Privacy: Google stores conversation data for 365 days by default (shorten with `retention_window_days` in `SecuritySettings`); you retain ownership, and Google won't use or access it except for customer support.
- The API access is marked Preview (Pre-GA Offerings Terms apply; "as is", limited support).
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/concept/export-bq
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/conversation-history (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [export-bq.md](./export-bq.md)
- [security-settings.md](./security-settings.md)
- [logging.md](./logging.md)
