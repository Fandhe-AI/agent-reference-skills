---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sustainability/service/2018-05-10/sustainability-2018-05-10.json
---

# AWS Sustainability data types (sustainability)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sustainability`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sustainability/service/2018-05-10/sustainability-2018-05-10.json#L1120-L1133 (shape `FilterExpression`, lines 1120-1133 of the model file, verbatim):

```json
    "com.amazonaws.sustainability#FilterExpression": {
      "type": "structure",
      "members": {
        "Dimensions": {
          "target": "com.amazonaws.sustainability#DimensionListMap",
          "traits": {
            "smithy.api#documentation": "<p>Filters environmental impact values by specific dimension values.</p>"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Filters environmental impact values by specific dimension values.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### Dimension

- Kind: enum
- Specifies the dimensions available for grouping and filtering environmental impact data.

| Value | Description |
|---|---|
| `USAGE_ACCOUNT_ID` | The account ID whose Amazon Web Services usage is associated with the estimated environmental impact data. |
| `REGION` | The geographical area containing data center clusters where Amazon Web Services services are hosted. |
| `SERVICE` | The cloud computing product and solution offered by Amazon Web Services. |

### DimensionEntry

- Kind: structure
- Represents a dimension and its corresponding value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dimension` | [Dimension](shapes-1.md#dimension) | yes |  | The dimension type that categorizes this entry. |
| `Value` | string | yes | length ..256 | The value for the specified dimension. Valid values vary based on the dimension type (e.g., `us-east-1` for the `REGION` dimension, `AmazonEC2` for the `SERVICE` dimension). |

### Emissions

- Kind: structure
- Represents a carbon emissions quantity with its value and unit of measurement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | double | yes |  | The numeric value of the emissions quantity. |
| `Unit` | [EmissionsUnit](shapes-1.md#emissionsunit) | yes |  | The unit of measurement for the emissions value. |

### EmissionsType

- Kind: enum
- Specifies the types of carbon emissions calculations available.

| Value | Description |
|---|---|
| `TOTAL_LBM_CARBON_EMISSIONS` | Total direct, indirect, and value chain emissions, calculated using GHG Protocol's Location-based method (LBM). |
| `TOTAL_MBM_CARBON_EMISSIONS` | Total direct, indirect, and value chain emissions, calculated using GHG Protocol's Market-based method (MBM). |
| `TOTAL_SCOPE_1_CARBON_EMISSIONS` | Total direct emissions from Amazon Web Services owned or controlled sources. |
| `TOTAL_SCOPE_2_LBM_CARBON_EMISSIONS` | Total indirect emissions from the production of purchased energy, calculated using GHG Protocol's Location-based method (LBM). |
| `TOTAL_SCOPE_2_MBM_CARBON_EMISSIONS` | Total indirect emissions from the production of purchased energy, calculated using GHG Protocol's Market-based method (MBM). |
| `TOTAL_SCOPE_3_LBM_CARBON_EMISSIONS` | Total value chain emissions, calculated using GHG Protocol's Location-based method (LBM). |
| `TOTAL_SCOPE_3_MBM_CARBON_EMISSIONS` | Total value chain emissions, calculated using GHG Protocol's Market-based method (MBM). |

### EmissionsUnit

- Kind: enum
- Specifies the unit of measurement for emissions.

| Value | Description |
|---|---|
| `MTCO2e` | Metric tons of carbon dioxide-equivalent (MTCO2e). |

### EstimatedCarbonEmissions

- Kind: structure
- Contains estimated carbon emissions data for a specific time period and dimension grouping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimePeriod` | [TimePeriod](shapes-1.md#timeperiod) | yes |  | The reporting period for emission values. |
| `DimensionsValues` | map<[Dimension](shapes-1.md#dimension), string> | yes |  | The dimensions used to group emissions values. |
| `ModelVersion` | string | yes | pattern `^v(0\|[1-9]\d*)\.(0\|[1-9]\d*)\.(0\|[1-9]\d*)(?:-((?:0\|[1-9]\d*\|\d*[a-zA-Z-][0-9a-zA-Z-]*)(?:\.(?:0\|[1-9]\d*\|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?(?:\+([0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?$` | The semantic version-formatted string that indicates the methodology version used to calculate the emission values.<br>Note:<br>The AWS Sustainability service reflects the most recent model version for every month. You will not see two entries for the same month with different `ModelVersion` values. To track the evolution of the methodology and compare emission values from previous versions, we recommend creating a [Data Export](https://docs.aws.amazon.com/cur/latest/userguide/what-is-data-exports.html). |
| `EmissionsValues` | map<[EmissionsType](shapes-1.md#emissionstype), [Emissions](shapes-1.md#emissions)> | yes |  | The emissions values for the requested emissions types. |

### EstimatedWaterAllocation

- Kind: structure
- Contains estimated water allocation data for a specific time period and dimension grouping.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TimePeriod` | [TimePeriod](shapes-1.md#timeperiod) | yes |  | The reporting period for water allocation values. |
| `DimensionsValues` | map<[Dimension](shapes-1.md#dimension), string> | yes |  | The dimensions used to group water allocation values. |
| `ModelVersion` | string | yes | pattern `^v(0\|[1-9]\d*)\.(0\|[1-9]\d*)\.(0\|[1-9]\d*)(?:-((?:0\|[1-9]\d*\|\d*[a-zA-Z-][0-9a-zA-Z-]*)(?:\.(?:0\|[1-9]\d*\|\d*[a-zA-Z-][0-9a-zA-Z-]*))*))?(?:\+([0-9a-zA-Z-]+(?:\.[0-9a-zA-Z-]+)*))?$` | The semantic version-formatted string that indicates the methodology version used to calculate the water allocation values.<br>Note:<br>The AWS Sustainability service reflects the most recent model version for every month. You will not see two entries for the same month with different `ModelVersion` values. |
| `AllocationValues` | map<[WaterAllocationType](shapes-1.md#waterallocationtype), [WaterAllocation](shapes-1.md#waterallocation)> | yes |  | The allocation values for the requested water allocation types. |

### FilterExpression

- Kind: structure
- Filters environmental impact values by specific dimension values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Dimensions` | map<[Dimension](shapes-1.md#dimension), list<string>> | no |  | Filters environmental impact values by specific dimension values. |

### GranularityConfiguration

- Kind: structure
- Contains configuration for the fiscal year granularities (e.g., `YEARLY_FISCAL`, `QUARTERLY_FISCAL`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FiscalYearStartMonth` | integer | no | range 1..12; model default `1` | The month (1-12) when the fiscal year begins. Used for `YEARLY_FISCAL` and `QUARTERLY_FISCAL` granularity. Defaults to 1 (January). |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- The request processing has failed because of an unknown error, exception, or failure.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### TimeGranularity

- Kind: enum
- Specifies the time period over which environmental impact data is aggregated.

| Value | Description |
|---|---|
| `YEARLY_CALENDAR` | Environmental impact data aggregated over calendar year periods (January-December). |
| `YEARLY_FISCAL` | Environmental impact data aggregated over fiscal year periods starting from the month specified in GranularityConfiguration.FiscalYearStartMonth. |
| `QUARTERLY_CALENDAR` | Environmental impact data aggregated over calendar quarter periods (Q1: Jan-Mar, Q2: Apr-Jun, Q3: Jul-Sep, Q4: Oct-Dec). |
| `QUARTERLY_FISCAL` | Environmental impact data aggregated over fiscal quarter periods based on the fiscal year start month specified in GranularityConfiguration.FiscalYearStartMonth. |
| `MONTHLY` | Environmental impact data aggregated by calendar month. |

### TimePeriod

- Kind: structure
- Represents a duration of time defined by start and end timestamps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Start` | timestamp | yes |  | The start (inclusive) of the time period. ISO-8601 formatted timestamp, for example: `YYYY-MM-DDThh:mm:ss.sssZ` |
| `End` | timestamp | yes |  | The end (exclusive) of the time period. ISO-8601 formatted timestamp, for example: `YYYY-MM-DDThh:mm:ss.sssZ` |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The input fails to satisfy the constraints specified by an Amazon Web Services service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | yes |  |  |

### WaterAllocation

- Kind: structure
- Represents a water allocation quantity with its value and unit of measurement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | double | yes |  | The numeric value of the allocation quantity. |
| `Unit` | [WaterAllocationUnit](shapes-1.md#waterallocationunit) | yes |  | The unit of measurement for the allocation value. |

### WaterAllocationType

- Kind: enum
- Specifies the types of water allocation calculations available.

| Value | Description |
|---|---|
| `TOTAL_WATER_WITHDRAWALS` | Total water drawn from surface water, groundwater, seawater, or a third party associated with Amazon Web Services account usage. |

### WaterAllocationUnit

- Kind: enum
- Specifies the unit of measurement for allocation.

| Value | Description |
|---|---|
| `m3` | Cubic meters of water. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sustainability/service/2018-05-10/sustainability-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
