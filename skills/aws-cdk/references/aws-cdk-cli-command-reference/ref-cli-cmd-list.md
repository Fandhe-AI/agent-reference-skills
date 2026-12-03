---
source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-list.html
---

# `cdk list`

## Signature / Usage

List all AWS CDK stacks and their dependencies from a CDK app.

### Usage

```
$ cdk list <arguments> <options>
```

### Arguments

 **CDK stack ID**   
The construct ID of the CDK stack from your app to perform this command against.  
 *Type*: String  
 *Required*: No

### Examples

#### List all stacks in the CDK app "node bin/main.js"

```
$ cdk list --app='node bin/main.js'
Foo
Bar
Baz
```

#### List all stacks, including AWS environment details for each stack

```
$ cdk list --app='node bin/main.js' --long
-
    name: Foo
    environment:
        name: 000000000000/bermuda-triangle-1
        account: '000000000000'
        region: bermuda-triangle-1
-
    name: Bar
    environment:
        name: 111111111111/bermuda-triangle-2
        account: '111111111111'
        region: bermuda-triangle-2
-
    name: Baz
    environment:
        name: 333333333333/bermuda-triangle-3
        account: '333333333333'
        region: bermuda-triangle-3
```

## Options / Props

For a list of global options that work with all CDK CLI commands, see [Global options](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd.html#ref-cli-cmd-options).

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `--help, -h` | BOOLEAN | — | Show command reference information for the `cdk list` command. |
| `--long, -l` | BOOLEAN | `false` | Display AWS environment information for each stack. |
| `--show-dependencies, -d` | BOOLEAN | `false` | Display stack dependency information for each stack. |

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-list.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-list.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)

## Related

- [aws-cdk-cli-command-reference](./README.md)
- [AWS CDK CLI command reference](./ref-cli-cmd.md)
- [CDK CLI overview](../overview/cli.md)
