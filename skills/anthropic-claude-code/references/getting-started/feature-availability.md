<!-- source: https://code.claude.com/docs/en/feature-availability.md / last verified: 2026-11-14 -->

# Feature availability

Compares which Claude Code features are available across Anthropic subscription plans, Anthropic Console, Amazon Bedrock, Claude Platform on AWS, Google Cloud (Anthropic managed and Google managed), and Microsoft Foundry.

## Signature / Usage

Environment variable that changes provider-dependent behavior (see Notes):

```bash
export ANTHROPIC_BASE_URL=<gateway-or-provider-host>
```

## Options / Props

| Requires a Claude subscription (not available via Console API key or 3rd-party provider) |
|---|
| Claude Code on the web, mobile, Slack, Desktop, Routines (`/schedule`), Ultrareview, Code Review (Team/Enterprise), Remote Control, Chrome extension, Computer use (Pro/Max), Artifacts, Voice dictation |

| CLI capability | Claude subscription | Console | Bedrock | Claude Platform on AWS | Google Cloud (Anthropic managed) | Google Cloud (Google managed) | Microsoft Foundry |
|---|---|---|---|---|---|---|---|
| Web search | v | v | x | v | v | see note (fn1) | v |
| Fast mode | v (Owner-enabled on Team and Enterprise) | v (Opus 5 needs provisioning) | x | x | v (with conditions) | v (with conditions) | x |
| Auto mode | v | v | v (fn2) | v | v | v (fn2) | v (fn2) |
| Advisor (deprecated, turns off starting in January 2027) | v | v | x | v (v2.1.300+) | v (v2.1.300+) | x | x |
| Code Mode (experimental, requirements apply) | v | v | v | v | v | v | v |
| Cross-session messaging | v (fn5) | v, same machine (fn5) | v, same machine (fn5) | v, same machine (fn5) | v, same machine (fn5) | v, same machine (fn5) | v, same machine (fn5) |
| Channels | v | v | x | x | x | x | x |
| GitHub Actions | v | v | v | x | x | v | v |
| GitLab CI/CD | v | v | v | v | v | v | v |

| Plan feature | Pro | Max | Team | Enterprise |
|---|---|---|---|---|
| Claude Code on the web | v | v | v | v (premium/Chat+Code seat) |
| Routines | v | v | v | v |
| Computer use | v | v | x | x |
| Code Review | x | x | v | v |
| Analytics dashboard | x | x | v | v |
| Server-managed settings | x | x | v | v |
| SSO | x | x | v | v |
| Zero Data Retention | x | x | x | v (separate enablement) |

## Notes

- Features that work on every provider: CLI, Agent SDK, VS Code/JetBrains extensions, subagents, hooks, commands, skills, CLAUDE.md memory, plugins, MCP servers, checkpoints, sandboxing, Workflows, OpenTelemetry metrics, managed settings file.
- fn1: on Google Cloud (Google managed), web search is available for Opus 4, Sonnet 4, Haiku 4.5, and later models.
- fn2: on Amazon Bedrock, Google Cloud (Google managed), and Microsoft Foundry, auto mode with Opus 4.6 or Sonnet 4.6 requires Claude Code v2.1.328 or later; with Haiku 5.5, v2.1.293 or later. See "Auto mode on Bedrock, Agent Platform, or Foundry" in the official docs for the supported models.
- fn5 (cross-session messaging): requires Claude Code v2.1.224 or later on macOS and Linux (including Linux inside WSL 2); on native Windows, v2.1.234 or later. With API key authentication, messaging is same-machine only. On Amazon Bedrock, Claude Platform on AWS, Google Cloud (Anthropic managed), Google Cloud (Google managed), and Microsoft Foundry, messaging is same-machine only and requires v2.1.248 or later. Claude can find your cloud sessions and your sessions on other machines only from a session connected to Remote Control (claude.ai sign-in and the other Remote Control requirements).
- Provider-specific differences among features that work everywhere: claude.ai connectors load only when your claude.ai subscription is the active authentication method; MCP tool search is off by default when `ANTHROPIC_BASE_URL` points to a non-first-party host; when the main conversation runs Fable, the built-in Explore subagent runs on Opus with a Claude subscription, an Anthropic Console account, or an LLM gateway reached through `ANTHROPIC_BASE_URL`, and on Fable on other providers (including Claude Platform on AWS); `/design-sync` and `/import` (with `claude import`) are unavailable on Bedrock, Agent Platform, Foundry, Claude Platform on AWS, and through a Claude apps gateway; `/voice` requires a claude.ai account.
- If authenticating through an LLM gateway, feature availability matches the underlying provider the gateway forwards to, except for the features Claude Code itself turns off (such as Remote Control whenever `ANTHROPIC_BASE_URL` points at a host other than `api.anthropic.com`). Some features, such as the Advisor, work only if the gateway forwards requests intact.
- Fast mode on Google Cloud (Google managed): Opus 5.6 and Fable 5.2 in the `global` region and the `us` and `eu` multi-regions, or standard speed if Agent Platform refuses fast mode (conditions in fast-mode.md).
- Source: https://code.claude.com/docs/en/feature-availability.md (retrieved 2026-12-23; the CLI capability table and the items that changed were re-checked, so `last verified` is unchanged)

## Related

- [Overview](./overview.md)
- [Advanced setup](./setup.md)
