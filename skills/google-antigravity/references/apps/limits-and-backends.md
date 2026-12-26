---
source: https://antigravity.google/docs/apps#whats-included
---

# Antigravity Apps: tier limits and backends

Antigravity Apps provisions and manages your Google Cloud Run deployments end to end—covering no-cost Starter Tier hosting, live management from chat (or the **Apps** sidecar, where available), custom `.cloud.run` domains, and full-stack backends.

## Signature / Usage

**Bringing your own code?** Apps must listen on `0.0.0.0:${PORT:-8080}` in Cloud Run (Antigravity configures this automatically for apps it builds). Starter Tier direct uploads support Node.js (`nodejs24` / `nodejs22`), Python (`python314` / `python313`), and Go (`go126`, or `osonly24` for precompiled binaries).

```text
0.0.0.0:${PORT:-8080}
```

## Options / Props

### Tier limits

Eligible personal accounts get one Google-managed **No-cost** Starter Tier project (shared across supported Google tools, with no fixed expiration and no credit card required), or you can deploy to any existing billed Google Cloud project:

| Capability | No-cost Starter Tier | Standard Google Cloud billing |
| --- | --- | --- |
| **Live apps (Cloud Run services)** | Up to **10 no-cost apps** per Starter Tier project (shared across supported Google tools such as Google AI Studio) | Standard Google Cloud project quotas |
| **Credit card required** | No (no-cost Starter Tier, no billing account needed) | Yes (linked Cloud Billing account) |
| **HTTPS URLs and `.cloud.run` domains** | Included | Included (plus third-party custom domains) |
| **Scaling and deployment** | Single supported region, scales to zero, 1 max instance per service, no startup CPU boost, direct upload of prebuilt files (`--no-build`) | Multi-region, full autoscaling, custom CPU/memory, and server-side container builds |
| **Starter Tier services** | Cloud Firestore, Firebase Auth (Google Sign-In), and Firebase SQL Connect (PostgreSQL) | Cloud Firestore, Firebase Auth, and all Google Cloud APIs (standard quotas) |
| **Connected services** | Google Maps Platform (Maps Demo Keys) and select Google Workspace APIs (not Starter Tier services; governed only by their own Terms of Service, with separate usage tiers for Google Workspace APIs) | Standard Google Maps Platform and Google Workspace APIs |

## Notes

### Upgrading to a billed project

If your account isn’t eligible for Starter Tier—or when you need more than 10 apps, autoscaling, third-party domains, or additional Google Cloud APIs—use a standard Google Cloud project, or ask Antigravity in chat to upgrade your project (or click **Upgrade** in the **Apps** sidecar, where available) to link billing **in place** without redeploying. Linking a Cloud Billing account doesn’t automatically remove the Cloud Firestore daily quota cap (remove it by upgrading the database in the Firebase console; see [Add billing to get more Firestore quota](https://firebase.google.com/docs/ai-assistance/ai-studio-integration#add-billing)) or change Google Workspace APIs usage tiers or quotas. For supported services, eligibility rules, and upgrade details, see the [Google Cloud Starter Tier overview](https://docs.cloud.google.com/docs/starter-tier).

### Backends and Google Cloud APIs

- **Firebase Auth (Google Sign-In)**: Antigravity creates or reuses a Firebase Web App, enables Google Sign-In, and authorizes your Cloud Run and `.cloud.run` redirect URIs when deployed or mapped in chat (allow up to a minute to propagate). If you map or change a `.cloud.run` domain in the **Apps** sidecar, ask Antigravity in chat to authorize the new domain.
- **Cloud Firestore**: Antigravity provisions a Firestore database and deploys scoped `firestore.rules` (authenticated, user-scoped access by default, or public reads when requested).
- **Firebase SQL Connect**: For relational databases, Antigravity provisions PostgreSQL backed by Cloud SQL for PostgreSQL (developer edition). Direct Cloud SQL databases exported from Google AI Studio aren’t compatible with this integration.
- **Connected services**: Starter Tier projects can also connect to **Google Maps Platform** (using auto-provisioned Maps Demo Keys) and select end-user **Google Workspace APIs** (Drive, Docs, Sheets, Slides, Calendar, Gmail, Forms, Tasks, and Picker). Connected services aren’t Starter Tier services and are governed only by their own Terms of Service (Google Workspace APIs also follow a separate usage tiering model); see [Starter Tier connected services](https://docs.cloud.google.com/docs/starter-tier#connected-services).

- Source: https://antigravity.google/docs/apps#whats-included (retrieved 2026-12-26)

## Related

- [overview.md](./overview.md)
- [manage-and-domains.md](./manage-and-domains.md)
- [troubleshooting.md](./troubleshooting.md)
