---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-recommended-actions/service/2024-11-14/bcm-recommended-actions-2024-11-14.json
---

# AWS Billing and Cost Management Recommended Actions (`bcm-recommended-actions`)

## Signature / Usage

- You can use the Billing and Cost Management Recommended Actions API to programmatically query your best practices and recommendations to optimize your costs.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-recommended-actions/service/2024-11-14/bcm-recommended-actions-2024-11-14.json#L13-L18 (the `aws.api#service` trait of `AWSBillingAndCostManagementRecommendedActions`, lines 13-18 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "BCM Recommended Actions",
          "arnNamespace": "bcm-recommended-actions",
          "endpointPrefix": "bcm-recommended-actions",
          "docId": "bcm-recommended-actions-2024-11-14"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `bcm-recommended-actions` |
| sdkId | `BCM Recommended Actions` |
| API version | `2024-11-14` |
| CLI namespace | `aws bcm-recommended-actions` |
| IAM prefix | `bcm-recommended-actions` |
| Skill | Not yet covered (planned: `aws-cost-billing`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-recommended-actions/service/2024-11-14/bcm-recommended-actions-2024-11-14.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bcm-recommended-actions.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bcm-recommended-actions/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
