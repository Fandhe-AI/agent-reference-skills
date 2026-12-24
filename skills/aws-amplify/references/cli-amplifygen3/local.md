---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/index.html
---

# local

## Signature / Usage

### Description

Run and manage an Amplify app on a local development stack – a single all-in-one Docker container (gateway, Postgres, auth) plus a Mailpit mail-catcher, requiring no cloud endpoint.

- `aws amplifygen3 local init` sets up an app.
- `aws amplifygen3 local run` boots the stack.
- `aws amplifygen3 local migration` creates, applies and lists migrations.
- `aws amplifygen3 local backend` adds a backend, seeds it and manages its users.
- `aws amplifygen3 local db` and `aws amplifygen3 local gen-types` work with the database.
- `aws amplifygen3 local reset` drops all local data and replays the migrations.
- `aws amplifygen3 local status` and `aws amplifygen3 local logs` observe the stack.
- `aws amplifygen3 local stop` and `aws amplifygen3 local destroy` shut it down.

### Synopsis

```
local
```

### Options

*None*

### Available Commands

- [backend](./local-backend.md)
- [db](./local-db.md)
- [destroy](./local-destroy.md)
- [gen-types](./local-gen-types.md)
- [init](./local-init.md)
- [logs](./local-logs.md)
- [migration](./local-migration.md)
- [reset](./local-reset.md)
- [run](./local-run.md)
- [status](./local-status.md)
- [stop](./local-stop.md)

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/index.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The links under `### Available Commands` are rewritten to the files of this skill.

## Related

- [local-backend](./local-backend.md)
- [local-db](./local-db.md)
- [local-destroy](./local-destroy.md)
- [local-gen-types](./local-gen-types.md)
- [local-init](./local-init.md)
- [local-logs](./local-logs.md)
- [local-migration](./local-migration.md)
- [local-reset](./local-reset.md)
- [local-run](./local-run.md)
- [local-status](./local-status.md)
- [local-stop](./local-stop.md)
