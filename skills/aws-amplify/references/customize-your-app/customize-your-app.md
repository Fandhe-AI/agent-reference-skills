---
source: https://docs.aws.amazon.com/amplify/latest/userguide/customize-your-app.html
---

# Customize your app

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

Configure custom domains, environment variables, and more for your app.

Snippet taken from https://docs.aws.amazon.com/amplify/latest/userguide/custom-domains.html

```bash
aws amplifygen3 domain add www.example.com --env production
```

- For access control, see [Access control](https://docs.aws.amazon.com/amplify/latest/userguide/access-control.html) in [Security](https://docs.aws.amazon.com/amplify/latest/userguide/security.html).

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/customize-your-app.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/customize-your-app.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Snippet taken from https://docs.aws.amazon.com/amplify/latest/userguide/custom-domains.html (retrieved 2026-12-24): the source page has no code, so the `aws amplifygen3 domain add` example is borrowed: this page says to configure custom domains.
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; the wording is unchanged.
- Omitted: the **Topics** link list at the end of the source page.

## Related

- [README](./README.md)
