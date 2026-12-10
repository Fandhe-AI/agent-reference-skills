---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backup/service/2018-11-15/backup-2018-11-15.json
---

# AWS Backup (`backup`)

## Signature / Usage

- Backup is a unified backup service designed to protect Amazon Web Services services and their associated data.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backup/service/2018-11-15/backup-2018-11-15.json#L3960-L3966 (the `aws.api#service` trait of `CryoControllerUserManager`, lines 3960-3966 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Backup",
          "arnNamespace": "backup",
          "cloudFormationName": "Backup",
          "cloudTrailEventSource": "backup.amazonaws.com",
          "endpointPrefix": "backup"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `backup` |
| sdkId | `Backup` |
| API version | `2018-11-15` |
| CLI namespace | `aws backup` |
| IAM prefix | `backup` |
| Skill | Not yet covered (planned: `aws-storage-other`) |
| Guides | API Reference: https://docs.aws.amazon.com/aws-backup/latest/APIReference/<br>Developer Guide: https://docs.aws.amazon.com/aws-backup/latest/devguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backup/service/2018-11-15/backup-2018-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_backup.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/backup/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
