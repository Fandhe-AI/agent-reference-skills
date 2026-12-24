---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/set.html
---

# set

## Signature / Usage

### Description

Set one environment variable, replacing it if it already exists. Pass `--secret` to store it as a secret: the value is then read from a hidden prompt, or from standard input when piped, so it never appears in your shell history. Repeat -e to set the variable in several environments at once.

A variable with the same name as one provided by an integration cannot be set, because its value comes from the integration.

When the backend settings in amplify.jsonc reference the variable as ${env:NAME} (a secret in backend.auth, for example) and it ends up with scope ALL, the command warns that the build and the runtime receive it too, and shows the command that sends it to the backend only.

### Synopsis

```
  set
key <value>
[<value>]
[--secret]
[--type <value>]
[--comment <value>]
[--scope <value>]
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

**Example 1: To set an environment variable**

The following `var set` example sets one environment variable in the
`preview` environment, replacing it if it already exists. The name and the
value are separate arguments. Variables take effect on the next deployment.

```bash
aws amplifygen3 var set API_URL https://api.example.com \
    --app my-app \
    --env preview
```

Output:

```
Set API_URL in preview environment
```

`--env` defaults to `preview`, so you can leave it out when that is the
target.

**Example 2: To set a secret environment variable**

The following `var set` example stores a sensitive value. Leave the value off
the command line when you pass `--secret`: it is read from a hidden prompt,
or from standard input when piped, so it never reaches your shell history.
Later reads such as `var get` and `var list` mask it.

```bash
aws amplifygen3 var set DB_PASSWORD \
    --app my-app \
    --env production \
    --secret
```

Output:

```
Set DB_PASSWORD in production environment
```

To pipe the value instead of typing it at the prompt, send it on standard
input:

Adapted (not in the official docs): the value is read with `read -rs` and passed through a variable, instead of being written in the command, so that it does not stay in the shell history.

```bash
read -rs secret_value
printf '%s' "${secret_value}" | aws amplifygen3 var set DB_PASSWORD \
    --app my-app \
    --env production \
    --secret
```

**Example 3: To set a variable in several environments**

The following `var set` example sets the same variable in two environments in
one call by repeating `--env`.

```bash
aws amplifygen3 var set LOG_LEVEL debug \
    --app my-app \
    --env preview \
    --env staging
```

Output:

```
preview
staging
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `key` | string, required | — | Name of the variable. Starts with a letter and contains only letters, digits, and underscores, up to 128 characters. |
| `value` | string | — | Value of the variable, up to 4096 characters. Leave it out with `--secret`; the value is then read from a hidden prompt or from standard input. |
| `--secret` | boolean | — | Store the variable as a secret. Its value is read from a hidden prompt, or from standard input when piped, and is never displayed after it is stored. Same as `--type` SENSITIVE. |
| `--type` | string | — | ‘PLAINTEXT’ (the default) or ‘SENSITIVE’. ‘SENSITIVE’ is the same as `--secret`.<br>• `PLAINTEXT`<br>• `SENSITIVE` |
| `--comment` | string | — | Note to store with the variable, up to 1024 characters. |
| `--scope` | string | — | Where the variable is delivered. A new variable defaults to ‘ALL’ (the build and the runtime). ‘BACKEND’ sends it only to the app’s backend, never to the build or the runtime, which is what an auth config needs to reference it as ${env:NAME} (with `--secret`). Left out, an existing variable keeps the scope it already has.<br>• `ALL`<br>• `BACKEND` |
| `--app` | string | — | App name. If omitted, the name is read from amplify.jsonc in the current directory, then package.json, then the current directory name. Shorthand: -a. |
| `--env` | string | — | Environment to set the variable in. Defaults to preview. Repeat the flag for several environments, for example -e preview -e production. Shorthand: -e. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/set.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/set.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- The piped example is adapted: the official command is `printf 'hunter2' | ...`, which records the value in the shell history when a real value replaces the sample. The adapted commands were not run.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [var](./var.md)
- [var-download](./var-download.md)
- [var-get](./var-get.md)
- [var-list](./var-list.md)
- [var-unset](./var-unset.md)
- [var-upload](./var-upload.md)
