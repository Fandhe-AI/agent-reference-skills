---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mailmanager/service/2023-10-17/mailmanager-2023-10-17.json
---

# MailManager (`mailmanager`)

## Signature / Usage

- The Amazon SES Mail Manager API contains operations and data types that comprise the Mail Manager feature of [Amazon Simple Email Service (SES)](http://aws.amazon.com/ses).

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mailmanager/service/2023-10-17/mailmanager-2023-10-17.json#L6030-L6035 (the `aws.api#service` trait of `MailManagerSvc`, lines 6030-6035 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "MailManager",
          "cloudFormationName": "SES",
          "endpointPrefix": "mail-manager",
          "arnNamespace": "ses"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `mailmanager` |
| sdkId | `MailManager` |
| API version | `2023-10-17` |
| CLI namespace | `aws mailmanager` |
| IAM prefix | `ses` |
| Skill | Not yet covered (planned: `aws-app-integration`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mailmanager/service/2023-10-17/mailmanager-2023-10-17.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mailmanager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/mailmanager/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
