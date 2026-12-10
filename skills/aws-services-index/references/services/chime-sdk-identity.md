---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/chime-sdk-identity/service/2021-04-20/chime-sdk-identity-2021-04-20.json
---

# Amazon Chime SDK Identity (`chime-sdk-identity`)

## Signature / Usage

- The Amazon Chime SDK Identity APIs in this section allow software developers to create and manage unique instances of their messaging applications.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/chime-sdk-identity/service/2021-04-20/chime-sdk-identity-2021-04-20.json#L608-L614 (the `aws.api#service` trait of `ChimeIdentityService`, lines 608-614 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Chime SDK Identity",
          "arnNamespace": "chime",
          "cloudFormationName": "ChimeSDKIdentity",
          "cloudTrailEventSource": "chimesdkidentity.amazonaws.com",
          "endpointPrefix": "identity-chime"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `chime-sdk-identity` |
| sdkId | `Chime SDK Identity` |
| API version | `2021-04-20` |
| CLI namespace | `aws chime-sdk-identity` |
| IAM prefix | `chime` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/chime-sdk-identity/service/2021-04-20/chime-sdk-identity-2021-04-20.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_chime.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/chime-sdk-identity/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
