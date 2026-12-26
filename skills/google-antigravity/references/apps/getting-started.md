---
source: https://antigravity.google/docs/apps#getting-started
---

# Antigravity Apps: getting started

No manual plugin install is required. When you ask Antigravity to build and publish a web app in a Remote Agents conversation, the agent prompts you to connect Google Cloud before writing code.

## Signature / Usage

To build and deploy your first app, do the following:

```bash
agy --remote-agent
```

1. Start a [Remote Agents](../app-agent/remote-agents.md) conversation. In the **Antigravity App**, switch **This Computer** to **Remote**; in the CLI, run `agy --remote-agent`.
2. Ask Antigravity to build and deploy your app, or start from an [example prompt](./example-prompts.md).
3. When prompted, connect **Google Cloud: Antigravity Apps** with the same personal Google Account signed in to Antigravity:
    - **Antigravity App and web**: Click **Add** (or **Sign in**) on the in-chat card.
    - **Antigravity Mobile**: Tap **Connect** on the in-chat card, or open **Settings** > **Manage plugins** (Android) or **Settings** > **Plugins** (iOS and iPadOS).
    - **Antigravity CLI**: Run `/plugin` and sign in to **Google Cloud: Antigravity Apps**.
4. If the agent doesn’t continue automatically, send a follow-up message in the same conversation.
5. If prompted, accept the Terms of Service and confirm your project in chat (eligible accounts get a no-cost Starter Tier project automatically).
6. Open the returned HTTPS URL to view your live app.

## Notes

- Where available in the **Antigravity App** or on [antigravity.google.com](https://antigravity.google.com), you can also connect ahead of time by opening **Apps** in the right side panel and clicking **Connect Google Cloud**.

### Deploying an app you built locally?

Push your local app to a GitHub repository (or upload the files as a **Resource** in a Remote Agents project in the Antigravity App or on the web) before deploying from Remote Agents.

- Source: https://antigravity.google/docs/apps#getting-started (retrieved 2026-12-26)

## Related

- [overview.md](./overview.md)
- [example-prompts.md](./example-prompts.md)
- [troubleshooting.md](./troubleshooting.md)
- [remote-agents.md](../app-agent/remote-agents.md)
