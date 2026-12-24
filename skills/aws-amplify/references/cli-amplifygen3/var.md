---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/index.html
---

# var

## Signature / Usage

### Description

Manage the environment variables of an Amplify app environment, including secrets. Secret values are never displayed; they show as `******`. Use `aws amplifygen3 var upload` and `aws amplifygen3 var download` to copy variables between an environment and a local .env file.

Variables that come from integrations are managed with `aws amplifygen3 integration` and cannot be changed here.

### Synopsis

```
var
```

### Options

*None*

### Available Commands

- [download](./var-download.md)
- [get](./var-get.md)
- [list](./var-list.md)
- [set](./var-set.md)
- [unset](./var-unset.md)
- [upload](./var-upload.md)

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/var/index.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The links under `### Available Commands` are rewritten to the files of this skill.

## Related

- [var-download](./var-download.md)
- [var-get](./var-get.md)
- [var-list](./var-list.md)
- [var-set](./var-set.md)
- [var-unset](./var-unset.md)
- [var-upload](./var-upload.md)
