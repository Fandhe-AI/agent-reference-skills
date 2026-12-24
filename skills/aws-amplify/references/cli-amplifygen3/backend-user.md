---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/user/index.html
---

# user

## Signature / Usage

### Description

Manage the sign-in users of an environment’s backend branch: `create` one with a password, `list` them, `get`, `edit` or `delete` one by id or email. The commands call the backend’s auth admin API, signed with your AWS credentials, which must belong to the account that owns the app. For the local stack, use `aws amplifygen3 local backend user`.

### Synopsis

```
user
```

### Options

*None*

### Available Commands

- [create](./backend-user-create.md)
- [delete](./backend-user-delete.md)
- [edit](./backend-user-edit.md)
- [get](./backend-user-get.md)
- [list](./backend-user-list.md)

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/user/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/user/index.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The links under `### Available Commands` are rewritten to the files of this skill.

## Related

- [backend](./backend.md)
- [backend-gen-types](./backend-gen-types.md)
- [backend-info](./backend-info.md)
- [backend-publishable-key](./backend-publishable-key.md)
- [backend-restore](./backend-restore.md)
- [backend-restore-window](./backend-restore-window.md)
- [backend-resume](./backend-resume.md)
- [backend-seed](./backend-seed.md)
- [backend-user-create](./backend-user-create.md)
- [backend-user-delete](./backend-user-delete.md)
- [backend-user-edit](./backend-user-edit.md)
- [backend-user-get](./backend-user-get.md)
- [backend-user-list](./backend-user-list.md)
