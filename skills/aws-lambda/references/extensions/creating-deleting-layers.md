---
source: https://docs.aws.amazon.com/lambda/latest/dg/creating-deleting-layers.html
---

# Publishing and deleting layer versions in Lambda

## Signature / Usage

A Lambda layer is a .zip file archive that contains supplementary code or data. Layers usually contain library dependencies, a runtime for [bring your own language (BYOL)](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-custom.html), or configuration files.

This section explains how to publish and delete layer versions in Lambda. For more conceptual information about layers and why you might consider using them, see [Managing Lambda Event Function dependencies with layers](https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html).

Create a layer first. You create a layer once, and then publish layer versions of the layer each time that you update the layer content. For instructions on creating a layer, see [Create a layer](https://docs.aws.amazon.com/lambda/latest/dg/layers-resource.html#layers-resource-create). After you create the layer, [package your layer content](https://docs.aws.amazon.com/lambda/latest/dg/packaging-layers.html), and then publish a layer version. This section demonstrates how to publish and delete layer versions using the Lambda console or the Lambda API only. To use AWS CloudFormation, see [Using AWS CloudFormation with layers](https://docs.aws.amazon.com/lambda/latest/dg/layers-cfn.html). To use the AWS Serverless Application Model (AWS SAM), see [Using AWS SAM with layers](https://docs.aws.amazon.com/lambda/latest/dg/layers-sam.html).

### Publishing a layer version

> [!NOTE]
> If you haven't created the layer yet, create it before you publish the first layer version. For instructions, see [Create a layer](https://docs.aws.amazon.com/lambda/latest/dg/layers-resource.html#layers-resource-create). Layer versions that you published without a layer continue to work without any changes.

To publish a layer version, you can either upload the .zip file archive from your local machine or from Amazon Simple Storage Service (Amazon S3). When uploading from Amazon S3, you can choose whether Lambda copies the code to Lambda-managed storage or references it directly from your S3 bucket. For more information, see [Self-managed S3 code storage](https://docs.aws.amazon.com/lambda/latest/dg/configuration-self-managed-storage.html).

Lambda extracts the layer contents into the `/opt` directory when setting up the execution environment for the Lambda Event Function.

Layers can have one or more [layer versions](https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html#lambda-layer-versions). When you publish the first layer version, Lambda sets the version number to 1. You can change the permissions on an existing layer version at any time. However, to update the code or make other configuration changes, you must create a new version of the layer.

**To publish a layer version (console)**

1. Open the [Layers page](https://console.aws.amazon.com/lambda/home#/layers) of the Lambda console.

1. Choose **Create layer**.

1. Under **Layer configuration**, for **Name**, enter a name for your layer.

1. (Optional) For **Description**, enter a description for your layer version.

1. To upload your layer code, do one of the following:
   - To upload a .zip file from your computer, choose **Upload a .zip file**. Then, choose **Upload** to select your local .zip file.
   - To upload a file from Amazon S3, choose **Upload a file from Amazon S3**. Then, for **Amazon S3 link URL**, enter a link to the file.

1. If you chose to upload from Amazon S3, under **Code storage mode**, choose one of the following:
   - **Copy mode (default)**
   - **Reference mode**

1. (Optional) For **Compatible architectures**, choose one value or both values. For more information, see [Selecting and configuring an instruction set architecture for your Lambda function](https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html).

1. (Optional) For **Compatible runtimes**, choose the runtimes that your layer is compatible with.

1. (Optional) For **License**, enter any necessary license information.

1. Choose **Create**.

Alternatively, you can run the [publish-layer-version](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/publish-layer-version.html) AWS Command Line Interface (CLI) command. When uploading from Amazon S3, include `S3ObjectStorageMode=REFERENCE` to use [self-managed S3 code storage](https://docs.aws.amazon.com/lambda/latest/dg/configuration-self-managed-storage.html), or omit it (defaults to `COPY`) to use Lambda-managed storage. Example:

```
aws lambda publish-layer-version --layer-name {{my-layer}} --zip-file fileb://layer.zip --compatible-runtimes {{python3.14}}
```

Each time that you run `publish-layer-version`, Lambda creates a new [version of the layer](https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html#lambda-layer-versions).

### Deleting a layer version

To delete a layer version, use the [DeleteLayerVersion](https://docs.aws.amazon.com/lambda/latest/api/API_DeleteLayerVersion.html) API operation. For example, run the [delete-layer-version](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/delete-layer-version.html) AWS CLI command with the layer name and layer version specified.

```
aws lambda delete-layer-version --layer-name my-layer --version-number 1
```

To delete a layer and all of its layer versions in one operation, use the [DeleteLayer](https://docs.aws.amazon.com/lambda/latest/api/API_DeleteLayer.html) API operation. For instructions on deleting a layer, see [Delete a layer](https://docs.aws.amazon.com/lambda/latest/dg/layers-resource.html#layers-resource-delete).

When you delete a layer version, you can no longer configure new Event Functions to use it. However, any Event Function that already references the deleted layer version continues to run with that layer content. The same applies to each layer version that [DeleteLayer](https://docs.aws.amazon.com/lambda/latest/api/API_DeleteLayer.html) deletes.

Lambda never reuses a version number for a layer name. For example, if version 3 is the latest layer version of `my-layer` and you delete it, the next layer version that you publish is version 4. If you delete the layer and later create a layer with the same name, the next layer version still gets the next version number.

> [!NOTE]
> Deleting a layer version never deactivates Event Functions that reference it. Event Functions remain `Active` regardless of whether the layer used Lambda-managed or self-managed S3 storage. The `Inactive` state only applies when Lambda loses access to an Event Function's own source code stored in a self-managed S3 bucket. If a layer version uses self-managed S3 storage and Lambda loses access to the source object, Event Functions stay `Active`, but you can't update an Event Function configuration with that layer version. For more information, see [Function lifecycle with self-managed storage](https://docs.aws.amazon.com/lambda/latest/dg/configuration-self-managed-storage.html#self-managed-storage-lifecycle).

#### Storage quota impact of deleting layer versions

The storage quota impact of deleting a layer version depends on the storage mode used by the layer and by the functions that reference it.

Layer uses Lambda-managed storage (COPY)  
When you delete a layer version that uses Lambda-managed storage, the layer code is removed from your account's Lambda-managed storage quota. However, any Event Function that still references the deleted layer version continues to have access to the layer content. The layer content counts towards the Event Function's deployment package size quota (250 MB unzipped) but no longer counts towards the account-level Lambda-managed storage quota.

Layer uses self-managed S3 storage (REFERENCE)  
Layers that use [self-managed S3 code storage](https://docs.aws.amazon.com/lambda/latest/dg/configuration-self-managed-storage.html) do not consume Lambda-managed storage, so deleting them has no impact on your Lambda-managed storage quota.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/creating-deleting-layers.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/creating-deleting-layers.md; retrieved 2026-12-23; guide Document history latest entry 2026-12-17)
- Safety: the `aws lambda delete-layer-version` example permanently deletes the specified layer version; run it only against a layer version that you no longer need.

## Related

- [extensions](./README.md)
- [layers-resource](./layers-resource.md)
- [layers-permissions](./layers-permissions.md)
- [packaging-layers](./packaging-layers.md)
- [adding-layers](./adding-layers.md)
