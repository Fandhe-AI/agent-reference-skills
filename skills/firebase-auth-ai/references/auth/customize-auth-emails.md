---
source: https://firebase.google.com/docs/auth/customize-auth-emails
---

# Customize Authentication Emails and SMS

Customize the account management emails (address verification, password reset, email address change, multi-factor enrollment notification) and SMS templates under **Security > Authentication > Templates**.

## Signature / Usage

To handle the emails on your own server, set a custom action URL (**Customize action URL** on a template). It applies to all templates, and Firebase appends query parameters such as `mode`, `oobCode`, `apiKey`, `continueUrl`, and `lang` (the example URL does not show `continueUrl`):

Adapted (not in the official docs): remove the stray trailing backtick.

```text
https://example.com/usermgmt?mode=<action>&oobCode=<code>&apiKey=<key>&lang=<lang>
```

## Options / Props

| Placeholder | Description |
| --- | --- |
| `%DISPLAY_NAME%` | The recipient's display name |
| `%APP_NAME%` | Your app name (see [the FAQ](./faq-and-troubleshooting.md)) |
| `%LINK%` | URL to complete the task; required in custom message bodies |
| `%EMAIL%` | The recipient's email address |
| `%NEW_EMAIL%` | New primary address; only in the **Email address change** template |

## Notes

- Source: https://firebase.google.com/docs/auth/customize-auth-emails (retrieved 2026-12-23)
- Adapted: the official action URL example ends with a stray backtick.
- You can customize sender name, **From** address, **Reply to** address, and subject. The message body is editable only for **Password reset** emails when using the built-in email service. For full control, [generate email action links](./admin-email-action-links.md) with the Admin SDK and send them with your own provider.
- **Customize domain** sends emails from your own domain after you add DNS records; see [custom email domain](./email-custom-domain.md).
- **SMTP settings** sends emails through your SMTP server (sender address, host, port, username, password, `STARTTLS` or `SSL`).
- The SMS message text can't be edited. Change its language with the template language or the Auth instance's language code.
- A customized subject or message must be reset to default before changing the template language. You can also localize per request by setting the Auth instance's language code.

## Related

- [Custom email handlers](./custom-email-handler.md)
- [Passing state in email actions](./web-passing-state-in-email-actions.md)
