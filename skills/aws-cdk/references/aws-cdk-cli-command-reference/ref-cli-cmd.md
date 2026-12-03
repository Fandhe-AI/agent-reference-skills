---
source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd.html
---

# AWS CDK CLI command reference

## Signature / Usage

This section contains command reference information for the AWS Cloud Development Kit (AWS CDK) Command Line Interface (CLI). The CDK CLI is also referred to as the CDK Toolkit.

### Usage

```
$ cdk <command> <arguments> <options>
```

### Commands

 ` acknowledge ack `   
Acknowledge a notice by issue number and hide it from displaying again.

 ` bootstrap `   
Prepare an AWS environment for CDK deployments by deploying the CDK bootstrap stack, named `CDKToolkit`, into the AWS environment.

 ` context `   
Manage cached context values for your CDK application.

 ` deploy `   
Deploy one or more CDK stacks into your AWS environment.

 ` destroy `   
Delete one or more CDK stacks from your AWS environment.

 ` diff `   
Perform a diff to see infrastructure changes between CDK stacks.

 ` docs doc `   
Open CDK documentation in your browser.

 ` doctor `   
Inspect and display useful information about your local CDK project and development environment.

 ` drift `   
Detect configuration drift for resources that you define, manage, and deploy using CDK.

 ` flags `   
View and modify your feature flag configurations for the CDK CLI.

 ` import `   
Use AWS CloudFormation resource imports to import existing AWS resources into a CDK stack.

 ` init `   
Create a new CDK project from a template.

 ` list, ls `   
List all CDK stacks and their dependencies from a CDK app.

 ` metadata `   
Display metadata associated with a CDK stack.

 ` migrate `   
Migrate AWS resources, AWS CloudFormation stacks, and AWS CloudFormation templates into a new CDK project.

 ` notices `   
Display notices for your CDK application.

 ` orphan `   
Safely detach resources from a CloudFormation stack without deleting them.

 ` publish-assets `   
Publish assets for the specified CDK stack to their respective destinations without performing a deployment.

 ` refactor `   
Preserve deployed resources when refactoring code in your CDK application.

 ` synthesize, synth `   
Synthesize a CDK app to produce a cloud assembly, including an AWS CloudFormation template for each stack.

 ` watch `   
Continuously watch a local CDK project for changes to perform deployments and hotswaps.

### Providing and configuring options

You can pass options through command-line arguments. For most options, you can configure them in a `cdk.json` configuration file. When you use multiple configuration sources, the CDK CLI adheres to the following precedence:

1. **Command-line values** – Any option provided at the command-line overrides options configured in `cdk.json` files.

1. **Project configuration file** – The `cdk.json` file in your CDK project’s directory.

1. **User configuration file** – The `cdk.json` file located at `~/.cdk.json` on your local machine.

### Passing options at the command line

 **Passing boolean values**   
For options that accept a boolean value, you can specify them in the following ways:  
- Use `true` and `false` values – Provide the boolean value with the command. The following is an example:

  ```
  $ cdk deploy --watch=true
  $ cdk deploy --watch=false
  ```
- Provide the option’s counterpart – Modify the option name by adding `no` to specify a `false` value. The following is an example:

  ```
  $ cdk deploy --watch
  $ cdk deploy --no-watch
  ```
- For options that default to `true` or `false`, you don’t have to provide the option unless you want to change from the default.

## Options / Props

The following options are compatible with all CDK CLI commands.

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `--app, -a` | STRING | — | Provide the command for running your app or cloud assembly directory.<br>*Required*: Conditional (see Notes) |
| `--asset-metadata` | BOOLEAN | `true` | Include `aws:asset:*` AWS CloudFormation metadata for resources that use assets.<br>*Required*: No |
| `--build` | STRING | — | Command for running a pre-synthesis build.<br>*Required*: No |
| `--ca-bundle-path` | STRING | — | Path to a CA certificate to use when validating HTTPS requests.<br>If this option is not provided, the CDK CLI will read from the `AWS_CA_BUNDLE` environment variable.<br>*Required*: No |
| `--ci` | BOOLEAN | `false` | Indicate that CDK CLI commands are being run in a continuous integration (CI) environment.<br>This option modifies the behavior of the CDK CLI to better suit automated operations that are typical in CI pipelines.<br>When you provide this option, logs are sent to `stdout` instead of `stderr`.<br>*Required*: No |
| `--context, -c` | ARRAY | — | Add contextual string parameters as key-value pairs. |
| `--debug` | BOOLEAN | `false` | Enable detailed debugging information. This option produces a verbose output that includes a lot more detail about what the CDK CLI is doing behind the scenes.<br>*Required*: No |
| `--ec2creds, -i` | BOOLEAN | `false` | Force the CDK CLI to try and fetch Amazon EC2 instance credentials.<br>By default, the CDK CLI guesses the Amazon EC2 instance status.<br>*Required*: No |
| `--help, -h` | BOOLEAN | `false` | Show command reference information for the CDK CLI.<br>*Required*: No |
| `--ignore-errors` | BOOLEAN | `false` | Ignore synthesis errors, which will likely produce an output that is not valid.<br>*Required*: No |
| `--json, -j` | BOOLEAN | `false` | Use JSON instead of YAML for AWS CloudFormation templates that are printed to standard output (`stdout`).<br>*Required*: No |
| `--lookups` | BOOLEAN | `true` | Perform context lookups.<br>Synthesis will fail if this value is `false` and context lookups need to be performed.<br>*Required*: No |
| `--no-color` | BOOLEAN | `false` | Remove color and other styling from the console output.<br>*Required*: No |
| `--notices` | BOOLEAN | `true` | Show relevant notices. Use `--no-notices` to suppress them.<br>*Required*: No |
| `--output, -o` | STRING | `cdk.out` | Specify the directory to output the synthesized cloud assembly to.<br>*Required*: No |
| `--path-metadata` | BOOLEAN | `true` | Include `aws::cdk::path` AWS CloudFormation metadata for each resource.<br>*Required*: No |
| `--plugin, -p` | ARRAY | — | Name or path of a node package that extends CDK features. This option can be provided multiple times in a single command.<br>You can configure this option in the project’s `cdk.json` file or at `~/.cdk.json` on your local development machine:<br>An example of the `cdk.json` configuration is shown under "Configuration examples" below the table.<br>*Required*: No |
| `--profile` | STRING | — | Specify the name of the AWS profile, containing your AWS environment information, to use with the CDK CLI.<br>*Required*: No |
| `--proxy` | STRING | Read from `HTTPS_PROXY` environment variable. | Use the indicated proxy.<br>If this option is not provided, the CDK CLI will read from the `HTTPS_PROXY` environment variable.<br>*Required*: No |
| `--role-arn, -r` | STRING | — | The ARN of the IAM role that the CDK CLI will assume when interacting with AWS CloudFormation.<br>*Required*: No |
| `--staging` | BOOLEAN | `true` | Copy assets to the output directory.<br>Specify `false` to prevent the copying of assets to the output directory. This allows the AWS SAM CLI to reference the original source files when performing local debugging.<br>*Required*: No |
| `--strict` | BOOLEAN | `false` | Do not construct stacks that contain warnings.<br>*Required*: No |
| `--trace` | BOOLEAN | `false` | Print trace for stack warnings.<br>*Required*: No |
| `--verbose, -v` | COUNT | — | Show debug logs. You can specify this option multiple times to increase verbosity.<br>*Required*: No |
| `--version` | BOOLEAN | `false` | Show the CDK CLI version number.<br>*Required*: No |
| `--version-reporting` | BOOLEAN | `true` | Include the ` AWS::CDK::Metadata` resource in synthesized AWS CloudFormation templates.<br>*Required*: No |

### Configuration examples

`plugin` in `cdk.json`:

```jsonc
{
  // ...
  "plugin": [ "module_1", "module_2" ],
  // ...
}
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Corrected from the official docs: the source marks `--ca-bundle-path`, `--output`, `--profile` and `--proxy` as `Required: Yes`; they are optional (each has a default or an environment-variable fallback), so they are shown as `No`.
- Corrected from the official docs: the source marks `--app` as `Required: Yes` and shows `--notices` with default `false`. `--app` is only needed by commands that synthesize and may instead come from the `app` key in `cdk.json` (`cdk init`, `cdk doctor` and similar do not need it), so it is shown as conditional. Notices are shown by default and suppressed with `--no-notices` (see `cdk notices`), so the default is `true`.
- Distance: CloudFormation templates themselves are covered by aws-cloudformation; Google Cloud IaC is gcp-iac; CDK for Terraform is out of scope.

## Related

- [aws-cdk-cli-command-reference](./README.md)
- [CDK CLI overview](../overview/cli.md)
