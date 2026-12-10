---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/xray/service/2016-04-12/xray-2016-04-12.json
---

# AWS X-Ray (`xray`)

## Signature / Usage

- Amazon Web Services X-Ray provides APIs for managing debug traces and retrieving service maps and other data created by processing those traces.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/xray/service/2016-04-12/xray-2016-04-12.json#L152-L158 (the `aws.api#service` trait of `AWSXRay`, lines 152-158 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "XRay",
          "arnNamespace": "xray",
          "cloudFormationName": "XRay",
          "cloudTrailEventSource": "xray.amazonaws.com",
          "endpointPrefix": "xray"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `xray` |
| sdkId | `XRay` |
| API version | `2016-04-12` |
| CLI namespace | `aws xray` |
| IAM prefix | `xray` |
| Skill | Not yet covered (planned: `aws-observability`) |
| Guides | API Reference: https://docs.aws.amazon.com/xray/latest/api/<br>Developer Guide: https://docs.aws.amazon.com/xray/latest/devguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/xray/service/2016-04-12/xray-2016-04-12.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_xray.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/xray/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
