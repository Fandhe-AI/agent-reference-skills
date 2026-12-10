---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatch/service/2010-08-01/cloudwatch-2010-08-01.json
---

# Amazon CloudWatch (`cloudwatch`)

## Signature / Usage

- Amazon CloudWatch enables you to publish, monitor, and manage various metrics, as well as configure alarm actions based on data from metrics.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatch/service/2010-08-01/cloudwatch-2010-08-01.json#L4081-L4088 (the `aws.api#service` trait of `GraniteServiceVersion20100801`, lines 4081-4088 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "CloudWatch",
          "arnNamespace": "monitoring",
          "cloudFormationName": "CloudWatch",
          "cloudTrailEventSource": "monitoring.amazonaws.com",
          "docId": "monitoring-2010-08-01",
          "endpointPrefix": "monitoring"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `cloudwatch` |
| sdkId | `CloudWatch` |
| API version | `2010-08-01` |
| CLI namespace | `aws cloudwatch` |
| IAM prefix | `cloudwatch` |
| Skill | Not yet covered (planned: `aws-observability`) |
| Guides | API Reference: https://docs.aws.amazon.com/AmazonCloudWatch/latest/APIReference/<br>Command Line Reference: https://docs.aws.amazon.com/AmazonCloudWatch/latest/cli/<br>User Guide: https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatch/service/2010-08-01/cloudwatch-2010-08-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudwatch.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudwatch/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
