---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json
---

# Amazon CloudFront (`cloudfront`)

## Signature / Usage

- This is the Amazon CloudFront API Reference.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json#L2018-L2024 (the `aws.api#service` trait of `Cloudfront2020_05_31`, lines 2018-2024 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "CloudFront",
          "arnNamespace": "cloudfront",
          "cloudFormationName": "CloudFront",
          "cloudTrailEventSource": "cloudfront.amazonaws.com",
          "endpointPrefix": "cloudfront"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `cloudfront` |
| sdkId | `CloudFront` |
| API version | `2020-05-31` |
| CLI namespace | `aws cloudfront` |
| IAM prefix | `cloudfront` |
| Skill | Not yet covered (planned: `aws-networking`) |
| Guides | Developer Guide: https://docs.aws.amazon.com/AmazonCloudFront/latest/DeveloperGuide/<br>API Reference: https://docs.aws.amazon.com/cloudfront/latest/APIReference/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudfront/service/2020-05-31/cloudfront-2020-05-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudfront.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudfront/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
