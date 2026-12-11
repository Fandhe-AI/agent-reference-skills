---
source:
  - https://cloudlocationfinder.googleapis.com/$discovery/rest?version=v1
  - https://cloudlocationfinder.googleapis.com/$discovery/rest?version=v1alpha
---

# Cloud Location Finder API message schemas (cloudlocationfinder)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/cloudlocationfinder/`.

### `CloudLocation`

- Represents resource cloud locations.
- Version: v1 (same fields in v1alpha)

### `GcpAttributes`

- GCP-specific attributes.
- Version: v1 (same fields in v1alpha)

### `ListCloudLocationsResponse`

- Message for response to listing cloud locations.
- Version: v1 (same fields in v1alpha)

### `ListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v1 (same fields in v1alpha)

### `Location`

- A resource that represents a Google Cloud location.
- Version: v1 (same fields in v1alpha)

### `SearchCloudLocationsResponse`

- Message for response to searching cloud locations.
- Version: v1 (same fields in v1alpha)

### Shape of `CloudLocation`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "carbonFreeEnergyPercentage": "number (float)",
  "cloudLocationType": "string enum",
  "cloudProvider": "string enum",
  "containingCloudLocation": "string",
  "displayName": "string",
  "gcpAttributes": "GcpAttributes",
  "name": "string",
  "territoryCode": "string"
}
```

### Example `CloudLocation` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "carbonFreeEnergyPercentage": 0,
  "cloudLocationType": "CLOUD_LOCATION_TYPE_UNSPECIFIED",
  "cloudProvider": "CLOUD_PROVIDER_UNSPECIFIED",
  "containingCloudLocation": "",
  "displayName": "",
  "gcpAttributes": {},
  "name": "",
  "territoryCode": ""
}
```

## Options / Props

### `CloudLocation` fields

| Field | Type | Description |
|---|---|---|
| `carbonFreeEnergyPercentage` | number (float) | Optional. The carbon free energy percentage of the cloud location. This represents the average percentage of time customers' application will be running on carbon-free energy. See https://cloud.google.com/sustainability/region-carbon for more details. There is a difference between default value 0 and unset value. 0 means the carbon free energy percentage is 0%, while unset value means the carbon footprint data is not available. |
| `cloudLocationType` | string enum | Optional. The type of the cloud location. Values: `CLOUD_LOCATION_TYPE_UNSPECIFIED`, `CLOUD_LOCATION_TYPE_REGION`, `CLOUD_LOCATION_TYPE_ZONE`, `CLOUD_LOCATION_TYPE_GDCC_ZONE`, `CLOUD_LOCATION_TYPE_GLOBAL`. |
| `cloudProvider` | string enum | Optional. The provider of the cloud location. Values can be Google Cloud or third-party providers, including AWS, Azure, or Oracle Cloud Infrastructure. Values: `CLOUD_PROVIDER_UNSPECIFIED`, `CLOUD_PROVIDER_GCP`, `CLOUD_PROVIDER_AWS`, `CLOUD_PROVIDER_AZURE`, `CLOUD_PROVIDER_OCI`. |
| `containingCloudLocation` | string | Output only. The containing cloud location in the strict nesting hierarchy. For example, the containing cloud location of a zone is a region. |
| `displayName` | string | Optional. The human-readable name of the cloud location. Example: us-east-2, us-east1. |
| `gcpAttributes` | GcpAttributes | Optional. GCP-specific attributes. |
| `name` | string | Identifier. Name of the cloud location. Unique name of the cloud location including project and location using the form: `projects/{project_id}/locations/{location}/cloudLocations/{cloud_location}` |
| `territoryCode` | string | Optional. The two-letter ISO 3166-1 alpha-2 code of the cloud location. Examples: US, JP, KR. |

### `GcpAttributes` fields

| Field | Type | Description |
|---|---|---|
| `zoneType` | string enum | Optional. The type of the cloud zone. Values: `GCP_ZONE_TYPE_UNSPECIFIED`, `GENERAL_PURPOSE`, `AI_ZONE`. |

### `ListCloudLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `cloudLocations` | `array<CloudLocation>` | Output only. List of cloud locations. |
| `nextPageToken` | string | Output only. The continuation token, used to page through large result sets. Provide this value in a subsequent request as page_token in subsequent requests to retrieve the next page. If this field is not present, there are no subsequent results. |

### `ListLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<Location>` | A list of locations that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `Location` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

### `SearchCloudLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `cloudLocations` | `array<CloudLocation>` | Output only. List of cloud locations. |
| `nextPageToken` | string | Output only. The continuation token, used to page through large result sets. Provide this value in a subsequent request as page_token in subsequent requests to retrieve the next page. If this field is not present, there are no subsequent results. |

## Notes

- Generated from the Discovery document(s) v1, v1alpha of `cloudlocationfinder` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/cloudlocationfinder.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260930) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudlocationfinder.v1.json, v1alpha (revision 20260930) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudlocationfinder.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Source: https://cloudlocationfinder.googleapis.com/$discovery/rest?version=v1, https://cloudlocationfinder.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
