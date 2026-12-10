---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-influxdb/service/2023-01-27/timestream-influxdb-2023-01-27.json
---

# Timestream InfluxDB (`timestream-influxdb`)

## Signature / Usage

- Amazon Timestream for InfluxDB is a managed time-series database engine that makes it easy for application developers and DevOps teams to run InfluxDB databases on Amazon Web Services for near real-time time-series applications using open-source APIs.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-influxdb/service/2023-01-27/timestream-influxdb-2023-01-27.json#L58-L61 (the `aws.api#service` trait of `AmazonTimestreamInfluxDB`, lines 58-61 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Timestream InfluxDB",
          "arnNamespace": "timestream-influxdb"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `timestream-influxdb` |
| sdkId | `Timestream InfluxDB` |
| API version | `2023-01-27` |
| CLI namespace | `aws timestream-influxdb` |
| IAM prefix | `timestream-influxdb` |
| Skill | Not yet covered (planned: `aws-databases-other`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/timestream-influxdb/service/2023-01-27/timestream-influxdb-2023-01-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_timestream-influxdb.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/timestream-influxdb/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
