---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/chime/service/2018-05-01/chime-2018-05-01.json
---

# Amazon Chime (`chime`)

## Signature / Usage

- Using the latest versions requires migrating to dedicated namespaces.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/chime/service/2018-05-01/chime-2018-05-01.json#L6039-L6045 (the `aws.api#service` trait of `UCBuzzConsoleService`, lines 6039-6045 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Chime",
          "arnNamespace": "chime",
          "cloudFormationName": "Chime",
          "cloudTrailEventSource": "chime.amazonaws.com",
          "endpointPrefix": "chime"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `chime` |
| sdkId | `Chime` |
| API version | `2018-05-01` |
| CLI namespace | `aws chime` |
| IAM prefix | `chime` |
| Skill | Out of scope |
| Guides | API Reference: https://docs.aws.amazon.com/chime/latest/APIReference/<br>Administration Guide: https://docs.aws.amazon.com/chime/latest/ag/<br>User Guide: https://docs.aws.amazon.com/chime/latest/ug/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/chime/service/2018-05-01/chime-2018-05-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_chime.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/chime/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
