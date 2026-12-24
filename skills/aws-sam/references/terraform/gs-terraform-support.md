---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/gs-terraform-support.html
---

# Getting started with Terraform support for AWS SAM CLI

## Signature / Usage

This topic covers how to get started with using the AWS Serverless Application Model Command Line Interface (AWS SAM CLI) with Terraform.

To provide feedback and submit feature requests, create a [GitHub Issue](https://github.com/aws/aws-sam-cli/issues/new?labels=area%2Fterraform).

### AWS SAM CLI Terraform prerequisites

Complete all prerequisites to begin using the AWS SAM CLI with your Terraform projects.

1. **Install or upgrade the AWS SAM CLI**

   To check if you have the AWS SAM CLI installed, run the following:

   ```
   $ sam --version
   ```

   If the AWS SAM CLI is already installed, the output will display a version. To upgrade to the newest version, see [Upgrading the AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/manage-sam-cli-versions.html#manage-sam-cli-versions-upgrade).

   For instructions on installing the AWS SAM CLI along with all of its prerequisites, see [Install the AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-sam-cli.html).

1. **Install Terraform**

   To check if you have Terraform installed, run the following:

   ```
   $ terraform -version
   ```

   To install Terraform, see [Install Terraform](https://developer.hashicorp.com/terraform/downloads) in the *Terraform registry*.

1. **Install Docker for local testing**

   The AWS SAM CLI requires Docker for local testing. To install Docker, see [Installing Docker to use with the AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-docker.html).

### Using AWS SAM CLI commands with Terraform

When you run a supported AWS SAM CLI command, use the `--hook-name` option and provide the `terraform` value. The following is an example:

```
$ sam local invoke --hook-name terraform
```

You can configure this option in your AWS SAM CLI configuration file with the following:

```
hook_name = "terraform"
```

### Set up for Terraform projects

Complete steps in this topic to use the AWS SAM CLI with Terraform projects.

No additional setup is required if you build your AWS Lambda artifacts outside of your Terraform project. See [Using the AWS SAM CLI with Terraform for local debugging and testing](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-samcli-terraform.html) to start using the AWS SAM CLI.

If you build your Lambda artifacts within your Terraform projects, you must do the following:

1. Install Python 3.8 or newer

1. Install the Make tool.

1. Define your Lambda artifacts build logic within your Terraform project.

1. Define a `sam metadata` resource to inform the AWS SAM CLI of your build logic.

1. Use the AWS SAM CLI `sam build` command to build your Lambda artifacts.

#### Install Python 3.8 or newer

Python 3.8 or newer is required for use with the AWS SAM CLI. When you run `sam build`, the AWS SAM CLI creates `makefiles` that contain Python commands to build your Lambda artifacts.

For installation instructions, see [Downloading Python](https://wiki.python.org/moin/BeginnersGuide/Download) in Python's *Beginners Guide*.

Verify that Python 3.8 or newer is added to your machine path by running:

```
$ python --version
```

The output should display a version of Python that is 3.8 or newer.

#### Install the Make tool

GNU [Make](https://www.gnu.org/software/make/) is a tool that controls the generation of executables and other non-source files for your project. The AWS SAM CLI creates `makefiles` which rely on this tool to build your Lambda artifacts.

If you do not have Make installed on your local machine, install it before moving forward.

For Windows, you can install using [Chocolatey](https://chocolatey.org/). For instructions, see [Using Chocolatey](https://www.technewstoday.com/install-and-use-make-in-windows/#using-chocolatey) in *How to Install and Use "Make" in Windows*

#### Define the Lambda artifacts build logic

Use the `null_resource` Terraform resource type to define your Lambda build logic. The following is an example that uses a custom build script to build a Lambda Event Function.

```hcl
resource "null_resource" "build_lambda_function" {
    triggers = {
        build_number = "${timestamp()}"
    }

    provisioner "local-exec" {
        command =  substr(pathexpand("~"), 0, 1) == "/"? "./py_build.sh \"${local.lambda_src_path}\" \"${local.building_path}\" \"${local.lambda_code_filename}\" Function" : "powershell.exe -File .\\PyBuild.ps1 ${local.lambda_src_path} ${local.building_path} ${local.lambda_code_filename} Function"
    }
}
```

#### Define a sam metadata resource

The `sam metadata` resource is a `null_resource` Terraform resource type that provides the AWS SAM CLI with the information it needs to locate your Lambda artifacts. A unique `sam metadata` resource is required for each Lambda function or layer in your project. To learn more about this resource type, see [null\_resource](https://registry.terraform.io/providers/hashicorp/null/latest/docs/resources/resource) in the *Terraform registry*.

**To define a sam metadata resource**

1. Name your resource starting with `sam_metadata_` to identify the resource as a sam metadata resource.

1. Define your Lambda artifact properties within the `triggers` block of your resource.

1. Specify your `null_resource` that contains your Lambda build logic with the `depends_on` argument.

   The following is an example template:

   Adapted (not in the official docs): the source Markdown twin wraps 6 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept. The four values in `triggers` are written as quoted `<...>` placeholders, so that they are not read as Terraform expressions.

   ```hcl
   resource "null_resource" "sam_metadata_..." {
     triggers = {
       resource_name = "<resource_name>"
       resource_type = "<resource_type>"
       original_source_code = "<original_source_code>"
       built_output_path = "<built_output_path>"
     }
     depends_on = [
       null_resource.build_lambda_function # ref to your build logic
     ]
   }
   ```

   The following is an example `sam metadata` resource:

   ```hcl
   resource "null_resource" "sam_metadata_aws_lambda_function_publish_book_review" {
       triggers = {
           resource_name = "aws_lambda_function.publish_book_review"
           resource_type = "ZIP_LAMBDA_FUNCTION"
           original_source_code = "${local.lambda_src_path}"
           built_output_path = "${local.building_path}/${local.lambda_code_filename}"
       }
       depends_on = [
           null_resource.build_lambda_function
       ]
   }
   ```

The contents of your `sam metadata` resource will vary based on the Lambda resource type (function or layer), and the packaging type (ZIP or image). For more information, along with examples, see [sam metadata resource](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/terraform-sam-metadata.html).

When you configure a `sam metadata` resource and use a supported AWS SAM CLI command, the AWS SAM CLI will generate the metadata file before running the AWS SAM CLI command. Once you have generated this file, you can use the `--skip-prepare-infra` option with future AWS SAM CLI commands to skip the metadata generation process and save time. This option should only be used if you haven’t made any infrastructure changes, such as creating new Lambda functions or new API endpoints.

#### Use the AWS SAM CLI to build your Lambda artifacts

Use the AWS SAM CLI `sam build` command to build your Lambda artifacts. When you run `sam build`, the AWS SAM CLI does the following:

1. Looks for `sam metadata` resources in your Terraform project to learn about and locate your Lambda resources.

1. Initiates your Lambda build logic to build your Lambda artifacts.

1. Creates an `.aws-sam` directory that organizes your Terraform project for use with the AWS SAM CLI `sam local` commands.

**To build with sam build**

1. From the directory containing your Terraform root module, run the following:

   ```
   $ sam build --hook-name terraform
   ```

1. To build a specific Lambda function or layer, run the following

   Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

   ```
   $ sam build --hook-name terraform lambda-resource-id
   ```

   The Lambda resource ID can be the Lambda function name or full Terraform resource address, such as `aws_lambda_function.list_books` or `module.list_book_function.aws_lambda_function.this[0]`.

If your function source code or other Terraform configuration files are located outside of the directory containing your Terraform root module, you need to specify the location. Use the `--terraform-project-root-path` option to specify the absolute or relative path to the top-level directory containing these files. The following is an example:

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam build --hook-name terraform --terraform-project-root-path ~/projects/terraform/demo
```

##### Build using a container

When running the AWS SAM CLI `sam build` command, you can configure the AWS SAM CLI to build your application using a local Docker container.

> [!NOTE]
> You must have Docker installed and configured. For instructions, see [Installing Docker to use with the AWS SAM CLI](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/install-docker.html).

**To build using a container**

1. Create a `Dockerfile` that contains the Terraform, Python, and Make tools. You should also include your Lambda function runtime.

1. Use [docker build](https://docs.docker.com/engine/reference/commandline/build/) to build your Docker image.

   The following is an example:

   Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

   ```
   $ docker build --tag terraform-build:v1 <path-to-directory-containing-Dockerfile>
   ```

1. Run the AWS SAM CLI `sam build` command with the `--use-container` and `--build-image` options.

   The following is an example:

   Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

   ```
   $ sam build --use-container --build-image terraform-build:v1
   ```

#### Next steps

To start using the AWS SAM CLI with your Terraform projects, see [Using the AWS SAM CLI with Terraform for local debugging and testing](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-samcli-terraform.html).

### Set up for Terraform Cloud

We recommend that you use Terraform v1.6.0 or newer. If you are using an older version, you must generate a Terraform plan file locally. The local plan file provides the AWS SAM CLI with the information it needs to perform local testing and debugging.

**To generate a local plan file**

> [!NOTE]
> These steps are not required for Terraform v1.6.0 or newer. To start using the AWS SAM CLI with Terraform Cloud, see [Using AWS SAM CLI with Terraform](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-samcli-terraform.html).

1. **Configure an API token** – The type of token will depend on your access level. To learn more, see [API Tokens](https://developer.hashicorp.com/terraform/cloud-docs/users-teams-organizations/api-tokens) in the *Terraform Cloud documentation*.

1. **Set your API token environment variable** – The following is an example from the command line:

   Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

   ```
   $ export TOKEN="<api-token-value>"
   ```

1. **Obtain your run ID** – From the Terraform Cloud console, locate the run ID for the Terraform run that you’d like to use with the AWS SAM CLI.

   The run ID is located in the breadcrumb path of your run.

1. **Fetch the plan file** – Using your API token, obtain your local plan file. The following is an example from the command line:

   Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept. The output file is named `custom-plan.json`, the name that the commands after this step use.

   ```
   curl \
      --header "Authorization: Bearer $TOKEN" \
      --header "Content-Type: application/vnd.api+json" \
      --location \
      https://app.terraform.io/api/v2/runs/<run ID>/plan/json-output \
      > custom-plan.json
   ```

You are now ready to use the AWS SAM CLI with Terraform Cloud. When using a supported AWS SAM CLI command, use the `--terraform-plan-file` option to specify the name and path of your local plan file. The following is an example:

```
$ sam local invoke --hook-name terraform --terraform-plan-file custom-plan.json
```

The following is an example, using the `sam local start-api` command:

```
$ sam local start-api --hook-name terraform --terraform-plan-file custom-plan.json
```

For a sample application that you can use with these examples, see [api\_gateway\_v2\_tf\_cloud](https://github.com/aws-samples/aws-sam-terraform-examples/tree/main/ga/api_gateway_v2_tf_cloud) in the *aws-samples GitHub repository*.

#### Next steps

To start using the AWS SAM CLI with Terraform Cloud, see [Using the AWS SAM CLI with Terraform for local debugging and testing](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-samcli-terraform.html).

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/gs-terraform-support.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/gs-terraform-support.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists are omitted; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; non-breaking spaces are written as spaces; trailing spaces in the code are removed; the language label of the Terraform code blocks is `hcl` instead of `json`; apart from the omissions below, the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 13 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Adapted from the official docs: the source writes the plan to `custom_plan.json`, but the `sam local` commands on the same page read `custom-plan.json`.
- Adapted from the official docs: in the example `sam metadata` template, the source writes the values in `triggers` as `{{resource_name}}` and so on; they are written as `"<resource_name>"` and so on.
- Omitted: the example `Dockerfile` and the sentence that introduces it, because the example pipes a downloaded script to the Python interpreter as root without checking it.
- Omitted: the figure (image) of the source page is not reproduced.

## Related

- [README](./README.md)
- [Using the AWS SAM CLI with Terraform for local debugging and testing](./using-samcli-terraform.md)
- [sam metadata resource](./terraform-sam-metadata.md)
- [AWS SAM CLI Terraform support](./terraform-support.md)
- [Install the AWS SAM CLI](../getting-started/install-sam-cli.md)
