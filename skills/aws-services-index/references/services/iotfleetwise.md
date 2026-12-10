---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iotfleetwise/service/2021-06-17/iotfleetwise-2021-06-17.json
---

# AWS IoT FleetWise (`iotfleetwise`)

## Signature / Usage

- Amazon Web Services IoT FleetWise is a fully managed service that you can use to collect, model, and transfer vehicle data to the Amazon Web Services cloud at scale.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iotfleetwise/service/2021-06-17/iotfleetwise-2021-06-17.json#L4475-L4478 (the `aws.api#service` trait of `IoTAutobahnControlPlane`, lines 4475-4478 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "IoTFleetWise",
          "arnNamespace": "iotfleetwise"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `iotfleetwise` |
| sdkId | `IoTFleetWise` |
| API version | `2021-06-17` |
| CLI namespace | `aws iotfleetwise` |
| IAM prefix | `iotfleetwise` |
| Skill | Out of scope |
| Guides | API Reference: https://docs.aws.amazon.com/iot-fleetwise/latest/APIReference/<br>Developer Guide: https://docs.aws.amazon.com/iot-fleetwise/latest/developerguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iotfleetwise/service/2021-06-17/iotfleetwise-2021-06-17.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iotfleetwise.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/iotfleetwise/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
