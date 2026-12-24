---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/logs-config/get.html
---

# get

## Signature / Usage

### Description

Show the log sampling settings of an environment. For access logs and firewall (AWS WAF) logs, it shows whether delivery to CloudWatch Logs and to Amazon S3 is on and the percentage of requests recorded, for firewall logs, which requests are recorded, and for database logs, whether delivery to CloudWatch Logs and to Amazon S3 is on, the percentage recorded, and the S3 bucket. Change these settings with `aws amplifygen3 logs-config edit`.

### Synopsis

```
  get
[--env <value>]
[--app <value>]
[--config <value>]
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

**To show an environment’s log sampling settings**

The following `logs-config get` example shows, for access logs and firewall
(AWS WAF) logs, whether delivery to CloudWatch Logs and to Amazon S3 is on and
what percentage of requests is recorded. For firewall logs it also shows which
requests are recorded.

```bash
aws amplifygen3 logs-config get \
    --app my-app \
    --env production
```

Output:

```
App:         my-app
Environment: production

Access logs
  Destination  Status          Sampling rate
  CloudWatch   Not configured  -
  S3           Not configured  -

Firewall (WAF) logs
  Destination  Status          Sampling rate  Scope
  CloudWatch   Not configured  -              -
  S3           Not configured  -              -
```

A destination that has never been configured reports `Not configured` and
`-` rather than a rate. To change these settings, use
`aws amplifygen3 logs-config edit`.

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--env` | string | — | Environment to show. Defaults to preview. Shorthand: -e. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/logs-config/get.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/logs-config/get.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [logs-config](./logs-config.md)
- [logs-config-edit](./logs-config-edit.md)
