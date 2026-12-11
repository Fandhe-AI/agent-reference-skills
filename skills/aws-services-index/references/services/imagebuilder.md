---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/imagebuilder/service/2019-12-02/imagebuilder-2019-12-02.json
---

# EC2 Image Builder (`imagebuilder`)

## Signature / Usage

- EC2 Image Builder automates the creation, management, and deployment of customized, secure, and up-to-date server images.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/imagebuilder/service/2019-12-02/imagebuilder-2019-12-02.json#L17679-L17685 (the `aws.api#service` trait of `imagebuilder`, lines 17679-17685 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "imagebuilder",
          "arnNamespace": "imagebuilder",
          "cloudFormationName": "Imagebuilder",
          "cloudTrailEventSource": "imagebuilder.amazonaws.com",
          "endpointPrefix": "imagebuilder"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `imagebuilder` |
| sdkId | `imagebuilder` |
| API version | `2019-12-02` |
| CLI namespace | `aws imagebuilder` |
| IAM prefix | `imagebuilder` |
| Skill | Not yet covered (planned: `aws-ec2-compute`) |
| Guides | API Reference: https://docs.aws.amazon.com/imagebuilder/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/imagebuilder/latest/userguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/imagebuilder/service/2019-12-02/imagebuilder-2019-12-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_imagebuilder.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/imagebuilder/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
