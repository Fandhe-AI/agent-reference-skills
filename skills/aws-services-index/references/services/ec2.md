---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json
---

# Amazon Elastic Compute Cloud (`ec2`)

## Signature / Usage

- This is the Amazon EC2 API Reference.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json#L5500-L5506 (the `aws.api#service` trait of `AmazonEC2`, lines 5500-5506 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "EC2",
          "arnNamespace": "ec2",
          "cloudFormationName": "EC2",
          "cloudTrailEventSource": "ec2.amazonaws.com",
          "endpointPrefix": "ec2"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `ec2` |
| sdkId | `EC2` |
| API version | `2016-11-15` |
| CLI namespace | `aws ec2` |
| IAM prefix | `ec2` |
| Skill | Not yet covered (planned: `aws-ec2-compute`) |
| Guides | API Reference: https://docs.aws.amazon.com/AWSEC2/latest/APIReference/<br>User Guide: https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/<br>Developer Guide: https://docs.aws.amazon.com/ec2/latest/devguide/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2/service/2016-11-15/ec2-2016-11-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
