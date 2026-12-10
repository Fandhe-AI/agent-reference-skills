---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-write/service/2018-11-01/timestream-write-2018-11-01.json
---

# Amazon Timestream Write (`timestream-write`)

## Signature / Usage

- Amazon Timestream is a fast, scalable, fully managed time-series database service that makes it easy to store and analyze trillions of time-series data points per day.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-write/service/2018-11-01/timestream-write-2018-11-01.json#L2809-L2815 (the `aws.api#service` trait of `Timestream_20181101`, lines 2809-2815 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Timestream Write",
          "arnNamespace": "timestream",
          "cloudFormationName": "TimestreamWrite",
          "cloudTrailEventSource": "timestreamwrite.amazonaws.com",
          "endpointPrefix": "ingest.timestream"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `timestream-write` |
| sdkId | `Timestream Write` |
| API version | `2018-11-01` |
| CLI namespace | `aws timestream-write` |
| IAM prefix | `timestream` |
| Skill | Not yet covered (planned: `aws-databases-other`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-write/service/2018-11-01/timestream-write-2018-11-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_timestream.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/timestream-write/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
