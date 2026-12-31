---
source:
  - https://docs.slack.dev/ai
  - https://docs.slack.dev/ai/build-with-ai
  - https://docs.slack.dev/ai/slackbot-skills
---

# AI on Slack overview

Entry point for choosing between Slack agents, Slackbot extensions, MCP, workflow AI and AI-assisted development.

## Signature / Usage

To point a coding assistant at the Slack docs, add this rule to its project instructions (such as `CLAUDE.md` or `.cursorrules`):

```
For Slack platform documentation, start with https://docs.slack.dev/llms.txt
```

Appending `.md` to a documentation URL returns raw markdown:

```
https://docs.slack.dev/quickstart → https://docs.slack.dev/quickstart.md
```

## Options / Props

| Goal | Option |
| --- | --- |
| Build an agent in Slack | [Developing an agent](./developing-agents.md) |
| Give Slackbot instructions for a task | Slackbot skills (below) |
| Give Slackbot tools from your MCP server | [Slackbot MCP Client](https://docs.slack.dev/ai/slackbot-mcp-client) |
| Let an AI app act on Slack over MCP | [Slack MCP server](https://docs.slack.dev/ai/slack-mcp-server) |
| Use AI inside Workflow Builder | [Workflow AI integration](./workflow-ai-integration.md) |
| Extend Agentforce with Slack actions | [Agentforce Slack actions](./agentforce-slack-actions.md) |

Slackbot skill lifecycle through the Web API (these run in Slackbot and are not coding-agent skills):

| Step or task | Method | Notes |
| --- | --- | --- |
| Create | `slackbot.skills.create` | From markdown (starts invite-only) or a canvas you own (sharing kept). Keep the returned skill ID |
| Update / read | `slackbot.skills.update`, `slackbot.skills.info` | Repeat the update from CI on each change |
| Publish to catalog | `admin.slackbot.skills.publish` | Enterprise org admin; shares the canvas org-wide if needed |
| Find skills (admin) | `admin.slackbot.skills.list` | |
| Add to own library | `slackbot.skills.library.add` | Or through Slackbot |
| Roll out to people | `admin.slackbot.skills.setAutoEnabled` | Everyone or chosen user groups; `permission_type` `no_one` stops auto-adding |
| List / remove from library | `slackbot.skills.list`, `slackbot.skills.library.remove` | |
| Remove from catalog | `admin.slackbot.skills.unpublish` | |
| Delete | `slackbot.skills.delete` | Also deletes the canvas |
| Create a skill set | `slackbot.skillSets.create`, `slackbot.skillSets.items.add` | Up to 25 skills per set; sets start private |
| Add a set to a library | `slackbot.skillSets.library.add` | Later additions to the set arrive too |
| Inspect or edit sets | `slackbot.skillSets.info`, `slackbot.skillSets.list`, `slackbot.skillSets.update`, `slackbot.skillSets.items.remove` | |
| Remove or delete a set | `slackbot.skillSets.library.remove`, `slackbot.skillSets.delete` | Deleting a set keeps its skills |

## Notes

- An agent works toward a goal inside set boundaries, calls tools (read, write, execute, other agents) and keeps memory (in-context, short-term, long-term, shared). Bots, non-AI workflows and reactive assistants are not agents.
- Design principles: show what the agent does and why; require explicit human confirmation for actions with real-world effect; plan for mistakes and hallucinations; stay in the user's flow of work; build guardrails and permissions as engineering requirements.
- A published skill is not enabled for others until it is in their library, and the canvas must already be shared with them.
- Skill set members only receive skills they can view, so share both the set and the skill canvases. Sharing a set in a channel also shares the viewable skills, including later additions, except in Slack Connect channels.
- `admin.slackbot.skills.*` methods need a user token from an org-level install; workspace-level installs cannot get the admin skills scopes.
- Distribution: keep the app [undistributed](https://docs.slack.dev/app-management/distribution) for company-specific or private-system use; submit to the Slack Marketplace when the problem is general, you can support external customers and meet the [Marketplace requirements](https://docs.slack.dev/slack-marketplace/slack-marketplace-app-guidelines-and-requirements).
- Bulk docs for retrieval pipelines: `llms-full.txt`, plus `llms-full-platform.txt`, `-js`, `-python`, `-java` and `-deno` variants. The full page index is `https://docs.slack.dev/llms-sitemap.md`.
- The `slack docs` command of the Slack CLI searches the API docs from a terminal.
- When prompting an AI tool, name the framework or SDK and the exact API method, share the manifest or scopes, and link the `.md` page.

## Related

- [Agent design](https://docs.slack.dev/concepts/agent-design)
- [Agent prompt library](./prompt-library.md)
- [AI-assisted development](https://docs.slack.dev/ai/build-with-ai)
