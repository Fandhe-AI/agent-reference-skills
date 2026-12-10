---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/billingconductor/service/2021-07-30/billingconductor-2021-07-30.json
---

# AWSBillingConductor (`billingconductor`)

## Signature / Usage

- Billing Conductor is a fully managed service that you can use to customize a [pro forma](https://docs.aws.amazon.com/billingconductor/latest/userguide/understanding-eb.html#eb-other-definitions) version of your billing data each month, to accurately show or chargeback your end customers.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/billingconductor/service/2021-07-30/billingconductor-2021-07-30.json#L48-L51 (the `aws.api#service` trait of `AWSBillingConductor`, lines 48-51 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "billingconductor",
          "arnNamespace": "billingconductor"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `billingconductor` |
| sdkId | `billingconductor` |
| API version | `2021-07-30` |
| CLI namespace | `aws billingconductor` |
| IAM prefix | `billingconductor` |
| Skill | Not yet covered (planned: `aws-cost-billing`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/billingconductor/service/2021-07-30/billingconductor-2021-07-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_billingconductor.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/billingconductor/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
