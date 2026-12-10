---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/machine-learning/service/2014-12-12/machine-learning-2014-12-12.json
---

# Amazon Machine Learning (`machine-learning`)

## Signature / Usage

- Definition of the public APIs exposed by Amazon Machine Learning

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/machine-learning/service/2014-12-12/machine-learning-2014-12-12.json#L215-L222 (the `aws.api#service` trait of `AmazonML_20141212`, lines 215-222 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Machine Learning",
          "arnNamespace": "machinelearning",
          "cloudFormationName": "MachineLearning",
          "cloudTrailEventSource": "machinelearning.amazonaws.com",
          "docId": "machinelearning-2014-12-12",
          "endpointPrefix": "machinelearning"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `machine-learning` |
| sdkId | `Machine Learning` |
| API version | `2014-12-12` |
| CLI namespace | `aws machinelearning` |
| IAM prefix | `machinelearning` |
| Skill | Not yet covered (planned: `aws-ml-services`) |
| Guides | Developer Guide: https://docs.aws.amazon.com/machine-learning/latest/dg/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/machine-learning/service/2014-12-12/machine-learning-2014-12-12.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_machinelearning.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/machinelearning/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
