---
source: https://antigravity.google/docs/apps#troubleshooting
---

# Antigravity Apps: troubleshooting

Common problems when connecting Google Cloud, deploying, and mapping domains with Antigravity Apps.

## Signature / Usage

In Antigravity CLI, connect Google Cloud from:

```text
/plugin
```

## Options / Props

| Symptom | What to do |
| --- | --- |
| **Can’t find Apps or connect Google Cloud** | Confirm you’re in a [Remote Agents](../app-agent/remote-agents.md) conversation (not a local session) and signed in with a personal **Google AI Pro** or **Google AI Ultra** account. Connect with that same personal Google Account from the in-chat prompt, the **Apps** sidecar (where available), or `/plugin` in **Antigravity CLI** rather than running `gcloud auth login`. If the **Apps** sidecar isn’t shown in your session, connect in chat or `/plugin` and manage deployments in chat. |
| **Account not eligible for Starter Tier** | Starter Tier eligibility requires no active or prior paid Cloud Billing account, sufficient account activity, and a supported territory (see [Google Cloud Starter Tier eligibility](https://docs.cloud.google.com/docs/starter-tier#eligibility)). Select or create a standard Google Cloud project with billing enabled instead. |
| **Terms of Service prompt during first deploy** | Review and confirm acceptance in chat so Antigravity can finish provisioning your no-cost Starter Tier project. |
| **Reached the 10-app Starter Tier limit** | Delete an unused Cloud Run service (and any attached `.cloud.run` mapping) in chat or in the Google Cloud console, switch to an existing billed project, or ask Antigravity in chat to upgrade your project (or click **Upgrade** in the **Apps** sidecar, where available) to link billing in place without redeploying. |
| **Existing repo fails to start on Starter Tier** | Starter Tier uploads your prebuilt workspace directly (`--no-build`). Make sure `.gcloudignore` does not exclude runtime dependencies such as `node_modules/` or built output folders. |
| **`.cloud.run` domain rejected** | Verify the subdomain is 6–63 lowercase letters, numbers, or hyphens, doesn’t start or end with `-`, isn’t already taken by another app, and follows the reserved-name rules in [Custom `.cloud.run` domains](./manage-and-domains.md). |
| **Google Sign-In fails after changing a `.cloud.run` domain** | Mapping or changing a `.cloud.run` domain in the **Apps** sidecar doesn’t update Firebase Auth automatically. Ask Antigravity in chat to authorize the new domain, then wait up to a minute for it to propagate. |

## Notes

- Source: https://antigravity.google/docs/apps#troubleshooting (retrieved 2026-12-26)

## Related

- [getting-started.md](./getting-started.md)
- [limits-and-backends.md](./limits-and-backends.md)
- [manage-and-domains.md](./manage-and-domains.md)
- [remote-agents.md](../app-agent/remote-agents.md)
