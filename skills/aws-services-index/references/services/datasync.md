---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/datasync/service/2018-11-09/datasync-2018-11-09.json
---

# AWS DataSync (`datasync`)

## Signature / Usage

- In addition to the Amazon Web Services Management Console and Amazon Web Services Command Line Interface, you can use the DataSync API to configure and manage DataSync with the [Amazon Web Services SDKs](http://aws.amazon.com/developer/tools/).

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/datasync/service/2018-11-09/datasync-2018-11-09.json#L3751-L3757 (the `aws.api#service` trait of `FmrsService`, lines 3751-3757 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "DataSync",
          "arnNamespace": "datasync",
          "cloudFormationName": "DataSync",
          "cloudTrailEventSource": "datasync.amazonaws.com",
          "endpointPrefix": "datasync"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `datasync` |
| sdkId | `DataSync` |
| API version | `2018-11-09` |
| CLI namespace | `aws datasync` |
| IAM prefix | `datasync` |
| Skill | Not yet covered (planned: `aws-storage-other`) |
| Guides | User Guide: https://docs.aws.amazon.com/datasync/latest/userguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/datasync/service/2018-11-09/datasync-2018-11-09.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_datasync.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/datasync/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
