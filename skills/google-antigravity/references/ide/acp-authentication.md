---
source: https://antigravity.google/docs/ide/extensions/acp#authentication
---

# ACP authentication

How `agy acp` signs in when an editor starts an ACP session.

## Signature / Usage

When your editor starts an ACP session without cached credentials (including after upgrading from an earlier ACP extension release), requests return `Authentication required` (code `-32000`) and the client prompts you to sign in directly in the editor using one of these methods. If you already signed in locally with an interactive `agy` session, `agy acp` reuses those cached credentials automatically.

> **Note**: **Upgrading from an earlier ACP extension release?** Previously stored credentials don’t carry over to `agy acp`. Sign in once when prompted; afterward, `agy acp` and Antigravity CLI share the same cached credentials. Existing conversations are imported automatically when you reopen them.

To pass an API key through the editor, set it in the agent’s environment. For example, in Zed:

```json
{
  "agent_servers": {
    "Antigravity": {
      "type": "custom",
      "command": "agy",
      "args": ["acp"],
      "env": { "GEMINI_API_KEY": "<your-api-key>" }
    }
  }
}
```

> **Caution**: Editor settings files are stored in plain text and are often synced or shared. Don’t commit a settings file that contains an API key. Where possible, sign in through the editor or with `agy` instead, or export `GEMINI_API_KEY` in the environment that launches your editor.

## Options / Props

| Method | ID | Notes |
| --- | --- | --- |
| Continue with Google | `oauth-personal` | Opens the unified browser sign-in flow for both personal Google Accounts and **Gemini Enterprise** (including Google Cloud SSO, BYOID / WIF, and license selection) |
| Gemini API key | `gemini-api-key` | Reads `GEMINI_API_KEY` from the agent’s environment, or uses an API key passed by the client in `_meta` |
| Gemini Enterprise Agent Platform | `agent-platform` | Formerly Vertex AI. Uses Application Default Credentials with `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION`, or `gcp.project` and `gcp.location` in `settings.json` |
| Log in from the terminal | `terminal-login` | Signs in with a personal Google Account by pasting a code in a terminal. Works over SSH. Only offered to clients that support ACP terminal authentication |

## Notes

- This is the Gemini API key used by Antigravity CLI; for the Gemini API itself see the google-gemini-api skill.
- The earlier `auth.type` JSON settings and the `oauth-business` method are no longer on the page; `oauth-personal` now covers Gemini Enterprise too.
- Source: https://antigravity.google/docs/ide/extensions/acp (retrieved 2026-12-23). Images and on-page navigation links are not reproduced.

## Related

- [acp](./acp.md)
- [acp-flags](./acp-flags.md)
