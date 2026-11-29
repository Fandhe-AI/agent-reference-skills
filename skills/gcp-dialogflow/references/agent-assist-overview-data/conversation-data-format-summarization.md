---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/conversation-data-format
---

# Summarization conversation data format

Summarization can be used in conjunction with any Agent Assist feature, or as a stand-alone feature. To implement it you must provide Agent Assist with conversation data that includes annotations: an annotation is a summary of an associated conversation transcript, used to train a model that generates summaries for your agents at the end of each conversation with an end-user.

## Signature / Usage

### Format annotations

Agent Assist Summarization custom models are trained using conversation datasets, which contain your own uploaded transcript and annotation data. Before uploading, make sure that each conversation transcript is in JSON format, has an associated annotation, and is stored in a Cloud Storage bucket. To create annotations, add expected `key` and `value` strings to the `annotation` field associated with each conversation in your dataset. For best results, annotation training data should adhere to the following guidelines:

1. The recommended minimum number of training annotations is 1000. The enforced minimum number is 100.
2. Training data should not contain PII.
3. Annotations should not include any information about gender, race or age.
4. Annotations should not use toxic or profane language.
5. Annotations should not contain any information that can't be inferred from the corresponding conversation transcript.
6. Each annotation can contain up to 3 sections. You can choose your own section names.
7. Annotations should have correct spelling and grammar.

### Transcript with associated annotation

```json
{
  "entries": [
    {
      "text": "How can I help?",
      "role": "AGENT"
    },
    {
      "text": "I cannot login",
      "role": "CUSTOMER"
    },
    {
      "text": "Ok, let me confirm. Are you experiencing issues accessing your account",
      "role": "AGENT"
    },
    {
      "text": "Yes",
      "role": "CUSTOMER"
    },
    {
      "text": "Got it. Do you still have access to the registered email for the account",
      "role": "AGENT"
    },
    {
      "text": "Yes",
      "role": "AGENT"
    },
    {
      "text": "I have sent an email with reset steps. You can follow the instructions in the email to reset your login password",
      "role": "AGENT"
    },
    {
      "text": "That's nice",
      "role": "CUSTOMER"
    },
    {
      "text": "Is there anything else I can help",
      "role": "AGENT"
    },
    {
      "text": "No that's all",
      "role": "CUSTOMER"
    },
    {
      "text": "Thanks for calling. You have a nice day",
      "role": "AGENT"
    }
  ],
  "conversation_info": {
    "annotations": [
      {
        "annotation": {
          "conversation_summarization_suggestion": {
            "text_sections": [
              {
                "key": "Situation",
                "value": "Customer was unable to login to account"
              },
              {
                "key": "Action",
                "value": "Agent sent an email with password reset instructions"
              },
              {
                "key": "Outcome",
                "value": "Problem was resolved"
              }
            ]
          }
        }
      }
    ]
  }
}
```

## Notes

- The transcript fields (`entries`, `text`, `role`, `conversation_info`) follow the conversation transcript data format on [conversation-data-format.md](./conversation-data-format.md).
- Example data is copied as in the source (a `role` of `"AGENT"` appears on the entry `Yes`).
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/conversation-data-format (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [conversation-data-format.md](./conversation-data-format.md)
- [conversation-dataset.md](./conversation-dataset.md)
- [model-training.md](./model-training.md)
