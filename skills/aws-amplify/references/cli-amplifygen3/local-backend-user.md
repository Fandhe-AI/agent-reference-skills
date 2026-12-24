---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/user/index.html
---

# user

## Signature / Usage

### Description

Manage the sign-in users of the local stack: `create` one with a password, `list` them, `get`, `edit` or `delete` one by id or email. The commands call the local backend’s auth admin API, signed with placeholder credentials (the local stack checks only that a request is signed), so they need no AWS credentials. For a cloud environment, use `aws amplifygen3 backend user`.

### Synopsis

```
user
```

### Options

*None*

### Available Commands

- [create](./local-backend-user-create.md)
- [delete](./local-backend-user-delete.md)
- [edit](./local-backend-user-edit.md)
- [get](./local-backend-user-get.md)
- [list](./local-backend-user-list.md)

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/user/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/local/backend/user/index.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The links under `### Available Commands` are rewritten to the files of this skill.

## Related

- [local-backend](./local-backend.md)
- [local-backend-add](./local-backend-add.md)
- [local-backend-seed](./local-backend-seed.md)
- [local-backend-user-create](./local-backend-user-create.md)
- [local-backend-user-delete](./local-backend-user-delete.md)
- [local-backend-user-edit](./local-backend-user-edit.md)
- [local-backend-user-get](./local-backend-user-get.md)
- [local-backend-user-list](./local-backend-user-list.md)
