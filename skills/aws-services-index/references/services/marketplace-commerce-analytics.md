---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/marketplace-commerce-analytics/service/2015-07-01/marketplace-commerce-analytics-2015-07-01.json
---

# AWS Marketplace Commerce Analytics (`marketplace-commerce-analytics`)

## Signature / Usage

- Provides AWS Marketplace business intelligence data on-demand.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/marketplace-commerce-analytics/service/2015-07-01/marketplace-commerce-analytics-2015-07-01.json#L332-L339 (the `aws.api#service` trait of `MarketplaceCommerceAnalytics20150701`, lines 332-339 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Marketplace Commerce Analytics",
          "arnNamespace": "marketplacecommerceanalytics",
          "cloudFormationName": "MarketplaceCommerceAnalytics",
          "cloudTrailEventSource": "marketplacecommerceanalytics.amazonaws.com",
          "docId": "marketplacecommerceanalytics-2015-07-01",
          "endpointPrefix": "marketplacecommerceanalytics"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `marketplace-commerce-analytics` |
| sdkId | `Marketplace Commerce Analytics` |
| API version | `2015-07-01` |
| CLI namespace | `aws marketplacecommerceanalytics` |
| IAM prefix | `marketplacecommerceanalytics` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/marketplace-commerce-analytics/service/2015-07-01/marketplace-commerce-analytics-2015-07-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_marketplacecommerceanalytics.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/marketplacecommerceanalytics/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
