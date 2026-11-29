---
source: https://docs.cloud.google.com/vision-ai/docs/image-warehouse-creation
---

# Create an Image Warehouse

An Image Warehouse stores and manages images and annotations on images. The flow is: create a corpus, optionally create data schemas, import assets, run `AnalyzeCorpus` to generate embedding signals, create an index and an index endpoint, then deploy the index to the endpoint.

## Signature / Usage

Every request below uses the same `curl` pattern: save the request body in `request.json`, then run the command. `curl` assumes you are logged in to the `gcloud` CLI (`gcloud init`, `gcloud auth login`, or Cloud Shell).

### Create a corpus

```json
{
  "display_name": "DISPLAY_NAME",
  "description": "WAREHOUSE_DESCRIPTION",
  "type": "IMAGE",
  "search_capability_setting": {
    "search_capabilities": {
      "type": "EMBEDDING_SEARCH"
    }
  }
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://warehouse-visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/corpora"
```

### Create a data schema

Needed before the Import API if you want to import annotations.

```json
{
  "key": "DATASCHEMA_KEY",
  "schema_details": {
    "type": "ANNOTATION_DATA_TYPE",
    "granularity": "ANNOTATION_GRANULARITY",
    "search_strategy": {
      "search_strategy_type": "SEARCH_STRATEGY"
    }
  }
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://warehouse-visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/corpora/CORPUS_ID/dataSchemas"
```

### Import assets

The Cloud Storage file for the ImportAsset request must be JSONL; each line is one asset converted into an `InputImageAsset` proto.

```text
{"gcsUri":"gs://test/test1.png","assetId":"asset1","annotations":[{"key":"title","value":{"strValue":"cat"}}]}
{"gcsUri":"gs://test/test2.png","assetId":"asset2","annotations":[{"key":"title","value":{"strValue":"dog"}}]}
{"gcsUri":"gs://test/test3.png","assetId":"asset3","annotations":[{"key":"title","value":{"strValue":"rabbit"}}]}
```

Adapted (not in the official docs): closed the missing quote after `CORPUS_ID` and quoted the `GCS_URI` placeholder so the body is valid JSON.

```json
{
  "parent": "projects/PROJECT_NUMBER/locations/LOCATION_ID/corpora/CORPUS_ID",
  "assets_gcs_uri": "GCS_URI"
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://warehouse-visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/corpora/CORPUS_ID/assets:import"
```

### Analyze the corpus

Adapted (not in the official docs): closed the missing quote after `CORPUS_ID` so the body is valid JSON.

```json
{
  "name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/corpora/CORPUS_ID"
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://warehouse-visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/corpora/CORPUS_ID:analyze"
```

### Create an index

Adapted (not in the official docs): removed the trailing comma so the body is valid JSON.

```json
{
  "display_name": "DISPLAY_NAME",
  "description": "INDEX_DESCRIPTION"
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://warehouse-visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/corpora/CORPUS_ID/indexes"
```

### Create an index endpoint

Adapted (not in the official docs): removed the trailing comma so the body is valid JSON.

```json
{
  "display_name": "DISPLAY_NAME",
  "description": "DESCRIPTION"
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://warehouse-visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/indexEndpoints"
```

### Deploy the index to the index endpoint

```json
{
  "deployedIndex": {
    "index": "projects/PROJECT_NUMBER/locations/LOCATION_ID/corpora/CORPUS_ID/indexes/INDEX_ID"
  }
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://warehouse-visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/indexEndpoints/INDEX_ENDPOINT_ID:deployIndex"
```

## Options / Props

### Placeholders

| Name | Description |
|------|-------------|
| `REGIONALIZED_ENDPOINT` | Endpoint might include a prefix matching the `LOCATION_ID` such as `europe-west4-`. |
| `PROJECT_NUMBER` | Your Google Cloud project number. |
| `LOCATION_ID` | The region where you are using Agent Platform Vision. For example: `us-central1`, `europe-west4`. |
| `DISPLAY_NAME` | Display name for the warehouse. |
| `WAREHOUSE_DESCRIPTION` | The description of the warehouse (`corpus`). |
| `CORPUS_ID` | The ID of your target corpus. |
| `DATASCHEMA_KEY` | Must match the key of a user-specified annotation and be unique inside a `corpus`. For example, `data-key`. |
| `INDEX_ID` | (Optional) A user-provided index ID, added to the create-index URL as `?index_id=INDEX_ID`. Required (target index) when deploying. |
| `INDEX_ENDPOINT_ID` | (Optional on create) A user-provided index endpoint ID, added to the URL as `?index_endpoint_id=INDEX_ENDPOINT_ID`. |

### ANNOTATION_DATA_TYPE

| Value |
|-------|
| `DATA_TYPE_UNSPECIFIED` |
| `INTEGER` |
| `FLOAT` |
| `STRING` |
| `DATETIME` |
| `GEO_COORDINATE` |
| `PROTO_ANY` |
| `BOOLEAN` |

### ANNOTATION_GRANULARITY

| Value | Description |
|-------|-------------|
| `GRANULARITY_UNSPECIFIED` | Unspecified granularity. |
| `GRANULARITY_ASSET_LEVEL` | Asset-level granularity (annotations must not contain temporal partition information for the media asset). |
| `GRANULARITY_PARTITION_LEVEL` | Partition-level granularity (annotations must contain temporal partition information for the media asset). |

### SEARCH_STRATEGY

| Value |
|-------|
| `NO_SEARCH` |
| `EXACT_SEARCH` |
| `SMART_SEARCH` |

## Notes

- Corrected from the official docs: the import body wrote `"parent": "projects/PROJECT_NUMBER/locations/LOCATION_ID/corpora/CORPUS_ID,` and `"assets_gcs_uri": GCS_URI`; the analyze body wrote `"name": "projects/PROJECT_NUMBER/locations/LOCATION_ID/corpora/CORPUS_ID`; the create-index body ended with `"description": "INDEX_DESCRIPTION",` and the create-index-endpoint body with `"description": "DESCRIPTION",` (trailing commas).
- The import, analyze, create-index, create-index-endpoint and deploy calls return an operation `name` in the response; check each operation to completion before relying on its result. `AnalyzeCorpus` must be run to generate the embedding signals that image search needs.
- The source also shows PowerShell (`Invoke-WebRequest`) variants and example JSON responses, which are omitted here. The source shows no client library samples for this page.
- Regionalized endpoints and supported regions: https://docs.cloud.google.com/vision-ai/docs/warehouse-supported-regions. Data-type reference: https://docs.cloud.google.com/vision-ai/docs/reference/rest/v1/projects.locations.corpora.dataSchemas#datatype.
- Names: Gemini Enterprise Agent Platform Vision was formerly Vertex AI Vision.
- Try these calls in a disposable project first. Pricing: https://docs.cloud.google.com/vision-ai/pricing.
- Source: https://docs.cloud.google.com/vision-ai/docs/image-warehouse-creation (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [warehouse-overview.md](./warehouse-overview.md)
- [image-warehouse-search.md](./image-warehouse-search.md)
