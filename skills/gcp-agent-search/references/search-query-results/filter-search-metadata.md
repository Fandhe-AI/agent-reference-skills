---
source: https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata
---

# Filter Search for Structured or Unstructured Data

Use the `filter` field of a search request to restrict results of an Agent Search app with structured data, or unstructured data with metadata, to documents whose metadata matches a filter expression. The metadata field must be indexable.

## Signature / Usage

### Metadata example

Metadata for four PDF files, stored as a JSON Lines file in a Cloud Storage bucket along with the PDF files.

```text
{"id": "1", "structData": {"title": "Policy on accepting corrected claims", "category": ["persona_A"]}, "content": {"mimeType": "application/pdf", "uri": "gs://bucketname_87654321/data/document_1.pdf"}}
{"id": "2", "structData": {"title": "Claims documentation and reporting guidelines for commercial members", "category": ["persona_A", "persona_B"]}, "content": {"mimeType": "application/pdf", "uri": "gs://bucketname_87654321/data/document_2.pdf"}}
{"id": "3", "structData": {"title": "Claims guidelines for bundled services and supplies for commercial members", "category": ["persona_B", "persona_C"]}, "content": {"mimeType": "application/pdf", "uri": "gs://bucketname_87654321/data/document_3.pdf"}}
{"id": "4", "structData": {"title": "Advantage claims submission guidelines", "category": ["persona_A", "persona_C"]}, "content": {"mimeType": "application/pdf", "uri": "gs://bucketname_87654321/data/document_4.pdf"}}
```

### Filter expression syntax

The source summarizes the syntax in Extended Backus-Naur form. Not in the official docs: the grammar is an excerpt: it does not derive parenthesized conjunctions such as `(price<175 AND pet-friendly = "true") OR (...)` or comparisons of boolean fields such as `non-smoking = "true"`, which the examples under "Filter examples" use and which are also accepted, so don't validate filter input against the grammar alone. Those examples (the boolean comparisons `non-smoking = "true"` and `pet-friendly = "false"`, and the parenthesized compound condition `(price<175 AND pet-friendly = "true") OR (price<125 AND pet-friendly = "false")`) come from the official page, and the quoted grammar is not exhaustive. It also doesn't state how whitespace is handled: as in the source, it writes `" AND "` with spaces and `"OR"` without and has no whitespace rule, so it does not derive forms such as `GEO_DISTANCE(...) OR ...` either.

Adapted (not in the official docs): only the grouping of the source's grammar is changed, so that it parses: in `filter`, both operators take a following `expression` (`{ ( " AND " | "OR" ), expression }`), and in `expression` the alternatives after the negation prefix are one parenthesized group that opens after `[ "-" | "NOT " ],` and closes at the source's existing `)` before the last `;` (the first alternative no longer starts with `|`). Every terminal and rule name is the source's; see Notes for the original.

```text
  # A single expression or multiple expressions that are joined by "AND" or "OR".
  filter = expression, { ( " AND " | "OR" ), expression };
  # Expressions can be prefixed with "-" or "NOT" to express a negation.
  expression = [ "-" | "NOT " ], (
    # A parenthetical expression.
    "(", expression, ")"
    # A simple expression applying to a text field.
    # Function "ANY" returns true if the field exactly matches any of the literals.
    | text_field, ":", "ANY", "(", literal, { ",", literal }, ")"
    # A simple expression applying to any indexable field.
    # Preview: Function "EXISTS" returns true if the field is not NULL, empty, or containing the default value.
    | text_field, ":", "EXISTS"
    | numerical_field, ":", "EXISTS"
    # Function "CONTAINS" returns true if the field contains the tokens in any of the literals.
    # This is a partial match, not an exact match.
    | text_field, ":", "CONTAINS", "(", literal, ")"
    # Function "STARTS_WITH" returns true if the field begins with the same characters
    # as in any of the literals. The prefix matches up to 12 characters.
    | text_field, ":", "STARTS_WITH", "(", literal, ")"
    # A simple expression applying to a numerical field. Function "IN" returns true
    # if a field value is within the range. By default, lower_bound is inclusive and
    # upper_bound is exclusive.
    | numerical_field, ":", "IN", "(", lower_bound, ",", upper_bound, ")"
    # A simple expression that applies to a numerical field and compares with a double value.
    | numerical_field, comparison, double
    # An expression that applies to a geolocation field with text/street/postal address.
    |  geolocation_field, ":", "GEO_DISTANCE(", literal, ",", distance_in_meters, ")"
    # An expression that applies to a geolocation field with latitude and longitude.
    | geolocation_field, ":", "GEO_DISTANCE(", latitude_double, ",", longitude_double, ",", distance_in_meters, ")"
    # Datetime field
    | datetime_field, comparison, literal_iso_8601_datetime_format);
  # A lower_bound is either a double or "*", which represents negative infinity.
  # Explicitly specify inclusive bound with the character 'i' or exclusive bound
  # with the character 'e'.
  lower_bound = ( double, [ "e" | "i" ] ) | "*";
  # An upper_bound is either a double or "*", which represents infinity.
  # Explicitly specify inclusive bound with the character 'i' or exclusive bound
  # with the character 'e'.
  upper_bound = ( double, [ "e" | "i" ] ) | "*";
  # Supported comparison operators.
  comparison = "<=" | "<" | ">=" | ">" | "=";
  # A literal is any double quoted string. You must escape backslash (\) and
  # quote (") characters.
  literal = double quoted string;
  text_field = text field - for example, category;
  numerical_field = numerical field - for example, score;
  geolocation_field = field of geolocation data type - for example home_address, location;
  datetime_field = field of datetime data type - for example creation_date, expires_on;
  literal_iso_8601_datetime_format = either a double quoted string representing ISO 8601 datetime or a numerical field representing microseconds from unix epoch.
```

### Search with a filter

Not in the official docs: the REST examples below are for `global`; for an app in a regional location (`us` or `eu`), use that location's regional endpoint, as the Python sample in [preview-search-results.md](./preview-search-results.md) does for any location other than `global` (`ClientOptions(api_endpoint=f"{location}-discoveryengine.googleapis.com")`), and the same location in the `locations/` path. Before you run a command, replace `PROJECT_ID` and `APP_ID` in its URL with your project ID and search app ID; the prompts don't read them. When a call with user credentials needs a quota project, for example when the request fails asking for one, add the header `X-Goog-User-Project: PROJECT_ID`; the caller needs `serviceusage.services.use` (in `roles/serviceusage.serviceUsageConsumer`) on that project (references/agent-search-overview-setup/authentication.md).

Run the command by itself and type each value on its own line after its prompt appears, in this order: `QUERY`, `FILTER`; `jq` (required) encodes each one as a JSON string, and nothing is sent if a value is missing or `QUERY` is empty. An empty `FILTER` line is sent as `"filter": ""`; the Preview and Get Search Results page says "`FILTER`: optional. ... The default value is an empty string, which means no filter is applied." When you paste, paste the command alone: lines pasted together with it are read as values. In a script run as `bash script.sh`, `read` reads the standard input of the script, not the next lines of the script (they run as commands, and with no input nothing is sent), so pass the 2 values on standard input, one per line in the order above with an empty line for an empty value (each value must be a single line: a value with a line break would shift the values after it, so when standard input is not a terminal the command sends nothing if any input remains after the last value; the last line must end with a newline, because `read` fails on a last line without one), for example `( set +x; printf '%s\n' "${QUERY}" "${FILTER}" ) | bash script.sh`, or `bash script.sh <<'EOF'` followed by the 2 lines and a line `EOF`.

Adapted (not in the official docs): the request body is built with `printf '%s\n' ... | jq -Rn '[inputs] as [...] | {...}'` from the values read by one `IFS= read -r` per placeholder (`QUERY`, `FILTER`; an empty `QUERY` is rejected with `[ -n ... ]`) and sent on standard input with `--data @-`, instead of putting `"QUERY"`, `"FILTER"` inside the single-quoted `-d '{...}'` argument, so apostrophes, double quotes and backslashes in these values cannot break the shell quoting or the JSON; every other field is unchanged. `printf` is a shell builtin, so these values reach `jq` on standard input, not in its arguments (the process list). The body is built in its own step (`BODY=$(... | jq ...) &&`) and piped to `curl` with the `printf` builtin, so a `jq` error stops the command before `curl` runs. Also, the access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments. `--fail-with-body` makes an HTTP 4xx/5xx response exit non-zero. `set +a` turns off `set -a` (allexport) inherited from your shell, so values assigned in the subshell are not exported to `curl` and the other commands. `-q` comes first so that curl does not read `.curlrc`, whose `trace` option could write the request headers to a file. The whole command runs in a subshell that starts with `set +x`, so shell tracing (`set -x`) does not print the token, and `TOKEN` does not stay in your shell. `unset` at its start also drops an `export` of the variables it sets in your shell, so their new values are not put in the environment of `curl` and the other commands it runs. Each `read` is preceded by `printf '%s: ' NAME >&2` (`(hidden)` before a secret read with `-s`), so the field name is shown as a prompt on standard error and never reaches standard output or the request body. When standard input is not a terminal, `{ [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; }` after the last `read` stops the command if more input follows the values (a further line, or text without a final newline), which happens when a piped value contains a line break. This check only counts lines: it can't detect a value that spans lines and shifts into the next prompt, so enter each value on a single line. When standard input is not a terminal, the command first copies it to a temporary file (`mktemp`, removed on exit by `trap ... EXIT`) and compares it with a copy without NUL bytes (`tr -d '\000'` and `cmp -s`); if they differ it stops without sending anything, because `read` drops NUL bytes and a value made only of NUL bytes would be read as an empty line; otherwise it reads the values from that file.

```bash
( set +x; set +a; unset TOKEN QUERY FILTER EXTRA_LINE BODY INPUT_FILE; { [ -t 0 ] || { INPUT_FILE=$(mktemp) && trap 'rm -f "${INPUT_FILE}"' EXIT && cat > "${INPUT_FILE}" && tr -d '\000' < "${INPUT_FILE}" | cmp -s - "${INPUT_FILE}" && exec < "${INPUT_FILE}"; }; } && printf '%s: ' QUERY >&2 && IFS= read -r QUERY &&
printf '%s: ' FILTER >&2 && IFS= read -r FILTER && { [ -t 0 ] || { ! IFS= read -r EXTRA_LINE && [ -z "${EXTRA_LINE}" ]; }; } &&
[ -n "${QUERY}" ] &&
BODY=$(printf '%s\n' "${QUERY}" "${FILTER}" |
jq -Rn '[inputs] as [$query, $filter] | {
"query": $query,
"filter": $filter
}') &&
TOKEN=$(gcloud auth print-access-token) && [ -n "${TOKEN}" ] &&
printf '%s' "${BODY}" |
curl -q --fail-with-body -X POST -H @<(printf 'Authorization: Bearer %s\n' "${TOKEN}") \
-H "Content-Type: application/json" \
"https://discoveryengine.googleapis.com/v1/projects/PROJECT_ID/locations/global/collections/default_collection/engines/APP_ID/servingConfigs/default_search:search" \
--data @- )
```

Not in the official docs: `category` is the field name that the example uses; the source also mentions `structData.category` for structured data without settling which form each data type needs (see Notes), so check the actual field path in your data store's schema before you filter.

Query for "claims" restricted to `category` value `persona_A` (a fragment of the request body above):

```text
"query": "claims",
"filter": "category: ANY(\"persona_A\")"
```

## Options / Props

### Filter examples

| Filter | Only returns results for documents where: |
|---|---|
| `category: ANY("persona_A")` | the text field `category` is `persona_A` |
| `category: EXISTS` | the text field `category` has a non-NULL value; it contains text (`EXISTS` is Preview; see Notes) |
| `score: EXISTS` | the numerical field `score` has a non-NULL value; it has a value that is not zero (`EXISTS` is Preview; see Notes) |
| `score: IN(*, 100.0e)` | the numerical field `score` is greater than negative infinity and less than 100.0 |
| `non-smoking = "true"` | the boolean `non-smoking` is true |
| `pet-friendly = "false"` | the boolean `pet-friendly` is false |
| `manufactured_date = "2023"` | the `manufactured date` is any time in 2023 |
| `manufactured_date >= "2024-04-16"` | the `manufactured_date` is on or after April 16, 2024 |
| `manufactured_date < "2024-04-16T12:00:00-07:00"` | the `manufactured_date` is before noon Pacific Daylight Time on April 16, 2024 |
| `office.location:GEO_DISTANCE("1600 Amphitheater Pkwy, Mountain View, CA, 94043", 500)` | the geolocation field `office.location` is within a 500 m distance of 1600 Amphitheater Pkwy |
| `NOT office.location:GEO_DISTANCE("Palo Alto, CA", 1000)` | the geolocation field `office.location` is not within a 1 km radius of Palo Alto, California. |
| `office.location:GEO_DISTANCE(34.1829, -121.293, 500)` | the geolocation field `office.location` is within a 500 m radius of latitude 34.1829 and longitude -121.293 |
| `category: ANY("persona_A") AND score: IN(*, 100.0e)` | `category` is `persona_A` and `score` is less than 100 |
| `office.location:GEO_DISTANCE("Mountain View, CA", 500) OR office.location:GEO_DISTANCE("Palo Alto, CA", 500)` | `office.location` is within a 500 m distance of either Mountain View or Palo Alto. |
| `(price<175 AND pet-friendly = "true") OR (price<125 AND pet-friendly = "false")` | `price` is less than 175 and I can bring my pet, or `price` is less than 125 and I can't bring my pet |
| `zone: STARTS_WITH("asia-")` | the text field `zone` begins with `asia-`, such as `asia-south1-a` or `asia-east1-c`. **Note:** The `STARTS_WITH` operator is in Preview. |
| `region: CONTAINS("Europe")` | the text field `region` contains the token `Europe`, such as `Central Europe` or `Eastern Europe`. **Note:** The `CONTAINS` operator is in Preview. |
| `url: CONTAINS("WWW.altostrat.com")` | this expression is the equivalent of `CONTAINS("www") AND CONTAINS("altostrat") AND CONTAINS("com")`. It matches a field value `www.altostrat.com` as well as variations such as `www.altostrat.com/help`. **Note:** The `CONTAINS` operator is in Preview. |
| `email: CONTAINS("info@CymbalGroup.com")` | this expression is the equivalent of `CONTAINS("info") AND CONTAINS("cymbalgroup") AND CONTAINS("com") AND CONTAINS("info@cymbalgroup.com")`. Because of the special behavior of the `@` separator, this expression matches a field value of `info+sales@cymbalgroup.com` as well as the (expected) value of `info@cymbalgroup.com`. **Note:** The `CONTAINS` operator is in Preview. |

## Notes

- Key properties that support filtering, facets and sorting:
  - Custom search: `CATEGORIES` (`category`), `CREATE_TIME` (`create_time`), `HASHTAGS` (`hashtag`), `LANGUAGE_CODE` (`language_code`), `UPDATE_TIME` (`update_time`), `URI` (`uri`)
  - Media search: `MEDIA_AVAILABLE_TIME` (`media_available_time`), `MEDIA_CONTENT_INDEX` (`media_content_index`), `MEDIA_CONTENT_RATING` (`media_content_rating`), `MEDIA_COUNTRY_OF_ORIGIN` (`media_country_of_origin`), `MEDIA_DURATION` (`media_duration`), `MEDIA_EXPIRE_TIME` (`media_expire_time`), `MEDIA_FILTER_TAGS` (`media_filter_tag`), `MEDIA_HASH_TAGS` (`media_hash_tag`), `MEDIA_IN_LANGUAGES` (`media_in_language`), `MEDIA_LIVE_EVENT_END_TIME` (`media_live_event_end_time`), `MEDIA_LIVE_EVENT_START_TIME` (`media_live_event_start_time`), `MEDIA_PRODUCTION_YEAR` (`media_production_year`), `MEDIA_TYPE` (`media_type`)
- The `CONTAINS` and `STARTS_WITH` operators are in Preview and need the schema to be updated for prefix and partial matching (see the source's "Make fields available for prefix and partial matching (Preview)"). `EXISTS` is marked Preview in the grammar comments; the source's `^1^` markers on the two `EXISTS` rows have no footnote, so the table cites this note instead. `STARTS_WITH` matches up to 12 characters of prefix.
- Even if a key property field is set to indexable, it might not support filtering, facets and sorting; for example you can't filter on a field that maps to the key property `title`.
- Make the field indexable first (Console: app, Data, Schema tab, Edit, Indexable checkbox). The Schema tab appears only for data stores with structured data or unstructured data with metadata. In the filter, use the field name that your data store's schema exposes; the source shows both forms (next item).
- Source inconsistency (field path in filters): the source says "When filtering over structured data, as in metadata example, specify the full path to the field: `structData.category`.", while its own request sends `"filter": "category: ANY(\"persona_A\")"` and its filter examples write `category: ...` without `structData.`; in its metadata example `category` sits inside the `structData` object of each ingested line. The source does not say which form the filter needs for which data type.
- In a curl command, or a language where double quotes are reserved (Java, C++), escape double quotes with a backslash (`\"`). Not in the official docs: this applies when you write the JSON body by hand. The command on this page reads `FILTER` with `IFS= read -r` and `jq` escapes it for JSON, so `jq` handles only the JSON-layer escaping: at its prompt type the filter as is, for example `category: ANY("persona_A")`, keeping the quotes around string literals and any escapes inside a literal that the filter grammar requires (its comment: `You must escape backslash (\) and quote (") characters.`); only the extra backslashes added for JSON are unnecessary.
- Alternatives: natural-language-understanding filters and document-level relevance filtering (see the source's notes).
- The source ran the example response with three documents of `category` `persona_A` (ids 2, 1 and 4) and `totalSize` 330: the `totalSize` comes from the source's own data store, while of the four metadata rows shown on this page three match (`persona_A` in ids 1, 2 and 4); the response JSON and the Colab notebook link are left out.
- The metadata example is JSON Lines (one JSON object per line), so it is tagged `text`; the EBNF block is tagged `bash` in the source and `text` here because it is pseudo-code.
- Corrected from the official docs: the source writes the query placeholder inside the single-quoted `curl -d '{...}'` body (`"query": "QUERY"`). Replacing it with a query that contains an apostrophe ends the shell quoting, and a query with `"`, `\` or a line break makes the JSON invalid, so the body is built with `jq -Rn` from the values, which the `printf` builtin writes to its standard input (not its arguments), and sent with `--data @-` (`man jq` 1.7.1: `--raw-input / -R` "each line of text is passed to the filter as a string"; `inputs` "Outputs all remaining inputs, one by one.").
- Corrected from the official docs: the source writes free-text placeholders inside the single-quoted `curl -d '{...}'` body (`"filter": "FILTER"`). Replacing them with text that contains an apostrophe ends the shell quoting, and text with `"` or `\` makes the JSON invalid, so the body is built with `jq -Rn` from the values, which the `printf` builtin writes to its standard input (not its arguments), and sent with `--data @-` (`man jq` 1.7.1: `--raw-input / -R` "each line of text is passed to the filter as a string"; `inputs` "Outputs all remaining inputs, one by one.").
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Adapted from the official docs: the commands that read values print each field name as a prompt on standard error (`printf '%s: ' NAME >&2`, `(hidden)` for a secret read with `-s`) before each `read`; the source commands take no input.
- Corrected from the official docs: the source's grammar reads `filter = expression, { " AND " | "OR", expression };` (only the `OR` side takes an `expression`) and `expression = [ "-" | "NOT " ],` followed by `| "(", expression, ")"` and the other alternatives without an opening parenthesis for the `);` that ends them; the grammar above only regroups these so that it derives the source's `category: ANY("persona_A") AND score: IN(*, 100.0e)` example.
- Adapted from the official docs: when standard input is not a terminal, the commands that read values copy it to a temporary file and stop without sending anything if it contains a NUL byte (`read` drops NUL bytes, so a value made only of NUL bytes would otherwise pass as an empty line); input typed at a terminal is read as before.
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/preview-search-results (retrieved 2026-11-21; CC BY 4.0; the `FILTER` default quoted above)
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.

## Related

- [preview-search-results.md](./preview-search-results.md)
- [boost-search-results.md](./boost-search-results.md)
