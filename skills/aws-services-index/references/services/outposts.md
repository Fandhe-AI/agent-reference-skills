---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/outposts/service/2019-12-03/outposts-2019-12-03.json
---

# AWS Outposts (`outposts`)

## Signature / Usage

- Amazon Web Services Outposts is a fully managed service that extends Amazon Web Services infrastructure, APIs, and tools to customer premises.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/outposts/service/2019-12-03/outposts-2019-12-03.json#L5504-L5510 (the `aws.api#service` trait of `OutpostsOlafService`, lines 5504-5510 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Outposts",
          "arnNamespace": "outposts",
          "cloudFormationName": "Outposts",
          "cloudTrailEventSource": "outposts.amazonaws.com",
          "endpointPrefix": "outposts"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `outposts` |
| sdkId | `Outposts` |
| API version | `2019-12-03` |
| CLI namespace | `aws outposts` |
| IAM prefix | `outposts` |
| Skill | Out of scope |
| Guides | API Reference: https://docs.aws.amazon.com/outposts/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/outposts/latest/server-userguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/outposts/service/2019-12-03/outposts-2019-12-03.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_outposts.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/outposts/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
