---
source: https://antigravity.google/docs/ide/extensions/acp#authentication
---

# ACP authentication

`agy acp` uses the credentials you cached with an interactive `agy` session. If no credentials are available, requests fail with the error `Authentication required` (code `-32000`), and the client can ask you to sign in with one of the methods below.

## Signature / Usage

To pass an API key through the editor, set it in the agent's environment. For example, in Zed:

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

## Options / Props

| Method | ID | Notes |
| --- | --- | --- |
| Log in with Google | `oauth-personal` | Opens a browser sign-in for a personal Google account |
| Log in with Gemini Enterprise | `oauth-business` | Opens a browser sign-in for a Gemini Enterprise account |
| Gemini API key | `gemini-api-key` | Reads `GEMINI_API_KEY` from the agent's environment |
| Gemini Enterprise Agent Platform | `agent-platform` | Formerly Vertex AI. Uses Application Default Credentials with `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION`, or `gcp.project` and `gcp.location` in `settings.json` |
| Log in from the terminal | `terminal-login` | Signs in with your Google account by pasting a code in a terminal. Works over SSH. Only offered to clients that support ACP terminal authentication |

## Notes

- Caution: Editor settings files are stored in plain text and are often synced or shared. Don't commit a settings file that contains an API key. Where possible, sign in with `agy` instead, or export `GEMINI_API_KEY` in the environment that launches your editor.
- This is the Gemini API key used by Antigravity CLI; for the Gemini API itself see the google-gemini-api skill.
- Source: https://antigravity.google/docs/ide/extensions/acp (retrieved 2026-12-07)

## Related

- [acp](./acp.md)
- [acp-flags](./acp-flags.md)
