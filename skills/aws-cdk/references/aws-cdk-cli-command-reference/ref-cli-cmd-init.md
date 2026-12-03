---
source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-init.html
---

# `cdk init`

## Signature / Usage

Create a new AWS CDK project from a template.

### Usage

```
$ cdk init <arguments> <options>
```

### Arguments

 **Template type**   
The CDK template type to initialize a new CDK project from.  
- `app` – Template for a CDK application.
- `lib` – Template for an AWS Construct Library.
- `sample-app` – Example CDK application that includes some constructs.
 *Valid values*: `app`, `lib`, `sample-app` 

### Examples

#### List the available template types and languages

```
$ cdk init --list
Available templates:
* app: Template for a CDK Application
   └─ cdk init app --language=[csharp|fsharp|go|java|javascript|python|typescript]
* lib: Template for a CDK Construct Library
   └─ cdk init lib --language=typescript
* sample-app: Example CDK Application with some constructs
   └─ cdk init sample-app --language=[csharp|fsharp|go|java|javascript|python|typescript]
```

#### Create a new CDK app in TypeScript from the library template

```
$ cdk init lib --language=typescript
```

## Options / Props

For a list of global options that work with all CDK CLI commands, see [Global options](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd.html#ref-cli-cmd-options).

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `--generate-only` | BOOLEAN | `false` | Specify this option to generate project files without initiating additional operations such as setting up a git repository, installing dependencies, or compiling the project. |
| `--help, -h` | BOOLEAN | — | Show command reference information for the `cdk init` command. |
| `--language, -l` | STRING | — | The language to be used for the new project. This option can be configured in the project’s `cdk.json` configuration file or at `~/.cdk.json` on your local development machine.<br>*Valid values*: `csharp`, `fsharp`, `go`, `java`, `javascript`, `python`, `typescript` |
| `--list` | BOOLEAN | — | List the available template types and languages. |

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-init.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-init.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)

## Related

- [aws-cdk-cli-command-reference](./README.md)
- [AWS CDK CLI command reference](./ref-cli-cmd.md)
- [CDK CLI overview](../overview/cli.md)
