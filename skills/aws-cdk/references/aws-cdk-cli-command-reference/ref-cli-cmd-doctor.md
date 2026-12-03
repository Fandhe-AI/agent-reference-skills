---
source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-doctor.html
---

# `cdk doctor`

## Signature / Usage

Inspect and display useful information about your local AWS CDK project and development environment.

This information can help with troubleshooting CDK issues and should be provided when submitting bug reports.

### Usage

```
$ cdk doctor <options>
```

### Examples

#### Simple example of the `cdk doctor` command

```
$ cdk doctor
ℹ️ CDK Version: 1.0.0 (build e64993a)
ℹ️ AWS environment variables:
  - AWS_EC2_METADATA_DISABLED = 1
  - AWS_SDK_LOAD_CONFIG = 1
```

## Options / Props

For a list of global options that work with all CDK CLI commands, see [Global options](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd.html#ref-cli-cmd-options).

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `--help, -h` | BOOLEAN | — | Show command reference information for the `cdk doctor` command. |

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-doctor.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-doctor.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)

## Related

- [aws-cdk-cli-command-reference](./README.md)
- [AWS CDK CLI command reference](./ref-cli-cmd.md)
- [CDK CLI overview](../overview/cli.md)
