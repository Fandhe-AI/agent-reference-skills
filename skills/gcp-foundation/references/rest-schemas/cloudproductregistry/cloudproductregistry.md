---
source: https://cloudproductregistry.googleapis.com/$discovery/rest?version=v1
---

# Cloud Product Registry API message schemas (cloudproductregistry)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/cloudproductregistry/`.

### `ListLogicalProductVariantsResponse`

- Response message for ListLogicalProductVariants.
- Version: v1

### `ListLogicalProductsResponse`

- Response message for ListLogicalProducts.
- Version: v1

### `ListProductSuitesResponse`

- Response message for ListProductSuites.
- Version: v1

### `LogicalProduct`

- Represents an independent service offering that can be provisioned by a customer.
- Version: v1

### `LogicalProductVariant`

- Represents a distinct offering derived from a primary product that retains core functionalities but offers specialized features for a specific market segment.
- Version: v1

### `LookupEntityResponse`

- Response message for LookupEntity.
- Version: v1

### `ProductSuite`

- Represents a unified grouping of products sharing a common brand and market positioning.
- Version: v1

### Shape of `ListLogicalProductVariantsResponse`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "logicalProductVariants": "array<LogicalProductVariant>",
  "nextPageToken": "string"
}
```

### Example `ListLogicalProductVariantsResponse` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "logicalProductVariants": [],
  "nextPageToken": ""
}
```

## Options / Props

### `ListLogicalProductVariantsResponse` fields

| Field | Type | Description |
|---|---|---|
| `logicalProductVariants` | `array<LogicalProductVariant>` | Matched LogicalProductVariants |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListLogicalProductsResponse` fields

| Field | Type | Description |
|---|---|---|
| `logicalProducts` | `array<LogicalProduct>` | Matched LogicalProducts |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListProductSuitesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `productSuites` | `array<ProductSuite>` | Matched ProductSuites |

### `LogicalProduct` fields

| Field | Type | Description |
|---|---|---|
| `lifecycleState` | string enum | Output only. Current Lifecycle state of the logical product. Values: `LIFECYCLE_STATE_UNSPECIFIED`, `LIFECYCLE_STATE_PUBLIC_PREVIEW`, `LIFECYCLE_STATE_PRIVATE_GA` (deprecated, see Notes), `LIFECYCLE_STATE_GA`, `LIFECYCLE_STATE_DEPRECATED`. |
| `name` | string | Identifier. The resource name of the LogicalProduct. Format: logicalProducts/{logical_product}. |
| `productSuite` | string | Product suite associated with the logical product. Format: productSuites/{product_suite}. |
| `replaced` | boolean | Output only. Indicates whether the logical product has been replaced. If `false`, the product is active. If `true`, the product has been replaced by another type, and the `replacement` field contains the resource name of that replacement. |
| `replacement` | string | Output only. The resource name of the Logical Entity that the logical product is replaced by. This field is only populated when this logical product is replaced by some other type. Eg: logicalProducts/{logical_product}/variants/{variant}, productSuites/{product_suite}, etc. |
| `title` | string | Display name of the LogicalProduct. |
| `variants` | `array<string>` | Output only. Child variant resource references. Format: logicalProducts/{logical_product}/variants/{variant} |

### `LogicalProductVariant` fields

| Field | Type | Description |
|---|---|---|
| `lifecycleState` | string enum | Output only. Current Lifecycle state of the logical product variant. Values: `LIFECYCLE_STATE_UNSPECIFIED`, `LIFECYCLE_STATE_PUBLIC_PREVIEW`, `LIFECYCLE_STATE_PRIVATE_GA` (deprecated, see Notes), `LIFECYCLE_STATE_GA`, `LIFECYCLE_STATE_DEPRECATED`. |
| `name` | string | Identifier. The resource name of the LogicalProductVariant. Format: logicalProducts/{logical_product}/variants/{variant} |
| `replaced` | boolean | Output only. Indicates whether the logical product variant has been replaced. If `false`, the variant is active. If `true`, the variant has been replaced by another type, and the `replacement` field contains the resource name of that replacement. |
| `replacement` | string | Output only. The resource name of the Logical Entity that the logical product variant is replaced by. This field is only populated when this logical product variant is replaced by some other type. Eg: logicalProducts/{logical_product}, productSuites/{product_suite}, etc. |
| `title` | string | Display name of the LogicalProductVariant. |

### `LookupEntityResponse` fields

| Field | Type | Description |
|---|---|---|
| `logicalProduct` | LogicalProduct | Matched LogicalProduct. |
| `logicalProductVariant` | LogicalProductVariant | Matched LogicalProductVariant. |
| `productSuite` | ProductSuite | Matched ProductSuite. |

### `ProductSuite` fields

| Field | Type | Description |
|---|---|---|
| `logicalProducts` | `array<string>` | Output only. LogicalProducts under this suite. Format: logicalProducts/{logical_product} |
| `name` | string | Identifier. The resource name of the ProductSuite. Format: productSuites/{product_suite} |
| `replaced` | boolean | Output only. Indicates whether the product suite has been replaced. If `false`, the product suite is active. If `true`, the product suite has been replaced by another type, and the `replacement` field contains the resource name of that replacement. |
| `replacement` | string | Output only. The resource name of the Logical Entity that the product suite is replaced by. This field is only populated when this product suite is replaced by some other type. Eg: logicalProducts/{logical_product}, logicalProducts/{logical_product}/variants/{variant}, etc. |
| `title` | string | Title of the ProductSuite. |

## Notes

- Generated from the Discovery document(s) v1 of `cloudproductregistry` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/cloudproductregistry.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260929) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudproductregistry.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` rows of `ListLogicalProductVariantsResponse`, `ListLogicalProductsResponse` and `ListProductSuitesResponse` end with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery descriptions do not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Source: https://cloudproductregistry.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
