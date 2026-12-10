---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elb-proxy/service/2026-11-20/elb-proxy-2026-11-20.json
---

# Elastic Load Balancing for Envoy (`elb-proxy`)

## Signature / Usage

- Elastic Load Balancing for Envoy is a fully managed service that runs the open-source Envoy proxy on your behalf.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elb-proxy/service/2026-11-20/elb-proxy-2026-11-20.json#L921-L926 (the `aws.api#service` trait of `ELBProxy`, lines 921-926 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "ELB Proxy",
          "arnNamespace": "elasticloadbalancing",
          "endpointPrefix": "elb-proxy",
          "cloudTrailEventSource": "elb-proxy.amazonaws.com"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `elb-proxy` |
| sdkId | `ELB Proxy` |
| API version | `2026-11-20` |
| CLI namespace | `aws elb-proxy` |
| IAM prefix | `elasticloadbalancing` |
| Skill | Not yet covered (planned: `aws-ec2-compute`) |
| Guides | API Reference: https://docs.aws.amazon.com/elasticloadbalancing/elb-proxy/latest/APIReference/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elb-proxy/service/2026-11-20/elb-proxy-2026-11-20.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_elb-v2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/elb-proxy/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
