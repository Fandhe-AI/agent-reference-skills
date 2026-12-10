---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pricing/service/2017-10-15/pricing-2017-10-15.json
---

# AWS Price List Service (`pricing`)

## Signature / Usage

- The Amazon Web Services Price List API is a centralized and convenient way to programmatically query Amazon Web Services for services, products, and pricing information.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pricing/service/2017-10-15/pricing-2017-10-15.json#L25-L31 (the `aws.api#service` trait of `AWSPriceListService`, lines 25-31 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Pricing",
          "arnNamespace": "pricing",
          "cloudFormationName": "Pricing",
          "cloudTrailEventSource": "pricelist.amazonaws.com",
          "endpointPrefix": "api.pricing"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `pricing` |
| sdkId | `Pricing` |
| API version | `2017-10-15` |
| CLI namespace | `aws pricing` |
| IAM prefix | `pricing` |
| Skill | Not yet covered (planned: `aws-cost-billing`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/pricing/service/2017-10-15/pricing-2017-10-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_pricing.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/pricing/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
