---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudwatch-logs/service/2014-03-28/cloudwatch-logs-2014-03-28.json
---

# Amazon CloudWatch Logs (`cloudwatch-logs`)

## Signature / Usage

- You can use Amazon CloudWatch Logs to monitor, store, and access your log files from EC2 instances, CloudTrail, and other sources.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudwatch-logs/service/2014-03-28/cloudwatch-logs-2014-03-28.json#L10656-L10663 (the `aws.api#service` trait of `Logs_20140328`, lines 10656-10663 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "CloudWatch Logs",
          "arnNamespace": "logs",
          "cloudFormationName": "Logs",
          "cloudTrailEventSource": "logs.amazonaws.com",
          "docId": "logs-2014-03-28",
          "endpointPrefix": "logs"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `cloudwatch-logs` |
| sdkId | `CloudWatch Logs` |
| API version | `2014-03-28` |
| CLI namespace | `aws logs` |
| IAM prefix | `logs` |
| Skill | Covered by `aws-observability` |
| Guides | User Guide: https://docs.aws.amazon.com/AmazonCloudWatch/latest/logs/<br>API Reference: https://docs.aws.amazon.com/AmazonCloudWatchLogs/latest/APIReference/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudwatch-logs/service/2014-03-28/cloudwatch-logs-2014-03-28.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_logs.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/logs/index.html (AWS CLI v2 2.44.7, retrieved 2026-12-23).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-23); other guides for the service may exist.

## Related

- [README](README.md)
