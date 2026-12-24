---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/migration/index.html
---

# migration

## Signature / Usage

### Description

Author, apply, and inspect SQL migrations for the local development stack. `aws amplifygen3 local migration create` scaffolds an empty timestamped migration file under migrations/. `aws amplifygen3 local migration apply` runs pending migrations against the running local stack. `aws amplifygen3 local migration list` shows applied vs. pending migrations. Replay migrations from scratch with `aws amplifygen3 local reset`.

### Synopsis

```
migration
```

### Options

*None*

### Available Commands

- [apply](./local-migration-apply.md)
- [create](./local-migration-create.md)
- [list](./local-migration-list.md)

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/migration/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/migration/index.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The links under `### Available Commands` are rewritten to the files of this skill.

## Related

- [local](./local.md)
- [local-backend](./local-backend.md)
- [local-db](./local-db.md)
- [local-destroy](./local-destroy.md)
- [local-gen-types](./local-gen-types.md)
- [local-init](./local-init.md)
- [local-logs](./local-logs.md)
- [local-reset](./local-reset.md)
- [local-run](./local-run.md)
- [local-status](./local-status.md)
- [local-stop](./local-stop.md)
- [local-migration-apply](./local-migration-apply.md)
- [local-migration-create](./local-migration-create.md)
- [local-migration-list](./local-migration-list.md)
