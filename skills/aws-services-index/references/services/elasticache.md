---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticache/service/2015-02-02/elasticache-2015-02-02.json
---

# Amazon ElastiCache (`elasticache`)

## Signature / Usage

- Amazon ElastiCache is a web service that makes it easier to set up, operate, and scale a distributed cache in the cloud.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticache/service/2015-02-02/elasticache-2015-02-02.json#L464-L470 (the `aws.api#service` trait of `AmazonElastiCacheV9`, lines 464-470 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "ElastiCache",
          "arnNamespace": "elasticache",
          "cloudFormationName": "ElastiCache",
          "cloudTrailEventSource": "elasticache.amazonaws.com",
          "endpointPrefix": "elasticache"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `elasticache` |
| sdkId | `ElastiCache` |
| API version | `2015-02-02` |
| CLI namespace | `aws elasticache` |
| IAM prefix | `elasticache` |
| Skill | Not yet covered (planned: `aws-databases-other`) |
| Guides | API Reference: https://docs.aws.amazon.com/AmazonElastiCache/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/AmazonElastiCache/latest/dg/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elasticache/service/2015-02-02/elasticache-2015-02-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elasticache.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/elasticache/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
