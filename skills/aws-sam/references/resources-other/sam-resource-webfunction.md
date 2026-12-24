---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-webfunction.html
---

# AWS::Serverless::WebFunction

## Signature / Usage

Creates an AWS Lambda Web Function, which serves HTTP requests through a managed endpoint. Unlike a Lambda Event Function, which runs in response to invocations and events, a Web Function runs your web server and receives HTTP requests directly. From a single `AWS::Serverless::WebFunction`, AWS SAM generates the Web Function, an immutable revision that contains your code and configuration, and an endpoint that routes traffic to one or more revisions.

How your code receives requests depends on the runtime:
- Node.js – The HTTP server runs in your code and must listen on the host and port in the `AWS_LAMBDA_HTTP_ENDPOINT` environment variable. The runtime does not set `PORT`. By default, the runtime runs `index.js` at the root of the deployment package.
- Python – The HTTP server runs in the runtime and serves your Asynchronous Server Gateway Interface (ASGI) or Web Server Gateway Interface (WSGI) application. By default, the runtime serves the `app` object in `main.py` at the root of the deployment package.

Use [EntryPoint](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-webfunction.html#sam-webfunction-entrypoint) to change the default. For more information about each runtime, see [Lambda Web Function runtimes](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-runtimes.html) in the *AWS Lambda Developer Guide*.

> [!NOTE]
> When you deploy to AWS CloudFormation, AWS SAM transforms your AWS SAM resources into CloudFormation resources. For more information, see [Generated CloudFormation resources for AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources.html).

> [!IMPORTANT]
> The Amazon S3 bucket that holds your deployment package must meet the following requirements:
>
> - Versioning is enabled.
> - A bucket policy grants `lambda.amazonaws.com` the `s3:GetObject` and `s3:GetObjectVersion` permissions. We recommend that you scope the policy with an `ArnLike` condition on `aws:SourceArn` that matches the function's revisions, for example `arn:aws:lambda:us-east-1:111122223333:web-function/my-function/revision/*`.
> - If the object is encrypted with SSE-KMS, it uses a customer managed key whose key policy allows `lambda.amazonaws.com` to call `kms:Decrypt`. The AWS managed key for Amazon S3 (`aws/s3`) isn't supported, because you can't change its key policy.
>
> For an example bucket policy, see [Bucket policy for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/web-functions-code-s3.html#web-functions-code-s3-bucket-policy) in the *AWS Lambda Developer Guide*.
>
> If `CodeUri` is a local path, the AWS SAM CLI builds and uploads the code for you. For more information, see [Building and deploying Lambda Web Functions](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-deploy.html#deploying-webfunctions).

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 23 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
Type: AWS::Serverless::WebFunction
Properties:
  AuthType: String
  AutoDeploymentMode: String
  CodeUri: String | CodeUri
  EgressNetworkConnectorArn: String
  EndpointDescription: String
  EndpointName: String
  EndpointType: String
  EntryPoint: String
  EnvironmentVariables: Map
  ExecutionRoleArn: String
  FunctionName: String
  InlineCode: String
  KmsKeyArn: String
  LoggingConfig: Map
  MaxConcurrencyPerEnvironment: Integer
  ReplicaRegions: List | ReplicaRegions
  RevisionDescription: String
  RevisionWeights: RevisionWeights
  Runtime: String
  ScalingConfig: Map
  Tags: Map
  ThrottleConfig: Map
  Timeout: Integer
```

### Return Values

#### Ref

When the logical ID of this resource is provided to the `Ref` intrinsic function, it returns the ARN of the Web Function. Where you need the function name, use the value of `FunctionName` instead.

For more information about using the `Ref` function, see [`Ref`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/intrinsic-function-reference-ref.html) in the *AWS CloudFormation User Guide*.

#### Fn::GetAtt

`Fn::GetAtt` returns a value for a specified attribute of this type. The following are the available attributes and sample return values.

For more information about using `Fn::GetAtt`, see [`Fn::GetAtt`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/intrinsic-function-reference-getatt.html) in the *AWS CloudFormation User Guide*.

`FunctionArn`

The Amazon Resource Name (ARN) of the Web Function.

`State`

The current state of the Web Function.

`StateReason`

The reason for the current state of the Web Function.

`CreatedAt`

The time that the Web Function was created.

`UpdatedAt`

The time that the Web Function was last updated.

To reference the revision or endpoint that AWS SAM generates, use their logical IDs, `<resource-logical-id>Revision` and `<resource-logical-id>Endpoint`. For example, `!GetAtt MyWebFunctionEndpoint.DomainName` returns the domain name of the endpoint for a Web Function with the logical ID `MyWebFunction`. For more information, see [CloudFormation resources generated when AWS::Serverless::WebFunction is specified](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-webfunction.html).

### Examples

#### Basic Web Function

The following example creates a Web Function with an IAM-authorized endpoint in the stack's Region. AWS SAM generates the execution role, and the endpoint routes all traffic to the revision that this deployment creates.

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31

Resources:
  MyWebFunction:
    Type: AWS::Serverless::WebFunction
    Properties:
      Runtime: nodejs24.x
      AuthType: IamAuth
      CodeUri:
        Bucket: amzn-s3-demo-bucket
        Key: webfn.zip
        Version: object-version-id
      Timeout: 30

Outputs:
  EndpointUrl:
    Value: !Sub https://${MyWebFunctionEndpoint.DomainName}
```

#### Split traffic between two revisions

The following example disables automatic deployment and sends 90% of traffic to one existing revision and 10% to another. Both revisions must already exist.

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31

Resources:
  MyWebFunction:
    Type: AWS::Serverless::WebFunction
    Properties:
      Runtime: nodejs24.x
      AuthType: IamAuth
      CodeUri: s3://amzn-s3-demo-bucket/webfn-v2.zip
      AutoDeploymentMode: Disabled
      RevisionWeights:
        rev-abc123: 90
        rev-def456: 10
```

#### Multi-Region Web Function

The following example replicates the function to the US Regions except `us-west-1` and routes each request to the nearest Region. Because `RevisionWeights` is omitted, the endpoint routes all traffic to the revision created in this stack.

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31

Resources:
  MyWebFunction:
    Type: AWS::Serverless::WebFunction
    Properties:
      Runtime: nodejs24.x
      AuthType: IamAuth
      CodeUri:
        Bucket: amzn-s3-demo-bucket
        Key: webfn.zip
        Version: object-version-id
      EndpointName: prodmr
      EndpointType: MultiRegion
      AutoDeploymentMode: Disabled
      ReplicaRegions:
        IncludeRegions:
          - US
        ExcludeRegions:
          - us-west-1
```

#### Web Function with VPC egress

The following example creates a network connector for Web Functions and routes the function's outbound traffic through the connector's subnets and security groups.

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31

Resources:
  MyConnector:
    Type: AWS::Serverless::NetworkConnector
    Properties:
      ComputeTypes:
        - WebFunction
      VpcConfig:
        SubnetIds:
          - subnet-0abc123def4567890
          - subnet-0def456abc7890123
        SecurityGroupIds:
          - sg-0abc1234abcde0001
        NetworkProtocol: IPv4

  MyWebFunction:
    Type: AWS::Serverless::WebFunction
    Properties:
      Runtime: nodejs24.x
      AuthType: IamAuth
      CodeUri:
        Bucket: amzn-s3-demo-bucket
        Key: webfn.zip
        Version: object-version-id
      EgressNetworkConnectorArn: !GetAtt MyConnector.LatestVersionArn
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `AuthType` | String | Yes | — | How the endpoint authorizes requests.<br>- `IamAuth`: Lambda authorizes requests with Signature Version 4 and IAM. Callers need the `lambda:InvokeWebFunctionEndpoint` permission, granted through a resource-based policy on the function.<br>- `ApplicationManaged`: the endpoint is public. Your function must authorize every request itself.<br>*Valid values*: `IamAuth`, `ApplicationManaged`<br>*CloudFormation compatibility*: This property is passed directly to the [AuthType](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-webfunctionendpoint.html#cfn-lambda-webfunctionendpoint-authtype) property of an `AWS::Lambda::WebFunctionEndpoint` resource. |
| `AutoDeploymentMode` | String | No | `LatestRevision` | How the endpoint routes traffic across revisions.<br>- `LatestRevision`: sends 100% of traffic to the revision that this deployment creates.<br>- `Disabled`: routes traffic according to [RevisionWeights](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-webfunction.html#sam-webfunction-revisionweights).<br>Which values you can use, and whether `RevisionWeights` is required, depends on [EndpointType](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-webfunction.html#sam-webfunction-endpointtype):<br>- `HomeRegion`: use either value. With `Disabled`, `RevisionWeights` is required.<br>- `MultiRegion` or `PerRegion`: use `Disabled`. If you omit `RevisionWeights`, the endpoint routes 100% of traffic to the revision created in the same stack, so you can create the endpoint in a single deployment. Traffic doesn't move to revisions that later deployments create.<br>The value must resolve when AWS SAM transforms the template. A `Ref` to a parameter is supported. Other intrinsic functions are not supported.<br>*Valid values*: `LatestRevision`, `Disabled`<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `CodeUri` | String \| [CodeUri](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-webfunction-codeuri.html) | Yes | — | The location of the deployment package. Specify an `s3://bucket/key` URI or an object with `Bucket`, `Key`, and optional `Version` keys. For bucket requirements, see the note at the top of this page.<br>You can also specify a local path. The AWS SAM CLI uploads the code and replaces the path with its Amazon S3 location. For more information, see [Building and deploying Lambda Web Functions](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-deploy.html#deploying-webfunctions).<br>*CloudFormation compatibility*: This property is similar to the [BuildConfig.CodeConfig.S3Object](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-webfunctionrevision-s3object.html) property of an `AWS::Lambda::WebFunctionRevision` resource. AWS SAM converts an `s3://` URI into `Bucket`, `Key`, and `VersionId`. |
| `EgressNetworkConnectorArn` | String | No | — | The version-qualified ARN of a network connector that routes the function's outbound traffic through your VPC. The ARN must end in a version number, for example `arn:aws:lambda:us-east-1:123456789012:network-connector:my-connector:1`. To use the latest version of a connector in the same template, specify `!GetAtt MyConnector.LatestVersionArn`. The connector's [ComputeTypes](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-networkconnector.html#sam-networkconnector-computetypes) must be `WebFunction`.<br>If you specify a literal string, AWS SAM checks that it's a version-qualified network connector ARN. Intrinsic functions are passed through and validated by the service. Changing this value creates a new revision.<br>*CloudFormation compatibility*: This property is passed directly to the [ServiceConfig.EgressNetworkConnectorArn](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-webfunctionrevision-serviceconfig.html) property of an `AWS::Lambda::WebFunctionRevision` resource. |
| `EndpointDescription` | String | No | — | A description of the endpoint.<br>*CloudFormation compatibility*: This property is passed directly to the [Description](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-webfunctionendpoint.html#cfn-lambda-webfunctionendpoint-description) property of an `AWS::Lambda::WebFunctionEndpoint` resource. |
| `EndpointName` | String | No | `prod` | The name of the endpoint. Changing the name replaces the endpoint. Changing `EndpointType` also replaces the endpoint, so change `EndpointName` at the same time. CloudFormation can't replace a custom-named resource without a new name.<br>*CloudFormation compatibility*: This property is passed directly to the [EndpointName](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-webfunctionendpoint.html#cfn-lambda-webfunctionendpoint-endpointname) property of an `AWS::Lambda::WebFunctionEndpoint` resource. |
| `EndpointType` | String | No | `HomeRegion` | Where the endpoint serves traffic.<br>- `HomeRegion`: serves from the stack's Region.<br>- `MultiRegion`: replicates the function to the Regions in [ReplicaRegions](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-webfunction.html#sam-webfunction-replicaregions) and routes each request to the nearest Region.<br>- `PerRegion`: exposes a separate endpoint in each replica Region.<br>`MultiRegion` and `PerRegion` require `AutoDeploymentMode: Disabled`.<br>*Valid values*: `HomeRegion`, `MultiRegion`, `PerRegion`<br>*CloudFormation compatibility*: This property is passed directly to the [EndpointType](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-webfunctionendpoint.html#cfn-lambda-webfunctionendpoint-endpointtype) property of an `AWS::Lambda::WebFunctionEndpoint` resource. |
| `EntryPoint` | String | No | The default entry point of the runtime | `EntryPoint` specifies the entry point of your application. AWS SAM passes it to the runtime in a reserved environment variable that depends on the runtime:<br>- Node.js (`nodejs*`) – The file that the runtime runs, relative to the root of the deployment package. AWS SAM passes it in `AWS_LAMBDA_NODEJS_ENTRYPOINT`. The default is `index.js`.<br>- Python (`python*`) – The application object that the runtime imports and serves, in the form `[asgi:\|wsgi:]module:attribute`. AWS SAM passes it in `AWS_LAMBDA_PYTHON_ENTRYPOINT`. The default is `main:app`.<br>This property isn't supported for other runtimes. If `Runtime` is an intrinsic function that AWS SAM can't resolve, AWS SAM uses `AWS_LAMBDA_NODEJS_ENTRYPOINT`. To use this property with a Python runtime, specify `Runtime` as a literal value or a parameter reference.<br>You can't use this property when `EnvironmentVariables` is an intrinsic function.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `EnvironmentVariables` | Map | No | — | Key-value pairs to set as environment variables for the revision.<br>- Keys must start with a letter and contain only letters, numbers, and underscores.<br>- Values must be non-empty and at most 4,096 characters.<br>- AWS SAM converts number and Boolean values to strings.<br>*CloudFormation compatibility*: This property is passed directly to the [ServiceConfig.EnvironmentVariables](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-webfunctionrevision-serviceconfig.html#cfn-lambda-webfunctionrevision-serviceconfig-environmentvariables) property of an `AWS::Lambda::WebFunctionRevision` resource. |
| `ExecutionRoleArn` | String | No | — | The ARN of the IAM role that the function assumes when it runs. If you don't specify a role, AWS SAM creates one with the `AWSLambdaBasicExecutionRole` managed policy and a logical ID of `<resource-logical-id>Role`.<br>*CloudFormation compatibility*: This property is passed directly to the [ServiceConfig.ExecutionRoleArn](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-webfunctionrevision-serviceconfig.html#cfn-lambda-webfunctionrevision-serviceconfig-executionrolearn) property of an `AWS::Lambda::WebFunctionRevision` resource. |
| `FunctionName` | String | No | — | The name of the function. Function names must be unique within an account across all Regions. If you don't specify a name, AWS SAM generates one from the logical ID and the stack ID, at most 64 characters. Changing the name replaces the function, its revision, and its endpoint.<br>*CloudFormation compatibility*: This property is passed directly to the [FunctionName](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-webfunction.html#cfn-lambda-webfunction-functionname) property of an `AWS::Lambda::WebFunction` resource. The generated `AWS::Lambda::WebFunctionRevision` and `AWS::Lambda::WebFunctionEndpoint` resources use `Ref` to reference the function. |
| `InlineCode` | String | No | — | Not supported for `AWS::Serverless::WebFunction`. Use [CodeUri](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-webfunction.html#sam-webfunction-codeuri).<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `KmsKeyArn` | String | No | — | The ARN of the AWS KMS key used to encrypt the revision's environment variables.<br>*CloudFormation compatibility*: This property is passed directly to the [KmsKeyArn](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-webfunctionrevision.html#cfn-lambda-webfunctionrevision-kmskeyarn) property of an `AWS::Lambda::WebFunctionRevision` resource. |
| `LoggingConfig` | Map | No | — | The logging configuration for the revision, such as the log group and log levels.<br>*CloudFormation compatibility*: This property is passed directly to the [ServiceConfig.TelemetryConfig.LoggingConfig](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-webfunctionrevision-telemetryconfig.html#cfn-lambda-webfunctionrevision-telemetryconfig-loggingconfig) property of an `AWS::Lambda::WebFunctionRevision` resource. |
| `MaxConcurrencyPerEnvironment` | Integer | No | — | The maximum number of concurrent requests that each execution environment handles.<br>*CloudFormation compatibility*: This property is passed directly to the [ServiceConfig.MaxConcurrencyPerEnvironment](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-webfunctionrevision-serviceconfig.html#cfn-lambda-webfunctionrevision-serviceconfig-maxconcurrencyperenvironment) property of an `AWS::Lambda::WebFunctionRevision` resource. |
| `ReplicaRegions` | List \| [ReplicaRegions](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-webfunction-replicaregions.html) | No | — | The Regions to replicate the function to. Use this property with `MultiRegion` and `PerRegion` endpoints. Specify a list of Region codes and Region groups, or an object with `IncludeRegions` and optional `ExcludeRegions`.<br>*CloudFormation compatibility*: This property is similar to the [Regions](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-webfunctionendpoint.html#cfn-lambda-webfunctionendpoint-regions) property of an `AWS::Lambda::WebFunctionEndpoint` resource. AWS SAM expands Region groups and applies `ExcludeRegions` to produce the Region list. |
| `RevisionDescription` | String | No | — | A description of the revision that this deployment creates.<br>*CloudFormation compatibility*: This property is passed directly to the [Description](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-webfunctionrevision.html#cfn-lambda-webfunctionrevision-description) property of an `AWS::Lambda::WebFunctionRevision` resource. |
| `RevisionWeights` | [RevisionWeights](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-webfunction-revisionweights.html) | Conditional. Required when `AutoDeploymentMode` is `Disabled` and `EndpointType` is `HomeRegion`. | — | A map of revision IDs to traffic weights. Use this property when `AutoDeploymentMode` is `Disabled`. Specify up to two revisions. Each weight is an integer from 1 to 100, and the weights must add up to 100.<br>*CloudFormation compatibility*: This property is similar to the [RevisionWeights](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-webfunctionendpoint.html#cfn-lambda-webfunctionendpoint-revisionweights) property of an `AWS::Lambda::WebFunctionEndpoint` resource. AWS SAM converts the map into a list of `RevisionId` and `Weight` objects. |
| `Runtime` | String | Yes | — | The runtime for the function, for example `nodejs24.x` or `python3.15`.<br>*CloudFormation compatibility*: This property is passed directly to the [BuildConfig.RuntimeConfig.Runtime](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-webfunctionrevision-runtimeconfig.html#cfn-lambda-webfunctionrevision-runtimeconfig-runtime) property of an `AWS::Lambda::WebFunctionRevision` resource. |
| `ScalingConfig` | Map | No | — | The scaling configuration for the endpoint, such as the maximum number of execution environments.<br>*CloudFormation compatibility*: This property is passed directly to the [ScalingConfig](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-webfunctionendpoint.html#cfn-lambda-webfunctionendpoint-scalingconfig) property of an `AWS::Lambda::WebFunctionEndpoint` resource. |
| `Tags` | Map | No | — | A map of key-value pairs that specifies the tags added to the function and to the execution role that AWS SAM generates.<br>*CloudFormation compatibility*: This property is similar to the [Tags](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-webfunction.html#cfn-lambda-webfunction-tags) property of an `AWS::Lambda::WebFunction` resource. The `Tags` property in AWS SAM consists of key-value pairs (whereas in CloudFormation this property consists of a list of `Tag` objects). Also, AWS SAM automatically adds a `lambda:createdBy:SAM` tag to the function and to the default role that is generated for it. |
| `ThrottleConfig` | Map | No | — | The throttling configuration for the endpoint, such as the maximum request rate.<br>*CloudFormation compatibility*: This property is passed directly to the [ThrottleConfig](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-webfunctionendpoint.html#cfn-lambda-webfunctionendpoint-throttleconfig) property of an `AWS::Lambda::WebFunctionEndpoint` resource. |
| `Timeout` | Integer | No | `30` | The maximum time, in seconds, that the function can run per request. Valid values are from 3 to 900.<br>*CloudFormation compatibility*: This property is passed directly to the [ServiceConfig.TimeoutSeconds](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-webfunctionrevision-serviceconfig.html#cfn-lambda-webfunctionrevision-serviceconfig-timeoutseconds) property of an `AWS::Lambda::WebFunctionRevision` resource. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-webfunction.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-webfunction.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 26 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Double curly braces around 9 placeholder values in the description text (added by the Markdown twin) were removed to match the rendered page.
- Preview: https://docs.aws.amazon.com/lambda/latest/dg/web-functions-runtimes.html (retrieved 2026-12-24) states "The `python3.15` runtime is in **public preview**. Preview runtimes are not covered by the Lambda SLA or Technical Support, and should not be used for production workloads."
- The `KmsKeyArn` row says the key encrypts the revision's environment variables, while https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-webfunctionrevision.html (retrieved 2026-12-24) states that it is "used to encrypt the revision's code and environment variables."
- https://docs.aws.amazon.com/lambda/latest/dg/web-functions-networking.html (retrieved 2026-12-24) states "You can use egress network connectors only with `HomeRegion` endpoints. Lambda rejects attempts to route a `MultiRegion` or `PerRegion` endpoint to a revision that references an egress network connector."

## Related

- [resources-other](./README.md)
- [CodeUri](./sam-property-webfunction-codeuri.md)
- [ReplicaRegions](./sam-property-webfunction-replicaregions.md)
- [RevisionWeights](./sam-property-webfunction-revisionweights.md)
- [AWS::Serverless::NetworkConnector](./sam-resource-networkconnector.md)
- [CloudFormation resources generated when AWS::Serverless::WebFunction is specified](../template-specification/sam-specification-generated-resources-webfunction.md)
- [Introduction to deploying with AWS SAM](../deploy/using-sam-cli-deploy.md)
