---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/frauddetector/service/2019-11-15/frauddetector-2019-11-15.json
---

# Amazon Fraud Detector (`frauddetector`)

## Signature / Usage

- This is the Amazon Fraud Detector API Reference.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/frauddetector/service/2019-11-15/frauddetector-2019-11-15.json#L329-L335 (the `aws.api#service` trait of `AWSHawksNestServiceFacade`, lines 329-335 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "FraudDetector",
          "arnNamespace": "frauddetector",
          "cloudFormationName": "FraudDetector",
          "cloudTrailEventSource": "frauddetector.amazonaws.com",
          "endpointPrefix": "frauddetector"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `frauddetector` |
| sdkId | `FraudDetector` |
| API version | `2019-11-15` |
| CLI namespace | `aws frauddetector` |
| IAM prefix | `frauddetector` |
| Skill | Not yet covered (planned: `aws-ml-services`) |
| Guides | API Reference: https://docs.aws.amazon.com/frauddetector/latest/api/<br>User Guide: https://docs.aws.amazon.com/frauddetector/latest/ug/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/frauddetector/service/2019-11-15/frauddetector-2019-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_frauddetector.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/frauddetector/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
