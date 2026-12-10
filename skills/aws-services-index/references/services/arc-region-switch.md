---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/arc-region-switch/service/2022-07-26/arc-region-switch-2022-07-26.json
---

# ARC - Region switch (`arc-region-switch`)

## Signature / Usage

- Amazon Application Recovery Controller (ARC) Region switch helps you to quickly and reliably shift traffic away from an impaired Amazon Web Services Region to a healthy Region.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/arc-region-switch/service/2022-07-26/arc-region-switch-2022-07-26.json#L399-L404 (the `aws.api#service` trait of `ArcRegionSwitch`, lines 399-404 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "ARC Region switch",
          "endpointPrefix": "arc-region-switch",
          "arnNamespace": "arc-region-switch",
          "cloudFormationName": "ARCRegionSwitch"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `arc-region-switch` |
| sdkId | `ARC Region switch` |
| API version | `2022-07-26` |
| CLI namespace | `aws arc-region-switch` |
| IAM prefix | `arc-region-switch` |
| Skill | Not yet covered (planned: `aws-networking`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/arc-region-switch/service/2022-07-26/arc-region-switch-2022-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_arc-region-switch.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/arc-region-switch/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
