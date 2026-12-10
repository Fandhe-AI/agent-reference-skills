---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ivs-realtime/service/2020-07-14/ivs-realtime-2020-07-14.json
---

# Amazon Interactive Video Service RealTime (`ivs-realtime`)

## Signature / Usage

- The Amazon Interactive Video Service (IVS) real-time API is REST compatible, using a standard HTTP API and an AWS EventBridge event stream for responses.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ivs-realtime/service/2020-07-14/ivs-realtime-2020-07-14.json#L202-L208 (the `aws.api#service` trait of `AmazonInteractiveVideoServiceRealTime`, lines 202-208 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "IVS RealTime",
          "arnNamespace": "ivs",
          "cloudFormationName": "IVS",
          "cloudTrailEventSource": "ivs.amazonaws.com",
          "endpointPrefix": "ivsrealtime"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `ivs-realtime` |
| sdkId | `IVS RealTime` |
| API version | `2020-07-14` |
| CLI namespace | `aws ivs-realtime` |
| IAM prefix | `ivs` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ivs-realtime/service/2020-07-14/ivs-realtime-2020-07-14.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_interactive-video-service.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ivs-realtime/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
