---
source: https://antigravity.google/docs/apps
---

# Antigravity Apps: deploy and host apps

Turn a prompt into a live, shareable web app—with its own HTTPS link, saved data, and Google Sign-In—without configuring servers or opening the Google Cloud console. **Antigravity Apps** publishes web apps, sites, and APIs directly from [Remote Agents](../app-agent/remote-agents.md), with up to **10 no-cost live apps** and no credit card required for eligible personal accounts on Google AI Pro or Google AI Ultra.

Instead of stopping at a static preview, you can publish multi-user apps that stay online and save changes across visits:

## Signature / Usage

- **Small-business tools**: A class or appointment booking portal with an owner schedule view, a quote and invoice builder, or an order and inventory tracker.
- **Team and community hubs**: A customer feedback and roadmap board with upvotes, a volunteer shift sign-up sheet, or a neighborhood guide with an interactive map.
- **Shared apps for friends and family**: A group trip planner with a shared itinerary and split expenses, an event RSVP site, or a family recipe box.
- **Sites, APIs, and interactive fun**: A personal portfolio, a REST API in Node.js, Python, or Go, or an animated browser game with a shared leaderboard.

Describe what you want to build, and Antigravity handles the Google Cloud setup in chat: hosting (Google Cloud Run), a custom `.cloud.run` address, a persistent database with scoped access rules (Cloud Firestore), and Google Sign-In (Firebase Authentication). If an app outgrows **Google Cloud Starter Tier**, you can upgrade in place without redeploying.

In Antigravity CLI, start the Remote Agents session that deploys apps with:

```bash
agy --remote-agent
```

## Notes

- Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, Web

### Availability

- **Where it works**: Available in [Remote Agents](../app-agent/remote-agents.md) across the **Antigravity App** (switch the runtime selector from **This Computer** to **Remote**), the **web** ([antigravity.google.com](https://antigravity.google.com)), [Antigravity Mobile](../app-agent/mobile-overview.md) (Android, iOS, and iPadOS), and **Antigravity CLI** (`agy --remote-agent`). Not available in local sessions.
- **Eligible accounts**: Requires a personal Google Account on **Google AI Pro** or **Google AI Ultra** (not available on Free plans, Google AI Plus, or work or school accounts). Connect Google Cloud with the same personal Google Account signed in to Antigravity.
- **Starter Tier fallback**: No-cost **Google Cloud Starter Tier** availability depends on account and regional eligibility (see [Google Cloud Starter Tier eligibility](https://docs.cloud.google.com/docs/starter-tier#eligibility)). If your account isn’t eligible for Starter Tier, you can still deploy using your own standard Google Cloud project with billing enabled.

### Next steps

- [Google Cloud Starter Tier overview](https://docs.cloud.google.com/docs/starter-tier): Supported services, eligibility criteria, and upgrade details.
- [Remote Agents](../app-agent/remote-agents.md): Learn how cloud environments, GitHub resources, environment variables, and network secrets work.
- [Antigravity Mobile](../app-agent/mobile-overview.md): Build, monitor, and deploy remote apps from Android, iOS, and iPadOS.

- Source: https://antigravity.google/docs/apps (retrieved 2026-12-26)

## Related

- [getting-started.md](./getting-started.md)
- [limits-and-backends.md](./limits-and-backends.md)
- [remote-agents.md](../app-agent/remote-agents.md)
- [mobile-overview.md](../app-agent/mobile-overview.md)
