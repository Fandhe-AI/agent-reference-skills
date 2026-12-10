---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json
---

# Amazon QuickSight (`quicksight`)

## Signature / Usage

- Amazon Quick Sight is a fully managed, serverless business intelligence service for the Amazon Web Services Cloud that makes it easy to extend data and insights to every user in your organization.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json#L65995-L66001 (the `aws.api#service` trait of `QuickSight_20180401`, lines 65995-66001 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "QuickSight",
          "arnNamespace": "quicksight",
          "cloudFormationName": "QuickSight",
          "cloudTrailEventSource": "quicksight.amazonaws.com",
          "endpointPrefix": "quicksight"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `quicksight` |
| sdkId | `QuickSight` |
| API version | `2018-04-01` |
| CLI namespace | `aws quicksight` |
| IAM prefix | `quicksight` |
| Skill | Not yet covered (planned: `aws-analytics`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/quicksight/service/2018-04-01/quicksight-2018-04-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_quicksight.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/quicksight/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
