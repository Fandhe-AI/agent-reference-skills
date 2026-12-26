---
source: https://antigravity.google/docs/apps#managing-live-apps-in-the-sidecar
---

# Antigravity Apps: manage live apps and custom domains

Where the **Apps** sidecar is enabled in the **Antigravity App** (in a **Remote** conversation) and on [antigravity.google.com](https://antigravity.google.com), open **Apps** in the right side panel to manage deployments without running commands. On **Antigravity Mobile**, **Antigravity CLI**, or any session without the **Apps** sidecar, manage deployments through chat.

## Signature / Usage

Custom domains take this form:

```text
<subdomain>.cloud.run
```

Every app gets an HTTPS Cloud Run URL. To map a custom `<subdomain>.cloud.run` domain at no additional cost, ask Antigravity in chat—or, where available, click the edit (pencil) icon on a service in the **Apps** sidecar, enter your subdomain, and click **Save**. You can also rename the app’s display **Name** in the same editor without changing its Cloud Run service ID; URL updates take about 8–10 seconds. If you map it in the sidecar and your app uses Google Sign-In, ask Antigravity in chat to authorize the new domain afterward.

## Options / Props

### Apps sidecar controls

The **Apps** sidecar includes the following controls:

| Control | What it does |
| --- | --- |
| **Project switcher** | Switch between active Google Cloud projects (Starter Tier projects show a **No-cost** label). |
| **Service list** | Check live status, edit the display **Name** or `.cloud.run` **URL**, copy or open the HTTPS URL, and click a service’s gear icon for Cloud Run details and metrics. |
| **Quota and Console** | Track your **10 no-cost apps** quota, click **Upgrade** on Starter Tier (or **Link Billing** on an unbilled standard project) to finish in the Google Cloud console without redeploying, or click **Console** in the footer to open the Google Cloud console. |

## Notes

### Updating and taking down an app

To update a live app, ask Antigravity in chat to make your changes and redeploy to the same service. To take an app down, ask Antigravity in chat to delete the service and any mapped `.cloud.run` domain, or delete them in the Google Cloud console (deleting a service in the console doesn’t automatically remove its `.cloud.run` mapping).

### Custom `.cloud.run` domain rules

Custom `.cloud.run` subdomains must follow these rules:

- **Uniqueness**: Must be globally unique across Google Cloud.
- **Length and characters**: 6–63 lowercase letters (`a`–`z`), numbers (`0`–`9`), or hyphens (`-`); must start and end with a letter or number (no dots or paths, and can’t start with `xn--`).
- **Disallowed segments**: Hyphen-separated Google Cloud region names (for example, `us-central1`) and `admin`, `api`, `auth`, `cloud`, `gcp`, `google`, `www`.
- **Disallowed full subdomains**: `canary`, `development`, `preview`, `production`, `sandbox`, `staging`, `testing` (compound names such as `my-sandbox.cloud.run` are allowed). Other restricted names may also be rejected.

- Source: https://antigravity.google/docs/apps#managing-live-apps-in-the-sidecar (retrieved 2026-12-26)

## Related

- [limits-and-backends.md](./limits-and-backends.md)
- [troubleshooting.md](./troubleshooting.md)
