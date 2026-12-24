---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-layerversion.html
---

# AWS::Serverless::LayerVersion

## Signature / Usage

Creates a Lambda LayerVersion that contains library or runtime code needed by a Lambda Event Function.

The [AWS::Serverless::LayerVersion](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-layerversion.html) resource also supports the `Metadata` resource attribute, so you can instruct AWS SAM to build layers included in your application. For more information about building layers, see [Building Lambda layers in AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/building-layers.html).

**Important Note**: Since the release of the [UpdateReplacePolicy](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-attribute-updatereplacepolicy.html) resource attribute in CloudFormation, [AWS::Lambda::LayerVersion](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-layerversion.html) (recommended) offers the same benefits as [AWS::Serverless::LayerVersion](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-layerversion.html).

When a Serverless LayerVersion is transformed, SAM also transforms the logical id of the resource so that old LayerVersions are not automatically deleted by CloudFormation when the resource is updated.

> [!NOTE]
> When you deploy to AWS CloudFormation, AWS SAM transforms your AWS SAM resources into CloudFormation resources. For more information, see [Generated CloudFormation resources for AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources.html).

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 8 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
Type: AWS::Serverless::LayerVersion
Properties:
  CompatibleArchitectures: List
  CompatibleRuntimes: List
  ContentUri: String | LayerContent
  Description: String
  LayerName: String
  LicenseInfo: String
  PublishLambdaVersion: Boolean
  RetentionPolicy: String
```

### Return Values

#### Ref

When the logical ID of this resource is provided to the `Ref` intrinsic function, it returns the resource ARN of the underlying Lambda LayerVersion.

For more information about using the `Ref` function, see [`Ref`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/intrinsic-function-reference-ref.html) in the *AWS CloudFormation User Guide*.

### Examples

#### LayerVersionExample

Example of a LayerVersion

##### YAML

```yaml
Properties:
  LayerName: MyLayer
  Description: Layer description
  ContentUri: 's3://sam-s3-demo-bucket/my-layer.zip'
  CompatibleRuntimes:
    - nodejs10.x
    - nodejs12.x
  LicenseInfo: 'Available under the MIT-0 license.'
  RetentionPolicy: Retain
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `CompatibleArchitectures` | List | No | `x86_64` | Specifies the supported instruction set architectures for the layer version.<br>For more information about this property, see [Lambda instruction set architectures](https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html) in the *AWS Lambda Developer Guide*.<br>*Valid values*: `x86_64`, `arm64`<br>*CloudFormation compatibility*: This property is passed directly to the [`CompatibleArchitectures`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-layerversion.html#cfn-lambda-layerversion-compatiblearchitectures) property of an `AWS::Lambda::LayerVersion` resource. |
| `CompatibleRuntimes` | List | No | — | List of runtimes compatible with this LayerVersion.<br>*CloudFormation compatibility*: This property is passed directly to the [`CompatibleRuntimes`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-layerversion.html#cfn-lambda-layerversion-compatibleruntimes) property of an `AWS::Lambda::LayerVersion` resource. |
| `ContentUri` | String \| [LayerContent](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-layerversion-layercontent.html) | Yes | — | Amazon S3 Uri, path to local folder, or LayerContent object of the layer code.<br>If an Amazon S3 Uri or LayerContent object is provided, The Amazon S3 object referenced must be a valid ZIP archive that contains the contents of an [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html).<br>If a path to a local folder is provided, for the content to be transformed properly the template must go through the workflow that includes [sam build](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-build.html) followed by either [sam deploy](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-deploy.html) or [sam package](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-package.html). By default, relative paths are resolved with respect to the AWS SAM template's location.<br>*CloudFormation compatibility*: This property is similar to the [`Content`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-layerversion.html#cfn-lambda-layerversion-content) property of an `AWS::Lambda::LayerVersion` resource. The nested Amazon S3 properties are named differently. |
| `Description` | String | No | — | Description of this layer.<br>*CloudFormation compatibility*: This property is passed directly to the [`Description`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-layerversion.html#cfn-lambda-layerversion-description) property of an `AWS::Lambda::LayerVersion` resource. |
| `LayerName` | String | No | Resource logical id | The name or Amazon Resource Name (ARN) of the layer.<br>*CloudFormation compatibility*: This property is similar to the [`LayerName`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-layerversion.html#cfn-lambda-layerversion-layername) property of an `AWS::Lambda::LayerVersion` resource. If you don't specify a name, the logical id of the resource will be used as the name. |
| `LicenseInfo` | String | No | — | Information about the license for this LayerVersion.<br>*CloudFormation compatibility*: This property is passed directly to the [`LicenseInfo`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-lambda-layerversion.html#cfn-lambda-layerversion-licenseinfo) property of an `AWS::Lambda::LayerVersion` resource. |
| `PublishLambdaVersion` | Boolean | No | — | An opt-in property that creates a new Lambda version whenever there is a change in the referenced `LayerVersion` resource. When enabled with `AutoPublishAlias` and `AutoPublishAliasAllProperties` in the connected Lambda function, there will be a new Lambda version created for every change made to the `LayerVersion` resource.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `RetentionPolicy` | String | No | — | This property specifies whether old versions of your `LayerVersion` are retained or deleted when you delete a resource. If you need to retain old versions of your `LayerVersion` when updating or replacing a resource, you must have the `UpdateReplacePolicy` attribute enabled. For information on doing this, refer to [`UpdateReplacePolicy` attribute](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-attribute-updatereplacepolicy.html) in the *AWS CloudFormation User Guide*.<br>*Valid values*: `Retain` or `Delete`<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent.<br>*Additional notes*: When you specify `Retain`, AWS SAM adds a [Resource attributes supported by AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-resource-attributes.html) of `DeletionPolicy: Retain` to the transformed `AWS::Lambda::LayerVersion` resource. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-layerversion.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-layerversion.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 8 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| Node.js 10 |  nodejs10.x  | Amazon Linux 2 |  Jul 30, 2021  |  Jul 30, 2021  |  Feb 14, 2022  |" and "| Node.js 12 |  nodejs12.x  | Amazon Linux 2 |  Mar 31, 2023  |  Mar 31, 2023  |  Apr 30, 2023  |" in its "Deprecated runtimes" table; `nodejs10.x` and `nodejs12.x` are listed in an example on this page.

## Related

- [resources-other](./README.md)
- [LayerContent](./sam-property-layerversion-layercontent.md)
- [CloudFormation resources generated when AWS::Serverless::LayerVersion is specified](../template-specification/sam-specification-generated-resources-layerversion.md)
- [Building Lambda layers in AWS SAM](../develop/building-layers.md)
