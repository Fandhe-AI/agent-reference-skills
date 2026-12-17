---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/forecastquery/service/2018-06-26/forecastquery-2018-06-26.json
---

# Amazon Forecast Query Service data types (forecastquery)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `forecastquery`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/forecastquery/service/2018-06-26/forecastquery-2018-06-26.json#L1061-L1073 (shape `InvalidInputException`, lines 1061-1073 of the model file, verbatim):

```json
    "com.amazonaws.forecastquery#InvalidInputException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.forecastquery#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The value is invalid or is too long.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 400
      }
    },
```

## Options / Props

### DataPoint

- Kind: structure
- The forecast value for a specific date. Part of the Forecast object.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Timestamp` | string | no |  | The timestamp of the specific forecast. |
| `Value` | double | no |  | The forecast value. |

### Forecast

- Kind: structure
- Provides information about a forecast. Returned as part of the QueryForecast response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Predictions` | map<string, list<[DataPoint](shapes-1.md#datapoint)>> | no |  | The forecast.<br>The string of the string-to-array map is one of the following values:<br>- p10<br>- p50<br>- p90<br>The default setting is `["0.1", "0.5", "0.9"]`. Use the optional `ForecastTypes` parameter of the [CreateForecast](https://docs.aws.amazon.com/forecast/latest/dg/API_CreateForecast.html) operation to change the values. The values will vary depending on how this is set, with a minimum of `1` and a maximum of `5.` |

### InvalidInputException

- Kind: structure (error, client, HTTP 400)
- The value is invalid or is too long.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidNextTokenException

- Kind: structure (error, client, HTTP 400)
- The token is not valid. Tokens expire after 24 hours.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 409)
- The limit on the number of requests per second has been exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceInUseException

- Kind: structure (error, client, HTTP 409)
- The specified resource is in use.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- We can't find that resource. Check the information that you've provided and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/forecastquery/service/2018-06-26/forecastquery-2018-06-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
