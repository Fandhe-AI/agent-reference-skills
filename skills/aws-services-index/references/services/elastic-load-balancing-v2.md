---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-load-balancing-v2/service/2015-12-01/elastic-load-balancing-v2-2015-12-01.json
---

# Elastic Load Balancing (`elastic-load-balancing-v2`)

## Signature / Usage

- A load balancer distributes incoming traffic across targets, such as your EC2 instances.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-load-balancing-v2/service/2015-12-01/elastic-load-balancing-v2-2015-12-01.json#L4512-L4519 (the `aws.api#service` trait of `ElasticLoadBalancing_v10`, lines 4512-4519 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Elastic Load Balancing v2",
          "arnNamespace": "elasticloadbalancing",
          "cloudFormationName": "ElasticLoadBalancingV2",
          "cloudTrailEventSource": "elasticloadbalancing.amazonaws.com",
          "docId": "elasticloadbalancingv2-2015-12-01",
          "endpointPrefix": "elasticloadbalancing"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `elastic-load-balancing-v2` |
| sdkId | `Elastic Load Balancing v2` |
| API version | `2015-12-01` |
| CLI namespace | `aws elbv2` |
| IAM prefix | `elasticloadbalancing` |
| Skill | Not yet covered (planned: `aws-ec2-compute`) |
| Guides | API Reference: https://docs.aws.amazon.com/elasticloadbalancing/2012-06-01/APIReference/<br>API Reference: https://docs.aws.amazon.com/elasticloadbalancing/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/elasticloadbalancing/latest/userguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-load-balancing-v2/service/2015-12-01/elastic-load-balancing-v2-2015-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb-v2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/elbv2/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
