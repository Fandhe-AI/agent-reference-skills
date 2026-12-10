---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route-53/service/2013-04-01/route-53-2013-04-01.json
---

# Amazon Route 53 (`route-53`)

## Signature / Usage

- Amazon Route 53 is a highly available and scalable Domain Name System (DNS) web service.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route-53/service/2013-04-01/route-53-2013-04-01.json#L300-L307 (the `aws.api#service` trait of `AWSDnsV20130401`, lines 300-307 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Route 53",
          "arnNamespace": "route53",
          "cloudFormationName": "Route53",
          "cloudTrailEventSource": "route53.amazonaws.com",
          "docId": "route53-2013-04-01",
          "endpointPrefix": "route53"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `route-53` |
| sdkId | `Route 53` |
| API version | `2013-04-01` |
| CLI namespace | `aws route53` |
| IAM prefix | `route53` |
| Skill | Not yet covered (planned: `aws-networking`) |
| Guides | Developer Guide: https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route-53/service/2013-04-01/route-53-2013-04-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
