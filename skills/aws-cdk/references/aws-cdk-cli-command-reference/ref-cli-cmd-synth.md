---
source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-synth.html
---

# `cdk synthesize`

## Signature / Usage

Synthesize a CDK app to produce a cloud assembly, including an AWS CloudFormation template for each stack.

Cloud assemblies are files that include everything needed to deploy your app to your AWS environment. For example, it includes a CloudFormation template for each stack in your app, and a copy of the file assets or Docker images that you reference in your app.

If your app contains a single stack or if a single stack is provided as an argument, the CloudFormation template will also be displayed in the standard output (`stdout`) in YAML format.

If your app contains multiple stacks, `cdk synth` will synthesize the cloud assembly to `cdk.out`.

### Usage

```
cdk synthesize <arguments> <options>
```

### Arguments

 **CDK stack ID**   
The construct ID of the CDK stack from your app to synthesize.  
 *Type*: String  
 *Required*: No

### Examples

#### Synthesize the cloud assembly for a CDK stack with logical ID MyStackName and output the CloudFormation template to stdout

```
$ cdk synth MyStackName
```

#### Synthesize the cloud assembly for all stacks in a CDK app and save them into cdk.out

```
$ cdk synth
```

#### Synthesize the cloud assembly for MyStackName, but don’t include dependencies

```
$ cdk synth MyStackName --exclusively
```

#### Synthesize the cloud assembly for MyStackName, but don’t output the CloudFormation template to stdout

```
$ cdk synth MyStackName --quiet
```

## Options / Props

For a list of global options that work with all CDK CLI commands, see [Global options](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd.html#ref-cli-cmd-options).

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `--exclusively, -e` | BOOLEAN | — | Only synthesize requested stacks, don’t include dependencies. |
| `--help, -h` | BOOLEAN | — | Show command reference information for the `cdk synthesize` command. |
| `--quiet, -q` | BOOLEAN | `false` | Do not output the CloudFormation template to `stdout`.<br>This option can be configured in the CDK project’s `cdk.json` file. The following is an example:<br>`{ "quiet": true }` |
| `--validation` | BOOLEAN | `true` | Validate the generated CloudFormation templates after synthesis by performing additional checks.<br>You can also configure this option through the `validateOnSynth` attribute or `CDK_VALIDATION` environment variable. |

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-synth.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-synth.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)

## Related

- [aws-cdk-cli-command-reference](./README.md)
- [AWS CDK CLI command reference](./ref-cli-cmd.md)
- [CDK CLI overview](../overview/cli.md)
