---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/account-access-runtime/service/2018-05-10/account-access-runtime-2018-05-10.json
---

# Account Access Runtime (`account-access-runtime`)

## Signature / Usage

- Use the Account Access Runtime API to list the roles that you can access and retrieve temporary Amazon Web Services credentials for those roles.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/account-access-runtime/service/2018-05-10/account-access-runtime-2018-05-10.json#L16-L20 (the `aws.api#service` trait of `AWSAccountAccessRuntime`, lines 16-20 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Account Access Runtime",
          "arnNamespace": "account-access",
          "endpointPrefix": "account-access-runtime"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `account-access-runtime` |
| sdkId | `Account Access Runtime` |
| API version | `2018-05-10` |
| CLI namespace | `aws account-access-runtime` |
| IAM prefix | `account-access` |
| Skill | Covered by `aws-iam` |
| Guides | API Reference: https://docs.aws.amazon.com/account-access-runtime/latest/APIReference/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/account-access-runtime/service/2018-05-10/account-access-runtime-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_account-access-manager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/account-access-runtime/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
