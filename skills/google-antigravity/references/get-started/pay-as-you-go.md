---
source: https://antigravity.google/docs/gemini-api
---

# Gemini API: Pay As You Go and API Keys

Use Antigravity with your own Google Cloud project or an API key and pay per token. The former `/docs/pay-as-you-go` page now redirects here.

## Signature / Usage

Pay only for the tokens you consume—with **$0 seat fees** and no Gemini Enterprise license required—matching the **API key tab on Plans and pricing**. Choose the path that fits your billing setup:

Gemini Platform API (Google Cloud)

Connect a Google Cloud project or Cloud API key under the Google Cloud Terms of Service (https://cloud.google.com/terms).

- **Surfaces**: Antigravity App, CLI, IDE extensions, and Python SDK (ADC or Cloud API key).
- **Billing**: Billed to your Cloud Billing account via `aiplatform.googleapis.com`.
- **Best for**: Teams needing regional endpoints (`global`, `us`, `eu`), telemetry off, and Model Garden partner models (Claude).

Connect a Google Cloud project →

Gemini API (Google AI Studio)

Use a personal Gemini API key billed per token at Gemini API rates via Google AI Studio.

- **Surfaces**: Antigravity App (local conversations), CLI, and Python SDK.
- **Billing**: Pay-as-you-go token rates in Google AI Studio—no Google Cloud project required.
- **Best for**: Individual developers, fast prototyping, CI/CD pipelines, and headless CLI or SDK scripts.

Create and use an API key →

Using Google Workspace, Gemini Team plans, or Gemini Enterprise?

- **Zero-GCP team or Workspace billing**: Choose **Gemini Team plans** (Standard or Premium, up to 200 seats) or turn on **Google Workspace pay-as-you-go** with shared prepaid credits in the Gemini Admin Console in supported regions—no Google Cloud project required.
- **Centralized enterprise controls or pooled quotas**: Deploy **Gemini Enterprise plans** (Standard, Plus, or Pay-as-you-go).

### Option 1: Connect a Google Cloud project

With a Google Cloud project, Antigravity routes requests directly to the **Gemini Platform API** (`aiplatform.googleapis.com`) in your project. Telemetry is off, your prompts and code aren’t used to train models, and partner models (Anthropic Claude) appear automatically once enabled in Model Garden.

#### Set up your Google Cloud project

A project owner or administrator completes these steps once in the Google Cloud console (https://console.cloud.google.com):

1. **Select or create a project**: Choose an existing project or create a new one (https://console.cloud.google.com/projectselector2).
2. **Verify Cloud Billing**: Link the project to an active Cloud Billing account (https://console.cloud.google.com/billing) and optionally configure budget spend alerts (https://docs.cloud.google.com/billing/docs/how-to/budgets-spend-caps).
3. **Enable the API**: Enable the Gemini Platform API (`aiplatform.googleapis.com`) (https://console.cloud.google.com/apis/library/aiplatform.googleapis.com) on the project.
4. **Grant IAM access**: Grant each developer the **Agent Platform User** (`roles/aiplatform.user`) role on the project (or any custom role containing `aiplatform.endpoints.predict`).
5. **Enable partner models (optional)**: To use Anthropic Claude models, enable them in Model Garden (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models) for your project.

#### Sign in with your project

Requires Antigravity App `v2.31.0+`, Antigravity CLI `v1.4.11+`, or a current IDE extension.

#### Antigravity App

1. **Sign in to the Antigravity App**

    Click **Continue with Google** and authenticate in your browser.

    - Already signed in? Open **Settings > Account** and click **Manage** next to **Your plan**.
2. **Open Google Cloud project billing**

    On **Select plan**, click **Use a Google Cloud project ID** and select **Gemini platform API**.

3. **Select your project and multi-region**

    - **Provide Google Cloud Project**: Select or enter your **Project ID** (not the project display name).
    - **Choose Region**: Pick **Global**, **United States**, or **Europe** (single-zone GCP regions such as `us-central1` aren’t used here).
    - Click **Next**.

#### Antigravity CLI

1. **Start a fresh sign-in**

    Run `agy` (if you’re already signed in, run `/logout` first).

2. **Choose Pay As You Go**

    - Select **Continue with Google** and complete sign-in in your browser.
    - Select **Other billing options** → **Pay As You Go**. _(On earlier CLI versions, select **Use a Google Cloud project** → **Continue with Google Cloud** → **Pay As You Go**.)_
3. **Enter your project and region**

    Enter your **Google Cloud Project ID** and choose `global`, `us`, or `eu`.

#### Headless (ADC) & SDK

For automated servers, containers, or the Python SDK, authenticate with Application Default Credentials:

```bash
gcloud auth application-default login --project YOUR_PROJECT_ID
export AGY_ADC_AUTH=true
agy
```

In the **Antigravity Python SDK**, pass `vertex=True` with your project and location:

```python
from google.antigravity import Agent, LocalAgentConfig

config = LocalAgentConfig(
    vertex=True,
    project="your-google-cloud-project",
    location="global",  # or "us" / "eu" (or a regional endpoint)
)
```

To switch to a different project or region later, open **Settings > Account > Manage** in the Antigravity App (or run `/logout` and sign in again in the Antigravity CLI).

### Option 2: Create and use an API key

When you want key-based authentication without browser OAuth or local `gcloud` credentials, create an API key for your target surface:

#### Agent Platform API key (Python SDK)

Use a Google Cloud API key for the Gemini Platform API directly from the **Antigravity Python SDK**:

1. **Create an Agent Platform API key**: Follow Get a Google Cloud API key (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/start/api-keys?usertype=expressmode) in the Google Cloud documentation:
    - **Personal `@gmail.com` accounts**: You can create an **Express Mode** API key for rapid onboarding without setting up a project.
    - **Google Workspace or existing Google Cloud accounts**: Select **I’m an existing Google Cloud user with a billing account** on that page to create a standard Google Cloud API key bound to your project.
2. **Pass the key to `LocalAgentConfig` with `vertex=True`**:

    ```python
    from google.antigravity import Agent, LocalAgentConfig

    config = LocalAgentConfig(
        vertex=True,
        api_key="YOUR_AGENT_PLATFORM_API_KEY",
    )

    async with Agent(config) as agent:
        response = await agent.chat("Summarize the architecture of this repo.")
        print(await response.text())
    ```

> **Note**: Requests sent in Agent Platform Express Mode target projectless endpoints and don’t generate customer-accessible Data Access (`DATA_READ`) audit logs in Cloud Logging. For regional data residency, VPC Service Controls, or Cloud Audit Logs, use Standard Mode (`project` + `location` with ADC) instead.

Using a personal Google Account?

Personal Google Accounts can also run Gemini models with a personal Gemini API key from Google AI Studio, billed at Gemini API pricing—either in the desktop Antigravity App (`v2.38.0+`, for local conversations) or in Antigravity CLI.

#### Gemini API key (CLI & Python SDK)

The **Antigravity CLI (`agy`)** and **Python SDK** can also run directly against a **Gemini API key** (or a custom Gemini-compatible gateway):

1. **Create a Gemini API key**: Generate a key in Google AI Studio (https://aistudio.google.com/app/api-keys).
2. **Configure Antigravity CLI (`agy`)**:
    - Opt in to the direct Gemini API backend in `~/.gemini/antigravity-cli/settings.json` _(exporting `GEMINI_API_KEY` alone without `modelProvider` leaves default account sign-in active)_:

        ```json
        {
          "modelProvider": "gemini"
        }
        ```

    - Export `GEMINI_API_KEY` (the CLI reads `GEMINI_API_KEY`, not `GOOGLE_API_KEY`) and start `agy`:

        ```bash
        export GEMINI_API_KEY="YOUR_GEMINI_API_KEY"
        agy
        ```

    - _(Optional)_ To route requests through a custom Gemini-compatible endpoint or enterprise LLM proxy, also export `GOOGLE_GEMINI_BASE_URL="https://your-endpoint.example.com"`.
3. **Or use in the Python SDK**: Export `GEMINI_API_KEY` and initialize `LocalAgentConfig()` with default settings.

For full CLI troubleshooting (such as reverting to account sign-in), see Authenticate — Using a Gemini API key.

### Troubleshooting

- **Permission `aiplatform.endpoints.predict` denied**: Ask a project administrator to grant your account the **Agent Platform User** (`roles/aiplatform.user`) IAM role on the project, and confirm Cloud Billing and `aiplatform.googleapis.com` are enabled.
- **Selected model is not supported in the selected location**: Some preview models and image generation are available only in `global`. Sign out and sign back in with `global`, or choose another model. Refer to Regional endpoints.
- **Anthropic Claude models don’t appear**: Antigravity displays only partner models enabled for your project. Enable them in Model Garden (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/use-partner-models).

## Notes

- Google Cloud IAM roles, billing and Model Garden are Google Cloud concepts (see the gcp-agent-platform and gcp-foundation skills).
- Source: https://antigravity.google/docs/gemini-api (retrieved 2026-12-23). Images and on-page navigation links are not reproduced.

## Related

- [Workspace accounts](./workspace-accounts.md)
- [Enterprise sign-in](./enterprise-sign-in.md)
- [Enterprise network and regions](./enterprise-network.md)
