---
source: https://docs.cloud.google.com/generative-ai-app-builder/docs/enhance-queries-with-knowledge-graph
---

# Enhance Queries with Google Knowledge Graph (Preview)

**Preview**: the source says this feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms, and that Pre-GA features are available "as is" and might have limited support.

Query knowledge enhancement uses Google's Knowledge Graph to enrich a search query, so that a custom search app can return related documents from your data store even when the user searches for a movie or television show that the data store doesn't contain. For example, a video streaming data store without the movie Inception can still return Interstellar and The Prestige for `inception`.

## Signature / Usage

### Apply knowledge enhancement to a search request

Set `queryKnowledgeEnhancement` on each request to `servingConfigs.search` (`v1alpha`). Before you run the command, replace `PROJECT_ID` and `APP_ID` in its URL. Run it by itself and type `QUERY`, then `PAGE_SIZE` (a positive integer), each on its own line after its prompt appears.

Adapted (not in the official docs): `QUERY` and `PAGE_SIZE` are read at prompts and encoded with `jq` (`pageSize` as a number) instead of being written inside the source's single-quoted `-d '{...}'` argument, and the access token is passed as a header file; see Notes and [Shell conventions](../search-query-results/preview-search-results.md#shell-conventions).

```bash
( set +x; set +a; unset TOKEN QUERY PAGE_SIZE BODY; { [ -t 0 ] || { printf '%s\n' 'Run this command interactively from a terminal.' >&2; false; }; } && printf '%s: ' QUERY >&2 && IFS= read -r QUERY &&
printf '%s: ' PAGE_SIZE >&2 && IFS= read -r PAGE_SIZE &&
[ -n "${QUERY}" ] &&
printf '%s\n' "${PAGE_SIZE}" | grep -Eq '^[1-9][0-9]*$' &&
BODY=$(printf '%s\n' "${QUERY}" |
jq -Rn --argjson page_size "${PAGE_SIZE}" '[inputs] as [$query] | {
"query": $query,
"pageSize": $page_size,
"queryKnowledgeEnhancement": "QUERY_KNOWLEDGE_ENHANCEMENT_MEDIA"
}') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "${TOKEN}" ] &&
printf '%s' "${BODY}" |
curl -q --fail-with-body -X POST -H @<(printf 'Authorization: Bearer %s\n' "${TOKEN}") \
-H "Content-Type: application/json" \
"https://discoveryengine.googleapis.com/v1alpha/projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID/servingConfigs/default_search:search" \
--data @- )
```

When the query was enriched, `queryEnhanced` in the response is `true`. Example response for the query `inception` from a data store that doesn't contain the movie Inception:

```json
{
  "results": [
    {
      "id": "doc-interstellar",
      "document": {
        "structData": {
          "title": "Interstellar",
          "director": "Christopher Nolan"
        }
      }
    },
    {
      "id": "doc-the-prestige",
      "document": {
        "structData": {
          "title": "The Prestige",
          "director": "Christopher Nolan"
        }
      }
    }
  ],
  "totalSize": 2,
  "queryEnhanced": true
}
```

## Options / Props

### `queryKnowledgeEnhancement` values

| Value | Description |
|---|---|
| `QUERY_KNOWLEDGE_ENHANCEMENT_UNSPECIFIED` | Default. The search uses the query that the user entered; no Knowledge Graph enrichment. |
| `QUERY_KNOWLEDGE_ENHANCEMENT_MEDIA` | Enriches the query with movie and television information from the Knowledge Graph. |

### Placeholders

| Name | Description |
|---|---|
| `PROJECT_ID` | The ID of your Google Cloud project. |
| `APP_ID` | The ID of the Agent Search app to query. |
| `QUERY` | The query text, for example the title of a movie or television show. |
| `PAGE_SIZE` | The number of results returned by the search. |

## Notes

- Launch stage: Preview (announced 2026-12-07).
- Limitations: it only enriches queries about movies and television shows, and only applies to custom search apps with data stores of type structured data.
- It is off by default and applied to each request individually. You don't need to update the data store schema, reindex the data store or change a serving config.
- It is available only through the API, not in the Google Cloud console.
- It affects only which documents are retrieved; the existing ranking stack for custom search apps orders the results. Autocomplete isn't affected, and search tuning adjusts ranking, not retrieval.
- Pricing: no separate charge or additional setup, with general or configurable pricing. With configurable pricing it runs as part of the semantic query add-on, so it isn't applied to a request that sets `disableSemanticAddOn` to `true` in `searchAddonSpec`.
- If the enrichment can't run (for example the Knowledge Graph has no matching movie or television show), the search falls back to the entered query and `queryEnhanced` is `false` or omitted. The enriched query and the added information are not returned.
- Versions: the source uses `v1alpha`. The `discoveryengine` `v1` and `v1beta` Discovery documents (revision 20261216) also have `SearchRequest.queryKnowledgeEnhancement`, but whether the feature works on those versions is not confirmed.
- Response field name mismatch: the source calls the response field `queryEnhanced`, but none of the `v1`, `v1beta` or `v1alpha` Discovery documents of revision 20261216 lists that name. Their `SearchResponse` instead has `queryKnowledgeEnhanced` (boolean, output only): "Whether the query was enhanced with Google's knowledge graph before retrieval (see SearchRequest.query_knowledge_enhancement). True only if enhancement was actually applied to this request." Which name a live response returns is not confirmed, so check both `queryKnowledgeEnhanced` and `queryEnhanced` before concluding that the query was not enriched.
- Corrected from the official docs: the source writes `"query": "QUERY"` inside the single-quoted `curl -d '{...}'` body, so a query with an apostrophe, `"` or `\` breaks the shell quoting or the JSON, and sends `"pageSize": "PAGE_SIZE"` as a string placeholder although `SearchRequest.pageSize` is an `integer` in the Discovery document.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the example passes it as a header file from a subshell that starts with `set +x; set +a; unset`.
- Adapted from the official docs: the field names are printed as prompts, the command stops when standard input is not a terminal, `-q` and `--fail-with-body` are added.
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/enhance-queries-with-knowledge-graph (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/feeds/gen-app-builder-release-notes.xml (retrieved 2026-12-23; CC BY 4.0)
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (revision 20261216; retrieved 2026-12-23; also `v1` and `v1beta`)

## Related

- [ranking-overview.md](./ranking-overview.md)
- [configure-serving-controls.md](./configure-serving-controls.md)
- [preview-search-results.md](../search-query-results/preview-search-results.md)
