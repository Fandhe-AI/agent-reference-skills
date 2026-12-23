---
source: https://antigravity.google/docs/business/models
---

# Supported Models in Gemini Enterprise

First-party Gemini models and administrator-enabled third-party partner models available on business and enterprise plans, with CLI / API identifiers and hybrid execution.

## Signature / Usage

Configure which first-party Gemini and third-party partner models are available to developers in your organization, and understand how Antigravity coordinates reasoning and background tasks across models.

### Supported models across business and enterprise plans

All business plans

**Gemini Team plans**, **Workspace pay-as-you-go**, and **Gemini Enterprise**:

- **First-party Gemini**: **Gemini Neon**, **Gemini Carbon**, **Gemini Helium**, **Gemini Hydrogen**, and **Orchestrator** _(dynamically pairs enabled planner and executor models)_.
- **Third-party models**: **Claude Sonnet 5.5 (thinking)** and **Claude Opus 5.5 (thinking)** _(via pay-as-you-go prepaid credits in Gemini Admin Console, or Google Cloud console opt-in on Enterprise; see FAQ)_.

Gemini Enterprise only

Additional models exclusive to **Gemini Enterprise plans** _(not available on Gemini Team plans or Workspace pay-as-you-go)_:

- **Gemini Argon**
- **Gemini 3.8 Flash**

### Selecting models and thinking levels

Once enabled by your administrator, models appear automatically in your client:

#### Antigravity App and IDE

Open the **Model picker** in the chat composer and select your preferred model (third-party models appear under **Other Models**).

**Anthropic Claude Opus 5.5** and **Anthropic Claude Sonnet 5.5** offer four thinking levels—`Low`, `Medium` (default), `High`, and `Max`—shown as separate entries in the picker (for example, **Claude Opus 5.5 (High)**). Higher levels allow deeper reasoning on complex tasks and consume more tokens.

#### Antigravity CLI

Start a session with `--model` or switch mid-session using `/model`:

```bash
agy --model claude-opus-5-5-medium
agy --model claude-sonnet-5-5-medium
```

Or specify a base model ID with `--effort` (or `/effort` mid-session, `agy v1.2.11+`) to set the reasoning level (`low`, `medium`, `high`, or `max` for Claude 5.5; `xhigh` is supported on Gemini Neon, Gemini Helium, and Gemini Hydrogen):

```bash
agy --model claude-opus-5-5 --effort high
agy --model claude-sonnet-5-5 --effort high
```

#### Orchestrator

**Orchestrator** (`gemini-pro-orchestrator`) appears automatically in the **Antigravity App** and **Antigravity CLI** (`agy --model gemini-pro-orchestrator`) whenever your account has eligible planner and executor models enabled. It is supported across **Gemini Enterprise**, **Google Cloud project pay-as-you-go**, **Application Default Credentials (ADC)**, **Gemini Team plans**, and **Google Workspace pay-as-you-go**.

Each role resolves dynamically from your administrator-enabled catalog, defaulting to the first enabled model at `High` thinking effort (or the highest enabled effort level if `High` isn’t available):

- **Planner (Orchestrator Model)**: **Gemini Neon** _(default)_, **Gemini Carbon**, **Gemini Argon** _(Gemini Enterprise via Google Cloud console or Gemini Platform API only)_, or **Claude Opus 5.5**
- **Executor Model**: **Gemini Helium** _(default)_, **Gemini Hydrogen** _(fallback when Gemini Helium isn’t available)_, **Gemini Neon**, or **Claude Sonnet 5.5**

In local App and CLI sessions on supported builds, customize planner and executor models and effort levels under **Settings** > **Models** _(labeled **Models & Usage** in `v2.42`)_ > **Orchestrator Settings** (or the composer **Orchestrator** submenu) in the App, or under the **Orchestrator** row in `/model` in the CLI. Standalone `--effort` and `/effort` don’t apply to Orchestrator because effort is set per role.

- **Custom selection versions**: Requires **Antigravity App `v2.40.0+`** or **CLI `v1.5.28+`** across all business and enterprise plans listed above. Earlier builds on Gemini Enterprise, Google Cloud project pay-as-you-go, and ADC fall back to pairing **Gemini Carbon (`High`)** with **Gemini Hydrogen (`High`)**.
- **Gemini Helium on Enterprise and Google Cloud pay-as-you-go**: Requires **Antigravity App `v2.41.1+`** or **CLI `v1.5.32+`** plus administrator enablement, and is currently available in `global` and `us` locations. Organizations pinned to other regions fall back to **Gemini Hydrogen** as the default executor.
- **Hosted Remote Agents**: Custom Orchestrator selection isn’t available on hosted Remote Agents (`antigravity.google.com/remote`) for business and enterprise accounts.

### Architectural transparency: Hybrid execution

When you select **Anthropic Claude Opus 5.5** or **Anthropic Claude Sonnet 5.5**, your chosen third-party model executes all primary reasoning, planning, tool orchestration, and code generation turns.

Lightweight first-party Gemini models continue to run in the background for high-frequency client-side coordination—such as context management and summaries. These background models consume first-party tokens, which can incur charges.

## Options / Props

### Gemini Enterprise model list

The table below lists all **Gemini Enterprise** models and their CLI / API identifiers:

| Model | CLI / API Identifier | Enterprise |
| --- | --- | --- |
| Gemini Neon | `gemini-4-neon` | ✅ |
| Gemini Carbon | `gemini-4-carbon` | ✅ |
| Gemini Helium | `gemini-helium` | ✅ |
| Gemini Hydrogen | `gemini-4-hydrogen` | ✅ |
| Orchestrator | `gemini-pro-orchestrator` | ✅† |
| Gemini Argon | `gemini-4-argon` | ✅ |
| Gemini 3.8 Flash | `gemini-3.8-flash` | ✅ |
| Gemini 3.7 Flash | `gemini-3.7-flash` | ✅ |
| Gemini 3.6 Flash | `gemini-3.6-flash` | ✅ |
| Gemini 3.1 Pro | `gemini-3.1-pro-preview` | ✅ |
| Claude Sonnet 5.5 (thinking) (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/sonnet-5-5) | `claude-sonnet-5-5-<level>`\* | ✅\*\* |
| Claude Opus 5.5 (thinking) (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/partner-models/claude/opus-5-5) | `claude-opus-5-5-<level>`\* | ✅\*\* |

\* Available at four thinking levels (<level>): low, medium (default), high, and max (for example, claude-opus-5-5-high or claude-sonnet-5-5-max).

\*\* Off by default; requires administrator opt-in (https://docs.cloud.google.com/gemini/enterprise/docs/ai-developer-tools-settings#enable-third-party-models) and pay-as-you-go billing. Available on Gemini Enterprise managed in the **Google Cloud console** (with **Pay-as-you-go usage above quota** enabled first on Standard and Plus), Google Cloud project Pay As You Go via Model Garden, and on **Gemini Team plans** and **Google Workspace pay-as-you-go** via prepaid credits in the Gemini Admin Console. First-party Gemini models are enabled by default; Gemini Team plans, Workspace pay-as-you-go, and Gemini Admin Console deployments include Gemini Neon, Gemini Carbon, Gemini Helium, and Gemini Hydrogen (plus Orchestrator), while Gemini Argon and Gemini 3.8 Flash are available in the Google Cloud console and Gemini Platform API only.

† In Gemini Enterprise, Google Cloud project pay-as-you-go, ADC, Gemini Team plans, and Google Workspace pay-as-you-go, Orchestrator resolves planner and executor models dynamically from your administrator-enabled catalog (defaulting to Gemini Neon (High) and Gemini Helium (High), or Gemini Hydrogen (High) where Gemini Helium isn't available) and supports custom selection in local App and CLI sessions on App v2.40.0+ and CLI v1.5.28+. Earlier builds on Gemini Enterprise, Google Cloud project pay-as-you-go, and ADC fall back to Gemini Carbon (High) and Gemini Hydrogen (High).

## Notes

- Claude models are Anthropic partner models served through Google Cloud; this is not the Claude Code product (anthropic-claude-code* skills).
- Source: https://antigravity.google/docs/business/models (retrieved 2026-12-23). Images and on-page navigation links are not reproduced.

## Related

- [Choose a model](./models.md)
- [Orchestrator](./orchestrator.md)
- [Enterprise sign-in](./enterprise-sign-in.md)
