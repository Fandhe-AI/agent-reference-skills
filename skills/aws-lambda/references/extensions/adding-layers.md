---
source: https://docs.aws.amazon.com/lambda/latest/dg/adding-layers.html
---

# Adding layers to Event Functions

## Signature / Usage

A Lambda layer is a .zip file archive that contains supplementary code or data. Layers usually contain library dependencies, a runtime for [bring your own language (BYOL)](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-custom.html), or configuration files.

This section explains how to add a layer to a Lambda Event Function. For more conceptual information about layers and why you might consider using them, see [Managing Lambda Event Function dependencies with layers](https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html).

Before you can configure an Event Function to use a layer, you must:
- [Create a layer](https://docs.aws.amazon.com/lambda/latest/dg/layers-resource.html#layers-resource-create)
- [Package your layer content](https://docs.aws.amazon.com/lambda/latest/dg/packaging-layers.html)
- [Publish a layer version in Lambda](https://docs.aws.amazon.com/lambda/latest/dg/creating-deleting-layers.html)
- Make sure that you have permission to call the [GetLayerVersion](https://docs.aws.amazon.com/lambda/latest/api/API_GetLayerVersion.html) API on the layer version. For Event Functions in your AWS account, you must have this permission in your [user policy](https://docs.aws.amazon.com/lambda/latest/dg/access-control-identity-based.html). To use a layer in another account, the owner of that account must grant your account permission in a [resource-based policy](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html). For examples, see [Granting Lambda layer access to other accounts](https://docs.aws.amazon.com/lambda/latest/dg/permissions-layer-cross-account.html).

You can add up to five layers to an Event Function. The total unzipped size of the Event Function's deployment package and all layers can't exceed the unzipped deployment package size quota of 250 MB. For more information, see [Lambda quotas](https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html).

Event Functions that already use a layer version continue to run with that layer content, even after the layer version is deleted or your permission to use the layer version is revoked. However, you can't create a new Event Function that uses a deleted layer version.

### Add a layer to an Event Function

**To add a layer to an Event Function (console)**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the Event Function.

1. Scroll down to the **Layers** section, and then choose **Add a layer**.

1. Under **Choose a layer**, choose a layer source:

   1. **AWS layers**: Choose from the list of [AWS-managed extensions](https://docs.aws.amazon.com/lambda/latest/dg/extensions-api-partners.html#aws-managed-extensions).

   1. **Custom layers**: Choose a layer created in your AWS account.

   1. **Specify an ARN**: To use a layer [from a different AWS account](https://docs.aws.amazon.com/lambda/latest/dg/permissions-layer-cross-account.html), such as a [third-party extension](https://docs.aws.amazon.com/lambda/latest/dg/extensions-api-partners.html), enter the Amazon Resource Name (ARN).

1. Choose **Add**.

The order in which you add the layers is the order in which Lambda merges the layer content into the execution environment. You can change the layer merge order using the console.

**To update layer merge order for your Event Function (console)**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the Event Function to configure.

1. Under **Layers**, choose **Edit**

1. Choose one of the layers.

1. Choose **Merge earlier** or **Merge later** to adjust the order of the layers.

1. Choose **Save**.

To add, remove, or reorder layers with the AWS CLI, run the [update-function-configuration](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/update-function-configuration.html) command with the `--layers` option. List the ARN of every layer version that the Event Function uses, in merge order. The `--layers` option replaces the whole list, so include the layer versions that the Event Function already uses.

```
aws lambda update-function-configuration --function-name my-function \
      --layers arn:aws:lambda:us-east-1:123456789012:layer:my-layer:3 \
      arn:aws:lambda:us-east-1:123456789012:layer:my-other-layer:1
```

Layers are versioned. The content of each layer version is immutable. The owner of a layer can release new layer versions to provide updated content. You can use the console to update the layer version attached to your Event Functions.

**To update layer versions for your Event Function (console)**

1. Open the [Layers page](https://console.aws.amazon.com/lambda/home#/layers) of the Lambda console.

1. Choose the layer you want to update the version for.

1. Choose the **Functions using this version** tab.

1. Choose the Event Functions you want to modify, then choose **Edit**.

1. For **Layer version**, choose the layer version to change to.

1. Choose **Update functions**.

You cannot update Event Function layer versions across AWS accounts.

### Finding layer information

To find layers in your account that are compatible with your Event Function's runtime, use the [ListLayers](https://docs.aws.amazon.com/lambda/latest/api/API_ListLayers.html) API. For example, you can use the following [list-layers](https://docs.aws.amazon.com/cli/latest/reference/lambda/list-layers.html) AWS Command Line Interface (CLI) command:

```
aws lambda list-layers --compatible-runtime python3.14
```

You should see output similar to the following:

```
{
    "Layers": [
        {
            "LayerName": "my-layer",
            "LayerArn": "arn:aws:lambda:us-east-2:123456789012:layer:my-layer",
            "LatestMatchingVersion": {
                "LayerVersionArn": "arn:aws:lambda:us-east-2:123456789012:layer:my-layer:2",
                "Version": 2,
                "Description": "My layer",
                "CreatedDate": "2025-04-15T00:37:46.592+0000",
                "CompatibleRuntimes": [
                    "python3.14"
                ]
            }
        }
    ]
}
```

To list all layers in your account, omit the `--compatible-runtime` option. The response shows the latest version of each layer, except for a layer that has no layer versions or is being deleted.

You can also get the latest version of a layer using the [ListLayerVersions](https://docs.aws.amazon.com/lambda/latest/api/API_ListLayerVersions.html) API. For example, you can use the following `list-layer-versions` CLI command:

```
aws lambda list-layer-versions --layer-name my-layer
```

You should see output similar to the following:

```
{
    "LayerVersions": [
        {
            "LayerVersionArn": "arn:aws:lambda:us-east-2:123456789012:layer:my-layer:2",
            "Version": 2,
            "Description": "My layer",
            "CreatedDate": "2023-11-15T00:37:46.592+0000",
            "CompatibleRuntimes": [
                "java11"
            ]
        },
        {
            "LayerVersionArn": "arn:aws:lambda:us-east-2:123456789012:layer:my-layer:1",
            "Version": 1,
            "Description": "My layer",
            "CreatedDate": "2023-11-15T00:27:46.592+0000",
            "CompatibleRuntimes": [
                "java11"
            ]
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/adding-layers.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/adding-layers.md; retrieved 2026-12-23; guide Document history latest entry 2026-12-17)

## Related

- [extensions](./README.md)
- [layers-resource](./layers-resource.md)
- [layers-permissions](./layers-permissions.md)
- [creating-deleting-layers](./creating-deleting-layers.md)
- [layers-cfn](./layers-cfn.md)
