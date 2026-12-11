---
source:
  - https://policyanalyzer.googleapis.com/$discovery/rest?version=v1
  - https://policyanalyzer.googleapis.com/$discovery/rest?version=v1beta1
---

# Policy Analyzer API message schemas (policyanalyzer)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/policyanalyzer/`.

### `GoogleCloudPolicyanalyzerV1Activity`

- Represents Activity on a GCP resource over specific observation period.
- Version: v1

### `GoogleCloudPolicyanalyzerV1ObservationPeriod`

- Represents data observation period.
- Version: v1

### `GoogleCloudPolicyanalyzerV1QueryActivityResponse`

- Response to the `QueryActivity` method.
- Version: v1

### `GoogleCloudPolicyanalyzerV1beta1Activity`

- Represents Activity on a GCP resource over specific observation period.
- Version: v1beta1

### `GoogleCloudPolicyanalyzerV1beta1ObservationPeriod`

- Represents data observation period.
- Version: v1beta1

### `GoogleCloudPolicyanalyzerV1beta1QueryActivityResponse`

- Response to the `QueryActivity` method.
- Version: v1beta1

### Shape of `GoogleCloudPolicyanalyzerV1Activity`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "activity": "map<string, any>",
  "activityType": "string",
  "fullResourceName": "string",
  "observationPeriod": "GoogleCloudPolicyanalyzerV1ObservationPeriod"
}
```

### Example `GoogleCloudPolicyanalyzerV1Activity` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "activity": {},
  "activityType": "",
  "fullResourceName": "",
  "observationPeriod": {}
}
```

## Options / Props

### `GoogleCloudPolicyanalyzerV1Activity` fields

| Field | Type | Description |
|---|---|---|
| `activity` | `map<string, any>` | A struct of custom fields to explain the activity. |
| `activityType` | string | The type of the activity. |
| `fullResourceName` | string | The full resource name that identifies the resource. For examples of full resource names for Google Cloud services, see https://cloud.google.com/iam/help/troubleshooter/full-resource-names. |
| `observationPeriod` | GoogleCloudPolicyanalyzerV1ObservationPeriod | The data observation period to build the activity. |

### `GoogleCloudPolicyanalyzerV1ObservationPeriod` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | The observation end time. The time in this timestamp is always `07:00:00Z`. |
| `startTime` | string (google-datetime) | The observation start time. The time in this timestamp is always `07:00:00Z`. |

### `GoogleCloudPolicyanalyzerV1QueryActivityResponse` fields

| Field | Type | Description |
|---|---|---|
| `activities` | `array<GoogleCloudPolicyanalyzerV1Activity>` | The set of activities that match the filter included in the request. |
| `nextPageToken` | string | If there might be more results than those appearing in this response, then `nextPageToken` is included. To get the next set of results, call this method again using the value of `nextPageToken` as `pageToken`. |

### `GoogleCloudPolicyanalyzerV1beta1Activity` fields

| Field | Type | Description |
|---|---|---|
| `activity` | `map<string, any>` | A struct of custom fields to explain the activity. |
| `activityType` | string | The type of the activity. |
| `fullResourceName` | string | The full resource name that identifies the resource. For examples of full resource names for Google Cloud services, see https://cloud.google.com/iam/help/troubleshooter/full-resource-names. |
| `observationPeriod` | GoogleCloudPolicyanalyzerV1beta1ObservationPeriod | The data observation period to build the activity. |

### `GoogleCloudPolicyanalyzerV1beta1ObservationPeriod` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | The observation end time. |
| `startTime` | string (google-datetime) | The observation start time. |

### `GoogleCloudPolicyanalyzerV1beta1QueryActivityResponse` fields

| Field | Type | Description |
|---|---|---|
| `activities` | `array<GoogleCloudPolicyanalyzerV1beta1Activity>` | The set of activities that match the filter included in the request. |
| `nextPageToken` | string | If there might be more results than those appearing in this response, then `nextPageToken` is included. To get the next set of results, call this method again using the value of `nextPageToken` as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `policyanalyzer` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/policyanalyzer.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260910) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/policyanalyzer.v1.json, v1beta1 (revision 20260910) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/policyanalyzer.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Source: https://policyanalyzer.googleapis.com/$discovery/rest?version=v1, https://policyanalyzer.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
