---
source: https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-by-relevance
---

# Filter Search Results by Document-Level Relevance

In a search request you can specify document-level relevance filters so that only documents that meet a threshold are returned. A high threshold returns fewer documents; a low threshold can dilute results with documents of little relevance. Thresholds are set separately for keyword search and semantic-similarity search.

## Signature / Usage

### Relevance filter definition

Specify only one threshold type (`relevanceThreshold` or `semanticRelevanceThreshold`) for each search type. You can specify one or both search types.

```json
{
  "relevanceFilterSpec": {
    "keywordSearchThreshold":  {
      "relevanceThreshold": "LOW"
    },
    "semanticSearchThreshold":  {
      "semanticRelevanceThreshold": 0.871
    }
  }
}
```

The keyword search retrieves documents by keyword matching and filters them with a low relevance threshold (many documents). The semantic search retrieves by semantic similarity and filters with a high semantic relevance threshold of `0.871` (fewer documents). The emphasis is on keyword matching. The opposite emphasis (fragment):

```text
"relevanceFilterSpec": {
    "keywordSearchThreshold":  {
        "semanticRelevanceThreshold": 0.871
    },
    "semanticSearchThreshold":  {
        "relevanceThreshold": "LOW"
    }
}
```

### Search with a relevance filter

Search with `engines.servingConfigs.search` (recommended by the source) over the app.

Run the command by itself and type the query text, then `SEMANTIC_RELEVANCE_THRESHOLD` (a decimal from `0` to `1`, for example `0.871`), each on its own line after its prompt appears; `jq` (required) encodes `QUERY` as a JSON string and sends the threshold as a JSON number, and nothing is sent if the input ends first, the query is empty, or the threshold is not such a number. When you paste, paste the command alone: lines pasted together with it are read as values. In a script run as `bash script.sh`, `read` reads the standard input of the script, not the next lines of the script (they run as commands, and with no input nothing is sent), so pass the 2 values on standard input, one per line in the order above (each value must be a single line: a value with a line break would shift the values after it, so when standard input is not a terminal the command sends nothing if any input remains after the last value; the last line must end with a newline, because `read` fails on a last line without one), for example `printf '%s\n' "$QUERY" "$SEMANTIC_RELEVANCE_THRESHOLD" | bash script.sh`, or `bash script.sh <<'EOF'` followed by the 2 lines and a line `EOF`.

With user ADC, if a quota project is required, add the `X-Goog-User-Project: PROJECT_ID` header; the caller needs `serviceusage.services.use` on that project (the quota project page: "You can specify the quota project in a REST request using the `x-goog-user-project` header.", "The principal making the request must have the required permissions on the quota project.", and the permission is "required to set a project as the quota project, or use that quota project in a request"; see also references/agent-search-overview-setup/authentication.md).

Adapted (not in the official docs): `relevanceThreshold` is the source's own example value `"LOW"` instead of the unreplaced `"RELEVANCE_THRESHOLD"` placeholder; change it to `HIGH`, `MEDIUM` or `LOWEST` as needed (see the table under Options / Props). Removed the `servingConfig` body field, because the `discoveryengine.v1` request schema (`SearchRequest`) does not define it and the URL path already carries the serving config (`v1/{+servingConfig}:search`). Also, the request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the text read by `IFS= read -r QUERY`, rejected with `[ -n ... ]` when empty, and sent on standard input with `--data @-`, instead of putting `"QUERY"` inside the single-quoted `-d '{...}'` argument, so apostrophes, double quotes and backslashes in the query cannot break the shell quoting or the JSON; every other field except `semanticRelevanceThreshold` is unchanged. `printf` is a shell builtin, so these values reach `jq` on standard input, not in its arguments (the process list). The body is built in its own step (`BODY=$(... | jq ...) &&`) and piped to `curl` with the `printf` builtin, so a `jq` error stops the command before `curl` runs. `SEMANTIC_RELEVANCE_THRESHOLD` is read the same way, checked with `grep -Eq` against `^(0(\.[0-9]+)?|1(\.0+)?)$` (the Discovery document says for `semanticRelevanceThreshold` "The value must be in [0.0, 1.0].") and passed with `jq --argjson`, so the value is never read as part of the jq program and a value out of range or not a number sends nothing. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body. When standard input is not a terminal, `{ [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; }` after the last `read` stops the command if more input follows the values (a further line, or text without a final newline), which happens when a piped value contains a line break.

```bash
( set +x; set +a; unset TOKEN QUERY SEMANTIC_RELEVANCE_THRESHOLD EXTRA_LINE BODY; printf '%s: ' QUERY >&2 && IFS= read -r QUERY && printf '%s: ' SEMANTIC_RELEVANCE_THRESHOLD >&2 && IFS= read -r SEMANTIC_RELEVANCE_THRESHOLD && { [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; } &&
[ -n "$QUERY" ] &&
printf '%s\n' "$SEMANTIC_RELEVANCE_THRESHOLD" | grep -Eq '^(0(\.[0-9]+)?|1(\.0+)?)$' &&
BODY=$(printf '%s\n' "$QUERY" |
jq -Rn --argjson semantic_relevance_threshold "$SEMANTIC_RELEVANCE_THRESHOLD" '[inputs] as [$query] | {
"query": $query,
"relevanceFilterSpec": {
  "keywordSearchThreshold":  {
      "relevanceThreshold": "LOW"
  },
  "semanticSearchThreshold":  {
      "semanticRelevanceThreshold": $semantic_relevance_threshold
  }
}
}') &&
TOKEN=$(gcloud auth application-default print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" |
curl -q --fail-with-body -X POST -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
"https://discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID/servingConfigs/default_search:search" \
--data @- )
```

## Options / Props

| Placeholder / field | Description |
|---------------------|-------------|
| `PROJECT_ID` | The ID of the project that hosts the app (`APP_ID`) and its serving config in the request URL. |
| `APP_ID` | The ID of the Agent Search app that you want to query. |
| `QUERY` | The query text to search. |
| `RELEVANCE_THRESHOLD` / `relevanceThreshold` | One of `HIGH`, `MEDIUM`, `LOW`, `LOWEST`. Coarse-grained; uses a proprietary model that may use signals such as keyword-similarity, topicality and semantic-similarity scores. `HIGH` may return fewer documents; `LOWEST` may return more, possibly irrelevant ones. |
| `SEMANTIC_RELEVANCE_THRESHOLD` / `semanticRelevanceThreshold` | Floating point value in the range [0,1]. Fine-grained; relies solely on the semantic-similarity score. Not in the official docs: `0` disables filtering by the semantic threshold; metadata filters and result-count limits still apply. `1` returns the most relevant. |
| `keywordSearchThreshold` | Threshold spec applied to keyword search. |
| `semanticSearchThreshold` | Threshold spec applied to semantic-similarity (embeddings) search. |

## Notes

- Supported data: the document-level relevance filter can be applied to data stores with website data with advanced website indexing, custom unstructured data, and custom structured data. It doesn't work for data stores with basic website indexing, media data, or healthcare data, and can't be used with blended search apps (apps connected to multiple data stores).
- This relevance filtering is different from and less precise than the document-relevance score that can be returned for search results.
- If you use both a filter expression and the document-level relevance filter, the filter expression is applied first, then the relevance filter.
- Metadata filter expressions are described at https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata and https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-website-search.
- In Agent Search APIs, "app" and "engine" are interchangeable. Searching a data store directly uses `dataStores.servingConfigs.search`.
- Test multiple queries with different thresholds to find the best settings for your data. The source also shows an example response with elided fields; it is omitted here.
- Agent Search was formerly named Vertex AI Search.
- Deprecated: "Agent Search for healthcare is deprecated and won't be available after May 15, 2027." (https://docs.cloud.google.com/generative-ai-app-builder/docs/prepare-data, retrieved 2026-11-21).
- Corrected from the official docs: the source's `v1` `search` request body includes `"servingConfig": "projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID/servingConfigs/default_search",`; the `discoveryengine.v1` Discovery document defines no `servingConfig` property in `GoogleCloudDiscoveryengineV1SearchRequest` (the `v1beta` and `v1alpha` `SearchRequest` schemas do) and the method path `v1/{+servingConfig}:search` carries the value, so the field is removed.
- Corrected from the official docs: the source writes the query placeholder inside the single-quoted `curl -d '{...}'` body (`"query": "QUERY"`). Replacing it with a query that contains an apostrophe ends the shell quoting, and a query with `"`, `\` or a line break makes the JSON invalid, so the body is built with `jq -Rn` from the values, which the `printf` builtin writes to its standard input (not its arguments), and sent with `--data @-` (`man jq` 1.7.1: `--raw-input / -R` "each line of text is passed to the filter as a string"; `inputs` "Outputs all remaining inputs, one by one.").
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth application-default print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Adapted from the official docs: the commands that read values print each field name as a prompt on standard error (`printf '%s: ' NAME >&2`, `(hidden)` for a secret read with `-s`) before each `read`; the source commands take no input.
- Adapted from the official docs: the source defines `PROJECT_ID` as "the ID of your Google Cloud project"; here the definition names the project of the app in the request URL.
- Corrected from the official docs: the source's request template sends `"relevanceThreshold": "RELEVANCE_THRESHOLD"`; left as it is, that is not one of the enum values (`LOWEST`, `LOW`, `MEDIUM`, `HIGH` in the `discoveryengine` `v1` Discovery document), so the command sends the source's example value `"LOW"`.
- Adapted from the official docs: the source says "Setting the threshold to zero returns all the documents while setting the threshold to one returns the documents that have the most relevance."; the table says that `0` disables filtering by the semantic threshold, while other filters and the number of returned results still limit the response.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1 (revision 20261106; retrieved 2026-11-14)
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-by-relevance (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/docs/quotas/set-quota-project (retrieved 2026-11-22; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: `SEMANTIC_RELEVANCE_THRESHOLD` is read at a prompt, checked to be a decimal from 0 to 1 and passed to `jq` with `--argjson`, so the value is not written into the `jq` program; the `discoveryengine.v1` Discovery document says for `semanticRelevanceThreshold` "The value must be in [0.0, 1.0]."
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.

## Related

- [ranking-overview.md](./ranking-overview.md)
- [custom-ranking.md](./custom-ranking.md)
- [configure-serving-controls.md](./configure-serving-controls.md)
