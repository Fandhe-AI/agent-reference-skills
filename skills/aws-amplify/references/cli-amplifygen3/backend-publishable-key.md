---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/publishable-key/index.html
---

# publishable-key

## Signature / Usage

### Description

Read and revoke the publishable keys of an environment’s backend branch. A publishable key grants the anonymous role and is safe to ship to a client.

Use `publishable-key list` to see the keys, `publishable-key get --id <api-key-id>` to print one, and `publishable-key revoke --id <api-key-id>` to turn one off. There is no create leaf: the service mints a branch key when it provisions the backend branch.

`list` marks the key the environment’s active deployment injects, and `revoke` refuses that key without `--allow-deployed-key`: revoking it refuses the deployed app’s requests.

### Synopsis

```
publishable-key
```

### Options

*None*

### Available Commands

- [get](./backend-publishable-key-get.md)
- [list](./backend-publishable-key-list.md)
- [revoke](./backend-publishable-key-revoke.md)

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/publishable-key/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/backend/publishable-key/index.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The links under `### Available Commands` are rewritten to the files of this skill.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [backend](./backend.md)
- [backend-gen-types](./backend-gen-types.md)
- [backend-info](./backend-info.md)
- [backend-restore](./backend-restore.md)
- [backend-restore-window](./backend-restore-window.md)
- [backend-resume](./backend-resume.md)
- [backend-seed](./backend-seed.md)
- [backend-user](./backend-user.md)
- [backend-publishable-key-get](./backend-publishable-key-get.md)
- [backend-publishable-key-list](./backend-publishable-key-list.md)
- [backend-publishable-key-revoke](./backend-publishable-key-revoke.md)
