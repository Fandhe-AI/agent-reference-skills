---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/global-accelerator/service/2018-08-08/global-accelerator-2018-08-08.json
---

# AWS Global Accelerator (`global-accelerator`)

## Signature / Usage

- This is the Global Accelerator API Reference.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/global-accelerator/service/2018-08-08/global-accelerator-2018-08-08.json#L3243-L3250 (the `aws.api#service` trait of `GlobalAccelerator_V20180706`, lines 3243-3250 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Global Accelerator",
          "arnNamespace": "globalaccelerator",
          "cloudFormationName": "GlobalAccelerator",
          "cloudTrailEventSource": "globalaccelerator.amazonaws.com",
          "docId": "globalaccelerator-2018-08-08",
          "endpointPrefix": "globalaccelerator"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `global-accelerator` |
| sdkId | `Global Accelerator` |
| API version | `2018-08-08` |
| CLI namespace | `aws globalaccelerator` |
| IAM prefix | `globalaccelerator` |
| Skill | Not yet covered (planned: `aws-networking`) |
| Guides | API Reference: https://docs.aws.amazon.com/global-accelerator/latest/api/<br>Developer Guide: https://docs.aws.amazon.com/global-accelerator/latest/dg/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/global-accelerator/service/2018-08-08/global-accelerator-2018-08-08.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_globalaccelerator.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/globalaccelerator/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
