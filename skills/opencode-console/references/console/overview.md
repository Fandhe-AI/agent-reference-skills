---
source: https://opencode.ai/docs/console/
---

# Intro

The OpenCode Console is an optional service that provides additional benefits to using OpenCode, on your own or as a team.

## Signature / Usage

You can use the Console on your own. Unless you sign up through an invitation, you start in a [personal workspace](../workspace/workspaces.md#your-first-workspace).

1. Sign in to the [Console](https://opencode.ai/console).
2. In the sidebar, open **Go subscription** to [subscribe](./go-overview.md), **Billing** to [add credits](../workspace/billing.md#add-credits), or **API › BYOK** to [connect a provider](./providers.md).
3. Run `/connect` in OpenCode and choose the workspace.
4. Optionally, [invite](../workspace/members.md) your team.

```text
/connect
```

What the Console provides:

- [Workspaces](../workspace/workspaces.md) for sharing access with your [team](../workspace/members.md)
- [Inference](./models-overview.md) for both proprietary and open source models
- [Providers](./providers.md) for connecting your own provider accounts through the Console gateway
- Usage tracking and [budget](../workspace/budgets.md) controls
- Deploy team-wide policies to control OpenCode behavior
- [Web search](./websearch.md)
- [Harnesses](../harnesses/overview.md) for using Console models from Claude Code, Codex, and other agents
- [OpenCode Go, Go Plus, and Go Teams](./go-overview.md), $10, $40, and $20/member monthly subscriptions for open source model access

### Policies

Owners and admins manage provider and tool access in **Rules**. Connected clients receive the rules that apply to them as [policy statements](https://opencode.ai/docs/policies/#console) within about a minute. These override user and project settings. Managed preferences and the system configuration file still outrank the workspace. See [precedence](https://opencode.ai/docs/policies/#precedence).

## Notes

- Source: https://opencode.ai/docs/console/ (anomalyco/opencode tag v2.6.7, commit e78283a, retrieved 2026-12-23)
- Harness clients named here (Claude Code, Codex) are covered by the anthropic-claude-code and openai-codex skills; this skill only covers connecting them to Console.
- OpenCode policies and permissions are distinct from Claude Code settings (anthropic-claude-code / anthropic-claude-code-admin).
- OpenCode Go is a Console subscription name, not the Go programming language (see go-echo for the Go web framework).

## Related

- [Models](./models-overview.md)
- [Providers](./providers.md)
- [OpenCode Go](./go-overview.md)
- [Workspaces](../workspace/workspaces.md)
