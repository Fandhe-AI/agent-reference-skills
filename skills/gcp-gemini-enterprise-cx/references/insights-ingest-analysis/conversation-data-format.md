---
source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/conversation-data-format
---

# Conversation data format

CX Insights uses conversation data that you upload to a Cloud Storage bucket. You can provide the data to the API as either audio or text (transcript) files. Each transcript file is a JSON file describing a single conversation.

## Signature / Usage

### Example conversation data file

```json
{
  "conversation_info":{
    "categories":[
      {
        "display_name":"Category 1"
      }
    ]
  },
  "entries": [
    {
      "start_timestamp_usec": 1000000,
      "text": "Hello, I'm calling in regards to ...",
      "role": "CUSTOMER",
      "user_id": 1
    },
    {
      "start_timestamp_usec": 5000000,
      "text": "Yes, I can answer your question ...",
      "role": "AGENT",
      "user_id": 2
    }
  ]
}
```

## Options / Props

### Conversation

| Field | Type | Description |
|---|---|---|
| conversation_info | ConversationInfo { } | Optional. Metadata for the conversation. |
| entries | Entry \[ \] | Required. The chronologically ordered conversation messages. |

### ConversationInfo

| Field | Type | Description |
|---|---|---|
| categories | Category \[ \] | Optional. Custom categories for the conversation data. |

### Category

| Field | Type | Description |
|---|---|---|
| display_name | string | Required. A display name for the category. |

### Entry

| Field | Type | Description |
|---|---|---|
| text | string | Required. The text for this conversation message. |
| user_id | integer | Required. A number that identifies the conversation participant. Each participant should have a single `user_id`, used repeatedly if they participate in multiple conversations. |
| role | string | Required. The conversation participant role. One of: "AGENT", "AUTOMATED_AGENT", "CUSTOMER", "END_USER". |
| start_timestamp_usec | integer | Required. The timestamp for the start of this conversation turn in microseconds of UTC time since Unix epoch. |

## Notes

- Conversation: The top-level object for conversation data.
- ConversationInfo: The metadata for a conversation.
- Category: Conversation data category. If you provide categories with your conversation data, they will be used to identify topics in your conversations. If you don't provide categories, the system will automatically categorize conversations based on the content.
- Entry: Data for a single conversation message.
- Not in the official docs: under the `start_timestamp_usec` definition ("microseconds of UTC time since Unix epoch"), the example's values `1000000` and `5000000` are 1970-01-01T00:00:01Z and 1970-01-01T00:00:05Z; real data uses the actual UTC time of each turn in microseconds since the Unix epoch.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/insights/conversation-data-format (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

- The `...` in the example's `text` values is part of the source's example text, inside the JSON strings; the example is valid JSON and is tagged `json`.

## Related

- [ingest-conversations-api.md](./ingest-conversations-api.md)
- [create-analyze-conversation-api.md](./create-analyze-conversation-api.md)
