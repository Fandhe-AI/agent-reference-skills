---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sts/service/2011-06-15/sts-2011-06-15.json
---

# AWS Security Token Service (`sts`)

## Signature / Usage

- Amazon Web Services provides Security Token Service (STS) as a web service that enables you to request temporary, limited-privilege credentials for users.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sts/service/2011-06-15/sts-2011-06-15.json#L74-L80 (the `aws.api#service` trait of `AWSSecurityTokenServiceV20110615`, lines 74-80 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "STS",
          "arnNamespace": "sts",
          "cloudFormationName": "STS",
          "cloudTrailEventSource": "sts.amazonaws.com",
          "endpointPrefix": "sts"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `sts` |
| sdkId | `STS` |
| API version | `2011-06-15` |
| CLI namespace | `aws sts` |
| IAM prefix | `sts` |
| Skill | Covered by `aws-iam` |
| Guides | API Reference: https://docs.aws.amazon.com/STS/latest/APIReference/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sts/service/2011-06-15/sts-2011-06-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sts.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sts/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
