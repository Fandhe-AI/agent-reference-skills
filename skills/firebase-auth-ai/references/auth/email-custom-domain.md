---
source: https://firebase.google.com/docs/auth/email-custom-domain
---

# Custom Domain for Authentication Emails

Use your own domain in the `From` field and action links of authentication emails.

## Signature / Usage

1. In **Security > Authentication > Templates**, edit each template, click **customize domain**, and enter the domain.
2. Add the TXT and CNAME DNS records shown in the console at your registrar. Verification can take up to 24 hours; then click **Apply Custom Domain**.

Multi-tenant projects (requires upgrading to [Identity Platform](https://firebase.google.com/docs/auth#identity-platform) with multi-tenancy) must also let each tenant inherit the settings. If an email URL has a `tenant` parameter, run:

Adapted (not in the official docs): quoted the URL and replaced the single-quoted JSON body with valid JSON.

```bash
curl -X PATCH -d '{"inheritance":{"emailSendingConfig": true}}' \
  -H "X-Goog-User-Project: PROJECT_ID"                          \
  -H "Authorization: Bearer $(gcloud auth print-access-token)"  \
  -H 'Content-Type:application/json'                            \
  "https://identitytoolkit.googleapis.com/v2/projects/PROJECT_ID/tenants/TENANT_ID?updateMask=inheritance.emailSendingConfig"
```

## Options / Props

| Item | Note |
| --- | --- |
| SPF | A domain can have only one `v=spf1...` TXT record; combine multiple senders into one |
| GoDaddy | Some users need `@` instead of the apex domain |

## Notes

- Source: https://firebase.google.com/docs/auth/email-custom-domain (retrieved 2026-12-23)
- Without tenant inheritance, users still receive email from the default domain even after the custom domain is verified and applied.
- Adapted: the official command sends single-quoted, invalid JSON and leaves a URL containing `?` unquoted.

## Related

- [Custom email handler](./custom-email-handler.md)
