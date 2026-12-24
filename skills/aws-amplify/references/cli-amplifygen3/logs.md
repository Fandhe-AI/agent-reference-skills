---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/logs/index.html
---

# logs

## Signature / Usage

### Description

Read the logs of an Amplify app: runtime, access, firewall, and deployment logs. Running `aws amplifygen3 logs` without a subcommand is the same as `aws amplifygen3 logs get`, so flags such as -e work directly.

To change how much traffic is logged, use `aws amplifygen3 logs edit`; to see the current rates, `aws amplifygen3 logs-config get`.

### Synopsis

```
logs
```

### Options

*None*

### Available Commands

- [edit](./logs-edit.md)
- [get](./logs-get.md)

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/logs/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/logs/index.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The links under `### Available Commands` are rewritten to the files of this skill.

## Related

- [logs-edit](./logs-edit.md)
- [logs-get](./logs-get.md)
