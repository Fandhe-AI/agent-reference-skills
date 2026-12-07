---
source: https://antigravity.google/docs/enterprise#supported-models-in-gemini-enterprise
---

# Supported Models in Gemini Enterprise

First-party Gemini models and administrator-enabled third-party partner models available under Gemini Enterprise, with CLI / API identifiers.

## Signature / Usage

Start a session with `--model` or switch mid-session with the `/model` slash command:

```bash
agy --model claude-opus-5-5-medium
agy --model claude-sonnet-5-5-medium
```

You can also specify a base model ID and use the `--effort` flag (or `/effort` mid-session, requires `agy` `v1.2.11` or later) to set the reasoning level (`low`, `medium`, `high`, `xhigh`, or `max`, depending on the model):

```bash
agy --model claude-opus-5-5 --effort high
agy --model claude-sonnet-5-5 --effort high
```

## Options / Props

| Model | CLI / API Identifier | Enterprise |
| --- | --- | --- |
| Gemini 4 Neon | `gemini-4-neon` | ✅ |
| Gemini 4 Carbon | `gemini-4-carbon` | ✅ |
| Gemini 4 Hydrogen | `gemini-4-hydrogen` | ✅ |
| Orchestrator | `gemini-pro-orchestrator` | ✅† |
| Gemini 4 Argon | `gemini-4-argon` | ✅ |
| Gemini 3.8 Flash | `gemini-3.8-flash` | ✅ |
| Gemini 3.7 Flash | `gemini-3.7-flash` | ✅ |
| Gemini 3.6 Flash | `gemini-3.6-flash` | ✅ |
| Gemini 3.1 Pro | `gemini-3.1-pro-preview` | ✅ |
| Claude Sonnet 5.5 (thinking) | `claude-sonnet-5-5-<level>`\* | ✅\*\* |
| Claude Opus 5.5 (thinking) | `claude-opus-5-5-<level>`\* | ✅\*\* |

\* Available at four thinking levels (<level>): low, medium (default), high, and max (for example, claude-opus-5-5-high or claude-sonnet-5-5-max).

\*\* Third-party partner models require administrator opt-in in the Google Cloud Console and are billed by token consumption. First-party Gemini models are enabled by default and draw from pooled edition seat credits ($10/month Standard, $15/month Plus).

† In Gemini Enterprise, Orchestrator only runs Gemini 4 Carbon (High) as the planner paired with Gemini 4 Hydrogen (High) as the executor (requires both models to be available); custom planner and executor selection (such as Gemini 4 Neon or Claude models) is available on Google AI Pro and Google AI Ultra only.

## Notes

### Selecting models and thinking levels

Once enabled for your project, models appear in your client shortly after your administrator enables them:

- **Antigravity App and IDE extensions**: Open the **Model picker** in the chat composer and select your preferred model (third-party models appear under **Other Models**). **Anthropic Claude Opus 5.5** and **Anthropic Claude Sonnet 5.5** are available at four thinking levels (`Low`, `Medium` (default), `High`, and `Max`), and each level appears as a separate entry in the model picker (for example, **Claude Opus 5.5 (High)**).
- **Antigravity CLI (`agy`)**: Start a session with `--model` or switch mid-session with `/model`.
- **Orchestrator** (`gemini-pro-orchestrator`, Carbon + Hydrogen only): When both **Gemini 4 Carbon** and **Gemini 4 Hydrogen** are available to your account (including with Application Default Credentials), **Orchestrator** appears as a single option in the model picker (or run `agy --model gemini-pro-orchestrator` in the CLI). Custom planner and executor selection, **Orchestrator Settings**, and `--effort` aren't available in Gemini Enterprise.

### Architectural transparency: Hybrid execution

When you select **Anthropic Claude Opus 5.5** or **Anthropic Claude Sonnet 5.5** in Antigravity, your selected third-party model executes all primary reasoning, planning, tool orchestration, and code generation turns. Antigravity uses a hybrid execution architecture: lightweight first-party Gemini models continue to run in the background to handle high-frequency client-side coordination, such as context management and summaries. These background models consume first-party tokens, which can incur charges.

### Other notes

- Footnote † here marks Orchestrator only; on the Choose a Model page † means paid Google AI Pro or eligible-device trial. Each footnote is kept with its own table.
- Claude models are Anthropic partner models served through Google Cloud; this is not the Claude Code product (anthropic-claude-code* skills).
- Source: https://antigravity.google/docs/enterprise (retrieved 2026-12-07)

## Related

- [Choose a model](./models.md)
- [Orchestrator](./orchestrator.md)
- [Enterprise sign-in](./enterprise-sign-in.md)
