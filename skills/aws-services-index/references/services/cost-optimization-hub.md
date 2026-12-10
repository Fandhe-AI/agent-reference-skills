---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cost-optimization-hub/service/2022-07-26/cost-optimization-hub-2022-07-26.json
---

# Cost Optimization Hub (`cost-optimization-hub`)

## Signature / Usage

- You can use the Cost Optimization Hub API to programmatically identify, filter, aggregate, and quantify savings for your cost optimization recommendations across multiple Amazon Web Services Regions and Amazon Web Services accounts in your organization.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cost-optimization-hub/service/2022-07-26/cost-optimization-hub-2022-07-26.json#L323-L326 (the `aws.api#service` trait of `CostOptimizationHubService`, lines 323-326 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Cost Optimization Hub",
          "endpointPrefix": "cost-optimization-hub"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `cost-optimization-hub` |
| sdkId | `Cost Optimization Hub` |
| API version | `2022-07-26` |
| CLI namespace | `aws cost-optimization-hub` |
| IAM prefix | `cost-optimization-hub` |
| Skill | Not yet covered (planned: `aws-cost-billing`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cost-optimization-hub/service/2022-07-26/cost-optimization-hub-2022-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cost-optimization-hub.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cost-optimization-hub/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
