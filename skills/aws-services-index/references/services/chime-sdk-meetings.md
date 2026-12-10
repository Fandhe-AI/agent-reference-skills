---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/chime-sdk-meetings/service/2021-07-15/chime-sdk-meetings-2021-07-15.json
---

# Amazon Chime SDK Meetings (`chime-sdk-meetings`)

## Signature / Usage

- The Amazon Chime SDK meetings APIs in this section allow software developers to create Amazon Chime SDK meetings, set the Amazon Web Services Regions for meetings, create and manage users, and send and receive meeting notifications.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/chime-sdk-meetings/service/2021-07-15/chime-sdk-meetings-2021-07-15.json#L434-L440 (the `aws.api#service` trait of `ChimeMeetingsSDKService`, lines 434-440 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Chime SDK Meetings",
          "arnNamespace": "chime",
          "cloudFormationName": "ChimeSDKMeetings",
          "cloudTrailEventSource": "chimesdkmeetings.amazonaws.com",
          "endpointPrefix": "meetings-chime"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `chime-sdk-meetings` |
| sdkId | `Chime SDK Meetings` |
| API version | `2021-07-15` |
| CLI namespace | `aws chime-sdk-meetings` |
| IAM prefix | `chime` |
| Skill | Out of scope |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/chime-sdk-meetings/service/2021-07-15/chime-sdk-meetings-2021-07-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_chime.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/chime-sdk-meetings/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
