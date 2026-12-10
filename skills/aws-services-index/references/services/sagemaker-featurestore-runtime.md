---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-featurestore-runtime/service/2020-07-01/sagemaker-featurestore-runtime-2020-07-01.json
---

# Amazon SageMaker Feature Store Runtime (`sagemaker-featurestore-runtime`)

## Signature / Usage

- Contains all data plane API operations and data types for the Amazon SageMaker Feature Store.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-featurestore-runtime/service/2020-07-01/sagemaker-featurestore-runtime-2020-07-01.json#L72-L78 (the `aws.api#service` trait of `AmazonSageMakerFeatureStoreRuntime`, lines 72-78 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "SageMaker FeatureStore Runtime",
          "arnNamespace": "sagemaker",
          "cloudFormationName": "SageMakerFeatureStoreRuntime",
          "cloudTrailEventSource": "sagemakerfeaturestoreruntime.amazonaws.com",
          "endpointPrefix": "featurestore-runtime.sagemaker"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `sagemaker-featurestore-runtime` |
| sdkId | `SageMaker FeatureStore Runtime` |
| API version | `2020-07-01` |
| CLI namespace | `aws sagemaker-featurestore-runtime` |
| IAM prefix | `sagemaker` |
| Skill | Not yet covered (planned: `aws-ml-services`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/sagemaker-featurestore-runtime/service/2020-07-01/sagemaker-featurestore-runtime-2020-07-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/sagemaker-featurestore-runtime/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
