---
source: https://docs.grok.com/build/agents-window/integrations/jira
---

# Jira

Steer multiplayer Cloud Agents from Jira work items by assigning them to Grok Build or mentioning `@Cursor`. The app is still listed as **Cursor** in Jira, so that is the name you assign work items to; the mention handle is `@Cursor`.

## Signature / Usage

Mention examples in a Jira comment:

```text
@Cursor please investigate this regression
@Cursor repo=acme/backend branch=release fix this before the release cut
@Cursor model=claude-opus-5 and update the related tests
```

Pick the repository explicitly:

```text
@Cursor repo=acme/mobile-app fix the login bug
```

## Options / Props

Authentication mode (Require individual authentication toggle):

The team's service account owns every agent started from Jira in both modes; the toggle decides whether each Jira user must link a Grok Build account and who each run is attributed to. If an Enterprise team turns on **Restrict Cloud Agent Usage**, every user must connect an account even with the toggle off.

| Mode | How it works | Settings used |
| :--- | :----------- | :------------ |
| Service account authentication (toggle off) | Jira users start agents without linking an account; runs are attributed to the team's service account. | Uses the team's Cloud Agent settings for routing, models, repositories, and defaults. Team MCP servers aren't available in service-account mode by default. Turn on Require individual authentication if your agents need them. |
| User-level authentication (toggle on) | Each user links an account before starting an agent; the service account still owns it, and the run records who started it and counts toward their usage. | Uses each user's Cloud Agent settings for routing, models, repositories, and defaults. |

Mention options:

| Option   | Description         | Example             |
| :------- | :------------------ | :------------------ |
| `repo`   | Specify repository  | `repo=acme/web-app` |
| `branch` | Specify base branch | `branch=main`       |
| `model`  | Specify model       | `model=opus`        |

Example routing rules:

| Keyword    | Repository              |
| :--------- | :---------------------- |
| `frontend` | `acme/web-app`          |
| `mobile`   | `acme/mobile-app`       |
| `api`      | `acme/backend-services` |
| `docs`     | `acme/documentation`    |

## Notes

- Requirements: Jira Commercial Cloud with Rovo enabled for Jira, admin access to the Jira site, Grok Build admin access to the team, and GitHub, GitLab, Azure DevOps, or Bitbucket connected. Available only on Teams and Enterprise plans; not supported in Atlassian HIPAA or FedRAMP (including Government Cloud) instances.
- Installation: Connect next to Jira in Grok Build integrations > Atlassian Marketplace listing > Get it now > select the site > then Connect to Cursor on the app configuration page (wait a few minutes for Atlassian to notify). Complete Cloud Agent setup (repository provider, usage-based pricing, privacy settings, default repository, model, base branch).
- Delegate by assigning the work item (assignee field, select Cursor) or mention `@Cursor` in a comment. Follow-ups go through Rovo chat in the work item.
- Agents run under a team-owned service account by default; when teammates have connected accounts, each follow-up uses the sender's MCP connections, PR and commit credit, approvals, and billing. Fallbacks to the starter's account: personal self-hosted machine, personal environment, restricted Cloud Agent access, or a repository whose GitHub App isn't linked to the team.
- Repository selection order: explicit `repo`/`branch`/`model` values, work item content, routing rules, recent agent activity, default repository. Options inside a code block are skipped.
- Agents owned by the service account do not appear in your Agents sidebar or in List agents results (only agents you own); use the Open in Web or Open in Desktop link in Grok Build's comment on the work item (Get an agent by ID still works).
- Status: when a Cloud Agent starts, Jira shows agent status; progress is posted while it works and a summary on completion, with a PR link if one was opened. Base branch: blank uses the repository default branch (recommended); a branch prefix can be set for branches created by Cloud Agents.
- Permissions: the app lets Grok Build identify the Jira user, read work item fields, descriptions, comments and context, post status updates and PR links, and receive events when work items are assigned or mention `@Cursor`.
- Each Jira site connects to one Grok Build team; a team can connect multiple sites. Privacy Mode is supported; Privacy Mode (Legacy) is not supported.
- Usage-based billing: with Require individual authentication off, runs use the team service account (on a Teams plan usage-based billing must be on; on Enterprise with pooled usage runs draw from the pool first); with it on, each run uses the Jira user's own included usage first.
- Cursor names appear verbatim; the relationship to Grok Build is not stated.
- Source: https://docs.grok.com/build/agents-window/integrations/jira (retrieved 2026-12-24; product naming re-checked against the source 2026-12-10)

## Related

- [Linear](./linear.md)
- [Slack](./slack.md)
