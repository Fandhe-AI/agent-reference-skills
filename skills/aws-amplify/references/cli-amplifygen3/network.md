---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/index.html
---

# network

## Signature / Usage

### Description

Manage network connectors. A network connector sends an Amplify app’s outbound traffic through your own VPC, so the app can reach private resources such as a database. Connectors belong to your AWS account and Region; attach one to an app environment with `aws amplifygen3 network connect`.

The connector name and VPC are immutable – delete the connector and recreate it to change either; `aws amplifygen3 network edit` changes only its subnets and security groups. Changes apply on the next deploy of each affected environment; deployments already running are unaffected.

### Synopsis

```
network
```

### Options

*None*

### Available Commands

- [connect](./network-connect.md)
- [create](./network-create.md)
- [delete](./network-delete.md)
- [disconnect](./network-disconnect.md)
- [edit](./network-edit.md)
- [get](./network-get.md)
- [list](./network-list.md)

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/network/index.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The links under `### Available Commands` are rewritten to the files of this skill.
- The description says `network edit` changes only the subnets and security groups, but the [network edit](./network-edit.md) page also documents `--operator-role-arn`, so the operator role can be changed as well.

## Related

- [network-connect](./network-connect.md)
- [network-create](./network-create.md)
- [network-delete](./network-delete.md)
- [network-disconnect](./network-disconnect.md)
- [network-edit](./network-edit.md)
- [network-get](./network-get.md)
- [network-list](./network-list.md)
