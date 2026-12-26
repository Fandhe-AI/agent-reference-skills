---
source: https://antigravity.google/docs/business
---

# Antigravity for business and enterprise

Deploy Google Antigravity across your team or organization on the **Antigravity App**, **Antigravity CLI (`agy`)**, **[IDE extensions](https://antigravity.google/docs/ide/extensions)**, and **[Python SDK](https://antigravity.google/docs/sdk/overview)** with centralized administrator controls and privacy protections.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/business (inline code spans of the page, verbatim; the page itself has no fenced code):

```text
agy
Gemini Platform API
Gemini API
agy -p
/plan
/boost
/teamwork
/swarm
/browser
```

## Options / Props

### Which option fits my team?

- **Small-to-midsize team (up to 200 seats, predictable monthly bill, no Google Cloud setup)**: Choose **[Gemini Team plans](https://antigravity.google/docs/teams)** (**Team Standard** or **Team Premium**; see [Plans and pricing](https://antigravity.google/pricing?tab=business)).
- **Existing Google Workspace org wanting $0 seat fees and zero Google Cloud setup**: Choose **[Google Workspace pay-as-you-go](https://antigravity.google/docs/workspace#set-up-pay-as-you-go)** with shared prepaid credits in the Gemini Admin Console.
- **Large org, resold/invoiced billing, pooled quotas, or HIPAA, DRZ, VPC-SC, and BYOID**: Choose **[Gemini Enterprise plans](https://antigravity.google/docs/enterprise)** (seat licenses or $0-seat pay-as-you-go; see [Plans and pricing](https://antigravity.google/pricing?tab=business)).
- **Developers, CI/CD pipelines, or direct per-token billing without organization seats**: Choose **[Pay as you go (Gemini API)](https://antigravity.google/docs/gemini-api)** ($0 seat fees via Google Cloud or Google AI Studio; see [API pricing](https://antigravity.google/pricing?tab=api)).

- [Gemini Team plans](https://antigravity.google/docs/teams): Per-seat quotas (Team Standard or Team Premium, up to 200 seats) in the Gemini Admin Console with zero Google Cloud setup.
- [Google Workspace accounts](https://antigravity.google/docs/workspace): Workspace pay-as-you-go prepaid credits ($0 seat fee, no seat caps, no Google Cloud project) and Workspace compatibility.

- [Gemini Enterprise plans](https://antigravity.google/docs/enterprise): Unlimited seats, pooled 7-day quotas or pay-as-you-go, and full Google Cloud security and compliance governance.
- [Pay as you go (Gemini API)](https://antigravity.google/docs/gemini-api): Per-token billing with $0 seat fees through the Gemini Platform API (Google Cloud) or a Gemini API key (Google AI Studio).

### Compare business access options

| Detail | [Gemini Team plans](https://antigravity.google/docs/teams) | [Google Workspace pay-as-you-go](https://antigravity.google/docs/workspace#set-up-pay-as-you-go) | [Gemini Enterprise plans](https://antigravity.google/docs/enterprise) | [Pay as you go (Gemini API)](https://antigravity.google/docs/gemini-api) |
| --- | --- | --- | --- | --- |
| **Seats and eligibility** | Up to **200 seats** _(eligible direct-online teams, with or without Workspace; excludes resold and net-terms billing)_ | **No seat fee, no seat caps** _(paid direct-online card-paying Workspace Business/Enterprise orgs)_ | **Unlimited seats** _(including resold and invoiced accounts)_ | **No seat fee** _(developers, CI/CD, CLI and SDK)_ |
| **Billing and usage** | Per-seat subscription (**Team Standard**, or **Team Premium** with 5x usage); per-user 5-hour and weekly quota ([see pricing](https://antigravity.google/pricing?tab=business)) | **$0 seat fee**; consumption-only via shared **prepaid credits** _(optional auto-reload)_ | Per-seat licenses _(pooled 7-day quota + optional overages)_ or **$0-seat pay-as-you-go** ([see pricing](https://antigravity.google/pricing?tab=business)) | **$0 seat fee**; per-token Cloud Billing or Google AI Studio ([see pricing](https://antigravity.google/pricing?tab=api)) |
| **Admin console** | [Gemini Admin Console](https://antigravity.google/docs/business/gemini-admin-console) _(no Google Cloud setup)_ | [Gemini Admin Console](https://antigravity.google/docs/business/gemini-admin-console) _(no Google Cloud setup)_ | [Gemini Admin Console](https://antigravity.google/docs/business/gemini-admin-console) _(no GCP setup)_ or **Google Cloud console** _(BYOID, DRZ, VPC-SC, Audit Logs, HIPAA)_ | Google Cloud console (`Gemini Platform API`) or Google AI Studio (`Gemini API`) |
| **Models** | Gemini Neon, Carbon, Helium, Hydrogen, and [Orchestrator](https://antigravity.google/docs/models#orchestrator); Claude Sonnet 5.5 and Opus 5.5 via prepaid credits ([FAQ](https://antigravity.google/docs/faq#how-can-i-access-third-party-models-with-a-work-account)) | Gemini Neon, Carbon, Helium, Hydrogen, and [Orchestrator](https://antigravity.google/docs/models#orchestrator); Claude Sonnet 5.5 and Opus 5.5 via **Allowed models** | Gemini Neon, Carbon, Helium, Hydrogen, [Orchestrator](https://antigravity.google/docs/models#orchestrator), plus **Gemini Argon** and **Gemini 3.8 Flash** _(Cloud console; not on Team or Workspace)_; Claude 5.5 via [opt-in](https://antigravity.google/docs/business/models) | **Google Cloud:** Gemini _(including Gemini Argon)_, Orchestrator, and Model Garden Claude <br>**AI Studio key:** Gemini models only |
| **Terms and data use** | [Antigravity Terms](https://antigravity.google/terms) _(company data not used for training by default)_ | [Antigravity Terms](https://antigravity.google/terms) _(company data not used for training by default)_ | [Google Cloud Terms](https://cloud.google.com/terms) _(not used for training)_ | **Google Cloud:** [Google Cloud Terms](https://cloud.google.com/terms) _(not used for training)_ <br>**AI Studio:** [Gemini API Additional Terms](https://ai.google.dev/gemini-api/terms) |

**No Google Cloud project required for most teams**

**[Gemini Team plans](https://antigravity.google/docs/teams)** and **[Google Workspace pay-as-you-go](https://antigravity.google/docs/workspace#set-up-pay-as-you-go)** run in the Gemini Admin Console under the [Antigravity Terms of Service](https://antigravity.google/terms) with no Google Cloud setup (see [Plans and pricing](https://antigravity.google/pricing?tab=business)). **Gemini Enterprise** and **Google Cloud projects** add Google Cloud billing, identity, data residency, and governance under the [Google Cloud Terms of Service](https://cloud.google.com/terms). Workspace prepaid credits don’t cover Google AI Studio.

### Supported surfaces and shared workflows

Business and enterprise accounts use the same core workflows documented across the main docs, with organization policies layered on top:

- **Supported clients**: Works in the **[Antigravity App](https://antigravity.google/docs/overview)**, **[Antigravity CLI (`agy`)](https://antigravity.google/docs/cli/using)** (interactive and [headless `agy -p`](https://antigravity.google/docs/cli/headless)), **[IDE extensions](https://antigravity.google/docs/ide/extensions)** (VS Code, Visual Studio, Eclipse, JetBrains IDEs, Android Studio, Zed, and Xcode), and **[Python SDK](https://antigravity.google/docs/sdk/overview)**.
- **Web and Mobile ([Remote Control](https://antigravity.google/docs/remote-control) and [Remote Agents](https://antigravity.google/docs/remote-agents#availability))**: Available on eligible **Gemini Team plans** and **Google Workspace pay-as-you-go** when enabled by an administrator _(off by default; see [remote feature requirements](https://antigravity.google/docs/business/gemini-admin-console#remote-features))_. **Antigravity Web** and **Antigravity Mobile** aren’t supported on **Gemini Enterprise** accounts.
- **Not supported on work accounts**: Standalone **Antigravity IDE** is for personal Google Accounts only.
- **Same core agent features**: Use [Projects](https://antigravity.google/docs/projects), Git worktrees, [Mentions](https://antigravity.google/docs/at-mentions), [Artifacts](https://antigravity.google/docs/artifacts), [Skills](https://antigravity.google/docs/skills), [Rules](https://antigravity.google/docs/rules), [Subagents](https://antigravity.google/docs/subagents), [Plugins](https://antigravity.google/docs/plugins), and multi-agent commands ([`/plan`](https://antigravity.google/docs/plan), [`/boost`](https://antigravity.google/docs/boost), [`/teamwork`](https://antigravity.google/docs/teamwork), [`/swarm`](https://antigravity.google/docs/swarm))—governed by administrator [MCP allowlists](https://antigravity.google/docs/mcp), [`/browser`](https://antigravity.google/docs/browser), [sandboxing](https://antigravity.google/docs/permissions), and [model policies](https://antigravity.google/docs/business/models).

### Administration, security, and reference

Manage **Gemini Team plans**, **Workspace pay-as-you-go**, and certain **Gemini Enterprise** plans not managed in the Google Cloud console in the **[Gemini Admin Console](https://antigravity.google/docs/business/gemini-admin-console)**. For **Google Cloud–managed** deployments, use the reference guides below:

- [Gemini Admin Console](https://antigravity.google/docs/business/gemini-admin-console): Configure permission presets, browser and MCP controls, Remote Control, Hosted remote agents, allowed models, and prepaid credits.
- [Authentication](https://antigravity.google/docs/business/authentication): Sign in developers with Google Cloud SSO, Workforce Identity Federation (BYOID), headless ADC, or API keys.

- [Google Cloud console](https://antigravity.google/docs/business/security): Configure sandbox, file, browser, MCP, and multi-agent controls, prompt audit logging, and VPC Service Controls.
- [Models and hybrid execution](https://antigravity.google/docs/business/models): Review included Gemini models, enable Anthropic Claude partner models, and configure reasoning effort.

- [Networking and endpoints](https://antigravity.google/docs/business/networking): Configure global, us, and eu regional endpoints, firewall/mTLS allowlists, and Private Service Connect.
- [Troubleshooting](https://antigravity.google/docs/business/troubleshooting): Fix missing licenses, service agent errors, regional PSC certificate mismatches, and collect support logs.

## Notes

- Images, videos and navigation link lists of the source page are not included.
- Source: https://antigravity.google/docs/business (`.md` twin, retrieved 2026-12-26)

## Related

- [README](./README.md)
