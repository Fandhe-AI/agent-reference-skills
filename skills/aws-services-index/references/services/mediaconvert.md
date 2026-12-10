---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mediaconvert/service/2017-08-29/mediaconvert-2017-08-29.json
---

# AWS Elemental MediaConvert (`mediaconvert`)

## Signature / Usage

- AWS Elemental MediaConvert

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mediaconvert/service/2017-08-29/mediaconvert-2017-08-29.json#L20648-L20654 (the `aws.api#service` trait of `MediaConvert`, lines 20648-20654 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "MediaConvert",
          "arnNamespace": "mediaconvert",
          "cloudFormationName": "MediaConvert",
          "cloudTrailEventSource": "mediaconvert.amazonaws.com",
          "endpointPrefix": "mediaconvert"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `mediaconvert` |
| sdkId | `MediaConvert` |
| API version | `2017-08-29` |
| CLI namespace | `aws mediaconvert` |
| IAM prefix | `mediaconvert` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/mediaconvert/service/2017-08-29/mediaconvert-2017-08-29.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_mediaconvert.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/mediaconvert/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
