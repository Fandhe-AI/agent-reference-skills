---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fsx/service/2018-03-01/fsx-2018-03-01.json
---

# Amazon FSx (`fsx`)

## Signature / Usage

- Amazon FSx is a fully managed service that makes it easy for storage and application administrators to launch and use shared file storage.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fsx/service/2018-03-01/fsx-2018-03-01.json#L253-L259 (the `aws.api#service` trait of `AWSSimbaAPIService_v20180301`, lines 253-259 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "FSx",
          "arnNamespace": "fsx",
          "cloudFormationName": "FSx",
          "cloudTrailEventSource": "fsx.amazonaws.com",
          "endpointPrefix": "fsx"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `fsx` |
| sdkId | `FSx` |
| API version | `2018-03-01` |
| CLI namespace | `aws fsx` |
| IAM prefix | `fsx` |
| Skill | Not yet covered (planned: `aws-storage-other`) |
| Guides | API Reference: https://docs.aws.amazon.com/fsx/latest/APIReference/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/fsx/service/2018-03-01/fsx-2018-03-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_fsx.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/fsx/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
