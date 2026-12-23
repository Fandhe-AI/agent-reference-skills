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

The source summarizes the syntax in Extended Backus-Naur form. Not in the official docs: the source's grammar is an excerpt and not exhaustive. With the parenthesized alternative changed to take a `filter` (see the Adapted line below), it allows parenthesized compound conditions such as `(price<175 AND ...) OR (...)`, but it still has no rule for comparisons of boolean fields such as `non-smoking = "true"` and `pet-friendly = "false"`, which the official examples under "Filter examples" use and which are also accepted, so don't validate filter input against the grammar alone. It also doesn't state how whitespace is handled: as in the source, it writes `" AND "` with spaces and `"OR"` without and has no whitespace rule, so it does not derive forms such as `GEO_DISTANCE(...) OR ...` either.

Adapted (not in the official docs): the grouping of the source's grammar is changed (both operators in `filter` take a following `expression`, and the alternatives of `expression` are one parenthesized group), and the parenthesized alternative contains a `filter` instead of an `expression`; every other terminal and rule name is the source's (the original and the reasons are in Notes).

```text
  # A single expression or multiple expressions that are joined by "AND" or "OR".
  filter = expression, { ( " AND " | "OR" ), expression };
  # Expressions can be prefixed with "-" or "NOT" to express a negation.
  expression = [ "-" | "NOT " ], (
    # A parenthetical expression.
    "(", filter, ")"
    # A simple expression applying to a text field.
    # Function "ANY" returns true if the field exactly matches any of the literals.
    | text_field, ":", "ANY", "(", literal, { ",", literal }, ")"
    # A simple expression applying to any indexable field.
    # Function "EXISTS" returns true if the field is not NULL, empty, or containing the default value.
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

Run the command by itself and type each value on its own line after its prompt appears, in this order: `QUERY`, `FILTER`; `jq` (required) encodes each one as a JSON string, and nothing is sent if a value is missing or `QUERY` is empty. An empty `FILTER` line is sent as `"filter": ""`; the Preview and Get Search Results page says "`FILTER`: optional. ... The default value is an empty string, which means no filter is applied."

Adapted (not in the official docs): `QUERY` and `FILTER` are read at prompts (an empty `QUERY` is rejected) instead of being written inside the source's single-quoted `-d '{...}'` argument; every other field is unchanged. The `jq` request body, the credential subshell and the terminal-only input are described in [Shell conventions](./preview-search-results.md#shell-conventions).

```bash
( set +x; set +a; unset TOKEN QUERY FILTER BODY; { [ -t 0 ] || { printf '%s\n' 'Run this command interactively from a terminal.' >&2; false; }; } && printf '%s: ' QUERY >&2 && IFS= read -r QUERY &&
printf '%s: ' FILTER >&2 && IFS= read -r FILTER &&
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

### Make fields available for prefix and partial matching

To use `STARTS_WITH` or `CONTAINS` on a field of type `string`, set the field as prefix matchable or partially matchable in the data store's schema with the `projects.locations.dataStores.schemas.patch` method. The source says: "You can configure prefix and partial matching only through the API. This feature isn't available in the Google Cloud console." The change needs a schema update and reindexing; the source says "Updating the schema takes hours, and there isn't a reliable indicator to tell you when indexing is completed, so you need to overestimate the indexing time."

Get your current schema first (the source's first step), then patch it with the matchable parameters set to `true`. The `schemas.patch` request is described in `references/data-stores-ingestion/provide-schema.md`. The source's schema fragment (not a complete JSON document):

```text
"zone": {
   "type": "string",
   "searchable": true,
   "prefixMatchable": true
 },
 "region": {
   "type": "string",
   "searchable": true,
   "partialMatchable": true
 },
 "model": {
   "type": "string",
   "searchable": true,
   "prefixMatchable": true,
   "partialMatchable": true
 },
```

## Options / Props

### Prefix and partial matching rules

| Operator | Schema field | Matching rules |
|---|---|---|
| `STARTS_WITH` | `prefixMatchable` | The field value and the filter string are lowercased and only the first 12 characters are compared, so `STARTS_WITH("asia-south1-a")` also matches `asia-south1-c`. |
| `CONTAINS` | `partialMatchable` | The field value and the filter string are lowercased and split into tokens; every query token must match, in any order. `&` and `_` don't split tokens, and `@` is handled specially for email addresses. |

Both settings apply to fields of type `String` or `String Array`, and no more than 10 fields can be set as prefix matchable or as partially matchable.

### Filter examples

| Filter | Only returns results for documents where: |
|---|---|
| `category: ANY("persona_A")` | the text field `category` is `persona_A`; when `category` is an array, as in the metadata example, one element that exactly matches `persona_A` is enough (added; see Notes) |
| `category: EXISTS` | the text field `category` has a non-NULL value; it contains text |
| `score: EXISTS` | the numerical field `score` has a non-NULL value; it has a value that is not zero |
| `score: IN(*, 100.0e)` | the numerical field `score` is greater than negative infinity and less than 100.0 |
| `non-smoking = "true"` | the boolean `non-smoking` is true |
| `pet-friendly = "false"` | the boolean `pet-friendly` is false |
| `manufactured_date = "2023"` | the `manufactured date` is any time in 2023 |
| `manufactured_date >= "2024-04-16"` | the `manufactured_date` is on or after April 16, 2024 |
| `manufactured_date < "2024-04-16T12:00:00-07:00"` | the `manufactured_date` is before noon Pacific Daylight Time on April 16, 2024 |
| `office.location:GEO_DISTANCE("1600 Amphitheater Pkwy, Mountain View, CA, 94043", 500)` | the geolocation field `office.location` is within a 500 m distance of 1600 Amphitheater Pkwy |
| `NOT office.location:GEO_DISTANCE("Palo Alto, CA", 1000)` | the geolocation field `office.location` is not within a 1 km radius of Palo Alto, California. |
| `office.location:GEO_DISTANCE(34.1829, -121.293, 500)` | the geolocation field `office.location` is within a 500 m radius of latitude 34.1829 and longitude -121.293 |
| `category: ANY("persona_A") AND score: IN(*, 100.0e)` | `category` is `persona_A` (for an array, one element that exactly matches; added) and `score` is less than 100 |
| `office.location:GEO_DISTANCE("Mountain View, CA", 500) OR office.location:GEO_DISTANCE("Palo Alto, CA", 500)` | `office.location` is within a 500 m distance of either Mountain View or Palo Alto. |
| `(price<175 AND pet-friendly = "true") OR (price<125 AND pet-friendly = "false")` | `price` is less than 175 and I can bring my pet, or `price` is less than 125 and I can't bring my pet |
| `zone: STARTS_WITH("asia-")` | the text field `zone` begins with `asia-`, such as `asia-south1-a` or `asia-east1-c`. |
| `region: CONTAINS("Europe")` | the text field `region` contains the token `Europe`, such as `Central Europe` or `Eastern Europe`. |
| `url: CONTAINS("WWW.altostrat.com")` | this expression is the equivalent of `CONTAINS("www") AND CONTAINS("altostrat") AND CONTAINS("com")`. It matches a field value `www.altostrat.com` as well as variations such as `www.altostrat.com/help`. |
| `email: CONTAINS("info@CymbalGroup.com")` | this expression is the equivalent of `CONTAINS("info") AND CONTAINS("cymbalgroup") AND CONTAINS("com") AND CONTAINS("info@cymbalgroup.com")`. Because of the special behavior of the `@` separator, this expression matches a field value of `info+sales@cymbalgroup.com` as well as the (expected) value of `info@cymbalgroup.com`. |

## Notes

- Key properties that support filtering, facets and sorting:
  - Custom search: `CATEGORIES` (`category`), `CREATE_TIME` (`create_time`), `HASHTAGS` (`hashtag`), `LANGUAGE_CODE` (`language_code`), `UPDATE_TIME` (`update_time`), `URI` (`uri`)
  - Media search: `MEDIA_AVAILABLE_TIME` (`media_available_time`), `MEDIA_CONTENT_INDEX` (`media_content_index`), `MEDIA_CONTENT_RATING` (`media_content_rating`), `MEDIA_COUNTRY_OF_ORIGIN` (`media_country_of_origin`), `MEDIA_DURATION` (`media_duration`), `MEDIA_EXPIRE_TIME` (`media_expire_time`), `MEDIA_FILTER_TAGS` (`media_filter_tag`), `MEDIA_HASH_TAGS` (`media_hash_tag`), `MEDIA_IN_LANGUAGES` (`media_in_language`), `MEDIA_LIVE_EVENT_END_TIME` (`media_live_event_end_time`), `MEDIA_LIVE_EVENT_START_TIME` (`media_live_event_start_time`), `MEDIA_PRODUCTION_YEAR` (`media_production_year`), `MEDIA_TYPE` (`media_type`)
- Launch stage: `EXISTS` is generally available (2026-12-21), and so are prefix and partial matching with `STARTS_WITH` and `CONTAINS` (2026-12-18); see the release notes feed in the Source lines. The `^1^` markers on the two `EXISTS` rows of the source's table have no footnote. `STARTS_WITH` matches up to 12 characters of prefix.
- The source's long example `schemas.patch` command and its response on the "Configure field settings" page are omitted here.
- Even if a key property field is set to indexable, it might not support filtering, facets and sorting; for example you can't filter on a field that maps to the key property `title`.
- Make the field indexable first (Console: app, Data, Schema tab, Edit, Indexable checkbox). The Schema tab appears only for data stores with structured data or unstructured data with metadata. In the filter, use the field name that your data store's schema exposes; the source shows both forms (next item).
- Source inconsistency (field path in filters): the source says "When filtering over structured data, as in metadata example, specify the full path to the field: `structData.category`.", while its own request sends `"filter": "category: ANY(\"persona_A\")"` and its filter examples write `category: ...` without `structData.`; in its metadata example `category` sits inside the `structData` object of each ingested line. The source does not say which form the filter needs for which data type.
- In a curl command, or a language where double quotes are reserved (Java, C++), escape double quotes with a backslash (`\"`). Not in the official docs: this applies when you write the JSON body by hand. The command on this page reads `FILTER` with `IFS= read -r` and `jq` escapes it for JSON, so `jq` handles only the JSON-layer escaping: at its prompt type the filter as is, for example `category: ANY("persona_A")`, keeping the quotes around string literals and any escapes inside a literal that the filter grammar requires (its comment: `You must escape backslash (\) and quote (") characters.`); only the extra backslashes added for JSON are unnecessary.
- Alternatives: natural-language-understanding filters and document-level relevance filtering (see the source's notes).
- The source ran the example response with three documents of `category` `persona_A` (ids 2, 1 and 4) and `totalSize` 330: the `totalSize` comes from the source's own data store, while of the four metadata rows shown on this page three match (`persona_A` in ids 1, 2 and 4); the response JSON and the Colab notebook link are left out.
- The metadata example is JSON Lines (one JSON object per line), so it is tagged `text`; the EBNF block is tagged `bash` in the source and `text` here because it is pseudo-code.
- Corrected from the official docs: the source writes the query and filter placeholders inside the single-quoted `curl -d '{...}'` body (`"query": "QUERY"`, `"filter": "FILTER"`). Replacing them with text that contains an apostrophe ends the shell quoting, and text with `"`, `\` or a line break makes the JSON invalid, so the body is built with `jq -Rn` from the values, which the `printf` builtin writes to its standard input (not its arguments), and sent with `--data @-` (`man jq` 1.7.1: `--raw-input / -R` "each line of text is passed to the filter as a string"; `inputs` "Outputs all remaining inputs, one by one.").
- Adapted from the official docs: the commands that read values print each field name as a prompt on standard error (`printf '%s: ' NAME >&2`) before each `read`, where the source commands take no input, and they stop before reading anything when standard input is not a terminal, so they never read piped or redirected input (`read` dropping NUL bytes from such input therefore doesn't apply).
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). `--fail-with-body` (curl 7.76.0 or later) is added so that an HTTP 4xx/5xx response exits non-zero. The command runs in a subshell that starts with `set +x`, so `set -x` tracing does not print the token, and `TOKEN` does not stay in the calling shell. `unset` at its start also drops an `export` of the variables it sets in the calling shell, so their values are not put in the environment of `curl` and the other commands.
- Corrected from the official docs: the source's grammar reads `filter = expression, { " AND " | "OR", expression };` (only the `OR` side takes an `expression`) and `expression = [ "-" | "NOT " ],` followed by `| "(", expression, ")"` and the other alternatives without an opening parenthesis for the `);` that ends them; the grammar above regroups these so that it derives the source's `category: ANY("persona_A") AND score: IN(*, 100.0e)` example, and writes the parenthesized alternative `"(", expression, ")"` as `"(", filter, ")"` so that parenthesized compound conditions such as the source's `(price<175 AND pet-friendly = "true") OR (price<125 AND pet-friendly = "false")` can be written; that example still needs a boolean comparison (`pet-friendly = "true"`), for which the source's excerpt has no rule.
- Adapted from the official docs: the two `ANY` rows of the filter examples table add that for an array field one element that exactly matches is enough, based on the grammar's "Function "ANY" returns true if the field exactly matches any of the literals." and on the metadata example, where `category` is an array and the source's `category: ANY("persona_A")` request returns the documents whose array contains `persona_A` (ids 1, 2 and 4).
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/filter-search-metadata (retrieved 2026-12-23 from the HTML page, last updated 2026-12-21, because the `.md.txt` twin retrieved the same day still marked these operators as Preview; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/configure-field-settings (retrieved 2026-12-23 from the HTML page, last updated 2026-12-21; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/feeds/gen-app-builder-release-notes.xml (retrieved 2026-12-23; CC BY 4.0)
- Source: https://docs.cloud.google.com/generative-ai-app-builder/docs/preview-search-results (retrieved 2026-11-21; CC BY 4.0; the `FILTER` default quoted above)
- Adapted from the official docs: every `curl` call starts with `-q`, because the curl manual says for `-q, --disable` "If used as the first parameter on the command line, the curlrc config file is not read or used." (`man curl`, curl 8.7.1); without it, a `trace` or `trace-ascii` line in `.curlrc` writes the request headers, including the token or API key, to a file (checked with curl 8.7.1 against a local 127.0.0.1 server).
- Adapted from the official docs: the subshell starts with `set +a` because it inherits `set -a` from the calling shell. With it on, in bash "Each variable or function that is created or modified is given the export attribute and marked for export to the environment of subsequent commands." (`man bash`, GNU bash 5.3.9), and in zsh "All parameters subsequently defined are automatically exported." (`ALL_EXPORT`, `man zshoptions`, zsh 5.9), so `TOKEN`, `API_KEY` or `BODY` would reach the environment of `curl` and `jq`.

## Related

- [preview-search-results.md](./preview-search-results.md)
- [boost-search-results.md](./boost-search-results.md)
