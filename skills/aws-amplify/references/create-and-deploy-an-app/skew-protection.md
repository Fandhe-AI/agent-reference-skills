---
source: https://docs.aws.amazon.com/amplify/latest/userguide/skew-protection.html
---

# Skew protection

## Signature / Usage

> [!NOTE]
> **Welcome to the new AWS Amplify**  
> Amplify now puts hosting, a Postgres database, and sign-in in one AWS account. Deploy from your terminal or from Git, check every change in a preview first, and roll back in one step if something breaks.  
> Looking for Amplify Hosting? See the [Amplify Hosting User Guide](https://docs.aws.amazon.com/amplify/hosting/userguide/welcome.html).

When you deploy a new version of your AWS Amplify app, visitors who already have a page open still run the code of the earlier deployment. If that page then requests a script, a style sheet, or data from the server, the new deployment might not have it, or might return it in a different shape. This mismatch between versions is *version skew*. It can cause missing files, failed requests, or a broken page until the visitor reloads.

Skew protection prevents this. It keeps each visitor on the deployment that served the page they loaded, until they load a page again.

### How skew protection works

When a visitor loads a page, the current deployment of the environment always serves it. The response also sets a cookie that names that deployment. Later requests from the same page, such as scripts, images, and data requests, carry the cookie, so the deployment named in the cookie serves them, even after a newer deployment goes live.

The next time the visitor loads a page, for example by following a link or reloading, the newest deployment serves it and the cookie moves to that deployment. If the deployment named in the cookie can no longer serve traffic, the current deployment serves the request.

The cookie expires after a set time, 24 hours (86,400 seconds) by default. After it expires, every request goes to the current deployment.

### Default settings

Amplify enables skew protection on every new environment, including `production`, `preview`, and custom environments, with a cookie lifetime of 24 hours.

To view the current settings of an environment, run the following command:

```bash
aws amplifygen3 env get --env production --output json
```

The settings are under `Web.SkewProtectionConfig`. `Status` is `ENABLED` or `DISABLED`, and `CookieMaxAgeSeconds` is the cookie lifetime in seconds:

```json
"SkewProtectionConfig": { "Status": "ENABLED", "CookieMaxAgeSeconds": 86400 }
```

### Change the cookie lifetime

Use a shorter lifetime if visitors should reach a new deployment sooner, for example after a security fix. Use a longer one if visitors keep pages open for days. The lifetime can be from 0 to 604,800 seconds (7 days).

The following command sets the lifetime for the `production` environment to 1 hour:

```bash
aws amplifygen3 env edit --env production --skew-cookie-max-age 3600
```

The output looks like the following:

```console
✓ Updated environment 'production' in app 'my-app'
  • skew-cookie-max-age: 3600
```

### Turn skew protection off or on

The following command turns skew protection off for the `production` environment. Every request then goes to the current deployment.

```bash
aws amplifygen3 env edit --env production --skew-protection disable
```

The output looks like the following:

```console
✓ Updated environment 'production' in app 'my-app'
  • skew-protection: disable
```

To turn it back on, use `--skew-protection enable`. If the environment has no stored cookie lifetime, pass `--skew-cookie-max-age` in the same command. Otherwise Amplify rejects the request.

For more information about how deployments take over traffic, see [Gradual deployments](https://docs.aws.amazon.com/amplify/latest/userguide/deploy-your-app-gradual-deployments.html) and [Determine which deployment is serving traffic](https://docs.aws.amazon.com/amplify/latest/userguide/deploy-your-app-serving-traffic.html).

## Notes

- Source: https://docs.aws.amazon.com/amplify/latest/userguide/skew-protection.html (Markdown twin https://docs.aws.amazon.com/amplify/latest/userguide/skew-protection.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-08)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; callouts are written as GitHub alerts; links are written as absolute URLs of the official pages; the wording is unchanged.

## Related

- [README](./README.md)
- [Gradual deployments](./deploy-your-app-gradual-deployments.md)
- [Determine which deployment is serving traffic](./deploy-your-app-serving-traffic.md)
