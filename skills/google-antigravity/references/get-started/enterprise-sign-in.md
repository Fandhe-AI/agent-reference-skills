---
source: https://antigravity.google/docs/business/authentication
---

# Antigravity in Gemini Enterprise: Sign-in and Licenses

Antigravity uses a unified authentication layer across its business-supported clients: Google Cloud SSO, BYOID / Workforce Identity Federation (WIF), Application Default Credentials (ADC), or API keys.

## Signature / Usage

Antigravity uses a unified authentication layer across its business-supported clients:

- **Supported**: **Antigravity App**, **Antigravity CLI (`agy`)**, and **Antigravity IDE extensions** (VS Code, Visual Studio, Eclipse, JetBrains IDEs, Android Studio, Zed, and Xcode).
- **Not supported**: Antigravity Web and Antigravity Mobile are not supported for **Gemini Enterprise** accounts (eligible Gemini Team and Google Workspace pay-as-you-go accounts can use Web and Mobile on Android, iOS, and iPadOS when remote features are enabled), and the standalone Antigravity IDE is for personal Google Accounts only.

Deployment scope

**Workforce Identity Federation (BYOID)** and **Application Default Credentials (ADC)** apply to **Google Cloud–managed** Gemini Enterprise and Google Cloud project deployments. **Gemini Team plans**, **Google Workspace pay-as-you-go**, and **Gemini Admin Console** deployments use **Continue with Google** (Google Workspace / Cloud Identity SSO).

### Choose an authentication method

Choose the tab below that matches your organization’s identity setup:

#### Google Cloud SSO

##### Sign in with Google Cloud SSO

Use unified Google sign-in for Google Workspace pay-as-you-go, Gemini Enterprise licenses, and Google Cloud project Pay As You Go:

1. **Start sign-in in your client**

    - **Antigravity App**: Click **Continue with Google**.
    - **Antigravity CLI (`agy`)**: Run `agy` and select **Continue with Google** (run `/logout` first if switching accounts). On earlier CLI versions, select **Use a Google Cloud project** → **Continue with Google Cloud**.
    - **IDE extensions**: Click **Sign In** (and choose **Sign in with Gemini Enterprise** if prompted).

2. **Authenticate in your browser**

    Complete sign-in with your work or Google Workspace account.

3. **Choose your plan or Google Cloud project**

    Single-plan accounts (such as Workspace pay-as-you-go) are selected automatically. Otherwise, pick a billing option on **Select plan** and click **Next**:

    | Option | What to choose |
    | --- | --- |
    | **Your plans** _(Workspace / Gemini Admin Console)_ | Pick **`<Tier name> for <Organization>`** (for example, **Google Workspace Business Standard for acme.com**, **Gemini Enterprise Standard for acme.com**, or **Google AI Expanded Access for acme.com**). |
    | **Your plans** _(Google Cloud console)_ | Pick **Gemini Enterprise `<Edition>` - `<project-id>`** with **Location: Global**, **United States**, or **Europe**. |
    | **Use a Google Cloud project ID** _(CLI: **Other billing options**)_ → **Gemini Enterprise** | Enter your **Google Cloud Project ID** and location (**Global**/`global`, **United States**/`us`, or **Europe**/`eu`) to discover or self-assign a license. |
    | **Use a Google Cloud project ID** → **Gemini platform API** _(CLI: **Pay As You Go**)_ | Enter your **Google Cloud Project ID** and multi-region (**Global**, **United States**, or **Europe**) to pay per token without a Gemini Enterprise license. |

**Note**:

- **Switch plans later**: In the Antigravity App, open **Settings > Account** and click **Manage** next to **Your plan**.
- **CLI project defaults**: The CLI saves your selected project and location under `gcp` in `~/.gemini/antigravity-cli/settings.json`. Run `/logout` and sign back in to change projects or regions in the CLI.

#### BYOID and WIF

##### Sign in with Bring Your Own Identity (Workforce Identity Federation)

Use Workforce Identity Federation (WIF) when your organization authenticates through an external identity provider such as Okta, Microsoft Entra ID, or Ping Identity:

Skip “Continue with Google” for BYOID / WIF

Don’t select **Continue with Google**—it’s only for Google Workspace, Google Cloud, or Cloud Identity accounts and can route you to the wrong tenant or trigger `PERMISSION_DENIED`. Use **Use enterprise SSO (Workforce Identity Federation)** in the App (or **Use Advanced SSO** in the CLI) instead.

1. **Open the enterprise SSO option**

    - **Antigravity App**: Click **Use enterprise SSO (Workforce Identity Federation)** on the welcome screen.
    - **Antigravity CLI (`agy`)**: Select **Use Advanced SSO**.
2. **Enter your Workforce Identity Federation URL**

    Paste the sign-in URL or provider path from your administrator into **Workforce Identity Federation URL** (**SSO Endpoint** in the CLI):

    - Full URL: `https://auth.cloud.google/signin/locations/global/workforcePools/POOL_ID/providers/PROVIDER_ID`
    - Provider path: `locations/global/workforcePools/POOL_ID/providers/PROVIDER_ID`

    Click **Sign in with SSO** (or press Enter in the CLI).

3. **Authenticate with your identity provider**

    Complete federated sign-in in your browser.

4. **Confirm your plan**

    On **Select plan**, choose your assigned license under **Your plans**—or select **Use a Google Cloud project ID** to connect a **Gemini Enterprise** or **Gemini platform API** project (**Global**, **United States**, or **Europe**)—and click **Next**.

**Note**:

- If your email address exists in multiple identity providers, sign in with the identity bound to your Gemini Enterprise license.
- Android Studio doesn’t support third-party Workforce Identity Federation providers. Use VS Code, JetBrains IDEs, the Antigravity App, or the Antigravity CLI instead.

#### ADC (Headless)

##### Authenticate with Application Default Credentials (ADC)

For remote servers, containers, and headless workflows, authenticate with Google Cloud Application Default Credentials (https://docs.cloud.google.com/docs/authentication/application-default-credentials):

1. **Generate local credentials for your project**

    ```bash
    gcloud auth application-default login --project YOUR_PROJECT_ID
    ```

2. **Verify your credentials file**

    On Linux and macOS, confirm `~/.config/gcloud/application_default_credentials.json` exists.

3. **Enable ADC on your client**

    - **Antigravity CLI (`agy`)**: Export `AGY_ADC_AUTH=true` before running `agy` (run `unset AGY_ADC_AUTH` to exit ADC mode):

        ```bash
        export AGY_ADC_AUTH=true
        export GOOGLE_CLOUD_LOCATION="global" # or "us" / "eu"
        agy
        ```

    - **Antigravity App**: Launch with `AGY_ADC_AUTH=true` or set `"enableAdc": true` in `~/.gemini/config/config.json`:

        ```json
        {
          "userSettings": {
            "enableAdc": true
          }
        }
        ```

#### API Keys

##### Authenticate with an API key (Python SDK and CLI)

For CI/CD pipelines, scripts, and SDK applications without browser sign-in:

- **Agent Platform API key (Python SDK)**: Create a key using Get a Google Cloud API key (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/api-keys?usertype=expressmode) (Workspace accounts: choose **I’m an existing Google Cloud user with a billing account**) and pass `vertex=True` with `api_key`:

    ```python
    from google.antigravity import Agent, LocalAgentConfig

    config = LocalAgentConfig(
        vertex=True,
        api_key="YOUR_AGENT_PLATFORM_API_KEY",
    )
    ```

- **Gemini API key (Antigravity CLI & Python SDK)**: Set `"modelProvider": "gemini"` in `~/.gemini/antigravity-cli/settings.json` and export `GEMINI_API_KEY` (plus optional `GOOGLE_GEMINI_BASE_URL` for a custom endpoint):

    ```bash
    export GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
    agy
    ```

See Pay As You Go and API keys and Authenticate for full details.

## Options / Props

How ADC sign-in resolves the project and location:

| Setting | Resolution order |
| --- | --- |
| **Project ID** | 1) `quota_project_id` in the ADC JSON file → 2) `GOOGLE_CLOUD_QUOTA_PROJECT` (CLI) → 3) GCE/Cloud Run metadata server (service accounts). |
| **Location** | `GOOGLE_CLOUD_LOCATION` (CLI) or `"location"` in `application_default_credentials.json` (Antigravity App, for example `"location": "us"`), defaulting to `global`. |

## Notes

- Gemini Enterprise here is the Google Cloud product (see gcp-agent-search for Gemini Enterprise / Agentspace); it is not Claude Code Enterprise or OpenAI Codex enterprise administration.
- Source: https://antigravity.google/docs/business/authentication (retrieved 2026-12-23). Images and on-page navigation links are not reproduced.

## Related

- [Enterprise supported models](./enterprise-models.md)
- [Enterprise administrator setup and troubleshooting](./enterprise-admin-and-troubleshooting.md)
- [Enterprise network and regions](./enterprise-network.md)
- [Authenticate the CLI](./authenticate-cli.md)
