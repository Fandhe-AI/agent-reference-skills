---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/budgets/service/2016-10-20/budgets-2016-10-20.json
---

# AWS Budgets (`budgets`)

## Signature / Usage

- Use the Amazon Web Services Budgets API to plan your service usage, service costs, and instance reservations.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/budgets/service/2016-10-20/budgets-2016-10-20.json#L116-L122 (the `aws.api#service` trait of `AWSBudgetServiceGateway`, lines 116-122 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Budgets",
          "arnNamespace": "budgets",
          "cloudFormationName": "Budgets",
          "cloudTrailEventSource": "budgets.amazonaws.com",
          "endpointPrefix": "budgets"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `budgets` |
| sdkId | `Budgets` |
| API version | `2016-10-20` |
| CLI namespace | `aws budgets` |
| IAM prefix | `budgets` |
| Skill | Not yet covered (planned: `aws-cost-billing`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/budgets/service/2016-10-20/budgets-2016-10-20.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_budgets.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/budgets/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
