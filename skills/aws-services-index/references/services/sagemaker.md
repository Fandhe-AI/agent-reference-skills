---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service (`sagemaker`)

## Signature / Usage

- Provides APIs for creating and managing SageMaker resources.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json#L86766-L86772 (the `aws.api#service` trait of `SageMaker`, lines 86766-86772 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "SageMaker",
          "arnNamespace": "sagemaker",
          "cloudFormationName": "SageMaker",
          "cloudTrailEventSource": "sagemaker.amazonaws.com",
          "endpointPrefix": "api.sagemaker"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `sagemaker` |
| sdkId | `SageMaker` |
| API version | `2017-07-24` |
| CLI namespace | `aws sagemaker` |
| IAM prefix | `sagemaker` |
| Skill | Covered by `aws-ml-services` |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker/index.html (AWS CLI v2 2.44.7, retrieved 2026-12-23).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-23); other guides for the service may exist.

## Related

- [README](README.md)
