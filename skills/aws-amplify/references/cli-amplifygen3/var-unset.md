---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/unset.html
---

# unset

## Signature / Usage

### Description

Remove one environment variable from one or more environments. If the variable does not exist in an environment, the command fails for that environment and changes nothing there.

### Synopsis

```
  unset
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

**Example 1: To remove a variable**

The following `var unset` example removes one variable from an environment.
The change takes effect on the next deployment.

```bash
aws amplifygen3 var unset LOG_LEVEL \
    --app my-app \
    --env preview
```

Output:

```
Unset LOG_LEVEL in preview environment
```

If the variable does not exist the command fails and nothing is changed.

**Example 2: To remove a variable from several environments**

The following `var unset` example removes the same variable from two
environments in one call by repeating `--env`. Every environment is
attempted even if one fails, each gets its own result line, and the command
exits with 0 only when all of them succeed.

```bash
aws amplifygen3 var unset LOG_LEVEL \
    --app my-app \
    --env preview \
    --env production
```

Output:

```
preview
production
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `key` | string, required | — | Name of the variable to remove. |
| `--app` | string | — | App name. If omitted, the name is read from amplify.jsonc in the current directory, then package.json, then the current directory name. Shorthand: -a. |
| `--env` | string | — | Environment to remove the variable from. Defaults to preview. Repeat the flag for several environments, for example -e preview -e production. Shorthand: -e. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/unset.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/unset.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.

## Related

- [var](./var.md)
- [var-download](./var-download.md)
- [var-get](./var-get.md)
- [var-list](./var-list.md)
- [var-set](./var-set.md)
- [var-upload](./var-upload.md)
