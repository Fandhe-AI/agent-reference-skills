---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pricing/service/2017-10-15/pricing-2017-10-15.json
---

# AWS Price List Service data types (pricing)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `pricing`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pricing/service/2017-10-15/pricing-2017-10-15.json#L874-L886 (shape `AccessDeniedException`, lines 874-886 of the model file, verbatim):

```json
    "com.amazonaws.pricing#AccessDeniedException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "com.amazonaws.pricing#errorMessage"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>General authentication failure. The request wasn't signed correctly.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 401
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 401)
- General authentication failure. The request wasn't signed correctly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AttributeValue

- Kind: structure
- The values of a given attribute, such as `Throughput Optimized HDD` or `Provisioned IOPS` for the `Amazon EC2` `volumeType` attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Value` | string | no |  | The specific value of an `attributeName`. |

### ExpiredNextTokenException

- Kind: structure (error, client, HTTP 400)
- The pagination token expired. Try again without a pagination token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Filter

- Kind: structure
- The constraints that you want all returned products to match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [FilterType](shapes-1.md#filtertype) | yes |  | The type of filter that you want to use.<br>Valid values are:<br>- `TERM_MATCH`: Returns only products that match both the given filter field and the given value.<br>- `EQUALS`: Returns products that have a field value exactly matching the provided value.<br>- `CONTAINS`: Returns products where the field value contains the provided value as a substring.<br>- `ANY_OF`: Returns products where the field value is any of the provided values.<br>- `NONE_OF`: Returns products where the field value is not any of the provided values. |
| `Field` | string | yes | length 1..1024 | The product metadata field that you want to filter on. You can filter by just the service code to see all products for a specific service, filter by just the attribute name to see a specific attribute for multiple services, or use both a service code and an attribute name to retrieve only products that match both fields.<br>Valid values include: `ServiceCode`, and all attribute names<br>For example, you can filter by the `AmazonEC2` service code and the `volumeType` attribute name to get the prices for only Amazon EC2 volumes. |
| `Value` | string | yes | length 1..1024 | The service code or attribute value that you want to filter by. If you're filtering by service code this is the actual service code, such as `AmazonEC2`. If you're filtering by attribute name, this is the attribute value that you want the returned products to match, such as a `Provisioned IOPS` volume. |

### FilterType

- Kind: enum

| Value | Description |
|---|---|
| `TERM_MATCH` |  |
| `EQUALS` |  |
| `CONTAINS` |  |
| `ANY_OF` |  |
| `NONE_OF` |  |

### InternalErrorException

- Kind: structure (error, server, HTTP 500)
- An error on the server occurred during the processing of your request. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidNextTokenException

- Kind: structure (error, client, HTTP 400)
- The pagination token is invalid. Try again without a pagination token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### InvalidParameterException

- Kind: structure (error, client, HTTP 400)
- One or more parameters had an invalid value.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### NotFoundException

- Kind: structure (error, client, HTTP 400)
- The requested resource can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### PriceList

- Kind: structure
- This feature is in preview release and is subject to change. Your use of Amazon Web Services Price List API is subject to the Beta Service Participation terms of the [Amazon Web Services Service Terms](https://aws.amazon.com/service-terms/) (Section 1.10).<br>This is the type of price list references that match your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PriceListArn` | string | no | length 18..2048; pattern `^arn:[A-Za-z0-9][-.A-Za-z0-9]{0,62}:pricing:::price-list/[A-Za-z0-9+_/.-]{1,1023}$` | The unique identifier that maps to where your Price List files are located. `PriceListArn` can be obtained from the [`ListPriceList`](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_pricing_ListPriceLists.html) response. |
| `RegionCode` | string | no | length 1..255 | This is used to filter the Price List by Amazon Web Services Region. For example, to get the price list only for the `US East (N. Virginia)` Region, use `us-east-1`. If nothing is specified, you retrieve price lists for all applicable Regions. The available `RegionCode` list can be retrieved from [`GetAttributeValues`](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_pricing_GetAttributeValues.html) API. |
| `CurrencyCode` | string | no | pattern `^[A-Z]{3}$` | The three alphabetical character ISO-4217 currency code the Price List files are denominated in. |
| `FileFormats` | list<string> | no |  | The format you want to retrieve your Price List files. The `FileFormat` can be obtained from the [`ListPriceList`](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_pricing_ListPriceLists.html) response. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource can't be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Service

- Kind: structure
- The metadata for a service, such as the service code and available attribute names.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServiceCode` | string | yes |  | The code for the Amazon Web Services service. |
| `AttributeNames` | list<string> | no |  | The attributes that are available for this service. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- You've made too many requests exceeding service quotas.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pricing/service/2017-10-15/pricing-2017-10-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
