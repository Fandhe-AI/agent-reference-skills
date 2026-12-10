---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transcribe-streaming/service/2017-10-26/transcribe-streaming-2017-10-26.json
---

# Amazon Transcribe Streaming Service (`transcribe-streaming`)

## Signature / Usage

- Amazon Transcribe streaming offers four main types of real-time transcription: Standard, Medical, Call Analytics, and Health Scribe.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transcribe-streaming/service/2017-10-26/transcribe-streaming-2017-10-26.json#L4023-L4029 (the `aws.api#service` trait of `Transcribe`, lines 4023-4029 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Transcribe Streaming",
          "arnNamespace": "transcribe",
          "cloudFormationName": "TranscribeStreaming",
          "cloudTrailEventSource": "transcribestreaming.amazonaws.com",
          "endpointPrefix": "transcribestreaming"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `transcribe-streaming` |
| sdkId | `Transcribe Streaming` |
| API version | `2017-10-26` |
| CLI namespace | not listed for this model in the AWS CLI v2 command reference (2.42.7) |
| IAM prefix | `transcribe` |
| Skill | Not yet covered (planned: `aws-ml-services`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/transcribe-streaming/service/2017-10-26/transcribe-streaming-2017-10-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_transcribe.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
