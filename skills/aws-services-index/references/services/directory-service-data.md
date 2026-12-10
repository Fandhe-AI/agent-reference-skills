---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/directory-service-data/service/2023-05-31/directory-service-data-2023-05-31.json
---

# AWS Directory Service Data (`directory-service-data`)

## Signature / Usage

- Amazon Web Services Directory Service Data is an extension of Directory Service.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/directory-service-data/service/2023-05-31/directory-service-data-2023-05-31.json#L1130-L1136 (the `aws.api#service` trait of `DirectoryServiceData`, lines 1130-1136 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Directory Service Data",
          "arnNamespace": "ds",
          "cloudFormationName": "DirectoryServiceData",
          "cloudTrailEventSource": "ds.amazonaws.com",
          "endpointPrefix": "ds-data"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `directory-service-data` |
| sdkId | `Directory Service Data` |
| API version | `2023-05-31` |
| CLI namespace | `aws ds-data` |
| IAM prefix | `ds`, `ds-data` |
| Skill | Not yet covered (planned: `aws-security`) |
| Guides | API Reference: https://docs.aws.amazon.com/directoryservicedata/latest/DirectoryServiceDataAPIReference/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/directory-service-data/service/2023-05-31/directory-service-data-2023-05-31.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds-data.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ds-data/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
