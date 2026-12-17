---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/savingsplans/service/2019-06-28/savingsplans-2019-06-28.json
---

# AWS Savings Plans operations (savingsplans)

## Signature / Usage

Operations of `savingsplans` (sdkId `savingsplans`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `CreateSavingsPlan`, built from the `smithy.api#http` trait; no values or body.

```http
POST /CreateSavingsPlan HTTP/1.1
```

## Options / Props

### `CreateSavingsPlan`

- Creates a Savings Plan.
- HTTP: `POST /CreateSavingsPlan` (success 200)
- CLI: `aws savingsplans create-savings-plan`
- boto3: `create_savings_plan` (client `savingsplans`)
- IAM actions: `savingsplans:CreateSavingsPlan`, `savingsplans:TagResource`

Request (`CreateSavingsPlanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `savingsPlanOfferingId` | string | body | yes |  | The ID of the offering. |
| `commitment` | string | body | yes |  | The hourly commitment, in the same currency of the `savingsPlanOfferingId`. This is a value between 0.001 and 1 million. You cannot specify more than five digits after the decimal point. |
| `upfrontPaymentAmount` | string | body | no |  | The up-front payment amount. This is a whole number between 50 and 99 percent of the total value of the Savings Plan. This parameter is only supported if the payment option is `Partial Upfront`. |
| `purchaseTime` | timestamp | body | no |  | The purchase time of the Savings Plan in UTC format (YYYY-MM-DDTHH:MM:SSZ). |
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |
| `tags` | map<string, string> | body | no |  | One or more tags. |

Response (`CreateSavingsPlanResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `savingsPlanId` | string | body |  | The ID of the Savings Plan. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteQueuedSavingsPlan`

- Deletes the queued purchase for the specified Savings Plan.
- HTTP: `POST /DeleteQueuedSavingsPlan` (success 200)
- CLI: `aws savingsplans delete-queued-savings-plan`
- boto3: `delete_queued_savings_plan` (client `savingsplans`)
- IAM actions: `savingsplans:DeleteQueuedSavingsPlan`

Request (`DeleteQueuedSavingsPlanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `savingsPlanId` | string | body | yes |  | The ID of the Savings Plan. |

Response (`DeleteQueuedSavingsPlanResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeSavingsPlanRates`

- Describes the rates for a specific, existing Savings Plan.
- HTTP: `POST /DescribeSavingsPlanRates` (success 200)
- CLI: `aws savingsplans describe-savings-plan-rates`
- boto3: `describe_savings_plan_rates` (client `savingsplans`)
- IAM actions: `savingsplans:DescribeSavingsPlanRates`

Request (`DescribeSavingsPlanRatesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `savingsPlanId` | string | body | yes |  | The ID of the Savings Plan. |
| `filters` | list<[SavingsPlanRateFilter](shapes-1.md#savingsplanratefilter)> | body | no |  | The filters. |
| `nextToken` | string | body | no | length 0..1024; pattern `^[A-Za-z0-9/=\+]+$` | The token for the next page of results. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of results to return with a single call. To retrieve additional results, make another call with the returned token value. |

Response (`DescribeSavingsPlanRatesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `savingsPlanId` | string | body |  | The ID of the Savings Plan. |
| `searchResults` | list<[SavingsPlanRate](shapes-1.md#savingsplanrate)> | body |  | Information about the Savings Plan rates. |
| `nextToken` | string | body | length 0..1024; pattern `^[A-Za-z0-9/=\+]+$` | The token to use to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeSavingsPlans`

- Describes the specified Savings Plans.
- HTTP: `POST /DescribeSavingsPlans` (success 200)
- CLI: `aws savingsplans describe-savings-plans`
- boto3: `describe_savings_plans` (client `savingsplans`)
- IAM actions: `savingsplans:DescribeSavingsPlans`

Request (`DescribeSavingsPlansRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `savingsPlanArns` | list<string> | body | no | length 0..100 | The Amazon Resource Names (ARN) of the Savings Plans. |
| `savingsPlanIds` | list<string> | body | no |  | The IDs of the Savings Plans. |
| `nextToken` | string | body | no | length 0..1024; pattern `^[A-Za-z0-9/=\+]+$` | The token for the next page of results. |
| `maxResults` | integer | body | no | range 1..1000 | The maximum number of results to return with a single call. To retrieve additional results, make another call with the returned token value. |
| `states` | list<[SavingsPlanState](shapes-1.md#savingsplanstate)> | body | no |  | The current states of the Savings Plans. |
| `filters` | list<[SavingsPlanFilter](shapes-1.md#savingsplanfilter)> | body | no |  | The filters. |

Response (`DescribeSavingsPlansResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `savingsPlans` | list<[SavingsPlan](shapes-1.md#savingsplan)> | body |  | Information about the Savings Plans. |
| `nextToken` | string | body | length 0..1024; pattern `^[A-Za-z0-9/=\+]+$` | The token to use to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeSavingsPlansOfferingRates`

- Describes the offering rates for Savings Plans you might want to purchase.
- HTTP: `POST /DescribeSavingsPlansOfferingRates` (success 200)
- CLI: `aws savingsplans describe-savings-plans-offering-rates`
- boto3: `describe_savings_plans_offering_rates` (client `savingsplans`)
- IAM actions: `savingsplans:DescribeSavingsPlansOfferingRates`

Request (`DescribeSavingsPlansOfferingRatesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `savingsPlanOfferingIds` | list<string> | body | no |  | The IDs of the offerings. |
| `savingsPlanPaymentOptions` | list<[SavingsPlanPaymentOption](shapes-1.md#savingsplanpaymentoption)> | body | no |  | The payment options. |
| `savingsPlanTypes` | list<[SavingsPlanType](shapes-1.md#savingsplantype)> | body | no |  | The plan types. |
| `products` | list<[SavingsPlanProductType](shapes-1.md#savingsplanproducttype)> | body | no |  | The Amazon Web Services products. |
| `serviceCodes` | list<[SavingsPlanRateServiceCode](shapes-1.md#savingsplanrateservicecode)> | body | no |  | The services. |
| `usageTypes` | list<string> | body | no |  | The usage details of the line item in the billing report. |
| `operations` | list<string> | body | no |  | The specific Amazon Web Services operation for the line item in the billing report. |
| `filters` | list<[SavingsPlanOfferingRateFilterElement](shapes-1.md#savingsplanofferingratefilterelement)> | body | no |  | The filters. |
| `nextToken` | string | body | no | length 0..1024; pattern `^[A-Za-z0-9/=\+]+$` | The token for the next page of results. |
| `maxResults` | integer | body | no | range 0..1000; model default `0` | The maximum number of results to return with a single call. To retrieve additional results, make another call with the returned token value. |

Response (`DescribeSavingsPlansOfferingRatesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `searchResults` | list<[SavingsPlanOfferingRate](shapes-1.md#savingsplanofferingrate)> | body |  | Information about the Savings Plans offering rates. |
| `nextToken` | string | body | length 0..1024; pattern `^[A-Za-z0-9/=\+]+$` | The token to use to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `DescribeSavingsPlansOfferings`

- Describes the offerings for the specified Savings Plans.
- HTTP: `POST /DescribeSavingsPlansOfferings` (success 200)
- CLI: `aws savingsplans describe-savings-plans-offerings`
- boto3: `describe_savings_plans_offerings` (client `savingsplans`)
- IAM actions: `savingsplans:DescribeSavingsPlansOfferings`

Request (`DescribeSavingsPlansOfferingsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `offeringIds` | list<string> | body | no |  | The IDs of the offerings. |
| `paymentOptions` | list<[SavingsPlanPaymentOption](shapes-1.md#savingsplanpaymentoption)> | body | no |  | The payment options. |
| `productType` | [SavingsPlanProductType](shapes-1.md#savingsplanproducttype) | body | no |  | The product type. |
| `planTypes` | list<[SavingsPlanType](shapes-1.md#savingsplantype)> | body | no |  | The plan types. |
| `durations` | list<long> | body | no |  | The duration, in seconds. |
| `currencies` | list<[CurrencyCode](shapes-1.md#currencycode)> | body | no |  | The currencies. |
| `descriptions` | list<string> | body | no |  | The descriptions. |
| `serviceCodes` | list<string> | body | no |  | The services. |
| `usageTypes` | list<string> | body | no |  | The usage details of the line item in the billing report. |
| `operations` | list<string> | body | no |  | The specific Amazon Web Services operation for the line item in the billing report. |
| `filters` | list<[SavingsPlanOfferingFilterElement](shapes-1.md#savingsplanofferingfilterelement)> | body | no |  | The filters. |
| `nextToken` | string | body | no | length 0..1024; pattern `^[A-Za-z0-9/=\+]+$` | The token for the next page of results. |
| `maxResults` | integer | body | no | range 0..1000; model default `0` | The maximum number of results to return with a single call. To retrieve additional results, make another call with the returned token value. |

Response (`DescribeSavingsPlansOfferingsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `searchResults` | list<[SavingsPlanOffering](shapes-1.md#savingsplanoffering)> | body |  | Information about the Savings Plans offerings. |
| `nextToken` | string | body | length 0..1024; pattern `^[A-Za-z0-9/=\+]+$` | The token to use to retrieve the next page of results. This value is null when there are no more results to return. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags for the specified resource.
- HTTP: `POST /ListTagsForResource` (success 200)
- CLI: `aws savingsplans list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `savingsplans`)
- IAM actions: `savingsplans:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | pattern `^arn:aws:[a-z]+:([a-z]{2}-[a-z]+-\d{1}\|):(\d{12}):savingsplan\/([0-9a-f]{8}-[0-9a-f]{4}-[1-5][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12})$` | The Amazon Resource Name (ARN) of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body |  | Information about the tags. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

### `ReturnSavingsPlan`

- Returns the specified Savings Plan.
- HTTP: `POST /ReturnSavingsPlan` (success 200)
- CLI: `aws savingsplans return-savings-plan`
- boto3: `return_savings_plan` (client `savingsplans`)
- IAM actions: `savingsplans:ReturnSavingsPlan`

Request (`ReturnSavingsPlanRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `savingsPlanId` | string | body | yes |  | The ID of the Savings Plan. |
| `clientToken` | string | body | no |  | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. |

Response (`ReturnSavingsPlanResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `savingsPlanId` | string | body |  | The ID of the Savings Plan. |

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds the specified tags to the specified resource.
- HTTP: `POST /TagResource` (success 200)
- CLI: `aws savingsplans tag-resource`
- boto3: `tag_resource` (client `savingsplans`)
- IAM actions: `savingsplans:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | pattern `^arn:aws:[a-z]+:([a-z]{2}-[a-z]+-\d{1}\|):(\d{12}):savingsplan\/([0-9a-f]{8}-[0-9a-f]{4}-[1-5][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12})$` | The Amazon Resource Name (ARN) of the resource. |
| `tags` | map<string, string> | body | yes |  | One or more tags. For example, { "tags": {"key1":"value1", "key2":"value2"} }. |

Response (`TagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes the specified tags from the specified resource.
- HTTP: `POST /UntagResource` (success 200)
- CLI: `aws savingsplans untag-resource`
- boto3: `untag_resource` (client `savingsplans`)
- IAM actions: `savingsplans:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | body | yes | pattern `^arn:aws:[a-z]+:([a-z]{2}-[a-z]+-\d{1}\|):(\d{12}):savingsplan\/([0-9a-f]{8}-[0-9a-f]{4}-[1-5][0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12})$` | The Amazon Resource Name (ARN) of the resource. |
| `tagKeys` | list<string> | body | yes |  | The tag keys. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ValidationException`](shapes-1.md#validationexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/savingsplans/service/2019-06-28/savingsplans-2019-06-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_savingsplans.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/savingsplans/2019-06-28/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/savingsplans/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
