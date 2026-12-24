---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/upload.html
---

# upload

## Signature / Usage

### Description

Upload the variables in a local dotenv file to an environment. Variables in the file are added, or replace ones with the same name; variables in the environment that are not in the file are kept. Variables with the same name as one provided by an integration are skipped, and the command lists them. Every variable needs a value; the command fails on an empty one.

You choose which variables to store as secrets, either in a prompt or with `--secrets`. In CI (CI=true), where it cannot prompt, you must pass `--secrets`.

With several environments, every environment is read before any is written, so one that cannot be read stops the command before anything changes. One secret selection applies to all of them, and each environment gets its own result line.

### Synopsis

```
  upload
[<file>]
[--secrets <value>]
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

**Example 1: To upload variables from a dotenv file**

The following `var upload` example reads a local dotenv file and uploads
every variable in it. Keys present in the file are added or replaced; any
other variables already set on the environment are left untouched.

The command prints each key it is about to send before writing, so you can
stop it before the change lands. Values are never printed.

```bash
aws amplifygen3 var upload .env.production \
    --app my-app \
    --env preview
```

Output:

```
Found 3 variables in .env.production:
  API_URL
  FEATURE_FLAGS
  SENTRY_DSN
Uploaded 3 variables (0 marked as secret)
```

The file argument is optional and defaults to `.env` in the current
directory, so `aws amplifygen3 var upload --app my-app` uploads that file.

**Example 2: To mark uploaded variables as secret**

The following `var upload` example marks two of the uploaded keys as
sensitive, so later reads mask their values. `--secrets` takes a
comma-separated list of names.

```bash
aws amplifygen3 var upload .env.production \
    --app my-app \
    --env production \
    --secrets DB_PASSWORD,SENTRY_DSN
```

Output:

```
Found 3 variables in .env.production:
  API_URL
  DB_PASSWORD
  SENTRY_DSN
Uploaded 3 variables (2 marked as secret)
```

**Example 3: To upload variables to several environments**

The following `var upload` example uploads the same file to two environments
in one call by repeating `--env`. Every environment is read before any is
written, so one that cannot be read stops the command before anything
changes. One `--secrets` list, or one prompt, applies to all of them. Each
environment then gets its own result line, and the command exits with 0 only
when every upload succeeds.

```bash
aws amplifygen3 var upload .env.production \
    --app my-app \
    --env preview \
    --env production \
    --secrets DB_PASSWORD
```

Output:

```
Found 3 variables in .env.production:
  API_URL
  DB_PASSWORD
  SENTRY_DSN
preview
production
```

To write an environment’s variables back out to a local dotenv file, use
`aws amplifygen3 var download`.

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `file` | string | — | Path of the dotenv file to upload, one KEY=VALUE per line (a shell-style export prefix, export KEY=VALUE, is accepted). Defaults to .env in the current directory. |
| `--secrets` | string | — | Comma-separated names of the variables to store as secrets, for example API_KEY,DB_PASSWORD. Skips the prompt. Pass "" to store none of them as secrets. |
| `--scope` | string | — | Where the uploaded variables are delivered, applied to every variable in the file: a dotenv file has no syntax for a per-variable scope. A new variable defaults to ‘ALL’. Left out, an existing variable keeps the scope it already has. To scope one variable on its own, use `aws amplifygen3 var set --scope`.<br>• `ALL`<br>• `BUILD`<br>• `RUNTIME`<br>• `BACKEND` |
| `--app` | string | — | App name. If omitted, the name is read from amplify.jsonc in the current directory, then package.json, then the current directory name. Shorthand: -a. |
| `--env` | string | — | Environment to upload the variables to. Defaults to preview. Repeat the flag for several environments, for example -e preview -e production. Shorthand: -e. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/upload.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/upload.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- Curly double quotes that the source renders (U+201C and U+201D) are written as straight double quotes so that names and values can be copied.

## Related

- [var](./var.md)
- [var-download](./var-download.md)
- [var-get](./var-get.md)
- [var-list](./var-list.md)
- [var-set](./var-set.md)
- [var-unset](./var-unset.md)
