---
source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-context.html
---

# `cdk context`

## Signature / Usage

Manage cached context values for your AWS CDK application.

 *Context* represents the configuration and environment information that can influence how your stacks are synthesized and deployed. Use `cdk context` to do the following:
- View your configured context values.
- Set and manage context values.
- Remove context values.

### Usage

```
$ cdk context <options>
```

## Options / Props

For a list of global options that work with all CDK CLI commands, see [Global options](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd.html#ref-cli-cmd-options).

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `--clear` | BOOLEAN | — | Clear all context. |
| `--force, -f` | BOOLEAN | `false` | Ignore missing key error. |
| `--help, -h` | BOOLEAN | — | Show command reference information for the `cdk context` command. |
| `--reset, -e` | STRING | — | The context key, or its index, to reset. |

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-context.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-context.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)

## Related

- [aws-cdk-cli-command-reference](./README.md)
- [AWS CDK CLI command reference](./ref-cli-cmd.md)
- [CDK CLI overview](../overview/cli.md)
