---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/access-control/index.html
---

# access-control

## Signature / Usage

### Description

Control who can open the deployments of an Amplify app. When an environment has access control on, visitors must sign in through the app’s identity provider, either IAM Identity Center or an OIDC provider, before they can see the site.

First set up the identity provider with `aws amplifygen3 access-control edit --type <team|oidc>`. Then turn access control on or off for each environment with `aws amplifygen3 access-control enable` and `aws amplifygen3 access-control disable`, and change who is allowed in with `aws amplifygen3 access-control edit --scope` or `--rule`. enable and edit act on the preview environment unless you pass -e; disable needs -e.

Also available as `aws amplifygen3 ac`.

### Synopsis

```
access-control
```

### Options

*None*

### Available Commands

- [disable](./access-control-disable.md)
- [edit](./access-control-edit.md)
- [enable](./access-control-enable.md)
- [get](./access-control-get.md)
- [list](./access-control-list.md)

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/access-control/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/access-control/index.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The links under `### Available Commands` are rewritten to the files of this skill.

## Related

- [amplifygen3](./amplifygen3.md)
- [access-control-disable](./access-control-disable.md)
- [access-control-edit](./access-control-edit.md)
- [access-control-enable](./access-control-enable.md)
- [access-control-get](./access-control-get.md)
- [access-control-list](./access-control-list.md)
