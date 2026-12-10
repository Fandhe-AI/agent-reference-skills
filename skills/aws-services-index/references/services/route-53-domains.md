---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route-53-domains/service/2014-05-15/route-53-domains-2014-05-15.json
---

# Amazon Route 53 Domains (`route-53-domains`)

## Signature / Usage

- Amazon Route 53 API actions let you register domain names and perform related operations.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route-53-domains/service/2014-05-15/route-53-domains-2014-05-15.json#L5219-L5226 (the `aws.api#service` trait of `Route53Domains_v20140515`, lines 5219-5226 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Route 53 Domains",
          "arnNamespace": "route53domains",
          "cloudFormationName": "Route53Domains",
          "cloudTrailEventSource": "route53domains.amazonaws.com",
          "docId": "route53domains-2014-05-15",
          "endpointPrefix": "route53domains"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `route-53-domains` |
| sdkId | `Route 53 Domains` |
| API version | `2014-05-15` |
| CLI namespace | `aws route53domains` |
| IAM prefix | `route53domains` |
| Skill | Not yet covered (planned: `aws-networking`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route-53-domains/service/2014-05-15/route-53-domains-2014-05-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53domains.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53domains/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
