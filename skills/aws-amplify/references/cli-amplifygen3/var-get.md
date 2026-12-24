---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/get.html
---

# get

## Signature / Usage

### Description

Show the value of one environment variable. A secret is shown as `******`; its value cannot be revealed, including with `--output`. `--output` also shows the type and scope. The command fails if the variable does not exist.

### Synopsis

```
  get
key <value>
[--app <value>]
[--env <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Examples

**Example 1: To show one variable’s value**

The following `var get` example prints the value of a single variable, with
no surrounding text, so it can be captured in a shell variable.

```bash
aws amplifygen3 var get API_URL \
    --app my-app \
    --env production
```

Output:

```
https://api.example.com
```

**Example 2: To read a secret variable**

The following `var get` example reads a secret variable. A secret’s value
cannot be revealed, including with `--output`; the command prints a mask
instead.

```bash
aws amplifygen3 var get DB_PASSWORD \
    --app my-app \
    --env production
```

Output:

```
********
```

The command fails if the variable does not exist, so a script can tell "unset"
apart from "set to an empty value".

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `key` | string, required | — | Name of the variable to show. |
| `--app` | string | — | App name. If omitted, the name is read from amplify.jsonc in the current directory, then package.json, then the current directory name. Shorthand: -a. |
| `--env` | string | — | Environment to read the variable from. Defaults to preview. Shorthand: -e. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/get.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/get.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- Curly double quotes that the source renders (U+201C and U+201D) are written as straight double quotes so that names and values can be copied.

## Related

- [var](./var.md)
- [var-download](./var-download.md)
- [var-list](./var-list.md)
- [var-set](./var-set.md)
- [var-unset](./var-unset.md)
- [var-upload](./var-upload.md)
