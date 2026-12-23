---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-networkconnector.html
---

# CloudFormation resources generated when AWS::Serverless::NetworkConnector is specified

## Signature / Usage

When you specify an `AWS::Serverless::NetworkConnector`, AWS Serverless Application Model (AWS SAM) generates an `AWS::Lambda::NetworkConnector` base CloudFormation resource.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::Lambda::NetworkConnector` | `{{<networkconnector‑LogicalId>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

In addition to this CloudFormation resource, when `AWS::Serverless::NetworkConnector` is specified, AWS SAM also generates CloudFormation resources for the following scenarios:

### OperatorRole property is not specified

When you don't specify the `OperatorRole` property of an `AWS::Serverless::NetworkConnector`, AWS SAM generates an `AWS::IAM::Role` CloudFormation resource with the `AWSLambdaNetworkConnectorOperatorPolicy` AWS managed policy attached.

The role trust policy allows the `lambda.amazonaws.com` service principal to assume the role.

If `VpcConfig` specifies an [ElasticIpConfiguration](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-networkconnector-vpcconfig.html#sam-networkconnector-vpcconfig-elasticipconfiguration) whose `Type` isn't `None`, the role also gets an inline policy that allows `ec2:AllocateAddress` and `ec2:AssociateAddress`, which the service needs to assign Elastic IP addresses. The policy limits `ec2:AssociateAddress` on Elastic IP addresses to addresses tagged for a network connector, and limits both actions on network interfaces to the connector's own network interfaces. If the `Type` value is an intrinsic function, AWS SAM can't resolve it during the transform and adds the policy.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::IAM::Role` | `{{<networkconnector‑LogicalId>}}OperatorRole` | — |

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-networkconnector.html

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31

Resources:
  MyVpcConnector:
    Type: AWS::Serverless::NetworkConnector
    Properties:
      Name: my-vpc-connector
      VpcConfig:
        SubnetIds:
          - subnet-0abc123def4567890
          - subnet-0def456abc7890123
        SecurityGroupIds:
          - sg-0abc1234abcde0001
        NetworkProtocol: IPv4
      Tags:
        Environment: Production
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-networkconnector.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-networkconnector.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-networkconnector.html (retrieved 2026-12-24): it declares a network connector without `OperatorRole`, the scenario on this page.
- Omitted: the Topics link list (page navigation).
- The `{{...}}` values in the text and tables are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values.

## Related

- [template-specification](./README.md)
- [Generated CloudFormation resources for AWS SAM](./sam-specification-generated-resources.md)
- [Resource attributes supported by AWS SAM](./sam-specification-resource-attributes.md)
