---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2-instance-connect/service/2018-04-02/ec2-instance-connect-2018-04-02.json
---

# AWS EC2 Instance Connect (`ec2-instance-connect`)

## Signature / Usage

- This is the Amazon EC2 Instance Connect API Reference.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2-instance-connect/service/2018-04-02/ec2-instance-connect-2018-04-02.json#L44-L50 (the `aws.api#service` trait of `AWSEC2InstanceConnectService`, lines 44-50 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "EC2 Instance Connect",
          "arnNamespace": "ec2-instance-connect",
          "cloudFormationName": "EC2InstanceConnect",
          "cloudTrailEventSource": "ec2instanceconnect.amazonaws.com",
          "endpointPrefix": "ec2-instance-connect"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `ec2-instance-connect` |
| sdkId | `EC2 Instance Connect` |
| API version | `2018-04-02` |
| CLI namespace | `aws ec2-instance-connect` |
| IAM prefix | `ec2-instance-connect` |
| Skill | Not yet covered (planned: `aws-ec2-compute`) |
| Guides | not matched (no `llms.txt` whose product equals the model title) |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/ec2-instance-connect/service/2018-04-02/ec2-instance-connect-2018-04-02.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation` (notes, bullet items and heading-only paragraphs are skipped; a documentation with no sentence gives its first paragraph).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ec2-instance-connect.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose page name (`list_<name>.html`) equals the model id or its boto3 client name.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ec2-instance-connect/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
