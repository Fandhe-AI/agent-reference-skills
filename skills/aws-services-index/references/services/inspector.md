---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/inspector/service/2016-02-16/inspector-2016-02-16.json
---

# Amazon Inspector (`inspector`)

## Signature / Usage

- Amazon Inspector enables you to analyze the behavior of your AWS resources and to identify potential security issues.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/inspector/service/2016-02-16/inspector-2016-02-16.json#L3448-L3454 (the `aws.api#service` trait of `InspectorService`, lines 3448-3454 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Inspector",
          "arnNamespace": "inspector",
          "cloudFormationName": "Inspector",
          "cloudTrailEventSource": "inspector.amazonaws.com",
          "endpointPrefix": "inspector"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `inspector` |
| sdkId | `Inspector` |
| API version | `2016-02-16` |
| CLI namespace | `aws inspector` |
| IAM prefix | `inspector` |
| Skill | Not yet covered (planned: `aws-security`) |
| Guides | User Guide: https://docs.aws.amazon.com/inspector/latest/user/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/inspector/service/2016-02-16/inspector-2016-02-16.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_inspector.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/inspector/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
