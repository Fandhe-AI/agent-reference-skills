---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pricing/service/2017-10-15/pricing-2017-10-15.json
---

# AWS Price List Service operations (pricing)

## Signature / Usage

Operations of `pricing` (sdkId `Pricing`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `DescribeServices`

- Returns the metadata for one service or a list of the metadata for all services. Use this without a service code to get the service codes for all services. Use it with a service code, such as `AmazonEC2`, to get information specific to that service, such as the attribute names available for that service. For example, some of the attribute names available for EC2 are `volumeType`, `maxIopsVolume`, `operation`, `locationType`, and `instanceCapacity10xlarge`.
- HTTP: `POST /` with `X-Amz-Target: AWSPriceListService.DescribeServices`
- CLI: `aws pricing describe-services`
- boto3: `describe_services` (client `pricing`)
- IAM actions: `pricing:DescribeServices`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Services`, pageSize `MaxResults`

Request (`DescribeServicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCode` | string | no |  | The code for the service whose information you want to retrieve, such as `AmazonEC2`. You can use the `ServiceCode` to filter the results in a `GetProducts` call. To retrieve a list of all services, leave this blank. |
| `FormatVersion` | string | no | length 1..32 | The format version that you want the response to be in.<br>Valid values are: `aws_v1` |
| `NextToken` | string | no |  | The pagination token that indicates the next set of results that you want to retrieve. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results that you want returned in the response. |

Response (`DescribeServicesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Services` | list<[Service](shapes-1.md#service)> |  | The service metadata for the service or services in the response. |
| `FormatVersion` | string | length 1..32 | The format version of the response. For example, `aws_v1`. |
| `NextToken` | string |  | The pagination token for the next set of retrievable results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ExpiredNextTokenException`](shapes-1.md#expirednexttokenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetAttributeValues`

- Returns a list of attribute values. Attributes are similar to the details in a Price List API offer file. For a list of available attributes, see [Offer File Definitions](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/reading-an-offer.html#pps-defs) in the [Billing and Cost Management User Guide](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/billing-what-is.html).
- HTTP: `POST /` with `X-Amz-Target: AWSPriceListService.GetAttributeValues`
- CLI: `aws pricing get-attribute-values`
- boto3: `get_attribute_values` (client `pricing`)
- IAM actions: `pricing:GetAttributeValues`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AttributeValues`, pageSize `MaxResults`

Request (`GetAttributeValuesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCode` | string | yes |  | The service code for the service whose attributes you want to retrieve. For example, if you want the retrieve an EC2 attribute, use `AmazonEC2`. |
| `AttributeName` | string | yes |  | The name of the attribute that you want to retrieve the values for, such as `volumeType`. |
| `NextToken` | string | no |  | The pagination token that indicates the next set of results that you want to retrieve. |
| `MaxResults` | integer | no | range 1..10000 | The maximum number of results to return in response. |

Response (`GetAttributeValuesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AttributeValues` | list<[AttributeValue](shapes-1.md#attributevalue)> |  | The list of values for an attribute. For example, `Throughput Optimized HDD` and `Provisioned IOPS` are two available values for the `AmazonEC2` `volumeType`. |
| `NextToken` | string |  | The pagination token that indicates the next set of results to retrieve. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ExpiredNextTokenException`](shapes-1.md#expirednexttokenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

Example from the model (`smithy.api#examples` of `GetAttributeValues`, lines 1215-1234 of the model file, verbatim): To retrieve a list of attribute values

```json
          {
            "title": "To retrieve a list of attribute values",
            "documentation": "This operation returns a list of values available for the given attribute.",
            "input": {
              "ServiceCode": "AmazonEC2",
              "AttributeName": "volumeType",
              "MaxResults": 2
            },
            "output": {
              "NextToken": "GpgauEXAMPLEezucl5LV0w==:7GzYJ0nw0DBTJ2J66EoTIIynE6O1uXwQtTRqioJzQadBnDVgHPzI1en4BUQnPCLpzeBk9RQQAWaFieA4+DapFAGLgk+Z/9/cTw9GldnPOHN98+FdmJP7wKU3QQpQ8MQr5KOeBkIsAqvAQYdL0DkL7tHwPtE5iCEByAmg9gcC/yBU1vAOsf7R3VaNN4M5jMDv3woSWqASSIlBVB6tgW78YL22KhssoItM/jWW+aP6Jqtq4mldxp/ct6DWAl+xLFwHU/CbketimPPXyqHF3/UXDw==",
              "AttributeValues": [
                {
                  "Value": "Throughput Optimized HDD"
                },
                {
                  "Value": "Provisioned IOPS"
                }
              ]
            }
          }
```

### `GetPriceListFileUrl`

- This feature is in preview release and is subject to change. Your use of Amazon Web Services Price List API is subject to the Beta Service Participation terms of the [Amazon Web Services Service Terms](https://aws.amazon.com/service-terms/) (Section 1.10).<br>This returns the URL that you can retrieve your Price List file from. This URL is based on the `PriceListArn` and `FileFormat` that you retrieve from the [ListPriceLists](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_pricing_ListPriceLists.html) response.
- HTTP: `POST /` with `X-Amz-Target: AWSPriceListService.GetPriceListFileUrl`
- CLI: `aws pricing get-price-list-file-url`
- boto3: `get_price_list_file_url` (client `pricing`)
- IAM actions: `pricing:GetPriceListFileUrl`

Request (`GetPriceListFileUrlRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PriceListArn` | string | yes | length 18..2048; pattern `^arn:[A-Za-z0-9][-.A-Za-z0-9]{0,62}:pricing:::price-list/[A-Za-z0-9+_/.-]{1,1023}$` | The unique identifier that maps to where your Price List files are located. `PriceListArn` can be obtained from the [ListPriceLists](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_pricing_ListPriceLists.html) response. |
| `FileFormat` | string | yes | length 1..255 | The format that you want to retrieve your Price List files in. The `FileFormat` can be obtained from the [ListPriceLists](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_pricing_ListPriceLists.html) response. |

Response (`GetPriceListFileUrlResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Url` | string |  | The URL to download your Price List file from. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `GetProducts`

- Returns a list of all products that match the filter criteria.
- HTTP: `POST /` with `X-Amz-Target: AWSPriceListService.GetProducts`
- CLI: `aws pricing get-products`
- boto3: `get_products` (client `pricing`)
- IAM actions: `pricing:GetProducts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PriceList`, pageSize `MaxResults`

Request (`GetProductsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCode` | string | yes |  | The code for the service whose products you want to retrieve. |
| `Filters` | list<[Filter](shapes-1.md#filter)> | no | length 0..50 | The list of filters that limit the returned products. only products that match all filters are returned. |
| `FormatVersion` | string | no | length 1..32 | The format version that you want the response to be in.<br>Valid values are: `aws_v1` |
| `NextToken` | string | no |  | The pagination token that indicates the next set of results that you want to retrieve. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return in the response. |

Response (`GetProductsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `FormatVersion` | string | length 1..32 | The format version of the response. For example, aws_v1. |
| `PriceList` | list<string> |  | The list of products that match your filters. The list contains both the product metadata and the price information. |
| `NextToken` | string |  | The pagination token that indicates the next set of results to retrieve. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ExpiredNextTokenException`](shapes-1.md#expirednexttokenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `ListPriceLists`

- This feature is in preview release and is subject to change. Your use of Amazon Web Services Price List API is subject to the Beta Service Participation terms of the [Amazon Web Services Service Terms](https://aws.amazon.com/service-terms/) (Section 1.10).<br>This returns a list of Price List references that the requester if authorized to view, given a `ServiceCode`, `CurrencyCode`, and an `EffectiveDate`. Use without a `RegionCode` filter to list Price List references from all available Amazon Web Services Regions. Use with a `RegionCode` filter to get the Price List reference that's specific to a specific Amazon Web Services Region. You can use the `PriceListArn` from the response to get your preferred Price List files through the [GetPriceListFileUrl](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_pricing_GetPriceListFileUrl.html) API.
- HTTP: `POST /` with `X-Amz-Target: AWSPriceListService.ListPriceLists`
- CLI: `aws pricing list-price-lists`
- boto3: `list_price_lists` (client `pricing`)
- IAM actions: `pricing:ListPriceLists`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `PriceLists`, pageSize `MaxResults`

Request (`ListPriceListsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCode` | string | yes | length 1..32 | The service code or the Savings Plans service code for the attributes that you want to retrieve. For example, to get the list of applicable Amazon EC2 price lists, use `AmazonEC2`. For a full list of service codes containing On-Demand and Reserved Instance (RI) pricing, use the [DescribeServices](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_pricing_DescribeServices.html#awscostmanagement-pricing_DescribeServices-request-FormatVersion) API.<br>To retrieve the Reserved Instance and Compute Savings Plans price lists, use `ComputeSavingsPlans`.<br>To retrieve Machine Learning Savings Plans price lists, use `MachineLearningSavingsPlans`. |
| `EffectiveDate` | timestamp | yes |  | The date that the Price List file prices are effective from. |
| `RegionCode` | string | no | length 1..255 | This is used to filter the Price List by Amazon Web Services Region. For example, to get the price list only for the `US East (N. Virginia)` Region, use `us-east-1`. If nothing is specified, you retrieve price lists for all applicable Regions. The available `RegionCode` list can be retrieved from [GetAttributeValues](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_pricing_GetAttributeValues.html) API. |
| `CurrencyCode` | string | yes | pattern `^[A-Z]{3}$` | The three alphabetical character ISO-4217 currency code that the Price List files are denominated in. |
| `NextToken` | string | no |  | The pagination token that indicates the next set of results that you want to retrieve. |
| `MaxResults` | integer | no | range 1..100 | The maximum number of results to return in the response. |

Response (`ListPriceListsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PriceLists` | list<[PriceList](shapes-1.md#pricelist)> |  | The type of price list references that match your request. |
| `NextToken` | string |  | The pagination token that indicates the next set of results to retrieve. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ExpiredNextTokenException`](shapes-1.md#expirednexttokenexception), [`InternalErrorException`](shapes-1.md#internalerrorexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pricing/service/2017-10-15/pricing-2017-10-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pricing.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/pricing/2017-10-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 1 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/pricing/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
