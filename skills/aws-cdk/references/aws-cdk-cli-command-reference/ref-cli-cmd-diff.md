---
source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-diff.html
---

# `cdk diff`

## Signature / Usage

Perform a diff to see infrastructure changes between AWS CDK stacks.

This command is typically used to compare differences between the current state of stacks in your local CDK app against deployed stacks. However, you can also compare a deployed stack with any local AWS CloudFormation template.

### Usage

```
$ cdk diff <arguments> <options>
```

### Arguments

 **CDK stack ID**   
The construct ID of the CDK stack from your app to perform a diff.  
 *Type*: String  
 *Required*: No

### Examples

#### Diff against the currently deployed stack named MyStackName

The CDK CLI uses the following symbols in the diff output:
- `[+]` – Identifies code or resources that will be added if you deploy your changes.
- `[-]` – Identifies code or resources that will be removed if you deploy your changes.
- `[~]` – Identifies a resource or property that will be modified if you deploy your changes.

The following is an example that shows a diff of local changes to a Lambda function:

```
$ cdk diff MyStackName
start: Building <asset-hash>:<account:Region>
success: Built <asset-hash>:<account:Region>
start: Publishing <asset-hash>:<account:Region>
success: Published <asset-hash>:<account:Region>
Hold on while we create a read-only change set to get a diff with accurate replacement information (use --method=template to use a less accurate but faster template-only diff)
Stack MyStackName
Resources
[~] AWS::Lambda::Function HelloWorldFunction <resource-logical-ID>
 └─ [~] Code
     └─ [~] .ZipFile:
         ├─ [-]
        exports.handler = async function(event) {
          return {
            statusCode: 200,
            body: JSON.stringify('Hello World!'),
          };
        };

         └─ [+]
        exports.handler = async function(event) {
          return {
            statusCode: 200,
            body: JSON.stringify('Hello from CDK!'),
          };
        };



✨  Number of stacks with differences: 1
```

A `[~]` indicator for resources that will be modified does not always mean a full resource replacement:
- Some resource properties, like `Code`, will update the resource.
- Some resource properties, like `FunctionName`, may cause a full resource replacement.

#### Diff against a specific CloudFormation template

```
$ cdk diff MyStackName --app='node bin/main.js' --template='./MyStackNameTemplate.yaml'
```

#### Diff a local stack with its deployed stack. don’t print to stdout if no changes are detected

```
$ cdk diff MyStackName --app='node bin/main.js' --quiet
```

## Options / Props

For a list of global options that work with all CDK CLI commands, see [Global options](https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd.html#ref-cli-cmd-options).

| Option | Type | Default | Description |
| --- | --- | --- | --- |
| `--method, -m` | STRING | `auto` | Specifies how to compute the diff.<br>- `auto` – Default. Creates an AWS CloudFormation change set to display accurate replacement information. If the change set can’t be created (for example, due to missing permissions), falls back to a template-only diff. Uses the deploy role.<br>- `change-set` – Always creates a change set and fails if it can’t be created. Use this when you need guaranteed accuracy. Uses the deploy role.<br>- `template` – Compares CloudFormation templates directly. Faster, but less accurate. Any change detected to properties that require resource replacement is displayed as a resource replacement, even if the change is purely cosmetic. Uses the lookup role. |
| `--change-set` | BOOLEAN | — | *(deprecated)*<br>Specifies whether to create a change set to analyze resource replacements. Use `--method` instead. |
| `--change-set` | — | — | maps to `--method=auto`. `--no-change-set` maps to `--method=template`. |
| `--context-lines` | NUMBER | `3` | Number of context lines to include in arbitrary JSON diff rendering. |
| `--exclusively, -e` | BOOLEAN | — | Only diff requested stacks and don’t include dependencies. |
| `--fail` | BOOLEAN | — | Fail and exit with a code of `1` if differences are detected. |
| `--help, -h` | BOOLEAN | — | Show command reference information for the `cdk diff` command. |
| `--processed` | BOOLEAN | `false` | Specify whether to compare against the template with CloudFormation transforms already processed. |
| `--quiet, -q` | BOOLEAN | `false` | Do not print the CDK stack name and default `cdk diff` message to `stdout` when no changes are detected. |
| `--security-only` | BOOLEAN | `false` | Only diff for broadened security changes. |
| `--strict` | BOOLEAN | `false` | Modify `cdk diff` behavior to be more precise or stringent. When true, the CDK CLI will not filter out ` AWS::CDK::Metadata` resources or unreadable non-ASCII characters. |
| `--template` | STRING | — | The path to the CloudFormation template to compare a CDK stack with. Implies `--method=template`. |

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-diff.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/ref-cli-cmd-diff.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Corrected from the official docs: the example used `--template-path`, which is not a `cdk diff` option; it was changed to `--template` as listed in the options table.

## Related

- [aws-cdk-cli-command-reference](./README.md)
- [AWS CDK CLI command reference](./ref-cli-cmd.md)
- [CDK CLI overview](../overview/cli.md)
