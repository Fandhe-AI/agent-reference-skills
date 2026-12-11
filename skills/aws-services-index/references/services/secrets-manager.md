---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/secrets-manager/service/2017-10-17/secrets-manager-2017-10-17.json
---

# AWS Secrets Manager (`secrets-manager`)

## Signature / Usage

- Amazon Web Services Secrets Manager provides a service to enable you to store, manage, and retrieve, secrets.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/secrets-manager/service/2017-10-17/secrets-manager-2017-10-17.json#L4298-L4305 (the `aws.api#service` trait of `secretsmanager`, lines 4298-4305 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Secrets Manager",
          "arnNamespace": "secretsmanager",
          "cloudFormationName": "SecretsManager",
          "cloudTrailEventSource": "secretsmanager.amazonaws.com",
          "docId": "secretsmanager-2017-10-17",
          "endpointPrefix": "secretsmanager"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `secrets-manager` |
| sdkId | `Secrets Manager` |
| API version | `2017-10-17` |
| CLI namespace | `aws secretsmanager` |
| IAM prefix | `secretsmanager` |
| Skill | Not yet covered (planned: `aws-security`) |
| Guides | API Reference: https://docs.aws.amazon.com/secretsmanager/latest/apireference/<br>User Guide: https://docs.aws.amazon.com/secretsmanager/latest/userguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/secrets-manager/service/2017-10-17/secrets-manager-2017-10-17.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_secretsmanager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/secretsmanager/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
