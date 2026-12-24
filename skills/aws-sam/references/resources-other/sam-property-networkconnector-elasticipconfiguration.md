---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-networkconnector-elasticipconfiguration.html
---

# ElasticIpConfiguration

## Signature / Usage

Specifies whether the service assigns an Elastic IP address to each of the network connector's elastic network interfaces (ENIs). With `ServiceManaged`, the service allocates a service-managed Elastic IP address in your account for each ENI and associates it with that ENI. Each address stays the same for the life of its ENI, and the service releases it when it deletes the ENI.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
Type: String
```

### Examples

#### ElasticIpConfiguration example

The following example creates a network connector that assigns a service-managed Elastic IP address to each ENI. Because the template doesn't specify an `OperatorRole`, the role that AWS SAM creates includes the `ec2:AllocateAddress` and `ec2:AssociateAddress` permissions.

```yaml
MyNetworkConnector:
  Type: AWS::Serverless::NetworkConnector
  Properties:
    ComputeTypes:
      - MicroVm
    VpcConfig:
      SubnetIds:
        - subnet-1234567890abcdef0
      SecurityGroupIds:
        - sg-abcdef01234567890
      NetworkProtocol: IPv4
      ElasticIpConfiguration:
        Type: ServiceManaged
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Type` | String | Yes | — | The Elastic IP address type for the network connector's ENIs:<br>- `None`: No Elastic IP addresses are assigned.<br>- `ServiceManaged`: The service allocates a service-managed Elastic IP address for each ENI and associates it with that ENI.<br>*Valid values*: `None`, `ServiceManaged`<br>*CloudFormation compatibility*: This property is passed directly to the [`Type`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-networkconnector-elasticipconfiguration.html#cfn-lambda-networkconnector-elasticipconfiguration-type) property of `Configuration.VpcEgressConfiguration.ElasticIpConfiguration` of an `AWS::Lambda::NetworkConnector` resource. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-networkconnector-elasticipconfiguration.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-networkconnector-elasticipconfiguration.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 1 placeholder value in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [resources-other](./README.md)
- [VpcConfig (NetworkConnector)](./sam-property-networkconnector-vpcconfig.md)
