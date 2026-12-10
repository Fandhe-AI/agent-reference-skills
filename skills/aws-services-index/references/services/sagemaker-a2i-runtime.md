---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-a2i-runtime/service/2019-11-07/sagemaker-a2i-runtime-2019-11-07.json
---

# Amazon Augmented AI Runtime (`sagemaker-a2i-runtime`)

## Signature / Usage

- Amazon Augmented AI (Amazon A2I) adds the benefit of human judgment to any machine learning application.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-a2i-runtime/service/2019-11-07/sagemaker-a2i-runtime-2019-11-07.json#L53-L59 (the `aws.api#service` trait of `AmazonSageMakerA2IRuntime`, lines 53-59 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "SageMaker A2I Runtime",
          "arnNamespace": "sagemaker",
          "cloudFormationName": "SageMakerA2IRuntime",
          "cloudTrailEventSource": "sagemakera2iruntime.amazonaws.com",
          "endpointPrefix": "a2i-runtime.sagemaker"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `sagemaker-a2i-runtime` |
| sdkId | `SageMaker A2I Runtime` |
| API version | `2019-11-07` |
| CLI namespace | `aws sagemaker-a2i-runtime` |
| IAM prefix | `sagemaker` |
| Skill | Not yet covered (planned: `aws-ml-services`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-a2i-runtime/service/2019-11-07/sagemaker-a2i-runtime-2019-11-07.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker-a2i-runtime/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
