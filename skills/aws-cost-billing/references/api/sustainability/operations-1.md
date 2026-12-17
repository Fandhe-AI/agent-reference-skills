---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sustainability/service/2018-05-10/sustainability-2018-05-10.json
---

# AWS Sustainability operations (sustainability)

## Signature / Usage

Operations of `sustainability` (sdkId `Sustainability`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `GetEstimatedCarbonEmissions`

- Returns estimated carbon emission values based on customer grouping and filtering parameters. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /v1/estimated-carbon-emissions` (success 200)
- CLI: `aws sustainability get-estimated-carbon-emissions`
- boto3: `get_estimated_carbon_emissions` (client `sustainability`)
- IAM actions: `sustainability:GetEstimatedCarbonEmissions`
- Paginated: pageSize `MaxResults`, inputToken `NextToken`, outputToken `NextToken`, items `Results`
- Read-only

Request (`GetEstimatedCarbonEmissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TimePeriod` | [TimePeriod](shapes-1.md#timeperiod) | body | yes |  | The date range for fetching estimated carbon emissions. The range must include the start date of a month for that month's data to be included in the response. |
| `GroupBy` | list<[Dimension](shapes-1.md#dimension)> | body | no |  | The dimensions available for grouping estimated carbon emissions. |
| `FilterBy` | [FilterExpression](shapes-1.md#filterexpression) | body | no |  | The criteria for filtering estimated carbon emissions. To determine which dimensions are available to be filtered by, you can first call GetEstimatedCarbonEmissionsDimensionValues |
| `EmissionsTypes` | list<[EmissionsType](shapes-1.md#emissionstype)> | body | no |  | The emission types to include in the results. If absent, returns `TOTAL_LBM_CARBON_EMISSIONS` and `TOTAL_MBM_CARBON_EMISSIONS` emissions types. |
| `Granularity` | [TimeGranularity](shapes-1.md#timegranularity) | body | no | model default `"MONTHLY"` | The time granularity for the results. If absent, uses `MONTHLY` time granularity. The smallest supported granularity for carbon emissions is `MONTHLY`.<br>If requesting partial time periods, data will be returned based on the smallest supported granularity. For example, requesting `2025-04-01T00:00:00Z` to `2026-04-01T00:00:00Z` with `YEARLY_CALENDAR` granularity will return the last 9 months for 2025 and the first 3 months of 2026. |
| `GranularityConfiguration` | [GranularityConfiguration](shapes-1.md#granularityconfiguration) | body | no |  | Configuration for fiscal year calculations when using `YEARLY_FISCAL` or `QUARTERLY_FISCAL` granularity. |
| `MaxResults` | integer | body | no | range 1..5000; model default `1000` | The maximum number of results to return in a single call. Default is 1000. |
| `NextToken` | string | body | no | length 1..2000 | The pagination token specifying which page of results to return in the response. If no token is provided, the default page is the first page. |

Response (`GetEstimatedCarbonEmissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Results` | list<[EstimatedCarbonEmissions](shapes-1.md#estimatedcarbonemissions)> | body |  | The result of the requested inputs. |
| `NextToken` | string | body | length 1..2000 | The pagination token indicating there are additional pages available. You can use the token in a following request to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetEstimatedCarbonEmissions`, lines 1160-1225 of the model file, verbatim): GetEstimatedCarbonEmissionsSuccess

```json
          {
            "title": "GetEstimatedCarbonEmissionsSuccess",
            "input": {
              "TimePeriod": {
                "Start": "2025-01-01T00:00:00.000Z",
                "End": "2025-12-31T23:59:59.999Z"
              },
              "GroupBy": [
                "SERVICE"
              ],
              "EmissionsTypes": [
                "TOTAL_LBM_CARBON_EMISSIONS",
                "TOTAL_MBM_CARBON_EMISSIONS",
                "TOTAL_SCOPE_1_CARBON_EMISSIONS",
                "TOTAL_SCOPE_2_LBM_CARBON_EMISSIONS",
                "TOTAL_SCOPE_2_MBM_CARBON_EMISSIONS",
                "TOTAL_SCOPE_3_LBM_CARBON_EMISSIONS",
                "TOTAL_SCOPE_3_MBM_CARBON_EMISSIONS"
              ],
              "Granularity": "MONTHLY"
            },
            "output": {
              "Results": [
                {
                  "DimensionsValues": {
                    "SERVICE": "AmazonEC2"
                  },
                  "EmissionsValues": {
                    "TOTAL_LBM_CARBON_EMISSIONS": {
                      "Unit": "MTCO2e",
                      "Value": 1
                    },
                    "TOTAL_MBM_CARBON_EMISSIONS": {
                      "Unit": "MTCO2e",
                      "Value": 1
                    },
                    "TOTAL_SCOPE_1_CARBON_EMISSIONS": {
                      "Unit": "MTCO2e",
                      "Value": 1
                    },
                    "TOTAL_SCOPE_2_LBM_CARBON_EMISSIONS": {
                      "Unit": "MTCO2e",
                      "Value": 1
                    },
                    "TOTAL_SCOPE_2_MBM_CARBON_EMISSIONS": {
                      "Unit": "MTCO2e",
                      "Value": 1
                    },
                    "TOTAL_SCOPE_3_LBM_CARBON_EMISSIONS": {
                      "Unit": "MTCO2e",
                      "Value": 1
                    },
                    "TOTAL_SCOPE_3_MBM_CARBON_EMISSIONS": {
                      "Unit": "MTCO2e",
                      "Value": 1
                    }
                  },
                  "ModelVersion": "v3.0.0",
                  "TimePeriod": {
                    "Start": "2025-01-01T00:00:00Z",
                    "End": "2025-02-01T00:00:00Z"
                  }
                }
              ]
            }
          }
```

### `GetEstimatedCarbonEmissionsDimensionValues`

- Returns the possible dimension values available for a customer's account. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /v1/estimated-carbon-emissions-dimension-values` (success 200)
- CLI: `aws sustainability get-estimated-carbon-emissions-dimension-values`
- boto3: `get_estimated_carbon_emissions_dimension_values` (client `sustainability`)
- IAM actions: `sustainability:GetEstimatedCarbonEmissionsDimensionValues`
- Paginated: pageSize `MaxResults`, inputToken `NextToken`, outputToken `NextToken`, items `Results`
- Read-only

Request (`GetEstimatedCarbonEmissionsDimensionValuesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TimePeriod` | [TimePeriod](shapes-1.md#timeperiod) | body | yes |  | The date range for fetching the dimension values. The range must include the start date of a month for that month's dimensions to be included in the response. |
| `Dimensions` | list<[Dimension](shapes-1.md#dimension)> | body | yes |  | The dimensions available for grouping estimated carbon emissions. |
| `MaxResults` | integer | body | no | range 1..5000; model default `1000` | The maximum number of results to return in a single call. Default is 1000. |
| `NextToken` | string | body | no | length 1..2000 | The pagination token specifying which page of results to return in the response. If no token is provided, the default page is the first page. |

Response (`GetEstimatedCarbonEmissionsDimensionValuesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Results` | list<[DimensionEntry](shapes-1.md#dimensionentry)> | body |  | The list of possible dimensions over which the emissions data is aggregated. |
| `NextToken` | string | body | length 1..2000 | The pagination token indicating there are additional pages available. You can use the token in a following request to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetEstimatedCarbonEmissionsDimensionValues`, lines 1303-1348 of the model file, verbatim): GetEstimatedCarbonEmissionsDimensionValuesSuccess

```json
          {
            "title": "GetEstimatedCarbonEmissionsDimensionValuesSuccess",
            "input": {
              "TimePeriod": {
                "Start": "2025-01-01T00:00:00.000Z",
                "End": "2025-12-31T23:59:59.999Z"
              },
              "Dimensions": [
                "REGION",
                "SERVICE",
                "USAGE_ACCOUNT_ID"
              ]
            },
            "output": {
              "Results": [
                {
                  "Dimension": "SERVICE",
                  "Value": "AmazonEC2"
                },
                {
                  "Dimension": "SERVICE",
                  "Value": "AmazonS3"
                },
                {
                  "Dimension": "SERVICE",
                  "Value": "AmazonCloudFront"
                },
                {
                  "Dimension": "REGION",
                  "Value": "global"
                },
                {
                  "Dimension": "REGION",
                  "Value": "us-east-1"
                },
                {
                  "Dimension": "REGION",
                  "Value": "us-west-2"
                },
                {
                  "Dimension": "USAGE_ACCOUNT_ID",
                  "Value": "111222333444"
                }
              ]
            }
          }
```

### `GetEstimatedWaterAllocation`

- Returns estimated water allocation values based on customer grouping and filtering parameters. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /v1/estimated-water-allocation` (success 200)
- CLI: `aws sustainability get-estimated-water-allocation`
- boto3: `get_estimated_water_allocation` (client `sustainability`)
- IAM actions: `sustainability:GetEstimatedWaterAllocation`
- Paginated: pageSize `MaxResults`, inputToken `NextToken`, outputToken `NextToken`, items `Results`
- Read-only

Request (`GetEstimatedWaterAllocationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TimePeriod` | [TimePeriod](shapes-1.md#timeperiod) | body | yes |  | The date range for fetching estimated water allocation. The range must include the start date of a year for that year's data to be included in the response. |
| `GroupBy` | list<[Dimension](shapes-1.md#dimension)> | body | no |  | The dimensions available for grouping estimated water allocation. |
| `FilterBy` | [FilterExpression](shapes-1.md#filterexpression) | body | no |  | The criteria for filtering estimated water allocation. To determine which dimensions are available to be filtered by, you can first call GetEstimatedWaterAllocationDimensionValues |
| `AllocationTypes` | list<[WaterAllocationType](shapes-1.md#waterallocationtype)> | body | no |  | The allocation types to include in the results. If absent, returns `TOTAL_WATER_WITHDRAWALS` allocation types. |
| `Granularity` | [TimeGranularity](shapes-1.md#timegranularity) | body | no | model default `"YEARLY_CALENDAR"` | The time granularity for the results. Only `YEARLY_CALENDAR` time granularity is currently supported for water allocation. Defaults to `YEARLY_CALENDAR` if absent.<br>If requesting partial time periods, data will be returned based on the smallest supported granularity. For example, requesting `2025-04-01T00:00:00Z` to `2026-04-01T00:00:00Z` with `YEARLY_CALENDAR` will return all the data for 2026 only. |
| `MaxResults` | integer | body | no | range 1..5000; model default `1000` | The maximum number of results to return in a single call. Default is 1000. |
| `NextToken` | string | body | no | length 1..2000 | The pagination token specifying which page of results to return in the response. If no token is provided, the default page is the first page. |

Response (`GetEstimatedWaterAllocationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Results` | list<[EstimatedWaterAllocation](shapes-1.md#estimatedwaterallocation)> | body |  | The result of the requested inputs. |
| `NextToken` | string | body | length 1..2000 | The pagination token indicating there are additional pages available. You can use the token in a following request to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetEstimatedWaterAllocation`, lines 1569-1604 of the model file, verbatim): GetEstimatedWaterAllocationSuccess

```json
          {
            "title": "GetEstimatedWaterAllocationSuccess",
            "input": {
              "TimePeriod": {
                "Start": "2025-01-01T00:00:00.00Z",
                "End": "2026-01-01T00:00:00.00Z"
              },
              "GroupBy": [
                "SERVICE"
              ],
              "AllocationTypes": [
                "TOTAL_WATER_WITHDRAWALS"
              ],
              "Granularity": "YEARLY_CALENDAR"
            },
            "output": {
              "Results": [
                {
                  "DimensionsValues": {
                    "SERVICE": "AmazonEC2"
                  },
                  "AllocationValues": {
                    "TOTAL_WATER_WITHDRAWALS": {
                      "Unit": "m3",
                      "Value": 1
                    }
                  },
                  "ModelVersion": "v1.0.0",
                  "TimePeriod": {
                    "Start": "2025-01-01T00:00:00Z",
                    "End": "2026-01-01T00:00:00Z"
                  }
                }
              ]
            }
          }
```

### `GetEstimatedWaterAllocationDimensionValues`

- Returns the possible dimension values available for a customer's account. We recommend using pagination to ensure that the operation returns quickly and successfully.
- HTTP: `POST /v1/estimated-water-allocation-dimension-values` (success 200)
- CLI: `aws sustainability get-estimated-water-allocation-dimension-values`
- boto3: `get_estimated_water_allocation_dimension_values` (client `sustainability`)
- IAM actions: `sustainability:GetEstimatedWaterAllocationDimensionValues`
- Paginated: pageSize `MaxResults`, inputToken `NextToken`, outputToken `NextToken`, items `Results`
- Read-only

Request (`GetEstimatedWaterAllocationDimensionValuesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `TimePeriod` | [TimePeriod](shapes-1.md#timeperiod) | body | yes |  | The date range for fetching the dimension values. The range must include the start date of a year for that year's data to be included in the response. |
| `Dimensions` | list<[Dimension](shapes-1.md#dimension)> | body | yes |  | The dimensions available for grouping estimated water allocation. |
| `MaxResults` | integer | body | no | range 1..5000; model default `1000` | The maximum number of results to return in a single call. Default is 1000. |
| `NextToken` | string | body | no | length 1..2000 | The pagination token specifying which page of results to return in the response. If no token is provided, the default page is the first page. |

Response (`GetEstimatedWaterAllocationDimensionValuesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Results` | list<[DimensionEntry](shapes-1.md#dimensionentry)> | body |  | The list of possible dimensions over which the allocation data is aggregated. |
| `NextToken` | string | body | length 1..2000 | The pagination token indicating there are additional pages available. You can use the token in a following request to fetch the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetEstimatedWaterAllocationDimensionValues`, lines 1682-1727 of the model file, verbatim): GetEstimatedWaterAllocationDimensionValuesSuccess

```json
          {
            "title": "GetEstimatedWaterAllocationDimensionValuesSuccess",
            "input": {
              "TimePeriod": {
                "Start": "2025-01-01T00:00:00.00Z",
                "End": "2026-01-01T00:00:00.00Z"
              },
              "Dimensions": [
                "REGION",
                "SERVICE",
                "USAGE_ACCOUNT_ID"
              ]
            },
            "output": {
              "Results": [
                {
                  "Dimension": "SERVICE",
                  "Value": "AmazonEC2"
                },
                {
                  "Dimension": "SERVICE",
                  "Value": "AmazonS3"
                },
                {
                  "Dimension": "SERVICE",
                  "Value": "AmazonCloudFront"
                },
                {
                  "Dimension": "REGION",
                  "Value": "global"
                },
                {
                  "Dimension": "REGION",
                  "Value": "us-east-1"
                },
                {
                  "Dimension": "REGION",
                  "Value": "us-west-2"
                },
                {
                  "Dimension": "USAGE_ACCOUNT_ID",
                  "Value": "111222333444"
                }
              ]
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sustainability/service/2018-05-10/sustainability-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sustainability.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/sustainability/2018-05-10/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sustainability/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
