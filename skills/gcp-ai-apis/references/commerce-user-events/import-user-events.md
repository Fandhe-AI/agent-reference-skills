---
source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/import-user-events
---

# Import historical user events

How to bulk import user events from past events into AI Commerce Search (formerly Vertex AI Search for commerce / Retail Search) using the `userEvents.import` method or the console. The procedures apply to both recommendations and search; events imported once are usable by both. Sources: Cloud Storage, BigQuery, BigQuery with Google Analytics 360 or Google Analytics 4 events, and inline.

## Signature / Usage

### Cloud Storage: input file

Adapted (not in the official docs): the source JSON has a trailing comma after `inputUris` and is missing the brace that closes `inputConfig`, so `errorsConfig` ends up inside `inputConfig`; in the Retail v2 Discovery document `errorsConfig` is a field of the import request, next to `inputConfig`. Only the trailing commas and the missing closing brace are changed (the comma after the `gcsSource` brace moves to the added brace).

```json
{
"inputConfig":{
 "gcsSource": {
   "inputUris": ["INPUT_FILE_1", "INPUT_FILE_2"]
  }
 },
  "errorsConfig":{"gcsPrefix":"ERROR_DIRECTORY"}
}
```

Adapted (not in the official docs): removed the stray `}` and `}'` lines that follow the URL in the source command (the unmatched `'` makes the command invalid) and the `-v` line, which prints the request headers, including the `Authorization: Bearer` access token, to stderr; the source tags the block `console`.

```bash
export GOOGLE_APPLICATION_CREDENTIALS=/tmp/my-key.json

curl -X POST \
     -H "Content-Type: application/json; charset=utf-8" \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     --data @./DATA_FILE.json \
  "https://retail.googleapis.com/v2/projects/PROJECT_ID/locations/global/catalogs/default_catalog/userEvents:import"
```

### BigQuery

`SCHEMA_TYPE` is `user_event_ga4`, `user_event_ga360` or `user_event` (see Notes).

Adapted (not in the official docs): removed the `-v` line, which prints the request headers, including the `Authorization: Bearer` access token, to stderr.

```bash
export GOOGLE_APPLICATION_CREDENTIALS=/tmp/my-key.json

curl \
-X POST \
-H "Content-Type: application/json; charset=utf-8" \
-H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
"https://retail.googleapis.com/v2/projects/PROJECT_ID/locations/global/catalogs/default_catalog/userEvents:import" \
--data '{
  "inputConfig": {
    "bigQuerySource": {
      "datasetId": "DATASET_ID",
      "tableId": "TABLE_ID",
      "dataSchema": "SCHEMA_TYPE"
  }
}
}'
```

### Inline import

Adapted (not in the official docs): the source template carries Markdown escape backslashes (`\{`, `\},`, `\....`, `\]`, `\}`), removed here. It stays a template (`"<userEvent1>"` stands for a user event object, `....` for more), so it is shown as `text`.

```text
{
  "inputConfig": {
    "userEventInlineSource": {
      "userEvents": [
        {
          "<userEvent1>"
        },
        {
          "<userEvent2>"
        },
        ....
      ]
    }
  }
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     --data @./data.json \
  "https://retail.googleapis.com/v2/projects/PROJECT_ID/locations/global/catalogs/default_catalog/userEvents:import"
```

## Options / Props

### Import sources

| Import source | Description | When to use | Limitations |
|---|---|---|---|
| **Cloud Storage** | Import JSON data from files (≤ 2 GB, max 100) using Google Cloud console or `curl`. Supports custom attributes. | High-volume data loads in a single step. | GA data requires an extra export to BigQuery before moving to Cloud Storage. |
| **BigQuery** | Import from a BigQuery table using the AI Commerce Search schema using Google Cloud console or `curl`. | Preprocessing or analyzing event data before import. | Requires manual schema mapping; higher resource cost for high event volumes. |
| **BigQuery + Google Analytics 360** | Direct import of existing Google Analytics 360 data into AI Commerce Search. | Existing GA360 conversion tracking; no manual schema mapping needed. | Limited attribute subset available; search requires GA impression tracking. |
| **BigQuery + Google Analytics 4** | Direct import of existing Google Analytics 4 data into AI Commerce Search. | Existing GA4 conversion tracking; no manual schema mapping needed. | Limited attribute subset available; search requires `search_query` event parameter keys. |
| **Inline import** | Import using direct `userEvents.import` method calls. | High-privacy backend authentication requirements. | More complex implementation than standard web-based imports. |

### Data quality thresholds for optimization

| Metric | Requirement | Context |
|---|---|---|
| **Attributable click volume** | **250,000** `detail-page-view` events in last 30 days | These must have a valid user interaction linking them to a search result. |
| **Search event volume** | **2,000,000** events in last 90 days | A large baseline of historical search traffic is required to establish statistical significance. |
| **Click density** | **10** average `detail-page-view` events per product | Ensures the model has enough signal coverage across your catalog (in the last 30 days). |
| **Conversion signal** | **0.5** average `add-to-cart` events per product | Recommended to fully utilize revenue-maximizing objectives. |
| **Price coverage** | **95%** of searched products have price | The model cannot optimize for revenue if it doesn't know the price of the products being returned. |

## Notes

- Corrected from the official docs: the Cloud Storage input file has `"inputUris": ["INPUT_FILE_1", "INPUT_FILE_2"],` (trailing comma), then `},` and `"errorsConfig":{"gcsPrefix":"ERROR_DIRECTORY"}` before a single final `}`, so `errorsConfig` sits inside `inputConfig` and one brace is missing.
- Corrected from the official docs: the Cloud Storage `curl` command is followed by the lines `}` and `}'`.
- Corrected from the official docs: the Cloud Storage command starts `curl -X POST \` / `-v \` and the BigQuery command starts `curl \` / `-v \` / `-X POST \`, followed by `-H "Authorization: Bearer $(gcloud auth application-default print-access-token)"`; the `-v` lines are removed because curl 8.7.1 `man curl` says of `-v, --verbose`: "A line starting with '>' means \"header data\" sent by curl" and "verbose output of curl activities and network traffic might contain sensitive data, including user names, credentials or secret data content" (https://curl.se/docs/manpage.html#-v). Real deployments should not log the access token.
- Adapted from the official docs: the inline template lines `\{`, `\},`, `\....`, `\]` and `\}` lose their backslashes; the template is not valid JSON and is shown as `text`.
- `dataSchema` values: `user_event_ga4` for Google Analytics 4 events; `user_event_ga360` for Google Analytics 360 events, unless you are importing only home-page-views from Google Analytics 360 (in that case, use `user_event`); `user_event` for events from sources other than Google Analytics and for importing only home-page-views from Google Analytics 360. The console schemas are Google Analytics 4, Google Analytics 360 and Retail User Events Schema. The source's Google Analytics 360 and Google Analytics 4 commands are the BigQuery command above (the source's versions also carry `-v`) with `"dataSchema": "user_event_ga360"` (dataset `some_ga360_export_dataset`, table `ga_sessions_YYYYMMDD`) or `"dataSchema": "user_event_ga4"` (with `"projectId": "PROJECT_ID"`); they are omitted.
- Cloud Storage placeholders: `INPUT_FILE` is a file or files in Cloud Storage (`gs://<bucket>/<path-to-file>/`) with each user event on its own single line, with no line breaks; `ERROR_DIRECTORY` is a Cloud Storage directory for error information (`gs://<bucket>/<folder>/`), created if it does not exist, but the bucket must already exist.
- Size limitations: total system limit of 40 billion user events; for bulk import from Cloud Storage each file must be 2 GB or smaller and up to 100 files can be included in a single request; BigQuery imports are limited to 128 GB; inline imports have a recommended maximum of 10,000 user events per request. Initial model training and tuning can take two to five days or, for larger datasets, longer.
- A search user event has a user interaction when it is followed by a `detail-page-view`, `add-to-cart` or `purchase` event with the same visitor ID and with one of the products included in the search event. For revenue optimization the minimum is 250,000 search user events linked with at least one user interaction (Tier 3 or Tier 4 performance requirements). If the **Unjoined events** rate is high, pass the `attributionToken` from the `SearchResponse` to the subsequent user events.
- A/B testing evaluation: for a click-through rate (CTR) objective, at least 21 days of user events are required, or specific event volumes (for example more than 2 million search events and more than 500,000 search clicks); for a conversion rate (CVR) or revenue objective, at least 28 days, or for example over 4 million search events, over 1 million search clicks and over 0.5 purchase events per searchable product.
- BigQuery access: give the AI Commerce Search API service account the minimum BigQuery User role (`roles/bigquery.user`) and the BigQuery Data Editor role (`roles/bigquery.dataEditor`) for the dataset; the BigQuery Data Owner role (`roles/bigquery.dataOwner`) is unnecessary.
- Analytics 360: use Enhanced Ecommerce and link BigQuery to Analytics 360; the table is named `project_id:ga360_export_dataset.ga_sessions_YYYYMMDD`; `clientId` must be valid (for example `123456789.123456789`, different from the full _ga cookie value such as `GA1.3.123456789.123456789`); `purchase-complete` needs a valid `hits.transaction.currencyCode`; `search` events need a `hits.page.searchKeyword` or `hits.customVariable.searchQuery` column. Home-page-view events are imported through a helper table: the source creates `TARGET_PROJECT_ID.TARGET_DATASET.ga_homepage` (`eventType`, `visitorId`, `userId`, `eventTime`), copies the home-page-view hits into it with an `INSERT ... SELECT` over `UNNEST(hits)` filtered on `hits.page.pagePath`, imports it with `user_event`, then deletes the table and dataset that you created. The SQL is omitted here.
- Google Analytics 4: use Google Analytics Ecommerce with BigQuery integrated; the dataset is `analytics_PROPERTY_ID` and the table `events_YYYYMMDD`; for purchase events the `event_params.key` column needs a `currency` key with a valid currency code; for `search` events the `event.event_params.key` column needs a `search_term` key, and `productDetails` is read from the `items` parameter of the `view_item_list` event.
- Staging in BigQuery or Cloud Storage gives enhanced resiliency (events that were not ingested are stored in error buckets), in-place custom analytics and reuse of existing events; downsides are limited real-time personalization, slower KPI measurement and error reporting, and ETL pipeline infrastructure.
- The samples set `GOOGLE_APPLICATION_CREDENTIALS=/tmp/my-key.json`, a service account key file path from the source; see the `gcp-foundation` skill for credentials in general.
- Historical catalog data that appears in past events can be imported too, which can improve model accuracy. Metrics for imported events appear in the **Events** tab of the console **Data** page and can take up to 24 hours to appear.
- The source also shows Java for the BigQuery and inline imports, a `products.get` check that a product in the event table is in the catalog, and console click-paths; they are omitted.
- Distance: BigQuery access and datasets are covered by `gcp-bigquery`; Cloud Storage by `gcp-storage`.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/import-user-events (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [record-events.md](./record-events.md)
- [manage-user-events.md](./manage-user-events.md)
- [ingest-user-events-overview.md](./ingest-user-events-overview.md)
