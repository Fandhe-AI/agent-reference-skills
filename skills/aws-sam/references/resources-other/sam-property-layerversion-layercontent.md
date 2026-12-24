---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-layerversion-layercontent.html
---

# LayerContent

## Signature / Usage

A ZIP archive that contains the contents of an [Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html).

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 4 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
  Bucket: String
  Key: String
  StorageMode: String
  Version: String
```

### Examples

#### LayerContent

Layer Content example

##### YAML

Adapted (not in the official docs): the top-level key `LayerContent` is replaced with the property name `ContentUri`.

```yaml
ContentUri:
  Bucket: amzn-s3-demo-bucket-name
  Key: mykey-name
  Version: 121212
```

#### Self-managed Amazon S3 code storage

The following `LayerContent` references the layer archive from your own Amazon S3 bucket instead of copying it to Lambda-managed storage.

##### YAML

Adapted (not in the official docs): the top-level key `LayerContent` is replaced with the property name `ContentUri`.

```yaml
ContentUri:
  Bucket: amzn-s3-demo-bucket-name
  Key: mykey-name
  Version: 121212
  StorageMode: REFERENCE
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Bucket` | String | Yes | — | The Amazon S3 bucket of the layer archive.<br>*CloudFormation compatibility*: This property is passed directly to the [`S3Bucket`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-lambda-layerversion-content.html#cfn-lambda-layerversion-content-s3bucket) property of the `AWS::Lambda::LayerVersion` `Content` data type. |
| `Key` | String | Yes | — | The Amazon S3 key of the layer archive.<br>*CloudFormation compatibility*: This property is passed directly to the [`S3Key`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-lambda-layerversion-content.html#cfn-lambda-layerversion-content-s3key) property of the `AWS::Lambda::LayerVersion` `Content` data type. |
| `StorageMode` | String | No | `COPY` | Controls how Lambda stores the layer archive.<br>- `COPY` – Lambda uploads a copy of your layer archive to Lambda-managed storage. You can delete the Amazon S3 object after Lambda creates the layer version.<br>- `REFERENCE` – Lambda references the layer archive from your Amazon S3 bucket and doesn't store a copy. The object must remain in place, and Lambda must keep access to it, for the lifetime of the layer version.<br>To use `REFERENCE`, enable versioning on your Amazon S3 bucket and grant the Lambda service principal access to the object. For more information, see [Self-managed Amazon S3 code storage](https://docs.aws.amazon.com/lambda/latest/dg/configuration-self-managed-storage.html) in the *AWS Lambda Developer Guide*.<br>*Valid values*: `COPY` \| `REFERENCE`<br>*CloudFormation compatibility*: This property is passed directly to the [`S3ObjectStorageMode`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-lambda-layerversion-content.html#cfn-lambda-layerversion-content-s3objectstoragemode) property of the `AWS::Lambda::LayerVersion` `Content` data type. |
| `Version` | String | No | — | For versioned objects, the version of the layer archive object to use.<br>*CloudFormation compatibility*: This property is passed directly to the [`S3ObjectVersion`](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-properties-lambda-layerversion-content.html#cfn-lambda-layerversion-content-s3objectversion) property of the `AWS::Lambda::LayerVersion` `Content` data type. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-layerversion-layercontent.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-layerversion-layercontent.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 4 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Adapted (not in the official docs): the source says "LayerContent:"; https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-layerversion.html (retrieved 2026-12-24) shows that the resource property that takes a LayerContent object is `ContentUri`. The top-level key of both examples was changed.

## Related

- [resources-other](./README.md)
