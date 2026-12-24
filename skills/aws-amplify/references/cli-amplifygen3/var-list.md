---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/list.html
---

# list

## Signature / Usage

### Description

List the environment variables of an environment, sorted by name. Secrets are shown as `******`; their values cannot be revealed, including with `--output`. A variable scoped to the build, the runtime or the backend shows its scope after the value. Variables provided by integrations are left out unless you pass `--all`, which also names the integration each one comes from.

### Synopsis

```
  list
[--all]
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

**Example 1: To list an environment’s variables**

The following `var list` example lists the variables of an environment,
sorted by name, one `KEY=value` per line. Secrets are masked; their values
cannot be revealed, including with `--output`.

```bash
aws amplifygen3 var list \
    --app my-app \
    --env production
```

Output:

```
API_URL=https://api.example.com
DB_PASSWORD=********
LOG_LEVEL=info
```

**Example 2: To include variables provided by integrations**

The following `var list` example also lists the variables that integrations
contribute, such as the bucket name from an S3 integration. These are left out
by default because you do not set them directly.

```bash
aws amplifygen3 var list \
    --app my-app \
    --env production \
    --all
```

Output:

```
API_URL=https://api.example.com
BUCKET_NAME=amzn-s3-demo-bucket  # uploads-bucket
BUCKET_REGION=us-west-2  # uploads-bucket
DB_PASSWORD=********
LOG_LEVEL=info
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--all` | boolean | — | Also list the variables provided by integrations connected to the environment. If one has the same name as a variable you set, your variable is shown. |
| `--app` | string | — | App name. If omitted, the name is read from amplify.jsonc in the current directory, then package.json, then the current directory name. Shorthand: -a. |
| `--env` | string | — | Environment to list the variables of. Defaults to preview. Shorthand: -e. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/list.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/list.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [var](./var.md)
- [var-download](./var-download.md)
- [var-get](./var-get.md)
- [var-set](./var-set.md)
- [var-unset](./var-unset.md)
- [var-upload](./var-upload.md)
