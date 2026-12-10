---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/migration-hub/service/2017-05-31/migration-hub-2017-05-31.json
---

# AWS Migration Hub (`migration-hub`)

## Signature / Usage

- The AWS Migration Hub API methods help to obtain server and application migration status and integrate your resource-specific migration tool by providing a programmatic interface to Migration Hub.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/migration-hub/service/2017-05-31/migration-hub-2017-05-31.json#L101-L108 (the `aws.api#service` trait of `AWSMigrationHub`, lines 101-108 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Migration Hub",
          "arnNamespace": "mgh",
          "cloudFormationName": "MigrationHub",
          "cloudTrailEventSource": "migrationhub.amazonaws.com",
          "docId": "AWSMigrationHub-2017-05-31",
          "endpointPrefix": "mgh"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `migration-hub` |
| sdkId | `Migration Hub` |
| API version | `2017-05-31` |
| CLI namespace | `aws mgh` |
| IAM prefix | `mgh` |
| Skill | Out of scope |
| Guides | User Guide: https://docs.aws.amazon.com/migrationhub/latest/ug/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/migration-hub/service/2017-05-31/migration-hub-2017-05-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_migration-hub.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/mgh/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
