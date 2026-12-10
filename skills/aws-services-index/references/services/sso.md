---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sso/service/2019-06-10/sso-2019-06-10.json
---

# AWS Single Sign-On (`sso`)

## Signature / Usage

- AWS IAM Identity Center (successor to AWS Single Sign-On) Portal is a web service that makes it easy for you to assign user access to IAM Identity Center resources such as the AWS access portal.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sso/service/2019-06-10/sso-2019-06-10.json#L526-L532 (the `aws.api#service` trait of `SWBPortalService`, lines 526-532 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "SSO",
          "arnNamespace": "awsssoportal",
          "cloudFormationName": "SSO",
          "cloudTrailEventSource": "sso.amazonaws.com",
          "endpointPrefix": "portal.sso"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `sso` |
| sdkId | `SSO` |
| API version | `2019-06-10` |
| CLI namespace | `aws sso` |
| IAM prefix | not listed in the Service Authorization Reference |
| Skill | Covered by `aws-iam` |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sso/service/2019-06-10/sso-2019-06-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sso/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
