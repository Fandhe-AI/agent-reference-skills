---
source: https://antigravity.google/docs/pay-as-you-go
---

# Pay As You Go with a Google Cloud Project

Antigravity sends requests to Gemini Enterprise Agent Platform in your own Google Cloud project and you pay only for the tokens you use, with no Gemini Enterprise license.

## Signature / Usage

Pay As You Go is billed to the project's Cloud Billing account at Agent Platform generative AI pricing. You sign in with the Google Account that has access to the project, such as your Google Workspace account. It is not the same as the Gemini Enterprise Pay-as-you-go edition, which is a Gemini Enterprise license you select under **Subscription** when you sign in.

Sign out before switching to a different project in the CLI:

```text
/logout
```

### What to expect

- **Pricing**: You pay API pricing for every request instead of a flat subscription, and there are no included quotas.
- **Terms**: Usage is covered by the Google Cloud Terms of Service, and Antigravity doesn't collect telemetry.
- **Models**: Anthropic Claude models are available only if they're enabled for your project. Antigravity hides partner models that your project can't access.

### Set up your Google Cloud project

A project owner or administrator completes these steps once.

1. **Select or create a project**: Choose an existing Google Cloud project or create a new one.
2. **Turn on billing**: Make sure the project is linked to an active Cloud Billing account.
3. **Enable the API**: Enable the Gemini Enterprise API (`aiplatform.googleapis.com`) in the project.
4. **Grant access**: Grant each developer the **Agent Platform User** (`roles/aiplatform.user`) IAM role on the project, or another role that includes the `aiplatform.endpoints.predict` permission.
5. **Enable partner models (optional)**: To use Anthropic Claude models, enable them in Model Garden for your project.

### Sign in with your project

Use Antigravity App `v2.31.0` or later, or Antigravity CLI `v1.4.11` or later.

- **Antigravity App**: Launch the Antigravity App and select **Use Business Account** (if you've signed in before, select **Other sign-in options** first). Select **Continue with Google Cloud** and sign in with your account in the browser. In **Select Billing Model**, select **Pay As You Go**. In **Provide Google Cloud Project**, enter your project ID. In **Choose Region**, select **Global**, **United States**, or **Europe**.
- **Antigravity CLI**: Run `agy`. If you're already signed in, run `/logout` first. In **Select login method**, select **Use a Google Cloud project**. Select **Continue with Google Cloud** and sign in with your account in the browser. In **Select billing model**, select **Pay As You Go**. Enter your project ID, then choose a region: `global`, `us`, or `eu`.

To switch to a different project or region later, sign out and sign in again. For headless environments, you can authenticate with Application Default Credentials instead.

Personal Google Accounts can also run Gemini models with a personal Gemini API key from Google AI Studio, billed at Gemini API pricing, either in the desktop Antigravity App (`v2.38.0+`, for local conversations) or in Antigravity CLI.

### Troubleshooting

- **Permission `aiplatform.endpoints.predict` denied**: Your account doesn't have access to Agent Platform in the project. Ask a project administrator to grant you the **Agent Platform User** (`roles/aiplatform.user`) role, and check that billing and the Gemini Enterprise API are turned on.
- **Selected model is not supported in the selected location**: Some models aren't available in every region. Sign out and sign in again with a different region, or choose another model.
- **A Claude model is missing**: Antigravity only shows partner models that your project can access. Enable the model for your project in Model Garden.

## Notes

- Google Cloud IAM roles, billing and Model Garden are Google Cloud concepts (see the gcp-agent-platform and gcp-foundation skills).
- Source: https://antigravity.google/docs/pay-as-you-go (retrieved 2026-12-07)

## Related

- [Workspace accounts](./workspace-accounts.md)
- [Enterprise sign-in](./enterprise-sign-in.md)
- [Enterprise network and regions](./enterprise-network.md)
