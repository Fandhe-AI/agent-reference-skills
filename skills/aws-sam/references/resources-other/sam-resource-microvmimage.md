---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-microvmimage.html
---

# AWS::Serverless::MicrovmImage

## Signature / Usage

Creates a AWS Lambda MicroVM image from a code artifact stored in Amazon S3. You can also set [`CodeUri`](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-microvmimage.html#sam-microvmimage-codeuri) to local source code, and the AWS SAM CLI uploads it to Amazon S3 when you run `sam package` or `sam deploy`. A MicroVM image is a Firecracker snapshot built from a Dockerfile and application code, enabling sub-second startup for MicroVM instances.

> [!NOTE]
> When you deploy to AWS CloudFormation, AWS SAM transforms your AWS SAM resources into CloudFormation resources. For more information, see [Generated CloudFormation resources for AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources.html).

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 15 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
Type: AWS::Serverless::MicrovmImage
Properties:
  AdditionalOsCapabilities: List
  BaseImageArn: String
  BaseImageVersion: String
  BuildRoleArn: String
  CodeUri: String
  CpuConfigurations: List
  Description: String
  EgressNetworkConnectors: List
  EnvironmentVariables: Map
  Hooks: Hooks
  Logging: Logging
  Name: String
  PropagateTags: Boolean
  Resources: List
  Tags: Map
```

### Return Values

#### Ref

When the logical ID of this resource is provided to the `Ref` intrinsic function, it returns the ARN of the MicroVM image.

For more information about using the `Ref` function, see [`Ref`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/intrinsic-function-reference-ref.html) in the *AWS CloudFormation User Guide*.

#### Fn::GetAtt

`Fn::GetAtt` returns a value for a specified attribute of this type. The following are the available attributes and sample return values.

For more information about using `Fn::GetAtt`, see [`Fn::GetAtt`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/intrinsic-function-reference-getatt.html) in the *AWS CloudFormation User Guide*.

`CreatedAt`

The timestamp when the MicroVM image version was created.

`ImageArn`

The ARN of the MicroVM image.

`LatestActiveImageVersion`

The latest active version of the MicroVM image.

`LatestFailedImageVersion`

The latest failed version of the MicroVM image, if any.

`State`

The current state of the MicroVM image.

`UpdatedAt`

The timestamp when the MicroVM image version was last updated.

### Examples

#### Minimal MicroVM image

The following example creates a MicroVM image with only the required properties. AWS SAM automatically generates a build role.

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31

Resources:
  MyMicroVM:
    Type: AWS::Serverless::MicrovmImage
    Properties:
      Name: my-app
      CodeUri: s3://my-bucket/app.zip
      BaseImageArn: arn:aws:lambda:us-east-2:aws:microvm-image:al2023-1
      BaseImageVersion: "0"
```

#### Full MicroVM image configuration

The following example creates a MicroVM image with all available properties configured.

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31

Resources:
  MyMicroVM:
    Type: AWS::Serverless::MicrovmImage
    Properties:
      Name: my-app
      CodeUri: s3://my-bucket/app.zip
      BaseImageArn: arn:aws:lambda:us-east-2:aws:microvm-image:al2023-1
      BaseImageVersion: "0"
      Description: "Production MicroVM application"
      CpuConfigurations:
        - Architecture: ARM_64
      Resources:
        - MinimumMemoryInMiB: 1024
      AdditionalOsCapabilities:
        - ALL
      EgressNetworkConnectors:
        - arn:aws:lambda:us-east-2:aws:network-connector:aws-network-connector:INTERNET_EGRESS
      Hooks:
        Port: 9000
        MicrovmHooks:
          Run: ENABLED
          RunTimeoutInSeconds: 30
          Suspend: ENABLED
          Resume: ENABLED
        MicrovmImageHooks:
          Ready: ENABLED
          ReadyTimeoutInSeconds: 60
      EnvironmentVariables:
        LOG_LEVEL: info
        APP_ENV: production
      Logging:
        CloudWatch:
          LogGroup: /aws/lambda-microvms/my-app
      Tags:
        Environment: Production
        Team: Platform
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `AdditionalOsCapabilities` | List | No | — | Additional OS capabilities to grant to the MicroVM runtime environment. If you don't specify a value, the service grants no additional OS capabilities.<br>*Valid values*: `ALL`<br>*CloudFormation compatibility*: This property is passed directly to the [`AdditionalOsCapabilities`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-microvmimage.html#cfn-lambda-microvmimage-additionaloscapabilities) property of an `AWS::Lambda::MicrovmImage` resource. |
| `BaseImageArn` | String | Yes | — | The ARN of the base MicroVM image to build from.<br>*CloudFormation compatibility*: This property is passed directly to the [`BaseImageArn`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-microvmimage.html#cfn-lambda-microvmimage-baseimagearn) property of an `AWS::Lambda::MicrovmImage` resource. |
| `BaseImageVersion` | String | Yes | — | The version of the base MicroVM image to use.<br>*CloudFormation compatibility*: This property is passed directly to the [`BaseImageVersion`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-microvmimage.html#cfn-lambda-microvmimage-baseimageversion) property of an `AWS::Lambda::MicrovmImage` resource. |
| `BuildRoleArn` | String | No | — | The ARN of the IAM role that the MicroVM build service assumes to download your code artifact from Amazon S3 and write build logs.<br>*CloudFormation compatibility*: This property is similar to the [`BuildRoleArn`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-microvmimage.html#cfn-lambda-microvmimage-buildrolearn) property of an `AWS::Lambda::MicrovmImage` resource. This is required in CloudFormation but not in AWS SAM. If you don't specify a role, AWS SAM creates one with a logical ID of `<resource-logical-id>BuildRole`. If your code artifact is encrypted with a customer managed key in AWS KMS, you must provide your own role with the appropriate `kms:Decrypt` permission. |
| `CodeUri` | String | Yes | — | The code artifact containing the Dockerfile and application code. Accepted values include:<br>- The Amazon S3 URI of a .zip file. For example, `s3://amzn-s3-demo-bucket/app.zip`.<br>- The local path to a directory that has a Dockerfile at its root. For example, `./app`.<br>- The local path to a .zip file. For example, `./app.zip`.<br>If you provide a local path, use `sam package` or `sam deploy` to upload it. To learn more, see [How AWS SAM uploads local files at deployment](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/deploy-upload-local-files.html).<br>**Note**<br>When `CodeUri` is a local directory, the AWS SAM CLI zips and uploads everything in that directory, including files that your application doesn't need. Keep only the Dockerfile and your application code in the directory, for example in a dedicated `./app` subdirectory, or set `CodeUri` to a .zip file that you prepare.<br>*CloudFormation compatibility*: This property is transformed to the [`CodeArtifact`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-microvmimage.html#cfn-lambda-microvmimage-codeartifact) property of an `AWS::Lambda::MicrovmImage` resource. AWS SAM wraps the URI into the `CodeArtifact.Uri` structure. |
| `CpuConfigurations` | List | No | — | A list of [CpuConfiguration](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-microvmimage-cpuconfiguration.html) objects that specify the supported CPU architectures for the MicroVM. Valid values for `Architecture` are `ARM_64` and `X86_64`. If you don't specify a value, the service uses `ARM_64`.<br>*CloudFormation compatibility*: This property is passed directly to the [`CpuConfigurations`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-microvmimage.html#cfn-lambda-microvmimage-cpuconfigurations) property of an `AWS::Lambda::MicrovmImage` resource. |
| `Description` | String | No | — | A description of the MicroVM image.<br>*CloudFormation compatibility*: This property is passed directly to the [`Description`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-microvmimage.html#cfn-lambda-microvmimage-description) property of an `AWS::Lambda::MicrovmImage` resource. |
| `EgressNetworkConnectors` | List | No | — | The list of egress network connector ARNs available to the MicroVM at runtime.<br>*CloudFormation compatibility*: This property is passed directly to the [`EgressNetworkConnectors`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-microvmimage.html#cfn-lambda-microvmimage-egressnetworkconnectors) property of an `AWS::Lambda::MicrovmImage` resource. |
| `EnvironmentVariables` | Map | No | — | Environment variables set in the MicroVM runtime environment.<br>*CloudFormation compatibility*: This property is similar to the [`EnvironmentVariables`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-microvmimage.html#cfn-lambda-microvmimage-environmentvariables) property of an `AWS::Lambda::MicrovmImage` resource. In AWS SAM, specify as a map (for example, `KEY: value`). AWS SAM converts to the CloudFormation array format `[{Key: KEY, Value: value}]`. |
| `Hooks` | [Hooks](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-microvmimage-hooks.html) | No | — | Lifecycle hook configuration for MicroVMs and MicroVM images.<br>*CloudFormation compatibility*: This property is passed directly to the [`Hooks`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-microvmimage.html#cfn-lambda-microvmimage-hooks) property of an `AWS::Lambda::MicrovmImage` resource. |
| `Logging` | [Logging](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-microvmimage-logging.html) | No | — | Configuration for MicroVM logging output. Specify exactly one: `CloudWatch` to enable CloudWatch logging, or `Disabled` to turn off logging.<br>*CloudFormation compatibility*: This property is passed directly to the [`Logging`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-microvmimage.html#cfn-lambda-microvmimage-logging) property of an `AWS::Lambda::MicrovmImage` resource. |
| `Name` | String | Yes | — | The name of the MicroVM image.<br>*CloudFormation compatibility*: This property is passed directly to the [`Name`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-microvmimage.html#cfn-lambda-microvmimage-name) property of an `AWS::Lambda::MicrovmImage` resource. |
| `PropagateTags` | Boolean | No | `False` | Specifies whether to pass tags from the `Tags` property to generated resources, such as the auto-generated build role.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `Resources` | List | No | — | A list of [Resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-properties-lambda-microvmimage-resources.html) objects that specify the resource requirements for the MicroVM.<br>*CloudFormation compatibility*: This property is passed directly to the [`Resources`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-microvmimage.html#cfn-lambda-microvmimage-resources) property of an `AWS::Lambda::MicrovmImage` resource. |
| `Tags` | Map | No | — | A map of key-value pairs that specifies the tags added to this MicroVM image.<br>*CloudFormation compatibility*: This property is similar to the [`Tags`](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-microvmimage.html#cfn-lambda-microvmimage-tags) property of an `AWS::Lambda::MicrovmImage` resource. The `Tags` property in AWS SAM consists of key-value pairs (whereas in CloudFormation this property consists of a list of `Tag` objects). Also, AWS SAM automatically adds a `lambda:createdBy:SAM` tag to this MicroVM image, and to the default roles that are generated for it. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-microvmimage.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-microvmimage.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Callout labels in "Properties" were restored from the rendered page (the Markdown twin dropped them).
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 15 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Double curly braces around 1 placeholder value in the description text (added by the Markdown twin) were removed to match the rendered page.
- The `EgressNetworkConnectors` row describes the connectors available to the MicroVM "at runtime", while https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-microvmimage.html (retrieved 2026-12-24) describes "The list of egress network connectors available to the MicroVM at image build time." and marks the property `Required: Yes`.
- The examples set `BaseImageVersion: "0"`. https://docs.aws.amazon.com/lambda/latest/dg/microvms-images.html (retrieved 2026-12-24) states "Base image versions follow a deprecation lifecycle:", including "**`EXPIRED`** – Cannot build or run. Rebuild your image on a supported version.", and "`x86_64` is supported starting with base image version 3."

## Related

- [resources-other](./README.md)
- [CloudFormation resources generated when AWS::Serverless::MicrovmImage is specified](../template-specification/sam-specification-generated-resources-microvmimage.md)
- [How AWS SAM uploads local files at deployment](../deploy/deploy-upload-local-files.md)
