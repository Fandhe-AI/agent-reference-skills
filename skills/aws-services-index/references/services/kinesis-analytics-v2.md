---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kinesis-analytics-v2/service/2018-05-23/kinesis-analytics-v2-2018-05-23.json
---

# Amazon Kinesis Analytics (`kinesis-analytics-v2`)

## Signature / Usage

- Amazon Managed Service for Apache Flink is a fully managed service that you can use to process and analyze streaming data using Java, Python, SQL, or Scala.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kinesis-analytics-v2/service/2018-05-23/kinesis-analytics-v2-2018-05-23.json#L4723-L4730 (the `aws.api#service` trait of `KinesisAnalytics_20180523`, lines 4723-4730 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Kinesis Analytics V2",
          "arnNamespace": "kinesisanalytics",
          "cloudFormationName": "KinesisAnalyticsV2",
          "cloudTrailEventSource": "kinesisanalytics.amazonaws.com",
          "docId": "kinesisanalyticsv2-2018-05-23",
          "endpointPrefix": "kinesisanalytics"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `kinesis-analytics-v2` |
| sdkId | `Kinesis Analytics V2` |
| API version | `2018-05-23` |
| CLI namespace | `aws kinesisanalyticsv2` |
| IAM prefix | `kinesisanalytics` |
| Skill | Not yet covered (planned: `aws-analytics`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kinesis-analytics-v2/service/2018-05-23/kinesis-analytics-v2-2018-05-23.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalytics.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesisanalyticsv2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/kinesisanalyticsv2/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
