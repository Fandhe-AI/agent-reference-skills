---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backup-external/service/2026-01-01/backup-external-2026-01-01.json
---

# AWS Backup External (`backup-external`)

## Signature / Usage

- Provides operations to manage appliances, resource providers, and resource targets in AWS Backup External.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backup-external/service/2026-01-01/backup-external-2026-01-01.json#L746-L750 (the `aws.api#service` trait of `BackupExternal`, lines 746-750 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Backup External",
          "arnNamespace": "backup-external",
          "endpointPrefix": "backup-external"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `backup-external` |
| sdkId | `Backup External` |
| API version | `2026-01-01` |
| CLI namespace | `aws backup-external` |
| IAM prefix | not listed in the Service Authorization Reference |
| Skill | Not yet covered (planned: `aws-storage-other`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/backup-external/service/2026-01-01/backup-external-2026-01-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/backup-external/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
