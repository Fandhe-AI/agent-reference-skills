---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/app/list.html
---

# list

## Signature / Usage

### Description

List the Amplify apps in your account, with the time each one was last updated. To see the details of one, run `aws amplifygen3 app get --app NAME`.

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

**To list the apps in your account**

The following `app list` example lists every Amplify app in the account,
with the time each one was last updated. Times are shown in your local time
zone.

```bash
aws amplifygen3 app list
```

Output:

```
NAME            UPDATED AT
my-app          2025-04-01 02:15 PDT
marketing-site  2025-03-28 10:42 PDT
```

To see the details of one app, including its build settings and environments,
use `aws amplifygen3 app get --app my-app`.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/app/list.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/app/list.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.

## Related

- [app](./app.md)
- [app-create](./app-create.md)
- [app-delete](./app-delete.md)
- [app-edit](./app-edit.md)
- [app-get](./app-get.md)
