---
source: https://docs.grok.com/developers/rest-api-reference/management/billing
---

# POST /v1/billing/teams/{team_id}/usage

Get historical usage of the API (spend, token and other unit counts) over a time period, bucketed by time and grouped by fields. For daily token counts, sum `units` per day grouped by `unit_type`. It reads the same data as Usage Explorer. Authenticate with a management key.

## Signature / Usage

```bash
curl https://management-api.x.ai/v1/billing/teams/{team_id}/usage \
  -X POST \
  -H "Authorization: Bearer $XAI_MANAGEMENT_KEY" \
  -H "Content-Type: application/json" \
  -d '{
        "analyticsRequest": {
          "timeRange": {
            "startTime": "2026-10-26 00:00:00",
            "endTime": "2026-11-03 00:00:00",
            "timezone": "Etc/GMT"
          },
          "timeUnit": "TIME_UNIT_DAY",
          "values": [{ "name": "units", "aggregation": "AGGREGATION_SUM" }],
          "groupBy": ["unit_type", "description"],
          "filters": []
        }
      }'
```

Request example:

```json
{
  "analyticsRequest": {
    "timeRange": {
      "startTime": "2025-10-01 00:00:00",
      "endTime": "2025-10-08 00:00:00",
      "timezone": "Etc/GMT"
    },
    "timeUnit": "TIME_UNIT_DAY",
    "values": [
      {
        "name": "units",
        "aggregation": "AGGREGATION_SUM"
      }
    ],
    "groupBy": [
      "unit_type",
      "description"
    ],
    "filters": []
  }
}
```

Response example (excerpt of the official example: the first element of the `timeSeries` array, copied contiguously; the official example has two further elements and `"limitReached": false`):

```json
    {
      "group": [
        "Chat grok-4-0709"
      ],
      "groupLabels": [
        "Chat grok-4-0709"
      ],
      "dataPoints": [
        {
          "timestamp": "2025-10-01T00:00:00Z",
          "values": [
            0.75973725
          ]
        },
        {
          "timestamp": "2025-10-02T00:00:00Z",
          "values": [
            0
          ]
        },
        {
          "timestamp": "2025-10-03T00:00:00Z",
          "values": [
            0
          ]
        },
        {
          "timestamp": "2025-10-04T00:00:00Z",
          "values": [
            0
          ]
        },
        {
          "timestamp": "2025-10-05T00:00:00Z",
          "values": [
            0
          ]
        },
        {
          "timestamp": "2025-10-06T00:00:00Z",
          "values": [
            0
          ]
        },
        {
          "timestamp": "2025-10-07T00:00:00Z",
          "values": [
            0
          ]
        }
      ]
    }
```

## Options / Props

### Path Parameters

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `team_id` | string | required | The team whose billing records to analyze. |

### Request Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `analyticsRequest` | object | — | Request body for analytics. |
| `analyticsRequest.timeRange` | object | — | Allows the user to specify a time range in their local timezone. Because of the way we aggregate logs, we can't rely on UTC timestamps. |
| `analyticsRequest.timeRange.startTime` | string | — | The from-time in the format YYYY-MM-DD HH:MM:SS. |
| `analyticsRequest.timeRange.endTime` | string | — | The to-time in the format YYYY-MM-DD HH:MM:SS (not including). |
| `analyticsRequest.timeRange.timezone` | string | — | The timezone that all timestamps are reported in. The timezone must be represented by the IANA time zone identifier (e.g. America/New_York). |
| `analyticsRequest.timeUnit` | "TIME_UNIT_INVALID" \| "TIME_UNIT_MONTH" \| "TIME_UNIT_CALENDAR_WEEK" \| "TIME_UNIT_DAY" \| "TIME_UNIT_HOUR" \| "TIME_UNIT_QUARTER_HOUR" \| "TIME_UNIT_MINUTE" \| "TIME_UNIT_SECOND" \| "TIME_UNIT_NONE" | — | Time series are created by aggregating value into buckets we call `TimeUnit`. - TIME_UNIT_NONE: None means having one single time bucket for all events. This can be used to count total number of events ever for example. |
| `analyticsRequest.values` | array\<object> | — | Name of the fields to aggregate. |
| `analyticsRequest.values[].name` | string | — | Name of the value to measure. Valid names, and the aggregations each one supports, depend on the endpoint; see the endpoint's request description. |
| `analyticsRequest.values[].aggregation` | "AGGREGATION_NONE" \| "AGGREGATION_SUM" \| "AGGREGATION_AVG" \| "AGGREGATION_VAR" \| "AGGREGATION_STD" \| "AGGREGATION_MIN" \| "AGGREGATION_MAX" \| "AGGREGATION_P50" \| "AGGREGATION_P90" \| "AGGREGATION_P99" \| "AGGREGATION_P999" \| "AGGREGATION_COUNT" \| "AGGREGATION_COUNT_DISTINCT" | — | Each value is an aggregate of the individual values in the time bucket. Note that not every field supports every aggregation method. |
| `analyticsRequest.groupBy` | array\<string> | — | For each value of the group-by tuple, we return one time series. |
| `analyticsRequest.filters` | array\<string> | — | All filter conditions are combined using AND. |

### Daily token usage: `values[].name`

| Value | Measures |
| --- | --- |
| `usd` | Cost in USD |
| `units` | Tokens for token unit types; other units, such as images or audio seconds, for the rest |
| `items` | Billing items; one request produces an item for each priced dimension |
| `transactions` | Requests |

### Response Body

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `timeSeries` | array\<object> | — | For each value of the group-by clause, we return one time series. |
| `timeSeries[].group` | array\<string> | — | Values of the fields that were grouped by. |
| `timeSeries[].groupLabels` | array\<string> | — | Values to group the time series by. |
| `timeSeries[].dataPoints` | array\<object> | — | Data points ordered by timestamp. Data points are dense in the range provided (meaning we return one data point for every interval in the requested time range). |
| `timeSeries[].dataPoints[].timestamp` | string | — | The timestamp (in UTC) when the data point was recorded. |
| `timeSeries[].dataPoints[].values` | array\<number> | — | The values that were recorded at that datapoint. |
| `limitReached` | boolean | — | If this is true, the maximum cardinality of the query has been reached and only a subset of results is returned. |

## Notes

- Daily token usage (`values[].name` table): each value supports only `AGGREGATION_SUM`. You can group and filter by `unit_type`, `description`, `api_key_id`, `product`, `request_ip`, `user_id`, and `unit_price`. `unit_type` is the token type, such as `Prompt text tokens`, `Cached prompt text tokens`, `Completion text tokens`, or `Reasoning text tokens`. `Prompt text tokens` counts only uncached input; cached input is reported as `Cached prompt text tokens`. `description` is the product name followed by the billed resource, usually the model.
- The response has one entry in `timeSeries` for each combination of group values. Its `group` array lists those values in `groupBy` order, so with the curl above the token type comes first and the description second. `dataPoints` has one entry per day in the range, and `values[0]` holds that day's token count.
- `startTime` and `endTime` use the format `YYYY-MM-DD HH:MM:SS` in the IANA time zone given by `timezone`, which also sets the day boundaries. `endTime` is exclusive.
- Keep `unit_type` in `groupBy` when you measure `units`. Grouping by `description` alone adds every unit type for a model into one number.
- If `limitReached` is `true`, the response hit its row limit and may be incomplete; shorten the time range or group by fewer fields.
- An unknown value or field name returns HTTP 400.
- To split long- vs short-context tokens, add `unit_price` to `groupBy`. `unit_price` is measured in 1e-10 USD per unit, so dividing it by 10,000 gives USD per million tokens; `"25000"` is $2.50 per million tokens. Other series can appear from regional endpoint rates, custom pricing, or a price change during the range. To return only some prices, filter on `unit_price`, e.g., `"filters": ["unit_price:>12500"]`.
- Uses `https://management-api.x.ai` with a Management API key.
- `$XAI_MANAGEMENT_KEY` and `{team_id}` are this source page's placeholders for the Management API key and the team ID; other pages write the same values as `<Your Management API Key>` or `$XAI_MANAGEMENT_API_KEY`, and `{teamId}`.
- This is the xAI Grok API, not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/management/billing (retrieved 2026-12-07)

### Group by unit price

```json
"groupBy": ["unit_type", "description", "unit_price"]
```

## Related

- [billing-invoices-list.md](./billing-invoices-list.md)
- [management-api-guide.md](./management-api-guide.md)
