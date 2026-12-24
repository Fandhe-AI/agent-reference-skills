---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/index.html
---

# domain

## Signature / Usage

### Description

Manage the custom domains of an Amplify app. A custom domain, such as www.example.com, either serves one of the app’s environments or redirects to another domain of the app.

Add a domain with `aws amplifygen3 domain add` and set up the DNS records it prints, unless Route 53 creates them for you. Then check that the domain is active with `aws amplifygen3 domain verify`.

### Synopsis

```
domain
```

### Options

*None*

### Available Commands

- [add](./domain-add.md)
- [edit](./domain-edit.md)
- [get](./domain-get.md)
- [list](./domain-list.md)
- [remove](./domain-remove.md)
- [verify](./domain-verify.md)

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/domain/index.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The links under `### Available Commands` are rewritten to the files of this skill.

## Related

- [domain-add](./domain-add.md)
- [domain-edit](./domain-edit.md)
- [domain-get](./domain-get.md)
- [domain-list](./domain-list.md)
- [domain-remove](./domain-remove.md)
- [domain-verify](./domain-verify.md)
