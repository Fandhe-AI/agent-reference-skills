---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appstream/service/2016-12-01/appstream-2016-12-01.json
---

# Amazon AppStream (`appstream`)

## Signature / Usage

- This is the Amazon WorkSpaces Applications API Reference.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appstream/service/2016-12-01/appstream-2016-12-01.json#L8943-L8949 (the `aws.api#service` trait of `PhotonAdminProxyService`, lines 8943-8949 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "AppStream",
          "arnNamespace": "appstream",
          "cloudFormationName": "AppStream",
          "cloudTrailEventSource": "appstream.amazonaws.com",
          "endpointPrefix": "appstream2"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `appstream` |
| sdkId | `AppStream` |
| API version | `2016-12-01` |
| CLI namespace | `aws appstream` |
| IAM prefix | `appstream` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appstream/service/2016-12-01/appstream-2016-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appstream.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/appstream/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
