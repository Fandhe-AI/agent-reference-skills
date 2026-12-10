---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/endusermessaging/service/2026-09-21/endusermessaging-2026-09-21.json
---

# AWS End User Messaging (`endusermessaging`)

## Signature / Usage

- AWS End User Messaging provides a set of APIs to manage brand profiles, synchronize brand profile data with SMS and Rich Communication Services (RCS) registrations, and send and validate one-time passcodes across the SMS, voice, and WhatsApp channels.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/endusermessaging/service/2026-09-21/endusermessaging-2026-09-21.json#L1594-L1599 (the `aws.api#service` trait of `EndUserMessaging`, lines 1594-1599 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "EndUserMessaging",
          "arnNamespace": "end-user-messaging",
          "cloudTrailEventSource": "end-user-messaging.amazonaws.com",
          "endpointPrefix": "end-user-messaging"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `endusermessaging` |
| sdkId | `EndUserMessaging` |
| API version | `2026-09-21` |
| CLI namespace | `aws endusermessaging` |
| IAM prefix | `end-user-messaging` |
| Skill | Out of scope |
| Guides | API Reference: https://docs.aws.amazon.com/end-user-messaging/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/end-user-messaging/latest/userguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/endusermessaging/service/2026-09-21/endusermessaging-2026-09-21.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_endusermessaging.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/endusermessaging/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
