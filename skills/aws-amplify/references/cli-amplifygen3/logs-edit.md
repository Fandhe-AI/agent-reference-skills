---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/logs/edit.html
---

# edit

## Signature / Usage

### Description

Change the log sampling settings of an environment: the percentage of requests recorded in access logs and firewall (AWS WAF) logs, set separately for CloudWatch Logs and Amazon S3, and which requests the firewall logs record. It also sets the sampling rates of the backend’s database (Postgres) logs for CloudWatch Logs and Amazon S3. For every log type, a rate of 0 turns that delivery off. Settings you do not pass are kept, except that the CloudWatch access-log rate is set to 5 if the environment has none yet.

Logs delivered to Amazon S3 need a bucket: name your own with `--access-log-s3-bucket`, `--firewall-log-s3-bucket` or `--database-log-s3-bucket`, or pass `--managed-bucket` to use the app’s managed bucket for each log type: the one its other environments deliver to, or a new one when none has it yet. Once an environment has a bucket, it is kept until you name another.

With no flags, the command shows the current settings and lets you pick which to change; in CI (CI=true), where it cannot prompt, it fails instead. To change other environment settings, use `aws amplifygen3 env edit`.

### Synopsis

```
  edit
[--env <value>]
[--access-log-cwl-sampling-rate <value>]
[--access-log-s3-sampling-rate <value>]
[--firewall-log-cwl-sampling-rate <value>]
[--firewall-log-s3-sampling-rate <value>]
[--firewall-log-scope <value>]
[--database-log-cwl-sampling-rate <value>]
[--database-log-s3-sampling-rate <value>]
[--access-log-s3-bucket <value>]
[--firewall-log-s3-bucket <value>]
[--database-log-s3-bucket <value>]
[--managed-bucket]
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

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--env` | string | — | Environment to change. Defaults to preview. Shorthand: -e. |
| `--access-log-cwl-sampling-rate` | string | — | Percentage of requests (0 to 100) recorded in the access logs sent to CloudWatch Logs. 0 turns these logs off. If omitted and the environment has no rate yet, 5 is used. |
| `--access-log-s3-sampling-rate` | string | — | Percentage of requests (0 to 100) recorded in the access logs sent to Amazon S3. 0 turns these logs off. |
| `--firewall-log-cwl-sampling-rate` | string | — | Percentage of requests (0 to 100) recorded in the firewall (AWS WAF) logs sent to CloudWatch Logs. 0 turns these logs off. |
| `--firewall-log-s3-sampling-rate` | string | — | Percentage of requests (0 to 100) recorded in the firewall (AWS WAF) logs sent to Amazon S3. 0 turns these logs off. |
| `--firewall-log-scope` | string | — | Which requests the firewall logs record: ‘all-requests’ or ‘blocked-only’. The environment must have a firewall log sampling rate, set in this command or earlier.<br>• `all-requests`<br>• `blocked-only` |
| `--database-log-cwl-sampling-rate` | string | — | Percentage of the backend’s database (Postgres) log lines (0 to 100) delivered to CloudWatch Logs. 0 turns these logs off. Database log delivery is available only in some AWS Regions; where it is not available, the service rejects the change and explains why. |
| `--database-log-s3-sampling-rate` | string | — | Percentage of the backend’s database (Postgres) log lines (0 to 100) delivered to Amazon S3. 0 turns these logs off. Database log delivery is available only in some AWS Regions; where it is not available, the service rejects the change and explains why. |
| `--access-log-s3-bucket` | string | — | Amazon S3 bucket the access logs are delivered to, as a bucket name or an ARN (arn:aws:s3:::my-bucket). Pass it together with `--access-log-s3-sampling-rate` with a rate above 0, or with another change that keeps S3 delivery of these logs on. If omitted, the bucket the environment already uses is kept; an environment with none needs this flag or `--managed-bucket`. The bucket policy must let CloudWatch Logs (delivery.logs.amazonaws.com) write to the bucket. |
| `--firewall-log-s3-bucket` | string | — | Amazon S3 bucket the firewall (AWS WAF) logs are delivered to, as a bucket name or an ARN (arn:aws:s3:::my-bucket). Pass it together with `--firewall-log-s3-sampling-rate` with a rate above 0, or with another change that keeps S3 delivery of these logs on. If omitted, the bucket the environment already uses is kept; an environment with none needs this flag or `--managed-bucket`. The bucket policy must let CloudWatch Logs (delivery.logs.amazonaws.com) write to the bucket. |
| `--database-log-s3-bucket` | string | — | Amazon S3 bucket the database (Postgres) logs are delivered to, as a bucket name or an ARN (arn:aws:s3:::my-bucket). Pass it together with `--database-log-s3-sampling-rate` with a rate above 0, or with another change that keeps S3 delivery of these logs on. If omitted, the bucket the environment already uses is kept; an environment with none needs this flag or `--managed-bucket`. The bucket policy must let CloudWatch Logs (delivery.logs.amazonaws.com) write to the bucket. |
| `--managed-bucket` | boolean | — | Deliver each log type this command sends to Amazon S3 without a bucket flag to the app’s managed bucket for that log type. There is one per log type, shared by the app’s environments: when another environment of the app already delivers these logs to its managed bucket, that bucket is reused. Otherwise the command creates one in your account regional namespace, where only your account can create buckets, named ag3-\<type>-logs-\<app>-\<account>-\<region>-an (for example ag3-firewall-logs-my-app-111122223333-us-east-1-an). When the app name does not fit the 63 characters of a bucket name, it is shortened and followed by an 8-character hash of the full app name. A new bucket blocks public access, uses SSE-S3 encryption, and lets only CloudWatch Logs deliveries from your account write to it. |
| `--app` | string | — | App name. If omitted, the name is read from the config file (amplify.jsonc by default, see `--config`), then package.json in the current directory, then the current directory name. Shorthand: -a. |
| `--config` | string | — | Path to the configuration file to read the app name from when `--app` is not passed. Defaults to amplify.jsonc in the current directory. Shorthand: -c. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/logs/edit.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/logs/edit.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.
- The source documents `logs edit` with the same description and options as [logs-config edit](./logs-config-edit.md); the examples are on the [logs-config edit](./logs-config-edit.md) page.

## Related

- [logs-get](./logs-get.md)
