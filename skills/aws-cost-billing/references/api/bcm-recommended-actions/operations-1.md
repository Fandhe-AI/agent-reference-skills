---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-recommended-actions/service/2024-11-14/bcm-recommended-actions-2024-11-14.json
---

# AWS Billing and Cost Management Recommended Actions operations (bcm-recommended-actions)

## Signature / Usage

Operations of `bcm-recommended-actions` (sdkId `BCM Recommended Actions`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `ListRecommendedActions`, built from the `awsJson1_0` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: AWSBillingAndCostManagementRecommendedActions.ListRecommendedActions
```

## Options / Props

### `ListRecommendedActions`

- Returns a list of recommended actions that match the filter criteria.
- HTTP: `POST /` with `X-Amz-Target: AWSBillingAndCostManagementRecommendedActions.ListRecommendedActions`
- CLI: `aws bcm-recommended-actions list-recommended-actions`
- boto3: `list_recommended_actions` (client `bcm-recommended-actions`)
- IAM actions: `bcm-recommended-actions:ListRecommendedActions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `recommendedActions`

Request (`ListRecommendedActionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `filter` | [RequestFilter](shapes-1.md#requestfilter) | no |  | The criteria that you want all returned recommended actions to match. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of results to return in the response. |
| `nextToken` | string | no | length 1..8192; pattern `^[\S\s]*$` | The pagination token that indicates the next set of results that you want to retrieve. |

Response (`ListRecommendedActionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `recommendedActions` | list<[RecommendedAction](shapes-1.md#recommendedaction)> |  | The list of recommended actions that satisfy the filter criteria. |
| `nextToken` | string | length 1..8192; pattern `^[\S\s]*$` | The pagination token that indicates the next set of results that you want to retrieve. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-recommended-actions/service/2024-11-14/bcm-recommended-actions-2024-11-14.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bcm-recommended-actions.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/bcm-recommended-actions/2024-11-14/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bcm-recommended-actions/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
