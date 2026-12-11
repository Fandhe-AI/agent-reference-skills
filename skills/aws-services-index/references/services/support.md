---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/support/service/2013-04-15/support-2013-04-15.json
---

# AWS Support (`support`)

## Signature / Usage

- The Amazon Web Services Support API Reference is intended for programmers who need detailed information about the Amazon Web Services Support operations and data types.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/support/service/2013-04-15/support-2013-04-15.json#L98-L104 (the `aws.api#service` trait of `AWSSupport_20130415`, lines 98-104 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Support",
          "arnNamespace": "support",
          "cloudFormationName": "Support",
          "cloudTrailEventSource": "support.amazonaws.com",
          "endpointPrefix": "support"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `support` |
| sdkId | `Support` |
| API version | `2013-04-15` |
| CLI namespace | `aws support` |
| IAM prefix | `support` |
| Skill | Not yet covered (planned: `aws-governance-ops`) |
| Guides | API Reference: https://docs.aws.amazon.com/awssupport/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/awssupport/latest/user/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/support/service/2013-04-15/support-2013-04-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_support.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/support/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
