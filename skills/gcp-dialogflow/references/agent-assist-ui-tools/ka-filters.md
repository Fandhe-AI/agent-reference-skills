---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/ka-filters
---

# Knowledge Assist Filters

Filters narrow a search so a knowledge assist generator produces useful suggestions. Document filters pick a category of documents in a Datastore for both generative knowledge assist (GKA) and proactive generative knowledge assist (PGKA), applied through `SearchConfig`. Safety filters customize the sensitivity of the built-in responsible AI (RAI) filters for PGKA suggestions.

## Signature / Usage

### Document filters: set up a Datastore with metadata

Import with metadata to create a Datastore for GKA and PGKA. Provide the metadata as one or more JSONL files located in the higher-level folder of the content used for import (on the AI Applications page: **Data Stores** > **+ Create Data Store**, **Cloud Storage**, **Linked unstructured documents (JSONL with metadata)**, data import option **Full**). Example JSONL file; you can also specify metadata in the `structData` field:

```text
{ "id": "d001", "content": {"mimeType": "text/html", "uri": "gs://example-import/unstructured/first_doc.html"}, "structData": {"property0": "value0", "property1": "value1", "property2": "value2"} }
{ "id": "d002", "content": {"mimeType": "application/pdf", "uri": "gs://example-import/unstructured/second_doc.pdf"}, "structData": {"property0": "value0", "property1": "value3", "property2": "value4"} }
```

### Document filters: apply to a GKA search

To directly apply filter values to a GKA search, call the `SearchKnowledge` API with a `SearchConfig` field in the request:

Adapted (not in the official docs): added the missing `{` after `"searchConfig":` and removed one surplus closing brace so the body is valid JSON.

```json
{
  "query": {
     "text": "test query"
  },
  "conversationProfile": "projects/PROJECT_ID/locations/LOCATION_ID/conversationProfiles/CONVERSATION_PROFILE_ID",
  "sessionId": "SESSION_ID",
  "conversation": "projects/PROJECT_ID/locations/LOCATION_ID/conversations/CONVERSATION_ID",
  "querySource": "AGENT_QUERY",
  "searchConfig": {
    "filterSpecs": [{
      "dataStores": ["projects/PROJECT_NUMBER/locations/LOCATION_ID/collections/default_collection/dataStores/DATASTORE_ID"],
      "filter": "property1 : ANY(\"value1\")" 
      }]
  }
}
```

### Document filters: apply to a whole conversation or to PGKA

To apply filter values across all knowledge search queries and suggestions within a single conversation, use `IngestContextReferences` and attach the conversation ID to the `SearchKnowledge` call. For PGKA, call `CreateConversation` > `IngestContextReferences`; the configuration then applies to all subsequent PGKA queries and answer suggestions in the same conversation.

```json
{
  "conversation": "projects/PROJECT_ID/locations/global/conversations/CONVERSATION_ID",
  "contextReferences": {
   "gka_search_config": {
      "contextContents": [{
"content": "{ \"filterSpecs\": [{ \"dataStores\": [\"projects/PROJECT_NUMBER/locations/LOCATION_ID/collections/default_collection/dataStores/DATASTORE_ID\"], \"filter\": \"property1: ANY    (\\\"value1\\\")\" }] }",
        "contentFormat": "JSON"
      }],
      "updateMode": "OVERWRITE",
      "languageCode": "en-US"
    }
  }
}
```

### Document filters: simulator in the Agent Assist console

In the simulator, select your conversation profile, click **Start** > **Inject context**, enter a **Key**, **Content** and **Format** (Plain text or JSON), then click **Save**. Example context: Key `gka_search_config`, Format `JSON`, Content:

```json
{ "filterSpecs": [{"dataStores" : ["projects/PROJECT_NUMBER/locations/LOCATION_ID/collections/default_collection/dataStores/DATASTORE_ID"], "filter" : "property1 : ANY(\"value1\")" }] }
```

### Safety filters: configure in the conversation profile

Add an `rai_settings` object to the feature configuration for `KNOWLEDGE_ASSIST`, inside the `feature_configs` array of the suggestion feature:

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION/conversationProfiles/PROFILE_ID",
  "human_agent_assistant_config": {
    "human_agent_suggestion_config": {
      "feature_configs": [
        {
          "suggestion_feature": {
            "type": "KNOWLEDGE_ASSIST"
          },
          "rai_settings": {
            "rai_category_configs": [
              {
                "category": "DANGEROUS_CONTENT",
                "sensitivity_level": "BLOCK_FEW"
              },
              {
                "category": "HARASSMENT",
                "sensitivity_level": "BLOCK_MOST"
              }
            ]
          }
        }
      ]
    }
  }
}
```

The source's two configuration examples change a single category: example 1 (allow sensitive healthcare queries) sets `DANGEROUS_CONTENT` to `BLOCK_NONE`, and example 2 (increase strictness) sets `HARASSMENT` to `BLOCK_MOST`, each as a one-entry `rai_category_configs` list.

## Notes

- Corrected from the official docs: the `SearchKnowledge` body was shown as `"searchConfig":` (trailing space, no brace) followed directly by `"filterSpecs": [{` (no opening brace) and ended with three closing braces after `}]`; one `{` was added and one `}` removed.
- The `IngestContextReferences` body in the source has a top-level `"conversation"` field. In the Discovery document for `dialogflow` v2beta1, `conversation` is the path parameter of `projects.locations.conversations.ingestContextReferences` and the request body schema lists only `contextReferences`. The body is kept as the source writes it.
- Permissive: `BLOCK_NONE` disables all filters for a category. Example 1 lowers `DANGEROUS_CONTENT` to `BLOCK_NONE` so queries such as "What are the warning signs of suicide?" are more likely to be processed; the source presents it for business needs such as a healthcare provider's.
- RAI categories: **Dangerous content** (`DANGEROUS_CONTENT` in the examples): content that refers to self harm or anything that is illegal, regulated, or dangerous. **Sexually explicit**: content that is sexually explicit or contains pornographic material. **Harassment** (`HARASSMENT` in the examples): content that is insulting, intimidating, or abusive. **Hate speech**: content that promotes violence or incites hatred against individuals or groups based on certain attributes.
- Default PGKA sensitivity when no custom configuration is given for a category: Dangerous content `BLOCK_FEW`; Sexually explicit `BLOCK_SOME`; Harassment `BLOCK_SOME`; Hate speech `BLOCK_SOME`.
- Sensitivity levels: `BLOCK_MOST` blocks a wide range of content that could potentially fall into the category; `BLOCK_SOME` blocks content that is clearly identified as belonging to the category; `BLOCK_FEW` blocks only the most severe instances of content for the category; `BLOCK_NONE` disables all filters for the specified category.
- Each RAI category can be configured only once per `RaiSettings` object; duplicate entries for the same category result in a configuration error.
- Safety filter customization applies to the PGKA feature. Generative features in Agent Assist have built-in RAI safety filters; default levels can be too restrictive for some industries (the source's example is a healthcare provider).
- See the Agent Search documentation for more examples of filter expressions. Datastores and search apps are covered by `gcp-agent-search`; Cloud Storage import locations by `gcp-storage`.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/ka-filters (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [tools-data-store.md](./tools-data-store.md)
- [ai-coach-usage.md](./ai-coach-usage.md)
