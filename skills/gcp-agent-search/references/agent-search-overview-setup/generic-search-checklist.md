---
source: https://docs.cloud.google.com/generative-ai-app-builder/docs/generic-search-checklist
---

# Custom search checklist

Checklist of the steps to create a custom search app in Agent Search (formerly Vertex AI Search) over structured or unstructured data. For website search apps use the website search checklist; for a first sample app use "Get started with custom search".

## Signature / Usage

### Create the app (REST)

Snippet taken from https://docs.cloud.google.com/generative-ai-app-builder/docs/create-engine-es (the twin for this page has no code block):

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

### Steps

1. Set up a Google Cloud project: review "Before you begin" (project, Agent Search turned on, access control).
2. Prepare your data: review supported data and the app / data store relationship ("About apps and data stores"), prepare data per "Prepare data for ingestion", and set up data source access control if you must limit what users can view.
3. Import your data: create a data store (console or API with a Cloud Storage bucket location) or set up a third-party connector as a synced data source ("Create a search data store"). With the API and Cloud Storage, creating the data store does not import anything: after the `dataStores.create` operation is done, call `documents.import` (reference: https://docs.cloud.google.com/generative-ai-app-builder/docs/reference/rest/v1/projects.locations.collections.dataStores.branches.documents/import; example: "One-time import: import documents (REST)" in `references/gemini-enterprise-connectors-data-stores/connect-cloud-storage.md`), poll the operation it returns until `"done": true` ([long-running-operations.md](./long-running-operations.md)), and check `metadata.failureCount` and `response.errorSamples` before you preview results.
4. Create your app: create a search app and connect it to the data store. With the API, first wait until the `dataStores.create` long-running operation shows `"done": true` without `error` (long-running operations page of this skill).
5. Set up billing: choose General (pay-as-you-go) or Configurable pricing ("Set up configurable pricing for custom search").
6. Configure search settings: widget results, widget facets (Preview), field settings, autocomplete, serving controls, search tuning (Preview), custom embeddings (Preview).
7. Configure search results: filter custom search, get snippets, extractive answers or extractive segments.
8. Preview search results in the console **Preview** page or by REST ("Get search results").
9. Deploy: embed the search widget ("Add the search widget to a webpage") or integrate search API calls (client libraries).
10. Record and import user events (historical import, real-time recording) for personalized search and browse.
11. Maintain your app: refresh your data.

## Notes

- Data types for a data store:
  - Unstructured data: Documents (such as PDFs, HTML files, and TXT files) stored in Cloud Storage; optionally provide metadata in a JSON file or a BigQuery table
  - Structured data: Data provided with a specific schema, for example in a BigQuery table, as JSON files in Cloud Storage, or from third-party connectors such as Jira
- Pricing models:
  - General: A pay-as-you-go consumption-based model (the default for a project)
  - Configurable: A mixed-pricing model that unbundles capabilities into a subscription package with two subscriptions and optional add-ons; enable it at project level, then select configurable pricing for apps and data stores
- Search settings options:
  - Search widget results: Search widget deployment
  - Search widget facets (Preview): Search widget deployment
  - Field settings: API integration; structured data or unstructured data with metadata
  - Autocomplete: Suggestions based on document content, fields, search history or user events
  - Serving controls: Boosted, buried, filtered or redirected results, or queries associated with other queries
  - Search tuning (Preview): Tune the search model with your own training data
  - Custom embeddings (Preview): Data stores with structured data or unstructured data with metadata
- Agent Search for custom search supports two pricing models (General and Configurable); a project is pay-as-you-go by default.
- The source is a navigation checklist with links to the pages named in the steps; the REST snippet is borrowed from the create-a-search-app page.
- Corrected from the official docs: the source writes free-text placeholders inside the single-quoted `curl -d '{...}'` body (`"displayName": "APP_DISPLAY_NAME"`). Replacing them with text that contains an apostrophe ends the shell quoting, and text with `"` or `\` makes the JSON invalid, so the body is built with `jq -Rn` from the values, which the `printf` builtin writes to its standard input (not its arguments), and sent with `--data @-` (`man jq` 1.7.1: `--raw-input / -R` "each line of text is passed to the filter as a string"; `inputs` "Outputs all remaining inputs, one by one.").
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Adapted from the official docs: step 4 adds the wait for the data store's creation operation; `dataStores.create` returns `GoogleLongrunningOperation` in the `discoveryengine.v1` Discovery document.
- Adapted from the official docs: the commands that read values print each field name as a prompt on standard error (`printf '%s: ' NAME >&2`, `(hidden)` for a secret read with `-s`) before each `read`; the source commands take no input.
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/generic-search-checklist (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/generative-ai-app-builder/docs/create-engine-es (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the text before the example says which values replace `SEARCH_TIER` and `SEARCH_ADD_ON` and how to leave out the add-on; in the `discoveryengine.v1` Discovery document, `GoogleCloudDiscoveryengineV1EngineSearchEngineConfig.searchTier` takes `SEARCH_TIER_STANDARD` ("Standard tier.") or `SEARCH_TIER_ENTERPRISE` ("Enterprise tier."), and `searchAddOns` takes `SEARCH_ADD_ON_LLM` ("Large language model add-on."); `SEARCH_TIER_UNSPECIFIED` and `SEARCH_ADD_ON_UNSPECIFIED` are described as "Default value when the enum is unspecified. This is invalid to use."
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.
- Adapted from the official docs: step 3 adds the `documents.import` call and its checks for the API path. In the `discoveryengine.v1` Discovery document, `ImportDocumentsMetadata.failureCount` is "Count of entries that encountered errors while processing." and `ImportDocumentsResponse.errorSamples` is "A sample of errors encountered while processing the request."

## Related

- [website-search-checklist.md](./website-search-checklist.md)
- [try-enterprise-search.md](./try-enterprise-search.md)
- [create-engine-es.md](./create-engine-es.md)
- [before-you-begin.md](./before-you-begin.md)
