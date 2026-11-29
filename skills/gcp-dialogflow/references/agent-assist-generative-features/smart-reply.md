---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/smart-reply
---

# Smart Reply

Smart Reply follows a conversation between a human agent and an end user and surfaces suggested responses to the human agent. Suggestions come from a custom model trained on your own conversation data. You can use the Agent Assist console to upload data, train a model and test results at design time; to see Smart Reply suggestions at runtime you must call the API directly. Agent Assist also provides public conversation data, a pre-trained model and an allowlist to try the integration (see the conversation data format documentation).

## Signature / Usage

### Train and deploy a model

Each step is a REST call on the Dialogflow v2 API (the source describes the methods without request bodies):

1. Create a conversation dataset: `create` on `ConversationDataset`. The response contains a conversation dataset ID.
2. Import transcripts: `importConversationData` on `ConversationDataset`. Required: the dataset ID and an `inputConfig` path to JSON transcripts in a Cloud Storage bucket. The response is a long-running operation to poll for completion.
3. Create a conversation model: `create` on `ConversationModel`; this also creates the model's allowlist. Required: `datasets` with a single conversation dataset ID, and `smartReplyModelMetadata` (empty object or populated to override defaults). Poll the long-running operation; when complete, the model ID is `name` and the allowlist ID is `smart_reply_model_metadata.associated_allowlist_info.document`.
4. Deploy: `deploy` on `ConversationModel` with the conversation model ID.

### Manage the allowlist

1. Export: `export` on the `Document` resource to a `CSV` file in Cloud Storage (required: `gcsDestination`). Set `smart_messaging_partial_update` to `true` to add a unique ID column per message.
2. Review: download the `CSV`, edit it, and upload it back. Only responses on the allowlist can be surfaced to human agents.
3. Update: `reload` on the `Document` resource. The allowlist resource name (`name`) goes in the URL, not in the body: `POST https://dialogflow.googleapis.com/v2/projects/project-id/knowledgeBases/knowledge-base-id/documents/allowlist-id:reload` (Discovery `dialogflow.projects.knowledgeBases.documents.reload`, path `v2/{+name}:reload`). In v2 the request body takes the Cloud Storage path of the `CSV` file in `contentUri`, and `smartMessagingPartialUpdate` (`true` updates only the messages identified by the ID column). In v2beta1 the body takes `gcsSource` instead and has no `smartMessagingPartialUpdate`, so a partial update needs v2. Example v2 request body:

Adapted (not in the official docs): the source's body (`name` plus `gcsSource`) matches neither version, so it is rewritten for v2: `name` moved to the URL and `gcsSource.uri` replaced with `contentUri`.

```json
{
  "contentUri": "gs://revised_smart_reply_allowlist_path"
}
```

### Evaluate a trained model

Call `CreateConversationModelEvaluation` on a `ConversationModel` resource (returns a long-running operation). Required: `InputDataset` (test dataset) and `allowlist_document`. The operation state is one of `INITIALIZING`, `RUNNING`, `SUCCEEDED`, `CANCELLED`, `FAILED`. A `ConversationModelEvaluation` is returned on completion.

### Create a conversation profile

Call `create` on the `ConversationProfile` resource with your knowledge base ID, document ID, project ID and model ID:

Adapted (not in the official docs): removed two stray closing-brace lines after `"maxResults": 3` that left the braces unbalanced, so that `maxResults` stays in `queryConfig` and `conversationModelConfig` sits on the feature config, where the v2 Discovery document defines them.

```json
{
  "displayName":"smart_reply_assist",
  "humanAgentAssistantConfig":{
    "humanAgentSuggestionConfig":{
      "featureConfigs":[
        {
          "suggestionFeature": { "type":"SMART_REPLY" },
          "queryConfig": {
            "documentQuerySource":{
              "documents": ["projects/PROJECT_ID/knowledgeBases/KNOWLEDGE_BASE_ID/documents/DOCUMENT_ID"]
              },
                "maxResults": 3
              },
          "conversationModelConfig":{
            "model": "projects/PROJECT_ID/conversationModels/MODEL_ID"
          }
        }
      ]
    }
  }
}
```

## Notes

- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/smart-reply (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the source's reload example is `"name":"projects/project-id/knowledgeBases/knowledge-base-id/documents/allowlist-id",` followed by `"gcsSource" {` (no colon) with `"uri": "gs://revised_smart_reply_allowlist_path"`, and its required fields are "The `gcsSource` is the Cloud Storage path to the `CSV` file." and `name`. The source links the v2 `Document` resource, where `name` is the path parameter of `v2/{+name}:reload` and the body is `ReloadDocumentRequest`; the example above is the v2 form with `contentUri`.
- Corrected from the official docs: in the profile body the `},` line that closes `queryConfig` after `"maxResults": 3` was followed by two extra lines, `}` and `},`, before `"conversationModelConfig":{`; both were removed (v2 Discovery: `maxResults` is a field of `SuggestionQueryConfig`, `conversationModelConfig` of `SuggestionFeatureConfig`).
- Limits: a conversation dataset must contain at least 30,000 conversations, otherwise model training fails; uploading at least 3 months of conversations is recommended; the maximum number of messages in a conversation dataset is 1,000,000. Each transcript is in `JSON` format in a Cloud Storage bucket. A test dataset should contain a minimum of 1000 conversations (metrics are more reliable with more), must not contain data from the training dataset, and uses the conversation dataset format.
- Evaluation metrics: `allowlist_coverage` is the percentage of agent messages in the test dataset covered by the allowlist; `recall` is the percentage of agent messages in the test dataset that are contained in the allowlist and appear in the top 3 suggestions surfaced by the Smart Reply model.
- `smart_messaging_partial_update`: if `true` on export, the `CSV` includes a column with a unique ID for each message, and a later `reload` with `smart_messaging_partial_update` set to `true` in the `ReloadDocumentRequest` updates only the specified messages; if `false` or not set, the column doesn't appear and updates require the entire document.
- Discovery check on the reload body: in the `dialogflow` v2 Discovery document `ReloadDocumentRequest` has `contentUri`, `importGcsCustomMetadata` and `smartMessagingPartialUpdate` (no `gcsSource`, no `name`); in v2beta1 it has `gcsSource` and `importGcsCustomMetadata` (no `smartMessagingPartialUpdate`, no `name`). The Discovery document gives no description of `contentUri`; the `gs://bucket-name/object-name` form for `contentUri` is documented for `Document` creation on https://docs.cloud.google.com/dialogflow/es/docs/how/knowledge-bases (retrieved 2026-11-28).
- `SuggestionFeatureConfig.enable_inline_suggestion` (recommended by the source: when `true`, later `AnalyzeContent` calls return a list of suggestions) is not listed in the `dialogflow` v2 or v2beta1 Discovery document.
- Create the dataset and train the model first (https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/conversation-dataset and https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/model-training).
- When you send data to the API, it attempts to redact all personally identifiable information (PII). To ensure the model has no PII, sanitize first and replace redacted words with placeholders such as `REDACTED_NUMBER` or `REDACTED_NAME`. Remove data collected from children before sending.
- Edit allowlist responses only for spelling and grammar; the more edited text deviates from the model's meaning, or the more new messages you create, the less likely a message is surfaced.
- Import, model creation, export and evaluation return long-running operations that you can poll to check for completion. Cloud Storage is covered by `gcp-storage`.
- Generative smart reply is a separate page: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/priv/generative-smart-reply
- The source gives no request bodies for dataset, model, deploy, export or evaluation calls.

## Related

- [generative-knowledge-assist.md](./generative-knowledge-assist.md)
- [summarization-with-custom-sections.md](./summarization-with-custom-sections.md)
