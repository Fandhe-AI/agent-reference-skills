---
source: https://deepreview.googleapis.com/$discovery/rest?version=v1
---

# Deep Review API REST API (deepreview)

## Signature / Usage

Base URL: `https://deepreview.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `deepreview.documents.delete`

- Versions: v1
- `DELETE https://deepreview.googleapis.com/v1/{+name}`
- Deletes a document and its stored content. If `force` is set to `true`, any associated reviews are also deleted.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/drive.file`
- Request: —; Response: `Empty`

### `deepreview.documents.estimateReviewCost`

- Versions: v1
- `POST https://deepreview.googleapis.com/v1/{+document}:estimateReviewCost`
- Estimates what a review of a document would cost on the caller's Gemini API key. The estimate comes from what past reviews with the same model, depth, and thinking level cost, adjusted to this document's size and repriced at the Gemini API's current list prices. It covers one review attempt that runs to completion, and doesn't include retries after errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/drive.file`
- Request: `EstimateReviewCostRequest`; Response: `EstimateReviewCostResponse`

### `deepreview.documents.get`

- Versions: v1
- `GET https://deepreview.googleapis.com/v1/{+name}`
- Retrieves document metadata. The returned document includes its `latest_review_summary` when a review exists.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/drive.file`
- Request: —; Response: `Document`

### `deepreview.documents.list`

- Versions: v1
- `GET https://deepreview.googleapis.com/v1/documents`
- Lists documents for the authenticated caller with cursor pagination. Each returned document includes its `latest_review_summary` when a review exists.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/drive.file`
- Request: —; Response: `ListDocumentsResponse`

### `deepreview.documents.reviews.create`

- Versions: v1
- `POST https://deepreview.googleapis.com/v1/{+parent}/reviews`
- Creates and initiates an asynchronous multi-agent review for a document. Returns a google.longrunning.Operation. When the operation completes, the `response` field contains a `Review` and the `metadata` field contains `CreateReviewMetadata`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/drive.file`
- Request: `Review`; Response: `Operation`

### `deepreview.documents.reviews.get`

- Versions: v1
- `GET https://deepreview.googleapis.com/v1/{+name}`
- Retrieves a specific review execution result.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/drive.file`
- Request: —; Response: `Review`

### `deepreview.documents.reviews.list`

- Versions: v1
- `GET https://deepreview.googleapis.com/v1/{+parent}/reviews`
- Lists all review execution runs for a document.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/drive.file`
- Request: —; Response: `ListReviewsResponse`

### `deepreview.media.download`

- Versions: v1
- `GET https://deepreview.googleapis.com/v1/{+name}:download`
- Downloads the original document content (PDF binary) using media streaming. Pass `alt=media` as a query parameter to stream the binary PDF bytes. Without `alt=media`, a JSON response is returned.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/drive.file`
- Request: —; Response: `DownloadDocumentResponse`

### `deepreview.media.upload`

- Versions: v1
- `POST https://deepreview.googleapis.com/v1/documents`
- Creates a new Document resource and ingests the manuscript using media upload or Google Drive.
- Media upload (resumable): `POST https://deepreview.googleapis.com/upload/v1/documents` with `uploadType=resumable` (starts a resumable upload session; the request that starts the session carries the `Document` JSON in its body; send the content to the session URI that the response returns); the Discovery document also lists the path `/resumable/upload/v1/documents` for this protocol
- Media upload (simple): `POST https://deepreview.googleapis.com/upload/v1/documents` with `uploadType=media` (the body is the file content only) or `uploadType=multipart` (a `multipart/related` body with the JSON metadata part followed by the content part)
- Media upload limits: accepted media types: `*/*`; maximum size: 20971520 bytes
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/drive.file`
- Request: `Document`; Response: `Document`

### `deepreview.operations.documents.reviews.get`

- Versions: v1
- `GET https://deepreview.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/drive.file`
- Request: —; Response: `Operation`

### `deepreview.getUserQuota`

- Versions: v1
- `GET https://deepreview.googleapis.com/v1/{+name}`
- Retrieves the review quota limits and sliding-window usage for the authenticated caller.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/drive.file`
- Request: —; Response: `UserQuota`

### Example request

Generated from the Discovery entry of `deepreview.documents.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/documents/DOCUMENT HTTP/1.1
Host: deepreview.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `deepreview.documents.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the document to delete. Format for this method (from its `flatPath`): `documents/{documentsId}`. |
| `allowMissing` | query | boolean | no | Optional. If set to `true`, and the document is not found, the request succeeds. |
| `force` | query | boolean | no | Optional. If set to `true`, any child resources (e.g. review resources) are also deleted. If `false` and the document has existing reviews, the request fails with `FAILED_PRECONDITION`. |

### `deepreview.documents.estimateReviewCost` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `document` | path | string | yes | Required. The document to review. Format for this method (from its `flatPath`): `documents/{documentsId}`. |

### `deepreview.documents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the document to retrieve. Format for this method (from its `flatPath`): `documents/{documentsId}`. |

### `deepreview.documents.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `filter` | query | string | no | Optional. Custom filter expressions are not currently supported; non-empty values return INVALID_ARGUMENT. |
| `orderBy` | query | string | no | Optional. Custom order_by expressions are not currently supported; non-empty values return INVALID_ARGUMENT. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of documents to return in a single page. The server may return fewer than this value. If unspecified, at most 50 documents will be returned. The maximum value is 100; values above 100 will be coerced to 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous `ListDocuments` call. In the REST JSON response the field is `nextPageToken` (`ListDocumentsResponse`); pass its value as `pageToken`. |

### `deepreview.documents.reviews.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent Document resource name where this review will be created. Format for this method (from its `flatPath`): `documents/{documentsId}`. |
| `requestId` | query | string | no | Optional. Idempotency identifier for network retry safety (AIP-155). Must be a valid UUID4 string. |
| `reviewId` | query | string | no | Optional. The ID to use for the review, which will become the final component of the review's resource name. If not provided, a unique server-generated UUID will be assigned. |

### `deepreview.documents.reviews.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the review to retrieve. Format for this method (from its `flatPath`): `documents/{documentsId}/reviews/{reviewsId}`. |

### `deepreview.documents.reviews.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent Document resource name. Format for this method (from its `flatPath`): `documents/{documentsId}`. |
| `filter` | query | string | no | Optional. Custom filter expressions are not currently supported; non-empty values return INVALID_ARGUMENT. |
| `orderBy` | query | string | no | Optional. Custom order_by expressions are not currently supported; non-empty values return INVALID_ARGUMENT. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of reviews to return in a single page. The server may return fewer than this value. If unspecified, at most 50 reviews will be returned. The maximum value is 100; values above 100 will be coerced to 100. |
| `pageToken` | query | string | no | Optional. A page token received from a previous `ListReviews` call. In the REST JSON response the field is `nextPageToken` (`ListReviewsResponse`); pass its value as `pageToken`. |

### `deepreview.media.download` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the document to download. Format for this method (from its `flatPath`): `documents/{documentsId}`. |

### `deepreview.media.upload` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `documentId` | query | string | no | Optional. The ID to use for the document, which will become the final component of the document's resource name. If not provided, a unique server-generated UUID will be assigned. |
| `requestId` | query | string | no | Optional. Idempotency identifier for network retry safety (AIP-155). Must be a valid UUID4 string. |

### `deepreview.operations.documents.reviews.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `operations/documents/{documentsId}/reviews/{reviewsId}`. |

### `deepreview.getUserQuota` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the singleton user quota to retrieve. Format for this method (from its `flatPath`): `userQuota`. |

## Notes

- Generated from the Discovery document(s) v1 of `deepreview` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/deepreview.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261030) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/deepreview.v1.json). Resources on this page: documents, media, operations, v1.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/deepreview/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Source: https://deepreview.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
