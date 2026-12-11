---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53profiles/service/2018-05-10/route53profiles-2018-05-10.json
---

# Route 53 Profiles (`route53profiles`)

## Signature / Usage

- With Amazon Route 53 Profiles you can share Route 53 configurations with VPCs and Amazon Web Services accounts

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53profiles/service/2018-05-10/route53profiles-2018-05-10.json#L1598-L1602 (the `aws.api#service` trait of `Route53Profiles`, lines 1598-1602 of the model file, verbatim):

```json
        "aws.api#service": {
          "cloudTrailEventSource": "route53profiles.amazonaws.com",
          "sdkId": "Route53Profiles",
          "arnNamespace": "route53profiles"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `route53profiles` |
| sdkId | `Route53Profiles` |
| API version | `2018-05-10` |
| CLI namespace | `aws route53profiles` |
| IAM prefix | `route53profiles` |
| Skill | Not yet covered (planned: `aws-networking`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53profiles/service/2018-05-10/route53profiles-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53profiles.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53profiles/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
