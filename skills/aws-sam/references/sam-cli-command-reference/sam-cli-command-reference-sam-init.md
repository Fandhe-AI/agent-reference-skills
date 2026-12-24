---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-init.html
---

# sam init

## Signature / Usage

This page provides reference information for the AWS Serverless Application Model Command Line Interface (AWS SAM CLI) `sam init` command.

- For an introduction to the AWS SAM CLI, see [What is the AWS SAM CLI?](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/what-is-sam-overview.html#what-is-sam-cli)
- For documentation on using the AWS SAM CLI `sam init` command, see [Create your application in AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-init.html).

The `sam init` command provides options to initialize a new serverless application.

> [!IMPORTANT]
> Don't use `sam init` with templates from untrusted sources. A custom template, such as one that you specify with `--location`, can run hooks in your local environment during project generation.

### Usage

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```
$ sam init <options>
```

### Example

For a detailed example and in-depth walkthrough on using the `sam init` subcommand, refer to [Create your application in AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/using-sam-cli-init.html).

## Options / Props

| Name | Description |
| --- | --- |
| `--app-template TEXT` | The identifier of the managed application template that you want to use. If you're not sure, call `sam init` without options for an interactive workflow.<br>This parameter is required if `--no-interactive` is specified and `--location` is not provided.<br>This parameter is available only in AWS SAM CLI version 0.30.0 and later. Specifying this parameter with an earlier version results in an error. |
| `--application-insights \| --no-application-insights` | Activate Amazon CloudWatch Application Insights monitoring for your application. To learn more, see [Using CloudWatch Application Insights to monitor your AWS SAM serverless applications](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/monitor-app-insights.html).<br>The default option is `--no-application-insights`. |
| `--architecture, -a [ x86_64 \| arm64 ]` | The instruction set architecture for your application's Lambda Event Functions. Specify one of `x86_64` or `arm64`. |
| `--base-image [ amazon/dotnet8-base \| amazon/dotnet6-base \| amazon/java25-base \| amazon/java21-base \| amazon/java17-base \| amazon/java17.al2023-base \| amazon/java11-base \| amazon/java11.al2023-base \| amazon/java8.al2023-base \| amazon/nodejs26.x-base \| amazon/nodejs24.x-base \| amazon/nodejs22.x-base \| amazon/nodejs20.x-base \| amazon/nodejs18.x-base \| amazon/nodejs16.x-base \| amazon/python3.15-base \| amazon/python3.14-base \| amazon/python3.13-base \| amazon/python3.12-base \| amazon/python3.11-base \| amazon/python3.10-base \| amazon/python3.9-base \| amazon/python3.8-base \| amazon/ruby4.0-base \| amazon/ruby3.4-base \| amazon/ruby3.3-base \| amazon/ruby3.2-base ]` | The base image of your application. This option applies only when the package type is `Image`.<br>This parameter is required if `--no-interactive` is specified, `--package-type` is specified as `Image`, and `--location` is not specified. |
| `--config-env TEXT` | The environment name specifying the default parameter values in the configuration file to use. The default value is "default". For more information about configuration files, see [AWS SAM CLI configuration file](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html). |
| `--config-file PATH` | The path and file name of the configuration file containing default parameter values to use. The default value is "samconfig.toml" in the root of the project directory. For more information about configuration files, see [AWS SAM CLI configuration file](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-sam-cli-config.html). |
| `--debug` | Turns on debug logging to print debug messages that the AWS SAM CLI generates, and to display timestamps. |
| `--dependency-manager, -d [ gradle \| mod \| maven \| bundler \| npm \| cli-package \| pip ]` | The dependency manager of your Lambda runtime. |
| `--extra-content` | Override any custom parameters in the template's `cookiecutter.json` configuration, for example, `{"customParam1": "customValue1", "customParam2":"customValue2"}`. |
| `--help, -h` | Shows this message and exits. |
| `--location, -l TEXT` | The template or application location (Git, Mercurial, HTTP/HTTPS, .zip file, path).<br>This parameter is required if `--no-interactive` is specified and `--runtime`, `--name`, and `--app-template` are not provided.<br>For Git repositories, you must use the location of the root of the repository.<br>For local paths, the template must be in either .zip file or [Cookiecutter](https://cookiecutter.readthedocs.io/en/latest/README.html) format. |
| `--name, -n TEXT` | The name of your project to be generated as a directory.<br>This parameter is required if `--no-interactive` is specified and `--location` is not provided. |
| `--no-input` | Disables Cookiecutter prompting and accepts the vcfdefault values that are defined in the template configuration. |
| `--no-interactive` | Disable interactive prompting for init parameters, and fail if any required values are missing. |
| `--output [ text \| json ]` | The format of the command output:<br>- `text` – Prints regular, human-readable output. This is the default value.<br>- `json` – Prints structured, machine-readable output. Use this format when you want to consume the output programmatically, such as in CI/CD pipelines, IDE extensions, and AI-assisted tools.<br>When you specify `--output json`, the AWS SAM CLI prints a single JSON object after the command completes. On success, this object includes fields such as the project directory and the template file. You can chain the output into subsequent commands such as `sam build`. On failure, it includes an `error` object that describes what went wrong.<br>The `--output json` option isn't compatible with the interactive workflow. To use it, specify a fully non-interactive run by providing all of the required options. |
| `--output-dir, -o PATH` | The location where the initialized application is output. |
| `--package-type [ Zip \| Image ]` | The package type of the example application. `Zip` creates a .zip file archive, and `Image` creates a container image. |
| `--runtime, -r [ dotnet8 \| dotnet6 \| java25 \| java21 \| java17 \| java17.al2023 \| java11 \| java11.al2023 \| java8.al2023 \| nodejs26.x \| nodejs24.x \| nodejs22.x \| nodejs20.x \| nodejs18.x \| nodejs16.x \| python3.15 \| python3.14 \| python3.13 \| python3.12 \| python3.11 \| python3.10 \| python3.9 \| python3.8 \| ruby4.0 \| ruby3.4 \| ruby3.3 \| ruby3.2 ]` | The Lambda runtime of your application. This option applies only when the package type is `Zip`.<br>This parameter is required if `--no-interactive` is specified, `--package-type` is specified as `Zip`, and `--location` is not specified. |
| `--save-params` | Save the parameters that you provide at the command line to the AWS SAM configuration file. |
| `--tracing \| --no-tracing` | Activate AWS X-Ray tracing for your Lambda functions. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-init.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-cli-command-reference-sam-init.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the source anchor tags are removed; links are written as absolute URLs of the official pages; the option definition list is written as a table, with paragraphs and list items separated by `<br>` and `|` escaped; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; non-breaking spaces are written as spaces; the wording is unchanged.
- Adapted from the official docs: the source Markdown twin wraps 13 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| .NET 8 |  dotnet8  | Amazon Linux 2023 |  Nov 10, 2026  |  Jul 29, 2027  |  Aug 31, 2027  |" in its "Deprecated runtimes" table; the `--base-image` or `--runtime` values on this page include it.
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| Python 3.10 |  python3.10  | Amazon Linux 2 |  Oct 31, 2026  |  Jul 29, 2027  |  Aug 31, 2027  |" in its "Deprecated runtimes" table; the `--base-image` or `--runtime` values on this page include it.
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| Node.js 20 |  nodejs20.x  | Amazon Linux 2023 |  Apr 30, 2026  |  Jul 29, 2027  |  Aug 31, 2027  |" in its "Deprecated runtimes" table; the `--base-image` or `--runtime` values on this page include it.
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| Ruby 3.2 |  ruby3.2  | Amazon Linux 2 |  Mar 31, 2026  |  Jul 29, 2027  |  Aug 31, 2027  |" in its "Deprecated runtimes" table; the `--base-image` or `--runtime` values on this page include it.
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| Python 3.9 |  python3.9  | Amazon Linux 2 |  Dec 15, 2025  |  Jul 29, 2027  |  Aug 31, 2027  |" in its "Deprecated runtimes" table; the `--base-image` or `--runtime` values on this page include it.
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| Node.js 18 |  nodejs18.x  | Amazon Linux 2 |  Sep 1, 2025  |  Jul 29, 2027  |  Aug 31, 2027  |" in its "Deprecated runtimes" table; the `--base-image` or `--runtime` values on this page include it.
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| .NET 6 |  dotnet6  | Amazon Linux 2 |  Dec 20, 2024  |  Jul 29, 2027  |  Aug 31, 2027  |" in its "Deprecated runtimes" table; the `--base-image` or `--runtime` values on this page include it.
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| Python 3.8 |  python3.8  | Amazon Linux 2 |  Oct 14, 2024  |  Jul 29, 2027  |  Aug 31, 2027  |" in its "Deprecated runtimes" table; the `--base-image` or `--runtime` values on this page include it.
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| Node.js 16 |  nodejs16.x  | Amazon Linux 2 |  Jun 12, 2024  |  Jul 29, 2027  |  Aug 31, 2027  |" in its "Deprecated runtimes" table; the `--base-image` or `--runtime` values on this page include it.

## Related

- [README](./README.md)
- [Create your application in AWS SAM](../develop/using-sam-cli-init.md)
- [sam build](./sam-cli-command-reference-sam-build.md)
- [sam pipeline init](./sam-cli-command-reference-sam-pipeline-init.md)
- [AWS SAM CLI configuration file](../reference/serverless-sam-cli-config.md)
