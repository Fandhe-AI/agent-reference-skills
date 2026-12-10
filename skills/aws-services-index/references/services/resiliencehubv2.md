---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehubv2/service/2026-02-17/resiliencehubv2-2026-02-17.json
---

# AWS Resilience Hub V2 (`resiliencehubv2`)

## Signature / Usage

- The next generation of AWS Resilience Hub is the single location in AWS where you assess and improve the resilience of your critical applications.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehubv2/service/2026-02-17/resiliencehubv2-2026-02-17.json#L8680-L8686 (the `aws.api#service` trait of `NGRHServiceCore`, lines 8680-8686 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "resiliencehubv2",
          "arnNamespace": "resiliencehub",
          "cloudFormationName": "Resiliencehub",
          "endpointPrefix": "resiliencehub",
          "cloudTrailEventSource": "resiliencehub.amazonaws.com"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `resiliencehubv2` |
| sdkId | `resiliencehubv2` |
| API version | `2026-02-17` |
| CLI namespace | `aws resiliencehubv2` |
| IAM prefix | `resiliencehub` |
| Skill | Not yet covered (planned: `aws-governance-ops`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehubv2/service/2026-02-17/resiliencehubv2-2026-02-17.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_resilience-hub.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/resiliencehubv2/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
