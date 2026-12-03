---
source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-docs.html
---

# `cdk docs`

## Signature / Usage

Open AWS CDK documentation in your browser.

### Usage

```
$ cdk docs <options>
```

### Options

For a list of global options that work with all CDK CLI commands, see [Global options](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd.html#ref-cli-cmd-options).

 `--browser, -b <STRING>`   
The command to use to open the browser, using `%u` as a placeholder for the path of the file to open.  
 *Default value*: `open %u`

 `--help, -h <BOOLEAN>`   
Show command reference information for the `cdk docs` command.

### Examples

#### Open AWS CDK documentation in Google Chrome

```
$ cdk docs --browser='chrome %u'
```

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-docs.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-docs.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)

## Related

- [aws-cdk-cli-command-reference](./README.md)
- [AWS CDK CLI command reference](./ref-cli-cmd.md)
- [CDK CLI overview](../overview/cli.md)
