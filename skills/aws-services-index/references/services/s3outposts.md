---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3outposts/service/2017-07-25/s3outposts-2017-07-25.json
---

# Amazon S3 on Outposts (`s3outposts`)

## Signature / Usage

- Amazon S3 on Outposts provides access to S3 on Outposts operations.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3outposts/service/2017-07-25/s3outposts-2017-07-25.json#L837-L843 (the `aws.api#service` trait of `S3Outposts`, lines 837-843 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "S3Outposts",
          "arnNamespace": "s3-outposts",
          "cloudFormationName": "S3Outposts",
          "cloudTrailEventSource": "s3outposts.amazonaws.com",
          "endpointPrefix": "s3-outposts"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `s3outposts` |
| sdkId | `S3Outposts` |
| API version | `2017-07-25` |
| CLI namespace | `aws s3outposts` |
| IAM prefix | `s3-outposts` |
| Skill | Out of scope |
| Guides | User Guide: https://docs.aws.amazon.com/AmazonS3/latest/s3-outposts/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3outposts/service/2017-07-25/s3outposts-2017-07-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3outposts.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/s3outposts/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
