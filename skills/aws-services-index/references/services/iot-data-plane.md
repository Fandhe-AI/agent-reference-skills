---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iot-data-plane/service/2015-05-28/iot-data-plane-2015-05-28.json
---

# AWS IoT Data Plane (`iot-data-plane`)

## Signature / Usage

- IoT data enables secure, bi-directional communication between Internet-connected things (such as sensors, actuators, embedded devices, or smart appliances) and the Amazon Web Services cloud.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iot-data-plane/service/2015-05-28/iot-data-plane-2015-05-28.json#L696-L703 (the `aws.api#service` trait of `IotMoonrakerService`, lines 696-703 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "IoT Data Plane",
          "arnNamespace": "iotdata",
          "cloudFormationName": "IoTDataPlane",
          "cloudTrailEventSource": "iotdataplane.amazonaws.com",
          "docId": "iot-data-2015-05-28",
          "endpointPrefix": "data-ats.iot"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `iot-data-plane` |
| sdkId | `IoT Data Plane` |
| API version | `2015-05-28` |
| CLI namespace | `aws iot-data` |
| IAM prefix | not listed in the Service Authorization Reference |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iot-data-plane/service/2015-05-28/iot-data-plane-2015-05-28.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/iot-data/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
