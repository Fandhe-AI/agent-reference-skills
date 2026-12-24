---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/index.html
---

# backend

## Signature / Usage

### Description

Manage the app’s cloud backend. Use `info` to print an environment’s backend URL and publishable key, `publishable-key` to list, read or revoke the client-safe anonymous-role keys of an environment’s backend branch, `user` to create, list, get, edit or delete its sign-in users, `seed` to run seed (data) SQL against the backend database, and `gen-types` to emit TypeScript types from its schema.

For recovery, `resume` brings a paused backend back, and `restore-window` and `restore` recover the production branch’s data to a point in time, into a new branch. To work with the database directly use `aws amplifygen3 db`; to list migrations use `aws amplifygen3 migration`.

### Synopsis

```
backend
```

### Options

*None*

### Available Commands

- [gen-types](./backend-gen-types.md)
- [info](./backend-info.md)
- [publishable-key](./backend-publishable-key.md)
- [restore](./backend-restore.md)
- [restore-window](./backend-restore-window.md)
- [resume](./backend-resume.md)
- [seed](./backend-seed.md)
- [user](./backend-user.md)

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/index.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The links under `### Available Commands` are rewritten to the files of this skill.

## Related

- [amplifygen3](./amplifygen3.md)
- [backend-gen-types](./backend-gen-types.md)
- [backend-info](./backend-info.md)
- [backend-publishable-key](./backend-publishable-key.md)
- [backend-restore](./backend-restore.md)
- [backend-restore-window](./backend-restore-window.md)
- [backend-resume](./backend-resume.md)
- [backend-seed](./backend-seed.md)
- [backend-user](./backend-user.md)
