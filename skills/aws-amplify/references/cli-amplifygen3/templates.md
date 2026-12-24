---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/templates/index.html
---

# templates

## Signature / Usage

### Description

Scaffold and validate the HTML templates that override the built-in auth emails, one file per flow at email-templates/\<flow>.html. The service applies them only when backend.auth sets platform.customEmail.smtp, the app’s own SMTP server; without it, the built-in emails are sent. Locally, templates apply only when backend.auth names a real SMTP server reachable over TLS (STARTTLS, or implicit TLS on 465); the local Mailpit can’t serve as that server. Use `scaffold` to write starter templates and `validate` to check them against each flow’s allowed variables. Both are local file operations and need no credentials.

### Synopsis

```
templates
```

### Options

*None*

### Available Commands

- [scaffold](./templates-scaffold.md)
- [validate](./templates-validate.md)

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/templates/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/templates/index.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The links under `### Available Commands` are rewritten to the files of this skill.

## Related

- [templates-scaffold](./templates-scaffold.md)
- [templates-validate](./templates-validate.md)
