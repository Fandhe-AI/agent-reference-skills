---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/device-farm/service/2015-06-23/device-farm-2015-06-23.json
---

# AWS Device Farm (`device-farm`)

## Signature / Usage

- Welcome to the AWS Device Farm API documentation, which contains APIs for:

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/device-farm/service/2015-06-23/device-farm-2015-06-23.json#L2389-L2396 (the `aws.api#service` trait of `DeviceFarm_20150623`, lines 2389-2396 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Device Farm",
          "arnNamespace": "devicefarm",
          "cloudFormationName": "DeviceFarm",
          "cloudTrailEventSource": "devicefarm.amazonaws.com",
          "docId": "devicefarm-2015-06-23",
          "endpointPrefix": "devicefarm"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `device-farm` |
| sdkId | `Device Farm` |
| API version | `2015-06-23` |
| CLI namespace | `aws devicefarm` |
| IAM prefix | `devicefarm` |
| Skill | Not yet covered (planned: `aws-devtools-cicd`) |
| Guides | Developer Guide: https://docs.aws.amazon.com/devicefarm/latest/developerguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/device-farm/service/2015-06-23/device-farm-2015-06-23.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_devicefarm.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/devicefarm/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
