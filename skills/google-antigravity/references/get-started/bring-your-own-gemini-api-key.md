---
source: https://antigravity.google/docs/models#bring-your-own-gemini-api-key
---

# Bring Your Own Gemini API Key

Add a personal Gemini API key from Google AI Studio in the desktop Antigravity App (`v2.38.0+`) to bill local conversation model usage to your Gemini Developer API account instead of your Antigravity plan quota.

## Signature / Usage

For the terminal, set `modelProvider` and `GEMINI_API_KEY` as described in the CLI Gemini API key page. In the App, configure the key under **Settings** > **Models** > **API Keys**; the key's availability is limited to personal Google Accounts in the desktop App (`v2.38.0+`).

Key storage identifiers (macOS / Windows service name, Linux file path):

```text
antigravity.byok
~/.config/antigravity/byok-secrets.json
```

### Configure a Gemini API key in Antigravity App

1. Create a Gemini API key in Google AI Studio (https://aistudio.google.com/apikey).
2. Sign in to the desktop **Antigravity App** (`v2.38.0+`) with your personal Google Account.
3. Open **Settings** > **Models** and locate the **API Keys** section.
4. Paste your key into the **Gemini API Key** field, then press Enter or click outside the field to save it automatically. Press Esc to discard an unsaved draft.
5. Click **Relaunch** next to the **Inactive — Relaunch to apply** notice (or restart Antigravity App manually). After relaunching, the status changes to **Active**.

While your key is active, the model selector in local conversations displays **Using your Gemini API key** with a **Manage API Key** shortcut back to **Settings** > **Models** > **API Keys**.

- **Replace a saved key**: Paste the new key into **Gemini API Key**, press Enter (or click outside the field), and click **Relaunch** next to **Using previous key — Relaunch to update**.
- **Switch back to your Antigravity plan quota**: There is no enable/disable toggle or per-conversation switch. Click the **Delete key** (trash) icon in the **Gemini API Key** field, then click **Relaunch** next to **Key still active — Relaunch to stop**. To use your API key again later, paste and save it again and relaunch.

### What uses your API key vs. your Antigravity plan

While a personal Gemini API key is active in **Antigravity App**, you stay signed in to your Google Account, and **your API key always takes precedence over your Antigravity plan** for supported local features. Antigravity doesn't consume your plan quota first, and it doesn't automatically fall back to your plan if your API key hits a rate limit, runs out of quota, or returns an authentication error; requests fail until you fix or replace the key, or delete it and relaunch.

| Feature | Billing and routing when API key is active |
| --- | --- |
| **Local conversations (agent models)** | Your personal Gemini API key (Gemini Developer API pricing) |
| **Commit message generation** | Your personal Gemini API key (Gemini Developer API pricing) |
| **Cloud (remote) conversations** | Your Antigravity plan quota and full plan model list |
| **Voice mode, dictation, and other non-model features** | Your Antigravity plan quota |

### Key storage

Your Gemini API key is stored locally on your computer. The full key is write-only in Settings; after you save it, the input displays only a masked placeholder showing the last two characters:

- **macOS and Windows**: Stored in your operating system's credential manager or keychain under the `antigravity.byok` service.
- **Linux**: Stored in a `0600` (owner read/write) file at `~/.config/antigravity/byok-secrets.json` (within your user configuration directory).

### Limitations

- **Personal Google Accounts only**: Not supported for Google Workspace, Gemini Enterprise, Pay As You Go, or enterprise-managed accounts. Organizations should use Gemini Enterprise or Pay As You Go on Google Cloud instead.
- **Desktop Antigravity App (`v2.38.0+`) only**: The **API Keys** setting isn't available on Antigravity Web, Android, IDE extensions, or CLI-launched web sessions.
- **Sign-in required**: Unlike Antigravity CLI, Antigravity App requires you to remain signed in to your personal Google Account so account settings, cloud conversations, and non-model features continue to work.
- **Gemini models only for local conversations**: Third-party partner models (such as Claude and OpenAI models) are unavailable in local conversations until you delete the key and relaunch.
- **Local conversations only**: Remote (cloud) agents always use your Antigravity plan quota and plan model catalog.
- **No on/off toggle or automatic fallback**: Saving a key enables it at the next launch.
- **Relaunch required**: Saving, replacing, or deleting a key takes effect only after you relaunch Antigravity App (routing is locked in at startup).
- **Not manageable over Remote Control**: Viewing API key status and saving or deleting keys are blocked over Remote Control.
- **Machine-scoped storage**: A saved key is stored per OS user login rather than per Google Account, though it is only activated when you are signed in with an eligible personal Google Account.
- **No custom endpoint URL in the App**: Antigravity App sends requests directly to the public Gemini Developer API. Custom Gemini-compatible base URLs (`GOOGLE_GEMINI_BASE_URL`) are supported in Antigravity CLI only.
- **Validation happens on use**: Keys aren't tested when saved. If a key is invalid, revoked, or lacks access to a model, requests fail when you send a message.

## Notes

- The Gemini Developer API itself (keys, pricing, `generateContent`) is covered by the google-gemini-api skill; this page covers only how Antigravity App routes requests through the key.
- The CLI equivalent (`modelProvider` and `GEMINI_API_KEY`) is in the CLI Gemini API key page.
- The models page still places **API Keys** above **Model Quota**, but App v2.43.0 split **Models & Usage** into **Models** and **Usage** and moved model quota to **Usage** (https://antigravity.google/docs/changelog). The settings page lists **API Keys** in its **Usage** row; the models, install, and plans pages say **Settings** > **Models** > **API Keys**.
- Source: https://antigravity.google/docs/models#bring-your-own-gemini-api-key (retrieved 2026-12-23)

## Related

- [Authenticate CLI with a Gemini API key](./authenticate-cli-gemini-api-key.md)
- [Plans](./plans.md)
- [Choose a model](./models.md)
