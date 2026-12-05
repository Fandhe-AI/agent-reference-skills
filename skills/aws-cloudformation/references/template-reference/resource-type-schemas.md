---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/resource-type-schemas.html
---

# CloudFormation resource provider schemas

In addition to the resource specification, CloudFormation makes available the resource provider schemas for the AWS resources by Region. Each resource provider schema is a JSON-formatted text file that defines the properties and attributes of a specific resource.

For each Region, CloudFormation offers a zip file containing the individual schema files for each resource available in that Region. To download the resource provider schemas for a specific Region, see the following table. You can also view a resource's provider schema using the [CloudFormation registry](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry.html).

## Signature / Usage

Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/cfn-resource-specification.html

```json
    "AWS::KMS::Key": {
      "Attributes": {
        "Arn": {
          "PrimitiveType": "String"
        }
      },
      "Documentation": "http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-kms-key.html",
      "Properties": {
        "Description": {
          "Documentation": "http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-kms-key.html#cfn-kms-key-description",
          "PrimitiveType": "String",
          "Required": false,
          "UpdateType": "Mutable"
        },
        "EnableKeyRotation": {
          "Documentation": "http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-kms-key.html#cfn-kms-key-enablekeyrotation",
          "PrimitiveType": "Boolean",
          "Required": false,
          "UpdateType": "Mutable"
        },
        "Enabled": {
          "Documentation": "http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-kms-key.html#cfn-kms-key-enabled",
          "PrimitiveType": "Boolean",
          "Required": false,
          "UpdateType": "Mutable"
        },
        "KeyPolicy": {
          "Documentation": "http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-kms-key.html#cfn-kms-key-keypolicy",
          "PrimitiveType": "Json",
          "Required": true,
          "UpdateType": "Mutable"
        },
        "KeyUsage": {
          "Documentation": "http://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-kms-key.html#cfn-kms-key-keyusage",
          "PrimitiveType": "String",
          "Required": false,
          "UpdateType": "Immutable"
        }
      }
    }
```

## Options / Props

Resource availability may vary by Region. To check the availability of a resource in a given Region, refer to the resource provider schemas for that Region.

To learn more about resource provider schemas, including schema format and definitions, see [Resource provider schema](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html) in the *CloudFormation Command Line Interface User Guide*.

The following table lists the available resource provider schemas for the AWS resources by Region

|  Region name  |  Region resource provider schema files  |
| --- | --- |
| US East (Ohio) | [`us-east-2`](https://schema.cloudformation.us-east-2.amazonaws.com/CloudformationSchema.zip) |
| US East (N. Virginia) | [`us-east-1`](https://schema.cloudformation.us-east-1.amazonaws.com/CloudformationSchema.zip) |
| US West (N. California) | [`us-west-1`](https://schema.cloudformation.us-west-1.amazonaws.com/CloudformationSchema.zip) |
| US West (Oregon) | [`us-west-2`](https://schema.cloudformation.us-west-2.amazonaws.com/CloudformationSchema.zip) |
| Africa (Cape Town) | [`af-south-1`](https://schema.cloudformation.af-south-1.amazonaws.com/CloudformationSchema.zip) |
| Asia Pacific (Hong Kong) | [`ap-east-1`](https://schema.cloudformation.ap-east-1.amazonaws.com/CloudformationSchema.zip) |
| Asia Pacific (Hyderabad) | [`ap-south-2`](https://schema.cloudformation.ap-south-2.amazonaws.com/CloudformationSchema.zip) |
| Asia Pacific (Jakarta) | [`ap-southeast-3`](https://schema.cloudformation.ap-southeast-3.amazonaws.com/CloudformationSchema.zip) |
| Asia Pacific (Malaysia) | [`ap-southeast-5`](https://schema.cloudformation.ap-southeast-5.amazonaws.com/CloudformationSchema.zip) |
| Asia Pacific (Melbourne) | [`ap-southeast-4`](https://schema.cloudformation.ap-southeast-4.amazonaws.com/CloudformationSchema.zip) |
| Asia Pacific (Taipei) | [`ap-east-2`](https://schema.cloudformation.ap-east-2.amazonaws.com/CloudformationSchema.zip) |
| Asia Pacific (Thailand) | [`ap-southeast-7`](https://schema.cloudformation.ap-southeast-7.amazonaws.com/CloudformationSchema.zip) |
| Asia Pacific (Mumbai) | [`ap-south-1`](https://schema.cloudformation.ap-south-1.amazonaws.com/CloudformationSchema.zip) |
| Asia Pacific (Osaka) | [`ap-northeast-3`](https://schema.cloudformation.ap-northeast-3.amazonaws.com/CloudformationSchema.zip) |
| Asia Pacific (Seoul) | [`ap-northeast-2`](https://schema.cloudformation.ap-northeast-2.amazonaws.com/CloudformationSchema.zip) |
| Asia Pacific (Singapore) | [`ap-southeast-1`](https://schema.cloudformation.ap-southeast-1.amazonaws.com/CloudformationSchema.zip) |
| Asia Pacific (Sydney) | [`ap-southeast-2`](https://schema.cloudformation.ap-southeast-2.amazonaws.com/CloudformationSchema.zip) |
| Asia Pacific (Tokyo) | [`ap-northeast-1`](https://schema.cloudformation.ap-northeast-1.amazonaws.com/CloudformationSchema.zip) |
| Canada (Central) | [`ca-central-1`](https://schema.cloudformation.ca-central-1.amazonaws.com/CloudformationSchema.zip) |
| Canada West (Calgary) | [`ca-west-1`](https://schema.cloudformation.ca-west-1.amazonaws.com/CloudformationSchema.zip) |
| China (Beijing) | [`cn-north-1`](https://schema.cloudformation.cn-north-1.amazonaws.com.cn/CloudformationSchema.zip) |
| China (Ningxia) | [`cn-northwest-1`](https://schema.cloudformation.cn-northwest-1.amazonaws.com.cn/CloudformationSchema.zip) |
| Europe (Frankfurt) | [`eu-central-1`](https://schema.cloudformation.eu-central-1.amazonaws.com/CloudformationSchema.zip) |
| Europe (Ireland) | [`eu-west-1`](https://schema.cloudformation.eu-west-1.amazonaws.com/CloudformationSchema.zip) |
| Europe (London) | [`eu-west-2`](https://schema.cloudformation.eu-west-2.amazonaws.com/CloudformationSchema.zip) |
| Europe (Milan) | [`eu-south-1`](https://schema.cloudformation.eu-south-1.amazonaws.com/CloudformationSchema.zip) |
| Europe (Paris) | [`eu-west-3`](https://schema.cloudformation.eu-west-3.amazonaws.com/CloudformationSchema.zip) |
| Europe (Spain) | [`eu-south-2`](https://schema.cloudformation.eu-south-2.amazonaws.com/CloudformationSchema.zip) |
| Europe (Stockholm) | [`eu-north-1`](https://schema.cloudformation.eu-north-1.amazonaws.com/CloudformationSchema.zip) |
| Europe (Zurich) | [`eu-central-2`](https://schema.cloudformation.eu-central-2.amazonaws.com/CloudformationSchema.zip) |
| Israel (Tel Aviv) | [`il-central-1`](https://schema.cloudformation.il-central-1.amazonaws.com/CloudformationSchema.zip) |
| Middle East (Bahrain) | [`me-south-1`](https://schema.cloudformation.me-south-1.amazonaws.com/CloudformationSchema.zip) |
| Middle East (UAE) | [`me-central-1`](https://schema.cloudformation.me-central-1.amazonaws.com/CloudformationSchema.zip) |
| Mexico (Central) | [`mx-central-1`](https://schema.cloudformation.mx-central-1.amazonaws.com/CloudformationSchema.zip) |
| South America (São Paulo) | [`sa-east-1`](https://schema.cloudformation.sa-east-1.amazonaws.com/CloudformationSchema.zip) |
| AWS GovCloud (US-East) | [`us-gov-east-1`](https://schema.cloudformation.us-gov-east-1.amazonaws.com/CloudformationSchema.zip) |
| AWS GovCloud (US-West) | [`us-gov-west-1`](https://schema.cloudformation.us-gov-west-1.amazonaws.com/CloudformationSchema.zip) |

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/resource-type-schemas.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/resource-type-schemas.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-25)
- Snippet taken from https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/cfn-resource-specification.html (retrieved 2026-12-02): the `AWS::KMS::Key` resource specification entry, borrowed because this page has no code and starts from "In addition to the resource specification", so the entry illustrates the kind of resource definition that the provider schemas accompany.

## Related

- [template-reference](./README.md)
- [CloudFormation resource specification](./cfn-resource-specification.md)
