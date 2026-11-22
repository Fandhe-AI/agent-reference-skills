---
source: https://docs.cloud.google.com/generative-ai-app-builder/docs/custom-ranking
---

# Customize Search Results Ranking (Custom Ranking)

Custom ranking lets you provide a mathematical expression over model-computed signals (semantic relevance score, keyword similarity score) and document-based signals (a custom field such as distance or document age) to override the default ranking. Available for structured, unstructured and website data. Use it to see which signals contribute to ranking, tune signal weights, add business logic, and tune the formula with an open-source Python library.

## Signature / Usage

### Rank by formula in a search request

Call the `search` method with `rankingExpressionBackend` set to `RANK_BY_FORMULA` and your formula in `rankingExpression`.

Run the command by itself and type each value on its own line after its prompt appears, in this order: `QUERY`, `RANKING_EXPRESSION`; `jq` (required) encodes each one as a JSON string, and nothing is sent if a value is missing or empty. When you paste, paste the command alone: lines pasted together with it are read as values. In a script run as `bash script.sh`, `read` reads the standard input of the script, not the next lines of the script (they run as commands, and with no input nothing is sent), so pass the 2 values on standard input, one per line in the order above (each value must be a single line: a value with a line break would shift the values after it, so when standard input is not a terminal the command sends nothing if any input remains after the last value; the last line must end with a newline, because `read` fails on a last line without one), for example `printf '%s\n' "$QUERY" "$RANKING_EXPRESSION" | bash script.sh`, or `bash script.sh <<'EOF'` followed by the 2 lines and a line `EOF`.

Adapted (not in the official docs): removed the `servingConfig` body field, because the `discoveryengine.v1` request schema (`SearchRequest`) does not define it and the URL path already carries the serving config (`v1/{+servingConfig}:search`). Also, the request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the values read by one `IFS= read -r` per placeholder (`QUERY`, `RANKING_EXPRESSION`), checked to be non-empty with `[ -n ... ]` after both are read, and sent on standard input with `--data @-`, instead of putting `"QUERY"` and `"RANKING_EXPRESSION"` inside the single-quoted `-d '{...}'` argument, so apostrophes, double quotes and backslashes in these values cannot break the shell quoting or the JSON; every other field is unchanged. `printf` is a shell builtin, so these values reach `jq` on standard input, not in its arguments (the process list). The body is built in its own step (`BODY=$(... | jq ...) &&`) and piped to `curl` with the `printf` builtin, so a `jq` error stops the command before `curl` runs. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body. When standard input is not a terminal, `{ [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; }` after the last `read` stops the command if more input follows the values (a further line, or text without a final newline), which happens when a piped value contains a line break.

```bash
( set +x; set +a; unset TOKEN QUERY RANKING_EXPRESSION EXTRA_LINE BODY; printf '%s: ' QUERY >&2 && IFS= read -r QUERY && printf '%s: ' RANKING_EXPRESSION >&2 && IFS= read -r RANKING_EXPRESSION && { [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; } &&
[ -n "$QUERY" ] && [ -n "$RANKING_EXPRESSION" ] &&
BODY=$(printf '%s\n' "$QUERY" "$RANKING_EXPRESSION" |
jq -Rn '[inputs] as [$query, $ranking_expression] | {
"query": $query,
"rankingExpression": $ranking_expression,
"rankingExpressionBackend": "RANK_BY_FORMULA"
}') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
printf '%s' "$BODY" |
curl -q --fail-with-body -X POST -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
-H "Content-Type: application/json" \
"https://discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID/servingConfigs/default_search:search" \
--data @- )
```

### Geodistance source locations

The three official examples below use `geo_distance(...)` as-is, so a larger distance gives a larger score. The source's hotel example shows that the highest custom ranking score ranks first (Hotel D, 0.04890, custom ranking 1). To rank nearer results first, multiply the distance by a negative coefficient, as in the source's formula example `drr(keyword_similarity_score, 16) * 0.8 + drr(geo_distance(query_loc, c.office_location) * -1, 16, 0.00001) * 0.2`: "In this formula, the multiplication factor is a negative value so that a larger distance corresponds to smaller (more negative) expression value and, therefore, the reciprocal rank assigns a lower ranking score to greater distances."

Query location (parsed from the query by natural language understanding):

```json
{
 "query": "Hotels along M6",
 "ranking_expression": "geo_distance(query_loc, c.hotel_location)",
 "ranking_expression_backend": "RANK_BY_FORMULA"
}
```

Request location coordinates:

```json
{
  "query": "Hotels",
  "user_info": {
    "precise_location": {
      "point": {
        "latitude": 52.23034637633789,
        "longitude": 20.98339855121653
      }
    }
  },
  "ranking_expression": "geo_distance(request_loc, c.hotel_location)",
  "ranking_expression_backend": "RANK_BY_FORMULA"
}
```

Request location address:

```json
{
  "query": "Hotels",
  "user_info": {
    "precise_location": {
      "address": "1800 Amphibious Blvd. Mountain View, CA 94045"
    }
  },
  "ranking_expression": "geo_distance(request_loc, c.hotel_location)",
  "ranking_expression_backend": "RANK_BY_FORMULA"
}
```

## Options / Props

### Fields of the `search` request

| Field | Description |
|-------|-------------|
| `rankingExpressionBackend` | `RANK_BY_EMBEDDING` (default when unspecified): ranks by a predefined embedding-based or relevance-based expression. `RANK_BY_FORMULA`: overrides the default ranking with your formula in `rankingExpression`. |
| `rankingExpression` | For `RANK_BY_EMBEDDING`: `double * relevanceScore` or `double * dotProduct(embedding_field_path)`. For `RANK_BY_FORMULA`: an expression combining signals into a new score per result. |
| `customRankingParams.expressionsToPrecompute` | Expressions evaluated per result; values appear in `rankSignals.precomputedExpressionValues`. |
| `userInfo.preciseLocation` | Request location for `request_loc`: a `point` (`latitude`, `longitude`) or an `address`. |

### Standard signals

| Signal name | Description |
|---|---|
| `default_rank` | The default rank of the document as determined by the standard Agent Search ranking algorithm. |
| `semantic_similarity_score` | A score computed based on query and content embeddings to determine how similar is a search query to a document's content. This is computed using a proprietary Google algorithm. |
| `relevance_score` | A score produced by a deep-relevance model, which handles complex query-document interactions. The model determines the meaning and intention of a query in the context of the content. This is computed using a proprietary Google algorithm. |
| `keyword_similarity_score` | A score with a strong emphasis on keyword matching. This signal uses the Best Match 25 (BM25) ranking function. |
| `document_age` | The age of the document in hours. Supports floating point values. For example, a value of 0.5 means 30 minutes while 50 means 2 days and 2 hours. For `document_age` to be non-zero, fields in the schema must be mapped to the key properties `update_time` and `create_time`. These fields are used to calculate `document_age`. If `update_time` isn't available, custom ranking uses `create_time` as a fallback to determine `document_age`. For how to map key properties, see [Update your schema](https://docs.cloud.google.com/generative-ai-app-builder/docs/update-schemas#update-schema). |
| `pctr_rank` | A rank to denote predicted conversion rates, computed based on user event data. This signal uses predicted Click-through rate (pCTR) to gauge the relevance of a search result from a user's perspective. |
| `topicality_rank` | A rank to denote keyword similarity adjustment computed using a proprietary Google algorithm. |
| `boosting_factor` | A combination of all custom boosts you have applied to the document. |

### Formula syntax

| Component | Description |
|-----------|-------------|
| Numbers (`double`) | Positive or negative floating-point weights. |
| Signals | Names from the standard signals table (and `c.` custom signals). |
| Operators | `+` and `*`. |
| `log(expression)`, `exp(expression)` | Natural logarithm / natural exponent; each takes exactly one argument. Valid: `exp(c.document_age)`, `log(keyword_similarity_score * 0.2 + 1.0)`. `exp(c.document_age)` is the source's example and needs a retrievable numeric custom field named `document_age` in the schema (the `c.` prefix, see Notes); the standard signal names are the ones in the standard signals table (such as `document_age` and `keyword_similarity_score`). |
| `drr(expression, k, eps)` | Dense reciprocal rank: sorts documents by the expression descending, then computes `1 / (rank_i + k)` (`rank_i` starts from 0; `k` is a positive float). Values within `eps` are equal (`abs(x1-x2) <= eps`; default `eps=0`). Recommended over `rr`; handles ties better. |
| `rr(expression, k)` | Reciprocal rank: `1 / (rank_i + k)`. Supported, but Google recommends `drr`. |
| `is_nan(expression)` | Tests whether the expression is NaN (for example a missing signal). Return value unconfirmed: the sources disagree (see Notes); check it before relying on it. |
| `fill_nan(arg_expression, fill_with_expression)` | Returns `fill_with_expression` if `arg_expression` is NaN, otherwise `arg_expression`. |
| `geo_distance(source_location, destination_location)` | Distance in meters. Source: `query_loc` or `request_loc`; destination: a custom retrievable field such as `c.office_location`. Argument order is fixed. |

### Formula examples

| Description | Expression |
|-------------|------------|
| Hotel scenario in the source | `drr(semantic_similarity_score, 32) * 0.4 + drr(keyword_similarity_score, 32) * 0.3 + drr(c.distance_from_airport * -1, 32) * 0.8` |
| Elementary linear combination | `semantic_similarity_score * 0.7 + keyword_similarity_score * 0.3` |
| `drr` with NaN handling | `drr(fill_nan(semantic_similarity_score, 0), 40) * 0.5 + drr(topicality_rank * -1, 40) * 0.5` |
| `drr`, `exp` and NaN handling (the sources disagree on what `is_nan` returns, see the `is_nan` row; check the behavior before relying on this term) | `drr(fill_nan(semantic_similarity_score, 0), 40) * 0.2 + exp(keyword_similarity_score) * 0.3 + is_nan(keyword_similarity_score) * 0.1` |
| `drr` with `geo_distance()` and `eps` | `drr(keyword_similarity_score, 16) * 0.8 + drr(geo_distance(query_loc, c.office_location) * -1, 16, 0.00001) * 0.2` |

## Notes

- Custom signals: you can use signals from any numeric custom field in a document that is marked as retrievable, by adding the `c.` prefix to the field name (for example `c.date_approved` for a field `date_approved`). Signal names are a combination of alphabetical characters and underscores (`_`). Reserved names that can't be used as signal names: `log`, `exp`, `rr`, `drr`, `is_nan`, `fill_nan`, and `geo_distance`.
- Signals returned per result are listed in the `rankSignals` field of the search response (see https://docs.cloud.google.com/generative-ai-app-builder/docs/reference/rest/v1/SearchResult#RankSignals).
- In the geodistance formula the factor is negative so that larger distances give smaller values and therefore a lower ranking score.
- Adapted from the official docs: the paragraph before the geodistance source location examples ties those examples, which the source shows with the raw `geo_distance(...)` and leaves unchanged here, to the source's negative-factor formula example and to the hotel table's ranking order.
- In structured data stores, to obtain `keywordSimilarityScore` in the response, update the schema: map the text fields essential for keyword matching to the key properties `title` and `description`, and set their annotation to `Searchable`.
- `document_age` needs `update_time` / `create_time` key properties mapped in the schema (see https://docs.cloud.google.com/generative-ai-app-builder/docs/update-schemas#update-schema).
- Tuning: prepare queries with golden labels (for example document IDs), call `search` to collect `SearchResult.rankSignals`, train with the open-source Clearbox Python library (https://github.com/GoogleCloudPlatform/clearbox), then convert the trained formula into a ranking expression. The source also links a Colab notebook ("Custom ranking tuning").
- Version check against the `discoveryengine.v1` Discovery document: `rankingExpressionBackend` lists `BYOE` ("Deprecated: Use `RANK_BY_EMBEDDING` instead. ...") and `CLEARBOX` ("Deprecated: Use `RANK_BY_FORMULA` instead. ...") as deprecated next to `RANK_BY_EMBEDDING` and `RANK_BY_FORMULA`. Its `rankingExpression` description lists `rr(signal, double > 0)` but not `drr`, and describes `is_nan(signal)` as "returns 0 if signal is NaN, 1 otherwise", the opposite of the source page ("`is_nan(expression)`: When the expression evaluates to being NaN, such as when a signal is missing for a document, `1` is returned. Otherwise, `0` is returned."). The page's `drr` wording is kept as written; its `is_nan` row leaves the return value open; verify `is_nan` before relying on it.
- Left out: the source's geodistance example request sends `"query": "psychologist"` with `userInfo.preciseLocation.point` (`latitude` 40.0193498, `longitude` -105.2684099), `"rankingExpression": "drr(default_rank * -1, 16) + drr(geo_distance(request_loc, c.geolocation) * -1, 16, 0.00001) * 0.8"`, `"rankingExpressionBackend": "RANK_BY_FORMULA"` and `"customRankingParams": {"expressionsToPrecompute": ["geo_distance(request_loc, c.geolocation)"]}`. Its URL addresses `.../locations/global/collections/default_collection/engines/my-app/servingConfigs/default_search:search` while its body `servingConfig` reads `projects/my-project-123/locations/us/collections/default_collection/dataStores/my-data-store/servingConfigs/default_config` (and the partial response lists `us` data store documents). The source doesn't settle which resource is intended, so the request isn't reproduced. The `discoveryengine.v1` Discovery document has `customRankingParams.expressionsToPrecompute` in `SearchRequest`.
- The `rankingExpression` JSON key examples in the geodistance fragments use snake_case as the source writes them.
- The worked hotel example in the source shows custom ranking scores (Hotel D 0.04890, A 0.04879, B 0.04691, C 0.04525) against the embedding-only order (A, B, D, C); the hotel scenario expression is in the formula examples table.
- Agent Search was formerly named Vertex AI Search.
- Corrected from the official docs: the source's `v1` `search` request body includes `"servingConfig": "projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID/servingConfigs/default_search",`; the `discoveryengine.v1` Discovery document defines no `servingConfig` property in `GoogleCloudDiscoveryengineV1SearchRequest` (the `v1beta` and `v1alpha` `SearchRequest` schemas do) and the method path `v1/{+servingConfig}:search` carries the value, so the field is removed.
- Corrected from the official docs: the source writes the query and formula placeholders inside the single-quoted `curl -d '{...}'` body (`"query": "QUERY"`, `"rankingExpression": "RANKING_EXPRESSION"`). Replacing it with a query that contains an apostrophe ends the shell quoting, and a query with `"`, `\` or a line break makes the JSON invalid, so the body is built with `jq -Rn` from the values, which the `printf` builtin writes to its standard input (not its arguments), and sent with `--data @-` (`man jq` 1.7.1: `--raw-input / -R` "each line of text is passed to the filter as a string"; `inputs` "Outputs all remaining inputs, one by one.").
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Adapted from the official docs: the commands that read values print each field name as a prompt on standard error (`printf '%s: ' NAME >&2`, `(hidden)` for a secret read with `-s`) before each `read`; the source commands take no input.
- Corrected from the official docs: the source's `log` example is `log(keywordSimilarityScore * 0.2 + 1.0)`, which uses the response-side name `keywordSimilarityScore`; the formula uses the standard signal `keyword_similarity_score` of the standard signals table, so the row writes `log(keyword_similarity_score * 0.2 + 1.0)`. Not in the official docs: the source's `exp(c.document_age)` uses a custom field (`c.` prefix), not the standard signal `document_age`; the `is_nan` row and the formula example that uses it note the conflict with the Discovery document described above.
- Source: https://discoveryengine.googleapis.com/$discovery/rest?version=v1 (revision 20261106; retrieved 2026-11-14)
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/custom-ranking (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.

## Related

- [ranking-overview.md](./ranking-overview.md)
- [configure-serving-controls.md](./configure-serving-controls.md)
- [filter-by-relevance.md](./filter-by-relevance.md)
