---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/greengrassv2/service/2020-11-30/greengrassv2-2020-11-30.json
---

# AWS IoT Greengrass V2 (`greengrassv2`)

## Signature / Usage

- IoT Greengrass brings local compute, messaging, data management, sync, and ML inference capabilities to edge devices.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/greengrassv2/service/2020-11-30/greengrassv2-2020-11-30.json#L2771-L2777 (the `aws.api#service` trait of `GreengrassV2`, lines 2771-2777 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "GreengrassV2",
          "arnNamespace": "greengrass",
          "cloudFormationName": "GreengrassV2",
          "cloudTrailEventSource": "greengrass.amazonaws.com",
          "endpointPrefix": "greengrass"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `greengrassv2` |
| sdkId | `GreengrassV2` |
| API version | `2020-11-30` |
| CLI namespace | `aws greengrassv2` |
| IAM prefix | `greengrass` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/greengrassv2/service/2020-11-30/greengrassv2-2020-11-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_greengrassv2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/greengrassv2/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
