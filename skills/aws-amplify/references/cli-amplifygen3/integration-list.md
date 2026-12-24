---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/list.html
---

# list

## Signature / Usage

### Description

List the integrations in your AWS account and Region. Shows each integration’s name, type, when it was last updated, and the apps it is connected to ("-" if none). The type is shown as its full ID, for example aws:s3:bucket for an s3 integration. To see which environments of each app use an integration, run `aws amplifygen3 integration get --name NAME`.

### Synopsis

```
  list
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

### Options

*None*

### Examples

**To list your integrations**

The following `integration list` example lists the integrations in your AWS
account and Region, with each one’s name, type, the time it was last updated,
and the apps it is connected to. `-` means it is connected to no app. Times
are shown in your local time zone.

```bash
aws amplifygen3 integration list
```

Output:

```
NAME            TYPE               UPDATED AT            APPS
uploads-bucket  aws:s3:bucket      2025-03-28 10:42 PDT  my-app
claude          aws:bedrock:model  2025-03-20 16:05 PDT  -
```

The type is shown as its full ID, for example `aws:s3:bucket` for an `s3`
integration. To see which environments of each app use an integration, use
`aws amplifygen3 integration get --name NAME`.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/list.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/integration/list.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- Curly double quotes that the source renders (U+201C and U+201D) are written as straight double quotes so that names and values can be copied.

## Related

- [integration-delete](./integration-delete.md)
- [integration-disconnect](./integration-disconnect.md)
- [integration-edit](./integration-edit.md)
- [integration-get](./integration-get.md)
