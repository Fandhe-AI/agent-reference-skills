---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/get.html
---

# get

## Signature / Usage

### Description

Show one integration: its type, when it was created, the resource it points to, the environment variables it passes to your app (with the deployed name when a prefix renames one), and the environments of each app it is connected to.

### Synopsis

```
  get
--name <value>
[--include-tags]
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

**To show an integration**

The following `integration get` example shows one integration: its type, when
it was created and last updated, the resource it points to, the environment
variables it passes to your app, and the environments of each app it is
connected to.

```bash
aws amplifygen3 integration get \
    --name uploads-bucket
```

Output:

```
Integration 'uploads-bucket'
  Type:       aws:s3:bucket
  Bucket:     arn:aws:s3:::amzn-s3-demo-bucket
  CreatedAt:  2025-03-20 07:02 PDT
  UpdatedAt:  2025-03-28 10:42 PDT

Environment variables (resolved at deploy time):
  BUCKET_NAME
  BUCKET_REGION

Referenced by:
  my-app
    preview
```

Where a prefix renames a variable, the output shows the deployed name alongside
the original, so you can see what your app actually receives.

Run this before `aws amplifygen3 integration delete`: an integration that is
still connected to an environment cannot be deleted, and this is the command
that tells you where it is connected.

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--name` | string, required | — | Name of the integration to show. Shorthand: -n. |
| `--include-tags` | boolean | — | Also show the tags on the integration. The tags are read with one more call, to ListTagsForResource, which needs the amplifygen3:ListTagsForResource permission. If that call fails, the command fails. With `--output` json, the tags are in Tags. Without this flag, the tags are not read. These are the tags on the integration, not on the resource it points to, such as an S3 bucket. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/get.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/get.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [integration-delete](./integration-delete.md)
- [integration-disconnect](./integration-disconnect.md)
- [integration-edit](./integration-edit.md)
- [integration-list](./integration-list.md)
