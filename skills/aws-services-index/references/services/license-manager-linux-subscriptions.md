---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/license-manager-linux-subscriptions/service/2018-05-10/license-manager-linux-subscriptions-2018-05-10.json
---

# AWS License Manager Linux Subscriptions (`license-manager-linux-subscriptions`)

## Signature / Usage

- With License Manager, you can discover and track your commercial Linux subscriptions on running Amazon EC2 instances.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/license-manager-linux-subscriptions/service/2018-05-10/license-manager-linux-subscriptions-2018-05-10.json#L410-L414 (the `aws.api#service` trait of `LicenseManagerLinuxSubscriptions`, lines 410-414 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "License Manager Linux Subscriptions",
          "arnNamespace": "license-manager-linux-subscriptions",
          "cloudTrailEventSource": "license-manager-linux-subscriptions.amazonaws.com"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `license-manager-linux-subscriptions` |
| sdkId | `License Manager Linux Subscriptions` |
| API version | `2018-05-10` |
| CLI namespace | `aws license-manager-linux-subscriptions` |
| IAM prefix | `license-manager-linux-subscriptions` |
| Skill | Not yet covered (planned: `aws-governance-ops`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/license-manager-linux-subscriptions/service/2018-05-10/license-manager-linux-subscriptions-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_license-manager-linux-subscriptions.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/license-manager-linux-subscriptions/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
