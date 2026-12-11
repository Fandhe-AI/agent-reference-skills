---
source: https://cloudidentity.googleapis.com/$discovery/rest?version=v1beta1
---

# Cloud Identity API message schemas (cloudidentity) (part 2/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/cloudidentity/`.

### `WipeDeviceUserResponse`

- Response message for wiping the user's account from the device.
- Version: v1beta1

### Shape of `WipeDeviceUserResponse`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "deviceUser": "DeviceUser"
}
```

### Example `WipeDeviceUserResponse` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "deviceUser": {}
}
```

## Options / Props

### `WipeDeviceUserResponse` fields

| Field | Type | Description |
|---|---|---|
| `deviceUser` | DeviceUser | Resultant DeviceUser object for the action. |

## Notes

- Generated from the Discovery document(s) v1beta1 of `cloudidentity` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/cloudidentity.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1beta1 (revision 20261019) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudidentity.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Source: https://cloudidentity.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
