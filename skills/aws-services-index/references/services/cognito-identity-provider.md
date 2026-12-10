---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cognito-identity-provider/service/2016-04-18/cognito-identity-provider-2016-04-18.json
---

# Amazon Cognito Identity Provider (`cognito-identity-provider`)

## Signature / Usage

- With the Amazon Cognito user pools API, you can configure user pools and authenticate users.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cognito-identity-provider/service/2016-04-18/cognito-identity-provider-2016-04-18.json#L507-L514 (the `aws.api#service` trait of `AWSCognitoIdentityProviderService`, lines 507-514 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Cognito Identity Provider",
          "arnNamespace": "cognito-idp",
          "cloudFormationName": "Cognito",
          "cloudTrailEventSource": "cognito-idp.amazonaws.com",
          "docId": "cognito-idp-2016-04-18",
          "endpointPrefix": "cognito-idp"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `cognito-identity-provider` |
| sdkId | `Cognito Identity Provider` |
| API version | `2016-04-18` |
| CLI namespace | `aws cognito-idp` |
| IAM prefix | `cognito-idp` |
| Skill | Not yet covered (planned: `aws-cognito`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cognito-identity-provider/service/2016-04-18/cognito-identity-provider-2016-04-18.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cognito-idp.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cognito-idp/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
