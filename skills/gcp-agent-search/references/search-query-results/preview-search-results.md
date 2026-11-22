---
source: https://docs.cloud.google.com/generative-ai-app-builder/docs/preview-search-results
---

# Preview and Get Search Results

How to preview search results in the Google Cloud console and get them from the Agent Search (Discovery Engine) API with `engines.servingConfigs.search` (OAuth) or `engines.servingConfigs.searchLite` (API key, public websites only). Covers exact-match quoting, `AND` / `OR` operators, page-size limits, document-relevance scores and the summarization model used by console versus API.

## Signature / Usage

### Console (structured or unstructured data)

To use the Google Cloud console to preview search results for an app with structured or unstructured data, follow these steps (the source):

1. Open the **Preview** page in the console.
2. Type a search query. If you enabled autocomplete, a list of autocomplete suggestions appears below the search bar as you type.
3. (Optional) If you connected multiple data stores to your app but want results only from a specific data store, select the data store to get results from.
4. Press **Enter** to submit the query. A list of search results appears below the search bar.

### Search an app (structured or unstructured data)

Not in the official docs: the REST examples on this page are for `global`; for an app in a regional location (`us` or `eu`), use that location's regional endpoint, as the Python sample below does for any location other than `global` (`ClientOptions(api_endpoint=f"{location}-discoveryengine.googleapis.com")`), and the same location in the `locations/` path. Before you run a command, replace `PROJECT_ID` and `APP_ID` in its URL with your project ID and search app ID; the prompts don't read them. When a call with user credentials needs a quota project, for example when the request fails asking for one, add the header `X-Goog-User-Project: PROJECT_ID`; the caller needs `serviceusage.services.use` (in `roles/serviceusage.serviceUsageConsumer`) on that project (references/agent-search-overview-setup/authentication.md).

Run the command by itself and type each value on its own line after its prompt appears, in this order: `QUERY`, `USER_PSEUDO_ID`, `ORDER_BY` and `FILTER` as raw text, then `BOOST_SPEC`, `FACET_SPEC`, `QUERY_EXPANSION_SPEC`, `SPELL_CORRECTION_SPEC`, `CONTENT_SEARCH_SPEC` and `DATA_STORE_SPEC`, each as a one-line JSON object. `QUERY` must not be empty; every other value is optional, and an empty line leaves its field out of the request. `jq` (required) encodes `QUERY`, `USER_PSEUDO_ID`, `ORDER_BY` and `FILTER` as JSON strings and parses each spec line; nothing is sent if `QUERY` is missing or empty, or if a spec line is not a JSON object. When you paste, paste the command alone: lines pasted together with it are read as values. In a script run as `bash script.sh`, `read` reads the standard input of the script, not the next lines of the script (they run as commands, and with no input nothing is sent), so pass the 10 values on standard input, one per line in the order above with an empty line for an empty value (each value must be a single line: a value with a line break would shift the values after it, so when standard input is not a terminal the command sends nothing if any input remains after the last value; the last line must end with a newline, because `read` fails on a last line without one), for example `( set +x; printf '%s\n' "${QUERY}" "${USER_PSEUDO_ID}" "${ORDER_BY}" "${FILTER}" "${BOOST_SPEC}" "${FACET_SPEC}" "${QUERY_EXPANSION_SPEC}" "${SPELL_CORRECTION_SPEC}" "${CONTENT_SEARCH_SPEC}" "${DATA_STORE_SPEC}" ) | bash script.sh`, or `bash script.sh <<'EOF'` followed by the 10 lines and a line `EOF`. For a Gemini Enterprise app with several connected data stores (blended search), leave `QUERY_EXPANSION_SPEC` empty, because `queryExpansionSpec` is not among the fields allowed in blended search requests (references/gemini-enterprise-overview-apps/apps-data-stores.md). `BOOST_SPEC` takes only the value of `boostSpec`, the object that contains `conditionBoostSpecs`, not an outer `{"boostSpec": ...}`; for example, from [boost-search-results.md](./boost-search-results.md): `{"conditionBoostSpecs":[{"condition":"star_rating>=3.0","boost":0.7}]}`.

To request chunks (`searchResultMode` `CHUNKS` in `CONTENT_SEARCH_SPEC`): this page's source, whose examples call the app's serving config (`engines/APP_ID/servingConfigs/default_search:search`), says "This field is in Public preview; to use it, change `v1` to `v1alpha` in the curl command." The `v1` Discovery document also defines the field with `CHUNKS` (see `contentSearchSpec.searchResultMode` in Notes), and the official parse and chunk page shows a `v1` request with `"searchResultMode": "CHUNKS"` to a data store's serving config (`dataStores/DATA_STORE_ID/servingConfigs/default_search:search`; data-stores-ingestion/parse-chunk-documents.md in this skill). Not in the official docs: whether `v1` accepts `CHUNKS` on the app endpoint is not confirmed, so for this request follow this page's source and change `v1` to `v1alpha` in the URL.

Adapted (not in the official docs): the source's `"pageSize": "PAGE_SIZE"` and `"offset": "OFFSET"` are left out, so the request uses the default page size and offset 0 (see Notes for the limits) instead of sending the unreplaced placeholders as strings. Removed the trailing comma after `dataStoreSpecs` (invalid JSON) and replaced the invalid `{"DATA_STORE_SPEC"}` element with `DATA_STORE_SPEC`, a placeholder for one DataStoreSpec object. The source's `facetSpec` field is written as `facetSpecs`, a list that holds the one `FACET_SPEC` object, because the `discoveryengine.v1` `SearchRequest` schema defines `facetSpecs` (array of `SearchRequestFacetSpec`) and no `facetSpec`. Also, the request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the values read by one `IFS= read -r` per placeholder and sent on standard input with `--data @-`, instead of putting `"QUERY"`, `"USER_PSEUDO_ID"`, `"ORDER_BY"`, `"FILTER"` and the spec objects inside the single-quoted `-d '{...}'` argument, so apostrophes, double quotes and backslashes in these values cannot break the shell quoting or the JSON. `printf` is a shell builtin, so these values reach `jq` on standard input, not in its arguments (the process list). Each spec line is parsed with `fromjson` and must be a JSON object (`error(...)` otherwise); empty optional values are removed with `with_entries(select(...))`. The body is built first (`BODY=$(... | jq ...) &&`), so a failed check ends the `&&` chain before `curl` runs. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body. When standard input is not a terminal, `{ [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; }` after the last `read` stops the command if more input follows the values (a further line, or text without a final newline), which happens when a piped value contains a line break. This check only counts lines: it can't detect a value that spans lines and shifts into the next prompt, so enter each value on a single line. When standard input is not a terminal, the command first copies it to a temporary file (`mktemp`, removed on exit by `trap ... EXIT`) and compares it with a copy without NUL bytes (`tr -d '\000'` and `cmp -s`); if they differ it stops without sending anything, because `read` drops NUL bytes and a value made only of NUL bytes would be read as an empty line; otherwise it reads the values from that file.

```bash
( set +x; set +a; unset TOKEN QUERY USER_PSEUDO_ID ORDER_BY FILTER BOOST_SPEC FACET_SPEC QUERY_EXPANSION_SPEC SPELL_CORRECTION_SPEC CONTENT_SEARCH_SPEC DATA_STORE_SPEC EXTRA_LINE BODY INPUT_FILE; { [ -t 0 ] || { INPUT_FILE=$(mktemp) && trap 'rm -f "${INPUT_FILE}"' EXIT && cat > "${INPUT_FILE}" && tr -d '\000' < "${INPUT_FILE}" | cmp -s - "${INPUT_FILE}" && exec < "${INPUT_FILE}"; }; } && printf '%s: ' QUERY >&2 && IFS= read -r QUERY && printf '%s: ' USER_PSEUDO_ID >&2 && IFS= read -r USER_PSEUDO_ID && printf '%s: ' ORDER_BY >&2 && IFS= read -r ORDER_BY && printf '%s: ' FILTER >&2 && IFS= read -r FILTER &&
printf '%s: ' BOOST_SPEC >&2 && IFS= read -r BOOST_SPEC && printf '%s: ' FACET_SPEC >&2 && IFS= read -r FACET_SPEC && printf '%s: ' QUERY_EXPANSION_SPEC >&2 && IFS= read -r QUERY_EXPANSION_SPEC &&
printf '%s: ' SPELL_CORRECTION_SPEC >&2 && IFS= read -r SPELL_CORRECTION_SPEC && printf '%s: ' CONTENT_SEARCH_SPEC >&2 && IFS= read -r CONTENT_SEARCH_SPEC && printf '%s: ' DATA_STORE_SPEC >&2 && IFS= read -r DATA_STORE_SPEC && { [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; } &&
[ -n "${QUERY}" ] &&
BODY=$(printf '%s\n' "${QUERY}" "${USER_PSEUDO_ID}" "${ORDER_BY}" "${FILTER}" \
  "${BOOST_SPEC}" "${FACET_SPEC}" "${QUERY_EXPANSION_SPEC}" \
  "${SPELL_CORRECTION_SPEC}" "${CONTENT_SEARCH_SPEC}" "${DATA_STORE_SPEC}" |
jq -Rn 'def spec($name; $text):
  if $text == "" then null
  else ($text | fromjson) as $v
    | if ($v | type) == "object" then $v else error("\($name) must be a JSON object") end
  end;
[inputs] as [$query, $user_pseudo_id, $order_by, $filter, $boost_spec, $facet_spec, $query_expansion_spec, $spell_correction_spec, $content_search_spec, $data_store_spec] |
{
"query": $query,
"userPseudoId": $user_pseudo_id,
"orderBy": $order_by,
"filter": $filter,
"boostSpec": spec("BOOST_SPEC"; $boost_spec),
"facetSpecs": [spec("FACET_SPEC"; $facet_spec)],
"queryExpansionSpec": spec("QUERY_EXPANSION_SPEC"; $query_expansion_spec),
"spellCorrectionSpec": spec("SPELL_CORRECTION_SPEC"; $spell_correction_spec),
"contentSearchSpec": spec("CONTENT_SEARCH_SPEC"; $content_search_spec),
"dataStoreSpecs": [spec("DATA_STORE_SPEC"; $data_store_spec)]
} | with_entries(select(.value != "" and .value != null and .value != [null]))') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "${TOKEN}" ] &&
printf '%s' "${BODY}" |
curl -q --fail-with-body -X POST -H @<(printf 'Authorization: Bearer %s\n' "${TOKEN}") \
-H "Content-Type: application/json" \
"https://discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID/servingConfigs/default_search:search" \
--data @- )
```

### Search with an API key (searchLite, public websites)

Run the command by itself in bash or zsh (it uses process substitution, `<(...)`) and type the API key (not echoed), then the query text and `USER_PSEUDO_ID` on one line each; nothing is sent if a value is empty. The command exits non-zero when nothing was sent, when curl fails, or when the server returns an HTTP status of 400 or greater (`--fail-with-body` needs curl 7.76.0 or later). `jq` (required) encodes `QUERY` and `USER_PSEUDO_ID` as JSON strings. Type the key only once `read -rs` waits for it; never put it in the same paste or a script. Type each value on one line; nothing is sent if any input remains after `USER_PSEUDO_ID` when standard input is not a terminal. Add an API restriction that allows only the Discovery Engine API (`discoveryengine.googleapis.com`); the API keys page says "API keys without API restrictions can be used with all APIs that accept keys generated by Google Cloud." The command sends no HTTP referrer, so use a key restricted to the external IP address of the machine that runs it; a key with a website restriction works only from an allowed site (see `references/agent-search-overview-setup/migrate-from-cse.md` in this skill).

Adapted (not in the official docs): removed the `servingConfig` body field, because the `discoveryengine.v1` request schema (`SearchRequest`) does not define it and the URL path already carries the serving config (`v1/{+servingConfig}:searchLite`). Also, the request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the text read by `IFS= read -r QUERY` and sent on standard input with `--data @-`, instead of putting `"QUERY"` and `"USER_PSEUDO_ID"` inside the single-quoted `-d '{...}'` argument, so apostrophes, double quotes and backslashes in the query cannot break the shell quoting or the JSON; every other field is unchanged. The API key is read with `IFS= read -rs API_KEY` (not echoed, not in the shell history; an empty key or query sends nothing, checked after both lines are read) and sent in the `X-Goog-Api-Key` request header instead of the `?key=API_KEY` query parameter. curl reads that header from a file (`-H @<(printf 'X-Goog-Api-Key: %s\n' "${API_KEY}")`): `printf` is a shell builtin and process substitution passes curl only a file name such as `/dev/fd/63`, so the key is in neither the request URL nor any process's arguments. `curl --fail-with-body` makes an HTTP status of 400 or greater a failure (exit code 22), and `rc=$?; unset API_KEY; [ "$rc" -eq 0 ]` clears the variable and then sets the exit status to 0, or to 1 if the request failed, without exiting an interactive shell. `printf` is a shell builtin, so these values reach `jq` on standard input, not in its arguments (the process list). The body is built in its own step (`BODY=$(... | jq ...) &&`) and piped to `curl` with the `printf` builtin, so a `jq` error stops the command before `curl` runs. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the API key, and `API_KEY` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body. When standard input is not a terminal, `{ [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; }` after the last `read` stops the command if more input follows the values (a further line, or text without a final newline), which happens when a piped value contains a line break. When standard input is not a terminal, the command first copies it to a temporary file (`mktemp`, removed on exit by `trap ... EXIT`) and compares it with a copy without NUL bytes (`tr -d '\000'` and `cmp -s`); if they differ it stops without sending anything, because `read` drops NUL bytes and a value made only of NUL bytes would be read as an empty line; otherwise it reads the values from that file.

```bash
( set +x; set +a; unset API_KEY QUERY USER_PSEUDO_ID EXTRA_LINE BODY INPUT_FILE; { [ -t 0 ] || { INPUT_FILE=$(mktemp) && trap 'rm -f "${INPUT_FILE}"' EXIT && cat > "${INPUT_FILE}" && tr -d '\000' < "${INPUT_FILE}" | cmp -s - "${INPUT_FILE}" && exec < "${INPUT_FILE}"; }; } && printf '%s (hidden): ' API_KEY >&2 && IFS= read -rs API_KEY && printf '\n' >&2 && printf '%s: ' QUERY >&2 && IFS= read -r QUERY && printf '%s: ' USER_PSEUDO_ID >&2 && IFS= read -r USER_PSEUDO_ID && { [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; } && [ -n "${API_KEY}" ] && [ -n "${QUERY}" ] && [ -n "${USER_PSEUDO_ID}" ] &&
BODY=$(printf '%s\n' "${QUERY}" "${USER_PSEUDO_ID}" |
jq -Rn '[inputs] as [$query, $user_pseudo_id] | {
"query": $query,
"userPseudoId": $user_pseudo_id
}') &&
printf '%s' "${BODY}" |
curl -q --fail-with-body -X POST -H "Content-Type: application/json" \
-H @<(printf 'X-Goog-Api-Key: %s\n' "${API_KEY}") \
"https://discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID/servingConfigs/default_search:searchLite" \
--data @-; rc=$?; unset API_KEY; [ "$rc" -eq 0 ] )
```

### Return document-relevance scores

Run the command by itself and type the query text on one line after the prompt appears; `jq` (required) encodes `QUERY` as a JSON string, and nothing is sent if the input ends first or the line is empty. When you paste, paste the command alone: a line pasted together with it is read as the query. In a script run as `bash script.sh`, `read` reads the standard input of the script, not the next line of the script (that line runs as a command, and with no input nothing is sent), so pass the query on standard input (it must be a single line: when standard input is not a terminal the command sends nothing if any input remains after it; the last line must end with a newline, because `read` fails on a last line without one), for example `( set +x; printf '%s\n' "${QUERY}" ) | bash script.sh`, or `bash script.sh <<'EOF'` followed by the query and a line `EOF`.

Adapted (not in the official docs): removed the `servingConfig` body field, because the `discoveryengine.v1` request schema (`SearchRequest`) does not define it and the URL path already carries the serving config (`v1/{+servingConfig}:search`). Also, the request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the text read by `IFS= read -r QUERY`, rejected with `[ -n ... ]` when empty, and sent on standard input with `--data @-`, instead of putting `"QUERY"` inside the single-quoted `-d '{...}'` argument, so apostrophes, double quotes and backslashes in the query cannot break the shell quoting or the JSON; every other field is unchanged. `printf` is a shell builtin, so these values reach `jq` on standard input, not in its arguments (the process list). The body is built in its own step (`BODY=$(... | jq ...) &&`) and piped to `curl` with the `printf` builtin, so a `jq` error stops the command before `curl` runs. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body. When standard input is not a terminal, `{ [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; }` after the last `read` stops the command if more input follows the values (a further line, or text without a final newline), which happens when a piped value contains a line break. When standard input is not a terminal, the command first copies it to a temporary file (`mktemp`, removed on exit by `trap ... EXIT`) and compares it with a copy without NUL bytes (`tr -d '\000'` and `cmp -s`); if they differ it stops without sending anything, because `read` drops NUL bytes and a value made only of NUL bytes would be read as an empty line; otherwise it reads the values from that file.

```bash
( set +x; set +a; unset TOKEN QUERY EXTRA_LINE BODY INPUT_FILE; { [ -t 0 ] || { INPUT_FILE=$(mktemp) && trap 'rm -f "${INPUT_FILE}"' EXIT && cat > "${INPUT_FILE}" && tr -d '\000' < "${INPUT_FILE}" | cmp -s - "${INPUT_FILE}" && exec < "${INPUT_FILE}"; }; } && printf '%s: ' QUERY >&2 && IFS= read -r QUERY && { [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; } && [ -n "${QUERY}" ] && BODY=$(printf '%s\n' "${QUERY}" |
jq -Rn '[inputs] as [$query] | {
     "query": $query,
     "relevanceScoreSpec": {
       "returnRelevanceScore": true
     }
}') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "${TOKEN}" ] &&
printf '%s' "${BODY}" |
curl -q --fail-with-body -X POST -H @<(printf 'Authorization: Bearer %s\n' "${TOKEN}") \
-H "Content-Type: application/json" \
"https://discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID/servingConfigs/default_search:search" \
--data @- )
```

### Python client library

Not in the official docs: `search_sample` returns the `SearchPager` from `client.search(request)` unconsumed, so the caller iterates the results from the first page and response fields such as `summary` stay readable on the pager; `pager.summary` follows the current page as you iterate, so read it before the loop. The sample's `summary_spec` needs generative responses turned on for an unstructured search app (references/answers-summaries/get-search-summaries.md); to get only search results, leave out the whole `content_search_spec`, not just `summary_spec`, because it also requests snippets and extractive answers, and extractive answers need Enterprise edition features, plus advanced website indexing for website search (references/answers-summaries/snippets.md: "extractive answers and extractive segments need Enterprise edition features" for an unstructured app, and for a website app "extractive answers need Enterprise edition features and advanced website indexing"). Summaries apply to unstructured and website data only, and a website search app needs Enterprise edition features, generative responses and advanced website indexing (references/answers-summaries/get-search-summaries.md: "It applies to unstructured and website data only." and "For a website search app, turn on Enterprise edition features, generative responses and advanced website indexing"), so leave out `content_search_spec` for an app that doesn't meet these conditions, such as a structured search app. For a Gemini Enterprise app with several connected data stores (blended search), leave out `query_expansion_spec` from the request, because `queryExpansionSpec` is not among the fields allowed in blended search requests (references/gemini-enterprise-overview-apps/apps-data-stores.md). The client authenticates with Application Default Credentials, not the gcloud CLI login, so set up ADC first (for example with `gcloud auth application-default login`; see references/agent-search-overview-setup/authentication.md). The source's comment says `content_search_spec` is "only supported for unstructured data", but `snippet_spec` and `summary_spec` are also available for website search under the conditions in references/answers-summaries/snippets.md and references/answers-summaries/get-search-summaries.md.

Adapted (not in the official docs): the serving config ID is `default_search` instead of the source's `default_config`, because the official serving configs page says "For search apps, the default serving config's ID is `default_search`." and the REST examples above use it; if your app uses another serving config, use its actual ID. The function returns the pager from `client.search(request)` without iterating it, and the source's `# Handle the response` print loop moves from the function body to the commented call of `search_sample` at the end, which iterates the returned pager with the four variables (the source only defines the function); uncomment it together with the variables. The comment above `content_search_spec` no longer says the options are only supported for unstructured data, because snippet and summary options are also available for website search (see the text above). `content_search_spec` also sets `extractive_content_spec` with `max_extractive_answer_count=1`, because the summary needs extractive answers (references/answers-summaries/get-search-summaries.md: "The summary is taken from the extractive answers in the response, so you must also request extractive answers."); the source's sample doesn't set it. The commented call reads `pager.summary` before it iterates the results. `summary_spec` leaves out the source's `model_prompt_spec` with `preamble="YOUR_CUSTOM_PROMPT"`, so that the unreplaced placeholder is not sent as the summary prompt; to use a custom prompt, add `model_prompt_spec=discoveryengine.SearchRequest.ContentSearchSpec.SummarySpec.ModelPromptSpec(preamble=...)` to `summary_spec`, with your prompt as `preamble`.

```python
from google.api_core.client_options import ClientOptions
from google.cloud import discoveryengine_v1 as discoveryengine

# TODO(developer): Uncomment these variables before running the sample.
# project_id = "YOUR_PROJECT_ID"
# location = "YOUR_LOCATION"          # Values: "global", "us", "eu"
# engine_id = "YOUR_APP_ID"
# search_query = "YOUR_SEARCH_QUERY"


def search_sample(
    project_id: str,
    location: str,
    engine_id: str,
    search_query: str,
) -> discoveryengine.services.search_service.pagers.SearchPager:
    #  For more information, refer to:
    # https://cloud.google.com/generative-ai-app-builder/docs/locations#specify_a_multi-region_for_your_data_store
    client_options = (
        ClientOptions(api_endpoint=f"{location}-discoveryengine.googleapis.com")
        if location != "global"
        else None
    )

    # Create a client
    client = discoveryengine.SearchServiceClient(client_options=client_options)

    # The full resource name of the search app serving config
    serving_config = f"projects/{project_id}/locations/{location}/collections/default_collection/engines/{engine_id}/servingConfigs/default_search"

    # Optional - configuration options for search; snippet and summary options are also available for website search under conditions (see the page text).
    # Refer to the `ContentSearchSpec` reference for all supported fields:
    # https://cloud.google.com/python/docs/reference/discoveryengine/latest/google.cloud.discoveryengine_v1.types.SearchRequest.ContentSearchSpec
    content_search_spec = discoveryengine.SearchRequest.ContentSearchSpec(
        # For information about snippets, refer to:
        # https://cloud.google.com/generative-ai-app-builder/docs/snippets
        snippet_spec=discoveryengine.SearchRequest.ContentSearchSpec.SnippetSpec(
            return_snippet=True
        ),
        # For information about search summaries, refer to:
        # https://cloud.google.com/generative-ai-app-builder/docs/get-search-summaries
        summary_spec=discoveryengine.SearchRequest.ContentSearchSpec.SummarySpec(
            summary_result_count=5,
            include_citations=True,
            ignore_adversarial_query=True,
            ignore_non_summary_seeking_query=True,
            model_spec=discoveryengine.SearchRequest.ContentSearchSpec.SummarySpec.ModelSpec(
                version="stable",
            ),
        ),
        extractive_content_spec=discoveryengine.SearchRequest.ContentSearchSpec.ExtractiveContentSpec(
            max_extractive_answer_count=1
        ),
    )

    # Refer to the `SearchRequest` reference for all supported fields:
    # https://cloud.google.com/python/docs/reference/discoveryengine/latest/google.cloud.discoveryengine_v1.types.SearchRequest
    request = discoveryengine.SearchRequest(
        serving_config=serving_config,
        query=search_query,
        page_size=10,
        content_search_spec=content_search_spec,
        query_expansion_spec=discoveryengine.SearchRequest.QueryExpansionSpec(
            condition=discoveryengine.SearchRequest.QueryExpansionSpec.Condition.AUTO,
        ),
        spell_correction_spec=discoveryengine.SearchRequest.SpellCorrectionSpec(
            mode=discoveryengine.SearchRequest.SpellCorrectionSpec.Mode.AUTO
        ),
        # Optional: Use fine-tuned model for this request
        # custom_fine_tuning_spec=discoveryengine.CustomFineTuningSpec(
        #     enable_search_adaptor=True
        # ),
    )

    page_result = client.search(request)

    return page_result


# After uncommenting the variables above, run the search:
# pager = search_sample(project_id, location, engine_id, search_query)
# print(pager.summary.summary_text)
# Handle the response
# for response in pager:
#     print(response)
```

## Options / Props

### Search query scenarios

| Scenario | Description | Example |
|---|---|---|
| Partial match search without any logical operators | When there are no double quotation marks around search terms and no logical operators between them, the search works as if there is an `AND` operator between the terms. The results might also contain other documents that Agent Search deems relevant to the query due to semantic search. | `"query": "Mary little lamb"` For this query, the most relevant documents in the response contain all of the terms `Mary`, `little`, and `lamb`. The response might also contain other documents that contain semantically relevant terms. |
| Exact match search without any logical operators | When there are double quotation marks around multiple individual search terms or phrases and no logical operators between them, the search works as if there is an `AND` operator between the phrases. When you add double quotation marks to at least one search term in the query, semantic search is turned off for the whole query. | `"query": "\"Mary\" \"little lamb\""` For this query, the search yields results that contain both the phrases `Mary` and `little lamb`. |
| Exact and partial match search | When you add double quotation marks to at least one search term in the query, semantic search is turned off for the whole query. If logical operators are specified, they're honoured as specified. If no logical operators are specified in the query, then the search works as if there is an `AND` operator between the phrases. | `"query": "Mary \"little lamb\""` For this query, the search works as if there is an `AND` operator between the phrases. Because the word `Mary` is unquoted, it isn't matched exactly. |

## Notes

- Page size (`pageSize`); page sizes above the maximum value are coerced to the maximum value:
  - Websites with basic indexing (Default: 10; Maximum: 25)
  - Websites with advanced indexing (Default: 25; Maximum: 50)
  - Other (Default: 50; Maximum: 100)
- Request parameters (from the source's website-data and structured-data parameter lists):
  - `offset`: Starting index of the results. Default 0.
  - `orderBy`: Attribute to sort on must have a numerical interpretation, for example `date`.
  - `params`: in `v1`, the keys `user_country_code` and `search_type` are defined for public website search only (`SearchRequest.params` in the `discoveryengine` `v1` Discovery document: "For public website search only, supported values are:").
  - The sources disagree on `params`: the guide says for `USER_COUNTRY_CODE` "This key-value pair is the only supported entry for the `params` map field. The default value is empty." and also lists `SEARCH_TYPE` ("The default value is 0 for document search. The other supported value is 1 for image search."), while `SearchRequest.params` in the `discoveryengine` `v1` Discovery document says "For public website search only, supported values are:" `user_country_code` and `search_type` (the guide's request writes `searchType`). So both keys are for public website search; check the key name and behavior before relying on them.
  - `contentSearchSpec.searchResultMode`: `DOCUMENTS` or `CHUNKS`, the enum values of this field in the `discoveryengine` `v1alpha` Discovery document (the `v1` and `v1beta` documents list the same values); the source writes "Accepted values are `documents` and `chunks`." To get chunks, the data store must have document chunking turned on. For `CHUNKS` through the app's serving config (`engines/APP_ID/servingConfigs/default_search:search`), this page's source says "This field is in Public preview; to use it, change `v1` to `v1alpha` in the curl command."; `DOCUMENTS` doesn't need it, and for a data store's serving config the official parse and chunk page sends `CHUNKS` with `v1` (references/data-stores-ingestion/parse-chunk-documents.md).
  - Source inconsistency: the source says "When chunking is turned on for a data store, the default value is `chunks`. Otherwise, the default is `documents`.", while `ContentSearchSpec.searchResultMode` in the `discoveryengine` `v1`, `v1beta` and `v1alpha` Discovery documents says "If unspecified, the search result mode defaults to `DOCUMENTS`."
  - `userPseudoId`: UTF-8 string, maximum 128 characters, pseudonymized visitor identifier (for example an HTTP cookie).
  - `queryExpansionSpec`: Default `DISABLED`.
  - `spellCorrectionSpec`: Default `AUTO`.
- Operators: `AND` and `OR` are supported when searching structured data and unstructured data with metadata; the `NOT` logical operator isn't supported in the `query` text (`filter` expressions do support `NOT`; see [filter-search-metadata.md](./filter-search-metadata.md)). A query in double quotation marks (`""`), for example `"little lamb"`, is an exact match.
- `userPseudoId`: must not be shared across users, must not include PII, and must map to the `userPseudoId` in user events for the same search or browse request.
- Preview may take hours after data ingestion to generate, depending on the amount of data.
- Document-relevance scores are bucketed into 11 values (0, 0.1, ... 1.0), are not returned for website search apps, might not always be returned (do not depend on them), and differ from the relevance level used to filter documents.
- Summaries can differ between the console and the API because the console may use a different LLM; method calls default to the stable model (see the summarization and answer model sections of the source).
- Console Preview is only configurable for the summarization model on advanced search and healthcare apps. Agent Search for healthcare is deprecated and won't be available after May 15, 2027 (https://docs.cloud.google.com/generative-ai-app-builder/docs/prepare-data, retrieved 2026-11-21).
- `searchLite` has the same features as `search` but works only on public websites (the source: "The `searchLite` method has the same features as the `search` method except that it can only be used to search public websites."), except that the search widget needs `search` (references/agent-search-overview-setup/migrate-from-cse.md compares them: "**Search widget available** | ✘ | ✔"); the source passes the API key as `?key=API_KEY` in the URL; the example above sends it in the `X-Goog-Api-Key` header instead. Treat the key as a secret and restrict it.
- API key header: the Agent Platform express mode page says "Passing your API key as a query parameter isn't required. Pass your API key in the `x-goog-api-key` HTTP header (for example, `-H "x-goog-api-key: API_KEY"`). If your client environment doesn't let you set HTTP headers, you can pass the `key` system query parameter instead (`?key=API_KEY`)." (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/express-mode/overview, retrieved 2026-11-21), and the Google Cloud system parameters page maps the `key` URL query parameter to the `X-Goog-Api-Key` HTTP header for Google APIs (its "URL Query Parameter" / "HTTP/gRPC Header" table lists `$key`, `key` with `X-Goog-Api-Key`, "Google API key."). The Agent Search pages themselves show only `?key=API_KEY`. The example passes the header to `curl` as `-H @<(printf 'X-Goog-Api-Key: %s\n' "${API_KEY}")`, so the key is not in the request URL, the shell history or any process's arguments: the curl 8.7.1 manual page (`man curl`, `-H, --header`) says "This option can take an argument in @filename style, which then adds a header for each line in the input file. Using @- makes curl read the header file from stdin. Added in 7.55.0.", `type printf` reports "printf is a shell builtin" in bash, and process substitution hands curl only a `/dev/fd/N` file name. It needs curl 7.55.0 or later and bash or zsh. The source's command reports success whatever the HTTP status, and a trailing `unset` would make the variable's removal the command's status; the example adds `--fail-with-body` (same manual page: "(HTTP) Return an error on server errors where the HTTP response code is 400 or greater)." ... "This option is mutually exclusive to -f, --fail. Added in 7.76.0.") and ends with a non-zero status after `unset` when the request failed, so it needs curl 7.76.0 or later.
- Naming: the source (Agent Search) was formerly Vertex AI Search; the API stays Discovery Engine. In the API, "app" and "engine" are interchangeable. Searching a data store directly uses `dataStores.servingConfigs.search`; Google recommends `engines.servingConfigs.search`.
- Discovery document check: `contentSearchSpec.searchResultMode` already exists in `discoveryengine.v1` with enum values `DOCUMENTS` and `CHUNKS`; the source text uses lowercase values and the `v1alpha` instruction. Not in the official docs: the `v1` Discovery document lists the field with these enum values, but that does not confirm that the Preview behavior works with `v1`.
- Corrected from the official docs: the source's Python sample builds the serving config with `servingConfigs/default_config`, while its REST examples use `default_search` and the official serving configs page says "For search apps, the default serving config's ID is `default_search`."; the Python sample here uses `default_search`.
- Corrected from the official docs: the source's structured-data `search` body sends `"pageSize": "PAGE_SIZE"` and `"offset": "OFFSET"`; left as they are, these placeholders would be sent as strings, so the example leaves both fields out (defaults: the page size under "Page size" in Notes, and `offset` "Default 0.").
- Adapted from the official docs: the source's Python sample sets `model_prompt_spec=discoveryengine.SearchRequest.ContentSearchSpec.SummarySpec.ModelPromptSpec(preamble="YOUR_CUSTOM_PROMPT")` in `summary_spec`; the sample here leaves it out and the Adapted line shows how to add it for a custom prompt.
- Adapted from the official docs: the source's Python sample has no `extractive_content_spec`; the sample here adds `extractive_content_spec=discoveryengine.SearchRequest.ContentSearchSpec.ExtractiveContentSpec(max_extractive_answer_count=1)` (field names checked in `google-cloud-discoveryengine` 0.20.7, `google/cloud/discoveryengine_v1/types/search_service.py`), matching the `"extractiveContentSpec": { "maxExtractiveAnswerCount" : 1}` in the summary requests of references/answers-summaries/get-search-summaries.md.
- Adapted from the official docs: the source's Python sample comments `content_search_spec` with `# Optional - only supported for unstructured data: Configuration options for search.`; the comment here says that snippet and summary options are also available for website search under conditions.
- Adapted from the official docs: the Python sample defines `search_sample(project_id, location, engine_id, search_query)` but never calls it; a commented call with the four commented-out variables is added at its end. The source iterates `page_result` inside the function (`for response in page_result:` / `print(response)`) before `return page_result`; here the function returns the pager unconsumed, and the commented call prints `pager.summary.summary_text` and then runs that loop over the returned pager.
- Adapted from the official docs: when standard input is not a terminal, the commands that read values copy it to a temporary file and stop without sending anything if it contains a NUL byte (`read` drops NUL bytes, so a value made only of NUL bytes would otherwise pass as an empty line); input typed at a terminal is read as before.
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/serving-configs (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the structured-data curl in the source ends with `"dataStoreSpecs": [{"DATA_STORE_SPEC"}],` (trailing comma and invalid element); see the Adapted line above.
- The source also shows the Console steps for website data, a note that apps with third-party access control need additional console preview steps (https://docs.cloud.google.com/generative-ai-app-builder/docs/data-source-access-control#preview), and, for structured data, how attribute mappings and facets appear in the console Preview, website-data curl, the `searchLite` Python sample, and C#, Java, Node.js (identifiers replaced by documentation URLs in the twin, left out), PHP and Ruby samples.
- Corrected from the official docs: the source's `v1` `search` request body includes `"servingConfig": "projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID/servingConfigs/default_search",`; the `discoveryengine.v1` Discovery document defines no `servingConfig` property in `GoogleCloudDiscoveryengineV1SearchRequest` (the `v1beta` and `v1alpha` `SearchRequest` schemas do) and the method path `v1/{+servingConfig}:search` carries the value, so the field is removed.
- Corrected from the official docs: the source's `v1` `searchLite` request body includes `"servingConfig": "projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID/servingConfigs/default_search",`; the `discoveryengine.v1` Discovery document defines no `servingConfig` property in `GoogleCloudDiscoveryengineV1SearchRequest` (the `v1beta` and `v1alpha` `SearchRequest` schemas do) and the method path `v1/{+servingConfig}:searchLite` carries the value, so the field is removed.
- Corrected from the official docs: the source writes the query placeholder inside the single-quoted `curl -d '{...}'` body (`"query": "QUERY"`). Replacing it with a query that contains an apostrophe ends the shell quoting, and a query with `"`, `\` or a line break makes the JSON invalid, so the body is built with `jq -Rn` from the values, which the `printf` builtin writes to its standard input (not its arguments), and sent with `--data @-` (`man jq` 1.7.1: `--raw-input / -R` "each line of text is passed to the filter as a string"; `inputs` "Outputs all remaining inputs, one by one."). The source also sends the API key as `?key=API_KEY` in the URL; the key is sent in the `X-Goog-Api-Key` header instead, which Google APIs accept for the `key` system parameter (see the API key Notes line).
- Corrected from the official docs: the source's structured-data curl writes `"orderBy": "ORDER_BY",`, `"boostSpec": "BOOST_SPEC",`, `"facetSpec": "FACET_SPEC",`, `"queryExpansionSpec": "QUERY_EXPANSION_SPEC",`, `"spellCorrectionSpec": "SPELL_CORRECTION_SPEC",` and `"contentSearchSpec": "CONTENT_SEARCH_SPEC",` inside the single-quoted `-d '{...}'` argument, and describes `BOOST_SPEC`, `FACET_SPEC`, `QUERY_EXPANSION_SPEC`, `SPELL_CORRECTION_SPEC` and `CONTENT_SEARCH_SPEC` as "optional" specifications. A spec object (or an order expression) with an apostrophe ends the shell quoting, and the quoted `"BOOST_SPEC"` form would send a string where the API expects an object, so each value is read on its own line and the spec lines are parsed as JSON objects. The source's `facetSpec` is not a `SearchRequest` field in any Discovery document version (`v1`, `v1beta`, `v1alpha` all define `facetSpecs`, an array), so the example sends `facetSpecs`. The source also says "`FILTER`: optional. ... The default value is an empty string, which means no filter is applied."; the example leaves an empty `FILTER`, `ORDER_BY` or spec value out of the body.
- Corrected from the official docs: the source writes free-text placeholders inside the single-quoted `curl -d '{...}'` body (`"filter": "FILTER"`). Replacing them with text that contains an apostrophe ends the shell quoting, and text with `"` or `\` makes the JSON invalid, so the body is built with `jq -Rn` from the values, which the `printf` builtin writes to its standard input (not its arguments), and sent with `--data @-` (`man jq` 1.7.1: `--raw-input / -R` "each line of text is passed to the filter as a string"; `inputs` "Outputs all remaining inputs, one by one.").
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token or the API key, and `TOKEN` and `API_KEY` do not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values is not put in the environment of `curl` and the other commands.
- Adapted from the official docs: the commands that read values print each field name as a prompt on standard error (`printf '%s: ' NAME >&2`, `(hidden)` for a secret read with `-s`) before each `read`; the source commands take no input.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1 (revision 20261106; retrieved 2026-11-14)
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1alpha (revision 20261106; retrieved 2026-11-14)
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1beta (revision 20261106; retrieved 2026-11-14)
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/preview-search-results (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/apis/docs/system-parameters (retrieved 2026-11-22; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/docs/authentication/api-keys (retrieved 2026-11-22; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.

## Related

- [filter-search-metadata.md](./filter-search-metadata.md)
- [boost-search-results.md](./boost-search-results.md)
