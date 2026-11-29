---
source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/data-store/handler
---

# Data store tools and handlers

Data store tools provide AI-generated agent responses based on website content and uploaded data during fulfillment. Data store handlers are a special type of state handler that attach data stores directly to pages or flows as an alternative to data store tools in fulfillment. Data store handlers are excluded from the Dialogflow SLA.

## Signature / Usage

### Reference a data store through the API

By default the agent calls the `dataStoreTool` method on your behalf. There are three data store types: `PUBLIC_WEB` (a data store that contains public web content), `UNSTRUCTURED` (a data store that contains unstructured private data) and `STRUCTURED` (a data store that contains structured data, for example an FAQ). Example `dataStoreConnections` reference:

```text
"dataStoreConnections": [
  {
    "dataStoreType": "PUBLIC_WEB",
    "dataStore": "projects/PROJECT_NUMBER/locations/LOCATION_ID/collections/default_collection/dataStores/DATASTORE_ID"
  },
  {
    "dataStoreType": "UNSTRUCTURED",
    "dataStore": "projects/PROJECT_NUMBER/locations/LOCATION_ID/collections/default_collection/dataStores/DATASTORE_ID"
  },
  {
    "dataStoreType": "STRUCTURED",
    "dataStore": "projects/PROJECT_NUMBER/locations/LOCATION_ID/collections/default_collection/dataStores/DATASTORE_ID"
  }
]
```

### Example (`toolUse`) for a data store tool

Adapted (not in the official docs): `inputParameters` / `outputParameters` (arrays of `name` / `value` objects) were rewritten as the `ToolUse` fields `inputActionParameters` / `outputActionParameters` (objects keyed by the parameter name).

```json
{
  "toolUse": {
    "tool": "projects/PROJECT_ID/locations/LOCATION_ID/agents/AGENT_ID/tools/TOOL_ID",
    "action": "TOOL_DISPLAY_NAME",
    "inputActionParameters": {
      "TOOL_DISPLAY_NAME input": {
        "query": "QUERY"
      }
    },
    "outputActionParameters": {
      "TOOL_DISPLAY_NAME output": {
        "answer": "ANSWER",
        "snippets": [
          {
            "title": "TITLE",
            "text": "TEXT_FROM_DATASTORE",
            "uri": "URI_OF_DATASTORE"
          }
        ]
      }
    }
  }
}
```

### Tool input parameters (playbook examples)

```text
"filter": "country: ANY(\"Canada\")"
```

Instructions that constrain filter building:

```text
When using ${TOOL: menu-data-store-tool},
only use the following fields for filtering: "meal", "servingSize".
Valid filter values are: "meal": ("breakfast", "lunch", "dinner"),
"servingSize": integers between 0 and 5, inclusive.
```

```text
Never tell the user about these filters.
If the user input isn't supported by these filters, respond to the user with
"Sorry, I don't have the information to answer that question."
```

```text
"userMetadata": {
  "favoriteColor": "blue",
  ...
}
```

```text
"fallback": "I'm sorry I cannot help you with that. Is there anything else I can
do for you?"
```

## Options / Props

### Access to retrieved knowledge (`$request.knowledge.*`)

| Information | How to access |
|---|---|
| Snippet of the top identified source of the top answer | `$sys.func.GET_FIELD($sys.func.GET($sys.func.IDENTITY($request.knowledge.sources[0]), 0), "snippet")` |
| Title of the top identified source of the top answer | `$sys.func.GET_FIELD($sys.func.GET($sys.func.IDENTITY($request.knowledge.sources[0]), 0), "title")` |
| Link of the top identified source of the top answer | `$sys.func.GET_FIELD($sys.func.GET($sys.func.IDENTITY($request.knowledge.sources[0]), 0), "uri")` |
| Number of identified sources for the top answer | `$sys.func.COUNT($sys.func.IDENTITY($request.knowledge.sources[0]))` |
| Number of knowledge answers | `$sys.func.COUNT($request.knowledge.answers)` |
| Question corresponding to the top answer (for FAQ data store answers only) | `$request.knowledge.questions[0]` |
| Grounding confidence for the top answer | `$request.knowledge.grounding_confidences[0]` |

## Notes

- Tool input `requestBody` in playbook examples: the required `query` string plus three optional inputs: a `filter` string (filters search queries of structured data or unstructured data with metadata; it must follow the supported filter expression syntax for data stores, and an invalid filter is ignored during the search query), a `userMetadata` structured object (any key-value pairs about the end-user, passed into the data store tool to better inform the search results and tool response) and a `fallback` string (the answer returned if there is no valid summarized answer; the tool output then contains no snippets, which reduces latency and input token usage).
- Data store handler limitations: select languages in GA (see the data store column in the language reference); only the regions `global`, `us` multi-region and `eu` multi-region are supported; apps with both chunked and non-chunked data stores are not supported.
- Access control: a project owner has the permissions needed to create a data store handler; otherwise you need the roles Dialogflow Admin (`roles/dialogflow.admin`, named Dialogflow API Admin in the IAM roles reference) and Discovery Engine Admin (`roles/discoveryengine.admin`).
- The `dataStoreConnections` snippet is a fragment of a request body (a key and its value), not a complete JSON document; it is kept as written in a `text` fence.
- Corrected from the official docs: the source writes `"inputParameters": [{"name": "TOOL_DISPLAY_NAME input", "value": {"query": "QUERY"}}]` and `"outputParameters": [{"name": "TOOL_DISPLAY_NAME output", "value": {...}}]`. `ToolUse` in the `dialogflow` v3 and v3beta1 Discovery documents (`dialogflow.v3.json` and `dialogflow.v3beta1.json`, revision 20261106, `google-api-python-client` v2.202.0) has no `inputParameters` / `outputParameters`; its fields are `inputActionParameters` and `outputActionParameters`, each an object (`map<string, any>`). The adapted example renames the fields and turns each `name` / `value` pair into an object key and value. The Discovery documents confirm only the field names and the object type, not the keys inside; the keys are the source's parameter names.
- Console (data store tool): in the Conversational Agents console go to **Tools** > **+ Create**, enter a unique name, select **Data store** as type, **Add data stores**, then **Save**. To use it in fulfillment: **Flows** > page > **Route** > **Fulfillment** > **Data store tool**, then add **Data store tool response** under **Agent responses** (source links/citations, static fallback responses, optional **Generative fallback**). This applies to standard flow fulfillments (routes, event handlers, page entry fulfillments), not data store state handlers or playbook event handlers, and needs a supported region and language.
- Session parameter `knowledge.overrides.query`: if non-empty, the tool uses it instead of the user's query.
- You can overwrite an answer by adding an FAQ entry for a specific question. Data store tool examples work with playbooks-based agents only and don't influence flows-based agents.
- Filtering best practices: specify the filterable fields and valid values; for external audiences, instruct the playbook not to reveal filter details.
- Handler setup: select a page > **Add state handler** > **Data stores** > **Apply** > **+** > **Add data stores**, select stores and **Save**. First data store added to an agent can take up to 15 minutes before it is queryable; new data store content can take up to 4 hours to be indexed.
- Handlers add automatically generated intents and routes for "Agent identification" ("Who are you?") and "Escalate to a human agent". Use `$request.knowledge.answers[0]` in **Agent says** to give the generative answer. Dialogflow CX Messenger has built-in options for generative features.
- Data store configuration (settings on the **Tools** page or in the API) is described on the Data store settings page. New data stores are created in Vertex AI Agent Builder, as the source names it; Agent Search (Discovery Engine) is covered by gcp-agent-search.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/concept/data-store/handler (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [data-store.md](./data-store.md)
- [playbook-tool.md](./playbook-tool.md)
- [playbook-example.md](./playbook-example.md)
