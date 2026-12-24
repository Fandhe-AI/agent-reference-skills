---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-networkconnector-vpcconfig.html
---

# VpcConfig

## Signature / Usage

Configures the VPC egress settings for a network connector, including the subnets, security groups, and network protocol for elastic network interface (ENI) provisioning.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 4 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
ElasticIpConfiguration: ElasticIpConfiguration
NetworkProtocol: String
SecurityGroupIds: List
SubnetIds: List
```

### Examples

#### VpcConfig example

```yaml
VpcConfig:
  SubnetIds:
    - subnet-0abc123def4567890
    - subnet-0def456abc7890123
  SecurityGroupIds:
    - sg-0abc1234def567890
  NetworkProtocol: IPv4
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `ElasticIpConfiguration` | [ElasticIpConfiguration](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-networkconnector-elasticipconfiguration.html) | No | — | Specifies whether the service assigns an Elastic IP address to each of the network connector's elastic network interfaces (ENIs). If you don't specify this property, no Elastic IP addresses are assigned.<br>If you don't specify an [OperatorRole](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-networkconnector.html#sam-networkconnector-operatorrole), the role that AWS SAM creates includes the `ec2:AllocateAddress` and `ec2:AssociateAddress` permissions when you specify `ElasticIpConfiguration` with a `Type` other than `None`.<br>*CloudFormation compatibility*: This property is passed directly to the [`ElasticIpConfiguration`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-networkconnector-vpcegressconfiguration.html#cfn-lambda-networkconnector-vpcegressconfiguration-elasticipconfiguration) property of `Configuration.VpcEgressConfiguration` of an `AWS::Lambda::NetworkConnector` resource. |
| `NetworkProtocol` | String | Yes | — | The network protocol for the VPC egress connection.<br>*Valid values*: `IPv4`, `DualStack`<br>*CloudFormation compatibility*: This property is passed directly to the [`NetworkProtocol`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-networkconnector-vpcegressconfiguration.html#cfn-lambda-networkconnector-vpcegressconfiguration-networkprotocol) property of `Configuration.VpcEgressConfiguration` of an `AWS::Lambda::NetworkConnector` resource. |
| `SecurityGroupIds` | List | Yes | — | A list of security group IDs to associate with the elastic network interfaces (ENIs).<br>*CloudFormation compatibility*: This property is passed directly to the [`SecurityGroupIds`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-networkconnector-vpcegressconfiguration.html#cfn-lambda-networkconnector-vpcegressconfiguration-securitygroupids) property of `Configuration.VpcEgressConfiguration` of an `AWS::Lambda::NetworkConnector` resource. |
| `SubnetIds` | List | Yes | — | A list of subnet IDs where the service provisions ENIs for VPC egress connectivity.<br>*CloudFormation compatibility*: This property is passed directly to the [`SubnetIds`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-networkconnector-vpcegressconfiguration.html#cfn-lambda-networkconnector-vpcegressconfiguration-subnetids) property of `Configuration.VpcEgressConfiguration` of an `AWS::Lambda::NetworkConnector` resource. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-networkconnector-vpcconfig.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-networkconnector-vpcconfig.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 4 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [resources-other](./README.md)
- [ElasticIpConfiguration](./sam-property-networkconnector-elasticipconfiguration.md)
