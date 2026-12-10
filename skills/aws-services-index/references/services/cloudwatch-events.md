---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatch-events/service/2015-10-07/cloudwatch-events-2015-10-07.json
---

# Amazon CloudWatch Events (`cloudwatch-events`)

## Signature / Usage

- Amazon EventBridge helps you to respond to state changes in your Amazon Web Services resources.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatch-events/service/2015-10-07/cloudwatch-events-2015-10-07.json#L191-L198 (the `aws.api#service` trait of `AWSEvents`, lines 191-198 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "CloudWatch Events",
          "arnNamespace": "events",
          "cloudFormationName": "Events",
          "cloudTrailEventSource": "events.amazonaws.com",
          "docId": "events-2015-10-07",
          "endpointPrefix": "events"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `cloudwatch-events` |
| sdkId | `CloudWatch Events` |
| API version | `2015-10-07` |
| CLI namespace | not listed for this model in the AWS CLI v2 command reference (2.42.7); `aws events` is the namespace of model `eventbridge` (sdkId `EventBridge`), which has the same endpoint prefix `events` and API version `2015-10-07` |
| IAM prefix | `events` |
| Skill | Not yet covered (planned: `aws-app-integration`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudwatch-events/service/2015-10-07/cloudwatch-events-2015-10-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_eventbridge.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/events/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
