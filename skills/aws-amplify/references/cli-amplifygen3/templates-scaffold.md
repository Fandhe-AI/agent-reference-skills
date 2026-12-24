---
source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/templates/scaffold.html
---

# scaffold

## Signature / Usage

### Description

Write the built-in auth email for each flow to email-templates/\<flow>.html in the current directory: the English email the service sends when the app has no template for that flow (the one-time-code email in one wording for every purpose), so you edit the email your users get today. Flows: verification, resetPassword, magicLink, emailOtp, changeEmail, deleteUser. Each file starts with a {{!subject: …}} line that sets the email subject. Templates apply only when backend.auth sets platform.customEmail.smtp; without it, the built-in emails are sent. Keep only the files you change: a flow with no file keeps its built-in email. To send a flow in another language, copy its file to email-templates/\<flow>.\<locale>.html (for example verification.fr.html) and translate it, subject line included; locale is one of ar, bn, de, en, es, fa, fr, hi, id, it, ja, ko, nl, pl, pt, ru, sv, th, tr, uk, vi, zh. An email uses the template in the request’s first language (a Traditional Chinese request does not use the zh file), else the flow’s \<flow>.html, else the built-in email (in that language when the service has one, else English). Existing files are left untouched unless `--force` is given.

### Synopsis

```
  scaffold
[--flow <value>]
[--force]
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

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `--flow` | string | — | Scaffold only this flow: verification, resetPassword, magicLink, emailOtp, changeEmail, deleteUser. Default: all six flows. |
| `--force` | boolean | — | Overwrite existing template files. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/templates/scaffold.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/amplifygen3/templates/scaffold.md; AWS CLI v2 command reference 2.44.8; retrieved 2026-12-24)
- The Global Options section is omitted because it is the same on every command page.
- The command's own options, which the source lists as prose, are arranged as the table in `## Options / Props`; the wording is unchanged.
- Flags that the source renders with an en dash (U+2013, for example `–yes`) are written with two hyphens and in backticks (`--yes`) so that they can be copied.

## Related

- [templates](./templates.md)
- [templates-validate](./templates-validate.md)
