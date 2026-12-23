---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-websocketapi.html
---

# CloudFormation resources generated when AWS::Serverless::WebSocketApi is specified

## Signature / Usage

When an `AWS::Serverless::WebSocketApi` is specified, AWS Serverless Application Model (AWS SAM) generates an `AWS::ApiGatewayV2::Api` base CloudFormation resource. In addition, it also always generates an `AWS::ApiGatewayV2::Stage` resource, and for each route defined in the `Routes` property, AWS SAM generates `AWS::ApiGatewayV2::Route`, `AWS::ApiGatewayV2::Integration`, and `AWS::Lambda::Permission` resources.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::ApiGatewayV2::Api` | `{{<websocketapi‑LogicalId>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |
| `AWS::ApiGatewayV2::Stage` | `{{<websocketapi‑LogicalId>}}{{<stage‑name>}}Stage` | `{{<websocketapi‑LogicalId>}}.Stage` |
| `AWS::ApiGatewayV2::Route` | `{{<websocketapi‑LogicalId>}}{{<normalized‑route‑key>}}Route` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |
| `AWS::ApiGatewayV2::Integration` | `{{<websocketapi‑LogicalId>}}{{<normalized‑route‑key>}}Integration` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |
| `AWS::Lambda::Permission` | `{{<websocketapi‑LogicalId>}}{{<normalized‑route‑key>}}Permission` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

`{{<stage‑name>}}` is the string that the `StageName` property is set to. If `StageName` is not specified, the default value is `default`. For example, if you set `StageName` to `prod`, the `LogicalId` is `{{MyWebSocketApi}}prodStage`.

`{{<normalized‑route‑key>}}` is the route key with special characters removed. For example, for route key `$connect`, the `LogicalId` is `{{MyWebSocketApi}}connectRoute`.

In addition to these CloudFormation resources, when `AWS::Serverless::WebSocketApi` is specified, AWS SAM also generates CloudFormation resources for the following scenarios:

### Auth property is specified with AuthType set to CUSTOM

When the `Auth` property of an `AWS::Serverless::WebSocketApi` is specified with `AuthType` set to `CUSTOM`, AWS SAM generates an `AWS::ApiGatewayV2::Authorizer` CloudFormation resource. If `InvokeRole` is not specified, AWS SAM also generates an `AWS::Lambda::Permission` resource to allow API Gateway to invoke the authorizer function.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::ApiGatewayV2::Authorizer` | `{{<websocketapi‑LogicalId>}}Authorizer` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |
| `AWS::Lambda::Permission` (when `InvokeRole` is not specified) | `{{<websocketapi‑LogicalId>}}AuthorizerPermission` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

### DomainName property is specified

When the `DomainName` property of the `Domain` property of an `AWS::Serverless::WebSocketApi` is specified, AWS SAM generates the `AWS::ApiGatewayV2::DomainName` CloudFormation resource.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::ApiGatewayV2::DomainName` | `ApiGatewayDomainNameV2{{<sha>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

`{{<sha>}}` is a unique hash value that is generated when the stack is created. For example: `ApiGatewayDomainNameV2{{926eeb5ff1}}`.

### BasePath property is specified

When the `BasePath` property of the `Domain` property of an `AWS::Serverless::WebSocketApi` is specified, AWS SAM generates `AWS::ApiGatewayV2::ApiMapping` CloudFormation resources, one for each base path specified.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::ApiGatewayV2::ApiMapping` | `{{<websocketapi‑LogicalId>}}{{<basepath>}}ApiMapping` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

`{{<basepath>}}` is the base path value. For example, if you specify `v1` as a base path, the `LogicalId` is `{{MyWebSocketApi}}v1ApiMapping`.

### Route53 property is specified

When the `Route53` property of the `Domain` property of an `AWS::Serverless::WebSocketApi` is specified, AWS SAM generates an `AWS::Route53::RecordSetGroup` CloudFormation resource.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::Route53::RecordSetGroup` | `RecordSetGroup{{<sha>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

`{{<sha>}}` is a unique hash value that is generated when the stack is created. For example: `RecordSetGroup{{926eeb5ff1}}`.

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-websocketapi-websocketapidomainconfiguration.html

```yaml
Domain:
  DomainName: ws.example.com
  CertificateArn: arn:aws:acm:us-east-1:123456789012:certificate/example
  EndpointConfiguration: REGIONAL
  Route53:
    HostedZoneId: Z1PA6795UKMFR9
  BasePath:
    - v1
    - v2
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-websocketapi.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-websocketapi.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-websocketapi-websocketapidomainconfiguration.html (retrieved 2026-12-24): it sets `DomainName`, `BasePath` and `Route53`, scenarios on this page.
- Omitted: the Topics link list (page navigation).
- The `{{...}}` values in the text and tables are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values.

## Related

- [template-specification](./README.md)
- [Generated CloudFormation resources for AWS SAM](./sam-specification-generated-resources.md)
- [Resource attributes supported by AWS SAM](./sam-specification-resource-attributes.md)
