---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/repostspace/service/2022-05-13/repostspace-2022-05-13.json
---

# AWS re:Post Private (`repostspace`)

## Signature / Usage

- AWS re:Post Private is a private version of AWS re:Post for enterprises with Enterprise Support or Enterprise On-Ramp Support plans.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/repostspace/service/2022-05-13/repostspace-2022-05-13.json#L2155-L2159 (the `aws.api#service` trait of `RepostSpace`, lines 2155-2159 of the model file, verbatim):

```json
        "aws.api#service": {
          "arnNamespace": "repostspace",
          "sdkId": "repostspace",
          "cloudTrailEventSource": "repostspace.amazonaws.com"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `repostspace` |
| sdkId | `repostspace` |
| API version | `2022-05-13` |
| CLI namespace | `aws repostspace` |
| IAM prefix | `repostspace` |
| Skill | Out of scope |
| Guides | API Reference: https://docs.aws.amazon.com/repostprivate/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/repostprivate/latest/userguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/repostspace/service/2022-05-13/repostspace-2022-05-13.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_repostspace.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/repostspace/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
