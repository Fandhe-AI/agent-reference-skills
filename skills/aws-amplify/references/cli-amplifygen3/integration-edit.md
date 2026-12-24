---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/edit.html
---

# edit

## Signature / Usage

### Description

Change an existing integration. Use `--prefix` or `--no-prefix` to rename the environment variables it passes to your app; this is the only change for s3, dsql, and bedrock integrations. For custom integrations you can also add, change, or remove the variables themselves; variables you do not mention stay as they are. The app gets the changes the next time each connected environment is deployed.

With no change flags, the command lets you pick what to change interactively; in CI (CI=true), where it cannot prompt, it fails instead. The interactive prompt changes the prefix and plaintext variables only. To set a secret, pass `--integ-secret-env-var` with `--integ-secret-env-file`.

The resource an integration points to and its tags cannot be changed. To use a different resource, delete the integration and connect a new one.

### Synopsis

```
  edit
--name <value>
[--id <value>]
[--arn <value>]
[--prefix <value>]
[--no-prefix]
[--integ-env-var <value>]
[--integ-secret-env-var <value>]
[--integ-secret-env-file <value>]
[--integ-env-var-unset <value>]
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

**Example 1: To rename the variables an integration passes to your app**

The following `integration edit` example adds a prefix, so an S3
integration’s `BUCKET_NAME` reaches the app as `UPLOADS_BUCKET_NAME`. A
prefix is the only change available for `s3`, `dsql`, and `bedrock`
integrations.

```bash
aws amplifygen3 integration edit \
    --name uploads-bucket \
    --prefix UPLOADS
```

Output:

```
Edited integration 'uploads-bucket'
```

**Example 2: To remove a prefix**

The following `integration edit` example drops the prefix, so the variables
reach the app under their original names.

```bash
aws amplifygen3 integration edit \
    --name uploads-bucket \
    --no-prefix
```

Output:

```
Edited integration 'uploads-bucket'
```

**Example 3: To change the variables of a custom integration**

The following `integration edit` example changes the variables of a
`custom` integration. Variables you do not mention stay as they are.

```bash
aws amplifygen3 integration edit \
    --name payments-api \
    --integ-env-var PAYMENTS_URL=https://payments.example.com \
    --integ-env-var-unset LEGACY_URL
```

Output:

```
Edited integration 'payments-api'
```

The app receives the changes the next time each connected environment is
deployed.

Add or update plaintext variables (unmentioned variables are left untouched):

```
$ aws amplifygen3 integration edit --name my-queue \
    --integ-env-var BATCH_SIZE=20
```

Rotate a secret: name the key, supply the new value in a dotenv file (only the named keys are read from the file):

```
$ aws amplifygen3 integration edit --name my-queue \
    --integ-secret-env-var DLQ_WEBHOOK \
    --integ-secret-env-file .env.local
```

Delete a variable:

```
$ aws amplifygen3 integration edit --name my-queue \
    --integ-env-var-unset QUEUE_URL
```

Rename the deployed name of every variable in one call (values are not re-sent; BATCH_SIZE deploys as BACKEND_BATCH_SIZE), or reset the names with `--no-prefix`:

```
$ aws amplifygen3 integration edit --name my-queue --prefix BACKEND
$ aws amplifygen3 integration edit --name my-queue --no-prefix
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--name` | string, required | — | Name of the integration to edit. Shorthand: -n. |
| `--id` | string | — | Not editable: an integration always points to the resource it was created with. To use a different resource, delete the integration and connect a new one. |
| `--arn` | string | — | Not editable: an integration always points to the resource it was created with. To use a different resource, delete the integration and connect a new one. |
| `--prefix` | string | — | Prefix added to the name of every environment variable the integration passes to your app, so KEY is deployed as PREFIX_KEY. Start with an uppercase letter, then use uppercase letters, digits, and underscores. Values are not changed. Cannot be combined with `--no-prefix`. |
| `--no-prefix` | boolean | — | Remove the prefix, so every environment variable goes back to its original name. Cannot be combined with `--prefix`. |
| `--integ-env-var` | string | — | Add or change a plaintext environment variable, as KEY=VALUE. VALUE cannot be empty. Repeat the flag for more. Custom integrations only. |
| `--integ-secret-env-var` | string | — | Add or change a secret environment variable, by name. Repeat the flag for more. The value is read from the file given with `--integ-secret-env-file`, so it never appears in your shell history. Custom integrations only. |
| `--integ-secret-env-file` | string | — | Path to a dotenv file, one KEY=VALUE per line (the same format as `aws amplifygen3 var upload`). Only the keys named with `--integ-secret-env-var` are read; other keys are ignored. Custom integrations only. |
| `--integ-env-var-unset` | string | — | Remove an environment variable, by name. Repeat the flag for more. A variable cannot be set and removed in the same command. Custom integrations only. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/edit.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/edit.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- The source page has 2 `Examples` sections; they are merged under one heading in source order.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [integration-delete](./integration-delete.md)
- [integration-disconnect](./integration-disconnect.md)
- [integration-get](./integration-get.md)
- [integration-list](./integration-list.md)
