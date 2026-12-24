---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/building-layers.html
---

# Building Lambda layers in AWS SAM

## Signature / Usage

You can use AWS SAM to build custom Lambda layers. Lambda layers allow you to extract code from a Lambda Event Function that can then be re-used across several Lambda functions. Building only Lambda layers (instead of building your entire application) can benefit you in a few ways. It can help you reduce the size of your deployment packages, separate core function logic from dependencies, and allow you to share dependencies across multiple functions. For information about layers, see [AWS Lambda layers](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html) in the *AWS Lambda Developer Guide*.

### How to build a Lambda layer in AWS SAM

> [!NOTE]
> Before you can build a Lambda layer, you must first write a Lambda layer in your AWS SAM template. For information and examples on doing this, see [Increase efficiency using Lambda layers with AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-layers.html).

To build a custom layer, declare it in your AWS Serverless Application Model (AWS SAM) template file and include a `Metadata` resource attribute section with a `BuildMethod` entry. Valid values for `BuildMethod` are identifiers for an [AWS Lambda runtime](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html), or `makefile`. Include a `BuildArchitecture` entry to specify the instruction set architectures that your layer supports. Valid values for `BuildArchitecture` are [Lambda instruction set architectures](https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html).

If you specify `makefile`, provide the custom makefile, where you declare a build target of the form `build-<layer-logical-id>` that contains the build commands for your layer. Your makefile is responsible for compiling the layer if necessary, and copying the build artifacts into the proper location required for subsequent steps in your workflow. The location of the makefile is specified by the `ContentUri` property of the layer resource, and must be named `Makefile`.

> [!NOTE]
> When you create a custom layer, AWS Lambda depends on environment variables to find your layer code. Lambda runtimes include paths in the `/opt` directory where your layer code is copied into. Your project's build artifact folder structure must match the runtime's expected folder structure so your custom layer code can be found.
>
> For example, for Python you can place your code in the `python/` subdirectory. For NodeJS, you can place your code in the `nodejs/node_modules/` subdirectory.
>
> For more information, see [Including library dependencies in a layer](https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html#configuration-layers-path) in the *AWS Lambda Developer Guide*.

The following is an example `Metadata` resource attribute section.

```yaml
    Metadata:
      BuildMethod: python3.12
      BuildArchitecture: arm64
```

> [!NOTE]
> If you don't include the `Metadata` resource attribute section, AWS SAM doesn't build the layer. Instead, it copies the build artifacts from the location specified in the `ContentUri` property of the layer resource. For more information, see the [ContentUri](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-layerversion.html#sam-layerversion-contenturi) property of the `AWS::Serverless::LayerVersion` resource type.

When you include the `Metadata` resource attribute section, you can use the `sam build` command to build the layer, both as an independent object, or as a dependency of an AWS Lambda function.
- **As an independent object.** You might want to build just the layer object, for example when you're locally testing a code change to the layer and don't need to build your entire application. To build the layer independently, specify the layer resource with the `sam build <layer-logical-id>` command.
- **As a dependency of a Lambda function.** When you include a layer's logical ID in the `Layers` property of a Lambda function in the same AWS SAM template file, the layer is a dependency of that Lambda function. When that layer also includes a `Metadata` resource attribute section with a `BuildMethod` entry, you build the layer either by building the entire application with the `sam build` command or by specifying the function resource with the `sam build <function-logical-id>` command.

### Examples

#### Template example 1: Build a layer against the Python 3.12 runtime environment

The following example AWS SAM template builds a layer against the Python 3.12 runtime environment.

```yaml
Resources:
  MyLayer:
    Type: AWS::Serverless::LayerVersion
    Properties:
      ContentUri: my_layer
      CompatibleRuntimes:
        - python3.12
    Metadata:
      BuildMethod: python3.12   # Required to have AWS SAM build this layer
```

#### Template example 2: Build a layer using a custom makefile

The following example AWS SAM template uses a custom `makefile` to build the layer.

```yaml
Resources:
  MyLayer:
    Type: AWS::Serverless::LayerVersion
    Properties:
      ContentUri: my_layer
      CompatibleRuntimes:
        - python3.12
    Metadata:
      BuildMethod: makefile
```

The following `makefile` contains the build target and commands that will be executed. Note that the `ContentUri` property is set to `my_layer`, so the makefile must be located in the root of the `my_layer` subdirectory, and the filename must be `Makefile`. Note also that the build artifacts are copied into the `python/` subdirectory so that AWS Lambda will be able to find the layer code.

Adapted (not in the official docs): the recipe lines start with a tab instead of spaces.

```makefile
build-MyLayer:
	mkdir -p "$(ARTIFACTS_DIR)/python"
	cp *.py "$(ARTIFACTS_DIR)/python"
	python -m pip install -r requirements.txt -t "$(ARTIFACTS_DIR)/python"
```

> [!NOTE]
> When the `makefile` is called, the appropriate target is triggered and artifacts should be copied to the exposed environmental variable `$ARTIFACTS_DIR`. For more information, refer to [aws-lambda-builders in GitHub](https://github.com/aws/aws-lambda-builders/blob/develop/aws_lambda_builders/workflows/custom_make/DESIGN.md).

#### Example sam build commands

The following `sam build` commands build layers that include the `Metadata` resource attribute sections.

Adapted (not in the official docs): the logical ID placeholders are written as `<...>` instead of being wrapped in double curly braces.

```
# Build the 'layer-logical-id' resource independently
$ sam build <layer-logical-id>

# Build the 'function-logical-id' resource and layers that this function depends on
$ sam build <function-logical-id>

# Build the entire application, including the layers that any function depends on
$ sam build
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/building-layers.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/building-layers.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; text after a line break made with trailing spaces starts a new paragraph; links are written as absolute URLs of the official pages; the makefile example is labeled `makefile` instead of `yaml`; doubled emphasis marks are written once; trailing spaces in the code are removed; the wording is unchanged.
- The source writes the logical ID placeholders in `build-...` and `sam build ...` in double curly braces; they are written as `<...>`.
- Adapted from the official docs: the recipe lines of the makefile start with two spaces in the source; https://www.gnu.org/software/make/manual/html_node/Recipe-Syntax.html (retrieved 2026-12-24) states "Each line in the recipe must start with a tab".
- Corrected from the official docs: the source note about a missing `Metadata` section says "specified in the `CodeUri` property of the layer resource"; https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/building-layers.html (retrieved 2026-12-24) shows `ContentUri` in the next sentence of the note and in the examples.

## Related

- [README](./README.md)
- [Building Lambda Event Functions with customer-managed runtimes in AWS SAM](./building-customer-managed-runtimes.md)
- [Building Lambda Event Functions with custom runtimes in AWS SAM](./building-custom-runtimes.md)
