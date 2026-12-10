---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-auto-scaling/service/2016-02-06/application-auto-scaling-2016-02-06.json
---

# Application Auto Scaling (`application-auto-scaling`)

## Signature / Usage

- With Application Auto Scaling, you can configure automatic scaling for the following resources:

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-auto-scaling/service/2016-02-06/application-auto-scaling-2016-02-06.json#L141-L148 (the `aws.api#service` trait of `AnyScaleFrontendService`, lines 141-148 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Application Auto Scaling",
          "arnNamespace": "application-autoscaling",
          "cloudFormationName": "ApplicationAutoScaling",
          "cloudTrailEventSource": "applicationautoscaling.amazonaws.com",
          "docId": "application-autoscaling-2016-02-06",
          "endpointPrefix": "application-autoscaling"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `application-auto-scaling` |
| sdkId | `Application Auto Scaling` |
| API version | `2016-02-06` |
| CLI namespace | `aws application-autoscaling` |
| IAM prefix | `application-autoscaling` |
| Skill | Not yet covered (planned: `aws-ec2-compute`) |
| Guides | API Reference: https://docs.aws.amazon.com/autoscaling/application/APIReference/<br>User Guide: https://docs.aws.amazon.com/autoscaling/application/userguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/application-auto-scaling/service/2016-02-06/application-auto-scaling-2016-02-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_application-autoscaling.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/application-autoscaling/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
