---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/templates/validate.html
---

# validate

## Signature / Usage

### Description

Validate every email-templates/\<flow>.html and email-templates/\<flow>.\<locale>.html in the current directory against its flow’s variable allowlist: each template must reference the flow’s required variables (for example {{resetUrl}}) and no unknown {{placeholder}}, in the body or the {{!subject: …}} line. Every .html file in the folder must be named after a flow, with an optional locale (ar, bn, de, en, es, fa, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, th, tr, uk, vi, zh). These are the same rules the service applies. Exits non-zero on any problem. Warns when amplify.jsonc does not set backend.auth.platform.customEmail.smtp at the root, which covers every environment, or in an environment’s own env.\<name> block: the service uses the templates only then. If only some environments set it, the warning names the others.

### Synopsis

```
  validate
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Options

*None*

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/templates/validate.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/templates/validate.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.

## Related

- [templates](./templates.md)
- [templates-scaffold](./templates-scaffold.md)
