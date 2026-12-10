---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dataexchange/service/2017-07-25/dataexchange-2017-07-25.json
---

# AWS Data Exchange (`dataexchange`)

## Signature / Usage

- AWS Data Exchange is a service that makes it easy for AWS customers to exchange data in the cloud.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dataexchange/service/2017-07-25/dataexchange-2017-07-25.json#L1531-L1536 (the `aws.api#service` trait of `DataExchange`, lines 1531-1536 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "DataExchange",
          "arnNamespace": "dataexchange",
          "cloudTrailEventSource": "dataexchange.amazonaws.com",
          "endpointPrefix": "dataexchange"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `dataexchange` |
| sdkId | `DataExchange` |
| API version | `2017-07-25` |
| CLI namespace | `aws dataexchange` |
| IAM prefix | `dataexchange` |
| Skill | Not yet covered (planned: `aws-analytics`) |
| Guides | API Reference: https://docs.aws.amazon.com/data-exchange/latest/apireference/<br>User Guide: https://docs.aws.amazon.com/data-exchange/latest/userguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/dataexchange/service/2017-07-25/dataexchange-2017-07-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_dataexchange.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/dataexchange/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
