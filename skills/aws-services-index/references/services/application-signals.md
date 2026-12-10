---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-signals/service/2024-04-15/application-signals-2024-04-15.json
---

# Amazon CloudWatch Application Signals (`application-signals`)

## Signature / Usage

- Use CloudWatch Application Signals for comprehensive observability of your cloud-based applications.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-signals/service/2024-04-15/application-signals-2024-04-15.json#L125-L129 (the `aws.api#service` trait of `ApplicationSignals`, lines 125-129 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Application Signals",
          "arnNamespace": "application-signals",
          "endpointPrefix": "application-signals"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `application-signals` |
| sdkId | `Application Signals` |
| API version | `2024-04-15` |
| CLI namespace | `aws application-signals` |
| IAM prefix | `application-signals` |
| Skill | Not yet covered (planned: `aws-observability`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-signals/service/2024-04-15/application-signals-2024-04-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-signals.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/application-signals/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
