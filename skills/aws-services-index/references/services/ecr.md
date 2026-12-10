---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecr/service/2015-09-21/ecr-2015-09-21.json
---

# Amazon Elastic Container Registry (`ecr`)

## Signature / Usage

- Amazon Elastic Container Registry (Amazon ECR) is a managed container image registry service.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecr/service/2015-09-21/ecr-2015-09-21.json#L236-L242 (the `aws.api#service` trait of `AmazonEC2ContainerRegistry_V20150921`, lines 236-242 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "ECR",
          "arnNamespace": "ecr",
          "cloudFormationName": "ECR",
          "cloudTrailEventSource": "ecr.amazonaws.com",
          "endpointPrefix": "api.ecr"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `ecr` |
| sdkId | `ECR` |
| API version | `2015-09-21` |
| CLI namespace | `aws ecr` |
| IAM prefix | `ecr` |
| Skill | Not yet covered (planned: `aws-containers`) |
| Guides | API Reference: https://docs.aws.amazon.com/AmazonECR/latest/APIReference/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ecr/service/2015-09-21/ecr-2015-09-21.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ecr.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ecr/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
