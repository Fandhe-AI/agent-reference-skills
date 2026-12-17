---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/agent-registry/service/2025-12-01/agent-registry-2025-12-01.json
---

# Agent Registry operations (agent-registry)

## Signature / Usage

Operations of `agent-registry` (sdkId `Agent Registry`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `BatchGetDiscoverableRegistryRecord`, built from the `smithy.api#http` trait; no values or body.

```http
POST /discoverable-records-batch HTTP/1.1
```

## Options / Props

### `BatchGetDiscoverableRegistryRecord`

- Retrieves multiple discoverable registry records by ID from a single registry. Records that cannot be retrieved are reported individually in the `errors` list rather than failing the entire request. For each skill record that has a skill package, the operation also returns `artifact`. It contains a short-lived download URL and a SHA-256 checksum for the package of the record's latest approved revision. If the registry can't create a download URL for a package, the whole request fails.
- HTTP: `POST /discoverable-records-batch` (success 200)
- CLI: `aws agent-registry batch-get-discoverable-registry-record`
- boto3: `batch_get_discoverable_registry_record` (client `agent-registry`)
- IAM actions: `agent-registry:GetDiscoverableRegistryRecord`
- Read-only

Request (`BatchGetDiscoverableRegistryRecordRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `entries` | list<[RegistryRecordsEntry](shapes-1.md#registryrecordsentry)> | body | yes | length 1..1 | The registry-scoped groups of record IDs to retrieve. Currently, you can specify exactly one entry. |

Response (`BatchGetDiscoverableRegistryRecordResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `registryRecords` | list<[RegistryRecordSummary](shapes-1.md#registryrecordsummary)> | body |  | The records that were successfully retrieved. Each record correlates to the request by its `recordId`. |
| `errors` | list<[BatchGetDiscoverableRegistryRecordError](shapes-1.md#batchgetdiscoverableregistryrecorderror)> | body |  | The per-record errors for records that could not be retrieved. This list is empty when all requested records were returned. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDiscoverableRegistryRecords`

- Lists the discoverable registry records in a registry. You can optionally filter and paginate the results.
- HTTP: `POST /registries/{registryId}/discoverable-records-list` (success 200)
- CLI: `aws agent-registry list-discoverable-registry-records`
- boto3: `list_discoverable_registry_records` (client `agent-registry`)
- IAM actions: `agent-registry:ListDiscoverableRegistryRecords`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `registryRecords`
- Read-only

Request (`ListDiscoverableRegistryRecordsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `registryId` | string | uri | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:agent-registry:[a-z0-9-]+:[0-9]{12}:registry/)?[a-zA-Z0-9]{12,16}$` | The identifier of the registry whose discoverable records are listed. You can provide either the full Amazon Resource Name (ARN) or the registry ID. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of records to return in a single page. Valid values are 1 through 100. |
| `nextToken` | string | body | no | length 1..4096 | The pagination token returned by a previous request. Use this value to retrieve the next page of results. |
| `filters` | list<[RegistryRecordFilter](shapes-1.md#registryrecordfilter)> | body | no | length ..10 | The filters to apply to the discoverable registry record list. |

Response (`ListDiscoverableRegistryRecordsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `registryRecords` | list<[DiscoverableRegistryRecordSummary](shapes-1.md#discoverableregistryrecordsummary)> | body |  | The page of discoverable registry record summaries. |
| `nextToken` | string | body |  | The pagination token to pass to a subsequent request to retrieve the next page of results. This field is absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `SearchDiscoverableRegistryRecords`

- Searches the discoverable registry records in a registry using a natural language query. Returns metadata for the matching records ordered by relevance.<br>Returns at most 1000 results across all pages when `searchType` is `KEYWORD`, and at most 20 results when it is `HYBRID` or `SEMANTIC`. To retrieve more records, refine the query or filters, or use `ListDiscoverableRegistryRecords` to list every record.
- HTTP: `POST /discoverable-records-search` (success 200)
- CLI: `aws agent-registry search-discoverable-registry-records`
- boto3: `search_discoverable_registry_records` (client `agent-registry`)
- IAM actions: `agent-registry:SearchDiscoverableRegistryRecords`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `registryRecords`
- Read-only

Request (`SearchDiscoverableRegistryRecordsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `searchQuery` | string | body | yes | length 0..256; sensitive | The natural language query to search for matching registry records. If you specify an empty string, the operation returns the records that match the `filters`, most recently updated first, up to the result limit for the `searchType`. |
| `registryIds` | list<string> | body | yes | length 1..1 | The registry identifiers to search within. Currently, you must specify exactly one registry identifier. You can provide either the full Amazon Web Services Resource Name (ARN) or the registry ID. |
| `maxResults` | integer | body | no | range 1..50; model default `10` | The maximum number of results to return in one page. Valid values are 1 through 50 when `searchType` is `KEYWORD`, and 1 through 20 when it is `HYBRID` or `SEMANTIC`. The default value is 10. |
| `filters` | document | body | no | sensitive | An optional structured JSON metadata filter that narrows the search results. Supports the field-level operators `$eq`, `$ne`, and `$in`, and the logical operators `$and` and `$or` on filterable fields.<br>Specifies additional filtering on custom metadata fields using the `customMetadata.{key}` prefix. For example, to filter by a custom metadata field: `{"customMetadata.environment": {"$eq": "production"}}`. For a Boolean field, you can also use a native JSON boolean value, for example: `{"customMetadata.requiresApproval": {"$eq": true}}`. |
| `searchType` | [SearchType](shapes-1.md#searchtype) | body | no |  | Specifies how the service ranks registry records against the search query. If you omit this parameter, the service uses `HYBRID` in Amazon Web Services Regions that support semantic search and `KEYWORD` in Regions that do not. The response reports the search type that the service used. Valid values are the following:<br>- `KEYWORD` – Ranks records by keyword match between the query terms and the record name, description, descriptors, and custom metadata text values. Available in every Amazon Web Services Region.<br>- `SEMANTIC` – Ranks records by semantic similarity to the query and returns the most similar records, up to `maxResults`, even when none of them closely matches the query.<br>- `HYBRID` – Combines keyword ranking and semantic ranking.<br>`HYBRID` and `SEMANTIC` are available in a limited number of Regions. If you specify either one in a Region that does not support semantic search, the request fails with a `ValidationException` that has the reason `UnsupportedInRegion`. |
| `nextToken` | string | body | no | length 1..4096 | The pagination token from a previous response. Use it to retrieve the next page of results, and send the same `searchQuery`, `registryIds`, `filters`, and `searchType` that you used for the first page. If any of them differ, the request fails with a `ValidationException`. A pagination token expires 15 minutes after the service returns the first page. |

Response (`SearchDiscoverableRegistryRecordsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `registryRecords` | list<[RegistryRecordSummary](shapes-1.md#registryrecordsummary)> | body |  | The registry records that match the search query, ordered by relevance. A page can contain fewer than `maxResults` records, or none, even when the response includes a `nextToken`. To retrieve every result, continue until the response has no `nextToken`. |
| `searchType` | [SearchType](shapes-1.md#searchtype) | body |  | Specifies the search type that the service used to rank the returned records. If you omitted `searchType` in the request, this is the default for the Amazon Web Services Region: `HYBRID` where semantic search is supported, and `KEYWORD` elsewhere. |
| `nextToken` | string | body |  | The pagination token to pass to a subsequent request to retrieve the next page of results. This field is absent when there are no more results, or when the search has returned the maximum number of results for its search type. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/agent-registry/service/2025-12-01/agent-registry-2025-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_agent-registry.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/agent-registry/2025-12-01/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/agent-registry/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
