---
source: https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking
---

# Ranking API

The ranking API takes a query and a list of records and reranks the records by how well each answers the query, returning a score between 0 and 1 per record. It is stateless (no indexing needed), so it suits reranking candidates from Vector Search and other search solutions, or choosing content to ground an LLM. Compared with embeddings, which look only at semantic similarity, it gives precise relevance scores.

## Signature / Usage

### Rank records (REST)

Call the `rankingConfigs.rank` method (`v1`, location `global`, ranking config `default_ranking_config`).

Run the command by itself and type each value on its own line after its prompt appears, in this order: `QUERY`, then `RECORD_ID_1`, `TITLE_1`, `CONTENT_1` and the same for records 2 and 3; `jq` (required) encodes each one as a JSON string, and nothing is sent if a value is missing, if `QUERY` or a `RECORD_ID_n` is empty, or if both the title and the content of a record are empty (the `discoveryengine.v1` `RankingRecord` schema says "At least one of title or content should be set otherwise an INVALID_ARGUMENT error is thrown."). When you paste, paste the command alone: lines pasted together with it are read as values. In a script run as `bash script.sh`, `read` reads the standard input of the script, not the next lines of the script (they run as commands, and with no input nothing is sent), so pass the 10 values on standard input, one per line in the order above with an empty line for an empty value (each value must be a single line: a value with a line break would shift the values after it, so when standard input is not a terminal the command sends nothing if any input remains after the 10th line; the 10th line must end with a newline, because `read` fails on a last line without one, so nothing is sent then either), for example `printf '%s\n' "$QUERY" "$RECORD_ID_1" "$TITLE_1" "$CONTENT_1" "$RECORD_ID_2" "$TITLE_2" "$CONTENT_2" "$RECORD_ID_3" "$TITLE_3" "$CONTENT_3" | bash script.sh`, or `bash script.sh <<'EOF'` followed by the 10 lines and a line `EOF`.

Adapted (not in the official docs): when standard input is not a terminal, `{ [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; }` stops the command if more input follows the 10 values (a further line, or text without a final newline), which happens when a piped value contains a line break. The request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the values read by one `IFS= read -r` per placeholder (`QUERY`, `TITLE_1` to `TITLE_3`, `CONTENT_1` to `CONTENT_3`), checked with `[ -n ... ]` (`QUERY` non-empty, and a non-empty title or content for each record), and sent on standard input with `--data @-`, instead of putting `"QUERY"`, `"RECORD_ID_n"`, `"TITLE_n"` and `"CONTENT_n"` inside the single-quoted `-d '{...}'` argument, so apostrophes, double quotes and backslashes in these values cannot break the shell quoting or the JSON; every other field is unchanged. `printf` is a shell builtin, so these values reach `jq` on standard input, not in its arguments (the process list). The body is built in its own step (`BODY=$(... | jq ...) &&`) and piped to `curl` with the `printf` builtin, so a `jq` error stops the command before `curl` runs. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body.

```bash
( set +x; set +a; unset TOKEN QUERY RECORD_ID_1 TITLE_1 CONTENT_1 RECORD_ID_2 TITLE_2 CONTENT_2 RECORD_ID_3 TITLE_3 CONTENT_3 EXTRA_LINE BODY; printf '%s: ' QUERY >&2 && IFS= read -r QUERY &&
printf '%s: ' RECORD_ID_1 >&2 && IFS= read -r RECORD_ID_1 && printf '%s: ' TITLE_1 >&2 && IFS= read -r TITLE_1 && printf '%s: ' CONTENT_1 >&2 && IFS= read -r CONTENT_1 &&
printf '%s: ' RECORD_ID_2 >&2 && IFS= read -r RECORD_ID_2 && printf '%s: ' TITLE_2 >&2 && IFS= read -r TITLE_2 && printf '%s: ' CONTENT_2 >&2 && IFS= read -r CONTENT_2 &&
printf '%s: ' RECORD_ID_3 >&2 && IFS= read -r RECORD_ID_3 && printf '%s: ' TITLE_3 >&2 && IFS= read -r TITLE_3 && printf '%s: ' CONTENT_3 >&2 && IFS= read -r CONTENT_3 &&
{ [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; } &&
[ -n "$QUERY" ] && [ -n "$RECORD_ID_1" ] && [ -n "$RECORD_ID_2" ] && [ -n "$RECORD_ID_3" ] &&
[ -n "$TITLE_1$CONTENT_1" ] && [ -n "$TITLE_2$CONTENT_2" ] && [ -n "$TITLE_3$CONTENT_3" ] &&
BODY=$(printf '%s\n' "$QUERY" "$RECORD_ID_1" "$TITLE_1" "$CONTENT_1" \
  "$RECORD_ID_2" "$TITLE_2" "$CONTENT_2" \
  "$RECORD_ID_3" "$TITLE_3" "$CONTENT_3" |
jq -Rn '[inputs] as [$query, $id_1, $title_1, $content_1, $id_2, $title_2, $content_2, $id_3, $title_3, $content_3] |
{
"model": "semantic-ranker-default@latest",
"query": $query,
"records": [
    {
        "id": $id_1,
        "title": $title_1,
        "content": $content_1
    },
    {
        "id": $id_2,
        "title": $title_2,
        "content": $content_2
    },
    {
        "id": $id_3,
        "title": $title_3,
        "content": $content_3
    }
]
}') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" |
curl -q --fail-with-body -X POST \
-H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
-H "X-Goog-User-Project: PROJECT_ID" \
"https://discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/rankingConfigs/default_ranking_config:rank" \
--data @- )
```

Example response (the source's own example with `what is Google gemini?`):

```json
{
    "records": [
        {
            "id": "2",
            "title": "Gemini",
            "content": "Gemini is a cutting edge large language model created by Google.",
            "score": 0.97
        },
        {
            "id": "3",
            "title": "Gemini Constellation",
            "content": "Gemini is a constellation that can be seen in the night sky.",
            "score": 0.18
        },
        {
            "id": "1",
            "title": "Gemini",
            "content": "The Gemini zodiac symbol often depicts two figures standing side-by-side.",
            "score": 0.05
        }
    ]
}
```

### Rank records (Python)

Adapted (not in the official docs): `project_id = "YOUR_PROJECT_ID"` is uncommented, because the sample passes `project_id` to `client.ranking_config_path(...)` and the source's own TODO says to uncomment these variables before running the sample.

```python
from google.cloud import discoveryengine_v1 as discoveryengine

# TODO(developer): Uncomment these variables before running the sample.
project_id = "YOUR_PROJECT_ID"

client = discoveryengine.RankServiceClient()

# The full resource name of the ranking config.
# Format: projects/{project_id}/locations/{location}/rankingConfigs/default_ranking_config
ranking_config = client.ranking_config_path(
    project=project_id,
    location="global",
    ranking_config="default_ranking_config",
)
request = discoveryengine.RankRequest(
    ranking_config=ranking_config,
    model="semantic-ranker-default@latest",
    top_n=10,
    query="What is Google Gemini?",
    records=[
        discoveryengine.RankingRecord(
            id="1",
            title="Gemini",
            content="The Gemini zodiac symbol often depicts two figures standing side-by-side.",
        ),
        discoveryengine.RankingRecord(
            id="2",
            title="Gemini",
            content="Gemini is a cutting edge large language model created by Google.",
        ),
        discoveryengine.RankingRecord(
            id="3",
            title="Gemini Constellation",
            content="Gemini is a constellation that can be seen in the night sky.",
        ),
    ],
)

response = client.rank(request=request)

# Handle the response
print(response)
```

## Options / Props

### Request fields

| Field | Required | Description |
|-------|----------|-------------|
| `query` | Yes | The query for which records are ranked. |
| `records` | Yes | Array of records (an `id`, a `title`, and `content`); include a title, content, or both. Up to 1000 records per request. |
| `topN` | No | Maximum number of records to return; by default all records are returned. All records are ranked regardless of the value. |
| `ignoreRecordDetailsInResponse` | No | `true` returns only the record ID (and score), not title or content. Default: the full record is returned. Reduces response payload size. |
| `model` | No | Model name. The sources disagree on the default: the official page says `semantic-ranker-default@latest` (points to the latest available model), the `v1` Discovery document says `semantic-ranker-512@latest` (see Notes); set `model` explicitly when you need a specific model. |

### Output

| Item | Description |
|------|-------------|
| `score` | Float between 0 and 1 indicating relevance of the record. |
| `id` | The unique ID of the record. |
| title / content | Returned unless `ignoreRecordDetailsInResponse` is `true`. |

### Supported models

| Model name | Latest default model (`semantic-ranker-default@latest`) | Latest fast model (`semantic-ranker-fast@latest`) | Input | Context window | Release date | Discontinuation date |
|---|---|---|---|---|---|---|
| `semantic-ranker-default-005` | Yes | No | Text (25 languages) | 1024 | September 1, 2026 | To be determined |
| `semantic-ranker-fast-005` | No | Yes | Text (25 languages) | 1024 | September 1, 2026 | To be determined |
| `semantic-ranker-default-004` | No | No | Text (25 languages) | 1024 | April 9, 2025 | To be determined |
| `semantic-ranker-fast-004` | No | No | Text (25 languages) | 1024 | April 9, 2025 | To be determined |
| `semantic-ranker-default-003` | No | No | Text (25 languages) | 512 | September 10, 2024 | To be determined |
| `semantic-ranker-default-002` | No | No | Text (en only) | 512 | June 3, 2024 | To be determined |

## Notes

- The ranking API calls records "records" (an ID, a title and content in JSON); they are not documents indexed in an Agent Search data store.
- Token limit per record depends on the model version: models up to version `003` support 512 tokens, version `004` and later support 1024 tokens. If title plus content exceeds the limit, the extra content is chunked and processed in segments; in extreme cases a record considered too long is truncated and the excess is ignored.
- Typical chunked-document flow: split documents with Document AI Layout Parser API, create embeddings per chunk, load them into Vector Search or another search solution, query the index, then rerank the relevant chunks with the ranking API.
- Version note: the `discoveryengine` v1 Discovery document describes the `model` field as defaulting to `semantic-ranker-512@latest` when unspecified, whereas the page above states `semantic-ranker-default@latest`; the page's wording is kept.
- The source also shows a Colab notebook link ("Ranking API Beir evaluation"), omitted here, and a separate `curl` example with real-looking values.
- Next step in the source: use the ranking method with other RAG APIs to generate grounded answers from unstructured data (https://docs.cloud.google.com/generative-ai-app-builder/docs/builder-apis#builder-apis-workflow).
- Agent Search was formerly named Vertex AI Search; the source says "Vector Search" without a version (Vertex AI Vector Search 2.0 is now called Agent Retrieval).
- Corrected from the official docs: the Python sample has `# project_id = "YOUR_PROJECT_ID"` commented out under `# TODO(developer): Uncomment these variables before running the sample.` but uses `project_id` (a `NameError` as written); the line is uncommented above and the TODO comment is kept.
- Corrected from the official docs: the source writes the query placeholder inside the single-quoted `curl -d '{...}'` body (`"query": "QUERY"`, and the records' `"title": "TITLE_1"`, `"content": "CONTENT_1"` and the same for records 2 and 3). Replacing them with text that contains an apostrophe ends the shell quoting, and a query with `"`, `\` or a line break makes the JSON invalid, so the body is built with `jq -Rn` from the values, which the `printf` builtin writes to its standard input (not its arguments), and sent with `--data @-` (`man jq` 1.7.1: `--raw-input / -R` "each line of text is passed to the filter as a string"; `inputs` "Outputs all remaining inputs, one by one.").
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Adapted from the official docs: the commands that read values print each field name as a prompt on standard error (`printf '%s: ' NAME >&2`, `(hidden)` for a secret read with `-s`) before each `read`; the source commands take no input.
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/ranking (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.

## Related

- [ranking-overview.md](./ranking-overview.md)
- [custom-ranking.md](./custom-ranking.md)
