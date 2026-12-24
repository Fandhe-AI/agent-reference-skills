---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-apidefinition.html
---

# ApiDefinition

## Signature / Usage

An OpenAPI document defining the API.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 3 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
  Bucket: String
  Key: String
  Version: String
```

### Examples

#### Definition Uri example

API Definition example

##### YAML

```yaml
DefinitionUri:
  Bucket: amzn-s3-demo-bucket-name
  Key: mykey-name
  Version: 121212
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Bucket` | String | Yes | — | The name of the Amazon S3 bucket where the OpenAPI file is stored.<br>*CloudFormation compatibility*: This property is passed directly to the [`Bucket`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apigateway-restapi-s3location.html#cfn-apigateway-restapi-s3location-bucket) property of the `AWS::ApiGateway::RestApi` `S3Location` data type. |
| `Key` | String | Yes | — | The Amazon S3 key of the OpenAPI file.<br>*CloudFormation compatibility*: This property is passed directly to the [`Key`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apigateway-restapi-s3location.html#cfn-apigateway-restapi-s3location-key) property of the `AWS::ApiGateway::RestApi` `S3Location` data type. |
| `Version` | String | No | — | For versioned objects, the version of the OpenAPI file.<br>*CloudFormation compatibility*: This property is passed directly to the [`Version`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-apigateway-restapi-s3location.html#cfn-apigateway-restapi-s3location-version) property of the `AWS::ApiGateway::RestApi` `S3Location` data type. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-apidefinition.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-apidefinition.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 3 placeholder values in the code on this page in double curly braces (for example `{{String}}`); only the braces were removed, leaving the values unchanged.

## Related

- [resources-api](./README.md)
