---
source: https://docs.cloud.google.com/vision-ai/docs/create-manage-streaming-warehouse
---

# Create and manage a streaming video warehouse

A Vision Warehouse is a component you add to your app to store model output and streaming data. To connect other component nodes of your app graph to a warehouse, first create a streaming video warehouse (a `corpus` of type `STREAM_VIDEO`). You can also create one from the application graph builder page (see Build an application: https://docs.cloud.google.com/vision-ai/docs/build-app#connect-warehousepp).

## Signature / Usage

Console: open the Warehouses tab of the Agent Platform Vision dashboard (https://console.cloud.google.com/ai/vision-ai/media-warehouse), select Create, add a name and choose a time to live (TTL) for assets stored in the warehouse (both can be modified later).

### Create (REST)

Creates a `corpus` under the given project with a display name, description and TTL. Save the body in `request.json` after replacing `TIME_TO_LIVE` with a number of seconds (keep the trailing `s`, for example `"8640000s"`).

Adapted (not in the official docs): `default_ttl` is written as the REST JSON Duration string `"TIME_TO_LIVEs"` instead of the source's `{"seconds": TIME_TO_LIVE}` object.

```json
{
  "display_name": "DISPLAY_NAME",
  "description": "WAREHOUSE_DESCRIPTION",
  "type": "STREAM_VIDEO",
  "default_ttl": "TIME_TO_LIVEs"
}
```

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://warehouse-visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/corpora"
```

### Update (REST)

Updates an existing `corpus`. The sample updates the display name; description, TTL or all fields use the same URL format with an updated body.

Adapted (not in the official docs): `defaultTtl` is written as the Duration string `"7800s"` instead of the source's `{"seconds": "7800"}` object.

```json
{
  "displayName": "UPDATED_FIELD_VALUE",
  "description": "Original description",
  "defaultTtl": "7800s"
}
```

```bash
curl -X PATCH \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://warehouse-visionai.googleapis.com/v1/projects/PROJECT_NUMBER/locations/LOCATION_ID/corpora/CORPUS_ID?update_mask=display_name"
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
| `TIME_TO_LIVE` | TTL for all assets under a corpus, or of a specific asset, in seconds. For a corpus with assets with a TTL of 100 days, provide `8640000`. |
| `CORPUS_ID` | The ID of your target corpus. |
| `UPDATED_FIELD_VALUE` | A new value for the specified field (here, a new display name). |

### Update mask fields

| Field | Query parameter |
|-------|-----------------|
| Display name | `?updateMask=display_name` |
| Description | `?updateMask=description` |
| Default time-to-live (TTL) | `?updateMask=default_ttl` |
| All fields | `?updateMask=*` |

## Notes

- Caution (source): Agent Platform Vision doesn't support a stream's usage in multiple apps connected to a warehouse; one stream can be associated with only one warehouse export destination.
- Corrected from the official docs: the source's create body writes `"default_ttl": { "seconds": TIME_TO_LIVE }` (a bare placeholder) and its update body `"defaultTtl": { "seconds": "7800" }`. The REST reference gives `defaultTtl` as `string (google.protobuf.Duration format)`, "A duration in seconds with up to nine fractional digits, ending with 's'" (https://docs.cloud.google.com/vision-ai/docs/reference/rest/v1/projects.locations.corpora, retrieved 2026-11-28), and the source's own update response shows `"defaultTtl": "7800s"`, so both bodies use the string form.
- The source writes the update mask as `?updateMask=...` in the field list but as `?update_mask=display_name` in the URL and `curl` command; both are copied as written.
- The new value replaces the existing field value. Try updates in a disposable project first.
- Names: Gemini Enterprise Agent Platform Vision was formerly Vertex AI Vision.
- The source also shows PowerShell variants and example JSON responses (omitted).
- Source: https://docs.cloud.google.com/vision-ai/docs/create-manage-streaming-warehouse (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [warehouse-overview.md](./warehouse-overview.md)
- [warehouse-searchconfig-and-hypernyms.md](./warehouse-searchconfig-and-hypernyms.md)
