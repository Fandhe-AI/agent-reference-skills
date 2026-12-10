---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kinesis-video-signaling/service/2019-12-04/kinesis-video-signaling-2019-12-04.json
---

# Amazon Kinesis Video Signaling Channels (`kinesis-video-signaling`)

## Signature / Usage

- Kinesis Video Streams Signaling Service is a intermediate service that establishes a communication channel for discovering peers, transmitting offers and answers in order to establish peer-to-peer connection in webRTC technology.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kinesis-video-signaling/service/2019-12-04/kinesis-video-signaling-2019-12-04.json#L44-L50 (the `aws.api#service` trait of `AWSAcuitySignalingService`, lines 44-50 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Kinesis Video Signaling",
          "arnNamespace": "kinesisvideo",
          "cloudFormationName": "KinesisVideoSignaling",
          "cloudTrailEventSource": "kinesisvideosignaling.amazonaws.com",
          "endpointPrefix": "kinesisvideo"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `kinesis-video-signaling` |
| sdkId | `Kinesis Video Signaling` |
| API version | `2019-12-04` |
| CLI namespace | `aws kinesis-video-signaling` |
| IAM prefix | `kinesisvideo` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/kinesis-video-signaling/service/2019-12-04/kinesis-video-signaling-2019-12-04.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kinesis-video-streams.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/kinesis-video-signaling/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
