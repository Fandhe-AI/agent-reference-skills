# vercel drains

Manage drains that send logs, traces, Web Analytics events, Speed Insights metrics, Vercel Connect events, and audit logs to HTTP endpoints or Amazon S3 buckets.

## Signature / Usage

```bash
vercel drains
vercel drains list --scope my-team
vercel drains list --project my-app --json
vercel drains list --limit 10 --json
vercel drains list --limit 10 --next your_next_cursor_here --json
vercel drains inspect drn_example
vercel drains inspect drn_example --json
vercel drains create --name app-logs --type logs --url https://example.com/drain
vercel drains create --name production-logs --type logs --url https://example.com/drain --project my-app,my-api --environment production --source lambda
vercel drains create --name app-traces --type traces --url https://example.com/v1/traces --encoding proto --sample-rate 10
vercel drains update drn_example --url https://example.com/new-drain
vercel drains update drn_example --sample-rate 100
vercel drains update drn_example --all
vercel drains create --name app-logs-archive --type logs --url s3://my-bucket/vercel-logs --region us-east-1 --role-arn arn:aws:iam::123456789012:role/vercel-drains
vercel drains create --name audit-archive --type audit-logs --url s3://my-audit-bucket/vercel --region us-east-1 --role-arn arn:aws:iam::123456789012:role/vercel-drains --encryption aws:kms --kms-key-arn arn:aws:kms:us-east-1:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab
vercel drains create --name connect-events --type connect --url https://example.com/drain --project my-app
vercel drains update drn_example --encryption AES256 --no-kms-key
vercel drains update drn_example --url s3://my-bucket/vercel-logs/v2 --compression gzip
vercel drains pause drn_example
vercel drains resume drn_example
vercel drains pause drn_example --confirm-name drn_example --json
vercel drains delete drn_example
vercel drains delete drn_example --confirm-name drn_example --json
```

## Options / Props

Subcommands: `list` (alias `ls`), `inspect`, `create`, `update`, `pause`, `resume`, `delete` (aliases `rm`, `del`). Every subcommand accepts `--json`.

`list`:

| Name | Description |
|------|-------------|
| `--project`, `-p` | Project name or ID to filter by (default: whole team) |
| `--limit`, `-n` | Results per page, 1-100 (default: 20) |
| `--next` | Cursor from the previous page |
| `--json` | JSON object with `drains` and `pagination` |

`create` data types:

| `--type` | Data | `--encoding` values |
|----------|------|---------------------|
| `logs` | Logs | `json`, `ndjson` |
| `traces` | Distributed traces | HTTP: `json`, `proto`; Amazon S3: `json`, `ndjson` |
| `analytics` | Web Analytics events | `json`, `ndjson` |
| `speed-insights` | Speed Insights metrics | `json`, `ndjson` |
| `connect` | Vercel Connect events | `json`, `ndjson` |
| `audit-logs` | Audit logs for the whole team (Enterprise plan) | `json`, `ndjson` |

Any data type can be sent to an HTTP endpoint or an Amazon S3 bucket. Scope options by type: `logs` accepts `--project`, `--source` / `--environment`, and `--sample-rate`; `traces`, `analytics`, `speed-insights`, and `connect` accept `--project` and `--sample-rate` but not `--source` / `--environment`; `audit-logs` accepts none of `--project`, `--source`, `--environment`, `--sample-rate`. The CLI rejects other scope options.
`create` options:

| Name | Required | Description |
|------|----------|-------------|
| `--name` | Yes | Name of the drain |
| `--type` | Yes | One of the data types above |
| `--url` | Yes | Full `http` or `https` endpoint URL, or `s3://bucket/prefix` for Amazon S3 |
| `--encoding` | No | Body encoding (default: `json`) |
| `--project`, `-p` | No | Comma-separated project names or IDs (default: all projects on the team); audit log drains don't accept it |
| `--environment`, `-e` | No | Logs only; repeat for `production` and/or `preview` (default: all) |
| `--source` | No | Logs only; repeat for `lambda`, `edge`, `static`, `external`, `build`, `firewall`, `redirect` (default: all) |
| `--sample-rate` | No | Percentage greater than 0 and at most 100; fractions supported (default: 100); audit log drains don't accept it |
| `--header` | No | HTTP drains only. Delivery header as `Name: value`; repeatable |
| `--secret` | No | HTTP drains only. Signing secret for the `x-vercel-signature` header; `-` reads it from stdin |
| `--region` | No | AWS region of the bucket, such as `us-east-1`. Required for S3 drains |
| `--role-arn` | No | ARN of the IAM role that Vercel assumes to write objects. Required for S3 drains |
| `--compression` | No | S3 drains only. `gzip` or `none`; defaults to `gzip` (adds `.gz` to object keys), or `none` for audit log drains |
| `--encryption` | No | S3 drains only. `AES256` (default), `aws:kms`, or `aws:kms:dsse` |
| `--kms-key-arn` | No | S3 drains only. Full ARN of the KMS key; requires `--encryption aws:kms` or `aws:kms:dsse`. Defaults to the AWS managed `aws/s3` key |
| `--object-acl` | No | S3 drains only. Canned ACL: `private`, `bucket-owner-read`, or `bucket-owner-full-control`; defaults to no ACL |
| `--json` | No | Return the created drain and an `outcome` of `created` |

`update` accepts the create options except `--type`, plus `--no-kms-key` (remove the KMS key; S3 then encrypts with the AWS managed `aws/s3` key; cannot combine with `--kms-key-arn`), `--no-object-acl` (remove the object ACL; cannot combine with `--object-acl`), and `--all` / `-a` (send data from all projects again; cannot combine with `--project`). `pause` / `delete` take `--confirm-name <drain-id>` to confirm without a prompt (`--yes` is deprecated).

## Notes

- The scheme of `--url` selects the destination: `http` / `https` creates an HTTP drain (traces use OTLP over HTTP; only HTTP drains accept `--header` and `--secret`); `s3://bucket/prefix` creates an S3 drain (only S3 drains accept `--region`, `--role-arn`, `--compression`, `--encryption`, `--kms-key-arn`, `--object-acl`). The CLI rejects options that don't apply to the destination. Use the dashboard for AI Gateway drains, audit log drains to Splunk, Datadog, or Panther, drains that use native integrations, other destinations, and custom filters the CLI cannot preserve. Integration-managed destinations: change delivery settings in that integration
- Amazon S3: the bucket name uses 3 to 63 lowercase letters, numbers, hyphens, and periods; the URL can't include credentials, a port, a query string, or a fragment. IAM role trust policy: allow `arn:aws:iam::977805900156:role/vercel-drains-s3-writer` to assume the role and require the external ID `vercel-team:<your-team-id>` (`vercel drains inspect` shows it for an existing S3 drain). Permissions policy: `s3:PutObject` under the URL's prefix, plus `s3:PutObjectAcl` with `--object-acl` and `kms:GenerateDataKey` with `--kms-key-arn`; the KMS key policy must allow the role. `create` sends no test delivery, so run one from the dashboard. A change to `--compression` changes the keys of new objects
- `update` keeps the drain's destination type (it never turns an HTTP drain into an S3 drain or the reverse; create a new drain and delete the old one). HTTP drains accept `--url`, `--encoding`, `--header`, `--secret`; S3 drains accept `--url`, `--encoding`, `--region`, `--role-arn`, `--compression`, `--encryption`, `--kms-key-arn`, `--no-kms-key`, `--object-acl`, `--no-object-acl`. A stored KMS key is kept until `--no-kms-key`
- Audit log drains require the Enterprise plan and cover the whole team; Connect drains send Vercel Connect events (token requests, authorizations, revocations, trigger deliveries)
- `list` / `update`: pass a drain ID from `list` wherever a command takes `<drain>`; `vercel drains` without a subcommand lists drains. Listing doesn't require a linked project; `--scope` selects another team. `pagination.next` is `null` when there are no more results
- `inspect` text output shows only the endpoint host unless `--show-full-url` is passed. JSON output includes the full endpoint URL, which can contain credentials; signing secrets are omitted and delivery header values are redacted in JSON
- `update`: omitted settings stay unchanged; the encoding stays unless `--encoding` is passed; when given, `--header`, `--project`, `--source`, `--environment` replace their lists rather than adding to them. If you change an HTTP drain's `--url` to a different origin, the new endpoint receives the stored headers, which can contain credentials. Review the destination before you pass `-y, --yes` to approve that change without a prompt
- `pause` stops delivery without deleting the drain; data generated while paused is not sent and cannot be recovered by resuming. `pause` asks for confirmation; pass the drain ID to `--confirm-name` to approve without a prompt. `resume` does not require confirmation. Pausing an already paused drain or resuming an already running drain makes no change and returns `outcome: "unchanged"` with `--json`
- `delete` is permanent; repeat the drain ID with `--confirm-name` to confirm without a prompt
- Release notes (vercel@67.0.0): `delete` now takes an approval that names the drain, `--confirm-name <ID>`, in place of `--yes`. Before it asks, it shows the drain, its team, and the endpoint that stops receiving data. Agents can no longer delete a drain with `--yes`; without `--confirm-name` they get `confirmation_required` (exit 2), with the preview in `data.effects` and the command to run once the user approves. People and scripts keep today's exit codes and JSON, and `--yes` still works for them with a deprecation warning until the next major
- Release notes (vercel@68.0.0): `create` / `update` can deliver to Amazon S3 (`--url s3://bucket/prefix` with `--region` and `--role-arn`; `--compression`, `--encryption`, `--kms-key-arn`, `--object-acl` as needed). New S3 drains are gzipped by default, except audit log drains. `update` removes the KMS key or the object ACL with `--no-kms-key` or `--no-object-acl`. `create --type audit-logs` creates audit log drains and `--type connect` creates Connect drains. Each `vercel drains` subcommand links its own docs section in `--help` and when it rejects its input
- Output: with `--json`, `inspect` returns a `drain` object and mutating commands add an `outcome` (`created`, `updated`, `paused`, `resumed`, `deleted`). Without `--json`, mutating commands write the drain ID to stdout when piped; status messages go to stderr. In JSON or non-interactive mode errors go to stderr as JSON with a `reason` (for example `confirmation_required` for `pause` / `delete` without `--confirm-name` when the command can't prompt) and a nonzero exit code
- If a create request fails with an unknown outcome, run `vercel drains list` before retrying
- Global options accepted: `--cwd`, `--debug`, `--global-config`, `--help`, `--local-config`, `--no-color`, `--non-interactive`, `--scope`, `--token`, `--version`
- Release notes (vercel@69.0.0): `vercel drains pause` takes `--confirm-name <ID>` in place of `--yes`; agents without it get `confirmation_required` (exit `2`), and `--yes` still works for people and scripts with a deprecation warning until the next major.
- Release notes (vercel@69.8.0): `vercel drains list` shows a drain as Failing when 80% or more of its deliveries failed, and as Errored when its status is errored.
- Source: https://vercel.com/docs/cli/drains (fetched 2026-12-10; `pause`, `delete`, and error output sections re-checked 2026-12-24, `--url` change re-checked 2026-12-24)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [webhooks.md](./webhooks.md)
- [global-options.md](./global-options.md)
