---
source: https://docs.cloud.google.com/generative-ai-app-builder/docs/about-generic-search
---

# About Agent Search for custom apps

Introduces the capabilities of Agent Search (formerly Vertex AI Search) for custom apps: a Google-quality search and content discovery engine for website data and other structured or unstructured data, combining keyword and semantic search with grounded AI answers, personalization, and serving controls.

## Signature / Usage

### Create a custom search app (REST)

Snippet taken from https://docs.cloud.google.com/generative-ai-app-builder/docs/create-engine-es (the twin for this page has no code block). `industryVertical` is `GENERIC` for custom search apps:

Before you run it, replace `SEARCH_TIER` with `SEARCH_TIER_STANDARD` or `SEARCH_TIER_ENTERPRISE`, and `SEARCH_ADD_ON` with `SEARCH_ADD_ON_LLM` to turn on generative responses; to create the app without the add-on, delete the `"searchAddOns"` line and the comma at the end of the `"searchTier"` line. Left as is, the two placeholders are not valid values and the request fails.

Run the command by itself and type `APP_DISPLAY_NAME` on one line at the prompt; `jq` (required) encodes it as a JSON string, and nothing is sent if the input ends first or the line is empty. When you paste, paste the command alone: a line pasted together with it is read as the value. In a script run as `bash script.sh`, `read` reads the standard input of the script, not the next line of the script (that line runs as a command, and with no input nothing is sent), so pass the value on standard input (it must be a single line: only the first line of the input is read and sent; that line must end with a newline, because `read` fails on a last line without one), for example `printf '%s\n' "$APP_DISPLAY_NAME" | bash script.sh`, or `bash script.sh <<'EOF'` followed by the value and a line `EOF`.

Adapted (not in the official docs): the request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the values read by one `IFS= read -r` per placeholder (`APP_DISPLAY_NAME`), rejected with `[ -n ... ]` when empty, and sent on standard input with `--data @-`, instead of putting `"APP_DISPLAY_NAME"` inside the single-quoted `-d '{...}'` argument, so apostrophes, double quotes and backslashes in these values cannot break the shell quoting or the JSON; every other field is unchanged. `printf` is a shell builtin, so these values reach `jq` on standard input, not in its arguments (the process list). The body is built in its own step (`BODY=$(... | jq ...) &&`) and piped to `curl` with the `printf` builtin, so a `jq` error stops the command before `curl` runs. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body.

```bash
( set +x; set +a; unset TOKEN APP_DISPLAY_NAME BODY; printf '%s: ' APP_DISPLAY_NAME >&2 && IFS= read -r APP_DISPLAY_NAME &&
[ -n "$APP_DISPLAY_NAME" ] &&
BODY=$(printf '%s\n' "$APP_DISPLAY_NAME" |
jq -Rn '[inputs] as [$app_display_name] | {
  "displayName": $app_display_name,
  "dataStoreIds": ["DATA_STORE_ID"],
  "solutionType": "SOLUTION_TYPE_SEARCH",
  "industryVertical": "GENERIC",
  "searchEngineConfig": {
     "searchTier": "SEARCH_TIER",
     "searchAddOns": ["SEARCH_ADD_ON"]
   }
}') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" |
curl -q --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
-H "X-Goog-User-Project: PROJECT_ID" \
"https://discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/collections/default_collection/engines?engineId=APP_ID" \
--data @- )
```

## Notes

- Key capabilities:
  - High-quality search: Understands user intent, including complex and natural language queries; combines keyword and semantic search
  - Personalized browse: Personalized results without a specific search query, and a personalized feed based on user context and navigation patterns
  - Data sources: Website, Structured Data (databases, JSON files in Cloud Storage, BigQuery tables), Unstructured Data (PDF, HTML, TXT, JPEG and PNG files in Cloud Storage or BigQuery), Blended Search (multiple data stores in one app)
  - Grounded AI answer generation: AI answers grounded in your data with citations; follow-up questions and related queries
  - Personalization: Improves results and ranking over time from user events such as clicks and conversions
  - Data management and CRUD operations: Create, read, update and delete documents in data stores; selectively delete individual records
  - Customization: Tune and configure the search and browse experience
- Components:
  - Data store: Stores content from the data sources (public website, structured, unstructured)
  - Data processing and indexing: Keyword extraction, semantic understanding using embeddings (Agent Search manages the lifecycle of the underlying vector index; direct access to the underlying vector database isn't supported), metadata processing, advanced document parsing (tables, images, graphs via OCR or layout parsing)
  - Search app: Connects to one or more data stores; for blended search, data is ingested through connectors; search and browse behavior is configured at the app level
  - User query: Search query (text or images, powered by autocomplete) or navigational query / browse (personalized, no specific query)
  - Retrieval and ranking: Query understanding (natural language processing, filters with natural language understanding, knowledge graph, optional spelling correction / synonyms / query rephrasing); retrieval (keyword matching, semantic search, filtering); ranking (relevance, web signals for website search, boosting and burying, personalization, ordering)
  - Results and answer generation: Search results (snippets, extractive answers, extractive segments, serving controls, tuning), answer generation with citations, personalized browse
  - User events: Tracks clicks and views to improve search and personalization
- Configuration areas:
  - Data preparation: Schema for structured data (provide or auto-detect), metadata, chunking, parsing (digital parser, OCR parser for PDFs, Layout Parser), custom embeddings
  - Data ingestion: Crawling for website data; structured and unstructured data from Cloud Storage and BigQuery or through the REST API; CRUD operations
  - Search and browse configuration: Field settings, autocomplete, serving controls (boost/bury, filter, synonyms, redirect, promote controls), search tuning (Preview), website-specific configurations (advanced indexing, refresh web pages by automatic / manual / sitemap-based refresh)
  - Retrieval: Filter with natural-language understanding, filter by document-level relevance, filter using metadata, enhance queries with Google Knowledge Graph (Preview) to return related documents when the user searches for a movie or television show that the data store doesn't contain (`references/ranking-serving-controls/enhance-queries-with-knowledge-graph.md`)
  - Ranking: Boost or bury, order web search results, order results from structured data stores
  - Search results: Answers and follow-ups, search summaries, snippets and extractive content, personalized browse (requires user events)
  - User events: Record clicks and views to improve search and personalization
- Vertical-specific apps are separate: media search and recommendations, commerce and retail (AI Commerce Search), and healthcare search. Agent Search for healthcare is deprecated: "Agent Search for healthcare is deprecated and won't be available after May 15, 2027." (https://docs.cloud.google.com/generative-ai-app-builder/docs/prepare-data, retrieved 2026-11-21).
- Search tuning is marked Preview in the source.
- The diagrams (Figure 1 and Figure 2) in the source are not reproduced.
- Corrected from the official docs: the source writes free-text placeholders inside the single-quoted `curl -d '{...}'` body (`"displayName": "APP_DISPLAY_NAME"`). Replacing them with text that contains an apostrophe ends the shell quoting, and text with `"` or `\` makes the JSON invalid, so the body is built with `jq -Rn` from the values, which the `printf` builtin writes to its standard input (not its arguments), and sent with `--data @-` (`man jq` 1.7.1: `--raw-input / -R` "each line of text is passed to the filter as a string"; `inputs` "Outputs all remaining inputs, one by one.").
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Adapted from the official docs: the commands that read values print each field name as a prompt on standard error (`printf '%s: ' NAME >&2`, `(hidden)` for a secret read with `-s`) before each `read`; the source commands take no input.
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/about-generic-search (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/generative-ai-app-builder/docs/create-engine-es (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the text before the example says which values replace `SEARCH_TIER` and `SEARCH_ADD_ON` and how to leave out the add-on; in the `discoveryengine.v1` Discovery document, `GoogleCloudDiscoveryengineV1EngineSearchEngineConfig.searchTier` takes `SEARCH_TIER_STANDARD` ("Standard tier.") or `SEARCH_TIER_ENTERPRISE` ("Enterprise tier."), and `searchAddOns` takes `SEARCH_ADD_ON_LLM` ("Large language model add-on."); `SEARCH_TIER_UNSPECIFIED` and `SEARCH_ADD_ON_UNSPECIFIED` are described as "Default value when the enum is unspecified. This is invalid to use."
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.

## Related

- [try-enterprise-search.md](./try-enterprise-search.md)
- [generic-search-checklist.md](./generic-search-checklist.md)
- [website-search-checklist.md](./website-search-checklist.md)
- [about-advanced-features.md](./about-advanced-features.md)
- [create-engine-es.md](./create-engine-es.md)
