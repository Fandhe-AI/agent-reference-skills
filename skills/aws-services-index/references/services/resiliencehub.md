---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehub/service/2020-04-30/resiliencehub-2020-04-30.json
---

# AWS Resilience Hub (`resiliencehub`)

## Signature / Usage

- Resilience Hub helps you proactively prepare and protect your Amazon Web Services applications from disruptions.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehub/service/2020-04-30/resiliencehub-2020-04-30.json#L1445-L1450 (the `aws.api#service` trait of `AwsResilienceHub`, lines 1445-1450 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "resiliencehub",
          "arnNamespace": "resiliencehub",
          "cloudFormationName": "Resiliencehub",
          "endpointPrefix": "resiliencehub"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `resiliencehub` |
| sdkId | `resiliencehub` |
| API version | `2020-04-30` |
| CLI namespace | `aws resiliencehub` |
| IAM prefix | `resiliencehub` |
| Skill | Not yet covered (planned: `aws-governance-ops`) |
| Guides | API Reference: https://docs.aws.amazon.com/resilience-hub/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/resilience-hub/latest/userguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/resiliencehub/service/2020-04-30/resiliencehub-2020-04-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_resilience-hub.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/resiliencehub/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
