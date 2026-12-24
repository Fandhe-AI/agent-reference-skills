---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-function-runtime.html
---

# Runtime

## Signature / Usage

The runtime of your pipeline resolver or function. Specifies the name and version to use.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
Name: String
Version: String
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Name` | String | Yes | — | The name of the runtime to use. Currently, the only allowed value is `APPSYNC_JS`.<br>*CloudFormation compatibility*: This property is passed directly to the [`Name`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-functionconfiguration-appsyncruntime.html#cfn-appsync-functionconfiguration-appsyncruntime-name) property of an `AWS::AppSync::FunctionConfiguration AppSyncRuntime` object. |
| `Version` | String | Yes | — | The version of the runtime to use. Currently, the only allowed version is `1.0.0`.<br>*CloudFormation compatibility*: This property is passed directly to the [`RuntimeVersion`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-appsync-functionconfiguration-appsyncruntime.html#cfn-appsync-functionconfiguration-appsyncruntime-runtimeversion) property of an `AWS::AppSync::FunctionConfiguration AppSyncRuntime` object. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-function-runtime.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-graphqlapi-function-runtime.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Adapted from the official docs: the source Markdown twin wraps 2 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [resources-graphqlapi](./README.md)
- [AWS::Serverless::GraphQLApi](./sam-resource-graphqlapi.md)
- [Function](./sam-property-graphqlapi-function.md)
