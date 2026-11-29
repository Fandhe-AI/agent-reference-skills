---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/export-conversations
---

# Export conversations

Preview; this feature won't be made generally available. You can export conversation messages to a Cloud Storage bucket; each conversation is exported as a separate JSON file in the standard conversation data format. A maximum of 10,000 conversations can be exported at a time, and each conversation can have at most 1000 messages.

## Signature / Usage

Authenticate REST requests at the command line with your user account (`gcloud auth login`) and create a request token with `gcloud auth print-access-token`. The exported file has the conversation transcript shape below (snippet from the conversation data format page; `...` marks omitted entries in the source).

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

## Notes

- Caution from the source: "For new Agent Assist use cases, enable **Send data to Customer Experience Insights** in your security settings, and use CX Insights to export your data to BigQuery. For real time streaming delivery of transcripts and suggestions without batch export, you can also configure Pub/Sub notifications on your conversation profile." CX Insights is covered by `gcp-gemini-enterprise-cx`; BigQuery by `gcp-bigquery`.
- Launch stage: Preview, subject to the "Pre-GA Offerings Terms"; Pre-GA features are available "as is" and might have limited support.
- Access control: use end-user credentials for authentication. Your user account must be granted at least a **read** role for the Dialogflow API and an **edit** role (with the ability to overwrite objects) for the Cloud Storage bucket you want to export data to. That edit role lets the account overwrite objects in the bucket; try the export in a disposable project first.
- Only conversations that have been completed are available for export. Old conversations are deleted by the system periodically, so if you try to reference an older conversation it may no longer be available.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/conversation-data-format
- The source has no request example for the export call.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/export-conversations (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [conversation-data-format.md](./conversation-data-format.md)
- [pub-sub.md](./pub-sub.md)
