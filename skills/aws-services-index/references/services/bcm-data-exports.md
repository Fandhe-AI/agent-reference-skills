---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-data-exports/service/2023-11-26/bcm-data-exports-2023-11-26.json
---

# AWS Billing and Cost Management Data Exports (`bcm-data-exports`)

## Signature / Usage

- You can use the Data Exports API to create customized exports from multiple Amazon Web Services cost management and billing datasets, such as cost and usage data and cost optimization recommendations.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-data-exports/service/2023-11-26/bcm-data-exports-2023-11-26.json#L36-L42 (the `aws.api#service` trait of `AWSBillingAndCostManagementDataExports`, lines 36-42 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "BCM Data Exports",
          "arnNamespace": "bcm-data-exports",
          "cloudFormationName": "BCMDataExports",
          "cloudTrailEventSource": "bcm-data-exports.amazonaws.com",
          "endpointPrefix": "bcm-data-exports"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `bcm-data-exports` |
| sdkId | `BCM Data Exports` |
| API version | `2023-11-26` |
| CLI namespace | `aws bcm-data-exports` |
| IAM prefix | `bcm-data-exports` |
| Skill | Not yet covered (planned: `aws-cost-billing`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/bcm-data-exports/service/2023-11-26/bcm-data-exports-2023-11-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_bcm-data-exports.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/bcm-data-exports/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
