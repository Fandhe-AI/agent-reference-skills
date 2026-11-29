---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/conversation-data-format
---

# Conversation data format

Conversation data is accepted as transcripts (Smart Reply) and transcripts plus annotation data (Summarization). To use Smart Reply and Summarization during runtime you must provide your own conversation data as JSON-formatted text files, where each file contains data for a single conversation, stored in a Cloud Storage bucket. The Summarization annotation format is on [conversation-data-format-summarization.md](./conversation-data-format-summarization.md).

## Signature / Usage

### Conversation data file (`...` marks omitted entries in the source)

```text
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
    },
    ...
  ]
}
```

## Options / Props

### Conversation (top-level object)

| Field | Type | Description |
|---|---|---|
| conversation_info | ConversationInfo { } | Optional. Metadata for the conversation. |
| entries | Entry [ ] | Required. The chronologically ordered conversation messages. |

### ConversationInfo

| Field | Type | Description |
|---|---|---|
| categories | Category [ ] | Optional. Custom categories for the conversation data. |

### Category

| Field | Type | Description |
|---|---|---|
| display_name | string | Required. A display name for the category. |

### Entry

| Field | Type | Description |
|---|---|---|
| text | string | Required. The text for this conversation message. All text should be capitalized properly. Model quality can be significantly impacted if all letters in the text are either capitalized or lowercase. An error will be returned if this field is left empty. |
| user_id | integer | Optional. A number that identifies the conversation participant. Each participant should have a single `user_id`, used repeatedly if they participate in multiple conversations. |
| role | string | Required. The conversation participant role. One of: "AGENT", "CUSTOMER". |
| start_timestamp_usec | integer | Optional if the conversation is only used for FAQ assist, Article Suggestion and Summarization, otherwise Required. The timestamp for the start of this conversation turn in microseconds. |

## Notes

- Smart Reply can be used in conjunction with any Agent Assist feature, or as a stand-alone feature; to implement it you must provide Agent Assist with conversation data.
- Category: if you provide categories with your conversation data, they will be used to identify topics in your conversations; if you do not, the system will automatically categorize conversations based on the content.
- Cloud Storage bucket: you must provide your conversation data in a Cloud Storage bucket contained within your Google Cloud project. When creating the bucket, select the Google Cloud project you use for Dialogflow; use the Standard Storage class; set the bucket location to a location nearest to your location and note the location ID (for example, `us-west1`) and the bucket name, both needed when providing the conversation data.
- The example file is in a `text` fence because it contains a `...` elision.
- Deprecated: "| Feature | No new conversation profiles date | Deprecated date | Shutdown date |", "| Article suggestion | August 21, 2025 | April 1, 2026 | April 1, 2026 |" and "| FAQ assist | August 21, 2025 | April 1, 2026 | April 1, 2026 |" Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/deprecations (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/conversation-data-format (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [conversation-data-format-summarization.md](./conversation-data-format-summarization.md)
- [conversation-dataset.md](./conversation-dataset.md)
- [export-conversations.md](./export-conversations.md)
