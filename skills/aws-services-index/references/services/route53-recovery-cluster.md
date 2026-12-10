---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53-recovery-cluster/service/2019-12-02/route53-recovery-cluster-2019-12-02.json
---

# Route53 Recovery Cluster (`route53-recovery-cluster`)

## Signature / Usage

- Welcome to the Routing Control (Recovery Cluster) API Reference Guide for Amazon Route 53 Application Recovery Controller.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53-recovery-cluster/service/2019-12-02/route53-recovery-cluster-2019-12-02.json#L532-L538 (the `aws.api#service` trait of `ToggleCustomerAPI`, lines 532-538 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Route53 Recovery Cluster",
          "arnNamespace": "route53-recovery-cluster",
          "cloudFormationName": "Route53RecoveryCluster",
          "cloudTrailEventSource": "route53recoverycluster.amazonaws.com",
          "endpointPrefix": "route53-recovery-cluster"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `route53-recovery-cluster` |
| sdkId | `Route53 Recovery Cluster` |
| API version | `2019-12-02` |
| CLI namespace | `aws route53-recovery-cluster` |
| IAM prefix | `route53-recovery-cluster` |
| Skill | Not yet covered (planned: `aws-networking`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route53-recovery-cluster/service/2019-12-02/route53-recovery-cluster-2019-12-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53-recovery-cluster.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53-recovery-cluster/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
