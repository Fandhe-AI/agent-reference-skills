---
source: https://docs.slack.dev/tools/bolt-js/deployments/vercel
---

# Deploying to Vercel

Clone the Bolt with Next.js template on Vercel and point a manifest-created Slack app at it.

## Signature / Usage

Manifest settings (excerpt):

```json
  "settings": {
    "event_subscriptions": {
      "request_url": "https://<your-domain>/api/slack/events",
      "bot_events": [
        "app_home_opened",
        "assistant_thread_context_changed",
        "assistant_thread_started",
        "message.channels",
        "message.im"
      ]
    },
    "interactivity": {
      "is_enabled": true,
      "request_url": "https://<your-domain>/api/slack/events"
    }
  }
```

For local runs only:

```sh
export AI_GATEWAY_API_KEY="your-key-here"
```

## Options / Props

| Environment variable | Source |
| --- | --- |
| `SLACK_BOT_TOKEN` | **Install App** page |
| `SLACK_SIGNING_SECRET` | **Basic Information** |
| `AI_GATEWAY_API_KEY` | Vercel **AI Gateway** → **API Keys**; deployments use OIDC instead |

## Notes

- The Request URL path is `/api/slack/events`, not the Bolt default. Update slash command, events and interactivity URLs after the first deployment.
- Redeploy after changing environment variables.
- The template manifest declares the legacy `assistant_view`; new apps only get `agent_view` (see [Agent features](./adding-agent-features.md)).
- The sample manifest sets `messages_tab_enabled: false` although the guide expects DMs to work.
- Template: `https://github.com/vercel-labs/slack-bolt/tree/master/examples/nextjs`.

## Related

- [Agent features](./adding-agent-features.md)
