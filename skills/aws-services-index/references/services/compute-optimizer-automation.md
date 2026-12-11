---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/compute-optimizer-automation/service/2025-09-22/compute-optimizer-automation-2025-09-22.json
---

# Compute Optimizer Automation (`compute-optimizer-automation`)

## Signature / Usage

- Automation is a feature within Amazon Web Services Compute Optimizer that enables you to apply optimization recommendations to your Amazon Web Services resources, reducing costs and improving performance.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/compute-optimizer-automation/service/2025-09-22/compute-optimizer-automation-2025-09-22.json#L810-L814 (the `aws.api#service` trait of `ComputeOptimizerAutomationService`, lines 810-814 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Compute Optimizer Automation",
          "arnNamespace": "compute-optimizer",
          "endpointPrefix": "aco-automation"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `compute-optimizer-automation` |
| sdkId | `Compute Optimizer Automation` |
| API version | `2025-09-22` |
| CLI namespace | `aws compute-optimizer-automation` |
| IAM prefix | `aco-automation`, `compute-optimizer` |
| Skill | Not yet covered (planned: `aws-cost-billing`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/compute-optimizer-automation/service/2025-09-22/compute-optimizer-automation-2025-09-22.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_compute-optimizer-automation.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_compute-optimizer.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/compute-optimizer-automation/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
