---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securityagent/service/2025-09-06/securityagent-2025-09-06.json
---

# AWS Security Agent (`securityagent`)

## Signature / Usage

- AWS Security Agent is a frontier agent that proactively secures your applications throughout the development lifecycle.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securityagent/service/2025-09-06/securityagent-2025-09-06.json#L13022-L13026 (the `aws.api#service` trait of `SecurityAgent`, lines 13022-13026 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "SecurityAgent",
          "arnNamespace": "securityagent",
          "cloudTrailEventSource": "securityagent.amazonaws.com"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `securityagent` |
| sdkId | `SecurityAgent` |
| API version | `2025-09-06` |
| CLI namespace | `aws securityagent` |
| IAM prefix | `securityagent` |
| Skill | Not yet covered (planned: `aws-security`) |
| Guides | API Reference: https://docs.aws.amazon.com/securityagent/latest/APIReference/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/securityagent/service/2025-09-06/securityagent-2025-09-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_securityagent.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/securityagent/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
