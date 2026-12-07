---
source: https://antigravity.google/docs/install
---

# Authenticate: Antigravity App

Sign in to the Antigravity App with a personal Google Account, a Gemini Enterprise / Google Cloud business account, or Application Default Credentials.

## Signature / Usage

Antigravity uses a unified authentication layer across **Antigravity App**, **Antigravity CLI**, and **Antigravity for IDEs**, so signing in on one local surface shares your credentials across your local environment. The **Antigravity SDK** authenticates per application using API keys, Google Cloud Application Default Credentials (ADC), or local models.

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
4. Once authenticated, the browser redirects back to Antigravity App. On first launch (`v2.30.0+`), select what best describes your work (or click **Skip** for the default **Software Engineering** setup) and confirm **Terms & Data Use** to configure your initial interface layout and starter prompts on **Home**.

Google Workspace plans don't include Antigravity plans. To compare your options, including paying as you go with your own Google Cloud project, refer to the Google Workspace accounts page.

### Gemini Enterprise and Google Cloud account

Google Antigravity uses a single sign-on (SSO) flow for business accounts. You can use a Gemini Enterprise license or pay as you go with your own Google Cloud project:

1. Start **Antigravity App** and select **Use Business Account** (subject to the Google Cloud Terms of Service). If you've signed in before, select **Other sign-in options** first.
2. Under **Business Account Sign In**, choose your organization's sign-in method:
   - **Standard Google Cloud, Google Workspace, or Cloud Identity accounts**: Click **Continue with Google Cloud**.
   - **BYOID / Workforce Identity Federation (WIF)**: Skip **Continue with Google Cloud** (selecting it can route you to the wrong tenant). Expand **Use Advanced SSO Config**, paste your administrator's provider resource name into **WIF Config**, and click **Sign In with SSO**.
3. Complete authentication in your browser.
4. In **Select Billing Model**, choose how you pay:
   - **Subscription**: Select the Gemini Enterprise license linked to your project. If it isn't listed, select **Other License** to self-assign a license by entering your Google Cloud Project ID and selecting a location (`global`, `us`, or `eu`).
   - **Pay As You Go**: Enter your Google Cloud Project ID and choose a region to pay per token without a Gemini Enterprise license.

**Project Switching & Governance**: To switch to a different Google Cloud project or location, log out of Antigravity App and log back in to select your new project or region. Ensure the **Gemini Enterprise API** (`aiplatform.googleapis.com`) is enabled in your project.

### Bring your own Gemini API key

After signing in with a personal Google Account in the desktop **Antigravity App** (`v2.38.0+`), you can optionally add a personal Gemini API key under **Settings** > **Models** > **API Keys** to bill local conversations to your Gemini Developer API account instead of your Antigravity plan quota. This option is for personal Google Accounts only and isn't available for Google Workspace or Gemini Enterprise accounts.

## Notes

- `GEMINI_API_KEY` and Gemini Developer API billing belong to the Gemini API (google-gemini-api skill); Antigravity only routes local model requests through the key.
- Source: https://antigravity.google/docs/install (retrieved 2026-12-07)

## Related

- [Bring your own Gemini API key](./bring-your-own-gemini-api-key.md)
- [Authenticate the CLI](./authenticate-cli.md)
- [Enterprise sign-in](./enterprise-sign-in.md)
- [Pay as you go](./pay-as-you-go.md)
