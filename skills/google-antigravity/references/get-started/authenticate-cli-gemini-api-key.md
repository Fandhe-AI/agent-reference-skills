---
source: https://antigravity.google/docs/install?tab=cli#using-a-gemini-api-key
---

# Authenticate CLI with a Gemini API Key

Run Antigravity CLI with your own Gemini API key instead of a signed-in Google account; requests go directly to the Gemini API and no account session is established.

## Signature / Usage

This suits headless and CI runs, where no browser is available to complete a sign-in. Create a key in Google AI Studio (https://aistudio.google.com/app/api-keys). To use a Gemini API key, you have to set a provider and an environment variable with the API key. Only setting a `GEMINI_API_KEY` environment variable on its own has no effect.

Set `modelProvider` to `gemini` in `~/.gemini/antigravity-cli/settings.json`:

```json
{
  "modelProvider": "gemini"
}
```

Export your key as `GEMINI_API_KEY`:

```bash
export GEMINI_API_KEY="your-api-key"
```

This applies to the current shell only. Add the same line to your shell profile, such as `~/.zshrc` or `~/.bashrc`, to persist it across sessions. Then start the CLI:

```bash
agy
```

The CLI skips the sign-in screen and opens the main interface directly. The header shows **Gemini API key** instead of your account email.

### Point the CLI to a custom endpoint

To send model requests to a different Gemini-compatible endpoint, set the `GOOGLE_GEMINI_BASE_URL` environment variable:

```bash
export GOOGLE_GEMINI_BASE_URL="https://your-endpoint.example.com"
```

### Revert to default authentication

1. Remove `modelProvider` from `~/.gemini/antigravity-cli/settings.json`.
2. Restart the CLI to sign in to your account.

## Options / Props

Troubleshooting API key authentication:

| Symptom | Cause | Resolution |
| --- | --- | --- |
| The CLI exits at startup reporting that `GEMINI_API_KEY` is not set | `modelProvider` is `gemini` but the key is missing from the environment | Export `GEMINI_API_KEY`, or remove `modelProvider` to use the default authentication |
| The CLI signs in normally and ignores the setting | `modelProvider` holds an unrecognized value | `gemini` is the only accepted value. Check the spelling and restart the CLI |
| A key set through `GOOGLE_API_KEY` or a `.env` file has no effect | The CLI reads the credential only from `GEMINI_API_KEY` in the environment, and does not load `.env` files | Export `GEMINI_API_KEY` in your shell or shell profile |
| Requests fail mid-session with a generic model error | The key is invalid, revoked, or lacks access to the requested model | Verify the key in Google AI Studio. The CLI checks only that the key is non-empty at startup, so an unusable key only surfaces on the first conversation |

## Notes

- When you use the authentication with a `GEMINI_API_KEY`, `/logout` has no effect because there is no stored session to clear.
- The CLI cannot start if you unset the `GEMINI_API_KEY` environment variable, but still have the `modelProvider` set to `gemini`.
- `GEMINI_API_KEY` is the Gemini Developer API key (google-gemini-api skill covers that API); `GOOGLE_GEMINI_BASE_URL` and `modelProvider` are Antigravity CLI settings. The separate Gemini CLI (`gemini`, google-gemini-cli skill) has its own key handling.
- Source: https://antigravity.google/docs/install (retrieved 2026-12-07)

## Related

- [Authenticate the CLI](./authenticate-cli.md)
- [Bring your own Gemini API key (App)](./bring-your-own-gemini-api-key.md)
