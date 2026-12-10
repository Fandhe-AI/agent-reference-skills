---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudtrail/service/2013-11-01/cloudtrail-2013-11-01.json
---

# AWS CloudTrail (`cloudtrail`)

## Signature / Usage

- This is the CloudTrail API Reference.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudtrail/service/2013-11-01/cloudtrail-2013-11-01.json#L897-L903 (the `aws.api#service` trait of `CloudTrail_20131101`, lines 897-903 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "CloudTrail",
          "arnNamespace": "cloudtrail",
          "cloudFormationName": "CloudTrail",
          "cloudTrailEventSource": "cloudtrail.amazonaws.com",
          "endpointPrefix": "cloudtrail"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `cloudtrail` |
| sdkId | `CloudTrail` |
| API version | `2013-11-01` |
| CLI namespace | `aws cloudtrail` |
| IAM prefix | `cloudtrail` |
| Skill | Not yet covered (planned: `aws-observability`) |
| Guides | API Reference: https://docs.aws.amazon.com/awscloudtrail/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/awscloudtrail/latest/userguide/<br>API Reference: https://docs.aws.amazon.com/awscloudtraildata/latest/APIReference/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudtrail/service/2013-11-01/cloudtrail-2013-11-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudtrail.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudtrail/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
