---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lookoutequipment/service/2020-12-15/lookoutequipment-2020-12-15.json
---

# Amazon Lookout for Equipment (`lookoutequipment`)

## Signature / Usage

- Amazon Lookout for Equipment is a machine learning service that uses advanced analytics to identify anomalies in machines from sensor data for use in predictive maintenance.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lookoutequipment/service/2020-12-15/lookoutequipment-2020-12-15.json#L185-L191 (the `aws.api#service` trait of `AWSLookoutEquipmentFrontendService`, lines 185-191 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "LookoutEquipment",
          "arnNamespace": "lookoutequipment",
          "cloudFormationName": "LookoutEquipment",
          "cloudTrailEventSource": "lookoutequipment.amazonaws.com",
          "endpointPrefix": "lookoutequipment"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `lookoutequipment` |
| sdkId | `LookoutEquipment` |
| API version | `2020-12-15` |
| CLI namespace | `aws lookoutequipment` |
| IAM prefix | `lookoutequipment` |
| Skill | Covered by `aws-ml-services` |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Removed upstream: `aws/api-models-aws` deleted the model of this service on 2026-12-23 (commit `5a881b5bf0022038e67ffbe69fe93e12b4338f82`, https://github.com/aws/api-models-aws/commit/5a881b5bf0022038e67ffbe69fe93e12b4338f82). This page is kept as generated from commit `5f67801665323ce243c208079783ed895324e99a` and is not regenerated from later commits.
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lookoutequipment/service/2020-12-15/lookoutequipment-2020-12-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lookoutequipment.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lookoutequipment/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
