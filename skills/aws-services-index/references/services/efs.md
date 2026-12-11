---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/efs/service/2015-02-01/efs-2015-02-01.json
---

# Amazon Elastic File System (`efs`)

## Signature / Usage

- Amazon Elastic File System (Amazon EFS) provides simple, scalable file storage for use with Amazon EC2 Linux and Mac instances in the Amazon Web Services Cloud.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/efs/service/2015-02-01/efs-2015-02-01.json#L2987-L2994 (the `aws.api#service` trait of `MagnolioAPIService_v20150201`, lines 2987-2994 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "EFS",
          "arnNamespace": "elasticfilesystem",
          "cloudFormationName": "EFS",
          "cloudTrailEventSource": "elasticfilesystem.amazonaws.com",
          "docId": "elasticfilesystem-2015-02-01",
          "endpointPrefix": "elasticfilesystem"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `efs` |
| sdkId | `EFS` |
| API version | `2015-02-01` |
| CLI namespace | `aws efs` |
| IAM prefix | `elasticfilesystem` |
| Skill | Not yet covered (planned: `aws-storage-other`) |
| Guides | API Reference: https://docs.aws.amazon.com/efs/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/efs/latest/ug/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/efs/service/2015-02-01/efs-2015-02-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_efs.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/efs/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
