---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/chime-sdk-media-pipelines/service/2021-07-15/chime-sdk-media-pipelines-2021-07-15.json
---

# Amazon Chime SDK Media Pipelines (`chime-sdk-media-pipelines`)

## Signature / Usage

- The Amazon Chime SDK media pipeline APIs in this section allow software developers to create Amazon Chime SDK media pipelines that capture, concatenate, or stream your Amazon Chime SDK meetings.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/chime-sdk-media-pipelines/service/2021-07-15/chime-sdk-media-pipelines-2021-07-15.json#L859-L865 (the `aws.api#service` trait of `ChimeSDKMediaPipelinesService`, lines 859-865 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Chime SDK Media Pipelines",
          "arnNamespace": "chime",
          "cloudFormationName": "ChimeSDKMediaPipelines",
          "cloudTrailEventSource": "chimesdkmediapipelines.amazonaws.com",
          "endpointPrefix": "media-pipelines-chime"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `chime-sdk-media-pipelines` |
| sdkId | `Chime SDK Media Pipelines` |
| API version | `2021-07-15` |
| CLI namespace | `aws chime-sdk-media-pipelines` |
| IAM prefix | `chime` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/chime-sdk-media-pipelines/service/2021-07-15/chime-sdk-media-pipelines-2021-07-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_chime.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/chime-sdk-media-pipelines/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
