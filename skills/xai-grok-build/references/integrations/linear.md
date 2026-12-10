---
source: https://docs.grok.com/build/agents-window/integrations/linear
---

# Linear

Delegate Linear issues to Grok Build or mention `@Build` in comments to run Cloud Agents. The app appears as **Build** in Linear. You don't need to reinstall or reauthorize the app.

## Signature / Usage

Configure behavior with `[key=value]` syntax in issue descriptions or comments:

```text
@Build please fix [repo=anysphere/everysphere]
@Build implement feature [model=claude-sonnet-5-5] [branch=feature-branch]
```

Mention in a comment to assign a new agent or add instructions:

```text
@Build fix the authentication bug described above
```

## Options / Props

Dashboard configuration (Grok Dashboard > Cloud Agents):

| Setting                | Location         | Description                                            |
| :--------------------- | :--------------- | :----------------------------------------------------- |
| **Default Repository** | Grok Dashboard | Primary repository when no project repository configured  |
| **Default Model**      | Grok Dashboard | AI model for Cloud Agents                              |
| **Base Branch**        | Grok Dashboard | Branch to create PRs from (typically `main` or `develop`) |

Supported configuration keys:

| Key | Description |
| --- | --- |
| `repo` | Specify target repository (e.g., `owner/repository`) |
| `branch` | Specify base branch for PR creation |
| `model` | Specify AI model to use |

## Notes

- Install: a Grok Build admin clicks Connect next to Linear in Grok Build integrations, connects the workspace and team, and clicks Authorize; then complete Cloud Agent setup (repository provider and default repository, usage-based pricing, privacy settings). First use prompts account linking; a repository provider connection is required for PR creation.
- Delegate by opening the issue, clicking the assignee field, and selecting Build. Cloud Agents show real-time status in Linear and create PRs automatically; progress is tracked in Grok Dashboard. Mentioning in a comment sends follow-up guidance to a running agent.
- Configuration can also come from issue labels or project labels using a parent-child structure (parent label is the key, child label the value).
- Repository selection priority: issue description/comments, issue labels, project labels, default repository. Create repository labels under Settings > Labels > New group named exactly "repo" (case insensitive), with labels in `owner/repo` format.
- Triage rules can auto-delegate issues; Linear requires a human assignee for rules to fire.
- Cursor names appear verbatim; the relationship to Grok Build is not stated.
- Source: https://docs.grok.com/build/agents-window/integrations/linear (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)

## Related

- [Jira](./jira.md)
- [Slack](./slack.md)
