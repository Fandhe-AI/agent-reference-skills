---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-invoke.html
---

# sam local invoke

## Signature / Usage

This page provides reference information for the AWS Serverless Application Model Command Line Interface (AWS SAM CLI) `sam local invoke` subcommand.

- For an introduction to the AWS SAM CLI, see [What is the AWS SAM CLI?](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam-overview.html#what-is-sam-cli)
- For documentation on using the AWS SAM CLI `sam local invoke` subcommand, see [Introduction to testing with sam local invoke](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-local-invoke.html).

The `sam local invoke` subcommand initiates a one-time invocation of an AWS Lambda Event Function locally.

> [!IMPORTANT]
> Don't use `sam local invoke` with untrusted code. To have complete isolation from your local environment, run the code in the Lambda service directly.

> [!NOTE]
> For durable functions, `sam local invoke` supports stateful execution with automatic checkpointing and replay. The container remains running during durable function execution to handle state persistence and resumption.

### Usage

Adapted (not in the official docs): the source Markdown twin wraps 2 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam local invoke <arguments> <options>
```

> [!NOTE]
> If you have more than one function defined in your AWS SAM template, provide the function logical ID that you want to invoke.

### Arguments

**Resource ID**

The ID of the Lambda function to invoke.

This argument is optional. If your application contains a single Lambda function, the AWS SAM CLI will invoke it. If your application contains multiple functions, provide the ID of the function to invoke.

*Valid values*: The resource's logical ID or resource ARN.

### Examples

The following example uses a generated event for local testing by using an `s3.json` event to invoke a Lambda function locally

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam local invoke --event events/s3.json S3JsonLoggerFunction
```

The following example tests the function `HelloWorldFunction` using Python 3.11 runtime

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam local invoke --runtime python3.11 HelloWorldFunction
```

The following example tests the function `HelloWorldFunction` with durable execution name

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam local invoke HelloWorldFunction --durable-execution-name my-execution
```

## Options / Props

| Name | Description |
| --- | --- |
| `--add-host LIST` | Passes a hostname to IP address mapping to the Docker container's host file. This parameter can be passed multiple times.<br>**Example**<br>Example: `--add-host example.com:127.0.0.1` |
| `--beta-features \| --no-beta-features` | Allow or deny beta features. |
| `--config-env TEXT` | The environment name specifying the default parameter values in the configuration file to use. The default value is "default". For more information about configuration files, see [AWS SAM CLI configuration file](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html). |
| `--config-file PATH` | The path and file name of the configuration file containing default parameter values to use. The default value is "`samconfig.toml`" in the root of the project directory. For more information about configuration files, see [AWS SAM CLI configuration file](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html). |
| `--container-env-vars` | (Optional) Pass environment variables to the Lambda function image container when debugging locally. |
| `--container-host TEXT` | Host of locally emulated Lambda container. The default value is `localhost`. If you want to run AWS SAM CLI in a Docker container on macOS, you can specify `host.docker.internal`. If you want to run the container on a different host than AWS SAM CLI, you can specify the IP address of the remote host. |
| `--container-host-interface TEXT` | The IP address of the host network interface that container ports should bind to. The default value is `127.0.0.1`. Use `0.0.0.0` to bind to all interfaces. |
| `--container-dns TEXT` | Specifies a custom DNS server for the Docker container. This parameter can be passed multiple times to specify multiple DNS servers.<br>**Example**<br>Example: `--container-dns 8.8.8.8` |
| `--debug` | Turns on debug logging to print debug messages that the AWS SAM CLI generates, and to display timestamps. |
| `--debug-args TEXT` | Additional arguments to pass to the debugger. |
| `--debug-port, -d TEXT` | When specified, starts the Lambda function container in debug mode and exposes this port on the local host. |
| `--debugger-path TEXT` | The host path to a debugger that's mounted into the Lambda container. |
| `--docker-network TEXT` | The name or ID of an existing Docker network that Lambda Docker containers should connect to, along with the default bridge network. If this isn't specified, the Lambda containers connect only to the default bridge Docker network. |
| `--docker-volume-basedir, -v TEXT` | The location of the base directory where the AWS SAM file exists. If Docker is running on a remote machine, you must mount the path where the AWS SAM file exists on the Docker machine and modify this value to match the remote machine. |
| `--durable-execution-name TEXT` | Name for the durable execution (for durable functions only) |
| `--env-vars, -n PATH` | The JSON or `.env` file that contains values for the Lambda function's environment variables. The file format is automatically detected. For more information about environment variable files, see [Environment variable file](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-using-invoke.html#serverless-sam-cli-using-invoke-environment-file). |
| `--event, -e PATH` | The JSON file that contains event data that's passed to the Lambda function when it's invoked. If you don't specify this option, no event is assumed. To input JSON from `stdin`, you must pass in the value '-'. For details about event message formats from different AWS services, see [Working with other services](https://docs.aws.amazon.com/lambda/latest/dg/lambda-services.html) in the *AWS Lambda Developer Guide*. |
| `--force-image-build` | Specifies whether the AWS SAM CLI should rebuild the image used for invoking Lambda functions with layers. |
| `--help` | Shows this message and exits. |
| `--hook-name TEXT` | The name of the hook that is used to extend AWS SAM CLI functionality.<br>Accepted values: `terraform`. |
| `--invoke-image TEXT` | The URI of the container image that you want to use for the local function invocation.<br>For Lambda functions with `PackageType: Zip`, this overrides the runtime base image. By default, AWS SAM pulls the container image from Amazon ECR Public (which are listed in [Image repositories for AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-image-repositories.html)). Use this option to pull the image from another location.<br>For Lambda functions with `PackageType: Image`, this overrides the `ImageUri` from the built template. Use this to invoke a different application image locally without modifying your template.<br>For Lambda functions that use a customer-managed runtime (`Runtime: custom`), this overrides the runtime image that the AWS SAM CLI looks up from `RuntimeConfig`. For more information, see [Testing and debugging functions that use customer-managed runtimes](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/test-and-debug-customer-managed-runtimes.html).<br>You can specify this option multiple times. Each instance of this option can take either a string or a key-value pair. If you specify a string, it is the URI of the container image to use for all functions in your application. For example, `sam local invoke --invoke-image public.ecr.aws/sam/emu-python3.13`. If you specify a key-value pair, the key is the resource name, and the value is the URI of the container image to use for that resource. For example, `sam local invoke --invoke-image public.ecr.aws/sam/emu-python3.13 --invoke-image Function1=amazon/aws-sam-cli-emulation-image-python3.13`. With key-value pairs, you can specify different container images for different resources. |
| `--layer-cache-basedir DIRECTORY` | Specifies the location of the base directory where the layers that your template uses are downloaded to. |
| `--log-file, -l TEXT` | The log file to send runtime logs to. |
| `--mount-symlinks` | Ensures the AWS SAM CLI always mounts symlinks that are present in the files to build or invoke. This applies only to symlinks on the top level directory (that is, symlinks that are directly on the function's root). By default, symlinks are not mounted except for those needed to use `build-in-source` for `node_modules` in NodeJS. |
| `--no-event` | Invokes the function with an empty event. |
| `--no-memory-limit` | Removes the memory limitation in the container during local invoke, even when memory is configured in the AWS SAM template. |
| `--parameter-overrides` | A string that contains CloudFormation parameter overrides encoded as key-value pairs. Use the same format as the AWS Command Line Interface (AWS CLI). The AWS SAM CLI format is explicit key and value keywords, each override is separated by a space. Here are two examples:<br>- `--parameter-overrides ParameterKey=hello,ParameterValue=world`<br>- `--parameter-overrides ParameterKey=hello,ParameterValue=world ParameterKey=example1,ParameterValue=example2 ParameterKey=apple,ParameterValue=banana` |
| `--profile TEXT` | The specific profile from your credential file that gets AWS credentials. |
| `--region TEXT` | The AWS Region to deploy to. For example, us-east-1. |
| `--runtime TEXT` | Uses the specified runtime to invoke a Lambda function locally. This overrides the runtime defined in the `template.yml` file. This also allows testing Lambda functions with different runtimes without modifying the original function configuration. |
| `--save-params` | Save the parameters that you provide at the command line to the AWS SAM configuration file. |
| `--shutdown` | Emulates a shutdown event after the invoke completes, in order to test extension handling of shutdown behavior. |
| `--skip-prepare-infra` | Skips the preparation stage if no infrastructure changes have been made. Use with the `--hook-name` option. |
| `--skip-pull-image` | By default, the AWS SAM CLI checks Lambda's latest remote runtime environment and updates your local image automatically to keep in sync.<br>Specify this option to skip pulling down the latest Docker image for your Lambda runtime environment. |
| `--template, -t PATH` | The AWS SAM template file.<br>This option is not compatible with `--hook-name`.<br>If you specify this option, AWS SAM loads only the template and the local resources that it points to. |
| `--tenant-id TEXT` | The tenant ID for multi-tenant Lambda functions. Used to ensure compute isolation between different tenants. Required when invoking functions configured with tenant isolation mode. |
| `--terraform-plan-file` | The relative or absolute path to your local Terraform plan file when using the AWS SAM CLI with Terraform Cloud. This option requires that `--hook-name` be set to `terraform`. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-invoke.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-local-invoke.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; links are written as absolute URLs of the official pages; the option definition list is written as a table, with paragraphs and list items separated by `<br>` and `|` escaped; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; line breaks in the text outside the table are written as paragraph breaks; term labels are written as their own paragraphs; spaces at the start or end of code spans are removed; non-breaking spaces are written as spaces; the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 29 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.

## Related

- [README](./README.md)
- [Introduction to testing with sam local invoke](../test-and-debug/using-sam-cli-local-invoke.md)
- [sam local generate-event](./sam-cli-command-reference-sam-local-generate-event.md)
- [sam local start-api](./sam-cli-command-reference-sam-local-start-api.md)
- [sam local start-lambda](./sam-cli-command-reference-sam-local-start-lambda.md)
