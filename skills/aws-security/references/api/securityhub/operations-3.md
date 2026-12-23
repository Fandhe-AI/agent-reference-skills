---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json
---

# AWS SecurityHub operations (securityhub) (part 3/5)

## Signature / Usage

Operations of `securityhub` (sdkId `SecurityHub`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `GetExportJobV2`

- Returns the details of a single findings export job, including its current `Status`, the `Destination` it writes to, the `OutputConfiguration` it was started with, and its `StartedAt` and `EndedAt` timestamps. Use this operation to poll an export job that you started with `StartExportJobV2` until it reaches a terminal state (`SUCCEEDED`, `FAILED`, or `CANCELLED`).<br>If the job failed, the response includes a `FailureCode` and `FailureMessage` that describe the reason. Input values such as `Scopes` and `Filters` are echoed back as they were submitted, with relative date ranges returned unresolved. If no export job matches the `ExportJobId` that you provide, this operation returns a `ResourceNotFoundException`.
- HTTP: `GET /exportjobsv2/{ExportJobId}` (success 200)
- CLI: `aws securityhub get-export-job-v2`
- boto3: `get_export_job_v2` (client `securityhub`)
- IAM actions: `securityhub:GetExportJobV2`
- Read-only

Request (`GetExportJobV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ExportJobId` | string | uri | yes | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the export job to retrieve. This is the value returned by `StartExportJobV2`. |

Response (`GetExportJobV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ExportJobId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier of the export job. |
| `Name` | string | body | length 1..256 | The user-provided name of the export job, if one was specified when the job was started. |
| `Status` | [ExportStatus](shapes-5.md#exportstatus) | body |  | The current state of the export job. |
| `DataType` | [ExportDataType](shapes-5.md#exportdatatype) | body |  | The category of data that the export job produces. |
| `OutputConfiguration` | [ExportOutput](shapes-8.md#exportoutput) | body |  | The output configuration that the export job was started with, including the format and any filters or selected fields. |
| `Scopes` | [ExportScopes](shapes-5.md#exportscopes) | body |  | The organization scopes that the export job was started with, echoed verbatim. This parameter is absent if the caller didn't supply `Scopes`. It contains only the organization or organizational unit (OU) identifiers that the caller submitted; it never contains resolved member-account identifiers. |
| `Destination` | [ExportDestination](shapes-7.md#exportdestination) | body |  | The destination that the export job writes to. |
| `FailureCode` | [ExportFailureCode](shapes-5.md#exportfailurecode) | body |  | A code that classifies why the export job failed. Present only when `Status` is `FAILED`. |
| `FailureMessage` | string | body | pattern `\S` | A human-readable message that provides more detail about why the export job failed. Present only when `Status` is `FAILED`. |
| `StartedAt` | timestamp | body |  | The time when the export job was created.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `EndedAt` | timestamp | body |  | The time when the export job reached a terminal state (`SUCCEEDED`, `FAILED`, or `CANCELLED`). This parameter is absent while the job is `RUNNING`.<br>For more information about the validation and formatting of timestamp fields in Security Hub, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

Example from the model (`smithy.api#examples` of `GetExportJobV2`, lines 32697-32750 of the model file, verbatim): Example – Getting the details of a failed export job

```json
          {
            "title": "Example \u2013 Getting the details of a failed export job",
            "documentation": "The following example retrieves an export job that failed because Security Hub couldn't write to the destination. The FailureCode and FailureMessage explain the cause.",
            "input": {
              "ExportJobId": "f6e5d4c3b2a1"
            },
            "output": {
              "ExportJobId": "f6e5d4c3b2a1",
              "Status": "FAILED",
              "DataType": "FINDINGS",
              "OutputConfiguration": {
                "Findings": {
                  "Format": "OCSF_JSON",
                  "Filters": {
                    "CompositeOperator": "AND",
                    "CompositeFilters": [
                      {
                        "Operator": "AND",
                        "DateFilters": [
                          {
                            "FieldName": "finding_info.last_seen_time_dt",
                            "Filter": {
                              "DateRange": {
                                "Value": 30,
                                "Unit": "DAYS",
                                "Comparison": "WITHIN"
                              }
                            }
                          }
                        ]
                      }
                    ]
                  }
                }
              },
              "Scopes": {
                "AwsOrganizations": [
                  {
                    "OrganizationalUnitId": "ou-1234-a1b2c3d4"
                  }
                ]
              },
              "Destination": {
                "S3": {
                  "BucketArn": "arn:aws:s3:::amzn-s3-demo-bucket",
                  "KmsKeyArn": "arn:aws:kms:aa-example-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"
                }
              },
              "FailureCode": "ACCESS_DENIED",
              "FailureMessage": "Security Hub could not write to the destination bucket. Verify the bucket policy and KMS key policy.",
              "StartedAt": "2026-03-27T18:04:11Z",
              "EndedAt": "2026-03-27T18:05:03Z"
            }
          },
```

Example from the model (`smithy.api#examples` of `GetExportJobV2`, lines 32751-32808 of the model file, verbatim): Example – Getting the details of a completed export job

```json
          {
            "title": "Example \u2013 Getting the details of a completed export job",
            "documentation": "The following example retrieves an export job that has finished successfully. The output is available in the destination bucket.",
            "input": {
              "ExportJobId": "a1b2c3d4e5f6"
            },
            "output": {
              "ExportJobId": "a1b2c3d4e5f6",
              "Name": "quarterly-critical-findings",
              "Status": "SUCCEEDED",
              "DataType": "FINDINGS",
              "OutputConfiguration": {
                "Findings": {
                  "Format": "CSV",
                  "SelectedFields": [
                    "finding_info.title",
                    "severity",
                    "status",
                    "cloud.account.uid",
                    "resources.uid"
                  ],
                  "Filters": {
                    "CompositeOperator": "AND",
                    "CompositeFilters": [
                      {
                        "Operator": "AND",
                        "StringFilters": [
                          {
                            "FieldName": "severity",
                            "Filter": {
                              "Value": "Critical",
                              "Comparison": "EQUALS"
                            }
                          },
                          {
                            "FieldName": "status",
                            "Filter": {
                              "Value": "New",
                              "Comparison": "EQUALS"
                            }
                          }
                        ]
                      }
                    ]
                  }
                }
              },
              "Destination": {
                "S3": {
                  "BucketArn": "arn:aws:s3:::amzn-s3-demo-bucket",
                  "KmsKeyArn": "arn:aws:kms:aa-example-1:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
                  "ObjectPrefix": "security-hub-exports/2026-Q1"
                }
              },
              "StartedAt": "2026-03-27T18:04:11Z",
              "EndedAt": "2026-03-27T18:09:52Z"
            }
          }
```

### `GetFindingAggregator`

- Note:<br>The aggregation Region is now called the home Region.<br>Returns the current configuration in the calling account for cross-Region aggregation. A finding aggregator is a resource that establishes the home Region and any linked Regions.
- HTTP: `GET /findingAggregator/get/{FindingAggregatorArn+}` (success 200)
- CLI: `aws securityhub get-finding-aggregator`
- boto3: `get_finding_aggregator` (client `securityhub`)
- IAM actions: `securityhub:GetFindingAggregator`

Request (`GetFindingAggregatorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FindingAggregatorArn` | string | uri | yes | pattern `\S` | The ARN of the finding aggregator to return details for. To obtain the ARN, use `ListFindingAggregators`. |

Response (`GetFindingAggregatorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FindingAggregatorArn` | string | body | pattern `\S` | The ARN of the finding aggregator. |
| `FindingAggregationRegion` | string | body | pattern `\S` | The home Region. Findings generated in linked Regions are replicated and sent to the home Region. |
| `RegionLinkingMode` | string | body | pattern `\S` | Indicates whether to link all Regions, all Regions except for a list of excluded Regions, or a list of included Regions. |
| `Regions` | list<string> | body |  | The list of excluded Regions or included Regions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetFindingAggregator`, lines 32949-32964 of the model file, verbatim): To get cross-Region aggregation details

```json
          {
            "title": "To get cross-Region aggregation details",
            "documentation": "The following example returns cross-Region aggregation details for the requesting account. ",
            "input": {
              "FindingAggregatorArn": "arn:aws:securityhub:us-east-1:123456789012:finding-aggregator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            },
            "output": {
              "FindingAggregatorArn": "arn:aws:securityhub:us-east-1:123456789012:finding-aggregator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
              "FindingAggregationRegion": "us-east-1",
              "RegionLinkingMode": "SPECIFIED_REGIONS",
              "Regions": [
                "us-west-1",
                "us-west-2"
              ]
            }
          }
```

### `GetFindingHistory`

- Returns the history of a Security Hub CSPM finding. The history includes changes made to any fields in the Amazon Web Services Security Finding Format (ASFF) except top-level timestamp fields, such as the `CreatedAt` and `UpdatedAt` fields.<br>This operation might return fewer results than the maximum number of results (`MaxResults`) specified in a request, even when more results are available. If this occurs, the response includes a `NextToken` value, which you should use to retrieve the next set of results in the response. The presence of a `NextToken` value in a response doesn't necessarily indicate that the results are incomplete. However, you should continue to specify a `NextToken` value until you receive a response that doesn't include this value.
- HTTP: `POST /findingHistory/get` (success 200)
- CLI: `aws securityhub get-finding-history`
- boto3: `get_finding_history` (client `securityhub`)
- IAM actions: `securityhub:GetFindingHistory`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Records`, pageSize `MaxResults`

Request (`GetFindingHistoryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `FindingIdentifier` | [AwsSecurityFindingIdentifier](shapes-5.md#awssecurityfindingidentifier) | body | yes |  |  |
| `StartTime` | timestamp | body | no |  | A timestamp that indicates the start time of the requested finding history.<br>If you provide values for both `StartTime` and `EndTime`, Security Hub CSPM returns finding history for the specified time period. If you provide a value for `StartTime` but not for `EndTime`, Security Hub CSPM returns finding history from the `StartTime` to the time at which the API is called. If you provide a value for `EndTime` but not for `StartTime`, Security Hub CSPM returns finding history from the [CreatedAt](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_AwsSecurityFindingFilters.html#securityhub-Type-AwsSecurityFindingFilters-CreatedAt) timestamp of the finding to the `EndTime`. If you provide neither `StartTime` nor `EndTime`, Security Hub CSPM returns finding history from the `CreatedAt` timestamp of the finding to the time at which the API is called. In all of these scenarios, the response is limited to 100 results.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `EndTime` | timestamp | body | no |  | An ISO 8601-formatted timestamp that indicates the end time of the requested finding history.<br>If you provide values for both `StartTime` and `EndTime`, Security Hub CSPM returns finding history for the specified time period. If you provide a value for `StartTime` but not for `EndTime`, Security Hub CSPM returns finding history from the `StartTime` to the time at which the API is called. If you provide a value for `EndTime` but not for `StartTime`, Security Hub CSPM returns finding history from the [CreatedAt](https://docs.aws.amazon.com/securityhub/1.0/APIReference/API_AwsSecurityFindingFilters.html#securityhub-Type-AwsSecurityFindingFilters-CreatedAt) timestamp of the finding to the `EndTime`. If you provide neither `StartTime` nor `EndTime`, Security Hub CSPM returns finding history from the `CreatedAt` timestamp of the finding to the time at which the API is called. In all of these scenarios, the response is limited to 100 results.<br>For more information about the validation and formatting of timestamp fields in Security Hub CSPM, see [Timestamps](https://docs.aws.amazon.com/securityhub/1.0/APIReference/Welcome.html#timestamps). |
| `NextToken` | string | body | no |  | A token for pagination purposes. Provide `NULL` as the initial value. In subsequent requests, provide the token included in the response to get up to an additional 100 results of finding history. If you don’t provide `NextToken`, Security Hub CSPM returns up to 100 results of finding history for each request. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to be returned. If you don’t provide it, Security Hub CSPM returns up to 100 results of finding history. |

Response (`GetFindingHistoryResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Records` | list<[FindingHistoryRecord](shapes-5.md#findinghistoryrecord)> | body |  | A list of events that altered the specified finding during the specified time period. |
| `NextToken` | string | body |  | A token for pagination purposes. Provide this token in the subsequent request to `GetFindingsHistory` to get up to an additional 100 results of history for the same finding that you specified in your initial request. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

### `GetFindingStatisticsV2`

- Returns aggregated statistical data about findings.<br>You can use the `Scopes` parameter to define the data boundary for the query. Currently, `Scopes` supports `AwsOrganizations`, which lets you aggregate findings from your entire organization or from specific organizational units. Only the delegated administrator account can use `Scopes`.<br>`GetFindingStatisticsV2` uses `securityhub:GetAdhocInsightResults` in the `Action` element of an IAM policy statement. You must have permission to perform the `securityhub:GetAdhocInsightResults` action.
- HTTP: `POST /findingsv2/statistics` (success 200)
- CLI: `aws securityhub get-finding-statistics-v2`
- boto3: `get_finding_statistics_v2` (client `securityhub`)
- IAM actions: `securityhub:GetAdhocInsightResults`

Request (`GetFindingStatisticsV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupByRules` | list<[GroupByRule](shapes-8.md#groupbyrule)> | body | yes |  | Specifies how security findings should be aggregated and organized in the statistical analysis. It can accept up to 5 `groupBy` fields in a single call. |
| `Scopes` | [FindingScopes](shapes-5.md#findingscopes) | body | no |  | Limits the results to findings from specific organizational units or from the delegated administrator's organization. Only the delegated administrator account can use this parameter. Other accounts receive an `AccessDeniedException`.<br>This parameter is optional. If you omit it, the delegated administrator sees statistics from all accounts across the entire organization. Other accounts see only statistics for their own findings.<br>You can specify up to 10 entries in `Scopes.AwsOrganizations`. If multiple entries are specified, the entries are combined using OR logic. |
| `SortOrder` | [SortOrder](shapes-7.md#sortorder) | body | no |  | Orders the aggregation count in descending or ascending order. Descending order is the default. |
| `MaxStatisticResults` | integer | body | no | range 1..400 | The maximum number of results to be returned. |

Response (`GetFindingStatisticsV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GroupByResults` | list<[GroupByResult](shapes-6.md#groupbyresult)> | body |  | Aggregated statistics about security findings based on specified grouping criteria. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`OrganizationalUnitNotFoundException`](shapes-6.md#organizationalunitnotfoundexception), [`OrganizationNotFoundException`](shapes-6.md#organizationnotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `GetFindings`

- Returns a list of findings that match the specified criteria.<br>If cross-Region aggregation is enabled, then when you call `GetFindings` from the home Region, the results include all of the matching findings from both the home Region and linked Regions.
- HTTP: `POST /findings` (success 200)
- CLI: `aws securityhub get-findings`
- boto3: `get_findings` (client `securityhub`)
- IAM actions: `securityhub:GetFindings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Findings`, pageSize `MaxResults`

Request (`GetFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | [AwsSecurityFindingFilters](shapes-8.md#awssecurityfindingfilters) | body | no |  | The finding attributes used to define a condition to filter the returned findings.<br>You can filter by up to 10 finding attributes. For each attribute, you can provide up to 20 filter values.<br>Note that in the available filter fields, `WorkflowState` is deprecated. To search for a finding based on its workflow status, use `WorkflowStatus`. |
| `SortCriteria` | list<[SortCriterion](shapes-7.md#sortcriterion)> | body | no |  | The finding attributes used to sort the list of returned findings. |
| `NextToken` | string | body | no |  | The token that is required for pagination. On your first call to the `GetFindings` operation, set the value of this parameter to `NULL`.<br>For subsequent calls to the operation, to continue listing data, set the value of this parameter to the value returned from the previous response. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of findings to return. |

Response (`GetFindingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Findings` | list<[AwsSecurityFinding](shapes-9.md#awssecurityfinding)> | body |  | The findings that matched the filters specified in the request. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `GetFindings`, lines 33230-33334 of the model file, verbatim): To get a list of findings

```json
          {
            "title": "To get a list of findings",
            "documentation": "The following example returns a filtered and sorted list of Security Hub findings.",
            "input": {
              "Filters": {
                "AwsAccountId": [
                  {
                    "Value": "123456789012",
                    "Comparison": "PREFIX"
                  }
                ]
              },
              "MaxResults": 1
            },
            "output": {
              "Findings": [
                {
                  "SchemaVersion": "2018-10-08",
                  "Id": "arn:aws:securityhub:us-east-2:123456789012:security-control/CloudTrail.2/finding/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "ProductArn": "arn:aws:securityhub:us-east-2::product/aws/securityhub",
                  "ProductName": "Security Hub",
                  "CompanyName": "AWS",
                  "Region": "us-east-2",
                  "GeneratorId": "security-control/CloudTrail.2",
                  "AwsAccountId": "123456789012",
                  "Types": [
                    "Software and Configuration Checks/Industry and Regulatory Standards"
                  ],
                  "FirstObservedAt": "2022-10-06T02:18:23.076Z",
                  "LastObservedAt": "2022-10-28T16:10:06.956Z",
                  "CreatedAt": "2022-10-06T02:18:23.076Z",
                  "UpdatedAt": "2022-10-28T16:10:00.093Z",
                  "Severity": {
                    "Label": "MEDIUM",
                    "Normalized": 40,
                    "Original": "MEDIUM"
                  },
                  "Title": "CloudTrail should have encryption at-rest enabled",
                  "Description": "This AWS control checks whether AWS CloudTrail is configured to use the server side encryption (SSE) AWS Key Management Service (AWS KMS) customer master key (CMK) encryption. The check will pass if the KmsKeyId is defined.",
                  "Remediation": {
                    "Recommendation": {
                      "Text": "For directions on how to correct this issue, consult the AWS Security Hub controls documentation.",
                      "Url": "https://docs.aws.amazon.com/console/securityhub/CloudTrail.2/remediation"
                    }
                  },
                  "ProductFields": {
                    "RelatedAWSResources:0/name": "securityhub-cloud-trail-encryption-enabled-fe95bf3f",
                    "RelatedAWSResources:0/type": "AWS::Config::ConfigRule",
                    "aws/securityhub/ProductName": "Security Hub",
                    "aws/securityhub/CompanyName": "AWS",
                    "Resources:0/Id": "arn:aws:cloudtrail:us-east-2:123456789012:trail/AWSMacieTrail-DO-NOT-EDIT",
                    "aws/securityhub/FindingId": "arn:aws:securityhub:us-east-2::product/aws/securityhub/arn:aws:securityhub:us-east-2:123456789012:security-control/CloudTrail.2/finding/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
                  },
                  "Resources": [
                    {
                      "Type": "AwsCloudTrailTrail",
                      "Id": "arn:aws:cloudtrail:us-east-2:123456789012:trail/AWSMacieTrail-DO-NOT-EDIT",
                      "Partition": "aws",
                      "Region": "us-east-2"
                    }
                  ],
                  "Compliance": {
                    "Status": "FAILED",
                    "RelatedRequirements": [
                      "PCI DSS v3.2.1/3.4",
                      "CIS AWS Foundations Benchmark v1.2.0/2.7",
                      "CIS AWS Foundations Benchmark v1.4.0/3.7"
                    ],
                    "SecurityControlId": "CloudTrail.2",
                    "AssociatedStandards": [
                      {
                        "StandardsId": "standards/aws-foundational-security-best-practices/v/1.0.0"
                      },
                      {
                        "StandardsId": "standards/pci-dss/v/3.2.1"
                      },
                      {
                        "StandardsId": "ruleset/cis-aws-foundations-benchmark/v/1.2.0"
                      },
                      {
                        "StandardsId": "standards/cis-aws-foundations-benchmark/v/1.4.0"
                      },
                      {
                        "StandardsId": "standards/service-managed-aws-control-tower/v/1.0.0"
                      }
                    ]
                  },
                  "WorkflowState": "NEW",
                  "Workflow": {
                    "Status": "NEW"
                  },
                  "RecordState": "ACTIVE",
                  "FindingProviderFields": {
                    "Severity": {
                      "Label": "MEDIUM",
                      "Original": "MEDIUM"
                    },
                    "Types": [
                      "Software and Configuration Checks/Industry and Regulatory Standards"
                    ]
                  }
                }
              ]
            }
          }
```

### `GetFindingsTrendsV2`

- Returns findings trend data based on the specified criteria. This operation helps you analyze patterns and changes in findings over time.
- HTTP: `POST /findingsTrendsv2` (success 200)
- CLI: `aws securityhub get-findings-trends-v2`
- boto3: `get_findings_trends_v2` (client `securityhub`)
- IAM actions: `securityhub:GetFindingsTrendsV2`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TrendsMetrics`, pageSize `MaxResults`

Request (`GetFindingsTrendsV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | [FindingsTrendsFilters](shapes-8.md#findingstrendsfilters) | body | no |  | The filters to apply to the findings trend data. |
| `StartTime` | timestamp | body | yes |  | The starting timestamp for the time period to analyze findings trends, in ISO 8601 format. |
| `EndTime` | timestamp | body | yes |  | The ending timestamp for the time period to analyze findings trends, in ISO 8601 format. |
| `NextToken` | string | body | no |  | The token to use for paginating results. This value is returned in the response if more results are available. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of trend data points to return in a single response. |

Response (`GetFindingsTrendsV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Granularity` | [GranularityField](shapes-6.md#granularityfield) | body |  | The time interval granularity for the returned trend data. |
| `TrendsMetrics` | list<[TrendsMetricsResult](shapes-8.md#trendsmetricsresult)> | body |  | The collection of time-series trend metrics, including counts of findings by severity across the specified time period. |
| `NextToken` | string | body |  | The token to use for retrieving the next page of results, if more trend data is available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `GetFindingsV2`

- Returns a list of findings that match the specified criteria.<br>You can use the `Scopes` parameter to define the data boundary for the query. Currently, `Scopes` supports `AwsOrganizations`, which lets you retrieve findings from your entire organization or from specific organizational units. Only the delegated administrator account can use `Scopes`.<br>You can use the `Filters` parameter to refine results based on finding attributes. You can use `Scopes` and `Filters` independently or together. When both are provided, `Scopes` narrows the data set first, and then `Filters` refines results within that scoped data set.<br>`GetFindings` and `GetFindingsV2` both use `securityhub:GetFindings` in the `Action` element of an IAM policy statement. You must have permission to perform the `securityhub:GetFindings` action.
- HTTP: `POST /findingsv2` (success 200)
- CLI: `aws securityhub get-findings-v2`
- boto3: `get_findings_v2` (client `securityhub`)
- IAM actions: `securityhub:GetFindings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Findings`, pageSize `MaxResults`

Request (`GetFindingsV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | [OcsfFindingFilters](shapes-8.md#ocsffindingfilters) | body | no |  | The finding attributes used to define a condition to filter the returned OCSF findings. You can filter up to 10 composite filters. For each filter type inside of a composite filter, you can provide up to 20 filters. |
| `Scopes` | [FindingScopes](shapes-5.md#findingscopes) | body | no |  | Limits the results to findings from specific organizational units or from the delegated administrator's organization. Only the delegated administrator account can use this parameter. Other accounts receive an `AccessDeniedException`.<br>This parameter is optional. If you omit it, the delegated administrator sees findings from all accounts across the entire organization. Other accounts see only their own findings.<br>You can specify up to 10 entries in `Scopes.AwsOrganizations`. If multiple entries are specified, the entries are combined using OR logic. |
| `SortCriteria` | list<[SortCriterion](shapes-7.md#sortcriterion)> | body | no |  | The finding attributes used to sort the list of returned findings. |
| `NextToken` | string | body | no |  | The token required for pagination. On your first call, set the value of this parameter to `NULL`. For subsequent calls, to continue listing data, set the value of this parameter to the value returned in the previous response. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return. |

Response (`GetFindingsV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Findings` | list<document> | body |  | An array of security findings returned by the operation. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. Otherwise, this parameter is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`OrganizationalUnitNotFoundException`](shapes-6.md#organizationalunitnotfoundexception), [`OrganizationNotFoundException`](shapes-6.md#organizationnotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `GetInsightResults`

- Lists the results of the Security Hub CSPM insight specified by the insight ARN.
- HTTP: `GET /insights/results/{InsightArn+}` (success 200)
- CLI: `aws securityhub get-insight-results`
- boto3: `get_insight_results` (client `securityhub`)
- IAM actions: `securityhub:GetInsightResults`

Request (`GetInsightResultsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InsightArn` | string | uri | yes | pattern `\S` | The ARN of the insight for which to return results. |

Response (`GetInsightResultsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InsightResults` | [InsightResults](shapes-6.md#insightresults) | body |  | The insight results returned by the operation. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetInsightResults`, lines 33644-33666 of the model file, verbatim): To get the results of a Security Hub insight

```json
          {
            "title": "To get the results of a Security Hub insight",
            "documentation": "The following example returns the results of the Security Hub insight specified by the insight ARN.",
            "input": {
              "InsightArn": "arn:aws:securityhub:us-west-1:123456789012:insight/123456789012/custom/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
            },
            "output": {
              "InsightResults": {
                "GroupByAttribute": "ResourceId",
                "InsightArn": "arn:aws:securityhub:us-west-1:123456789012:insight/123456789012/custom/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                "ResultValues": [
                  {
                    "Count": 10,
                    "GroupByAttributeValue": "AWS::::Account:111122223333"
                  },
                  {
                    "Count": 3,
                    "GroupByAttributeValue": "AWS::::Account:444455556666"
                  }
                ]
              }
            }
          }
```

### `GetInsights`

- Lists and describes insights for the specified insight ARNs.
- HTTP: `POST /insights/get` (success 200)
- CLI: `aws securityhub get-insights`
- boto3: `get_insights` (client `securityhub`)
- IAM actions: `securityhub:GetInsights`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Insights`, pageSize `MaxResults`

Request (`GetInsightsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `InsightArns` | list<string> | body | no |  | The ARNs of the insights to describe. If you don't provide any insight ARNs, then `GetInsights` returns all of your custom insights. It does not return any managed insights. |
| `NextToken` | string | body | no |  | The token that is required for pagination. On your first call to the `GetInsights` operation, set the value of this parameter to `NULL`.<br>For subsequent calls to the operation, to continue listing data, set the value of this parameter to the value returned from the previous response. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of items to return in the response. |

Response (`GetInsightsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Insights` | list<[Insight](shapes-8.md#insight)> | body |  | The insights returned by the operation. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetInsights`, lines 33735-33766 of the model file, verbatim): To get details of a Security Hub insight

```json
          {
            "title": "To get details of a Security Hub insight",
            "documentation": "The following example returns details of the Security Hub insight with the specified ARN.",
            "input": {
              "InsightArns": [
                "arn:aws:securityhub:us-west-1:123456789012:insight/123456789012/custom/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
              ]
            },
            "output": {
              "Insights": [
                {
                  "Filters": {
                    "ResourceType": [
                      {
                        "Comparison": "EQUALS",
                        "Value": "AwsIamRole"
                      }
                    ],
                    "SeverityLabel": [
                      {
                        "Comparison": "EQUALS",
                        "Value": "CRITICAL"
                      }
                    ]
                  },
                  "GroupByAttribute": "ResourceId",
                  "InsightArn": "arn:aws:securityhub:us-west-1:123456789012:insight/123456789012/custom/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "Name": "Critical role findings"
                }
              ]
            }
          }
```

### `GetInvitationsCount`

- Note:<br>We recommend using Organizations instead of Security Hub CSPM invitations to manage your member accounts. For information, see [Managing Security Hub CSPM administrator and member accounts with Organizations](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts-orgs.html) in the Security Hub CSPM User Guide.<br>Returns the count of all Security Hub CSPM membership invitations that were sent to the calling member account, not including the currently accepted invitation.
- HTTP: `GET /invitations/count` (success 200)
- CLI: `aws securityhub get-invitations-count`
- boto3: `get_invitations_count` (client `securityhub`)
- IAM actions: `securityhub:GetInvitationsCount`

Request (`GetInvitationsCountRequest`):

(no members)

Response (`GetInvitationsCountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InvitationsCount` | integer | body |  | The number of all membership invitations sent to this Security Hub CSPM member account, not including the currently accepted invitation. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `GetInvitationsCount`, lines 33854-33860 of the model file, verbatim): To get a count of membership invitations

```json
          {
            "title": "To get a count of membership invitations",
            "documentation": "The following example returns a count of invitations that the Security Hub administrator sent to the current member account, not including the currently accepted invitation.\n\n",
            "output": {
              "InvitationsCount": 3
            }
          }
```

### `GetMasterAccount`

- Deprecated: This API has been deprecated, use GetAdministratorAccount API instead.
- This method is deprecated. Instead, use `GetAdministratorAccount`.<br>The Security Hub CSPM console continues to use `GetMasterAccount`. It will eventually change to use `GetAdministratorAccount`. Any IAM policies that specifically control access to this function must continue to use `GetMasterAccount`. You should also add `GetAdministratorAccount` to your policies to ensure that the correct permissions are in place after the console begins to use `GetAdministratorAccount`.<br>Provides the details for the Security Hub CSPM administrator account for the current member account.<br>Can be used by both member accounts that are managed using Organizations and accounts that were invited manually.
- HTTP: `GET /master` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.44.7)
- boto3: `get_master_account` (client `securityhub`)
- IAM actions: `securityhub:GetMasterAccount`

Request (`GetMasterAccountRequest`):

(no members)

Response (`GetMasterAccountResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Master` | [Invitation](shapes-6.md#invitation) | body |  | A list of details about the Security Hub CSPM administrator account for the current member account. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

### `GetMembers`

- Returns the details for the Security Hub CSPM member accounts for the specified account IDs.<br>An administrator account can be either the delegated Security Hub CSPM administrator account for an organization or an administrator account that enabled Security Hub CSPM manually.<br>The results include both member accounts that are managed using Organizations and accounts that were invited manually.
- HTTP: `POST /members/get` (success 200)
- CLI: `aws securityhub get-members`
- boto3: `get_members` (client `securityhub`)
- IAM actions: `securityhub:GetMembers`

Request (`GetMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountIds` | list<string> | body | yes |  | The list of account IDs for the Security Hub CSPM member accounts to return the details for. |

Response (`GetMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Members` | list<[Member](shapes-6.md#member)> | body |  | The list of details about the Security Hub CSPM member accounts. |
| `UnprocessedAccounts` | list<[Result](shapes-7.md#result)> | body |  | The list of Amazon Web Services accounts that could not be processed. For each account, the list includes the account ID and the email address. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

### `GetRecommendedPolicyV2`

- Retrieves the recommended policy to remediate a Security Hub finding. `GetRecommendedPolicyV2` only supports findings for unused permissions.<br>If the Security Hub Essentials plan isn't enabled for your account, or for the account that owns the finding, this operation returns an `AccessDeniedException`.
- HTTP: `GET /recommendedPolicyV2/{MetadataUid}` (success 200)
- CLI: `aws securityhub get-recommended-policy-v2`
- boto3: `get_recommended_policy_v2` (client `securityhub`)
- IAM actions: `securityhub:GetRecommendedPolicyV2`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RecommendationSteps`, pageSize `MaxResults`

Request (`GetRecommendedPolicyV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MetadataUid` | string | uri | yes | pattern `\S` | The unique identifier (ID) of Security Hub OCSF findings found under the `metadata.uid` field of the finding. |
| `NextToken` | string | query `NextToken` | no |  | The token used to paginate the `RecommendationSteps` list returned. On your first call to `GetRecommendedPolicyV2`, omit this parameter or set it to `NULL`. For subsequent calls, use the `NextToken` value returned in the previous response to retrieve the next page of results. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of recommendation steps to return. |

Response (`GetRecommendedPolicyV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. |
| `RecommendationType` | [RecommendationType](shapes-6.md#recommendationtype) | body |  | The type of recommendation for the finding. |
| `RecommendationSteps` | list<[RecommendationStep](shapes-8.md#recommendationstep)> | body |  | The recommended steps to take to resolve the finding. |
| `Error` | [RecommendationError](shapes-6.md#recommendationerror) | body |  | Detailed information for a `FAILED` retrieval status. |
| `Status` | [RecommendationStatus](shapes-6.md#recommendationstatus) | body |  | The current status of the recommended policy retrieval. |
| `ResourceArn` | string | body | pattern `\S` | The ARN of the resource of the finding. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `GetRemediationsV2`

- Retrieves remediation targets for the account, or for all member accounts if the caller is the delegated administrator. Results are sorted by priority, highest first, and are paginated. Use `TargetUid` or `MetadataUid` to scope the request to a single target or finding.<br>If the Security Hub Essentials plan isn't enabled for your account, this operation returns an `AccessDeniedException`. It also returns an `AccessDeniedException` if you specify a `TargetUid` that belongs to an account without the Essentials plan. If you're the delegated administrator, the results don't include member accounts that don't have the Essentials plan enabled.
- HTTP: `POST /GetRemediationsV2` (success 200)
- CLI: `aws securityhub get-remediations-v2`
- boto3: `get_remediations_v2` (client `securityhub`)
- IAM actions: `securityhub:GetRemediationsV2`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`

Request (`GetRemediationsV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TargetUid` | string | body | no | length 1..2048 | The unique identifier (ID) of an existing remediation target to return. Returns the single matching target. You can't use `TargetUid` together with `MetadataUid` or `Filters`. |
| `MetadataUid` | string | body | no | length 1..2048 | The unique identifier (ID) of the Security Hub exposure finding, found under the `metadata.uid` field of the finding. Returns the remediation targets associated with that finding. You can't use `MetadataUid` together with `TargetUid` or `Filters`. |
| `Filters` | [RemediationFilters](shapes-7.md#remediationfilters) | body | no |  | Filters remediation targets based on a set of criteria. You can't use `Filters` together with `TargetUid` or `MetadataUid`. |
| `ShowGuidance` | boolean | body | no |  | Specifies whether to show remediation target guidance. |
| `GuidanceFormat` | [GuidanceFormat](shapes-6.md#guidanceformat) | body | no |  | The format of the remediation guidance examples to return. Valid values are `All`, `AwsCli`, `Cli`, `Python`, `Terraform`, `Cdk`, `CloudFormation`, `IaC`, and `Template`. If you don't specify a value, all formats are returned. Applies only when `ShowGuidance` is `true`. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return. Valid range is 1-100. If you don't specify a value, the operation returns up to 25 results. |
| `NextToken` | string | body | no |  | The token used to paginate the remediations target list returned. On your first call to `GetRemediationsV2`, omit this parameter or set it to `NULL`. For subsequent calls, use the `NextToken` value returned in the previous response to retrieve the next page of results. |

Response (`GetRemediationsV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[RemediationV2Item](shapes-7.md#remediationv2item)> | body | length 0..100 | An array of remediation targets returned by the operation. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. Otherwise, this parameter is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `GetResourcesStatisticsV2`

- Retrieves statistical information about Amazon Web Services resources and their associated security findings.<br>You can use the `Scopes` parameter to define the data boundary for the query. Currently, `Scopes` supports `AwsOrganizations`, which lets you aggregate resources from your entire organization or from specific organizational units. Only the delegated administrator account can use `Scopes`.<br>If you set `GroupByField` to `ResourceSubCategory`, `ResourceInfo.AIDetails.HostResourceType`, or `ResourceInfo.AIDetails.CanonicalId`, you must include a `ResourceCategory` string filter with comparison set to `EQUALS` and value `AI/ML` in the corresponding `ResourceGroupByRule`.<br>If the Security Hub Essentials plan isn't enabled for your account, this operation returns an `AccessDeniedException`.
- HTTP: `POST /resourcesv2/statistics` (success 200)
- CLI: `aws securityhub get-resources-statistics-v2`
- boto3: `get_resources_statistics_v2` (client `securityhub`)
- IAM actions: `securityhub:GetResourcesStatisticsV2`

Request (`GetResourcesStatisticsV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupByRules` | list<[ResourceGroupByRule](shapes-8.md#resourcegroupbyrule)> | body | yes |  | How resource statistics should be aggregated and organized in the response. |
| `Scopes` | [ResourceScopes](shapes-7.md#resourcescopes) | body | no |  | Limits the results to resources from specific organizational units or from the delegated administrator's organization. Only the delegated administrator account can use this parameter. Other accounts receive an `AccessDeniedException`.<br>This parameter is optional. If you omit it, the delegated administrator sees statistics from all accounts across the entire organization. Other accounts see only statistics for their own resources.<br>You can specify up to 10 entries in `Scopes.AwsOrganizations`. If multiple entries are specified, the entries are combined using OR logic. |
| `SortOrder` | [SortOrder](shapes-7.md#sortorder) | body | no |  | Sorts aggregated statistics. |
| `MaxStatisticResults` | integer | body | no | range 1..400 | The maximum number of results to be returned. |

Response (`GetResourcesStatisticsV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GroupByResults` | list<[GroupByResult](shapes-6.md#groupbyresult)> | body |  | The aggregated statistics about resources based on the specified grouping rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`OrganizationalUnitNotFoundException`](shapes-6.md#organizationalunitnotfoundexception), [`OrganizationNotFoundException`](shapes-6.md#organizationnotfoundexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `GetResourcesTrendsV2`

- Returns resource trend data based on the specified criteria. This operation helps you analyze patterns and changes in resource compliance over time.<br>If the Security Hub Essentials plan isn't enabled for your account, this operation returns an `AccessDeniedException`.
- HTTP: `POST /resourcesTrendsv2` (success 200)
- CLI: `aws securityhub get-resources-trends-v2`
- boto3: `get_resources_trends_v2` (client `securityhub`)
- IAM actions: `securityhub:GetResourcesTrendsV2`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `TrendsMetrics`, pageSize `MaxResults`

Request (`GetResourcesTrendsV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | [ResourcesTrendsFilters](shapes-8.md#resourcestrendsfilters) | body | no |  | The filters to apply to the resources trend data. |
| `StartTime` | timestamp | body | yes |  | The starting timestamp for the time period to analyze resources trends, in ISO 8601 format. |
| `EndTime` | timestamp | body | yes |  | The ending timestamp for the time period to analyze resources trends, in ISO 8601 format. |
| `NextToken` | string | body | no |  | The token to use for paginating results. This value is returned in the response if more results are available. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of trend data points to return in a single response. |

Response (`GetResourcesTrendsV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Granularity` | [GranularityField](shapes-6.md#granularityfield) | body |  | The time interval granularity for the returned trend data (such as DAILY or WEEKLY). |
| `TrendsMetrics` | list<[ResourcesTrendsMetricsResult](shapes-7.md#resourcestrendsmetricsresult)> | body |  | The collection of time-series trend metrics, including counts of resources across the specified time period. |
| `NextToken` | string | body |  | The token to use for retrieving the next page of results, if more trend data is available. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `GetResourcesV2`

- Returns a list of resources.<br>You can use the `Scopes` parameter to define the data boundary for the query. Currently, `Scopes` supports `AwsOrganizations`, which lets you retrieve resources from your entire organization or from specific organizational units. Only the delegated administrator account can use `Scopes`.<br>You can use the `Filters` parameter to refine results based on resource attributes. You can use `Scopes` and `Filters` independently or together. When both are provided, `Scopes` narrows the data set first, and then `Filters` refines results within that scoped data set.<br>For AI/ML resources, the response includes the `ResourceSubCategory` field. For self-hosted AI resources and their host resources, the response also includes `ResourceInfo` with AI-specific details. Self-hosted AI resources use a `ResourceType` with the `SelfHosted::AI::` prefix, such as `SelfHosted::AI::Model`, `SelfHosted::AI::Agent`, `SelfHosted::AI::InferenceEndpoint`, and `SelfHosted::AI::ExternalEndpoint`.<br>If you filter by `ResourceSubCategory`, you must also include a `ResourceCategory` string filter with comparison set to `EQUALS` and value `AI/ML` in the same request.<br>If the Security Hub Essentials plan isn't enabled for your account, this operation returns an `AccessDeniedException`.
- HTTP: `POST /resourcesv2` (success 200)
- CLI: `aws securityhub get-resources-v2`
- boto3: `get_resources_v2` (client `securityhub`)
- IAM actions: `securityhub:GetResourcesV2`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Resources`, pageSize `MaxResults`

Request (`GetResourcesV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | [ResourcesFilters](shapes-8.md#resourcesfilters) | body | no |  | Filters resources based on a set of criteria. |
| `Scopes` | [ResourceScopes](shapes-7.md#resourcescopes) | body | no |  | Limits the results to resources from specific organizational units or from the delegated administrator's organization. Only the delegated administrator account can use this parameter. Other accounts receive an `AccessDeniedException`.<br>This parameter is optional. If you omit it, the delegated administrator sees resources from all accounts across the entire organization. Other accounts see only their own resources.<br>You can specify up to 10 entries in `Scopes.AwsOrganizations`. If multiple entries are specified, the entries are combined using OR logic. |
| `SortCriteria` | list<[SortCriterion](shapes-7.md#sortcriterion)> | body | no |  | The resource attributes used to sort the list of returned resources. |
| `NextToken` | string | body | no |  | The token required for pagination. On your first call, set the value of this parameter to `NULL`. For subsequent calls, to continue listing data, set the value of this parameter to the value returned in the previous response. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return. |

Response (`GetResourcesV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Resources` | list<[ResourceResult](shapes-7.md#resourceresult)> | body |  | An array of resources returned by the operation. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. Otherwise, this parameter is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`OrganizationalUnitNotFoundException`](shapes-6.md#organizationalunitnotfoundexception), [`OrganizationNotFoundException`](shapes-6.md#organizationnotfoundexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `GetSecurityControlDefinition`

- Retrieves the definition of a security control. The definition includes the control title, description, Region availability, parameter definitions, and other details.
- HTTP: `GET /securityControl/definition` (success 200)
- CLI: `aws securityhub get-security-control-definition`
- boto3: `get_security_control_definition` (client `securityhub`)
- IAM actions: `securityhub:GetSecurityControlDefinition`

Request (`GetSecurityControlDefinitionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `SecurityControlId` | string | query `SecurityControlId` | yes | pattern `\S` | The ID of the security control to retrieve the definition for. This field doesn’t accept an Amazon Resource Name (ARN). |

Response (`GetSecurityControlDefinitionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SecurityControlDefinition` | [SecurityControlDefinition](shapes-8.md#securitycontroldefinition) | body |  |  |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `GetSecurityControlDefinition`, lines 34996-35025 of the model file, verbatim): To get the definition of a security control.

```json
          {
            "title": "To get the definition of a security control.",
            "documentation": "The following example retrieves definition details for the specified security control.",
            "input": {
              "SecurityControlId": "EC2.4"
            },
            "output": {
              "SecurityControlDefinition": {
                "CurrentRegionAvailability": "AVAILABLE",
                "Description": "This control checks whether an Amazon EC2 instance has been stopped for longer than the allowed number of days. The control fails if an EC2 instance is stopped for longer than the maximum allowed time period. Unless you provide a custom parameter value for the maximum allowed time period, Security Hub uses a default value of 30 days.",
                "RemediationUrl": "https://docs.aws.amazon.com/console/securityhub/EC2.4/remediation",
                "SecurityControlId": "EC2.4",
                "SeverityRating": "MEDIUM",
                "Title": "Stopped Amazon EC2 instances should be removed after a specified time period",
                "ParameterDefinitions": {
                  "AllowedDays": {
                    "Description": "Number of days the EC2 instance is allowed to be in a stopped state before generating a failed finding",
                    "ConfigurationOptions": {
                      "Integer": {
                        "DefaultValue": 30,
                        "Min": 1,
                        "Max": 365
                      }
                    }
                  }
                },
                "Provider": "AWS"
              }
            }
          }
```

### `GetSoftwareResourcesV2`

- Returns a list of resources that contain a specific software package. You identify the package with `PackageName` and `PackageType`. To narrow the results to one version of the package, include `PackageVersion`.<br>You can use the `Scopes` parameter to define the data boundary for the query. Currently, `Scopes` supports `AwsOrganizations`. With `AwsOrganizations`, you can retrieve resources from your entire organization or from specific organizational units. Only the delegated administrator account can use `Scopes`.<br>You can use the `Filters` parameter to further refine results based on resource attributes, such as `ResourceType` or `Region`.<br>This operation returns paginated results. To retrieve additional results, use the `NextToken` value from the previous response.<br>If the Security Hub Essentials plan isn't enabled for your account, this operation returns an `AccessDeniedException`.
- HTTP: `POST /softwarev2/resources` (success 200)
- CLI: `aws securityhub get-software-resources-v2`
- boto3: `get_software_resources_v2` (client `securityhub`)
- IAM actions: `securityhub:GetSoftwareResourcesV2`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SoftwareResources`, pageSize `MaxResults`

Request (`GetSoftwareResourcesV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `PackageName` | string | body | yes | pattern `\S` | The name of the software package, for example `openssl`. This value must match the `PackageName` returned by `GetSoftwareV2`. |
| `PackageType` | string | body | yes | pattern `\S` | The type of the software package, for example `operating-system`, `application`, or `library`. This value must match the `PackageType` returned by `GetSoftwareV2`. |
| `PackageVersion` | string | body | no | pattern `\S` | The version of the software package, for example `3.0.8`. If you omit this value, the response includes resources that contain any version of the package. |
| `Filters` | [SoftwareFilters](shapes-8.md#softwarefilters) | body | no |  | Filters the returned resources based on a set of criteria. You can nest composite filters up to three levels deep. |
| `Scopes` | [SoftwareScopes](shapes-7.md#softwarescopes) | body | no |  | Limits the results to resources from specific organizational units or from the delegated administrator's organization. Only the delegated administrator account can use this parameter. Other accounts receive an `AccessDeniedException`.<br>This parameter is optional. If you omit it, the delegated administrator sees resources from all accounts across the entire organization. Other accounts see only their own resources.<br>You can specify up to 10 entries in `Scopes.AwsOrganizations`. If multiple entries are specified, the entries are combined using OR logic. |
| `SortCriteria` | list<[SortCriterion](shapes-7.md#sortcriterion)> | body | no |  | The resource attribute used to sort the list of returned resources, for example `Region` or `ResourceType`. You can specify one sort criterion. |
| `NextToken` | string | body | no |  | The token required for pagination. On your first call, set the value of this parameter to `NULL`. For subsequent calls, to continue listing data, set the value of this parameter to the value returned in the previous response.<br>A token expires one hour after it's issued. If you change the request parameters between calls, the token is no longer valid and the request fails with a `ValidationException`. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return. Valid values are 1–100. The default is 100. |

Response (`GetSoftwareResourcesV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SoftwareResources` | list<[SoftwareResourceResult](shapes-7.md#softwareresourceresult)> | body |  | An array of resources that contain the specified software package. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. Otherwise, this parameter is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`OrganizationalUnitNotFoundException`](shapes-6.md#organizationalunitnotfoundexception), [`OrganizationNotFoundException`](shapes-6.md#organizationnotfoundexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `GetSoftwareStatisticsV2`

- Retrieves aggregated counts of software packages installed on your resources, grouped by a field that you specify. For example, you can return the most common package types or the accounts with the most installed packages.<br>Each count is the number of package-to-resource pairs that match the grouping value. A package installed on three resources contributes three to the count.<br>You can use the `Scopes` parameter to define the data boundary for the query. Currently, `Scopes` supports `AwsOrganizations`. With `AwsOrganizations`, you can aggregate software from your entire organization or from specific organizational units. Only the delegated administrator account can use `Scopes`.<br>This operation doesn't paginate. Use `MaxStatisticResults` to control how many grouping values are returned.<br>If the Security Hub Essentials plan isn't enabled for your account, this operation returns an `AccessDeniedException`.
- HTTP: `POST /softwarev2/statistics` (success 200)
- CLI: `aws securityhub get-software-statistics-v2`
- boto3: `get_software_statistics_v2` (client `securityhub`)
- IAM actions: `securityhub:GetSoftwareStatisticsV2`

Request (`GetSoftwareStatisticsV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `GroupByRules` | list<[SoftwareGroupByRule](shapes-8.md#softwaregroupbyrule)> | body | yes |  | How software statistics should be aggregated and organized in the response. |
| `Scopes` | [SoftwareScopes](shapes-7.md#softwarescopes) | body | no |  | Limits the results to software on resources from specific organizational units or from the delegated administrator's organization. Only the delegated administrator account can use this parameter. Other accounts receive an `AccessDeniedException`.<br>This parameter is optional. If you omit it, the delegated administrator sees statistics from all accounts across the entire organization. Other accounts see only statistics for software on their own resources.<br>You can specify up to 10 entries in `Scopes.AwsOrganizations`. If multiple entries are specified, the entries are combined using OR logic. |
| `SortOrder` | [SortOrder](shapes-7.md#sortorder) | body | no |  | Sorts aggregated statistics by count. The default is descending, which returns the values with the highest counts first. |
| `MaxStatisticResults` | integer | body | no | range 1..400 | The maximum number of grouping values to return. Valid values are 1–400. The default is 400. |

Response (`GetSoftwareStatisticsV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `GroupByResults` | list<[GroupByResult](shapes-6.md#groupbyresult)> | body |  | The aggregated statistics about software based on the specified grouping rule. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`OrganizationalUnitNotFoundException`](shapes-6.md#organizationalunitnotfoundexception), [`OrganizationNotFoundException`](shapes-6.md#organizationnotfoundexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `GetSoftwareV2`

- Returns a list of software packages installed on your resources. Each result identifies a package by name, version, and type, and includes the number of resources that contain that package.<br>You can use the `Scopes` parameter to define the data boundary for the query. Currently, `Scopes` supports `AwsOrganizations`. With `AwsOrganizations`, you can retrieve software from your entire organization or from specific organizational units. Only the delegated administrator account can use `Scopes`.<br>You can use the `Filters` parameter to refine results based on package and resource attributes. You can use `Scopes` and `Filters` independently or together. When both are provided, `Scopes` narrows the data set first, and then `Filters` refines results within that scoped data set.<br>To list the resources that contain a specific package, use `GetSoftwareResourcesV2`. To get counts of software grouped by a field, use `GetSoftwareStatisticsV2`.<br>This operation returns paginated results. To retrieve additional results, use the `NextToken` value from the previous response.<br>If the Security Hub Essentials plan isn't enabled for your account, this operation returns an `AccessDeniedException`.
- HTTP: `POST /softwarev2` (success 200)
- CLI: `aws securityhub get-software-v2`
- boto3: `get_software_v2` (client `securityhub`)
- IAM actions: `securityhub:GetSoftwareV2`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Software`, pageSize `MaxResults`

Request (`GetSoftwareV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Filters` | [SoftwareFilters](shapes-8.md#softwarefilters) | body | no |  | Filters software packages based on a set of criteria. You can nest composite filters up to three levels deep. |
| `Scopes` | [SoftwareScopes](shapes-7.md#softwarescopes) | body | no |  | Limits the results to software on resources from specific organizational units or from the delegated administrator's organization. Only the delegated administrator account can use this parameter. Other accounts receive an `AccessDeniedException`.<br>This parameter is optional. If you omit it, the delegated administrator sees software from all accounts across the entire organization. Other accounts see only software on their own resources.<br>You can specify up to 10 entries in `Scopes.AwsOrganizations`. If multiple entries are specified, the entries are combined using OR logic. |
| `SortCriteria` | list<[SortCriterion](shapes-7.md#sortcriterion)> | body | no |  | The software attributes used to sort the list of returned software packages. You can't sort by `ResourceCount`. |
| `NextToken` | string | body | no |  | The token required for pagination. On your first call, set the value of this parameter to `NULL`. For subsequent calls, to continue listing data, set the value of this parameter to the value returned in the previous response.<br>A token expires one hour after it's issued. If you change `Filters` or `SortCriteria` between calls, the token is no longer valid and the request fails with a `ValidationException`. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return. Valid values are 1–100. The default is 100. |

Response (`GetSoftwareV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Software` | list<[SoftwareResult](shapes-7.md#softwareresult)> | body |  | An array of software packages returned by the operation. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. Otherwise, this parameter is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`OrganizationalUnitNotFoundException`](shapes-6.md#organizationalunitnotfoundexception), [`OrganizationNotFoundException`](shapes-6.md#organizationnotfoundexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `InviteMembers`

- Note:<br>We recommend using Organizations instead of Security Hub CSPM invitations to manage your member accounts. For information, see [Managing Security Hub CSPM administrator and member accounts with Organizations](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts-orgs.html) in the Security Hub CSPM User Guide.<br>Invites other Amazon Web Services accounts to become member accounts for the Security Hub CSPM administrator account that the invitation is sent from.<br>This operation is only used to invite accounts that don't belong to an Amazon Web Services organization. Organization accounts don't receive invitations.<br>Before you can use this action to invite a member, you must first use the `CreateMembers` action to create the member account in Security Hub CSPM.<br>When the account owner enables Security Hub CSPM and accepts the invitation to become a member account, the administrator account can view the findings generated in the member account.
- HTTP: `POST /members/invite` (success 200)
- CLI: `aws securityhub invite-members`
- boto3: `invite_members` (client `securityhub`)
- IAM actions: `securityhub:InviteMembers`

Request (`InviteMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountIds` | list<string> | body | yes |  | The list of account IDs of the Amazon Web Services accounts to invite to Security Hub CSPM as members. |

Response (`InviteMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `UnprocessedAccounts` | list<[Result](shapes-7.md#result)> | body |  | The list of Amazon Web Services accounts that could not be processed. For each account, the list includes the account ID and the email address. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception)

Example from the model (`smithy.api#examples` of `InviteMembers`, lines 36367-36379 of the model file, verbatim): To invite accounts to become members

```json
          {
            "title": "To invite accounts to become members",
            "documentation": "The following example invites the specified AWS accounts to become member accounts associated with the calling Security Hub administrator account. You only use this operation to invite accounts that don't belong to an AWS Organizations organization.",
            "input": {
              "AccountIds": [
                "111122223333",
                "444455556666"
              ]
            },
            "output": {
              "UnprocessedAccounts": []
            }
          }
```

### `ListAggregatorsV2`

- Retrieves a list of V2 aggregators.
- HTTP: `GET /aggregatorv2/list` (success 200)
- CLI: `aws securityhub list-aggregators-v2`
- boto3: `list_aggregators_v2` (client `securityhub`)
- IAM actions: `securityhub:ListAggregatorsV2`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AggregatorsV2`, pageSize `MaxResults`

Request (`ListAggregatorsV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | The token required for pagination. On your first call, set the value of this parameter to `NULL`. For subsequent calls, to continue listing data, set the value of this parameter to the value returned in the previous response. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of results to return. |

Response (`ListAggregatorsV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AggregatorsV2` | list<[AggregatorV2](shapes-1.md#aggregatorv2)> | body |  | An array of aggregators. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. Otherwise, this parameter is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `ListAutomationRules`

- A list of automation rules and their metadata for the calling account.
- HTTP: `GET /automationrules/list` (success 200)
- CLI: `aws securityhub list-automation-rules`
- boto3: `list_automation_rules` (client `securityhub`)
- IAM actions: `securityhub:ListAutomationRules`

Request (`ListAutomationRulesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | A token to specify where to start paginating the response. This is the `NextToken` from a previously truncated response. On your first call to the `ListAutomationRules` API, set the value of this parameter to `NULL`. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of rules to return in the response. This currently ranges from 1 to 100. |

Response (`ListAutomationRulesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AutomationRulesMetadata` | list<[AutomationRulesMetadata](shapes-7.md#automationrulesmetadata)> | body |  | Metadata for rules in the calling account. The response includes rules with a `RuleStatus` of `ENABLED` and `DISABLED`. |
| `NextToken` | string | body |  | A pagination token for the response. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

### `ListAutomationRulesV2`

- Returns a list of automation rules and metadata for the calling account.
- HTTP: `GET /automationrulesv2/list` (success 200)
- CLI: `aws securityhub list-automation-rules-v2`
- boto3: `list_automation_rules_v2` (client `securityhub`)
- IAM actions: `securityhub:ListAutomationRulesV2`

Request (`ListAutomationRulesV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | The token required for pagination. On your first call, set the value of this parameter to `NULL`. For subsequent calls, to continue listing data, set the value of this parameter to the value returned in the previous response. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of results to return. |

Response (`ListAutomationRulesV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Rules` | list<[AutomationRulesMetadataV2](shapes-7.md#automationrulesmetadatav2)> | body |  | An array of automation rules. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. Otherwise, this parameter is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `ListConfigurationPolicies`

- Lists the configuration policies that the Security Hub CSPM delegated administrator has created for your organization. Only the delegated administrator can invoke this operation from the home Region.
- HTTP: `GET /configurationPolicy/list` (success 200)
- CLI: `aws securityhub list-configuration-policies`
- boto3: `list_configuration_policies` (client `securityhub`)
- IAM actions: `securityhub:ListConfigurationPolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ConfigurationPolicySummaries`, pageSize `MaxResults`

Request (`ListConfigurationPoliciesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | The NextToken value that's returned from a previous paginated `ListConfigurationPolicies` request where `MaxResults` was used but the results exceeded the value of that parameter. Pagination continues from the `MaxResults` was used but the results exceeded the value of that parameter. Pagination continues from the end of the previous response that returned the `NextToken` value. This value is `null` when there are no more results to return. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of results that's returned by `ListConfigurationPolicies` in each page of the response. When this parameter is used, `ListConfigurationPolicies` returns the specified number of results in a single page and a `NextToken` response element. You can see the remaining results of the initial request by sending another `ListConfigurationPolicies` request with the returned `NextToken` value. A valid range for `MaxResults` is between 1 and 100. |

Response (`ListConfigurationPoliciesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationPolicySummaries` | list<[ConfigurationPolicySummary](shapes-5.md#configurationpolicysummary)> | body |  | Provides metadata for each of your configuration policies. |
| `NextToken` | string | body |  | The `NextToken` value to include in the next `ListConfigurationPolicies` request. When the results of a `ListConfigurationPolicies` request exceed `MaxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

### `ListConfigurationPolicyAssociations`

- Provides information about the associations for your configuration policies and self-managed behavior. Only the Security Hub CSPM delegated administrator can invoke this operation from the home Region.
- HTTP: `POST /configurationPolicyAssociation/list` (success 200)
- CLI: `aws securityhub list-configuration-policy-associations`
- boto3: `list_configuration_policy_associations` (client `securityhub`)
- IAM actions: `securityhub:ListConfigurationPolicyAssociations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ConfigurationPolicyAssociationSummaries`, pageSize `MaxResults`

Request (`ListConfigurationPolicyAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | body | no |  | The `NextToken` value that's returned from a previous paginated `ListConfigurationPolicyAssociations` request where `MaxResults` was used but the results exceeded the value of that parameter. Pagination continues from the end of the previous response that returned the `NextToken` value. This value is `null` when there are no more results to return. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results that's returned by `ListConfigurationPolicies` in each page of the response. When this parameter is used, `ListConfigurationPolicyAssociations` returns the specified number of results in a single page and a `NextToken` response element. You can see the remaining results of the initial request by sending another `ListConfigurationPolicyAssociations` request with the returned `NextToken` value. A valid range for `MaxResults` is between 1 and 100. |
| `Filters` | [AssociationFilters](shapes-5.md#associationfilters) | body | no |  | Options for filtering the `ListConfigurationPolicyAssociations` response. You can filter by the Amazon Resource Name (ARN) or universally unique identifier (UUID) of a configuration, `AssociationType`, or `AssociationStatus`. |

Response (`ListConfigurationPolicyAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ConfigurationPolicyAssociationSummaries` | list<[ConfigurationPolicyAssociationSummary](shapes-8.md#configurationpolicyassociationsummary)> | body |  | An object that contains the details of each configuration policy association that’s returned in a `ListConfigurationPolicyAssociations` request. |
| `NextToken` | string | body |  | The `NextToken` value to include in the next `ListConfigurationPolicyAssociations` request. When the results of a `ListConfigurationPolicyAssociations` request exceed `MaxResults`, this value can be used to retrieve the next page of results. This value is `null` when there are no more results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

### `ListConnectors`

- Lists the CSPM connectors and their metadata for the calling account.
- HTTP: `GET /connectors` (success 200)
- CLI: `aws securityhub list-connectors`
- boto3: `list_connectors` (client `securityhub`)
- IAM actions: `securityhub:ListConnectors`

Request (`ListConnectorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | The pagination token to request the next page of results. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of results to return. |
| `ProviderName` | [CspmConnectorProviderName](shapes-5.md#cspmconnectorprovidername) | query `ProviderName` | no |  | The name of the cloud provider to filter connectors by. |
| `ConnectorStatus` | [CspmConnectorStatus](shapes-5.md#cspmconnectorstatus) | query `ConnectorStatus` | no |  | The connectivity status to filter connectors by. |
| `EnablementStatus` | [CspmEnablementStatus](shapes-5.md#cspmenablementstatus) | query `EnablementStatus` | no |  | The enablement status to filter connectors by. |

Response (`ListConnectorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. If there are no additional results, this value is null. |
| `Connectors` | list<[CspmConnectorSummary](shapes-7.md#cspmconnectorsummary)> | body |  | An array of connector summaries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

Example from the model (`smithy.api#examples` of `ListConnectors`, lines 37207-37227 of the model file, verbatim): To list CSPM connectors

```json
          {
            "title": "To list CSPM connectors",
            "documentation": "This operation lists the CSPM connectors for the calling account.",
            "input": {
              "MaxResults": 10
            },
            "output": {
              "Connectors": [
                {
                  "ConnectorArn": "arn:aws:securityhub:us-east-1:123456789012:connector/cspm-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "ConnectorId": "cspm-a1b2c3d4-5678-90ab-cdef-EXAMPLE11111",
                  "Name": "MyAzureConnector",
                  "ProviderSummary": {
                    "ProviderName": "AZURE",
                    "ConnectorStatus": "CONNECTED"
                  },
                  "CreatedAt": "2026-01-15T10:30:00.000Z"
                }
              ]
            }
          }
```

### `ListConnectorsV2`

- Grants permission to retrieve a list of connectorsV2 and their metadata for the calling account.
- HTTP: `GET /connectorsv2` (success 200)
- CLI: `aws securityhub list-connectors-v2`
- boto3: `list_connectors_v2` (client `securityhub`)
- IAM actions: `securityhub:ListConnectorsV2`

Request (`ListConnectorsV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | The pagination token per the Amazon Web Services Pagination standard |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of results to be returned. |
| `ProviderName` | [ConnectorProviderName](shapes-5.md#connectorprovidername) | query `ProviderName` | no |  | The name of the third-party provider. |
| `ConnectorStatus` | [ConnectorStatus](shapes-5.md#connectorstatus) | query `ConnectorStatus` | no |  | The status for the connectorV2. |
| `EnablementStatus` | [EnablementStatus](shapes-5.md#enablementstatus) | query `EnablementStatus` | no |  | The enablement status to filter connectors by. |

Response (`ListConnectorsV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. Otherwise, this parameter is null. |
| `Connectors` | list<[ConnectorSummary](shapes-7.md#connectorsummary)> | body |  | An array of connectorV2 summaries. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-5.md#conflictexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `ListEnabledProductsForImport`

- Lists all findings-generating solutions (products) that you are subscribed to receive findings from in Security Hub CSPM.
- HTTP: `GET /productSubscriptions` (success 200)
- CLI: `aws securityhub list-enabled-products-for-import`
- boto3: `list_enabled_products_for_import` (client `securityhub`)
- IAM actions: `securityhub:ListEnabledProductsForImport`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ProductSubscriptions`, pageSize `MaxResults`

Request (`ListEnabledProductsForImportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | The token that is required for pagination. On your first call to the `ListEnabledProductsForImport` operation, set the value of this parameter to `NULL`.<br>For subsequent calls to the operation, to continue listing data, set the value of this parameter to the value returned from the previous response. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of items to return in the response. |

Response (`ListEnabledProductsForImportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ProductSubscriptions` | list<string> | body |  | The list of ARNs for the resources that represent your subscriptions to products. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `ListEnabledProductsForImport`, lines 37425-37434 of the model file, verbatim): To list ARNs for enabled integrations

```json
          {
            "title": "To list ARNs for enabled integrations",
            "documentation": "The following example returns a list of subscription Amazon Resource Names (ARNs) for the product integrations that you have currently enabled in Security Hub.",
            "output": {
              "ProductSubscriptions": [
                "arn:aws:securityhub:us-east-1:517716713836:product-subscription/crowdstrike/crowdstrike-falcon",
                "arn:aws:securityhub:us-east-1::product/3coresec/3coresec"
              ]
            }
          }
```

### `ListExportJobsV2`

- Returns the findings export jobs in your account as a paginated list of `ExportSummary` objects. You can filter the results by job `Status` or `DataType`.<br>To page through the results, use the `MaxResults` and `NextToken` parameters. If the response includes a `NextToken` value, pass it in a subsequent request to retrieve the next page of results.<br>Each `ExportSummary` reports the output `Format` of the job but not its full `OutputConfiguration`. To retrieve the filters and selected fields that a job was started with, call `GetExportJobV2`.
- HTTP: `GET /exportjobsv2` (success 200)
- CLI: `aws securityhub list-export-jobs-v2`
- boto3: `list_export_jobs_v2` (client `securityhub`)
- IAM actions: `securityhub:ListExportJobsV2`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`
- Read-only

Request (`ListExportJobsV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Status` | [ExportStatus](shapes-5.md#exportstatus) | query `Status` | no |  | Filters the results to export jobs that have the specified status. |
| `DataType` | [ExportDataType](shapes-5.md#exportdatatype) | query `DataType` | no |  | Filters the results to export jobs that produce the specified data type. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..20 | The maximum number of results to return in a single call. Valid range is 1–20. |
| `NextToken` | string | query `NextToken` | no |  | The token required for pagination. On your first call, set the value of this parameter to `NULL`. For subsequent calls, to continue listing data, set the value of this parameter to the value returned in the previous response. |

Response (`ListExportJobsV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[ExportSummary](shapes-7.md#exportsummary)> | body |  | The export jobs that match the request, as `ExportSummary` objects. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. Otherwise, this parameter is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `ListExposuresByRemediationV2`

- Retrieves the exposure findings tied to a specific remediation target. Results are sorted by previous severity, highest first, and are paginated.<br>If the Security Hub Essentials plan isn't enabled for your account, or for the account that owns the remediation target, this operation returns an `AccessDeniedException`.
- HTTP: `POST /ListExposuresByRemediationV2` (success 200)
- CLI: `aws securityhub list-exposures-by-remediation-v2`
- boto3: `list_exposures_by_remediation_v2` (client `securityhub`)
- IAM actions: `securityhub:ListExposuresByRemediationV2`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Items`, pageSize `MaxResults`

Request (`ListExposuresByRemediationV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TargetUid` | string | body | yes | length 1..2048 | The unique identifier (ID) of an existing remediation target to list exposure findings for. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return. Valid range is 1-100. If you don't specify a value, the operation returns up to 25 results. |
| `NextToken` | string | body | no |  | The token used to paginate the exposures list returned. On your first call to `ListExposuresByRemediationV2`, omit this parameter or set it to `NULL`. For subsequent calls, use the `NextToken` value returned in the previous response to retrieve the next page of results. |

Response (`ListExposuresByRemediationV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Items` | list<[ExposureFinding](shapes-5.md#exposurefinding)> | body | length 0..1000 | An array of exposure findings returned by the operation. |
| `TargetUid` | string | body | pattern `\S` | The unique identifier (ID) of the remediation target that the exposure findings are associated with. |
| `Resource` | [RemediationResource](shapes-7.md#remediationresource) | body |  | Provides comprehensive details about a resource. |
| `TotalCount` | integer | body |  | The total count of exposure findings associated with the remediation target. |
| `Trait` | [RemediationTrait](shapes-7.md#remediationtrait) | body |  | The specific trait associated with the remediation target. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. Otherwise, this parameter is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `ListFindingAggregators`

- If cross-Region aggregation is enabled, then `ListFindingAggregators` returns the Amazon Resource Name (ARN) of the finding aggregator. You can run this operation from any Amazon Web Services Region.
- HTTP: `GET /findingAggregator/list` (success 200)
- CLI: `aws securityhub list-finding-aggregators`
- boto3: `list_finding_aggregators` (client `securityhub`)
- IAM actions: `securityhub:ListFindingAggregators`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `FindingAggregators`, pageSize `MaxResults`

Request (`ListFindingAggregatorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `NextToken` | string | query `NextToken` | no |  | The token returned with the previous set of results. Identifies the next set of results to return. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | The maximum number of results to return. This operation currently only returns a single result. |

Response (`ListFindingAggregatorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `FindingAggregators` | list<[FindingAggregator](shapes-5.md#findingaggregator)> | body |  | The list of finding aggregators. This operation currently only returns a single result. |
| `NextToken` | string | body |  | If there are more results, this is the token to provide in the next call to `ListFindingAggregators`.<br>This operation currently only returns a single result. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `ListFindingAggregators`, lines 37773-37783 of the model file, verbatim): To update the enablement status of a standard control

```json
          {
            "title": "To update the enablement status of a standard control",
            "documentation": "The following example disables the specified control in the specified security standard.",
            "output": {
              "FindingAggregators": [
                {
                  "FindingAggregatorArn": "arn:aws:securityhub:us-east-1:222222222222:finding-aggregator/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
                }
              ]
            }
          }
```

### `ListFreeTrialStatusesV2`

- Lists the free trial status of Security Hub features. A delegated Security Hub administrator can list the status for accounts in its organization. Any other account can list the status only for itself. Free trial status remains available after a feature is disabled.
- HTTP: `POST /freetrial/statusv2/list` (success 200)
- CLI: `aws securityhub list-free-trial-statuses-v2`
- boto3: `list_free_trial_statuses_v2` (client `securityhub`)
- IAM actions: `securityhub:ListFreeTrialStatusesV2`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AccountFreeTrialStatuses`, pageSize `MaxResults`

Request (`ListFreeTrialStatusesV2Request`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountIds` | list<string> | body | no | length 1..50 | The Amazon Web Services account identifiers to list free trial status for. You can specify accounts other than your own only if you are a delegated Security Hub administrator. |
| `Statuses` | list<[FreeTrialStatusValue](shapes-5.md#freetrialstatusvalue)> | body | no | length 1..10 | The free trial statuses to filter the results by. Valid values:<br>- `ACTIVE` returns only features with an ongoing free trial period.<br>- `INACTIVE` returns only features whose free trial period has ended, or that never started. |
| `MaxResults` | integer | body | no | range 1..100 | The maximum number of results to return. If you don't specify a value, Security Hub returns up to 100 results. |
| `NextToken` | string | body | no |  | The pagination token to request the next page of results. |

Response (`ListFreeTrialStatusesV2Response`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccountFreeTrialStatuses` | list<[AccountFreeTrialStatus](shapes-5.md#accountfreetrialstatus)> | body | length 0..100 | An array of free trial statuses, one for each account in scope. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. If there are no additional results, this value is null. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-6.md#internalserverexception), [`ResourceNotFoundException`](shapes-7.md#resourcenotfoundexception), [`ThrottlingException`](shapes-8.md#throttlingexception), [`ValidationException`](shapes-8.md#validationexception)

### `ListInvitations`

- Note:<br>We recommend using Organizations instead of Security Hub CSPM invitations to manage your member accounts. For information, see [Managing Security Hub CSPM administrator and member accounts with Organizations](https://docs.aws.amazon.com/securityhub/latest/userguide/securityhub-accounts-orgs.html) in the Security Hub CSPM User Guide.<br>Lists all Security Hub CSPM membership invitations that were sent to the calling account.<br>Only accounts that are managed by invitation can use this operation. Accounts that are managed using the integration with Organizations don't receive invitations.
- HTTP: `GET /invitations` (success 200)
- CLI: `aws securityhub list-invitations`
- boto3: `list_invitations` (client `securityhub`)
- IAM actions: `securityhub:ListInvitations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Invitations`, pageSize `MaxResults`

Request (`ListInvitationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 | The maximum number of items to return in the response. |
| `NextToken` | string | query `NextToken` | no |  | The token that is required for pagination. On your first call to the `ListInvitations` operation, set the value of this parameter to `NULL`.<br>For subsequent calls to the operation, to continue listing data, set the value of this parameter to the value returned from the previous response. |

Response (`ListInvitationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Invitations` | list<[Invitation](shapes-6.md#invitation)> | body |  | The details of the invitations returned by the operation. |
| `NextToken` | string | body | pattern `\S` | The pagination token to use to request the next page of results. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

### `ListMembers`

- Lists details about all member accounts for the current Security Hub CSPM administrator account.<br>The results include both member accounts that belong to an organization and member accounts that were invited manually.
- HTTP: `GET /members` (success 200)
- CLI: `aws securityhub list-members`
- boto3: `list_members` (client `securityhub`)
- IAM actions: `securityhub:ListMembers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Members`, pageSize `MaxResults`

Request (`ListMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `OnlyAssociated` | boolean | query `OnlyAssociated` | no |  | Specifies which member accounts to include in the response based on their relationship status with the administrator account. The default value is `TRUE`.<br>If `OnlyAssociated` is set to `TRUE`, the response includes member accounts whose relationship status with the administrator account is set to `ENABLED`.<br>If `OnlyAssociated` is set to `FALSE`, the response includes all existing member accounts. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..50 | The maximum number of items to return in the response. |
| `NextToken` | string | query `NextToken` | no |  | The token that is required for pagination. On your first call to the `ListMembers` operation, set the value of this parameter to `NULL`.<br>For subsequent calls to the operation, to continue listing data, set the value of this parameter to the value returned from the previous response. |

Response (`ListMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Members` | list<[Member](shapes-6.md#member)> | body |  | Member details returned by the operation. |
| `NextToken` | string | body | pattern `\S` | The pagination token to use to request the next page of results. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

### `ListOrganizationAdminAccounts`

- Lists the Security Hub CSPM administrator accounts. Can only be called by the organization management account.
- HTTP: `GET /organization/admin` (success 200)
- CLI: `aws securityhub list-organization-admin-accounts`
- boto3: `list_organization_admin_accounts` (client `securityhub`)
- IAM actions: `securityhub:ListOrganizationAdminAccounts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AdminAccounts`, pageSize `MaxResults`

Request (`ListOrganizationAdminAccountsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `MaxResults` | integer | query `MaxResults` | no | range 1..10 | The maximum number of items to return in the response. |
| `NextToken` | string | query `NextToken` | no |  | The token that is required for pagination. On your first call to the `ListOrganizationAdminAccounts` operation, set the value of this parameter to `NULL`. For subsequent calls to the operation, to continue listing data, set the value of this parameter to the value returned from the previous response. |
| `Feature` | [SecurityHubFeature](shapes-7.md#securityhubfeature) | query `Feature` | no |  | The feature where the delegated administrator account is listed. Defaults to Security Hub CSPM if not specified. |

Response (`ListOrganizationAdminAccountsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AdminAccounts` | list<[AdminAccount](shapes-1.md#adminaccount)> | body |  | The list of Security Hub CSPM administrator accounts. |
| `NextToken` | string | body |  | The pagination token to use to request the next page of results. |
| `Feature` | [SecurityHubFeature](shapes-7.md#securityhubfeature) | body |  | The feature where the delegated administrator account is listed. Defaults to Security Hub CSPM CSPM if not specified. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

Example from the model (`smithy.api#examples` of `ListOrganizationAdminAccounts`, lines 38124-38137 of the model file, verbatim): To list administrator acccounts for an organization

```json
          {
            "title": "To list administrator acccounts for an organization",
            "documentation": "The following example lists the Security  Hub administrator accounts for an organization. Only the organization management account can call this operation.",
            "output": {
              "AdminAccounts": [
                {
                  "AccountId": "777788889999"
                },
                {
                  "Status": "ENABLED"
                }
              ]
            }
          }
```

### `ListSecurityControlDefinitions`

- Lists all of the security controls that apply to a specified standard.
- HTTP: `GET /securityControls/definitions` (success 200)
- CLI: `aws securityhub list-security-control-definitions`
- boto3: `list_security_control_definitions` (client `securityhub`)
- IAM actions: `securityhub:ListSecurityControlDefinitions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SecurityControlDefinitions`, pageSize `MaxResults`

Request (`ListSecurityControlDefinitionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `StandardsArn` | string | query `StandardsArn` | no | pattern `\S` | The Amazon Resource Name (ARN) of the standard that you want to view controls for. |
| `NextToken` | string | query `NextToken` | no |  | Optional pagination parameter. |
| `MaxResults` | integer | query `MaxResults` | no | range 1..100 | An optional parameter that limits the total results of the API response to the specified number. If this parameter isn't provided in the request, the results include the first 25 security controls that apply to the specified standard. The results also include a `NextToken` parameter that you can use in a subsequent API call to get the next 25 controls. This repeats until all controls for the standard are returned. |
| `Providers` | list<[SecurityControlsProvider](shapes-7.md#securitycontrolsprovider)> | query `Providers` | no |  | A list of cloud providers to filter the security control definitions by. For example, specify `Azure` to return only controls that evaluate Azure resources, or `GCP` to return only controls that evaluate GCP resources. |

Response (`ListSecurityControlDefinitionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `SecurityControlDefinitions` | list<[SecurityControlDefinition](shapes-8.md#securitycontroldefinition)> | body |  | An array of controls that apply to the specified standard. |
| `NextToken` | string | body |  | A pagination parameter that's included in the response only if it was included in the request. |

Errors: [`InternalException`](shapes-6.md#internalexception), [`InvalidAccessException`](shapes-6.md#invalidaccessexception), [`InvalidInputException`](shapes-6.md#invalidinputexception), [`LimitExceededException`](shapes-6.md#limitexceededexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/securityhub/service/2018-10-26/securityhub-2018-10-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `GetMasterAccount` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API has been deprecated, use GetAdministratorAccount API instead.").
- Mentions deprecation: input members of the operation `GetFindings`: the model description of `Filters` says "Note that in the available filter fields, WorkflowState is deprecated. To search for a finding based on its workflow status, use WorkflowStatus." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_securityhub.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/securityhub/2018-10-26/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 7 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/securityhub/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
