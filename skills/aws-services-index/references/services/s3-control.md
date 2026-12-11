---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json
---

# AWS S3 Control (`s3-control`)

## Signature / Usage

- Amazon Web Services S3 Control provides access to Amazon S3 control plane actions.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json#L329-L336 (the `aws.api#service` trait of `AWSS3ControlServiceV20180820`, lines 329-336 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "S3 Control",
          "arnNamespace": "s3",
          "cloudFormationName": "S3Control",
          "cloudTrailEventSource": "s3control.amazonaws.com",
          "docId": "s3control-2018-08-20",
          "endpointPrefix": "s3-control"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `s3-control` |
| sdkId | `S3 Control` |
| API version | `2018-08-20` |
| CLI namespace | `aws s3control` |
| IAM prefix | `s3` |
| Skill | Covered by `aws-s3` |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/s3control/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
