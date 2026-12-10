---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/compute-optimizer/service/2019-11-01/compute-optimizer-2019-11-01.json
---

# AWS Compute Optimizer (`compute-optimizer`)

## Signature / Usage

- Compute Optimizer is a service that analyzes the configuration and utilization metrics of your Amazon Web Services compute resources, such as Amazon EC2 instances, Amazon EC2 Auto Scaling groups, Lambda functions, Amazon EBS volumes, and Amazon ECS services on Fargate.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/compute-optimizer/service/2019-11-01/compute-optimizer-2019-11-01.json#L512-L518 (the `aws.api#service` trait of `ComputeOptimizerService`, lines 512-518 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Compute Optimizer",
          "arnNamespace": "compute-optimizer",
          "cloudFormationName": "ComputeOptimizer",
          "cloudTrailEventSource": "computeoptimizer.amazonaws.com",
          "endpointPrefix": "compute-optimizer"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `compute-optimizer` |
| sdkId | `Compute Optimizer` |
| API version | `2019-11-01` |
| CLI namespace | `aws compute-optimizer` |
| IAM prefix | `compute-optimizer` |
| Skill | Not yet covered (planned: `aws-cost-billing`) |
| Guides | API Reference: https://docs.aws.amazon.com/compute-optimizer/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/compute-optimizer/latest/ug/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/compute-optimizer/service/2019-11-01/compute-optimizer-2019-11-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_compute-optimizer.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/compute-optimizer/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
