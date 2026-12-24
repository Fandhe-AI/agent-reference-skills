---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/add.html
---

# add

## Signature / Usage

### Description

Add a backend to the app in the current directory: activate the backend block in amplify.jsonc and scaffold the local backend beside it (the migrations/ and .secrets/ directories, an amplify.local.json app file, and a gitignored local database password), then install the backend client SDK when the directory has a package.json. For a Next.js app it also adds @aws-amplifygen3/adapter-nextjs as a devDependency, as init does.

This is the same thing `aws amplifygen3 local init --type fullstack` does, under the name that says what it is for. An app that already has a backend keeps the block it has, so running this twice is safe.

The app has to exist first: with no amplify.jsonc in the directory this fails and points at `aws amplifygen3 local init`, rather than creating an app as a side effect of adding a backend. Like `aws amplifygen3 local init`, it rewrites amplify.jsonc, so comments you added outside the deploy and backend blocks are not kept. No cloud resources are created; use `aws amplifygen3 deploy` for that.

### Synopsis

```
  add
[--config <value>]
[--skip-install]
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

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--config` | string | — | Path to the configuration file. Defaults to amplify.jsonc in the current directory. |
| `--skip-install` | boolean | — | Leave package.json alone: do not install the backend client SDK packages or, for a Next.js app, the Next.js adapter, whose install command it prints instead. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/add.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/add.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.

## Related

- [local-backend](./local-backend.md)
- [local-backend-seed](./local-backend-seed.md)
- [local-backend-user](./local-backend-user.md)
