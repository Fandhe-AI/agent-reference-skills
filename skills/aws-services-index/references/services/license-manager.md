---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/license-manager/service/2018-08-01/license-manager-2018-08-01.json
---

# AWS License Manager (`license-manager`)

## Signature / Usage

- License Manager makes it easier to manage licenses from software vendors across multiple Amazon Web Services accounts and on-premises servers.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/license-manager/service/2018-08-01/license-manager-2018-08-01.json#L224-L230 (the `aws.api#service` trait of `AWSLicenseManager`, lines 224-230 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "License Manager",
          "arnNamespace": "license-manager",
          "cloudFormationName": "LicenseManager",
          "cloudTrailEventSource": "license-manager.amazonaws.com",
          "endpointPrefix": "license-manager"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `license-manager` |
| sdkId | `License Manager` |
| API version | `2018-08-01` |
| CLI namespace | `aws license-manager` |
| IAM prefix | `license-manager` |
| Skill | Not yet covered (planned: `aws-governance-ops`) |
| Guides | API Reference: https://docs.aws.amazon.com/license-manager/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/license-manager/latest/userguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/license-manager/service/2018-08-01/license-manager-2018-08-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_license-manager.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/license-manager/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
