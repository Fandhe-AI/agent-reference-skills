---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/connectcases/service/2022-10-03/connectcases-2022-10-03.json
---

# Amazon Connect Cases (`connectcases`)

## Signature / Usage

- With Connect Customer Cases, your agents can track and manage customer issues that require multiple interactions, follow-up tasks, and teams in your contact center.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/connectcases/service/2022-10-03/connectcases-2022-10-03.json#L55-L60 (the `aws.api#service` trait of `AmazonConnectCases`, lines 55-60 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "ConnectCases",
          "arnNamespace": "cases",
          "cloudTrailEventSource": "event-source-placeholder",
          "endpointPrefix": "cases"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `connectcases` |
| sdkId | `ConnectCases` |
| API version | `2022-10-03` |
| CLI namespace | `aws connectcases` |
| IAM prefix | `cases` |
| Skill | Out of scope |
| Guides | API Reference: https://docs.aws.amazon.com/cases/latest/APIReference/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/connectcases/service/2022-10-03/connectcases-2022-10-03.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_connectcases.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/connectcases/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
