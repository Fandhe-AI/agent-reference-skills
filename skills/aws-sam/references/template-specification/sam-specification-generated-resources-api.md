---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-api.html
---

# CloudFormation resources generated when AWS::Serverless::Api is specified

## Signature / Usage

When an `AWS::Serverless::Api` is specified, AWS Serverless Application Model (AWS SAM) always generates an `AWS::ApiGateway::RestApi` base CloudFormation resource. In addition, it also always generates an `AWS::ApiGateway::Stage` and an `AWS::ApiGateway::Deployment` resource.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::ApiGateway::RestApi` | `{{<api‑LogicalId>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |
| `AWS::ApiGateway::Stage` | `{{<api‑LogicalId>}}{{<stage‑name>}}Stage` | `{{<api‑LogicalId>}}.Stage` |
| `AWS::ApiGateway::Deployment` | `{{<api‑LogicalId>}}Deployment{{<sha>}}` | `{{<api‑LogicalId>}}.Deployment` |

`{{<stage‑name>}}` is the string that the `StageName` property is set to. For example, if you set `StageName` to `Gamma`, the `LogicalId` is `{{MyRestApiGamma}}Stage`.

`{{<sha>}}` is a unique hash value that is generated when the stack is created. For example, `{{MyRestApi}}Deployment{{926eeb5ff1}}`.

In addition to these CloudFormation resources, when `AWS::Serverless::Api` is specified, AWS SAM generates additional CloudFormation resources for the following scenarios.

### DomainName property is specified

When the `DomainName` property of the `Domain` property of an `AWS::Serverless::Api` is specified, AWS SAM generates the `AWS::ApiGateway::DomainName` CloudFormation resource.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::ApiGateway::DomainName` | `ApiGatewayDomainName{{<sha>}}` | `{{<api‑LogicalId>}}.DomainName` |

`{{<sha>}}` is a unique hash value that is generated when the stack is created. For example: `ApiGatewayDomainName{{926eeb5ff1}}`.

### UsagePlan property is specified

When the `UsagePlan` property of the `Auth` property of an `AWS::Serverless::Api` is specified, AWS SAM generates the following CloudFormation resources: `AWS::ApiGateway::UsagePlan`, `AWS::ApiGateway::UsagePlanKey`, and `AWS::ApiGateway::ApiKey`.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::ApiGateway::UsagePlan` | `{{<api‑LogicalId>}}UsagePlan` | `{{<api‑LogicalId>}}.UsagePlan` |
| `AWS::ApiGateway::UsagePlanKey` | `{{<api‑LogicalId>}}UsagePlanKey` | `{{<api‑LogicalId>}}.UsagePlanKey` |
| `AWS::ApiGateway::ApiKey` | `{{<api‑LogicalId>}}ApiKey` | `{{<api‑LogicalId>}}.ApiKey` |

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-domainconfiguration.html

```yaml
Domain:
  DomainName: www.example.com
  CertificateArn: arn-example
  EndpointConfiguration: EDGE
  Route53:
    HostedZoneId: Z1PA6795UKMFR9
  BasePath:
    - foo
    - bar
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-api.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-api.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-domainconfiguration.html (retrieved 2026-12-24): it sets the `DomainName` property of the `Domain` property, one of the scenarios on this page.
- Omitted: the Topics link list (page navigation).
- The `{{...}}` values in the text and tables are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values.

## Related

- [template-specification](./README.md)
- [Generated CloudFormation resources for AWS SAM](./sam-specification-generated-resources.md)
- [Resource attributes supported by AWS SAM](./sam-specification-resource-attributes.md)
