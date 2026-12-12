---
source: https://cloudproductregistry.googleapis.com/$discovery/rest?version=v1
---

# Cloud Product Registry API REST API (cloudproductregistry)

## Signature / Usage

Base URL: `https://cloudproductregistry.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `cloudproductregistry.logicalProducts.get`

- Versions: v1
- `GET https://cloudproductregistry.googleapis.com/v1/{+name}`
- Gets details of a LogicalProduct.
- Request: —; Response: `LogicalProduct`

### `cloudproductregistry.logicalProducts.list`

- Versions: v1
- `GET https://cloudproductregistry.googleapis.com/v1/logicalProducts`
- Lists LogicalProducts matching given criteria.
- Request: —; Response: `ListLogicalProductsResponse`

### `cloudproductregistry.logicalProducts.lookupEntity`

- Versions: v1
- `GET https://cloudproductregistry.googleapis.com/v1/{+lookupUri}:lookupEntity`
- Look up entities.
- Request: —; Response: `LookupEntityResponse`

### `cloudproductregistry.logicalProducts.variants.get`

- Versions: v1
- `GET https://cloudproductregistry.googleapis.com/v1/{+name}`
- Get details of a LogicalProductVariant.
- Request: —; Response: `LogicalProductVariant`

### `cloudproductregistry.logicalProducts.variants.list`

- Versions: v1
- `GET https://cloudproductregistry.googleapis.com/v1/{+parent}/variants`
- Lists LogicalProductVariants matching given criteria.
- Request: —; Response: `ListLogicalProductVariantsResponse`

### `cloudproductregistry.logicalProducts.variants.lookupEntity`

- Versions: v1
- `GET https://cloudproductregistry.googleapis.com/v1/{+lookupUri}:lookupEntity`
- Look up entities.
- Request: —; Response: `LookupEntityResponse`

### `cloudproductregistry.productSuites.get`

- Versions: v1
- `GET https://cloudproductregistry.googleapis.com/v1/{+name}`
- Get details of a ProductSuite.
- Request: —; Response: `ProductSuite`

### `cloudproductregistry.productSuites.list`

- Versions: v1
- `GET https://cloudproductregistry.googleapis.com/v1/productSuites`
- Lists ProductSuites.
- Request: —; Response: `ListProductSuitesResponse`

### `cloudproductregistry.productSuites.lookupEntity`

- Versions: v1
- `GET https://cloudproductregistry.googleapis.com/v1/{+lookupUri}:lookupEntity`
- Look up entities.
- Request: —; Response: `LookupEntityResponse`

### Example request

Generated from the Discovery entry of `cloudproductregistry.logicalProducts.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/logicalProducts/LOGICAL_PRODUCT HTTP/1.1
Host: cloudproductregistry.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `cloudproductregistry.logicalProducts.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the LogicalProduct to retrieve. Format: logicalProducts/{logical_product}. Format for this method (from its `flatPath`): `logicalProducts/{logicalProductsId}`. |

### `cloudproductregistry.logicalProducts.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `filter` | query | string | no | Optional. The filter expression for listing logical products. Filter syntax: https://google.aip.dev/160 Supported fields: suite_id |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of logical products to return. The service may return fewer than this value. If unspecified, at most 100 logical products will be returned. The maximum value is 500; values above 500 will be coerced to 500. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListLogicalProducts` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListLogicalProducts` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListLogicalProductsResponse`); pass its value as `pageToken`. |

### `cloudproductregistry.logicalProducts.lookupEntity` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `lookupUri` | path | string | yes | Required. Entity uri to look up. Supported Formats: logicalProducts/{logical_product} logicalProducts/{logical_product}/variants/{variant} productSuites/{product_suite}. Format for this method (from its `flatPath`): `logicalProducts/{logicalProductsId}`. |

### `cloudproductregistry.logicalProducts.variants.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the LogicalProductVariant to retrieve. Format: logicalProducts/{logical_product}/variants/{variant}. Format for this method (from its `flatPath`): `logicalProducts/{logicalProductsId}/variants/{variantsId}`. |

### `cloudproductregistry.logicalProducts.variants.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Parent logical product id. Format: logicalProducts/{logical_product} |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of logical product variants to return. The service may return fewer than this value. If unspecified, at most 100 logical product variants will be returned. The maximum value is 500; values above 500 will be coerced to 500. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListLogicalProductVariants` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListLogicalProductVariants` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListLogicalProductVariantsResponse`); pass its value as `pageToken`. |

### `cloudproductregistry.logicalProducts.variants.lookupEntity` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `lookupUri` | path | string | yes | Required. Entity uri to look up. Supported Formats: logicalProducts/{logical_product} logicalProducts/{logical_product}/variants/{variant} productSuites/{product_suite}. Format for this method (from its `flatPath`): `logicalProducts/{logicalProductsId}/variants/{variantsId}`. |

### `cloudproductregistry.productSuites.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ProductSuite to retrieve. Format: productSuites/{product_suite}. Format for this method (from its `flatPath`): `productSuites/{productSuitesId}`. |

### `cloudproductregistry.productSuites.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of suites to return. The service may return fewer than this value. If unspecified, at most 100 suites will be returned. The maximum value is 500; values above 500 will be coerced to 500. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListProductSuites` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListProductSuites` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListProductSuitesResponse`); pass its value as `pageToken`. |

### `cloudproductregistry.productSuites.lookupEntity` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `lookupUri` | path | string | yes | Required. Entity uri to look up. Supported Formats: logicalProducts/{logical_product} logicalProducts/{logical_product}/variants/{variant} productSuites/{product_suite}. Format for this method (from its `flatPath`): `productSuites/{productSuitesId}`. |

## Notes

- Generated from the Discovery document(s) v1 of `cloudproductregistry` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/cloudproductregistry.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260929) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudproductregistry.v1.json). Resources on this page: logicalProducts, productSuites.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/cloudproductregistry/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Added to the Discovery description: the `pageToken` rows of `cloudproductregistry.logicalProducts.list`, `cloudproductregistry.logicalProducts.variants.list` and `cloudproductregistry.productSuites.list` end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Source: https://cloudproductregistry.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
