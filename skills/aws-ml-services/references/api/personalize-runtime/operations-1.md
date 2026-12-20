---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/personalize-runtime/service/2018-05-22/personalize-runtime-2018-05-22.json
---

# Amazon Personalize Runtime operations (personalize-runtime)

## Signature / Usage

Operations of `personalize-runtime` (sdkId `Personalize Runtime`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetActionRecommendations`, built from the `smithy.api#http` trait; no values or body.

```http
POST /action-recommendations HTTP/1.1
```

## Options / Props

### `GetActionRecommendations`

- Returns a list of recommended actions in sorted in descending order by prediction score. Use the `GetActionRecommendations` API if you have a custom campaign that deploys a solution version trained with a PERSONALIZED_ACTIONS recipe.<br>For more information about PERSONALIZED_ACTIONS recipes, see [PERSONALIZED_ACTIONS recipes](https://docs.aws.amazon.com/personalize/latest/dg/nexts-best-action-recipes.html). For more information about getting action recommendations, see [Getting action recommendations](https://docs.aws.amazon.com/personalize/latest/dg/get-action-recommendations.html).
- HTTP: `POST /action-recommendations` (success 200)
- CLI: `aws personalize-runtime get-action-recommendations`
- boto3: `get_action_recommendations` (client `personalize-runtime`)
- IAM actions: `personalize:GetActionRecommendations`
- Idempotent

Request (`GetActionRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `campaignArn` | string | body | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the campaign to use for getting action recommendations. This campaign must deploy a solution version trained with a PERSONALIZED_ACTIONS recipe. |
| `userId` | string | body | no | length 0..256 | The user ID of the user to provide action recommendations for. |
| `numResults` | integer | body | no | range 0..; model default `0` | The number of results to return. The default is 5. The maximum is 100. |
| `filterArn` | string | body | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the filter to apply to the returned recommendations. For more information, see [Filtering Recommendations](https://docs.aws.amazon.com/personalize/latest/dg/filter.html).<br>When using this parameter, be sure the filter resource is `ACTIVE`. |
| `filterValues` | map<string, string> | body | no | length 0..25 | The values to use when filtering recommendations. For each placeholder parameter in your filter expression, provide the parameter name (in matching case) as a key and the filter value(s) as the corresponding value. Separate multiple values for one parameter with a comma.<br>For filter expressions that use an `INCLUDE` element to include actions, you must provide values for all parameters that are defined in the expression. For filters with expressions that use an `EXCLUDE` element to exclude actions, you can omit the `filter-values`. In this case, Amazon Personalize doesn't use that portion of the expression to filter recommendations.<br>For more information, see [Filtering recommendations and user segments](https://docs.aws.amazon.com/personalize/latest/dg/filter.html). |

Response (`GetActionRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `actionList` | list<[PredictedAction](shapes-1.md#predictedaction)> | body |  | A list of action recommendations sorted in descending order by prediction score. There can be a maximum of 100 actions in the list. For information about action scores, see [How action recommendation scoring works](https://docs.aws.amazon.com/personalize/latest/dg/how-action-recommendation-scoring-works.html). |
| `recommendationId` | string | body |  | The ID of the recommendation. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetPersonalizedRanking`

- Re-ranks a list of recommended items for the given user. The first item in the list is deemed the most likely item to be of interest to the user.<br>Note:<br>The solution backing the campaign must have been created using a recipe of type PERSONALIZED_RANKING.
- HTTP: `POST /personalize-ranking` (success 200)
- CLI: `aws personalize-runtime get-personalized-ranking`
- boto3: `get_personalized_ranking` (client `personalize-runtime`)
- IAM actions: `personalize:GetPersonalizedRanking`
- Idempotent

Request (`GetPersonalizedRankingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `campaignArn` | string | body | yes | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the campaign to use for generating the personalized ranking. |
| `inputList` | list<string> | body | yes |  | A list of items (by `itemId`) to rank. If an item was not included in the training dataset, the item is appended to the end of the reranked list. If you are including metadata in recommendations, the maximum is 50. Otherwise, the maximum is 500. |
| `userId` | string | body | yes | length 0..256 | The user for which you want the campaign to provide a personalized ranking. |
| `context` | map<string, string> | body | no | length 0..150 | The contextual metadata to use when getting recommendations. Contextual metadata includes any interaction information that might be relevant when getting a user's recommendations, such as the user's current location or device type. |
| `filterArn` | string | body | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of a filter you created to include items or exclude items from recommendations for a given user. For more information, see [Filtering Recommendations](https://docs.aws.amazon.com/personalize/latest/dg/filter.html). |
| `filterValues` | map<string, string> | body | no | length 0..25 | The values to use when filtering recommendations. For each placeholder parameter in your filter expression, provide the parameter name (in matching case) as a key and the filter value(s) as the corresponding value. Separate multiple values for one parameter with a comma.<br>For filter expressions that use an `INCLUDE` element to include items, you must provide values for all parameters that are defined in the expression. For filters with expressions that use an `EXCLUDE` element to exclude items, you can omit the `filter-values`.In this case, Amazon Personalize doesn't use that portion of the expression to filter recommendations.<br>For more information, see [Filtering Recommendations](https://docs.aws.amazon.com/personalize/latest/dg/filter.html). |
| `metadataColumns` | map<string, list<string>> | body | no | length 0..1 | If you enabled metadata in recommendations when you created or updated the campaign, specify metadata columns from your Items dataset to include in the personalized ranking. The map key is `ITEMS` and the value is a list of column names from your Items dataset. The maximum number of columns you can provide is 10.<br>For information about enabling metadata for a campaign, see [Enabling metadata in recommendations for a campaign](https://docs.aws.amazon.com/personalize/latest/dg/campaigns.html#create-campaign-return-metadata). |

Response (`GetPersonalizedRankingResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `personalizedRanking` | list<[PredictedItem](shapes-1.md#predicteditem)> | body |  | A list of items in order of most likely interest to the user. The maximum is 500. |
| `recommendationId` | string | body |  | The ID of the recommendation. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

### `GetRecommendations`

- Returns a list of recommended items. For campaigns, the campaign's Amazon Resource Name (ARN) is required and the required user and item input depends on the recipe type used to create the solution backing the campaign as follows:<br>- USER_PERSONALIZATION - `userId` required, `itemId` not used<br>- RELATED_ITEMS - `itemId` required, `userId` not used<br>Note:<br>Campaigns that are backed by a solution created using a recipe of type PERSONALIZED_RANKING use the API.<br>For recommenders, the recommender's ARN is required and the required item and user input depends on the use case (domain-based recipe) backing the recommender. For information on use case requirements see [Choosing recommender use cases](https://docs.aws.amazon.com/personalize/latest/dg/domain-use-cases.html).
- HTTP: `POST /recommendations` (success 200)
- CLI: `aws personalize-runtime get-recommendations`
- boto3: `get_recommendations` (client `personalize-runtime`)
- IAM actions: `personalize:GetRecommendations`
- Idempotent

Request (`GetRecommendationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `campaignArn` | string | body | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the campaign to use for getting recommendations. |
| `itemId` | string | body | no | length 0..256 | The item ID to provide recommendations for.<br>Required for `RELATED_ITEMS` recipe type. |
| `userId` | string | body | no | length 0..256 | The user ID to provide recommendations for.<br>Required for `USER_PERSONALIZATION` recipe type. |
| `numResults` | integer | body | no | range 0..; model default `0` | The number of results to return. The default is 25. If you are including metadata in recommendations, the maximum is 50. Otherwise, the maximum is 500. |
| `context` | map<string, string> | body | no | length 0..150 | The contextual metadata to use when getting recommendations. Contextual metadata includes any interaction information that might be relevant when getting a user's recommendations, such as the user's current location or device type. |
| `filterArn` | string | body | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The ARN of the filter to apply to the returned recommendations. For more information, see [Filtering Recommendations](https://docs.aws.amazon.com/personalize/latest/dg/filter.html).<br>When using this parameter, be sure the filter resource is `ACTIVE`. |
| `filterValues` | map<string, string> | body | no | length 0..25 | The values to use when filtering recommendations. For each placeholder parameter in your filter expression, provide the parameter name (in matching case) as a key and the filter value(s) as the corresponding value. Separate multiple values for one parameter with a comma.<br>For filter expressions that use an `INCLUDE` element to include items, you must provide values for all parameters that are defined in the expression. For filters with expressions that use an `EXCLUDE` element to exclude items, you can omit the `filter-values`.In this case, Amazon Personalize doesn't use that portion of the expression to filter recommendations.<br>For more information, see [Filtering recommendations and user segments](https://docs.aws.amazon.com/personalize/latest/dg/filter.html). |
| `recommenderArn` | string | body | no | length 0..256; pattern `^arn:([a-z\d-]+):personalize:.*:.*:.+$` | The Amazon Resource Name (ARN) of the recommender to use to get recommendations. Provide a recommender ARN if you created a Domain dataset group with a recommender for a domain use case. |
| `promotions` | list<[Promotion](shapes-1.md#promotion)> | body | no | length 0..1 | The promotions to apply to the recommendation request. A promotion defines additional business rules that apply to a configurable subset of recommended items. |
| `metadataColumns` | map<string, list<string>> | body | no | length 0..1 | If you enabled metadata in recommendations when you created or updated the campaign or recommender, specify the metadata columns from your Items dataset to include in item recommendations. The map key is `ITEMS` and the value is a list of column names from your Items dataset. The maximum number of columns you can provide is 10.<br>For information about enabling metadata for a campaign, see [Enabling metadata in recommendations for a campaign](https://docs.aws.amazon.com/personalize/latest/dg/campaigns.html#create-campaign-return-metadata). For information about enabling metadata for a recommender, see [Enabling metadata in recommendations for a recommender](https://docs.aws.amazon.com/personalize/latest/dg/creating-recommenders.html#create-recommender-return-metadata). |

Response (`GetRecommendationsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `itemList` | list<[PredictedItem](shapes-1.md#predicteditem)> | body |  | A list of recommendations sorted in descending order by prediction score. There can be a maximum of 500 items in the list. |
| `recommendationId` | string | body |  | The ID of the recommendation. |

Errors: [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/personalize-runtime/service/2018-05-22/personalize-runtime-2018-05-22.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_personalize.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/personalize-runtime/2018-05-22/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/personalize-runtime/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
