---
source: https://docs.grok.com/build/agents-window/agent-sdk
---

# Agent SDK overview

Agent SDK lets you define, test, evaluate, and deploy agents as code. It uses the Grok Build SDK harness that powers Bugbot, Security Review, Approval Bot, and Rollouts.

## Signature / Usage

### Get started

Install `@grok/agent-sdk`, then scaffold and run a project. The package was `@cursor/bdk` before.

```bash
npm install --global @grok/agent-sdk
agent-sdk init ./my-bot
cd my-bot
agent-sdk dev
```

### Get started with your coding agent

Paste this prompt into your coding agent. It installs the CLI, asks what your agent is for, scaffolds and checks a first project, and tells you how to test and deploy it.

```text
Set up my first Agent SDK project.

Read https://docs.grok.com/build/agents-window/agent-sdk.md. Add .md to any page under
https://docs.grok.com/build/agents-window/agent-sdk/ to read it as Markdown.

1. Check that Node is 22.13 or newer, then run:
   npm install --global @grok/agent-sdk
2. Follow the agent-sdk-create-agent skill at
   "$(npm root -g)/@grok/agent-sdk/skills/create-agent/SKILL.md".
3. Do not deploy or push until I ask. End by telling me what the agent
   does, how to test it locally, and how to deploy it.
```

## Options / Props

### When to use Agent SDK

| | Grok Build Automations | Grok Bot | Agent SDK |
| - | - | - | - |
| **You define** | A prompt, model, and trigger in the dashboard | Instructions, skills, and connected tools in the app | A versioned Markdown and TypeScript project |
| **Where it runs** | Grok Build-managed | Grok Build-managed | Grok Build-managed hosting or your infrastructure |
| **Choose it when** | The job fits a schedule or event trigger | You want to configure and talk to an agent without writing code | You want code around model judgment that your team can version control, review, test and hillclimb |

## Notes

- An Agent's behavior is defined in a folder of Markdown and TypeScript that combines deterministic code with model judgment. Agent SDK has APIs to interact on Slack, pull requests, issue trackers, Grok Build, and the other places where you get work done.
- Your instructions, tools, and evals are files you review, test, and version like the rest of your code. You write the instructions and tools, and Grok Build runs the model loop that calls them.
- After you deploy an agent, open Deployed Agents (https://grok.com/dashboard/cloud-agents/deployed-agents) to manage it.
- This Agent SDK (`@grok/agent-sdk`, agents and bots as code, CLI `agent-sdk`) is distinct from the Grok Build SDK (`@cursor/sdk`, documented in the `sdk-api` category), from the Claude Agent SDK (anthropic-agent-sdk skill), and from the OpenAI Agents SDK (openai-agents skill).
- The source page ends with an empty `## Architecture` heading (no content in the retrieved Markdown), so nothing is recorded for it.
- Source: https://docs.grok.com/build/agents-window/agent-sdk (retrieved 2026-12-07)

## Related

- Quickstart (https://docs.grok.com/build/agents-window/agent-sdk/quickstart; added to this skill in a later split PR)
- Project layout (https://docs.grok.com/build/agents-window/agent-sdk/reference/project-layout; added to this skill in a later split PR)
- CLI reference (https://docs.grok.com/build/agents-window/agent-sdk/reference/cli; added to this skill in a later split PR)
- Access (https://docs.grok.com/build/agents-window/agent-sdk/reference/access; added to this skill in a later split PR)
- [Build with a coding agent](./building-with-agents.md)
- Review and triage templates, the owners-policy approver, and the Convert a Grok Build Automation guide are in the `templates/` and `guides/` pages of this category (official: https://docs.grok.com/build/agents-window/agent-sdk/guides/convert-automation).
