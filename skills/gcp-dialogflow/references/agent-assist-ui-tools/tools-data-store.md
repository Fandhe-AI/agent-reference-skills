---
source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/tools_data_store
---

# OpenAPI Tool for a Data Store (AI Coach)

OpenAPI tools let AI coach retrieve data from remote APIs based on the conversation context. To reach a data store (Datastore) with a complex search API, wrap it in Cloud Run functions that fill in the extra parameters and return only the top hit, then create an OpenAPI tool that calls the function.

## Signature / Usage

### Step 1: Verify the Datastore and search app

Create a Datastore and a search app, then check their solution type, search tier and whether chunking is enabled. Retrieve the chunking configuration:

```bash
gcurl -sX GET \
"https://discoveryengine.googleapis.com/v1alpha/projects/${project_id}/locations/global/collections/default_collection/dataStores/${data_store_id}/documentProcessingConfig"
```

Retrieve the solution type and search tier of the search app (set `engine_id` to the ID of the search app, which is a separate resource from the data store):

Adapted (not in the official docs): the `engines/` path uses `${engine_id}` instead of `${data_store_id}`.

```bash
gcurl -X GET \
"https://discoveryengine.googleapis.com/v1alpha/projects/${project_id}/locations/global/collections/default_collection/engines/${engine_id}"
```

### Step 2: Create Cloud Run functions to call the Datastore

Configure the Cloud Run functions to require an identity token. The function fills in additional fields in the request, calls the Datastore API to perform the search, and processes the response to return the top results. The source's Python function is not reproduced (see Notes). Test the deployed function from a shell (identity token, query `what is the price of iphone 13`):

Adapted (not in the official docs): the whole `Authorization` header, including the `$(gcloud auth print-identity-token)` command substitution, is in one pair of double quotes, and the `CLOUDSDK_CORE_PROJECT` value is in double quotes.

```bash
export CLOUDSDK_CORE_PROJECT="${project_id}"
curl -H "Authorization: Bearer $(gcloud auth print-identity-token)" -H "X-Goog-User-Project: ${CLOUDSDK_CORE_PROJECT}" -H "Content-Type: application/json; charset=utf-8" -X GET "https://${CLOUD_FUNCTION_ENDPOINT}/?query=what%20is%20the%20price%20of%20iphone%2013"
```

### Step 3: Create an OpenAPI tool

Follow the OpenAPI and Integration Connectors tools page to create the tool. This schema shows how the OpenAPI tool talks to the API provided by your Cloud Run functions:

```yaml
openapi: 3.0.0
info:
  title: iphone_price_tool
  description: An API to search document about iPhone prices.
  version: 1.0.0
servers:
  - url: https://${CLOUD_FUNCTION_ENDPOINT}
paths:
  /:
    get:
      summary: Search information about iphone prices
      operationId: search
      parameters:
        - in: query
          name: query
          schema:
            type: string
          required: true
          description: The user's question about iphone price
      responses:
        '200':
          description: Retrieved information about iphone price
          content:
            application/json:
              schema:
                type: object
                properties:
                  content:
                    type: string
                    description: Information about iphone price
        '400':
          description: Bad request, query parameter is missing.
          content:
            text/plain:
              schema:
                type: string
                example: "Please provide a 'query' as a URL parameter for POST requests (e.g., ?query=your_question)."
        '500':
          description: Internal server error.
          content:
            text/plain:
              schema:
                type: string
                example: "Error querying: An unexpected error occurred."
```

### Step 4: Create a generator

Follow the generator step on the OpenAPI and Integration Connectors tools page to create an AI coach generator. Use the AI coach generator content to build LLM prompts.

## Notes

- The source's Python Cloud Run function (about 78 lines) is left out: it assigns shell-style placeholders as Python (`project_id = ${project_id}`, a literal `"${data_store_id}"`, and `projects/${project_id}` inside an f-string), which is not valid Python, and it reads `query` only from a JSON body (`request.get_json(silent=True)`, default `what is the price of iphone 13?`) while the test command and the OpenAPI schema pass `query` as a URL query parameter on a GET. It cannot be repaired from the twin alone.
- Corrected from the official docs: the source's test command writes the header as `-H "Authorization: Bearer "$(gcloud auth print-identity-token)`, with the command substitution outside the quotes, and the assignment as `export CLOUDSDK_CORE_PROJECT=${project_id}`; the page quotes the whole header so the token is passed as part of one argument, and quotes the assigned value.
- Source inconsistency: the OpenAPI `400` example text says "for POST requests" although the schema defines a `get` operation.
- The Cloud Run functions must require an identity token (the test command uses `gcloud auth print-identity-token`); the source does not give the tool-side authentication settings on this page.
- The function in the source authenticates to Discovery Engine with Application Default Credentials (`google.auth.default()`).
- What the source's verification responses show: chunking enabled as `chunkingConfig.layoutBasedChunkingConfig` with `chunkSize` 500 and `includeAncestorHeadings` true; `solutionType` `SOLUTION_TYPE_SEARCH`; `searchEngineConfig.searchTier` `SEARCH_TIER_ENTERPRISE`. The JSON responses and a sample function response are not reproduced.
- Corrected from the official docs: the source retrieves the search app with `"https://discoveryengine.googleapis.com/v1alpha/projects/${project_id}/locations/global/collections/default_collection/engines/${data_store_id}"`, and its function sets `engine_id = "${data_store_id}"`, so it only works when the search app was created with the same ID as the data store. A data store (`.../dataStores/{data_store_id}`) and a search app (`.../engines/{engine_id}`) are separate resources with their own IDs (Discovery Engine `v1alpha` paths `projects.locations.collections.dataStores` and `projects.locations.collections.engines`), so the example uses a separate `engine_id`.
- The source's function calls `.../engines/{engine_id}/servingConfigs/default_chat:search` (Discovery Engine `v1alpha`) with `page_size` `5` and `content_search_spec.search_result_mode` `"CHUNKS"`, and returns only the top hit (`results[0].chunk.content`) as `{"content": ...}`.
- The source uses a `gcurl` helper on this page without defining it; the Agent Assist tools page (OpenAPI and Integration Connectors tools) defines a `gcurl` shell function.
- Other skills: Agent Search / Discovery Engine data stores and search apps are covered by `gcp-agent-search`.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/agent-assist/tools_data_store (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [tools.md](./tools.md)
- [ai-coach-usage.md](./ai-coach-usage.md)
