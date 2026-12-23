---
source: https://antigravity.google/docs/install
---

# Authenticate: Antigravity App

Sign in to the Antigravity App with a personal Google Account, a business account (Google Workspace, Gemini Enterprise, or Google Cloud), or Application Default Credentials.

## Signature / Usage

Antigravity uses a unified authentication layer across **Antigravity App**, **Antigravity Mobile**, **Antigravity CLI**, and **Antigravity for IDEs**, so signing in on one local surface shares your credentials across your local environment, and signing in with the same Google Account on mobile links your remote sessions and paired Remote Control hosts. The **Antigravity SDK** authenticates per application using API keys, Google Cloud Application Default Credentials (ADC), or local models.

Generate local Application Default Credentials for your project, then enable ADC in Antigravity App:

```bash
gcloud auth application-default login --project {GCP_PROJECT}
```

Launch from a terminal with `export AGY_ADC_AUTH=true`, or enable the `enableAdc` user setting in `~/.gemini/config/config.json`:

```json
{
  "userSettings": {
    "enableAdc": true
  }
}
```

### Personal Google Account

1. Launch **Antigravity App**.
2. Click **Sign in** to open the browser authentication flow.
3. Complete the browser-based OAuth flow using your personal Google Account (Free, Pro, or Ultra plan).
4. Once authenticated, the browser redirects back to Antigravity App. On first launch (`v2.30.0+`), pick your work role (or click **Skip** for **Software Engineering**) and confirm **Terms & Data Use** to set your initial interface layout and starter prompts.

For a Google Workspace account, follow user onboarding on the Google Workspace accounts page to sign in or request access, or administrator setup to enable pay-as-you-go prepaid credits.

### Business, Google Workspace, and Gemini Enterprise account

Google Antigravity uses a single sign-on (SSO) flow for business accounts across Google Workspace pay-as-you-go, Gemini Enterprise, and Google Cloud projects:

1. Start **Antigravity App** and select your sign-in method:
   - **Google Workspace, Google Cloud, or Cloud Identity**: Click **Continue with Google**.
   - **BYOID / Workforce Identity Federation (WIF)**: Skip **Continue with Google** (it can route to the wrong tenant). Click **Use enterprise SSO (Workforce Identity Federation)**, paste your organization's **Workforce Identity Federation URL**, and click **Sign in with SSO**.
2. Complete authentication in your browser.
3. If your account has multiple business plans, choose how your session is billed on **Select plan** and click **Next** (single-plan accounts are selected automatically):
   - **Your plans**: Select your Google Workspace pay-as-you-go, Gemini Admin Console, or Google Cloud console Gemini Enterprise license.
   - **Use a Google Cloud project ID**: Select **Gemini Enterprise** (enter a Project ID and `Global`, `United States`, or `Europe` location) or **Gemini platform API** (Pay As You Go).

**Switching plans or projects**: Open **Settings > Account** and click **Manage** next to **Your plan** (or run `/logout` in the CLI). Direct Google Cloud project connections require the **Gemini Platform API** (`aiplatform.googleapis.com`).

### Bring your own Gemini API key

After signing in with a personal Google Account in the desktop **Antigravity App** (`v2.38.0+`), you can optionally add a personal Gemini API key under **Settings** > **Models** > **API Keys** to bill local conversations to your Gemini Developer API account instead of your Antigravity plan quota. This option is for personal Google Accounts only and isn't available for Google Workspace or Gemini Enterprise accounts.

## Notes

- `GEMINI_API_KEY` and Gemini Developer API billing belong to the Gemini API (google-gemini-api skill); Antigravity only routes local model requests through the key.
- Source: https://antigravity.google/docs/install (retrieved 2026-12-23)

## Related

- [Bring your own Gemini API key](./bring-your-own-gemini-api-key.md)
- [Authenticate the CLI](./authenticate-cli.md)
- [Enterprise sign-in](./enterprise-sign-in.md)
- [Pay as you go](./pay-as-you-go.md)
