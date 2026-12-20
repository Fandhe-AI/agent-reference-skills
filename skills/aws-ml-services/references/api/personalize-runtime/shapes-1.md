---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/personalize-runtime/service/2018-05-22/personalize-runtime-2018-05-22.json
---

# Amazon Personalize Runtime data types (personalize-runtime)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `personalize-runtime`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/personalize-runtime/service/2018-05-22/personalize-runtime-2018-05-22.json#L1276-L1288 (shape `InvalidInputException`, lines 1276-1288 of the model file, verbatim):

```json
    "com.amazonaws.personalizeruntime#InvalidInputException": {
      "type": "structure",
      "members": {
        "message": {
          "target": "com.amazonaws.personalizeruntime#ErrorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Provide a valid value for the field or parameter.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 400
      }
    },
```

## Options / Props

### InvalidInputException

- Kind: structure (error, client, HTTP 400)
- Provide a valid value for the field or parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### PredictedAction

- Kind: structure
- An object that identifies an action.<br>The API returns a list of `PredictedAction`s.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actionId` | string | no | length 0..256 | The ID of the recommended action. |
| `score` | double | no |  | The score of the recommended action. For information about action scores, see [How action recommendation scoring works](https://docs.aws.amazon.com/personalize/latest/dg/how-action-recommendation-scoring-works.html). |

### PredictedItem

- Kind: structure
- An object that identifies an item.<br>The and APIs return a list of `PredictedItem`s.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `itemId` | string | no | length 0..256 | The recommended item ID. |
| `score` | double | no |  | A numeric representation of the model's certainty that the item will be the next user selection. For more information on scoring logic, see how-scores-work. |
| `promotionName` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the promotion that included the predicted item. |
| `metadata` | map<string, string> | no | sensitive | Metadata about the item from your Items dataset. |
| `reason` | list<string> | no |  | If you use User-Personalization-v2, a list of reasons for why the item was included in recommendations. Possible reasons include the following:<br>- Promoted item - Indicates the item was included as part of a promotion that you applied in your recommendation request.<br>- Exploration - Indicates the item was included with exploration. With exploration, recommendations include items with less interactions data or relevance for the user. For more information about exploration, see [Exploration](https://docs.aws.amazon.com/personalize/latest/dg/use-case-recipe-features.html#about-exploration).<br>- Popular item - Indicates the item was included as a placeholder popular item. If you use a filter, depending on how many recommendations the filter removes, Amazon Personalize might add placeholder items to meet the `numResults` for your recommendation request. These items are popular items, based on interactions data, that satisfy your filter criteria. They don't have a relevance score for the user. |

### Promotion

- Kind: structure
- Contains information on a promotion. A promotion defines additional business rules that apply to a configurable subset of recommended items.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..63; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-_]*$` | The name of the promotion. |
| `percentPromotedItems` | integer | no | range 1..100 | The percentage of recommended items to apply the promotion to. |
| `filterArn` | string | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the filter used by the promotion. This filter defines the criteria for promoted items. For more information, see [Promotion filters](https://docs.aws.amazon.com/personalize/latest/dg/promoting-items.html#promotion-filters). |
| `filterValues` | map<string, string> | no | length 0..25 | The values to use when promoting items. For each placeholder parameter in your promotion's filter expression, provide the parameter name (in matching case) as a key and the filter value(s) as the corresponding value. Separate multiple values for one parameter with a comma.<br>For filter expressions that use an `INCLUDE` element to include items, you must provide values for all parameters that are defined in the expression. For filters with expressions that use an `EXCLUDE` element to exclude items, you can omit the `filter-values`. In this case, Amazon Personalize doesn't use that portion of the expression to filter recommendations.<br>For more information on creating filters, see [Filtering recommendations and user segments](https://docs.aws.amazon.com/personalize/latest/dg/filter.html). |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/personalize-runtime/service/2018-05-22/personalize-runtime-2018-05-22.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).
- Source inconsistency: the model documentation of `PredictedItem` says "The  and  APIs return a list of `PredictedItem`s."; the names of the two operations that the sentence refers to are empty in the model text (`The  and  APIs`), so the model does not say which operations are meant. This page does not fill them in. The table keeps the model text.

## Related

- [README](README.md)
