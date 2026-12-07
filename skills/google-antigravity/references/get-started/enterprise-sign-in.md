---
source: https://antigravity.google/docs/enterprise#sign-in-and-license-selection
---

# Antigravity in Gemini Enterprise: Sign-in and Licenses

Connect Antigravity to Gemini Enterprise with Google Cloud SSO, BYOID / Workforce Identity Federation (WIF), or Application Default Credentials (ADC).

## Signature / Usage

Enable ADC for headless environments (generate credentials, then enable per surface):

```bash
gcloud auth application-default login --project {GCP_PROJECT}
```

CLI: export `AGY_ADC_AUTH=true` before running `agy` (run `unset AGY_ADC_AUTH` to sign out):

```bash
export AGY_ADC_AUTH=true
```

App and IDE: launch from a terminal with `AGY_ADC_AUTH=true`, or set `"enableAdc": true` in `~/.gemini/config/config.json`:

```json
{
  "userSettings": {
    "enableAdc": true
  }
}
```

### Overview

To deploy Google Antigravity using models hosted directly within your organization's Google Cloud infrastructure, integrate with Gemini Enterprise. Every session runs under Google Cloud's enterprise security controls, data residency guarantees, and the Google Cloud Terms of Service. Enterprise integration is supported for the Antigravity App, Antigravity CLI, and Antigravity IDE extensions (VS Code, Visual Studio, JetBrains, Zed, Xcode, Eclipse). **Antigravity IDE** (standalone) is not supported for enterprise deployments, and legacy **Gemini Code Assist** IDE extensions support only first-party Gemini models.

Two ways to connect:

- **Gemini Enterprise Pay-as-you-go**: No seat license. Usage is billed to an eligible Cloud Billing account linked to your Google Cloud project (an invoiced account, or a self-serve account with prepaid credits), and each user needs the `roles/discoveryengine.agentspaceUser` IAM role. When you sign in, select it as your license under **Subscription**. It's separate from the **Pay As You Go** billing model, which doesn't need a Gemini Enterprise license.
- **Gemini Enterprise Standard or Plus license**: Connect with your **Gemini Enterprise Standard** or **Gemini Enterprise Plus** seat license to get access to included first-party quotas, managed overages, and centralized administrative controls across the Antigravity App, Antigravity CLI (`agy`), and Antigravity IDE extensions. No separate per-user Antigravity license is required.

Data residency and security: satisfies private networking (VPC Service Controls). Regional data residency constraints apply to first-party Gemini models; third-party model inference runs in `global`, `us`, and `eu` locations (in-country regions are not supported).

### Google Cloud SSO sign-in workflow

1. Launch the **Antigravity App**, run `agy` (or run `/logout` inside `agy` to switch accounts) in the **Antigravity CLI**, or open your IDE extension.
2. Start a business sign-in (subject to the Google Cloud Terms of Service): select **Use Business Account** in the Antigravity App (or in VS Code, Visual Studio, or Eclipse), or **Use a Google Cloud project** in the CLI. (If you've signed in before, select **Other sign-in options** first.) For IntelliJ-based IDEs, Zed, or Xcode, refer to the IDE extensions page.
3. Select **Continue with Google Cloud** and complete authentication in your browser.
4. In **Select Billing Model**, select **Subscription** (**Subscriptions** in the CLI).
5. Select the license linked to your Google Cloud project. If your license isn't listed, select **Other License** in the App, or **Can't find your subscription? Enter a Google Cloud project** in the CLI, to self-assign a license by entering your project ID and selecting a location (`global`, `us`, or `eu`). In the CLI, your project and location are saved under `gcp` in `~/.gemini/antigravity-cli/settings.json` to pre-fill future sign-ins.

To pay per token with your own Google Cloud project instead, select **Pay As You Go** in step 4. **Data-sharing and project logging notice**: Your customer telemetry and model interactions are logged directly to the Google Cloud project corresponding to the license you select. You can maintain **one license per project and location**.

### BYOID and WIF

Bring Your Own Identity (BYOID) uses Workforce Identity Federation (WIF) to let your organization authenticate through an external identity provider, such as Okta, instead of a standard Google Account. If your organization authenticates through an external identity provider (such as Okta or Microsoft Entra ID), **do not** select **Continue with Google Cloud**; that button is only for standard Google Cloud, Google Workspace, or Cloud Identity accounts and can route you to the wrong tenant or trigger `PERMISSION_DENIED` errors.

1. Start a business sign-in as above.
2. Skip **Continue with Google Cloud**. Under **Business Account Sign In**, expand **Use Advanced SSO Config** in the App, or select **Use advanced SSO config** in the CLI.
3. Paste the Workforce Identity Provider resource name provided by your administrator (for example, `locations/global/workforcePools/POOL_ID/providers/PROVIDER_ID`) into the **WIF Config** field in the App, or at the **SSO Endpoint:** prompt in the CLI.
4. Click **Sign In with SSO** in the App (or press Enter in the CLI), then complete sign-in through your federated identity provider in your browser.
5. Select a billing model and a license, as described in the Google Cloud SSO steps.

If the same email address exists across multiple identity providers, sign in with the identity that matches your Gemini Enterprise license.

### ADC (Headless)

Antigravity supports authentication using Google Cloud Application Default Credentials across the **Antigravity CLI**, **Antigravity App**, and **Antigravity IDE**. Verify that your credentials file exists (on Linux and macOS, `~/.config/gcloud/application_default_credentials.json`).

How ADC resolves credentials, project, and location:

- **Credentials**: Resolved using the standard ADC search order.
- **Project ID**: Resolved in order from (1) `quota_project_id` in the ADC file, (2) `GOOGLE_CLOUD_QUOTA_PROJECT` environment variable (CLI only), or (3) the metadata server project ID (for service accounts).
- **Location**: Resolved from `GOOGLE_CLOUD_LOCATION` (CLI) or the `location` field in the ADC file (Antigravity App / IDE), defaulting to `global`.

When authenticating with ADC, models older than Gemini 3 Flash are not supported, and image generation is not available in `eu` and `us` locations.

## Notes

- Gemini Enterprise here is the Google Cloud product (see gcp-agent-search for Gemini Enterprise / Agentspace); it is not Claude Code Enterprise or OpenAI Codex enterprise administration.
- Source: https://antigravity.google/docs/enterprise (retrieved 2026-12-07)

## Related

- [Enterprise supported models](./enterprise-models.md)
- [Enterprise administrator setup and troubleshooting](./enterprise-admin-and-troubleshooting.md)
- [Enterprise network and regions](./enterprise-network.md)
- [Authenticate the CLI](./authenticate-cli.md)
