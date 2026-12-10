---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/firehose/service/2015-08-04/firehose-2015-08-04.json
---

# Amazon Kinesis Firehose (`firehose`)

## Signature / Usage

- Amazon Data Firehose is a fully managed service that delivers real-time streaming data to destinations such as Amazon Simple Storage Service (Amazon S3), Amazon OpenSearch Service, Amazon Redshift, Splunk, and various other supported destinations.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/firehose/service/2015-08-04/firehose-2015-08-04.json#L3147-L3153 (the `aws.api#service` trait of `Firehose_20150804`, lines 3147-3153 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Firehose",
          "arnNamespace": "firehose",
          "cloudFormationName": "KinesisFirehose",
          "cloudTrailEventSource": "firehose.amazonaws.com",
          "endpointPrefix": "firehose"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `firehose` |
| sdkId | `Firehose` |
| API version | `2015-08-04` |
| CLI namespace | `aws firehose` |
| IAM prefix | `firehose` |
| Skill | Not yet covered (planned: `aws-analytics`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/firehose/service/2015-08-04/firehose-2015-08-04.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_firehose.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/firehose/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
