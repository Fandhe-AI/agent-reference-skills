---
source: https://docs.grok.com/build/agents-window/cloud-agent/best-practices
---

# Cloud Agent best practices

Recommendations for more reliable Cloud Agent runs.

## Signature / Usage

Repository files that configure a cloud agent:

```text
.cursor/rules/*.mdc
```

An `AGENTS.md` in a monorepo can list how to run and debug the most-used services, with a skill per key service that says how to test it and when to use the skill.

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/best-practices (retrieved 2026-12-07)
- Skills, rules, and AGENTS.md here are Grok Build concepts; they are not Claude Code Agent Skills / CLAUDE.md (skills `anthropic-claude-code-extend`, `anthropic-claude-code`), Codex skills / AGENTS.md (`openai-codex`), or OpenCode skills (`opencode-usage`).

### Set up the environment first

Use Cloud agent setup so Grok Build has its environment configured. Like a human developer, it does better work if its environment is set up correctly.

### Ensure the agent can access what it needs

- **Secrets**: make sure the agent has access to required secrets through the Secrets tab. For cloud roles, prefer OIDC tokens over long-lived access keys.
- **Egress controls**: if network access restrictions are enabled, ensure all URLs your local development requires are whitelisted.
- **Local testability**: your repo should run well locally without requiring external services that cannot be reached from a VM. If it is hard for a human developer to test locally, it will also be hard for an agent.

### Use skills and agents.md to configure your agent

If the cloud agent has trouble testing its changes, use skills and agents.md. Commit project skills to the repo, sync personal skills for your own Cloud Agents, or publish a skill so teammates can install it. Think of the agent as a smart, but low-context human developer. Skills contain in-depth details, such as how to debug a specific microservice or how to set up a third-party dependency when needed for testing.

### Use rules to enforce conventions

- **User rules**: set in Grok Build Settings; apply to your sessions across all repositories.
- **Team rules**: set in the Rules, Commands, Hooks dashboard (https://grok.com/dashboard/rules); apply to all team members across every repository.
- **Repo rules**: `.cursor/rules/*.mdc` files committed to the repository; apply to all agents using that repository.

### Give the agent the tools it needs; mold the tools to the agent

Use MCP and custom tools so the agent has access to the same systems a human developer would. Build tools the agent is good at using, then iterate as you watch how it uses them. For example, a small CLI that starts the codebase's services helps where raw dev commands, such as `package.json` scripts, fail: some models forget arguments, and agents get distracted by noisy build logs that human developers know to ignore.

## Related

- [setup.md](./setup.md)
- [security-network.md](./security-network.md)
- [identity-oidc.md](./identity-oidc.md)
