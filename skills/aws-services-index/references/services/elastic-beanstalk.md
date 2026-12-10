---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-beanstalk/service/2010-12-01/elastic-beanstalk-2010-12-01.json
---

# AWS Elastic Beanstalk (`elastic-beanstalk`)

## Signature / Usage

- Elastic Beanstalk makes it easy for you to create, deploy, and manage scalable, fault-tolerant applications running on the Amazon Web Services Cloud.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-beanstalk/service/2010-12-01/elastic-beanstalk-2010-12-01.json#L182-L189 (the `aws.api#service` trait of `AWSElasticBeanstalkService`, lines 182-189 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "Elastic Beanstalk",
          "arnNamespace": "elasticbeanstalk",
          "cloudFormationName": "ElasticBeanstalk",
          "cloudTrailEventSource": "elasticbeanstalk.amazonaws.com",
          "docId": "elasticbeanstalk-2010-12-01",
          "endpointPrefix": "elasticbeanstalk"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `elastic-beanstalk` |
| sdkId | `Elastic Beanstalk` |
| API version | `2010-12-01` |
| CLI namespace | `aws elasticbeanstalk` |
| IAM prefix | `elasticbeanstalk` |
| Skill | Not yet covered (planned: `aws-ec2-compute`) |
| Guides | API Reference: https://docs.aws.amazon.com/elasticbeanstalk/latest/api/<br>Developer Guide: https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/<br>Release Notes: https://docs.aws.amazon.com/elasticbeanstalk/latest/relnotes/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/elastic-beanstalk/service/2010-12-01/elastic-beanstalk-2010-12-01.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elasticbeanstalk.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/elasticbeanstalk/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
