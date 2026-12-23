---
source: https://opencode.ai/docs/console/go/
---

# Go Subscription Setup

Connect OpenCode to an OpenCode Go subscription, select a Go model, and list available models.

```text
/connect
```

```text
/models
```

```jsonc title="opencode.jsonc"
{
  "$schema": "https://opencode.ai/config.json",
  "model": "opencode-go/kimi-k3",
}
```

```bash
curl https://opencode.ai/inference/go/v1/models
```

Session header required by Go for other clients:

```text
x-opencode-session: ses_...
```

## Notes

- Subscribe under **Go subscription** in the Console, run `/connect`, select **OpenCode**, and sign in with your OpenCode account.
- Go and Go Plus cover the member who subscribes and the workspace's API keys; other invited members use free models or the workspace balance. Go Teams covers every member of the workspace, starting from one member.
- Clients should identify with their own user agent (for example `my-coding-agent/1.0`) and send a stable `x-opencode-session` per conversation.
- Go base URL for other harnesses is `https://opencode.ai/inference/go`. Per-model prices and limits are on the live Console Go page and in the models endpoint, and may change.
