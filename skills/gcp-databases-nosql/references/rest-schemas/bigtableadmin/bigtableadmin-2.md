---
source: https://bigtableadmin.googleapis.com/$discovery/rest?version=v2
---

# Cloud Bigtable Admin API message schemas (bigtableadmin) (part 2/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/bigtableadmin/`.

### `UpdateTableMetadata`

- Metadata type for the operation returned by UpdateTable.
- Version: v2

### Shape of `UpdateTableMetadata`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "endTime": "string (google-datetime)",
  "finishTime": "string (google-datetime)",
  "name": "string",
  "requestTime": "string (google-datetime)",
  "startTime": "string (google-datetime)"
}
```

### Example `UpdateTableMetadata` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). Deprecated fields are left out (`endTime`, `startTime`; see the table and Notes).

```json
{
  "finishTime": "2026-01-01T00:00:00Z",
  "name": "",
  "requestTime": "2026-01-01T00:00:00Z"
}
```

## Options / Props

### `UpdateTableMetadata` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | If set, the time at which this operation finished or was canceled. DEPRECATED: Use finish_time instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `finishTime` (`finish_time` in the description). |
| `finishTime` | string (google-datetime) | The time at which the operation failed or was completed successfully. |
| `name` | string | The name of the table being updated. |
| `requestTime` | string (google-datetime) | The time at which the original request was received. |
| `startTime` | string (google-datetime) | The time at which this operation started. DEPRECATED: Use request_time instead. REST JSON field name of the replacement (a separate field with its own type; see its row): `requestTime` (`request_time` in the description). |

## Notes

- Generated from the Discovery document(s) v2 of `bigtableadmin` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/bigtableadmin.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v2 (revision 20261017) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/bigtableadmin.v2.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Deprecated: `UpdateTableMetadata.endTime` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED: Use finish_time instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `finishTime` (`finish_time` in the description).
- Deprecated: `UpdateTableMetadata.startTime` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "DEPRECATED: Use request_time instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `requestTime` (`request_time` in the description).
- Source: https://bigtableadmin.googleapis.com/$discovery/rest?version=v2 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
