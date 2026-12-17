---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/artifact/service/2018-05-10/artifact-2018-05-10.json
---

# AWS Artifact operations (artifact)

## Signature / Usage

Operations of `artifact` (sdkId `Artifact`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateComplianceInquiry`

- Create a new compliance inquiry.
- HTTP: `POST /v1/compliance-inquiry/create` (success 202)
- CLI: `aws artifact create-compliance-inquiry`
- boto3: `create_compliance_inquiry` (client `artifact`)
- IAM actions: `artifact:CreateComplianceInquiry`, `artifact:TagResource`

Request (`CreateComplianceInquiryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | body | yes | sensitive | Title of the inquiry. |
| `inquiryContent` | [InquiryContent](shapes-1.md#inquirycontent) | body | yes | sensitive | Content for creating a compliance inquiry - either a single query or file content. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\w\-]+$` | Idempotency token for the request. |
| `supportMode` | [InquirySupportMode](shapes-1.md#inquirysupportmode) | body | no |  | Support mode for inquiry processing. Only supported for file upload mode. Defaults to AI_ONLY if not specified. |
| `tags` | map<string, string> | body | no | length ..50 | Tags to associate with the compliance inquiry resource. |

Response (`CreateComplianceInquiryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `complianceInquirySummary` | [InquirySummary](shapes-1.md#inquirysummary) | body |  | Summary information about the created compliance inquiry. |
| `tags` | map<string, string> | body | length ..50 | Tags associated with the compliance inquiry resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ExportComplianceInquiry`

- Export a compliance inquiry report.
- HTTP: `POST /v1/compliance-inquiry/export` (success 200)
- CLI: `aws artifact export-compliance-inquiry`
- boto3: `export_compliance_inquiry` (client `artifact`)
- IAM actions: `artifact:ExportComplianceInquiry`

Request (`ExportComplianceInquiryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `complianceInquiryId` | string | body | yes | pattern `^compliance-inquiry-[a-zA-Z0-9]{16}$` | Unique resource ID for the compliance inquiry. |
| `queryIdentifiers` | list<integer> | body | no |  | List of query identifiers to include in the export. |
| `includeCitations` | boolean | body | no |  | When true, include citations in the exported document. |

Response (`ExportComplianceInquiryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `documentPresignedUrl` | string | body | sensitive | Presigned S3 URL to access the exported compliance inquiry report. |
| `tags` | map<string, string> | body | length ..50 | Tags associated with the compliance inquiry resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ExportComplianceInquiry`, lines 1602-1616 of the model file, verbatim): Invoke ExportComplianceInquiry operation

```json
          {
            "title": "Invoke ExportComplianceInquiry operation",
            "documentation": "Exports a compliance inquiry report.",
            "input": {
              "complianceInquiryId": "compliance-inquiry-abcdef0123456789",
              "queryIdentifiers": [
                1,
                2
              ],
              "includeCitations": true
            },
            "output": {
              "documentPresignedUrl": "https://s3.us-east-1.amazonaws.com/artifact-bucket/export.pdf?X-Amz-Signature=example"
            }
          }
```

### `GetAccountSettings`

- Get the account settings for Artifact.
- HTTP: `GET /v1/account-settings/get` (success 200)
- CLI: `aws artifact get-account-settings`
- boto3: `get_account_settings` (client `artifact`)
- IAM actions: `artifact:GetAccountSettings`
- Read-only

Request (`GetAccountSettingsRequest`):

(no members)

Response (`GetAccountSettingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accountSettings` | [AccountSettings](shapes-1.md#accountsettings) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetAccountSettings`, lines 1769-1778 of the model file, verbatim): Invoke GetAccountSettings operation

```json
          {
            "title": "Invoke GetAccountSettings operation",
            "documentation": "Get the current account settings.",
            "input": {},
            "output": {
              "accountSettings": {
                "notificationSubscriptionStatus": "SUBSCRIBED"
              }
            }
          }
```

### `GetComplianceInquiryMetadata`

- Get the metadata for a single compliance inquiry.
- HTTP: `GET /v1/compliance-inquiry/getMetadata` (success 200)
- CLI: `aws artifact get-compliance-inquiry-metadata`
- boto3: `get_compliance_inquiry_metadata` (client `artifact`)
- IAM actions: `artifact:GetComplianceInquiryMetadata`
- Read-only

Request (`GetComplianceInquiryMetadataRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `complianceInquiryId` | string | query `complianceInquiryId` | yes | pattern `^compliance-inquiry-[a-zA-Z0-9]{16}$` | Unique resource ID for the compliance inquiry. |

Response (`GetComplianceInquiryMetadataResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `complianceInquiryDetail` | [InquiryDetail](shapes-1.md#inquirydetail) | body |  | Detailed information about the compliance inquiry. |
| `tags` | map<string, string> | body | length ..50 | Tags associated with the compliance inquiry resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetComplianceInquiryMetadata`, lines 1834-1853 of the model file, verbatim): Invoke GetComplianceInquiryMetadata operation

```json
          {
            "title": "Invoke GetComplianceInquiryMetadata operation",
            "documentation": "Gets metadata for a compliance inquiry.",
            "input": {
              "complianceInquiryId": "compliance-inquiry-abcdef0123456789"
            },
            "output": {
              "complianceInquiryDetail": {
                "arn": "arn:aws:artifact:us-east-1:123456789012:compliance-inquiry/compliance-inquiry-abcdef0123456789",
                "name": "My Compliance Inquiry",
                "id": "compliance-inquiry-abcdef0123456789",
                "status": "COMPLETED",
                "statusMessage": "Compliance inquiry processing is complete.",
                "inputSource": "TEXT",
                "createdAt": "2026-03-24T12:00:00Z",
                "updatedAt": "2026-03-24T12:05:00Z",
                "supportMode": "AI_ONLY"
              }
            }
          }
```

### `GetReport`

- Get the content for a single report.
- HTTP: `GET /v1/report/get` (success 200)
- CLI: `aws artifact get-report`
- boto3: `get_report` (client `artifact`)
- IAM actions: `artifact:GetReport`
- Read-only

Request (`GetReportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `reportId` | string | query `reportId` | yes | pattern `^report-[a-zA-Z0-9]{16}$` | Unique resource ID for the report resource. |
| `reportVersion` | long | query `reportVersion` | no | range 1.. | Version for the report resource. |
| `termToken` | string | query `termToken` | yes | length 1..256; pattern `^[a-zA-Z0-9_\-\s]*$` | Unique download token provided by GetTermForReport API. |

Response (`GetReportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `documentPresignedUrl` | string | body | length 1..10240 | Presigned S3 url to access the report content. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetReportMetadata`

- Get the metadata for a single report.
- HTTP: `GET /v1/report/getMetadata` (success 200)
- CLI: `aws artifact get-report-metadata`
- boto3: `get_report_metadata` (client `artifact`)
- IAM actions: `artifact:GetReportMetadata`
- Read-only

Request (`GetReportMetadataRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `reportId` | string | query `reportId` | yes | pattern `^report-[a-zA-Z0-9]{16}$` | Unique resource ID for the report resource. |
| `reportVersion` | long | query `reportVersion` | no | range 1.. | Version for the report resource. |

Response (`GetReportMetadataResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reportDetails` | [ReportDetail](shapes-1.md#reportdetail) | body |  | Report resource detail. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetReportMetadata`, lines 1984-2008 of the model file, verbatim): Invoke GetReportMetadata operation on the latest version of a specific report

```json
          {
            "title": "Invoke GetReportMetadata operation on the latest version of a specific report",
            "documentation": "The GetReportMetadata operation is invoked on a reportId and on a optional version.\n                        If callers do not provide a version, it will default to the report's latest version.",
            "input": {
              "reportId": "report-bqhUJF3FrQZsMJpb"
            },
            "output": {
              "reportDetails": {
                "arn": "arn:aws:artifact:us-east-1::report/report-abcdef0123456789:1",
                "category": "Artifact Category",
                "companyName": "AWS",
                "createdAt": "2022-05-27T23:17:00.343940Z",
                "description": "Description of report",
                "id": "report-abcdef0123456789",
                "name": "Name of report",
                "periodEnd": "2022-04-01T20:32:04Z",
                "periodStart": "2022-04-01T20:32:04Z",
                "productName": "Product of report",
                "series": "Artifact Series",
                "state": "PUBLISHED",
                "termArn": "arn:aws:artifact:us-east-1::term/term-abcdef0123456789:1",
                "version": 1
              }
            }
          }
```

### `GetTermForReport`

- Get the Term content associated with a single report.
- HTTP: `GET /v1/report/getTermForReport` (success 200)
- CLI: `aws artifact get-term-for-report`
- boto3: `get_term_for_report` (client `artifact`)
- IAM actions: `artifact:GetTermForReport`
- Read-only

Request (`GetTermForReportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `reportId` | string | query `reportId` | yes | pattern `^report-[a-zA-Z0-9]{16}$` | Unique resource ID for the report resource. |
| `reportVersion` | long | query `reportVersion` | no | range 1.. | Version for the report resource. |

Response (`GetTermForReportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `documentPresignedUrl` | string | body | length 1..10240 | Presigned S3 url to access the term content. |
| `termToken` | string | body |  | Unique token representing this request event. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListComplianceInquiries`

- List available compliance inquiries.
- HTTP: `GET /v1/compliance-inquiry/list` (success 200)
- CLI: `aws artifact list-compliance-inquiries`
- boto3: `list_compliance_inquiries` (client `artifact`)
- IAM actions: `artifact:ListComplianceInquiries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `complianceInquiries`
- Read-only

Request (`ListComplianceInquiriesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..300 | Maximum number of resources to return in the paginated response. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Pagination token to request the next page of resources. |

Response (`ListComplianceInquiriesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `complianceInquiries` | list<[InquirySummary](shapes-1.md#inquirysummary)> | body |  | List of compliance inquiry resources. |
| `nextToken` | string | body | length 1..2048 | Pagination token to request the next page of resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListComplianceInquiries`, lines 2555-2574 of the model file, verbatim): Invoke ListComplianceInquiries operation

```json
          {
            "title": "Invoke ListComplianceInquiries operation",
            "documentation": "Lists all compliance inquiries.",
            "input": {
              "maxResults": 10
            },
            "output": {
              "complianceInquiries": [
                {
                  "arn": "arn:aws:artifact:us-east-1:123456789012:compliance-inquiry/compliance-inquiry-abcdef0123456789",
                  "name": "My Compliance Inquiry",
                  "id": "compliance-inquiry-abcdef0123456789",
                  "status": "COMPLETED",
                  "statusMessage": "Compliance inquiry processing is complete.",
                  "inputSource": "TEXT",
                  "createdAt": "2026-03-24T12:00:00Z"
                }
              ]
            }
          }
```

### `ListComplianceInquiryQueries`

- List queries within a compliance inquiry.
- HTTP: `GET /v1/compliance-inquiry/listQueries` (success 200)
- CLI: `aws artifact list-compliance-inquiry-queries`
- boto3: `list_compliance_inquiry_queries` (client `artifact`)
- IAM actions: `artifact:ListComplianceInquiryQueries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `queries`
- Read-only

Request (`ListComplianceInquiryQueriesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `complianceInquiryId` | string | query `complianceInquiryId` | yes | pattern `^compliance-inquiry-[a-zA-Z0-9]{16}$` | Unique resource ID for the compliance inquiry. |
| `maxResults` | integer | query `maxResults` | no | range 1..300 | Maximum number of resources to return in the paginated response. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Pagination token to request the next page of resources. |

Response (`ListComplianceInquiryQueriesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `queries` | list<[QuerySummary](shapes-1.md#querysummary)> | body |  | List of compliance query summaries. |
| `nextToken` | string | body | length 1..2048 | Pagination token to request the next page of resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListComplianceInquiryQueries`, lines 2660-2687 of the model file, verbatim): Invoke ListComplianceInquiryQueries operation

```json
          {
            "title": "Invoke ListComplianceInquiryQueries operation",
            "documentation": "Lists queries within a compliance inquiry.",
            "input": {
              "complianceInquiryId": "compliance-inquiry-abcdef0123456789",
              "maxResults": 10
            },
            "output": {
              "queries": [
                {
                  "queryIdentifier": 1,
                  "query": "Is my workload compliant with SOC 2?",
                  "response": "Based on the available compliance documentation...",
                  "reviewType": "AI",
                  "citations": [
                    {
                      "sourceLabel": "SOC 2 Type II Report",
                      "sourceContent": "Relevant compliance content...",
                      "sourceLink": "https://example.com/soc2"
                    }
                  ],
                  "status": "COMPLETED",
                  "statusMessage": "Query processing is complete.",
                  "createdAt": "2026-03-24T12:00:00Z"
                }
              ]
            }
          }
```

### `ListCustomerAgreements`

- List active customer-agreements applicable to calling identity.
- HTTP: `GET /v1/customer-agreement/list` (success 200)
- CLI: `aws artifact list-customer-agreements`
- boto3: `list_customer_agreements` (client `artifact`)
- IAM actions: `artifact:ListCustomerAgreements`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `customerAgreements`
- Read-only

Request (`ListCustomerAgreementsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..300 | Maximum number of resources to return in the paginated response. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Pagination token to request the next page of resources. |

Response (`ListCustomerAgreementsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `customerAgreements` | list<[CustomerAgreementSummary](shapes-1.md#customeragreementsummary)> | body |  | List of customer-agreement resources. |
| `nextToken` | string | body | length 1..2048 | Pagination token to request the next page of resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListReportVersions`

- List available report versions for a given report.
- HTTP: `GET /v1/report/listVersions` (success 200)
- CLI: `aws artifact list-report-versions`
- boto3: `list_report_versions` (client `artifact`)
- IAM actions: `artifact:ListReportVersions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `reports`
- Read-only

Request (`ListReportVersionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `reportId` | string | query `reportId` | yes | pattern `^report-[a-zA-Z0-9]{16}$` | Unique resource ID for the report resource. |
| `maxResults` | integer | query `maxResults` | no | range 1..300 | Maximum number of resources to return in the paginated response. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Pagination token to request the next page of resources. |

Response (`ListReportVersionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reports` | list<[ReportSummary](shapes-1.md#reportsummary)> | body |  | List of report resources. |
| `nextToken` | string | body | length 1..2048 | Pagination token to request the next page of resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListReports`

- List available reports.
- HTTP: `GET /v1/report/list` (success 200)
- CLI: `aws artifact list-reports`
- boto3: `list_reports` (client `artifact`)
- IAM actions: `artifact:ListReports`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `reports`
- Read-only

Request (`ListReportsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | query `maxResults` | no | range 1..300 | Maximum number of resources to return in the paginated response. |
| `nextToken` | string | query `nextToken` | no | length 1..2048 | Pagination token to request the next page of resources. |

Response (`ListReportsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reports` | list<[ReportSummary](shapes-1.md#reportsummary)> | body |  | List of report resources. |
| `nextToken` | string | body | length 1..2048 | Pagination token to request the next page of resources. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- List tags for a resource.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws artifact list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `artifact`)
- IAM actions: `artifact:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..2048; pattern `^[^<>]*$` | The Amazon Resource Name (ARN) of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length ..50 | Tags associated with the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `PutAccountSettings`

- Put the account settings for Artifact.
- HTTP: `PUT /v1/account-settings/put` (success 200)
- CLI: `aws artifact put-account-settings`
- boto3: `put_account_settings` (client `artifact`)
- IAM actions: `artifact:PutAccountSettings`
- Idempotent

Request (`PutAccountSettingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `notificationSubscriptionStatus` | [NotificationSubscriptionStatus](shapes-1.md#notificationsubscriptionstatus) | body | no |  | Desired notification subscription status. |

Response (`PutAccountSettingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `accountSettings` | [AccountSettings](shapes-1.md#accountsettings) | body |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `PutAccountSettings`, lines 3266-3277 of the model file, verbatim): Invoke PutAccountSettings operation

```json
          {
            "title": "Invoke PutAccountSettings operation",
            "documentation": "Set the account settings.",
            "input": {
              "notificationSubscriptionStatus": "SUBSCRIBED"
            },
            "output": {
              "accountSettings": {
                "notificationSubscriptionStatus": "SUBSCRIBED"
              }
            }
          }
```

### `PutComplianceInquiryFeedback`

- Submits feedback on a compliance inquiry response.
- HTTP: `PUT /v1/compliance-inquiry/putFeedback` (success 200)
- CLI: `aws artifact put-compliance-inquiry-feedback`
- boto3: `put_compliance_inquiry_feedback` (client `artifact`)
- IAM actions: `artifact:PutComplianceInquiryFeedback`
- Idempotent

Request (`PutComplianceInquiryFeedbackRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `complianceInquiryId` | string | body | yes | pattern `^compliance-inquiry-[a-zA-Z0-9]{16}$` | The unique identifier for the compliance inquiry. |
| `queryIdentifier` | integer | body | no |  | The sequential identifier of the query to provide feedback on. |
| `rating` | [FeedbackRating](shapes-1.md#feedbackrating) | body | yes |  | The rating for the feedback. Valid values are THUMBS_UP and THUMBS_DOWN. |
| `responseRevisionId` | integer | body | no |  | The response revision ID. Use this value to prevent submitting feedback on a stale response. |
| `reasonCodes` | list<[FeedbackReasonCode](shapes-1.md#feedbackreasoncode)> | body | no |  | The reason codes that describe why you rated the response. Valid values are OTHER, PARTIAL_RESPONSE, and IRRELEVANT_RESPONSE. |
| `comment` | string | body | no | length 1..1000; pattern `^[a-zA-Z0-9\s.,;:!?'\-()/@#&+=]+$`; sensitive | An optional comment for the feedback. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\w\-]+$` | A unique, case-sensitive identifier to ensure that the operation completes no more than one time. If this token matches a previous request, the service ignores the request, but does not return an error. |

Response (`PutComplianceInquiryFeedbackResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `submittedAt` | timestamp | body |  | The timestamp when the feedback was submitted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Add tags to a resource.
- HTTP: `POST /tags/{resourceArn}` (success 204)
- CLI: `aws artifact tag-resource`
- boto3: `tag_resource` (client `artifact`)
- IAM actions: `artifact:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..2048; pattern `^[^<>]*$` | The Amazon Resource Name (ARN) of the resource. |
| `tags` | map<string, string> | body | yes | length ..50 | Tags to add to the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Remove tags from a resource.
- HTTP: `DELETE /tags/{resourceArn}` (success 204)
- CLI: `aws artifact untag-resource`
- boto3: `untag_resource` (client `artifact`)
- IAM actions: `artifact:UntagResource`
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..2048; pattern `^[^<>]*$` | The Amazon Resource Name (ARN) of the resource. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 1..50 | Tag keys to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/artifact/service/2018-05-10/artifact-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_artifact.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/artifact/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 6 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/artifact/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
