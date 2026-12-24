---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-endpointconfiguration.html
---

# EndpointConfiguration

## Signature / Usage

The endpoint type of a REST API.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 3 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
  IpAddressType: String
  Type: String
  VPCEndpointIds: List
```

### Examples

#### EndpointConfiguration

Endpoint Configuration example

##### YAML

```yaml
EndpointConfiguration:
  Type: PRIVATE
  VPCEndpointIds:
    - vpce-123a123a
    - vpce-321a321a
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `IpAddressType` | String | No | — | The IP address types that can invoke an API (RestApi).<br>*Valid values*: `ipv4` or `dualstack`<br>*CloudFormation compatibility*: This property is passed directly to the [`IpAddressType`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apigateway-restapi-endpointconfiguration.html#cfn-apigateway-restapi-endpointconfiguration-ipaddresstype) property of the `AWS::ApiGateway::RestApi` `EndpointConfiguration` data type. |
| `Type` | String | No | — | The endpoint type of a REST API.<br>*Valid values*: `EDGE` or `REGIONAL` or `PRIVATE`<br>*CloudFormation compatibility*: This property is passed directly to the [`Types`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apigateway-restapi-endpointconfiguration.html#cfn-apigateway-restapi-endpointconfiguration-types) property of the `AWS::ApiGateway::RestApi` `EndpointConfiguration` data type. |
| `VPCEndpointIds` | List | No | — | A list of VPC endpoint IDs of a REST API against which to create Route53 aliases.<br>*CloudFormation compatibility*: This property is passed directly to the [`VpcEndpointIds`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apigateway-restapi-endpointconfiguration.html#cfn-apigateway-restapi-endpointconfiguration-vpcendpointids) property of the `AWS::ApiGateway::RestApi` `EndpointConfiguration` data type. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-endpointconfiguration.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-endpointconfiguration.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 3 placeholder values in the code on this page in double curly braces (for example `{{String}}`); only the braces were removed, leaving the values unchanged.

## Related

- [resources-api](./README.md)
