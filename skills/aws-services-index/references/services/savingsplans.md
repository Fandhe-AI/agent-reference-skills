---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/savingsplans/service/2019-06-28/savingsplans-2019-06-28.json
---

# AWS Savings Plans (`savingsplans`)

## Signature / Usage

- Savings Plans are a pricing model that offer significant savings on Amazon Web Services usage (for example, on Amazon EC2 instances).

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/savingsplans/service/2019-06-28/savingsplans-2019-06-28.json#L68-L74 (the `aws.api#service` trait of `AWSSavingsPlan`, lines 68-74 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "savingsplans",
          "arnNamespace": "savingsplans",
          "cloudFormationName": "Savingsplans",
          "cloudTrailEventSource": "savingsplans.amazonaws.com",
          "endpointPrefix": "savingsplans"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `savingsplans` |
| sdkId | `savingsplans` |
| API version | `2019-06-28` |
| CLI namespace | `aws savingsplans` |
| IAM prefix | `savingsplans` |
| Skill | Not yet covered (planned: `aws-cost-billing`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/savingsplans/service/2019-06-28/savingsplans-2019-06-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_savingsplans.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/savingsplans/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
