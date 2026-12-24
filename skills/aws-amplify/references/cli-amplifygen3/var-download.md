---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/download.html
---

# download

## Signature / Usage

### Description

Save the variables of an environment to a local dotenv file, replacing the file if it already exists. Variables provided by integrations are included, with the values they have at deploy time.

Secrets are written with an empty value, so no secret is saved on disk. Fill in their values before uploading the file again with `aws amplifygen3 var upload`, which rejects empty values.

### Synopsis

```
  download
[<file>]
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

**To save an environment’s variables to a file**

The following `var download` example writes the variables of an environment
to a local dotenv file, replacing the file if it already exists. Variables
provided by integrations are included, with the values they have at deploy
time.

Adapted (not in the official docs): the file is written to a new directory that only you can access, outside the repository, instead of the current directory, and the directory is printed so that you can find and delete the file later.

```bash
out_dir="$(mktemp -d)"
aws amplifygen3 var download "${out_dir}/.env.production" \
    --app my-app \
    --env production
echo "${out_dir}"
```

Output:

```
Downloaded 4 environment variables to .env.production
```

Secrets are written with an empty value, so no secret is saved on disk. Fill in
their values before uploading the file again with
`aws amplifygen3 var upload`, which rejects empty values.

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `file` | string | — | Path of the dotenv file to write. Defaults to .env in the current directory. |
| `--app` | string | — | App name. If omitted, the name is read from amplify.jsonc in the current directory, then package.json, then the current directory name. Shorthand: -a. |
| `--env` | string | — | Environment to download the variables of. Defaults to preview. Shorthand: -e. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/download.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/download.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- The example is adapted because the downloaded dotenv file holds environment variables: it is written under `mktemp -d` instead of the current directory, so it is not left in a repository. The `Output:` block is the official one, for the unadapted file name.

## Related

- [var](./var.md)
- [var-get](./var-get.md)
- [var-list](./var-list.md)
- [var-set](./var-set.md)
- [var-unset](./var-unset.md)
- [var-upload](./var-upload.md)
