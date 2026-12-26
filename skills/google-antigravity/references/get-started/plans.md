---
source: https://antigravity.google/docs/plans
---

# Plans

Baseline quota, overages (AI credits), and bring-your-own-key options for personal Google Accounts.

## Signature / Usage

Antigravity is available to individual accounts under terms derived from Google's Terms of Service, and to organizations through Gemini Team plans (up to 200 seats) and Workspace pay-as-you-go under the Antigravity Terms of Service, or through a Google Cloud project or Gemini Enterprise under the Google Cloud Terms of Service. The plans on this page apply to personal Google Accounts. Google Workspace subscriptions don’t include Antigravity usage or higher individual rate limits; Workspace organizations can subscribe to **Gemini Team plans** (Team Standard or Team Premium), enable pay-as-you-go with prepaid credits in the Gemini Admin Console, or deploy Gemini Enterprise (see the Workspace accounts page). Rate limits and model availability differ based on your Google AI plan.

CLI bring-your-own-key form (separate inline settings from the source page):

```text
modelProvider: "gemini"
```

### Baseline quota

All plans receive: use of Gemini models, including Gemini Helium and Gemini Hydrogen, as the core agent model; unlimited Tab completions; access to core product surfaces, including the desktop App, CLI, IDE extensions, Antigravity Web, and Antigravity Mobile (**Remote Control** and **Remote Agents (Cloud)** work on every personal plan).

**Google AI Ultra** subscribers receive: the highest, most generous quota, refreshed every five hours; the highest weekly rate limits; full access to frontier Gemini models and third-party partner models.

**Paid Google AI Pro** subscribers (and trials bundled with eligible premium devices) receive: a high, generous quota, refreshed every five hours until the weekly limit is reached; a higher weekly rate limit; access to frontier Gemini models (including Gemini Neon, Gemini Carbon, Gemini Helium, and Gemini Hydrogen) within your shared Gemini quota, plus paid-tier third-party models.

**Google AI Pro trial** subscribers (standard free and promotional trials) receive different entitlements from paid Google AI Pro plans: a lower quota entitlement and a more limited set of models (including Gemini Helium and Gemini Hydrogen) than paid Google AI Pro subscriptions, subject to available capacity; trial and promotional benefits and usage limits may differ from paid subscriptions under the Google One Terms of Service; to get paid Google AI Pro quotas and full model availability right away, submit a request to cancel your trial and switch to a paid plan.

**Free and Google AI Plus** users (not on Google AI Pro or Ultra plans) receive: a meaningful quota, refreshed weekly; a weekly rate limit; access to Gemini Helium and Gemini Hydrogen.

The baseline rate limits are primarily determined by available capacity and exist to prevent abuse. Under the hood, the rate limits correlate with the amount of work done by the agent, which can differ from prompt to prompt. As a result, you receive more prompts when your tasks are straightforward and the agent can complete the work quickly, while more complex tasks consume more quota. Usage limits for this service are subject to modification.

### Overages

Users on Google AI Pro or Ultra plans can use purchased AI credits (or any one-time promotional credits) for additional overage usage above the baseline quota. AI credits are consumed at standard Gemini Enterprise consumption pricing.

Once you exhaust the baseline quota for a particular model, credit usage is controlled by the **Enable AI credit overages** switch under **Settings** > **Usage** _(labeled **Models & Usage** or **Models** in earlier releases)_ in the Antigravity App (or the **Use AI Credits** setting in `/config` in the Antigravity CLI):

- **On**: Antigravity uses your AI credits once you’re out of model quota. It always uses your model quota first, and switches back to it once it refreshes.
- **Off**: Antigravity doesn’t use AI credits. Wait until the baseline quota refreshes before using this model further.

### Check your usage and quota

- **App (Desktop)**: **Settings** > **Usage** _(labeled **Models & Usage** or **Models** in earlier releases)_, or **Model selector** > **View Usage** (also on Antigravity Web), or the opt-in **Context and quota indicator** (**Settings** > **Appearance** > **Advanced Settings** > **Chat Layout**; the composer context and quota ring isn't available in cloud sessions).
- **VS Code, Visual Studio, and Eclipse extensions**: **Model selector** > **View Usage** in the chat panel, or **Antigravity Settings** > **Usage**, or the opt-in **Context and quota indicator**.
- **CLI**: `/usage` (alias `/quota`) in an interactive session, or `agy usage` (`--json`) from your shell.
- **ACP editors (JetBrains IDEs, Android Studio, Zed, Xcode)**: `/usage` in the chat panel.
- **Antigravity Mobile**: **Settings** > **Usage** (eligible personal accounts).
- **Gemini Enterprise and Google Cloud accounts**: per-model quota bars are hidden by default, and the composer indicator shows context window usage only (**Context window indicator**); administrators monitor Gemini Enterprise usage in the Gemini Admin Console (**Usage & spend**) or Google Cloud Billing, and Google Cloud project pay-as-you-go usage in Cloud Billing.
- **Gemini Team plans and Google Workspace pay-as-you-go**: team members check their per-user 5-hour and weekly Gemini quota in **Settings** > **Usage**, **Model selector** > **View Usage**, or CLI `/usage`; Workspace pay-as-you-go displays pay-as-you-go status cards instead of personal quota bars. Administrators track organization usage and prepaid credits under **Usage & spend** in the Gemini Admin Console.
- **Personal Gemini API key**: quota meters and `agy usage` don't apply to conversations that use a personal Gemini API key.

### Bring your own Gemini API key

If you have a personal Google Account, you can use your own Gemini API key from Google AI Studio to bill local conversation model usage directly at Gemini Developer API pricing instead of using your Antigravity plan quota:

- **Antigravity App (desktop, `v2.38.0+`)**: Add your key in **Settings** > **Models** > **API Keys** and relaunch the app. Applies to local conversations and commit message generation only (Gemini models); cloud conversations and other features continue using your Antigravity plan.
- **Antigravity CLI**: Configure `modelProvider: "gemini"` and `GEMINI_API_KEY`.

Personal Gemini API keys aren't supported for Google Workspace, Gemini Enterprise, or managed enterprise accounts.

### Other

Individual Google AI plans do not support the following options:

- Bring-your-own-key (BYOK) for enterprise or Google Workspace accounts, third-party model providers, or cloud conversations
- Bring-your-own-endpoint in the Antigravity App (custom Gemini-compatible endpoints are supported in Antigravity CLI only)
- Organizational tiers through a custom contract

## Notes

- "AI credits" here are Google One AI credits for Antigravity; they are unrelated to API credits of Claude Code, OpenAI Codex or OpenCode.
- Source: https://antigravity.google/docs/plans (retrieved 2026-12-26)

## Related

- [Choose a model](./models.md)
- [Bring your own Gemini API key](./bring-your-own-gemini-api-key.md)
- [Workspace accounts](./workspace-accounts.md)
- [Pay as you go](./pay-as-you-go.md)
