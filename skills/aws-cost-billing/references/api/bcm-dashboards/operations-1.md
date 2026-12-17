---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-dashboards/service/2025-08-18/bcm-dashboards-2025-08-18.json
---

# AWS Billing and Cost Management Dashboards operations (bcm-dashboards)

## Signature / Usage

Operations of `bcm-dashboards` (sdkId `BCM Dashboards`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateDashboard`

- Creates a new dashboard that can contain multiple widgets displaying cost and usage data. You can add custom widgets or use predefined widgets, arranging them in your preferred layout.
- HTTP: `POST /` with `X-Amz-Target: AWSBCMDashboardsService.CreateDashboard`
- CLI: `aws bcm-dashboards create-dashboard`
- boto3: `create_dashboard` (client `bcm-dashboards`)
- IAM actions: `bcm-dashboards:CreateDashboard`, `bcm-dashboards:TagResource`

Request (`CreateDashboardRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 2..50; pattern `^(?!.* {2})[a-zA-Z][a-zA-Z0-9 _-]{0,48}[a-zA-Z0-9_-]$` | The name of the dashboard. The name must be unique within your account. |
| `description` | string | no | length 1..200; pattern `^(?!.* {2})[ a-zA-Z0-9.,!?;:@#$%&\-_/\\]*$` | A description of the dashboard's purpose or contents. |
| `widgets` | list<[Widget](shapes-1.md#widget)> | yes | length 0..20 | An array of widget configurations that define the visualizations to be displayed in the dashboard. Each dashboard can contain up to 20 widgets. |
| `resourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | no | length 0..200 | The tags to apply to the dashboard resource for organization and management. |

Response (`CreateDashboardResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:dashboard/(\*\|[-a-z0-9]+)$` | The ARN of the newly created dashboard. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateDashboard`, lines 631-680 of the model file, verbatim): Creating a dashboard

```json
          {
            "title": "Creating a dashboard",
            "input": {
              "name": "cost-dashboards",
              "description": "Dashboard for tracking costs",
              "widgets": [
                {
                  "title": "Monthly Cost Trend",
                  "width": 4,
                  "height": 7,
                  "horizontalOffset": 0,
                  "configs": [
                    {
                      "displayConfig": {
                        "graph": {
                          "costTrend": {
                            "visualType": "LINE"
                          }
                        }
                      },
                      "queryParameters": {
                        "costAndUsage": {
                          "granularity": "MONTHLY",
                          "groupBy": [
                            {
                              "key": "SERVICE",
                              "type": "DIMENSION"
                            }
                          ],
                          "metrics": [
                            "UnblendedCost"
                          ],
                          "timeRange": {
                            "endTime": {
                              "type": "RELATIVE",
                              "value": "now"
                            },
                            "startTime": {
                              "type": "RELATIVE",
                              "value": "-9M"
                            }
                          }
                        }
                      }
                    }
                  ]
                }
              ]
            }
          }
```

### `CreateScheduledReport`

- Creates a new scheduled report for a dashboard. A scheduled report automatically generates and delivers dashboard snapshots on a recurring schedule. Reports are delivered within 15 minutes of the scheduled delivery time.
- HTTP: `POST /` with `X-Amz-Target: AWSBCMDashboardsService.CreateScheduledReport`
- CLI: `aws bcm-dashboards create-scheduled-report`
- boto3: `create_scheduled_report` (client `bcm-dashboards`)
- IAM actions: `bcm-dashboards:CreateScheduledReport`, `bcm-dashboards:TagResource`, `iam:PassRole`

Request (`CreateScheduledReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `scheduledReport` | [ScheduledReportInput](shapes-1.md#scheduledreportinput) | yes |  | The configuration for the scheduled report, including the dashboard to report on, the schedule, and the execution role that the service will use to generate the dashboard snapshot. |
| `resourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | no | length 0..200 | The tags to apply to the scheduled report resource for organization and management. |
| `clientToken` | string | no | length 1..128; pattern `^[\u0021-\u007E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`CreateScheduledReportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:scheduled-report/(\*\|[-a-z0-9]+)$` | The ARN of the newly created scheduled report. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteDashboard`

- Deletes a specified dashboard. This action cannot be undone.
- HTTP: `POST /` with `X-Amz-Target: AWSBCMDashboardsService.DeleteDashboard`
- CLI: `aws bcm-dashboards delete-dashboard`
- boto3: `delete_dashboard` (client `bcm-dashboards`)
- IAM actions: `bcm-dashboards:DeleteDashboard`

Request (`DeleteDashboardRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:dashboard/(\*\|[-a-z0-9]+)$` | The ARN of the dashboard to be deleted. |

Response (`DeleteDashboardResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:dashboard/(\*\|[-a-z0-9]+)$` | The ARN of the dashboard that was deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteDashboard`, lines 982-990 of the model file, verbatim): Deleting a dashboard

```json
          {
            "title": "Deleting a dashboard",
            "input": {
              "arn": "arn:aws:bcm-dashboards::123456789012:dashboard/abcd1234-ab12-12ab-1ab2-abcd1234efgh"
            },
            "output": {
              "arn": "arn:aws:bcm-dashboards::123456789012:dashboard/abcd1234-ab12-12ab-1ab2-abcd1234efgh"
            }
          }
```

### `DeleteScheduledReport`

- Deletes a specified scheduled report. This is an irreversible operation.
- HTTP: `POST /` with `X-Amz-Target: AWSBCMDashboardsService.DeleteScheduledReport`
- CLI: `aws bcm-dashboards delete-scheduled-report`
- boto3: `delete_scheduled_report` (client `bcm-dashboards`)
- IAM actions: `bcm-dashboards:DeleteScheduledReport`

Request (`DeleteScheduledReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:scheduled-report/(\*\|[-a-z0-9]+)$` | The ARN of the scheduled report to delete. |

Response (`DeleteScheduledReportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:scheduled-report/(\*\|[-a-z0-9]+)$` | The ARN of the scheduled report that was deleted. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ExecuteScheduledReport`

- Triggers an immediate execution of a scheduled report, outside of its regular schedule. The scheduled report must be in `ENABLED` state. Calling this operation on a `DISABLED` scheduled report returns a `ValidationException`.<br>Note:<br>If a `clientToken` is provided, the service uses it for idempotency. Requests with the same client token will not trigger a new execution within the same minute.
- HTTP: `POST /` with `X-Amz-Target: AWSBCMDashboardsService.ExecuteScheduledReport`
- CLI: `aws bcm-dashboards execute-scheduled-report`
- boto3: `execute_scheduled_report` (client `bcm-dashboards`)
- IAM actions: `bcm-dashboards:ExecuteScheduledReport`

Request (`ExecuteScheduledReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:scheduled-report/(\*\|[-a-z0-9]+)$` | The ARN of the scheduled report to execute. |
| `clientToken` | string | no | length 1..128; pattern `^[\u0021-\u007E]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `dryRun` | boolean | no |  | When set to `true`, validates the scheduled report configuration without triggering an actual execution. |

Response (`ExecuteScheduledReportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `healthStatus` | [HealthStatus](shapes-1.md#healthstatus) |  | The health status of the scheduled report after the execution request. |
| `executionTriggered` | boolean |  | Indicates whether the execution was successfully triggered. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetDashboard`

- Retrieves the configuration and metadata of a specified dashboard, including its widgets and layout settings.
- HTTP: `POST /` with `X-Amz-Target: AWSBCMDashboardsService.GetDashboard`
- CLI: `aws bcm-dashboards get-dashboard`
- boto3: `get_dashboard` (client `bcm-dashboards`)
- IAM actions: `bcm-dashboards:GetDashboard`
- Read-only

Request (`GetDashboardRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:dashboard/(\*\|[-a-z0-9]+)$` | The ARN of the dashboard to retrieve. This is required to uniquely identify the dashboard. |

Response (`GetDashboardResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:dashboard/(\*\|[-a-z0-9]+)$` | The ARN of the retrieved dashboard. |
| `name` | string | length 2..50; pattern `^(?!.* {2})[a-zA-Z][a-zA-Z0-9 _-]{0,48}[a-zA-Z0-9_-]$` | The name of the retrieved dashboard. |
| `description` | string | length 1..200; pattern `^(?!.* {2})[ a-zA-Z0-9.,!?;:@#$%&\-_/\\]*$` | The description of the retrieved dashboard. |
| `type` | [DashboardType](shapes-1.md#dashboardtype) |  | Indicates the dashboard type. |
| `widgets` | list<[Widget](shapes-1.md#widget)> | length 0..20 | An array of widget configurations that make up the dashboard. |
| `createdAt` | timestamp |  | The timestamp when the dashboard was created. |
| `updatedAt` | timestamp |  | The timestamp when the dashboard was last modified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetDashboard`, lines 1475-1531 of the model file, verbatim): Getting information about a dashboard

```json
          {
            "title": "Getting information about a dashboard",
            "input": {
              "arn": "arn:aws:bcm-dashboards::123456789012:dashboard/abcd1234-ab12-12ab-1ab2-abcd1234efgh"
            },
            "output": {
              "arn": "arn:aws:bcm-dashboards::123456789012:dashboard/abcd1234-ab12-12ab-1ab2-abcd1234efgh",
              "name": "cost-dashboards",
              "description": "Dashboard for tracking costs",
              "type": "CUSTOM",
              "createdAt": 1753741462.721,
              "updatedAt": 1753741462.721,
              "widgets": [
                {
                  "title": "Monthly Cost Trend",
                  "width": 4,
                  "height": 7,
                  "horizontalOffset": 0,
                  "configs": [
                    {
                      "displayConfig": {
                        "graph": {
                          "costTrend": {
                            "visualType": "LINE"
                          }
                        }
                      },
                      "queryParameters": {
                        "costAndUsage": {
                          "granularity": "MONTHLY",
                          "groupBy": [
                            {
                              "key": "SERVICE",
                              "type": "DIMENSION"
                            }
                          ],
                          "metrics": [
                            "UnblendedCost"
                          ],
                          "timeRange": {
                            "endTime": {
                              "type": "RELATIVE",
                              "value": "now"
                            },
                            "startTime": {
                              "type": "RELATIVE",
                              "value": "-6M"
                            }
                          }
                        }
                      }
                    }
                  ]
                }
              ]
            }
          }
```

### `GetResourcePolicy`

- Retrieves the resource-based policy attached to a dashboard, showing sharing configurations and permissions.
- HTTP: `POST /` with `X-Amz-Target: AWSBCMDashboardsService.GetResourcePolicy`
- CLI: `aws bcm-dashboards get-resource-policy`
- boto3: `get_resource_policy` (client `bcm-dashboards`)
- IAM actions: `bcm-dashboards:GetResourcePolicy`
- Read-only

Request (`GetResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:dashboard/(\*\|[-a-z0-9]+)$` | The ARN of the dashboard whose resource-based policy you want to retrieve. |

Response (`GetResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourceArn` | string | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:dashboard/(\*\|[-a-z0-9]+)$` | The ARN of the dashboard for which the resource-based policy was retrieved. |
| `policyDocument` | string | length 0..1024; pattern `^[\S\s]*$` | The JSON policy document that represents the dashboard's resource-based policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetResourcePolicy`, lines 1635-1644 of the model file, verbatim): Getting resource policy for a resource

```json
          {
            "title": "Getting resource policy for a resource",
            "input": {
              "resourceArn": "arn:aws:bcm-dashboards::123456789012:dashboard/abcd1234-ab12-12ab-1ab2-abcd1234efgh"
            },
            "output": {
              "policyDocument": "{}",
              "resourceArn": "arn:aws:bcm-dashboards::123456789012:dashboard/abcd1234-ab12-12ab-1ab2-abcd1234efgh"
            }
          }
```

### `GetScheduledReport`

- Retrieves the configuration and metadata of a specified scheduled report.
- HTTP: `POST /` with `X-Amz-Target: AWSBCMDashboardsService.GetScheduledReport`
- CLI: `aws bcm-dashboards get-scheduled-report`
- boto3: `get_scheduled_report` (client `bcm-dashboards`)
- IAM actions: `bcm-dashboards:GetScheduledReport`
- Read-only

Request (`GetScheduledReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:scheduled-report/(\*\|[-a-z0-9]+)$` | The ARN of the scheduled report to retrieve. |

Response (`GetScheduledReportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `scheduledReport` | [ScheduledReport](shapes-1.md#scheduledreport) |  | The scheduled report configuration and metadata. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListDashboards`

- Returns a list of all dashboards in your account.
- HTTP: `POST /` with `X-Amz-Target: AWSBCMDashboardsService.ListDashboards`
- CLI: `aws bcm-dashboards list-dashboards`
- boto3: `list_dashboards` (client `bcm-dashboards`)
- IAM actions: `bcm-dashboards:ListDashboards`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `dashboards`
- Read-only

Request (`ListDashboardsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no | range 1..100; model default `20` | The maximum number of results to return in a single call. The default value is 20. |
| `nextToken` | string | no | length 1..8192; pattern `^[\S\s]*$` | The token for the next page of results. Use the value returned in the previous response. |

Response (`ListDashboardsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `dashboards` | list<[DashboardReference](shapes-1.md#dashboardreference)> |  | An array of dashboard references, containing basic information about each dashboard. |
| `nextToken` | string | length 1..8192; pattern `^[\S\s]*$` | The token to use to retrieve the next page of results. Not returned if there are no more results to retrieve. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListDashboards`, lines 1934-1949 of the model file, verbatim): Listing dashboards for a user

```json
          {
            "title": "Listing dashboards for a user",
            "input": {},
            "output": {
              "dashboards": [
                {
                  "createdAt": 1753741462.721,
                  "updatedAt": 1753741462.721,
                  "arn": "arn:aws:bcm-dashboards::123456789012:dashboard/abcd1234-ab12-12ab-1ab2-abcd1234efgh",
                  "name": "monthly-cost-dashboard",
                  "description": "Dashboard for tracking monthly cost",
                  "type": "CUSTOM"
                }
              ]
            }
          }
```

### `ListScheduledReports`

- Returns a list of scheduled reports in your account.
- HTTP: `POST /` with `X-Amz-Target: AWSBCMDashboardsService.ListScheduledReports`
- CLI: `aws bcm-dashboards list-scheduled-reports`
- boto3: `list_scheduled_reports` (client `bcm-dashboards`)
- IAM actions: `bcm-dashboards:ListScheduledReports`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `scheduledReports`
- Read-only

Request (`ListScheduledReportsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1..8192; pattern `^[\S\s]*$` | The token for the next page of results. Use the value returned in the previous response. |
| `maxResults` | integer | no | range 1..100; model default `50` | The maximum number of results to return in a single call. Valid range is 1 to 100. The default value is 50. |

Response (`ListScheduledReportsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `scheduledReports` | list<[ScheduledReportSummary](shapes-1.md#scheduledreportsummary)> |  | An array of scheduled report summaries, containing basic information about each scheduled report. |
| `nextToken` | string | length 1..8192; pattern `^[\S\s]*$` | The token to use to retrieve the next page of results. Not returned if there are no more results to retrieve. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Returns a list of all tags associated with a specified dashboard resource.
- HTTP: `POST /` with `X-Amz-Target: AWSBCMDashboardsService.ListTagsForResource`
- CLI: `aws bcm-dashboards list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `bcm-dashboards`)
- IAM actions: `bcm-dashboards:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:(dashboard\|scheduled-report)/(\*\|[-a-z0-9]+)$` | The unique identifier for the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | length 0..200 | The list of tags associated with the specified dashboard resource. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 2115-2132 of the model file, verbatim): Listing tags for a resource

```json
          {
            "title": "Listing tags for a resource",
            "input": {
              "resourceArn": "arn:aws:bcm-dashboards::123456789012:dashboard/abcd1234-ab12-12ab-1ab2-abcd1234efgh"
            },
            "output": {
              "resourceTags": [
                {
                  "key": "keyOne",
                  "value": "valueOne"
                },
                {
                  "key": "keyTwo",
                  "value": "valueTwo"
                }
              ]
            }
          }
```

### `TagResource`

- Adds or updates tags for a specified dashboard resource.
- HTTP: `POST /` with `X-Amz-Target: AWSBCMDashboardsService.TagResource`
- CLI: `aws bcm-dashboards tag-resource`
- boto3: `tag_resource` (client `bcm-dashboards`)
- IAM actions: `bcm-dashboards:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:(dashboard\|scheduled-report)/(\*\|[-a-z0-9]+)$` | The unique identifier for the resource. |
| `resourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | yes | length 0..200 | The tags to add to the dashboard resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 2985-2996 of the model file, verbatim): Adding tag(s) to a resource

```json
          {
            "title": "Adding tag(s) to a resource",
            "input": {
              "resourceArn": "arn:aws:bcm-dashboards::123456789012:dashboard/abcd1234-ab12-12ab-1ab2-abcd1234efgh",
              "resourceTags": [
                {
                  "key": "keyOne",
                  "value": "valueOne"
                }
              ]
            }
          }
```

### `UntagResource`

- Removes specified tags from a dashboard resource.
- HTTP: `POST /` with `X-Amz-Target: AWSBCMDashboardsService.UntagResource`
- CLI: `aws bcm-dashboards untag-resource`
- boto3: `untag_resource` (client `bcm-dashboards`)
- IAM actions: `bcm-dashboards:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:(dashboard\|scheduled-report)/(\*\|[-a-z0-9]+)$` | The unique identifier for the resource. |
| `resourceTagKeys` | list<string> | yes | length 0..200 | The keys of the tags to remove from the dashboard resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 3096-3104 of the model file, verbatim): Removing tag(s) from a resource

```json
          {
            "title": "Removing tag(s) from a resource",
            "input": {
              "resourceArn": "arn:aws:bcm-dashboards::123456789012:dashboard/abcd1234-ab12-12ab-1ab2-abcd1234efgh",
              "resourceTagKeys": [
                "keyOne"
              ]
            }
          }
```

### `UpdateDashboard`

- Updates an existing dashboard's properties, including its name, description, and widget configurations.
- HTTP: `POST /` with `X-Amz-Target: AWSBCMDashboardsService.UpdateDashboard`
- CLI: `aws bcm-dashboards update-dashboard`
- boto3: `update_dashboard` (client `bcm-dashboards`)
- IAM actions: `bcm-dashboards:UpdateDashboard`

Request (`UpdateDashboardRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:dashboard/(\*\|[-a-z0-9]+)$` | The ARN of the dashboard to update. |
| `name` | string | yes | length 2..50; pattern `^(?!.* {2})[a-zA-Z][a-zA-Z0-9 _-]{0,48}[a-zA-Z0-9_-]$` | The new name for the dashboard. |
| `description` | string | no | length 1..200; pattern `^(?!.* {2})[ a-zA-Z0-9.,!?;:@#$%&\-_/\\]*$` | The new description for the dashboard. |
| `widgets` | list<[Widget](shapes-1.md#widget)> | no | length 0..20 | The updated array of widget configurations for the dashboard. Replaces all existing widgets. |

Response (`UpdateDashboardResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:dashboard/(\*\|[-a-z0-9]+)$` | The ARN of the updated dashboard. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateDashboard`, lines 3165-3215 of the model file, verbatim): Updating a dashboard

```json
          {
            "title": "Updating a dashboard",
            "input": {
              "arn": "arn:aws:bcm-dashboards::123456789012:dashboard/abcd1234-ab12-12ab-1ab2-abcd1234efgh",
              "name": "cost-dashboards-updated",
              "description": "Dashboard for tracking costs version 2",
              "widgets": [
                {
                  "title": "Monthly Cost Trend",
                  "width": 4,
                  "height": 7,
                  "horizontalOffset": 2,
                  "configs": [
                    {
                      "displayConfig": {
                        "graph": {
                          "costTrend": {
                            "visualType": "LINE"
                          }
                        }
                      },
                      "queryParameters": {
                        "costAndUsage": {
                          "granularity": "MONTHLY",
                          "groupBy": [
                            {
                              "key": "SERVICE",
                              "type": "DIMENSION"
                            }
                          ],
                          "metrics": [
                            "UnblendedCost"
                          ],
                          "timeRange": {
                            "endTime": {
                              "type": "RELATIVE",
                              "value": "now"
                            },
                            "startTime": {
                              "type": "RELATIVE",
                              "value": "-3M"
                            }
                          }
                        }
                      }
                    }
                  ]
                }
              ]
            }
          }
```

### `UpdateScheduledReport`

- Updates an existing scheduled report's properties, including its name, description, schedule configuration, and widget settings. Only the parameters included in the request are updated; all other properties remain unchanged.
- HTTP: `POST /` with `X-Amz-Target: AWSBCMDashboardsService.UpdateScheduledReport`
- CLI: `aws bcm-dashboards update-scheduled-report`
- boto3: `update_scheduled_report` (client `bcm-dashboards`)
- IAM actions: `bcm-dashboards:UpdateScheduledReport`, `iam:PassRole`

Request (`UpdateScheduledReportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:scheduled-report/(\*\|[-a-z0-9]+)$` | The ARN of the scheduled report to update. |
| `name` | string | no | length 2..50; pattern `^(?!.* {2})[a-zA-Z][a-zA-Z0-9 _-]{0,48}[a-zA-Z0-9_-]$` | The new name for the scheduled report. |
| `description` | string | no | length 1..200; pattern `^(?!.* {2})[ a-zA-Z0-9.,!?;:@#$%&\-_/\\]*$` | The new description for the scheduled report. |
| `dashboardArn` | string | no | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:dashboard/(\*\|[-a-z0-9]+)$` | The ARN of the dashboard to associate with the scheduled report. |
| `scheduledReportExecutionRoleArn` | string | no | length 20..2048; pattern `^arn:aws[-a-z0-9]*:iam::[0-9]{12}:role/[a-zA-Z0-9+=,.@_/-]+$` | The ARN of the IAM role that the scheduled report uses to execute. Amazon Web Services Billing and Cost Management Dashboards will assume this IAM role while executing the scheduled report. |
| `scheduleConfig` | [ScheduleConfig](shapes-1.md#scheduleconfig) | no |  | The updated schedule configuration for the report. |
| `widgetIds` | list<string> | no | length ..1 | The list of widget identifiers to include in the scheduled report. If not specified, all widgets in the dashboard are included. |
| `widgetDateRangeOverride` | [DateTimeRange](shapes-1.md#datetimerange) | no |  | The date range override to apply to widgets in the scheduled report. |
| `clearWidgetIds` | boolean | no | model default `false` | Set to true to clear existing widgetIds. |
| `clearWidgetDateRangeOverride` | boolean | no | model default `false` | Set to true to clear existing widgetDateRangeOverride. |

Response (`UpdateScheduledReportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | length 20..2048; pattern `^arn:aws[-a-z0-9]*:bcm-dashboards::[0-9]{12}:scheduled-report/(\*\|[-a-z0-9]+)$` | The ARN of the updated scheduled report. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-dashboards/service/2025-08-18/bcm-dashboards-2025-08-18.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bcm-dashboards.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/bcm-dashboards/2025-08-18/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bcm-dashboards/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
