---
source: https://docs.cloud.google.com/vision-ai/docs/image-warehouse-search
---

# Search an Image Warehouse

After you create an image corpus and run `AnalyzeCorpus` to generate embedding signals, create an index and an index endpoint and deploy the index to the endpoint. You can then run semantic search with criteria filters. The result is a list of images sorted by relevance score.

## Signature / Usage

Populate a `SearchIndexEndpointRequest` and POST it to `indexEndpoints/INDEX_ENDPOINT_ID:searchIndexEndpoint`. Save the request body in `request.json` and run the command below (it assumes you are logged in to the `gcloud` CLI).

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://warehouse-visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/indexEndpoints/INDEX_ENDPOINT_ID:searchIndexEndpoint"
```

### Search with input text

For a corpus of natural scenery images, retrieve assets relevant to "sunset at beach" and tagged with the annotation `"state": "California"` (`FIELD_NAME` = `state`, `FIELD_VALUE` = `California`):

```json
{
  "text_query": "sunset at beach",
  "criteria": [
    {
      "field": "state",
      "text_array": {
          "txt_values": [
            "California"
          ]
      }
    }
  ]
}
```

Example response:

```json
{
  "searchResultItems": [
    {
      "asset": "projects/PROJECT_NUMBER/locations/LOCATION_ID/corpora/CORPUS_ID/assets/ASSET_ID_1",
      "relevance": "0.99"
    },
    {
      "asset": "projects/PROJECT_NUMBER/locations/LOCATION_ID/corpora/CORPUS_ID/assets/ASSET_ID_2",
      "relevance": "0.98"
    }
  ]
}
```

### Search with input image

Use an image of a sunset at a beach as the query to retrieve similar images:

```json
{
  "image_query": {
    "input_image": "IMAGE_BYTES"
  },
  "criteria": [
    {
      "field": "FIELD_NAME",
      "text_array": {
          "txt_values": [
            "FIELD_VALUE"
          ]
      }
    }
  ]
}
```

### Search with an existing image

Use an existing image asset in the corpus as the query. The first search result is the same image asset with a 1.0 relevance score:

```json
{
  "image_query": {
    "asset": "projects/PROJECT_NUMBER/locations/LOCATION_ID/corpora/CORPUS_ID/assets/ASSET_ID"
  }
}
```

## Options / Props

### SearchIndexEndpointRequest fields used

| Field | Description |
|-------|-------------|
| `text_query` | Text query to search with. |
| `criteria` | Optional filter criteria on user-provided annotations; can be applied to texts, numbers, booleans, or datetime values. |
| `exclusion_criteria` | Optional filter criteria on user-provided annotations (`Criteria` type, linked in the source). |

### Placeholders

| Name | Description |
|------|-------------|
| `REGIONALIZED_ENDPOINT` | Endpoint might include a prefix matching the `LOCATION_ID` such as `europe-west4-`. |
| `PROJECT_NUMBER` | Your Google Cloud project number. |
| `LOCATION_ID` | The region where you are using Agent Platform Vision. For example: `us-central1`, `europe-west4`. |
| `INDEX_ENDPOINT_ID` | The ID of your target index endpoint. |
| `CORPUS_ID` | The ID of your target corpus (existing-image search). |
| `ASSET_ID` | The ID of your target asset (existing-image search). |

## Notes

- The text-query example response writes `"relevance": "0.99"` (string) while the image and existing-image examples write numbers (`0.99`, `1.0`); the source does not explain the difference.
- The source also shows PowerShell variants and the example responses for the image and existing-image searches, which are omitted. The same `curl` command is shown for each of the three searches; only the request body changes.
- Reference: `SearchIndexEndpointRequest` and `SearchResultItem` (https://docs.cloud.google.com/vision-ai/docs/reference/rpc/google.cloud.visionai.v1), `Criteria` (https://docs.cloud.google.com/vision-ai/docs/reference/rest/v1/Criteria).
- Search config and search hypernym availability per warehouse type: see `warehouse-searchconfig-and-hypernyms.md`.
- Names: Gemini Enterprise Agent Platform Vision was formerly Vertex AI Vision.
- Source: https://docs.cloud.google.com/vision-ai/docs/image-warehouse-search (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [warehouse-overview.md](./warehouse-overview.md)
- [image-warehouse-creation.md](./image-warehouse-creation.md)
- [warehouse-searchconfig-and-hypernyms.md](./warehouse-searchconfig-and-hypernyms.md)
