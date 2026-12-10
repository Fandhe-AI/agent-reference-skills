---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iotsecuretunneling/service/2018-10-05/iotsecuretunneling-2018-10-05.json
---

# AWS IoT Secure Tunneling (`iotsecuretunneling`)

## Signature / Usage

- IoT Secure Tunneling creates remote connections to devices deployed in the field.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iotsecuretunneling/service/2018-10-05/iotsecuretunneling-2018-10-05.json#L281-L287 (the `aws.api#service` trait of `IoTSecuredTunneling`, lines 281-287 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "IoTSecureTunneling",
          "arnNamespace": "iotsecuredtunneling",
          "cloudFormationName": "IoTSecureTunneling",
          "cloudTrailEventSource": "iotsecuretunneling.amazonaws.com",
          "endpointPrefix": "api.tunneling.iot"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `iotsecuretunneling` |
| sdkId | `IoTSecureTunneling` |
| API version | `2018-10-05` |
| CLI namespace | `aws iotsecuretunneling` |
| IAM prefix | `iot` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/iotsecuretunneling/service/2018-10-05/iotsecuretunneling-2018-10-05.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iot.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/iotsecuretunneling/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
