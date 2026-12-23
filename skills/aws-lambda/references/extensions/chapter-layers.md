---
source: https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html
---

# Managing Lambda Event Function dependencies with layers

## Signature / Usage

A Lambda layer is a .zip file archive that contains supplementary code or data. Layers usually contain library dependencies, a runtime for [bring your own language (BYOL)](https://docs.aws.amazon.com/lambda/latest/dg/runtimes-custom.html), or configuration files.

The following diagram illustrates the high-level architectural differences between two Event Functions that share dependencies. One uses Lambda layers, and the other does not.

![Comparison of two Event Functions that don't use layers, and two Event Functions that share a layer.](https://docs.aws.amazon.com/lambda/latest/dg/images/lambda-layers-diagram.png)

When you add a layer to an Event Function, Lambda extracts the layer contents into the `/opt` directory in your Event Function's [execution environment](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtime-environment.html). All natively supported Lambda runtimes include paths to specific directories within the `/opt` directory. This gives your Event Function access to your layer content. For more information about these specific paths and how to properly package your layers, see [Packaging your layer content](https://docs.aws.amazon.com/lambda/latest/dg/packaging-layers.html).

You can include up to five layers per Event Function. Also, you can use layers only with Lambda Event Functions [deployed as a .zip file archive](https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-zip.html). For Event Functions [defined as a container image](https://docs.aws.amazon.com/lambda/latest/dg/images-create.html), package your preferred runtime and all code dependencies when you create the container image. For more information, see [Working with Lambda layers and extensions in container images](https://aws.amazon.com/blogs/compute/working-with-lambda-layers-and-extensions-in-container-images/) on the AWS Compute Blog.

### When to use layers

There are multiple reasons why you might consider using layers:
- **To reduce the size of your deployment packages.** Instead of including all of your Event Function dependencies along with your Event Function code in your deployment package, put them in a layer. This keeps deployment packages small and organized.
- **To separate core Event Function logic from dependencies.** With layers, you can update your Event Function dependencies independent of your Event Function code, and vice versa. This promotes separation of concerns and helps you focus on your Event Function logic.
- **To share dependencies across multiple Event Functions.** After you create a layer, you can add its layer versions to any number of Event Functions in your account. Without layers, you need to include the same dependencies in each individual deployment package.
- **To use the Lambda console code editor.** The code editor is a useful tool for testing minor Event Function code updates quickly. However, you can't use the editor if your deployment package size is too large. Using layers reduces your package size and can unlock usage of the code editor.
- **To lock an embedded SDK version.**The embedded SDKs might change without notice as AWS releases new services and features. You can lock a version of the SDK by [creating a Lambda layer](https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html) with the specific version needed. The Event Function then always uses the version in the layer, even if the version embedded in the service changes.

If you're working with Lambda Event Functions in Go or Rust, we recommend against using layers. For Go and Rust Event Functions, you provide your Event Function code as an executable, which includes your compiled Event Function code along with all of its dependencies. Putting your dependencies in a layer forces your Event Function to manually load additional assemblies during the initialization phase, which can increase cold start times. For optimal performance for Go and Rust Event Functions, include your dependencies along with your deployment package.

### Layers and layer versions

A layer is the parent of its layer versions. A layer has its own ARN, which doesn't include a version number. A layer also has a description and tags. Create a layer before you publish layer versions.

A layer version is an immutable snapshot of a specific version of a layer. When you publish the first layer version, Lambda creates a layer version with a version number of 1. Each time you publish an update to the layer, Lambda increments the version number and creates a new layer version.

Every layer version is identified by a unique Amazon Resource Name (ARN). When adding a layer to the Event Function, you must specify the exact layer version you want to use (for example, `arn:aws:lambda:us-east-1:123456789012:layer:my-layer:{{1}}`).

> [!NOTE]
> Previously, you published layer versions without a layer. Those layer versions continue to work without any changes. To create a layer for existing layer versions, create a layer with the same layer name. The layer then lets you add a description and tags and use tag-based policies for those layer versions.

For more information about creating and managing a layer, see [Creating and managing a layer](https://docs.aws.amazon.com/lambda/latest/dg/layers-resource.html). For more information about controlling who can manage and use your layers, see [Controlling access to Lambda layers](https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html).

### How to use layers

To use layers, you create a layer, package your dependencies into a .zip file archive (similar to how you [create a normal deployment package](https://docs.aws.amazon.com/lambda/latest/dg/configuration-function-zip.html)), and publish layer versions. The general process involves these steps:
- **First, create a layer.** You create a layer once. For more information, see [Create a layer](https://docs.aws.amazon.com/lambda/latest/dg/layers-resource.html#layers-resource-create).
- **Next, package your layer content.** This means creating a .zip file archive. For more information, see [Packaging your layer content](https://docs.aws.amazon.com/lambda/latest/dg/packaging-layers.html).
- **Publish a layer version of the layer.** Each time that you update the layer content, package it and publish a new layer version. For more information, see [Publishing a layer version](https://docs.aws.amazon.com/lambda/latest/dg/creating-deleting-layers.html#layers-create).
- **Add the layer version to your Event Functions.** For more information, see [Adding layers to Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/adding-layers.html).

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/creating-deleting-layers.html

```
aws lambda publish-layer-version --layer-name {{my-layer}} --zip-file fileb://layer.zip --compatible-runtimes {{python3.14}}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/chapter-layers.md; retrieved 2026-12-23; guide Document history latest entry 2026-12-17)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/creating-deleting-layers.html (retrieved 2026-12-23): the source page has no code, so a snippet from a related page of this skill is borrowed because the page introduces layers and the steps to create one, and the borrowed command publishes a layer version from a .zip file.

## Related

- [extensions](./README.md)
- [layers-resource](./layers-resource.md)
- [layers-permissions](./layers-permissions.md)
- [packaging-layers](./packaging-layers.md)
