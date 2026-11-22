---
source: https://docs.cloud.google.com/generative-ai-app-builder/docs/configure-advanced-autocomplete
---

# Configure Advanced Autocomplete

Advanced autocomplete in Agent Search (formerly Vertex AI Search) generates query suggestions from the first few characters, like basic autocomplete, and adds blended-search support, access control, language boost and recent queries. Requests go to `completionConfig.completeQuery` at the app (engine) level.

## Signature / Usage

### Send an autocomplete request

Not in the official docs: the source says "Advanced autocomplete only suggests search queries that are related to documents that the searcher has access to.", so for suggestions filtered by access control, call `completeQuery` with the end user's own authenticated credentials, not with a shared backend credential; use a shared backend credential only for the recent-queries case, where `userPseudoId` selects the history (see `userPseudoId` under Options / Props).

Run the command by itself and type the query text on one line after the prompt appears; `jq` (required) encodes `QUERY_STRING` as a JSON string, and nothing is sent if the input ends first or the line is empty. When you paste, paste the command alone: a line pasted together with it is read as the query. In a script run as `bash script.sh`, `read` reads the standard input of the script, not the next line of the script (that line runs as a command, and with no input nothing is sent), so pass the query on standard input (it must be a single line: when standard input is not a terminal the command sends nothing if any input remains after it; the last line must end with a newline, because `read` fails on a last line without one), for example `printf '%s\n' "$QUERY_STRING" | bash script.sh`, or `bash script.sh <<'EOF'` followed by the query and a line `EOF`.

Adapted (not in the official docs): the request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the text read by `IFS= read -r QUERY_STRING`, rejected with `[ -n ... ]` when empty, and sent on standard input with `--data @-`, instead of putting `"QUERY_STRING"` inside the single-quoted `-d '{...}'` argument, so apostrophes, double quotes and backslashes in the query cannot break the shell quoting or the JSON; every other field is unchanged. `printf` is a shell builtin, so these values reach `jq` on standard input, not in its arguments (the process list). The body is built in its own step (`BODY=$(... | jq ...) &&`) and piped to `curl` with the `printf` builtin, so a `jq` error stops the command before `curl` runs. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body. When standard input is not a terminal, `{ [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; }` after the last `read` stops the command if more input follows the values (a further line, or text without a final newline), which happens when a piped value contains a line break.

```bash
( set +x; set +a; unset TOKEN QUERY_STRING EXTRA_LINE BODY; printf '%s: ' QUERY_STRING >&2 && IFS= read -r QUERY_STRING && { [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; } && [ -n "$QUERY_STRING" ] && BODY=$(printf '%s\n' "$QUERY_STRING" |
jq -Rn '[inputs] as [$query_string] | {
      "query":$query_string
    }') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" |
curl -q --fail-with-body -X POST -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
"https://discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID/completionConfig:completeQuery" \
--data @- )
```

### Language boost

To send the query of the official example, type `Co` at the `QUERY_STRING` prompt; this command sends one `en` condition with your `BOOST_VALUE`, while the example command below sends the source's `es` / `fr` and `en` conditions.

Run the command by itself and type the query text, then `BOOST_VALUE` (a decimal from `-1` to `1`), each on its own line after its prompt appears; `jq` (required) encodes `QUERY_STRING` as a JSON string and sends `BOOST_VALUE` as a JSON number, and nothing is sent if the input ends first, the query is empty, or `BOOST_VALUE` is not such a number. When you paste, paste the command alone: lines pasted together with it are read as values. In a script run as `bash script.sh`, `read` reads the standard input of the script, not the next lines of the script (they run as commands, and with no input nothing is sent), so pass the 2 values on standard input, one per line in the order above (each value must be a single line: a value with a line break would shift the values after it, so when standard input is not a terminal the command sends nothing if any input remains after the last value; the last line must end with a newline, because `read` fails on a last line without one), for example `printf '%s\n' "$QUERY_STRING" "$BOOST_VALUE" | bash script.sh`, or `bash script.sh <<'EOF'` followed by the 2 lines and a line `EOF`.

Adapted (not in the official docs): the condition uses `ANY(\"en\")`, the language of the page's own example command, instead of the unreplaced `ANY(LANG_CODE)` placeholder; change `en` to the language codes to boost (see `LANG_CODE` under Options / Props). the request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the text read by `IFS= read -r QUERY_STRING`, rejected with `[ -n ... ]` when empty, and sent on standard input with `--data @-`, instead of putting `"QUERY_STRING"` inside the single-quoted `-d '{...}'` argument, so apostrophes, double quotes and backslashes in the query cannot break the shell quoting or the JSON; every other field except `boost` is unchanged. `printf` is a shell builtin, so these values reach `jq` on standard input, not in its arguments (the process list). The body is built in its own step (`BODY=$(... | jq ...) &&`) and piped to `curl` with the `printf` builtin, so a `jq` error stops the command before `curl` runs. `BOOST_VALUE` is read the same way, checked with `grep -Eq` against `^-?(0(\.[0-9]+)?|1(\.0+)?)$` (the Discovery document says the boost "should be in [-1, 1]") and passed with `jq --argjson`, so the value is never read as part of the jq program and a value out of range or not a number sends nothing. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body. When standard input is not a terminal, `{ [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; }` after the last `read` stops the command if more input follows the values (a further line, or text without a final newline), which happens when a piped value contains a line break.

```bash
( set +x; set +a; unset TOKEN QUERY_STRING BOOST_VALUE EXTRA_LINE BODY; printf '%s: ' QUERY_STRING >&2 && IFS= read -r QUERY_STRING && printf '%s: ' BOOST_VALUE >&2 && IFS= read -r BOOST_VALUE && { [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; } &&
[ -n "$QUERY_STRING" ] &&
printf '%s\n' "$BOOST_VALUE" | grep -Eq '^-?(0(\.[0-9]+)?|1(\.0+)?)$' &&
BODY=$(printf '%s\n' "$QUERY_STRING" |
jq -Rn --argjson boost_value "$BOOST_VALUE" '[inputs] as [$query_string] | {
      "query":$query_string,
      "boostSpec": {
         "conditionBoostSpecs": [{
           "condition": "(langCode: ANY(\"en\"))",
           "boost": $boost_value
         }]
      }
    }') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" |
curl -q --fail-with-body -X POST -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
"https://discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID/completionConfig:completeQuery" \
--data @- )

```

Example command:

Adapted (not in the official docs): the query is `Co`, the prefix that the source's description of this example names, instead of the source's `"query": "hol"`. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs.

```text
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
"https://discoveryengine.googleapis.com/v1/projects/my-project-123/locations/global/collections/default_collection/engines/my-app/completionConfig:completeQuery" \
-d '{
     "query": "Co",
     "boostSpec": {
        "conditionBoostSpecs": [{
          "condition": "(langCode: ANY(\"es\", \"fr\"))",
          "boost": 0.75 }, {
          "condition": "(langCode: ANY(\"en\"))",
          "boost": -1
        }]
      }
    }' )
 
```

### Recent queries

First record each search as a `search` user event with `userEvents.write`:

Run the command by itself and type the query text, then `USER_PSEUDO_ID`, on one line each; `jq` (required) encodes both as JSON strings, and nothing is sent if the input ends first or a line is empty. When you paste, paste the command alone: lines pasted together with it are read as values. In a script run as `bash script.sh`, `read` reads the standard input of the script, not the next lines of the script (they run as commands, and with no input nothing is sent), so pass the 2 values on standard input, one per line in the order above (each value must be a single line: a value with a line break would shift the values after it, so when standard input is not a terminal the command sends nothing if any input remains after the last value; the last line must end with a newline, because `read` fails on a last line without one), for example `printf '%s\n' "$SEARCH_QUERY" "$USER_PSEUDO_ID" | bash script.sh`, or `bash script.sh <<'EOF'` followed by the 2 lines and a line `EOF`.

Adapted (not in the official docs): the `LOCATION` placeholder of the source's `userEvents:write` example is fixed to `global` (in the URL and the `engine` name), because the `completeQuery` request below that reads the recent queries uses `global` and the `discoveryengine.googleapis.com` host; for an app in another location, change both requests together. The request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the text read by `IFS= read -r SEARCH_QUERY`, rejected with `[ -n ... ]` when empty, and sent on standard input with `--data @-`, instead of putting `"SEARCH_QUERY"` and `"USER_PSEUDO_ID"` inside the single-quoted `-d '{...}'` argument, so apostrophes, double quotes and backslashes in the query cannot break the shell quoting or the JSON; every other field is unchanged. `printf` is a shell builtin, so these values reach `jq` on standard input, not in its arguments (the process list). The body is built in its own step (`BODY=$(... | jq ...) &&`) and piped to `curl` with the `printf` builtin, so a `jq` error stops the command before `curl` runs. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body. When standard input is not a terminal, `{ [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; }` after the last `read` stops the command if more input follows the values (a further line, or text without a final newline), which happens when a piped value contains a line break.

```bash
( set +x; set +a; unset TOKEN SEARCH_QUERY USER_PSEUDO_ID EXTRA_LINE BODY; printf '%s: ' SEARCH_QUERY >&2 && IFS= read -r SEARCH_QUERY && printf '%s: ' USER_PSEUDO_ID >&2 && IFS= read -r USER_PSEUDO_ID && { [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; } && [ -n "$SEARCH_QUERY" ] && [ -n "$USER_PSEUDO_ID" ] && BODY=$(printf '%s\n' "$SEARCH_QUERY" "$USER_PSEUDO_ID" |
jq -Rn '[inputs] as [$search_query, $user_pseudo_id] | {
        "eventType": "search",
        "userPseudoId": $user_pseudo_id,
        "engine": "projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID",
        "searchInfo": {
          "searchQuery": $search_query
        }
      }') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" |
curl -q --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  "https://discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/userEvents:write" \
  --data @- )
```

Then request suggestions with `suggestionTypes` set to `RECENT_SEARCH`. To get back the queries recorded above, type a prefix of one of those queries and the same `USER_PSEUDO_ID` as in the recording step, with the same `PROJECT_ID` and `APP_ID`.

Run the command by itself and type the query text, then `USER_PSEUDO_ID`, on one line each; `jq` (required) encodes both as JSON strings, and nothing is sent if the input ends first or a line is empty. When you paste, paste the command alone: lines pasted together with it are read as values. In a script run as `bash script.sh`, `read` reads the standard input of the script, not the next lines of the script (they run as commands, and with no input nothing is sent), so pass the 2 values on standard input, one per line in the order above (each value must be a single line: a value with a line break would shift the values after it, so when standard input is not a terminal the command sends nothing if any input remains after the last value; the last line must end with a newline, because `read` fails on a last line without one), for example `printf '%s\n' "$QUERY_STRING" "$USER_PSEUDO_ID" | bash script.sh`, or `bash script.sh <<'EOF'` followed by the 2 lines and a line `EOF`.

Adapted (not in the official docs): the request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the text read by `IFS= read -r QUERY_STRING`, rejected with `[ -n ... ]` when empty, and sent on standard input with `--data @-`, instead of putting `"QUERY_STRING"` and `"USER_PSEUDO_ID"` inside the single-quoted `-d '{...}'` argument, so apostrophes, double quotes and backslashes in the query cannot break the shell quoting or the JSON; every other field is unchanged. `printf` is a shell builtin, so these values reach `jq` on standard input, not in its arguments (the process list). The body is built in its own step (`BODY=$(... | jq ...) &&`) and piped to `curl` with the `printf` builtin, so a `jq` error stops the command before `curl` runs. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body. When standard input is not a terminal, `{ [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; }` after the last `read` stops the command if more input follows the values (a further line, or text without a final newline), which happens when a piped value contains a line break.

```bash
( set +x; set +a; unset TOKEN QUERY_STRING USER_PSEUDO_ID EXTRA_LINE BODY; 
printf '%s: ' QUERY_STRING >&2 && IFS= read -r QUERY_STRING && printf '%s: ' USER_PSEUDO_ID >&2 && IFS= read -r USER_PSEUDO_ID && { [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; } && [ -n "$QUERY_STRING" ] && [ -n "$USER_PSEUDO_ID" ] && BODY=$(printf '%s\n' "$QUERY_STRING" "$USER_PSEUDO_ID" |
jq -Rn '[inputs] as [$query_string, $user_pseudo_id] | {
      "query":$query_string,
      "suggestionTypes": ["RECENT_SEARCH"],
      "userPseudoId": $user_pseudo_id
    }') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" |
curl -q --fail-with-body -X POST -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
"https://discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID/completionConfig:completeQuery" \
--data @- )

```

Example result, verbatim from the source's "Example command and result", for its own request (`"query": "hol"`, `"userPseudoId": "test_user"`, project `my-project-123`, app `my-app`):

```json
{
  "recentSearchSuggestions": [
    {
      "suggestion": "holiday readiness",
      "recentSearchTime": "2025-05-19T18:27:07.261698Z"
    },
    {
      "suggestion": "holiday freeze",
      "recentSearchTime": "2025-05-19T18:25:45.744021Z"
    },
    {
      "suggestion": "holiday",
      "recentSearchTime": "2025-05-19T18:20:08.916884Z"
    }
  ]
}
```

## Options / Props

### Request fields

| Field / placeholder | Description |
|---|---|
| `PROJECT_ID` | ID of the project that hosts the app (`APP_ID`): in the `completeQuery` URLs, and in the `userEvents:write` URL and its `engine` name. |
| `APP_ID` | ID of the Agent Search app (the **ID** column on the Apps page). |
| `QUERY_STRING` | The typeahead input used to fetch suggestions. |
| `LANG_CODE` | Two-letter code for one or more languages (BCP 47, for example `en`, `fr`, `hi`, `zh`), in escaped quotes, for example `\"fr\", \"es\"`. These values are shown in the form of a JSON request body; in the language boost command above, the condition is written the same way inside the `jq` program, for example `"condition": "(langCode: ANY(\"en\", \"ja\"))",`. |
| `BOOST_VALUE` | Floating point number between -1 and 1. Negative demotes ("buries") suggestions in that language; positive promotes them. |
| `suggestionTypes` | `["RECENT_SEARCH"]` to return recent queries. |
| `userPseudoId` | Pseudonymized user identifier; must match the `userPseudoId` of the recorded `search` events. Required for recent search. Not in the official docs: when a backend makes these calls with the app's shared credentials, the server must derive `userPseudoId` from the signed-in user or a server-managed session and use that same ID for both recording the events and looking up the history, not pass on an ID that the client sends. |

## Notes

- Key features versus basic autocomplete:
  - Blended search: Works with blended search apps (custom search apps connected to more than one data store).
  - Access control: Respects ACLs: only suggests queries related to documents the searcher can access.
  - Language boost: Boost or bury suggestions by language code.
  - Recent queries: Returns the user's recent queries that prefix-match the typed letters, most recent first.
- Before you begin: review autocomplete settings for the app; for smaller data stores set **Enable autocomplete** to **Now** (small data stores may lack data for accurate suggestions); if data stores contain PII, or you use the search history or user events query suggestions model, review "Protect against PII leaks" in the Configure autocomplete page and set up data loss prevention (DLP) safeguards.
- Agent Search does not automatically populate the recent search index when searches run through `SearchService.Search`. You must record `search` user events with `userEvents.write` (`eventType` `"search"`, `userPseudoId`, `engine`, `searchInfo.searchQuery`). If none are written, `completeQuery` with `"suggestionTypes": ["RECENT_SEARCH"]` returns an empty list (`{}`).
- If `suggestionTypes` is `RECENT_SEARCH`, any `boostSpec`, `queryModel` or `includeTailSuggestions` parameters in the request are ignored.
- Do not set `userPseudoId` to the same identifier for multiple users (query histories would combine) and do not include PII in it; an HTTP cookie can be used.
- Denylists are at the data-store level even though advanced autocomplete is app-level: for a blended search app create a denylist for each connected data store (the source's "Use an autocomplete denylist": https://docs.cloud.google.com/generative-ai-app-builder/docs/configure-autocomplete#denylist). You can also import your own list of autocomplete suggestions instead of model-generated ones (https://docs.cloud.google.com/generative-ai-app-builder/docs/configure-autocomplete#imported-suggestions).
- Corrected from the official docs: the source says "In this example, the autocomplete suggestions for the query `Co` are boosted", while its language boost example command sends `"query": "hol"`; the language boost "Example command" here (the `text` fence) sends `"query": "Co"` to match the description, and with the language boost command that reads `QUERY_STRING` at a prompt, type `Co` to send the same query. The recent-queries example result keeps the source's request values (`hol`, `test_user`), which match that result.
- Adapted from the official docs: the source's recent-queries "Example command and result" sends fixed values (`my-project-123`, `my-app`, `"hol"`, `"test_user"`); the page leaves out that command, because the recent-queries command above it already sends the same request with `PROJECT_ID`, `APP_ID` and the values read at its prompts, and keeps the source's result verbatim with the request values it belongs to.
- Adapted from the official docs: the language boost and recent-query examples in the source use `global` in the `completeQuery` URL, while its `userEvents:write` example uses a `LOCATION` placeholder (for example `global` or `us`) with the `discoveryengine.googleapis.com` host; both requests here use `global`, so that the events are written where the `completeQuery` request reads them. The Agent Search Python samples (for example in the create-a-search-app page) use the regional endpoint `{location}-discoveryengine.googleapis.com` for any location other than `global`; the source doesn't say which host to use with `us` in this curl.
- Corrected from the official docs: the source writes the query placeholder inside the single-quoted `curl -d '{...}'` body (`"query": "QUERY_STRING"`; `"searchQuery": "SEARCH_QUERY"`). Replacing it with a query that contains an apostrophe ends the shell quoting, and a query with `"`, `\` or a line break makes the JSON invalid, so the body is built with `jq -Rn` from the values, which the `printf` builtin writes to its standard input (not its arguments), and sent with `--data @-` (`man jq` 1.7.1: `--raw-input / -R` "each line of text is passed to the filter as a string"; `inputs` "Outputs all remaining inputs, one by one.").
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Adapted from the official docs: the commands that read values print each field name as a prompt on standard error (`printf '%s: ' NAME >&2`, `(hidden)` for a secret read with `-s`) before each `read`; the source commands take no input.
- Adapted from the official docs: the source defines `PROJECT_ID` as "ID of your Google Cloud project"; here the definition names the project of the app in the request URLs.
- Corrected from the official docs: the source's language boost template sends `"condition": "(langCode: ANY(LANG_CODE))"` with the placeholder unreplaced; the command uses `ANY(\"en\")` from the source's example command.
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/configure-advanced-autocomplete (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: in the language boost example, `BOOST_VALUE` is read at a prompt, checked to be a decimal from -1 to 1 and passed to `jq` with `--argjson`, so the value is not written into the `jq` program; the `discoveryengine.v1` Discovery document says for the `completeQuery` condition boost "Strength of the boost, which should be in [-1, 1]."
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.

## Related

- [record-user-events.md](./record-user-events.md)
- [user-events.md](./user-events.md)
