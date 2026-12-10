---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/gameliftstreams/service/2018-05-10/gameliftstreams-2018-05-10.json
---

# Amazon GameLift Streams (`gameliftstreams`)

## Signature / Usage

- Amazon GameLift Streams provides a global cloud solution for content streaming experiences.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/gameliftstreams/service/2018-05-10/gameliftstreams-2018-05-10.json#L1907-L1912 (the `aws.api#service` trait of `GameLiftStreams`, lines 1907-1912 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "GameLiftStreams",
          "cloudFormationName": "GameLiftStreams",
          "arnNamespace": "gameliftstreams",
          "cloudTrailEventSource": "gameliftstreams.amazonaws.com"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `gameliftstreams` |
| sdkId | `GameLiftStreams` |
| API version | `2018-05-10` |
| CLI namespace | `aws gameliftstreams` |
| IAM prefix | `gameliftstreams` |
| Skill | Out of scope |
| Guides | API Reference: https://docs.aws.amazon.com/gameliftstreams/latest/apireference/<br>Developer Guide: https://docs.aws.amazon.com/gameliftstreams/latest/developerguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/gameliftstreams/service/2018-05-10/gameliftstreams-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_gameliftstreams.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/gameliftstreams/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
