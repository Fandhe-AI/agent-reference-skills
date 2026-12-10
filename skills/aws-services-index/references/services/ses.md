---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ses/service/2010-12-01/ses-2010-12-01.json
---

# Amazon Simple Email Service (`ses`)

## Signature / Usage

- This document contains reference information for the [Amazon Simple Email Service](https://aws.amazon.com/ses/) (Amazon SES) API, version 2010-12-01.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ses/service/2010-12-01/ses-2010-12-01.json#L6486-L6493 (the `aws.api#service` trait of `SimpleEmailService`, lines 6486-6493 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "SES",
          "arnNamespace": "ses",
          "cloudFormationName": "SES",
          "cloudTrailEventSource": "ses.amazonaws.com",
          "docId": "email-2010-12-01",
          "endpointPrefix": "email"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `ses` |
| sdkId | `SES` |
| API version | `2010-12-01` |
| CLI namespace | `aws ses` |
| IAM prefix | `ses` |
| Skill | Not yet covered (planned: `aws-app-integration`) |
| Guides | API Reference: https://docs.aws.amazon.com/ses/latest/APIReference/<br>Developer Guide: https://docs.aws.amazon.com/ses/latest/dg/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ses/service/2010-12-01/ses-2010-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ses.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ses/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
