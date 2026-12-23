---
source: https://docs.aws.amazon.com/lambda/latest/dg/layers-cfn.html
---

# Using AWS CloudFormation with layers

## Signature / Usage

You can use CloudFormation to create a layer, publish a layer version of the layer, and add the layer version to your Event Function. We recommend that you define the layer with the `AWS::Lambda::Layer` resource type, so that you can add a description and tags and use tag-based policies. The following example template creates a layer named `my-layer` with a tag, publishes a layer version of that layer, and adds the layer version to an Event Function with the **Layers** property.

In this example, the template specifies the Amazon Resource Name (ARN) of an existing IAM [execution role](https://docs.aws.amazon.com/lambda/latest/dg/lambda-intro-execution-role.html). You can also create a new execution role in the template using the CloudFormation [AWS::IAM::Role](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-resource-iam-role.html) resource. For the permissions to create layers and use layer versions, see [Controlling access to Lambda layers](https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html).

```yaml
---
Description: CloudFormation template for a Lambda layer, a layer version, and an Event Function that uses it
Resources:
  MyLayer:
    Type: AWS::Lambda::Layer
    Properties:
      LayerName: my-layer
      Description: Shared libraries for my Event Functions
      Tags:
        - Key: team
          Value: platform

  MyLayerVersion:
    Type: AWS::Lambda::LayerVersion
    Properties:
      LayerName: !Ref MyLayer
      Description: First release
      Content:
        S3Bucket: amzn-s3-demo-bucket
        S3Key: my-layer.zip
      CompatibleRuntimes:
        - python3.11

  MyFunction:
    Type: AWS::Lambda::Function
    Properties:
      FunctionName: my-function
      Runtime: python3.11
      Handler: index.handler
      Timeout: 10
      Role: arn:aws:iam::{{111122223333}}:role/{{my_lambda_role}}
      Code:
        S3Bucket: amzn-s3-demo-bucket
        S3Key: my-function.zip
      Layers:
        - !Ref MyLayerVersion

Outputs:
  LayerArn:
    Value: !GetAtt MyLayer.Arn
```

> [!NOTE]
> Defining the layer is optional. A template that defines only `AWS::Lambda::LayerVersion` resources still works, but those layer versions don't have a layer, so you can't add a layer description or tags or use tag-based policies for them.

You can also use AWS Serverless Application Model to manage layers. For more information, see [Using AWS SAM with layers](https://docs.aws.amazon.com/lambda/latest/dg/layers-sam.html).

### Defining a layer with CloudFormation

To define a layer, use the `AWS::Lambda::Layer` resource type. Then, set the `LayerName` property of each `AWS::Lambda::LayerVersion` resource to the layer, as in the preceding example. You apply tags to the layer. When a policy has a tag condition, Lambda checks the tags on the layer for actions on the layer and on each of its layer versions. The `AWS::Lambda::LayerVersion` resource type doesn't have a `Tags` property. For more information about creating and managing a layer, see [Creating and managing a layer](https://docs.aws.amazon.com/lambda/latest/dg/layers-resource.html).

The `AWS::Lambda::Layer` resource type has the following properties. For the full reference, see [AWS::Lambda::Layer](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-resource-lambda-layer.html) in the *CloudFormation Template Reference Guide*.
- `LayerName` – (Optional) The name of the layer. If you don't specify a name, CloudFormation generates one. If you change the name, CloudFormation replaces the layer.
- `Description` – (Optional) A description of the layer, up to 256 characters.
- `Tags` – (Optional) A list of tags. Each tag has a `Key` and a `Value`.

When you pass the logical ID of an `AWS::Lambda::Layer` resource to the `Ref` intrinsic function, `Ref` returns the layer ARN. The `Fn::GetAtt` intrinsic function supports the `Arn` attribute, as in the `Outputs` section of the preceding example.

> [!IMPORTANT]
> Lambda deletes the layer and all of its layer versions when CloudFormation deletes an `AWS::Lambda::Layer` resource outside a rollback. CloudFormation deletes the resource in these cases:  
>
> - You delete the stack.
> - You remove the resource from the template.
> - You change `LayerName`, so CloudFormation replaces the layer.
> - The stack fails to create, and CloudFormation deletes the stack instead of rolling it back (`OnFailure` set to `DELETE`).
> - You delete a stack that is in the `CREATE_FAILED` or `ROLLBACK_FAILED` state.
>
> A `DeletionPolicy` or `UpdateReplacePolicy` attribute on an `AWS::Lambda::LayerVersion` resource doesn't keep that layer version when CloudFormation deletes the `AWS::Lambda::Layer` resource in these cases. To keep the layer and its layer versions, set the attributes on the `AWS::Lambda::Layer` resource and on each `AWS::Lambda::LayerVersion` resource in the stack:  
>
> - To keep the layer and its layer versions when you delete the stack or remove the resource from the template, set `DeletionPolicy` to `Retain`.
> - To keep the layer and its layer versions when CloudFormation replaces the resource, set `UpdateReplacePolicy` to `Retain`.
>
> For more information about these attributes, see [DeletionPolicy attribute](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-deletionpolicy.html) and [UpdateReplacePolicy attribute](https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/aws-attribute-updatereplacepolicy.html) in the *CloudFormation Template Reference Guide*.

If a stack creation or update rolls back, CloudFormation removes the layer without deleting the layer versions. This is an exception to the usual `DeleteLayer` behavior. CloudFormation handles any `AWS::Lambda::LayerVersion` resources that the stack operation created according to their `DeletionPolicy` attribute.

> [!NOTE]
> To delete an `AWS::Lambda::Layer` resource, CloudFormation needs permission for the `lambda:DeleteLayer`, `lambda:GetLayer`, and `cloudformation:DescribeStacks` actions. For a nested stack, CloudFormation also needs permission to describe each parent stack. If you use a service role for the stack, grant these permissions to that role. If CloudFormation can't read the stack status, the delete fails.

If you set `LayerName` to the layer name of existing layer versions that don't have a layer, CloudFormation creates the layer for those layer versions. The existing layer versions become layer versions of the layer in your stack. If you later delete the stack or the resource, or if the stack fails to create and CloudFormation deletes the stack, Lambda deletes those layer versions too. If a layer with that name already exists, the stack operation fails.

> [!IMPORTANT]
> After CloudFormation creates the layer for existing layer versions, Lambda evaluates tag conditions in your IAM policies and SCPs against the tags on the layer, including for requests on the existing layer versions. Before you set `LayerName` to the name of existing layer versions, make sure that the tags in the template satisfy those policies.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/layers-cfn.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/layers-cfn.md; retrieved 2026-12-23; guide Document history latest entry 2026-12-17)
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.
- Distance: the template example defines `AWS::Lambda::Layer` and `AWS::Lambda::LayerVersion` resources for Lambda layers; CloudFormation itself is covered by the aws-cloudformation skill, and infrastructure as code on Google Cloud by gcp-iac.

## Related

- [extensions](./README.md)
- [layers-resource](./layers-resource.md)
- [layers-permissions](./layers-permissions.md)
- [adding-layers](./adding-layers.md)
- [layers-sam](./layers-sam.md)
