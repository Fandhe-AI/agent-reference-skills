---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/inspector2/service/2020-06-08/inspector2-2020-06-08.json
---

# Inspector2 operations (inspector2) (part 2/2)

## Signature / Usage

Operations of `inspector2` (sdkId `Inspector2`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListCisScanResultsAggregatedByTargetResource`

- Lists scan results aggregated by a target resource.
- HTTP: `POST /cis/scan-result/resource/list` (success 200)
- CLI: `aws inspector2 list-cis-scan-results-aggregated-by-target-resource`
- boto3: `list_cis_scan_results_aggregated_by_target_resource` (client `inspector2`)
- IAM actions: `inspector2:ListCisScanResultsAggregatedByTargetResource`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `targetResourceAggregations`, pageSize `maxResults`

Request (`ListCisScanResultsAggregatedByTargetResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanArn` | string | body | yes | pattern `^arn:aws(-us-gov\|-cn)?:inspector2:[-.a-z0-9]{0,20}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/cis-scan/[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}$` | The scan ARN. |
| `filterCriteria` | [CisScanResultsAggregatedByTargetResourceFilterCriteria](shapes-3.md#cisscanresultsaggregatedbytargetresourcefiltercriteria) | body | no |  | The filter criteria. |
| `sortBy` | [CisScanResultsAggregatedByTargetResourceSortBy](shapes-1.md#cisscanresultsaggregatedbytargetresourcesortby) | body | no | model default `"FAILED_COUNTS"` | The sort by order. |
| `sortOrder` | [CisSortOrder](shapes-1.md#cissortorder) | body | no |  | The sort order. |
| `nextToken` | string | body | no | length ..1000000 | The pagination token from a previous request that's used to retrieve the next page of results. |
| `maxResults` | integer | body | no | range 1..100; model default `100` | The maximum number of scan results aggregated by a target resource to be returned in a single page of results. |

Response (`ListCisScanResultsAggregatedByTargetResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `targetResourceAggregations` | list<[CisTargetResourceAggregation](shapes-2.md#cistargetresourceaggregation)> | body | length 1..1000 | The resource aggregations. |
| `nextToken` | string | body | length ..1000000 | The pagination token from a previous request that's used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

Example from the model (`smithy.api#examples` of `ListCisScanResultsAggregatedByTargetResource`, lines 14909-14935 of the model file, verbatim): Sample ListCisScanResultsAggregatedByTargetResource Call

```json
          {
            "title": "Sample ListCisScanResultsAggregatedByTargetResource Call",
            "input": {
              "scanArn": "arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38"
            },
            "output": {
              "targetResourceAggregations": [
                {
                  "scanArn": "arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
                  "targetResourceId": "i-12341234",
                  "accountId": "123412341234",
                  "targetResourceTags": {
                    "key": [
                      "value"
                    ]
                  },
                  "statusCounts": {
                    "failed": 0,
                    "skipped": 1,
                    "passed": 2
                  },
                  "platform": "AMAZON_LINUX_2",
                  "targetStatus": "COMPLETED"
                }
              ]
            }
          }
```

### `ListCisScans`

- Returns a CIS scan list.
- HTTP: `POST /cis/scan/list` (success 200)
- CLI: `aws inspector2 list-cis-scans`
- boto3: `list_cis_scans` (client `inspector2`)
- IAM actions: `inspector2:ListCisScans`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `scans`, pageSize `maxResults`

Request (`ListCisScansRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filterCriteria` | [ListCisScansFilterCriteria](shapes-3.md#listcisscansfiltercriteria) | body | no |  | The CIS scan filter criteria. |
| `detailLevel` | [ListCisScansDetailLevel](shapes-2.md#listcisscansdetaillevel) | body | no |  | The detail applied to the CIS scan. |
| `sortBy` | [ListCisScansSortBy](shapes-2.md#listcisscanssortby) | body | no | model default `"SCAN_START_DATE"` | The CIS scans sort by order. |
| `sortOrder` | [CisSortOrder](shapes-1.md#cissortorder) | body | no |  | The CIS scans sort order. |
| `nextToken` | string | body | no | length ..1000000 | The pagination token from a previous request that's used to retrieve the next page of results. |
| `maxResults` | integer | body | no | range 1..100; model default `100` | The maximum number of results to be returned. |

Response (`ListCisScansResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scans` | list<[CisScan](shapes-1.md#cisscan)> | body | length ..50 | The CIS scans. |
| `nextToken` | string | body | length ..1000000 | The pagination token from a previous request that's used to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

Example from the model (`smithy.api#examples` of `ListCisScans`, lines 15042-15070 of the model file, verbatim): Sample ListCisScans Call

```json
          {
            "title": "Sample ListCisScans Call",
            "input": {},
            "output": {
              "scans": [
                {
                  "scanArn": "arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-scan/624b746d-e080-44ae-8c1d-48e653365a38",
                  "scanConfigurationArn": "arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-configuration/624b746d-e080-44ae-8c1d-48e653365a38",
                  "status": "COMPLETED",
                  "scanName": "sample",
                  "scanDate": "2023-04-12T23:20:50.52Z",
                  "failedChecks": 2,
                  "totalChecks": 150,
                  "targets": {
                    "accountIds": [
                      "123412341234"
                    ],
                    "targetResourceTags": {
                      "key": [
                        "value"
                      ]
                    }
                  },
                  "scheduledBy": "Delegated Admin",
                  "securityLevel": "LEVEL_1"
                }
              ]
            }
          }
```

### `ListCodeSecurityIntegrations`

- Lists all code security integrations in your account.
- HTTP: `POST /codesecurity/integration/list` (success 200)
- CLI: `aws inspector2 list-code-security-integrations`
- boto3: `list_code_security_integrations` (client `inspector2`)
- IAM actions: `inspector2:ListCodeSecurityIntegrations`

Request (`ListCodeSecurityIntegrationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the NextToken value returned from the previous request to continue listing results after the first page. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. |

Response (`ListCodeSecurityIntegrationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `integrations` | list<[CodeSecurityIntegrationSummary](shapes-2.md#codesecurityintegrationsummary)> | body | length 0..100 | A list of code security integration summaries. |
| `nextToken` | string | body |  | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the NextToken value returned from the previous request to continue listing results after the first page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListCodeSecurityScanConfigurationAssociations`

- Lists the associations between code repositories and Amazon Inspector code security scan configurations.
- HTTP: `POST /codesecurity/scan-configuration/associations/list` (success 200)
- CLI: `aws inspector2 list-code-security-scan-configuration-associations`
- boto3: `list_code_security_scan_configuration_associations` (client `inspector2`)
- IAM actions: `inspector2:ListCodeSecurityScanConfigurationAssociations`

Request (`ListCodeSecurityScanConfigurationAssociationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanConfigurationArn` | string | body | yes | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/codesecurity-configuration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the scan configuration to list associations for. |
| `nextToken` | string | query `nextToken` | no | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the `NextToken` value returned from the previous request to continue listing results after the first page. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in the response. If your request would return more than the maximum the response will return a `nextToken` value, use this value when you call the action again to get the remaining results. |

Response (`ListCodeSecurityScanConfigurationAssociationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `associations` | list<[CodeSecurityScanConfigurationAssociationSummary](shapes-1.md#codesecurityscanconfigurationassociationsummary)> | body |  | A list of associations between code repositories and scan configurations. |
| `nextToken` | string | body | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the `NextToken` value returned from the previous request to continue listing results after the first page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListCodeSecurityScanConfigurations`

- Lists all code security scan configurations in your account.
- HTTP: `POST /codesecurity/scan-configuration/list` (success 200)
- CLI: `aws inspector2 list-code-security-scan-configurations`
- boto3: `list_code_security_scan_configurations` (client `inspector2`)
- IAM actions: `inspector2:ListCodeSecurityScanConfigurations`

Request (`ListCodeSecurityScanConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `nextToken` | string | query `nextToken` | no | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the NextToken value returned from the previous request to continue listing results after the first page. |
| `maxResults` | integer | query `maxResults` | no | range 1..100 | The maximum number of results to return in a single call. |

Response (`ListCodeSecurityScanConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `configurations` | list<[CodeSecurityScanConfigurationSummary](shapes-2.md#codesecurityscanconfigurationsummary)> | body |  | A list of code security scan configuration summaries. |
| `nextToken` | string | body | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request. For subsequent calls, use the NextToken value returned from the previous request to continue listing results after the first page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListConnectorScanConfigurations`

- Lists scan configurations for Amazon Web Services Config connectors. Results are paginated. Use the `nextToken` parameter to retrieve the next page of results.
- HTTP: `POST /connectorscanconfigurations/list` (success 200)
- CLI: `aws inspector2 list-connector-scan-configurations`
- boto3: `list_connector_scan_configurations` (client `inspector2`)
- IAM actions: `inspector2:ListConnectorScanConfigurations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `scanConfigurations`
- Read-only

Request (`ListConnectorScanConfigurationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `awsConfigConnectorArns` | list<string> | body | no | length 1..10 | The list of Amazon Web Services Config connector ARNs to filter results. |
| `maxResults` | integer | body | no | range 1..50 | The maximum number of results to return in a single call. Valid range is 1 to 50. To retrieve the remaining results, make another request with the `nextToken` value returned from this request. |
| `nextToken` | string | body | no | length 1..1024; sensitive | A token to use for paginating results. Set this value to null for the first request. For subsequent calls, use the `nextToken` value returned from the previous request. |

Response (`ListConnectorScanConfigurationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scanConfigurations` | list<[ConnectorScanConfigurationItem](shapes-1.md#connectorscanconfigurationitem)> | body |  | A list of scan configuration items. |
| `nextToken` | string | body | length 1..1024; sensitive | A pagination token. If this value is not null, there are additional results available. Use this token in the `nextToken` parameter of a subsequent request to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

Example from the model (`smithy.api#examples` of `ListConnectorScanConfigurations`, lines 15543-15567 of the model file, verbatim): List scan configurations for a specific AWS Config connector

```json
          {
            "title": "List scan configurations for a specific AWS Config connector",
            "input": {
              "awsConfigConnectorArns": [
                "arn:aws:config:us-east-1:123456789012:connector/azure/a7bc5463-04ce-4b52-901e-f26f7292a4a7/2fbed4bd-5b95-4947-a751-8defc76ecdae"
              ],
              "maxResults": 10
            },
            "output": {
              "scanConfigurations": [
                {
                  "awsConfigConnectorArn": "arn:aws:config:us-east-1:123456789012:connector/azure/a7bc5463-04ce-4b52-901e-f26f7292a4a7/2fbed4bd-5b95-4947-a751-8defc76ecdae",
                  "connectorArns": [
                    "arn:aws:inspector2:us-east-1:123456789012:connector/6ccf8549-b52b-57ca-bf52-a2266da3c53a"
                  ],
                  "scanConfiguration": {
                    "containerImageScanning": {
                      "pushDuration": "DAYS_30",
                      "pullDuration": "DAYS_14"
                    }
                  }
                }
              ]
            }
          }
```

### `ListConnectors`

- Lists connectors in your account. Results are paginated. Use the `nextToken` parameter to retrieve the next page of results.
- HTTP: `POST /connector/list` (success 200)
- CLI: `aws inspector2 list-connectors`
- boto3: `list_connectors` (client `inspector2`)
- IAM actions: `inspector2:ListConnectors`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListConnectorsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no |  | The maximum number of results to return in a single call. To retrieve the remaining results, make another request with the `nextToken` value returned from this request. |
| `nextToken` | string | body | no | length 1..1024; sensitive | A token to use for paginating results. Set this value to null for the first request. For subsequent calls, use the `nextToken` value returned from the previous request. |
| `filterCriteria` | [ConnectorFilterCriteria](shapes-2.md#connectorfiltercriteria) | body | no |  | The filter criteria to apply to the list of connectors. |

Response (`ListConnectorsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[Connector](shapes-2.md#connector)> | body |  | A list of connectors. |
| `nextToken` | string | body | length 1..1024; sensitive | A pagination token. If this value is not null, there are additional results available. Use this token in the `nextToken` parameter of a subsequent request to retrieve the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

Example from the model (`smithy.api#examples` of `ListConnectors`, lines 15664-15713 of the model file, verbatim): List all Azure customer-managed connectors

```json
          {
            "title": "List all Azure customer-managed connectors",
            "input": {
              "maxResults": 10,
              "filterCriteria": {
                "provider": [
                  {
                    "comparison": "EQUALS",
                    "value": "AZURE"
                  }
                ],
                "connectorType": [
                  {
                    "comparison": "EQUALS",
                    "value": "CUSTOMER_MANAGED"
                  }
                ]
              }
            },
            "output": {
              "items": [
                {
                  "connectorArn": "arn:aws:inspector2:us-east-1:123456789012:connector/6ccf8549-b52b-57ca-bf52-a2266da3c53a",
                  "name": "my-azure-connector",
                  "description": "Azure subscription scanner",
                  "provider": "AZURE",
                  "enablementStatus": "ENABLED",
                  "health": {
                    "connectorStatus": "CONNECTED",
                    "lastCheckedAt": "2026-04-20T21:57:06.400Z"
                  },
                  "createdAt": "2026-04-20T21:00:00.000Z",
                  "updatedAt": "2026-04-20T21:57:06.400Z",
                  "azureRegions": [
                    "eastus"
                  ],
                  "awsConfigConnectorArn": "arn:aws:config:us-east-1:123456789012:connector/azure/a7bc5463-04ce-4b52-901e-f26f7292a4a7/2fbed4bd-5b95-4947-a751-8defc76ecdae",
                  "scopeConfiguration": {
                    "vmScanning": {
                      "scopeType": "SUBSCRIPTION",
                      "scopeValues": [
                        "552802f5-1492-4184-bbae-7291c9939b16"
                      ],
                      "state": "ACTIVE"
                    }
                  }
                }
              ]
            }
          }
```

### `ListCoverage`

- Lists coverage details for your environment.
- HTTP: `POST /coverage/list` (success 200)
- CLI: `aws inspector2 list-coverage`
- boto3: `list_coverage` (client `inspector2`)
- IAM actions: `inspector2:ListCoverage`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `coveredResources`

Request (`ListCoverageRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..200 | The maximum number of results the response can return. If your request would return more than the maximum the response will return a `nextToken` value, use this value when you call the action again to get the remaining results. |
| `nextToken` | string | body | no | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. If your response returns more than the `maxResults` maximum value it will also return a `nextToken` value. For subsequent calls, use the `nextToken` value returned from the previous request to continue listing results after the first page. |
| `filterCriteria` | [CoverageFilterCriteria](shapes-1.md#coveragefiltercriteria) | body | no |  | An object that contains details on the filters to apply to the coverage data for your environment. |

Response (`ListCoverageResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the `NextToken` value returned from the previous request to continue listing results after the first page. |
| `coveredResources` | list<[CoveredResource](shapes-3.md#coveredresource)> | body |  | An object that contains details on the covered resources in your environment. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListCoverageStatistics`

- Lists Amazon Inspector coverage statistics for your environment.
- HTTP: `POST /coverage/statistics/list` (success 200)
- CLI: `aws inspector2 list-coverage-statistics`
- boto3: `list_coverage_statistics` (client `inspector2`)
- IAM actions: `inspector2:ListCoverageStatistics`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `countsByGroup`

Request (`ListCoverageStatisticsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filterCriteria` | [CoverageFilterCriteria](shapes-1.md#coveragefiltercriteria) | body | no |  | An object that contains details on the filters to apply to the coverage data for your environment. |
| `groupBy` | string | body | no |  | The value to group the results by. For multi-cloud resources, use `PROVIDER`, `PROVIDER_ACCOUNT_ID` (Azure subscription ID or Google Cloud Platform (GCP) project ID), `PROVIDER_ORG_ID` (Azure tenant ID or Google Cloud Platform (GCP) organization ID), or `PROVIDER_REGION`. |
| `nextToken` | string | body | no | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the `NextToken` value returned from the previous request to continue listing results after the first page. |

Response (`ListCoverageStatisticsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `countsByGroup` | list<[Counts](shapes-1.md#counts)> | body | length 1..5 | An array with the number for each group. |
| `totalCounts` | long | body |  | The total number for all groups. |
| `nextToken` | string | body | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the `NextToken` value returned from the previous request to continue listing results after the first page. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListDelegatedAdminAccounts`

- Lists information about the Amazon Inspector delegated administrator of your organization.
- HTTP: `POST /delegatedadminaccounts/list` (success 200)
- CLI: `aws inspector2 list-delegated-admin-accounts`
- boto3: `list_delegated_admin_accounts` (client `inspector2`)
- IAM actions: `inspector2:ListDelegatedAdminAccounts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `delegatedAdminAccounts`

Request (`ListDelegatedAdminAccountsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..5 | The maximum number of results the response can return. If your request would return more than the maximum the response will return a `nextToken` value, use this value when you call the action again to get the remaining results. |
| `nextToken` | string | body | no | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. If your response returns more than the `maxResults` maximum value it will also return a `nextToken` value. For subsequent calls, use the `nextToken` value returned from the previous request to continue listing results after the first page. |

Response (`ListDelegatedAdminAccountsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `delegatedAdminAccounts` | list<[DelegatedAdminAccount](shapes-1.md#delegatedadminaccount)> | body | length 0..5 | Details of the Amazon Inspector delegated administrator of your organization. |
| `nextToken` | string | body | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the `NextToken` value returned from the previous request to continue listing results after the first page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListFilters`

- Lists the filters associated with your account.
- HTTP: `POST /filters/list` (success 200)
- CLI: `aws inspector2 list-filters`
- boto3: `list_filters` (client `inspector2`)
- IAM actions: `inspector2:ListFilters`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `filters`

Request (`ListFiltersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `arns` | list<string> | body | no |  | The Amazon resource number (ARN) of the filter. |
| `action` | string | body | no |  | The action the filter applies to matched findings. |
| `nextToken` | string | body | no | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. If your response returns more than the `maxResults` maximum value it will also return a `nextToken` value. For subsequent calls, use the `nextToken` value returned from the previous request to continue listing results after the first page. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of results the response can return. If your request would return more than the maximum the response will return a `nextToken` value, use this value when you call the action again to get the remaining results. |

Response (`ListFiltersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `filters` | list<[Filter](shapes-3.md#filter)> | body |  | Contains details on the filters associated with your account. |
| `nextToken` | string | body | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the `NextToken` value returned from the previous request to continue listing results after the first page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListFindingAggregations`

- Lists aggregated finding data for your environment based on specific criteria.
- HTTP: `POST /findings/aggregation/list` (success 200)
- CLI: `aws inspector2 list-finding-aggregations`
- boto3: `list_finding_aggregations` (client `inspector2`)
- IAM actions: `inspector2:ListFindingAggregations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `responses`

Request (`ListFindingAggregationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `aggregationType` | string | body | yes |  | The type of the aggregation request. |
| `nextToken` | string | body | no | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. If your response returns more than the `maxResults` maximum value it will also return a `nextToken` value. For subsequent calls, use the `nextToken` value returned from the previous request to continue listing results after the first page. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of results the response can return. If your request would return more than the maximum the response will return a `nextToken` value, use this value when you call the action again to get the remaining results. |
| `accountIds` | list<[StringFilter](shapes-2.md#stringfilter)> | body | no | length 1..10 | The Amazon Web Services account IDs to retrieve finding aggregation data for. |
| `aggregationRequest` | [AggregationRequest](shapes-3.md#aggregationrequest) | body | no |  | Details of the aggregation request that is used to filter your aggregation results. |

Response (`ListFindingAggregationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `aggregationType` | string | body |  | The type of aggregation to perform. |
| `responses` | list<[AggregationResponse](shapes-3.md#aggregationresponse)> | body |  | Objects that contain the results of an aggregation operation. |
| `nextToken` | string | body | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the `NextToken` value returned from the previous request to continue listing results after the first page. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListFindings`

- Lists findings for your environment.
- HTTP: `POST /findings/list` (success 200)
- CLI: `aws inspector2 list-findings`
- boto3: `list_findings` (client `inspector2`)
- IAM actions: `inspector2:ListFindings`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `findings`

Request (`ListFindingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..100 | The maximum number of results the response can return. If your request would return more than the maximum the response will return a `nextToken` value, use this value when you call the action again to get the remaining results. |
| `nextToken` | string | body | no | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. If your response returns more than the `maxResults` maximum value it will also return a `nextToken` value. For subsequent calls, use the `nextToken` value returned from the previous request to continue listing results after the first page. |
| `filterCriteria` | [FilterCriteria](shapes-3.md#filtercriteria) | body | no |  | Details on the filters to apply to your finding results. |
| `sortCriteria` | [SortCriteria](shapes-2.md#sortcriteria) | body | no |  | Details on the sort criteria to apply to your finding results. |

Response (`ListFindingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the `NextToken` value returned from the previous request to continue listing results after the first page. |
| `findings` | list<[Finding](shapes-3.md#finding)> | body | length ..25 | Contains details on the findings in your environment. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListMembers`

- List members associated with the Amazon Inspector delegated administrator for your organization.
- HTTP: `POST /members/list` (success 200)
- CLI: `aws inspector2 list-members`
- boto3: `list_members` (client `inspector2`)
- IAM actions: `inspector2:ListMembers`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `members`

Request (`ListMembersRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `onlyAssociated` | boolean | body | no |  | Specifies whether to list only currently associated members if `True` or to list all members within the organization if `False`. |
| `maxResults` | integer | body | no | range 1..50 | The maximum number of results the response can return. If your request would return more than the maximum the response will return a `nextToken` value, use this value when you call the action again to get the remaining results. |
| `nextToken` | string | body | no | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. If your response returns more than the `maxResults` maximum value it will also return a `nextToken` value. For subsequent calls, use the `nextToken` value returned from the previous request to continue listing results after the first page. |

Response (`ListMembersResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `members` | list<[Member](shapes-2.md#member)> | body | length 0..50 | An object that contains details for each member account. |
| `nextToken` | string | body | length ..1000000 | The pagination parameter to be used on the next list operation to retrieve more items. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListOnDemandScans`

- Lists the on-demand scans for a resource.
- HTTP: `POST /ondemand/scans` (success 200)
- CLI: `aws inspector2 list-on-demand-scans`
- boto3: `list_on_demand_scans` (client `inspector2`)
- IAM actions: `inspector2:ListOnDemandScans`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListOnDemandScansRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceId` | string | body | yes | length 10..1024; pattern `(^arn:.*:ecr:.*:\d{12}:repository\/[a-zA-Z0-9._\/-]+(\/sha256:[a-z0-9]{64})?$)\|(^i-([a-z0-9]{8}\|[a-z0-9]{17}\|\\*)$\|(^arn:(aws[a-zA-Z-]*)?:lambda:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$)\|(^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:codesecurity-integration\/[a-f0-9-]{36}\/project-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$))\|(^\/subscriptions\/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}\/resourcegroups\/[a-z0-9_\-\.()]+\/providers\/(microsoft\.compute\/virtualmachines\/[a-z0-9_\-]+\|microsoft\.web\/sites\/[a-z0-9_\-]+\|microsoft\.containerregistry\/registries\/[a-z0-9_\-]+(\/repositories\/[a-z0-9_\-\/]+\/images?\/sha256:[a-f0-9]{64})?)$)` | The ID of the resource whose on-demand scans are being listed. |
| `resourceType` | [OnDemandResourceType](shapes-2.md#ondemandresourcetype) | body | yes |  | The type of the resource whose on-demand scans are being listed. |
| `maxResults` | integer | body | no | range 1..100 | The maximum number of results to return in a single page of the response. |
| `nextToken` | string | body | no | length 1..1000000 | A pagination token from a previous response used to retrieve the next page of results. |

Response (`ListOnDemandScansResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `items` | list<[OnDemandScan](shapes-2.md#ondemandscan)> | body |  | The list of on-demand scans that match the request. |
| `nextToken` | string | body | length 1..1000000 | A pagination token to use in a subsequent request to retrieve the next page of results. This field is absent when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListTagsForResource`

- Lists all tags attached to a given resource.
- HTTP: `GET /tags/{resourceArn}`
- CLI: `aws inspector2 list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `inspector2`)
- IAM actions: `inspector2:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011 | The Amazon resource number (ARN) of the resource to list tags of. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body |  | The tags associated with the resource. |

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ListUsageTotals`

- Lists the Amazon Inspector usage totals over the last 30 days.
- HTTP: `POST /usage/list` (success 200)
- CLI: `aws inspector2 list-usage-totals`
- boto3: `list_usage_totals` (client `inspector2`)
- IAM actions: `inspector2:ListUsageTotals`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `totals`

Request (`ListUsageTotalsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `maxResults` | integer | body | no | range 1..500 | The maximum number of results the response can return. If your request would return more than the maximum the response will return a `nextToken` value, use this value when you call the action again to get the remaining results. |
| `nextToken` | string | body | no | length 1.. | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. If your response returns more than the `maxResults` maximum value it will also return a `nextToken` value. For subsequent calls, use the `nextToken` value returned from the previous request to continue listing results after the first page. |
| `accountIds` | list<string> | body | no | length 1..7000 | The Amazon Web Services account IDs to retrieve usage totals for. |

Response (`ListUsageTotalsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | body | length 1.. | The pagination parameter to be used on the next list operation to retrieve more items. |
| `totals` | list<[UsageTotal](shapes-3.md#usagetotal)> | body |  | An object with details on the total usage for the requested account. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `ResetEncryptionKey`

- Resets an encryption key. After the key is reset your resources will be encrypted by an Amazon Web Services owned key.
- HTTP: `PUT /encryptionkey/reset` (success 200)
- CLI: `aws inspector2 reset-encryption-key`
- boto3: `reset_encryption_key` (client `inspector2`)
- IAM actions: `inspector2:ResetEncryptionKey`
- Idempotent

Request (`ResetEncryptionKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanType` | string | body | yes |  | The scan type the key encrypts. |
| `resourceType` | string | body | yes |  | The resource type the key encrypts. |

Response (`ResetEncryptionKeyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `SearchVulnerabilities`

- Lists Amazon Inspector coverage details for a specific vulnerability.
- HTTP: `POST /vulnerabilities/search` (success 200)
- CLI: `aws inspector2 search-vulnerabilities`
- boto3: `search_vulnerabilities` (client `inspector2`)
- IAM actions: `inspector2:SearchVulnerabilities`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `vulnerabilities`

Request (`SearchVulnerabilitiesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `filterCriteria` | [SearchVulnerabilitiesFilterCriteria](shapes-2.md#searchvulnerabilitiesfiltercriteria) | body | yes |  | The criteria used to filter the results of a vulnerability search. |
| `nextToken` | string | body | no | length ..1000000 | A token to use for paginating results that are returned in the response. Set the value of this parameter to null for the first request to a list action. For subsequent calls, use the `NextToken` value returned from the previous request to continue listing results after the first page. |

Response (`SearchVulnerabilitiesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `vulnerabilities` | list<[Vulnerability](shapes-3.md#vulnerability)> | body | length 0..1 | Details about the listed vulnerability. |
| `nextToken` | string | body | length ..1000000 | The pagination parameter to be used on the next list operation to retrieve more items. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `SendCisSessionHealth`

- Sends a CIS session health. This API is used by the Amazon Inspector SSM plugin to communicate with the Amazon Inspector service. The Amazon Inspector SSM plugin calls this API to start a CIS scan session for the scan ID supplied by the service.
- HTTP: `PUT /cissession/health/send` (success 200)
- CLI: `aws inspector2 send-cis-session-health`
- boto3: `send_cis_session_health` (client `inspector2`)
- IAM actions: `inspector2:SendCisSessionHealth`
- Idempotent

Request (`SendCisSessionHealthRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanJobId` | string | body | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique identifier for the scan job. |
| `sessionToken` | string | body | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique token that identifies the CIS session. |

Response (`SendCisSessionHealthResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `SendCisSessionTelemetry`

- Sends a CIS session telemetry. This API is used by the Amazon Inspector SSM plugin to communicate with the Amazon Inspector service. The Amazon Inspector SSM plugin calls this API to start a CIS scan session for the scan ID supplied by the service.
- HTTP: `PUT /cissession/telemetry/send` (success 200)
- CLI: `aws inspector2 send-cis-session-telemetry`
- boto3: `send_cis_session_telemetry` (client `inspector2`)
- IAM actions: `inspector2:SendCisSessionTelemetry`
- Idempotent

Request (`SendCisSessionTelemetryRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanJobId` | string | body | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique identifier for the scan job. |
| `sessionToken` | string | body | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique token that identifies the CIS session. |
| `messages` | list<[CisSessionMessage](shapes-1.md#cissessionmessage)> | body | yes | length 1..150 | The CIS session telemetry messages. |

Response (`SendCisSessionTelemetryResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartCisSession`

- Starts a CIS session. This API is used by the Amazon Inspector SSM plugin to communicate with the Amazon Inspector service. The Amazon Inspector SSM plugin calls this API to start a CIS scan session for the scan ID supplied by the service.
- HTTP: `PUT /cissession/start` (success 200)
- CLI: `aws inspector2 start-cis-session`
- boto3: `start_cis_session` (client `inspector2`)
- IAM actions: `inspector2:StartCisSession`
- Idempotent

Request (`StartCisSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanJobId` | string | body | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique identifier for the scan job. |
| `message` | [StartCisSessionMessage](shapes-2.md#startcissessionmessage) | body | yes |  | The start CIS session message. |

Response (`StartCisSessionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartCodeSecurityScan`

- Initiates a code security scan on a specified repository.
- HTTP: `POST /codesecurity/scan/start` (success 200)
- CLI: `aws inspector2 start-code-security-scan`
- boto3: `start_code_security_scan` (client `inspector2`)
- IAM actions: `inspector2:StartCodeSecurityScan`

Request (`StartCodeSecurityScanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `clientToken` | string | body | no | length 1..64; pattern `^[\S]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `resource` | [CodeSecurityResource](shapes-1.md#codesecurityresource) | body | yes |  | The resource identifier for the code repository to scan. |

Response (`StartCodeSecurityScanResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scanId` | string | body | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique identifier of the initiated scan. |
| `status` | [CodeScanStatus](shapes-1.md#codescanstatus) | body |  | The current status of the initiated scan. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StartOnDemandScan`

- Starts an on-demand scan of the specified resource, such as an Amazon Machine Image (AMI).
- HTTP: `POST /ondemand/scan` (success 202)
- CLI: `aws inspector2 start-on-demand-scan`
- boto3: `start_on_demand_scan` (client `inspector2`)
- IAM actions: `inspector2:StartOnDemandScan`

Request (`StartOnDemandScanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceId` | string | body | yes | length 10..1024; pattern `(^arn:.*:ecr:.*:\d{12}:repository\/[a-zA-Z0-9._\/-]+(\/sha256:[a-z0-9]{64})?$)\|(^i-([a-z0-9]{8}\|[a-z0-9]{17}\|\\*)$\|(^arn:(aws[a-zA-Z-]*)?:lambda:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:function:[a-zA-Z0-9-_\.]+(:(\$LATEST\|[a-zA-Z0-9-_]+))?$)\|(^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:codesecurity-integration\/[a-f0-9-]{36}\/project-[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$))\|(^\/subscriptions\/[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}\/resourcegroups\/[a-z0-9_\-\.()]+\/providers\/(microsoft\.compute\/virtualmachines\/[a-z0-9_\-]+\|microsoft\.web\/sites\/[a-z0-9_\-]+\|microsoft\.containerregistry\/registries\/[a-z0-9_\-]+(\/repositories\/[a-z0-9_\-\/]+\/images?\/sha256:[a-f0-9]{64})?)$)` | The ID of the resource to scan on demand. |
| `resourceType` | [OnDemandResourceType](shapes-2.md#ondemandresourcetype) | body | yes |  | The type of the resource to scan on demand. |
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`StartOnDemandScanResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scanId` | string | body | length 1..64; pattern `^[a-z0-9]+$` | The unique identifier assigned to the on-demand scan that was started. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `StopCisSession`

- Stops a CIS session. This API is used by the Amazon Inspector SSM plugin to communicate with the Amazon Inspector service. The Amazon Inspector SSM plugin calls this API to stop a CIS scan session for the scan ID supplied by the service.
- HTTP: `PUT /cissession/stop` (success 200)
- CLI: `aws inspector2 stop-cis-session`
- boto3: `stop_cis_session` (client `inspector2`)
- IAM actions: `inspector2:StopCisSession`
- Idempotent

Request (`StopCisSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanJobId` | string | body | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | A unique identifier for the scan job. |
| `sessionToken` | string | body | yes | pattern `^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$` | The unique token that identifies the CIS session. |
| `message` | [StopCisSessionMessage](shapes-2.md#stopcissessionmessage) | body | yes |  | The stop CIS session message. |

Response (`StopCisSessionResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `TagResource`

- Adds tags to a resource.
- HTTP: `POST /tags/{resourceArn}`
- CLI: `aws inspector2 tag-resource`
- boto3: `tag_resource` (client `inspector2`)
- IAM actions: `inspector2:TagResource`
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource to apply a tag to. |
| `tags` | map<string, string> | body | yes |  | The tags to be added to a resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UntagResource`

- Removes tags from a resource.
- HTTP: `DELETE /tags/{resourceArn}`
- CLI: `aws inspector2 untag-resource`
- boto3: `untag_resource` (client `inspector2`)
- IAM actions: `inspector2:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) for the resource to remove tags from. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..50 | The tag keys to remove from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateCisScanConfiguration`

- Updates a CIS scan configuration.
- HTTP: `POST /cis/scan-configuration/update` (success 200)
- CLI: `aws inspector2 update-cis-scan-configuration`
- boto3: `update_cis_scan_configuration` (client `inspector2`)
- IAM actions: `inspector2:UpdateCisScanConfiguration`

Request (`UpdateCisScanConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanConfigurationArn` | string | body | yes | pattern `^arn:aws(-us-gov\|-cn)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-[0-9]{1}:[0-9]{12}:owner/(o-[a-z0-9]+\|[0-9]{12})/cis-configuration/[0-9a-fA-F-]+$` | The CIS scan configuration ARN. |
| `scanName` | string | body | no | length 1..128 | The scan name for the CIS scan configuration. |
| `securityLevel` | [CisSecurityLevel](shapes-1.md#cissecuritylevel) | body | no |  | The security level for the CIS scan configuration. Security level refers to the Benchmark levels that CIS assigns to a profile. |
| `schedule` | [Schedule](shapes-3.md#schedule) | body | no |  | The schedule for the CIS scan configuration. |
| `targets` | [UpdateCisTargets](shapes-3.md#updatecistargets) | body | no |  | The targets for the CIS scan configuration. |

Response (`UpdateCisScanConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scanConfigurationArn` | string | body | pattern `^arn:aws(-us-gov\|-cn)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-[0-9]{1}:[0-9]{12}:owner/(o-[a-z0-9]+\|[0-9]{12})/cis-configuration/[0-9a-fA-F-]+$` | The CIS scan configuration ARN. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateCisScanConfiguration`, lines 22239-22267 of the model file, verbatim): Sample UpdateCisScanConfiguration Call

```json
          {
            "title": "Sample UpdateCisScanConfiguration Call",
            "input": {
              "scanConfigurationArn": "arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-configuration/624b746d-e080-44ae-8c1d-48e653365a38",
              "scanName": "sample_new",
              "securityLevel": "LEVEL_2",
              "schedule": {
                "daily": {
                  "startTime": {
                    "timeOfDay": "12:56",
                    "timezone": "UTC"
                  }
                }
              },
              "targets": {
                "accountIds": [
                  "SELF"
                ],
                "targetResourceTags": {
                  "key2": [
                    "value2"
                  ]
                }
              }
            },
            "output": {
              "scanConfigurationArn": "arn:aws:inspector2:us-east-1:123412341234:owner/123412341234/cis-configuration/624b746d-e080-44ae-8c1d-48e653365a38"
            }
          }
```

### `UpdateCodeSecurityIntegration`

- Updates an existing code security integration.<br>After calling the `CreateCodeSecurityIntegration` operation, you complete authentication and authorization with your provider. Next you call the `UpdateCodeSecurityIntegration` operation to provide the `details` to complete the integration setup
- HTTP: `POST /codesecurity/integration/update` (success 200)
- CLI: `aws inspector2 update-code-security-integration`
- boto3: `update_code_security_integration` (client `inspector2`)
- IAM actions: `inspector2:UpdateCodeSecurityIntegration`

Request (`UpdateCodeSecurityIntegrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `integrationArn` | string | body | yes | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:codesecurity-integration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the code security integration to update. |
| `details` | [UpdateIntegrationDetails](shapes-3.md#updateintegrationdetails) | body | yes |  | The updated integration details specific to the repository provider type. |

Response (`UpdateCodeSecurityIntegrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `integrationArn` | string | body | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:codesecurity-integration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the updated code security integration. |
| `status` | [IntegrationStatus](shapes-2.md#integrationstatus) | body |  | The current status of the updated code security integration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateCodeSecurityScanConfiguration`

- Updates an existing code security scan configuration.
- HTTP: `POST /codesecurity/scan-configuration/update` (success 200)
- CLI: `aws inspector2 update-code-security-scan-configuration`
- boto3: `update_code_security_scan_configuration` (client `inspector2`)
- IAM actions: `inspector2:UpdateCodeSecurityScanConfiguration`

Request (`UpdateCodeSecurityScanConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `scanConfigurationArn` | string | body | yes | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/codesecurity-configuration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the scan configuration to update. |
| `configuration` | [CodeSecurityScanConfiguration](shapes-2.md#codesecurityscanconfiguration) | body | yes |  | The updated configuration settings for the code security scan. |

Response (`UpdateCodeSecurityScanConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `scanConfigurationArn` | string | body | pattern `^arn:(aws[a-zA-Z-]*)?:inspector2:[a-z]{2}(-gov)?-[a-z]+-\d{1}:\d{12}:owner/(\d{12}\|o-[a-z0-9]{10,32})/codesecurity-configuration/[a-f0-9-]{36}$` | The Amazon Resource Name (ARN) of the updated scan configuration. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateConfiguration`

- Updates the scan configuration for your Amazon Inspector account. If you don't specify an `accountId`, this operation updates the delegated administrator's configuration and propagates it to member accounts that have not been individually configured. If you specify an `accountId`, this operation updates that member account's configuration. Only the delegated administrator can specify an `accountId`; member accounts cannot call this operation.
- HTTP: `POST /configuration/update` (success 200)
- CLI: `aws inspector2 update-configuration`
- boto3: `update_configuration` (client `inspector2`)
- IAM actions: `inspector2:UpdateConfiguration`

Request (`UpdateConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `accountId` | string | body | no | length 12..12; pattern `^\d{12}$` | The 12-digit Amazon Web Services account ID of the member account whose scan configuration you want to update. When specified, you must be the delegated administrator for this member account. If not specified, the operation updates your own configuration and propagates changes to any member accounts that have not been individually configured. |
| `ecrConfiguration` | [EcrConfiguration](shapes-1.md#ecrconfiguration) | body | no |  | Specifies how the ECR automated re-scan will be updated for your environment. |
| `ec2Configuration` | [Ec2Configuration](shapes-1.md#ec2configuration) | body | no |  | Specifies how the Amazon EC2 automated scan will be updated for your environment. |
| `amiConfiguration` | [AmiConfiguration](shapes-1.md#amiconfiguration) | body | no |  | The Amazon Machine Image (AMI) scan configuration to apply to the account. |
| `updateConfigurationInheritance` | [UpdateConfigurationInheritance](shapes-3.md#updateconfigurationinheritance) | body | no |  | Specifies which scan-type configurations to reset to the delegated administrator's inherited values for the targeted member account. Each member of this structure is independently optional. When specified, `ec2Configuration` and `ecrConfiguration` must be absent, and `accountId` must also be present. Only `INHERIT_FROM_ADMIN` is valid for each member. If not specified, the operation uses the `ec2Configuration` and `ecrConfiguration` parameters instead. |

Response (`UpdateConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateConnector`

- Updates the description or provider-specific configuration details of an existing connector.
- HTTP: `POST /connector/update` (success 200)
- CLI: `aws inspector2 update-connector`
- boto3: `update_connector` (client `inspector2`)
- IAM actions: `inspector2:UpdateConnector`
- Idempotent

Request (`UpdateConnectorRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `connectorArn` | string | body | yes | length 1..256; pattern `^arn:aws(-[a-z]+)*:inspector2:[a-z0-9-]+:[0-9]{12}:connector/([a-f0-9-]+\|aws-service-connector/.+/[a-f0-9-]+)$` | The Amazon Resource Name (ARN) of the connector to update. |
| `description` | string | body | no | length 0..200; pattern `^[^\p{C}]*$` | The updated description of the connector. |
| `providerDetail` | [ProviderDetailUpdate](shapes-2.md#providerdetailupdate) | body | no |  | The updated provider-specific configuration details for the connector. |

Response (`UpdateConnectorResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `connectorArn` | string | body | length 1..256; pattern `^arn:aws(-[a-z]+)*:inspector2:[a-z0-9-]+:[0-9]{12}:connector/([a-f0-9-]+\|aws-service-connector/.+/[a-f0-9-]+)$` | The Amazon Resource Name (ARN) of the updated connector. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateConnector`, lines 22631-22647 of the model file, verbatim): Expand the Azure regions covered by a connector

```json
          {
            "title": "Expand the Azure regions covered by a connector",
            "input": {
              "connectorArn": "arn:aws:inspector2:us-east-1:123456789012:connector/6ccf8549-b52b-57ca-bf52-a2266da3c53a",
              "providerDetail": {
                "azure": {
                  "azureRegions": [
                    "eastus",
                    "westus"
                  ]
                }
              }
            },
            "output": {
              "connectorArn": "arn:aws:inspector2:us-east-1:123456789012:connector/6ccf8549-b52b-57ca-bf52-a2266da3c53a"
            }
          }
```

### `UpdateConnectorScanConfiguration`

- Updates scan configuration settings for resources associated with an Amazon Web Services Config connector.
- HTTP: `POST /connectorscanconfiguration/update` (success 200)
- CLI: `aws inspector2 update-connector-scan-configuration`
- boto3: `update_connector_scan_configuration` (client `inspector2`)
- IAM actions: `inspector2:UpdateConnectorScanConfiguration`
- Idempotent

Request (`UpdateConnectorScanConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `awsConfigConnectorArn` | string | body | yes | length 1..512; pattern `^arn:([^:]+):config:([^:]+):([^:]+):connector/([^/]+)/([^/]+)/([^/:\s]+)$` | The ARN of the Amazon Web Services Config connector. |
| `scanConfiguration` | [ConnectorScanConfiguration](shapes-1.md#connectorscanconfiguration) | body | yes |  | The scan configuration settings to apply. |

Response (`UpdateConnectorScanConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateConnectorScanConfiguration`, lines 22729-22741 of the model file, verbatim): Set 30-day push and 14-day pull rescan durations for an Azure container registry connector

```json
          {
            "title": "Set 30-day push and 14-day pull rescan durations for an Azure container registry connector",
            "input": {
              "awsConfigConnectorArn": "arn:aws:config:us-east-1:123456789012:connector/azure/a7bc5463-04ce-4b52-901e-f26f7292a4a7/2fbed4bd-5b95-4947-a751-8defc76ecdae",
              "scanConfiguration": {
                "containerImageScanning": {
                  "pushDuration": "DAYS_30",
                  "pullDuration": "DAYS_14"
                }
              }
            },
            "output": {}
          }
```

### `UpdateEc2DeepInspectionConfiguration`

- Activates, deactivates Amazon Inspector deep inspection, or updates custom paths for your account.
- HTTP: `POST /ec2deepinspectionconfiguration/update` (success 200)
- CLI: `aws inspector2 update-ec2-deep-inspection-configuration`
- boto3: `update_ec2_deep_inspection_configuration` (client `inspector2`)
- IAM actions: `inspector2:UpdateEc2DeepInspectionConfiguration`

Request (`UpdateEc2DeepInspectionConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `activateDeepInspection` | boolean | body | no |  | Specify `TRUE` to activate Amazon Inspector deep inspection in your account, or `FALSE` to deactivate. Member accounts in an organization cannot deactivate deep inspection, instead the delegated administrator for the organization can deactivate a member account using [BatchUpdateMemberEc2DeepInspectionStatus](https://docs.aws.amazon.com/inspector/v2/APIReference/API_BatchUpdateMemberEc2DeepInspectionStatus.html). |
| `packagePaths` | list<string> | body | no | length ..5 | The Amazon Inspector deep inspection custom paths you are adding for your account. |

Response (`UpdateEc2DeepInspectionConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `packagePaths` | list<string> | body | length ..5 | The current Amazon Inspector deep inspection custom paths for your account. |
| `orgPackagePaths` | list<string> | body | length ..5 | The current Amazon Inspector deep inspection custom paths for the organization. |
| `status` | string | body |  | The status of Amazon Inspector deep inspection in your account. |
| `errorMessage` | string | body | length 1.. | An error message explaining why new Amazon Inspector deep inspection custom paths could not be added. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateEncryptionKey`

- Updates an encryption key. A `ResourceNotFoundException` means that an Amazon Web Services owned key is being used for encryption.
- HTTP: `PUT /encryptionkey/update` (success 200)
- CLI: `aws inspector2 update-encryption-key`
- boto3: `update_encryption_key` (client `inspector2`)
- IAM actions: `inspector2:UpdateEncryptionKey`
- Idempotent

Request (`UpdateEncryptionKeyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `kmsKeyId` | string | body | yes | pattern `^arn:aws(-(us-gov\|cn))?:kms:([a-z0-9][-.a-z0-9]{0,62})?:[0-9]{12}?:key/(([0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})\|(mrk-[0-9a-zA-Z]{32}))$` | A KMS key ID for the encryption key. |
| `scanType` | string | body | yes |  | The scan type for the encryption key. |
| `resourceType` | string | body | yes |  | The resource type for the encryption key. |

Response (`UpdateEncryptionKeyResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateFilter`

- Specifies the action that is to be applied to the findings that match the filter.
- HTTP: `POST /filters/update` (success 200)
- CLI: `aws inspector2 update-filter`
- boto3: `update_filter` (client `inspector2`)
- IAM actions: `inspector2:UpdateFilter`

Request (`UpdateFilterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `action` | string | body | no |  | Specifies the action that is to be applied to the findings that match the filter. |
| `description` | string | body | no | length 1..512 | A description of the filter. |
| `filterCriteria` | [FilterCriteria](shapes-3.md#filtercriteria) | body | no |  | Defines the criteria to be update in the filter. |
| `name` | string | body | no | length 1..128 | The name of the filter. |
| `filterArn` | string | body | yes | length 1..128 | The Amazon Resource Number (ARN) of the filter to update. |
| `reason` | string | body | no | length 1..512 | The reason the filter was updated. |

Response (`UpdateFilterResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body | length 1..128 | The Amazon Resource Number (ARN) of the successfully updated filter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ResourceNotFoundException`](shapes-2.md#resourcenotfoundexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateOrgEc2DeepInspectionConfiguration`

- Updates the Amazon Inspector deep inspection custom paths for your organization. You must be an Amazon Inspector delegated administrator to use this API.
- HTTP: `POST /ec2deepinspectionconfiguration/org/update` (success 200)
- CLI: `aws inspector2 update-org-ec2-deep-inspection-configuration`
- boto3: `update_org_ec2_deep_inspection_configuration` (client `inspector2`)
- IAM actions: `inspector2:UpdateOrgEc2DeepInspectionConfiguration`

Request (`UpdateOrgEc2DeepInspectionConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `orgPackagePaths` | list<string> | body | yes | length ..5 | The Amazon Inspector deep inspection custom paths you are adding for your organization. |

Response (`UpdateOrgEc2DeepInspectionConfigurationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

### `UpdateOrganizationConfiguration`

- Updates the configurations for your Amazon Inspector organization.
- HTTP: `POST /organizationconfiguration/update` (success 200)
- CLI: `aws inspector2 update-organization-configuration`
- boto3: `update_organization_configuration` (client `inspector2`)
- IAM actions: `inspector2:UpdateOrganizationConfiguration`

Request (`UpdateOrganizationConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `autoEnable` | [AutoEnable](shapes-1.md#autoenable) | body | yes |  | Defines which scan types are enabled automatically for new members of your Amazon Inspector organization. |

Response (`UpdateOrganizationConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `autoEnable` | [AutoEnable](shapes-1.md#autoenable) | body |  | The updated status of scan types automatically enabled for new members of your Amazon Inspector organization. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-2.md#internalserverexception), [`ThrottlingException`](shapes-3.md#throttlingexception), [`ValidationException`](shapes-3.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/inspector2/service/2020-06-08/inspector2-2020-06-08.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/inspector2/2020-06-08/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 4 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/inspector2/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
