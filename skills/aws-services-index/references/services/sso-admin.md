---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sso-admin/service/2020-07-20/sso-admin-2020-07-20.json
---

# AWS Single Sign-On Admin (`sso-admin`)

## Signature / Usage

- IAM Identity Center is the Amazon Web Services solution for connecting your workforce users to Amazon Web Services managed applications and other Amazon Web Services resources.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sso-admin/service/2020-07-20/sso-admin-2020-07-20.json#L7766-L7772 (the `aws.api#service` trait of `SWBExternalService`, lines 7766-7772 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "SSO Admin",
          "arnNamespace": "sso",
          "cloudFormationName": "SSO",
          "cloudTrailEventSource": "sso.amazonaws.com",
          "endpointPrefix": "sso"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `sso-admin` |
| sdkId | `SSO Admin` |
| API version | `2020-07-20` |
| CLI namespace | `aws sso-admin` |
| IAM prefix | `sso` |
| Skill | Covered by `aws-iam` |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sso-admin/service/2020-07-20/sso-admin-2020-07-20.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_iam-identity-center.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sso-admin/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
