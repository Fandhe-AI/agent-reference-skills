---
source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/upload-catalog
---

# Import Catalog Information

How to import and keep up to date the product catalog for AI Commerce Search (Retail API v2). The import applies to both recommendations and search, so the same data is not imported twice. Import from BigQuery, Cloud Storage or inline in the request; each is a one-time import (except the deprecated Merchant Center link), so schedule regular imports, ideally daily.

## Signature / Usage

### Set product levels (first import, or re-import after a purge)

```bash
curl -X PATCH \
-H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
-H "Content-Type: application/json; charset=utf-8" \
 --data '{
   "productLevelConfig": {
     "ingestionProductType": "PRODUCT_TYPE",
     "merchantCenterProductIdField": "PRODUCT_ID_FIELD"
   }
 }' \
"https://retail.googleapis.com/v2/projects/PROJECT_ID/locations/global/catalogs/default_catalog"
```

### Import from BigQuery

Input file `input.json` (`BigQuerySource`):

```json
{
   "inputConfig":{
     "bigQuerySource": {
       "projectId":"PROJECT_ID",
       "datasetId":"DATASET_ID",
       "tableId":"TABLE_ID",
       "dataSchema":"product"}
      }
}
```

Start the import:

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
-H "Content-Type: application/json; charset=utf-8" -d @./input.json \
"https://retail.googleapis.com/v2/projects/PROJECT_NUMBER/locations/global/catalogs/default_catalog/branches/0/products:import"
```

Poll the long-running operation (replace the name with the value returned by `import`) until `done` is `true`:

```bash
curl -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
"https://retail.googleapis.com/v2/projects/PROJECT_ID/locations/global/catalogs/default_catalog/operations/import-products-123456"
```

### Import from Cloud Storage

Input file `input.json` (`GcsSource`), sent with the same `products:import` call:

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

### Import inline

Send `data.json` (an `inputConfig.productInlineSource.products` list of product objects in the format below) to `products:import`:

```bash
curl -X POST \
 -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
 -H "Content-Type: application/json; charset=utf-8" \
 --data @./data.json \
"https://retail.googleapis.com/v2/projects/PROJECT_NUMBER/locations/global/catalogs/default_catalog/branches/0/products:import"
```

### Product item JSON data format (minimum fields)

Adapted (not in the official docs): `categories` is a repeated string field in the Retail v2 Discovery document, so the values are JSON arrays (the source uses bare strings); tagged `text` because two objects follow each other.

```text
{
  "id": "1234",
  "categories": ["Apparel & Accessories > Shoes"],
  "title": "ABC sneakers"
}
{
  "id": "5839",
  "categories": ["casual attire > t-shirts"],
  "title": "Crew t-shirt"
}
```

### Merchant Center link (deprecated)

Adapted (not in the official docs): the source body has no comma between the two `feedFilters` entries and a trailing comma after `"feedLabel"`, which is not valid JSON; both are fixed.

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \
-H "Content-Type: application/json; charset=utf-8" \
 --data '{
  "merchantCenterAccountId": MERCHANT_CENTER_ID,
  "branchId": "BRANCH_ID",
  "feedFilters": [
    {"dataSourceId": DATA_SOURCE_ID_1},
    {"dataSourceId": DATA_SOURCE_ID_2}
  ],
  "languageCode": "LANGUAGE_CODE",
  "feedLabel": "FEED_LABEL"
 }' \
 "https://retail.googleapis.com/v2alpha/projects/PROJECT_ID/locations/global/catalogs/default_catalog/merchantCenterAccountLinks"
```

## Notes

- Corrected from the official docs: the minimum-fields product example writes `"categories": "Apparel & Accessories > Shoes",` and `"categories": "casual attire > t-shirts",` (strings); Discovery defines `Product.categories` as an array of strings.
- Corrected from the official docs: the Merchant Center link body has `{"dataSourceId": DATA_SOURCE_ID_1}` directly followed by `{"dataSourceId": DATA_SOURCE_ID_2}` (no comma) and ends with `"feedLabel": "FEED_LABEL",` (trailing comma).
- The source's inline `data.json` template is tagged `json` but is not valid JSON (`{ PRODUCT_1 }` placeholders with no comma between them); it is omitted.
- Prerequisites: set up your project, create a service account and add it to your local environment (see the setup page). You need the Retail Admin IAM role (`roles/retail.admin`) to import; setting product levels with `Catalog.patch` also requires Retail Admin. On the IAM page, Retail Admin is "Full control for all AI Commerce Search resources" (including purge permissions).
- Deprecated: "The Merchant Center connector is deprecated and only available to current users. New users must use the Catalog API or BigQuery to import catalogs."
- Import methods (the source's comparison table lost the method labels of its second and third columns): BigQuery: import from a BigQuery table that uses the AI Commerce Search schema (console or curl); use for catalogs with many attributes (the schema has more product attributes than other options, including key/value custom attributes), large volumes ("BigQuery import does not have a data limit") or if you already use BigQuery; limitation: requires creating a BigQuery table that maps to the schema. Second column: use to load a large amount of data in a single step; not ideal for frequent inventory and pricing updates because changes are not reflected immediately. Third column: use for flat, non-relational catalog data or frequent quantity or price updates; "No more than 100 catalog items can be imported at a time. However, many load steps can be performed; there is no item limit."
- Limits from the best practices: for bulk import from Cloud Storage each file must be 2 GB or smaller and up to 100 files can be included in a single bulk import request; for inline import, import no more than 5,000 product items at a time.
- `Catalog.patch` values: `ingestionProductType` supports `primary` (default) and `variant`; `merchantCenterProductIdField` supports `offerId` and `itemGroupId` and is not needed if you don't use Merchant Center. `dataSchema` for BigQuery is `product` (default). For the BigQuery source, `PROJECT_ID` is inherited from the parent request if not specified.
- Staging and error directories (BigQuery): optional; leave them empty (recommended) so a bucket with new `staging` / `errors` directories is created in the same region as the BigQuery dataset, unique to each import, and deleted automatically after three days (for example bucket `4321_us_catalog_retail`). If you specify them, the bucket must be in the same region as the BigQuery dataset or the import fails; use `gs://<bucket>/<folder>/` and different directories.
- Cloud Storage: input files use the format `gs://<bucket>/<path-to-file>/` and the error directory `gs://<bucket>/<folder>/`; the error directory is created if it does not exist, but the bucket must already exist. Inspect the error directory after the import.
- BigQuery product schema: the source gives it as a BigQuery JSON schema with top-level columns `name`, `id`, `type`, `primaryProductId`, `collectionMemberIds`, `gtin`, `categories`, `title`, `brands`, `description`, `languageCode`, `attributes`, `tags`, `priceInfo`, `rating`, `expireTime`, `ttl`, `availableTime`, `availability`, `availableQuantity`, `fulfillmentInfo`, `uri`, `images`, `audience`, `colorInfo`, `sizes`, `materials`, `patterns`, `conditions`, `publishTime`, `promotions`; the `REQUIRED` columns are `id`, `title` and `images.uri`. The full schema is omitted here.
- Product levels: distinguish primary from variant products carefully before uploading; primary (not variant) items are returned as search results or recommendations. Changing product levels after you have imported any data requires a significant effort. "You can't turn on search for projects with a product catalog that has been ingested as variants." Collections can be recognized if variant IDs are included along with primary IDs in `collectionMemberIds[]`.
- Product data structure: primary products carry only attributes common to their variants; relevance scoring is based solely on the title and description fields; variant matching returns up to five matching variants for each primary product.
- Make sure your events all use a single currency; the API does not support using multiple currencies per catalog. Do not record user events for product items that have not been imported yet. Review error reporting and logging after an import; fix process issues if more than a few errors occur.
- Keep the catalog current, ideally every day (console scheduling or Cloud Scheduler). Set an obsolete item to `OUT_OF_STOCK` rather than deleting it so earlier user events stay valid. For historical (expired) products set `expireTime` to a past timestamp and availability `OUT_OF_STOCK`; expired products are not returned in search responses but are visible to `Update`, `List` and `Delete`.
- Bulk import vs streaming: bulk import suits thousands of changes at once (BigQuery, Cloud Storage, inline); real-time streaming suits smaller or immediate updates. Inventory (price, availability, store-level data) can be updated only by real-time streaming, asynchronously through APIs that return a job ID that you must poll; use `allowMissing` for out-of-order inventory vs product updates. Inventory for a product is retained for 24 hours and purged if no matching product is ingested in that window.
- Branches: keep one unified catalog in a single branch. Branch strategies named in the source are single-branch updates, branch switching for staging and verification, and branches 0/1/2 as live plus day-old and week-old backups.
- Purging a branch (console: Data page, Branch name menu, Purge branch) cannot be undone and deletes all data and attributes of the branch. If the default branch serves live traffic, set another branch as default first because a purged default branch serves empty results (outage). Try purges in a disposable project first.
- Access to a BigQuery dataset in another project: grant the Retail Service Agent (looks like `service-525@gcp-sa-retail.iam.gserviceaccount.com`) the BigQuery User (`roles/bigquery.user`) and BigQuery Data Editor (`roles/bigquery.dataEditor`) roles; instead of granting Data Editor on the entire project, you can add it directly to the dataset. For Cloud Storage, grant the same service account permission to read and write the bucket.
- A/B test prechecks: keep control and test catalogs in parity and update them in parallel, not serially.
- Disaster recovery: stage data in BigQuery to restore quickly with the import API; for Dataflow pipelines use active/active (Pub/Sub message attribute `region` plus subscription filters such as `attributes.region = "us-central1"`) or active/passive (only the active region's subscription is attached; on failover detach it and attach a standby region's subscription). When stress testing, check for HTTP code 429 and whether API quotas need to be increased.
- Merchant Center link: you must have the Admin role in Merchant Center (Standard access can read feeds but the sync fails). `BRANCH_ID` accepts `'0'`, `'1'` or `'2'`; `LANGUAGE_CODE`, `FEED_LABEL` and the feed filters are optional. A branch can be linked to one Merchant Center account only (an account can be linked to any number of branches); a multi-client account (MCA) cannot be linked (sub-accounts can); only empty branches can be linked; the collection product type isn't supported; API product modifications are disabled for linked branches; the first import can take hours. Unlinking does not delete products already imported.
- Omitted: the completed-operation response for the Cloud Storage import (`done` `true`, `successCount`, `failureCount`, `errorsConfig.gcsPrefix`), the Merchant Center link list (`GET`) and delete (`DELETE .../merchantCenterAccountLinks/BRANCH_ID_MERCHANT_CENTER_ID`) calls, the BigQuery failure-table schema, the complete JSON product object, the historical-products inline example (contains `//` comments and an `expire_time` object with a `second` key, while Discovery types `expireTime` as a `google-datetime` string), other response examples and the Java snippet. Console steps and Cloud Shell tutorials are summarized only.
- Distance: BigQuery, Cloud Storage and Pub/Sub themselves are covered by the `gcp-bigquery`, `gcp-storage` and `gcp-messaging-workflows` skills.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/upload-catalog (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [manage-catalog.md](./manage-catalog.md)
- [setting-up.md](./setting-up.md)
- [iam.md](./iam.md)
