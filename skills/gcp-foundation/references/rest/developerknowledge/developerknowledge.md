---
source:
  - https://developerknowledge.googleapis.com/$discovery/rest?version=v1
  - https://developerknowledge.googleapis.com/$discovery/rest?version=v1alpha
---

# Developer Knowledge API REST API (developerknowledge)

## Signature / Usage

Base URL: `https://developerknowledge.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `developerknowledge.documents.batchGet`

- Versions: v1, v1alpha
- `GET https://developerknowledge.googleapis.com/v1/documents:batchGet`
- Retrieves multiple documents, each with its full Markdown content.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `BatchGetDocumentsResponse`

### `developerknowledge.documents.get`

- Versions: v1, v1alpha
- `GET https://developerknowledge.googleapis.com/v1/{+name}`
- Retrieves a single document with its full Markdown content.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Document`

### `developerknowledge.documents.searchDocumentChunks`

- Versions: v1, v1alpha
- `GET https://developerknowledge.googleapis.com/v1/documents:searchDocumentChunks`
- Searches for developer knowledge across Google's developer documentation. Returns DocumentChunks based on the user's query. There may be many chunks from the same Document. To retrieve full documents, use DeveloperKnowledge.GetDocument or DeveloperKnowledge.BatchGetDocuments with the DocumentChunk.parent returned in the SearchDocumentChunksResponse.results.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SearchDocumentChunksResponse`

### `developerknowledge.answerQuery`

- Versions: v1, v1alpha
- `POST https://developerknowledge.googleapis.com/v1:answerQuery`
- Answers a query using grounded generation.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `AnswerQueryRequest`; Response: `AnswerQueryResponse`

### Example request

Generated from the Discovery entry of `developerknowledge.documents.batchGet` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`, and required query parameters; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/documents:batchGet?names=NAMES HTTP/1.1
Host: developerknowledge.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `developerknowledge.documents.batchGet` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `names` | query | repeated string | yes | Required. Specifies the names of the documents to retrieve. A maximum of 20 documents can be retrieved in a batch. The documents are returned in the same order as the `names` in the request. Format: `documents/{uri_without_scheme}` Example: `documents/docs.cloud.google.com/storage/docs/creating-buckets` Each name must not exceed 500 characters; values longer than 500 characters will result in an `INVALID_ARGUMENT` error. |
| `view` | query | string enum | no | Optional. Specifies the DocumentView of the document. If unspecified, DeveloperKnowledge.BatchGetDocuments defaults to `DOCUMENT_VIEW_CONTENT`. Values: `DOCUMENT_VIEW_UNSPECIFIED`, `DOCUMENT_VIEW_BASIC`, `DOCUMENT_VIEW_FULL`, `DOCUMENT_VIEW_CONTENT`. |

### `developerknowledge.documents.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Specifies the name of the document to retrieve. Format: `documents/{uri_without_scheme}` Example: `documents/docs.cloud.google.com/storage/docs/creating-buckets` The name must not exceed 500 characters; values longer than 500 characters will result in an `INVALID_ARGUMENT` error. |
| `view` | query | string enum | no | Optional. Specifies the DocumentView of the document. If unspecified, DeveloperKnowledge.GetDocument defaults to `DOCUMENT_VIEW_CONTENT`. Values: `DOCUMENT_VIEW_UNSPECIFIED`, `DOCUMENT_VIEW_BASIC`, `DOCUMENT_VIEW_FULL`, `DOCUMENT_VIEW_CONTENT`. |

### `developerknowledge.documents.searchDocumentChunks` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `filter` | query | string | no | Optional. Applies a strict filter to the search results. The expression supports a subset of the syntax described at https://google.aip.dev/160. While `SearchDocumentChunks` returns DocumentChunks, the filter is applied to `DocumentChunk.document` fields. Supported fields for filtering: \* `content_length_bytes` (INTEGER): The length of the `Document.content` field in bytes. \* `data_source` (STRING): The source of the document, e.g. `docs.cloud.google.com`. See https://developers.google.com/knowledge/reference/corpus-reference for the complete list of data sources in the corpus. \* `update_time` (TIMESTAMP): The timestamp of when the document was last meaningfully updated. A meaningful update is one that changes document's markdown content or metadata. \* `uri` (STRING): The document URI, e.g. `https://docs.cloud.google.com/bigquery/docs/tables`. INTEGER fields support `=`, `<`, `<=`, `>`, and `>=` operators. STRING fields support `=` (equals) and `!=` (not equals) operators for \*\*exact match\*\* on the whole string. Partial match, prefix match, and regexp match are not supported. TIMESTAMP fields support `=`, `<`, `<=`, `>`, and `>=` operators. Timestamps must be in RFC-3339 format, e.g., `"2025-01-01T00:00:00Z"`. Note: Field names must be in `snake_case` (e.g., `data_source`). Values on the right-hand side of filtering expressions must be string literals enclosed in double quotes (e.g., `"docs.cloud.google.com"`). You can combine expressions using `AND`, `OR`, and `NOT` (or `-`) logical operators. `OR` has higher precedence than `AND`. Use parentheses for explicit precedence grouping. Examples: \* Filter by `Document.content_length_bytes`: `content_length_bytes < 50000` \* `data_source = "docs.cloud.google.com" OR data_source = "firebase.google.com"` \* `data_source != "firebase.google.com"` \* `update_time < "2024-01-01T00:00:00Z"` \* `update_time >= "2025-01-22T00:00:00Z" AND (data_source = "developer.chrome.com" OR data_source = "web.dev")` \* `uri = "https://docs.cloud.google.com/release-notes"` The `filter` string must not exceed 500 characters; values longer than 500 characters will result in an `INVALID_ARGUMENT` error. |
| `pageSize` | query | integer (int32) | no | Optional. Specifies the maximum number of results to return. The service may return fewer than this value. If unspecified, at most 5 results will be returned. The maximum value is 100; values above 100 will be coerced to 100. |
| `pageToken` | query | string | no | Optional. Contains a page token, received from a previous `SearchDocumentChunks` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`SearchDocumentChunksResponse`); pass its value as `pageToken`. |
| `query` | query | string | yes | Required. Provides the raw query string provided by the user, such as "How to create a Cloud Storage bucket?". The query must not exceed 500 characters; values longer than 500 characters will result in an `INVALID_ARGUMENT` error. |

## Notes

- Generated from the Discovery document(s) v1, v1alpha of `developerknowledge` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/developerknowledge.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260830) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/developerknowledge.v1.json, v1alpha (revision 20260830) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/developerknowledge.v1alpha.json). Resources on this page: documents, v1.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/developerknowledge/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Added to the Discovery description: the `pageToken` row of `developerknowledge.documents.searchDocumentChunks` ends with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery description does not say this. The name and the response type come from the same method in the Discovery document.
- Source: https://developerknowledge.googleapis.com/$discovery/rest?version=v1, https://developerknowledge.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
