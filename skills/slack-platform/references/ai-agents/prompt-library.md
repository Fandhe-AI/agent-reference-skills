---
source: https://docs.slack.dev/ai/prompt-library
---

# Agent prompt library

Ready-made coding-agent prompts that build a sandbox Slack agent with Bolt, with outside systems mocked.

## Signature / Usage

The behaviour-independent parts shared by every prompt (excerpt):

```
Before you start, ask me whether to use Python or JavaScript, and which AI framework to use: Claude Agent SDK, OpenAI Agents SDK, or Pydantic AI with Python. After that, only stop to ask me something if you're blocked.

## Details to get right
- Ignore messages from bots and messages with a subtype.
- Read the model provider's API key from an environment variable, and ask me for it if it isn't set. Never put it in the code.

## Done when
The template's linter and tests pass, with tests for the new behavior. `slack run` shows the agent is running, and you've told me exactly what to try in Slack to see each part working.
```

Project creation and run steps (from the Product Specialist prompt):

```
4. Create the project from the Support Agent template: `slack create product-specialist --template slack-samples/bolt-python-support-agent` for Python or `slack create product-specialist --template slack-samples/bolt-js-support-agent` for JavaScript, adding `--subdir` with the chosen framework's folder (claude-agent-sdk, openai-agents-sdk, or pydantic-ai).
5. Run it in the background with `slack run --org-workspace-grant=all --team <sandbox team ID>`.
```

## Options / Props

| Use case | Area | Template | Core behaviour |
| --- | --- | --- | --- |
| Product specialist | Support | support | Answers from a knowledge base, cites the article, vote buttons |
| IT help | Support | support | DM or App Home modal; fixes or opens a ticket |
| Onboarding | Productivity | starter | First-week checklist and daily DMs |
| Streamline requests | Productivity | starter | Plain-language requests routed with Approve / Decline |
| Track and check information | Productivity | starter | Own-records-only status answers, suggested prompts |
| Account summarization | Sales | starter | Block Kit account brief |
| Outreach and pipeline | Sales | starter | Draft messages, edit and follow-up modals, reminders |
| Cross-sell and upsell | Sales | starter | DMs the account owner; never posts in customer channels |
| Incident response | Engineering | starter | Creates channel, canvas timeline, List of action items |

Templates are `slack-samples/bolt-{python,js}-support-agent` and `slack-samples/bolt-{python,js}-starter-agent`.

## Notes

- Requirements: Python 3.12+ or Node.js 20+, a model provider API key and a [developer sandbox](https://docs.slack.dev/tools/developer-sandboxes).
- The prompts restrict installation to a sandbox, never a company workspace, and pass `--team <sandbox team ID>` to sandbox-targeting CLI commands.
- The full prompts are on the source page; adapt the Behavior section to your case.
- Corrected from the official docs: the page allows Node.js 18, which is end-of-life and below the Node.js 20 minimum of Bolt for JavaScript 5 ([release note](https://docs.slack.dev/changelog/2026/07/15/bolt-js-release)).

## Related

- [AI on Slack overview](./agent-overview.md)
- [Slack CLI](https://docs.slack.dev/tools/slack-cli)
