---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/odb/service/2024-08-20/odb-2024-08-20.json
---

# odb (`odb`)

## Signature / Usage

- Oracle Database@Amazon Web Services is an offering that enables you to access Oracle Exadata infrastructure managed by Oracle Cloud Infrastructure (OCI) inside Amazon Web Services data centers.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/odb/service/2024-08-20/odb-2024-08-20.json#L15042-L15045 (the `aws.api#service` trait of `Odb`, lines 15042-15045 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "odb",
          "arnNamespace": "odb"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `odb` |
| sdkId | `odb` |
| API version | `2024-08-20` |
| CLI namespace | `aws odb` |
| IAM prefix | `odb` |
| Skill | Not yet covered (planned: `aws-databases-other`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/odb/service/2024-08-20/odb-2024-08-20.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_odb.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/odb/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
