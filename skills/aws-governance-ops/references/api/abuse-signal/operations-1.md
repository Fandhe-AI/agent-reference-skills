---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/abuse-signal/service/2026-01-12/abuse-signal-2026-01-12.json
---

# AWS Abuse Signal API operations (abuse-signal)

## Signature / Usage

Operations of `abuse-signal` (sdkId `Abuse Signal`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateAbuseReport`

- Submits a structured report. Amazon Web Services validates it and returns a report ID. A successful response confirms that Amazon Web Services received your report. It doesn't mean that Amazon Web Services has reached an outcome. Use GetAbuseReportStatus with the report ID to check the report's status and outcome.<br>This operation is idempotent within a time window. If you provide a `clientToken`, duplicate requests within 24 hours return the existing report ID. If you omit it, the service generates a token scoped to 5 minutes.<br>Important:<br>Cross-Region data residency: By submitting a report, you instruct Amazon Web Services to store it in all supported Regions (`us-east-1`, `us-west-2`, and `eu-west-2`), including across the United States and Europe. If data must remain in a single Region, do not include it in the report.
- HTTP: `POST /v1/abuse` (success 202)
- CLI: `aws abuse-signal create-abuse-report`
- boto3: `create_abuse_report` (client `abuse-signal`)
- IAM actions: `abuse:CreateAbuseReport`
- Idempotent

Request (`CreateAbuseReportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `report` | [ReportData](shapes-1.md#reportdata) | body | yes | sensitive | The abuse report data in XARF format. Provide the report under the `xarf` key. |
| `correlationId` | string | body | no | length 1..256; pattern `^[a-zA-Z0-9-_]{1,256}$` | An optional correlation ID for tracking the report in the reporter's system. The service echoes this value back in responses, and you can use it to filter reports with ListAbuseReportStatuses. |
| `clientToken` | string | body | no | length 1..128; pattern `^[\x21-\x7E]{1,128}$` | An optional, client-provided idempotency token that ensures the operation completes no more than once. If the token matches a previous request within 24 hours, the service returns the existing report ID instead of creating a new report. When you omit this token, the service automatically generates one that is scoped to a 5-minute window. |

Response (`CreateAbuseReportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reportId` | string | body | length 20..64; pattern `^[a-zA-Z0-9]{20,64}$` | The unique identifier assigned to the submitted abuse report. Use this ID with GetAbuseReportStatus to track processing. |
| `correlationId` | string | body | length 1..256; pattern `^[a-zA-Z0-9-_]{1,256}$` | The correlation ID that you provided in the request, if any. The service echoes this value back in the response. |

Errors: [`ConflictException`](shapes-1.md#conflictexception), [`SubmissionRequirementException`](shapes-1.md#submissionrequirementexception)

Example from the model (`smithy.api#examples` of `CreateAbuseReport`, lines 1001-1012 of the model file, verbatim): Submit an abuse report in X-ARF format

```json
          {
            "title": "Submit an abuse report in X-ARF format",
            "input": {
              "report": {
                "xarf": {}
              }
            },
            "output": {
              "reportId": "rpt5a8b3c2d1e4f6g7h8i9j0",
              "correlationId": "my-tracking-id-123"
            }
          }
```

### `GetAbuseReportStatus`

- Retrieves the current processing status of a previously submitted abuse report, including the status, submission timestamp, and last-update time.<br>You can poll this operation to track the report's status. `PROCESSING` confirms that Amazon Web Services received your report and is processing it. `COMPLETED` means Amazon Web Services finished resolving the report, and the response includes a `reasonCode`. The time to reach `COMPLETED` may vary and can take up to several days depending on the scope and complexity of the suspected abuse.<br>Note:<br>`COMPLETED` is the only terminal status. To wait for a report, use the `ReportProcessing` waiter, which succeeds when the report reaches `PROCESSING` or `COMPLETED`. If you poll this operation yourself, wait 1–5 seconds between calls.
- HTTP: `GET /v1/abuse/{reportId}`
- CLI: `aws abuse-signal get-abuse-report-status`
- boto3: `get_abuse_report_status` (client `abuse-signal`)
- IAM actions: `abuse:GetAbuseReportStatus`
- Read-only

Request (`GetAbuseReportStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `reportId` | string | uri | yes | length 20..64; pattern `^[a-zA-Z0-9]{20,64}$` | The unique identifier of the abuse report to retrieve status for. This is the `reportId` that is returned by CreateAbuseReport. |

Response (`GetAbuseReportStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reportId` | string | body | length 20..64; pattern `^[a-zA-Z0-9]{20,64}$` | The unique identifier of the abuse report. |
| `correlationId` | string | body | length 1..256; pattern `^[a-zA-Z0-9-_]{1,256}$` | The reporter-provided correlation ID for cross-referencing. |
| `status` | [ReportSubmissionStatus](shapes-1.md#reportsubmissionstatus) | body |  | The current processing status of the abuse report. Valid values are `QUEUED` (the report has been received and queued for processing), `PROCESSING` (the report has been received and is being processed), and `COMPLETED` (downstream resolution is finished). |
| `description` | string | body |  | A human-readable description of the current status. |
| `reasonCode` | [ReasonCode](shapes-1.md#reasoncode) | body |  | A code that explains the resolution outcome. This value is returned only after the report reaches the terminal `COMPLETED` status; it is absent while the report is `QUEUED` or `PROCESSING`. Treat an unrecognized value as opaque, because the set of reason codes is append-only. |
| `submittedAt` | timestamp | body |  | The date and time when the abuse report was submitted. |
| `lastUpdatedAt` | timestamp | body |  | The date and time when the status was last updated. |

Errors: [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetAbuseReportStatus`, lines 1092-1103 of the model file, verbatim): Get the status of a submitted report

```json
          {
            "title": "Get the status of a submitted report",
            "input": {
              "reportId": "rpt5a8b3c2d1e4f6g7h8i9j0"
            },
            "output": {
              "reportId": "rpt5a8b3c2d1e4f6g7h8i9j0",
              "status": "PROCESSING",
              "description": "Report has been successfully submitted to Trust & Safety",
              "submittedAt": "2024-01-01T00:00:00Z"
            }
          }
```

### `ListAbuseReportStatuses`

- Lists abuse report statuses for the calling account, ordered by submission time, with optional filtering and pagination.<br>Use the `correlationId` parameter to filter results by the reporter-provided correlation ID that was specified during report submission.<br>Results are paginated. Use `nextToken` to retrieve additional results.
- HTTP: `GET /v1/abusestatuses`
- CLI: `aws abuse-signal list-abuse-report-statuses`
- boto3: `list_abuse_report_statuses` (client `abuse-signal`)
- IAM actions: `abuse:ListAbuseReportStatuses`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `reports`
- Read-only

Request (`ListAbuseReportStatusesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `correlationId` | string | query `correlationId` | no | length 1..256; pattern `^[a-zA-Z0-9-_]{1,256}$` | Filters results by the reporter-provided correlation ID. |
| `nextToken` | string | query `nextToken` | no | length 1..1024; pattern `^[\x00-\x7F]+$` | The pagination token for retrieving the next page of results. Omit this parameter to return the first page of results. |
| `maxResults` | integer | query `maxResults` | no | range 1..50 | The maximum number of results to return in a single page. Valid range: 1–50. The default is 50. |

Response (`ListAbuseReportStatusesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `reports` | list<[ReportStatusListItem](shapes-1.md#reportstatuslistitem)> | body | length 0..50 | A list of abuse report status items. This list is empty when no reports are found for the calling account, or when no reports match the specified `correlationId` filter. |
| `nextToken` | string | body | length 1..1024; pattern `^[\x00-\x7F]+$` | The pagination token for the next page of results. This value is `null` when there are no more results. |

Example from the model (`smithy.api#examples` of `ListAbuseReportStatuses`, lines 1275-1287 of the model file, verbatim): List abuse report statuses

```json
          {
            "title": "List abuse report statuses",
            "input": {},
            "output": {
              "reports": [
                {
                  "reportId": "rpt5a8b3c2d1e4f6g7h8i9j0",
                  "status": "PROCESSING",
                  "description": "Submitted"
                }
              ]
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/abuse-signal/service/2026-01-12/abuse-signal-2026-01-12.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_abuse-signal.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/abuse-signal/2026-01-12/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/abuse-signal/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
