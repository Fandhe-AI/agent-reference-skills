---
source:
  - https://docs.slack.dev/changelog
  - https://docs.slack.dev/changelog/2026/02/05/retry-events-feature
  - https://docs.slack.dev/changelog/2026/02/11/task-cards-plan-blocks
  - https://docs.slack.dev/changelog/2026/02/17/slack-mcp
  - https://docs.slack.dev/changelog/2026/03/05/set-status-scope-update
  - https://docs.slack.dev/changelog/2026/03/06/block-kit-rich-text
  - https://docs.slack.dev/changelog/2026/03/16/optional-scopes
  - https://docs.slack.dev/changelog/2026/03/30/pkce
  - https://docs.slack.dev/changelog/2026/04/16/block-kit-new-blocks
  - https://docs.slack.dev/changelog/2026/05/13/new-mcp-tools
  - https://docs.slack.dev/changelog/2026/05/20/block-kit-more-new-blocks
  - https://docs.slack.dev/changelog/2026/06/16/block-kit-data-visualization-block
  - https://docs.slack.dev/changelog/2026/06/17/system-notifications
  - https://docs.slack.dev/changelog/2026/06/18/slackbot-mcp-client
  - https://docs.slack.dev/changelog/2026/06/29/block-kit-container-block
  - https://docs.slack.dev/changelog/2026/06/30/agent-messages-tab
  - https://docs.slack.dev/changelog/2026/07/02/app-context
  - https://docs.slack.dev/changelog/2026/07/13/notification-changes
  - https://docs.slack.dev/changelog/2026/08/20/agent-updates
  - https://docs.slack.dev/changelog/2026/08/20/slack-code
  - https://docs.slack.dev/changelog/2026/09/01/slack-marketplace-install-requirement
  - https://docs.slack.dev/changelog/2026/10/07/slack-code-for-devs
  - https://docs.slack.dev/changelog/2026/10/28/slackbot-skills-api
  - https://docs.slack.dev/changelog/2026/10/29/block-kit-layout-block
  - https://docs.slack.dev/changelog/2026/11/02/slack-marketplace-submission-criteria
  - https://docs.slack.dev/changelog/2026/11/06/work-objects-embeds-frame-ancestors
  - https://docs.slack.dev/changelog/2026/11/13/admin-users-set-regular-org-demotion
  - https://docs.slack.dev/changelog/2026/11/18/agent-tasks-tab
  - https://docs.slack.dev/changelog/2026/11/30/slack-code-pr-tabs
  - https://docs.slack.dev/changelog/2026/11/30/slackbot-skill-sets-api
  - https://docs.slack.dev/changelog/2026/11/30/standardized-auth
  - https://docs.slack.dev/changelog/2026/12/01/app-update-notifications
  - https://docs.slack.dev/changelog/2026/12/01/sandbox-frontline-members
  - https://docs.slack.dev/changelog/2026/12/04/bookmarks-folders
  - https://docs.slack.dev/changelog/2026/12/07/todos-api
  - https://docs.slack.dev/changelog/2026/12/09/admin-conversations-set-teams-conversion-error
  - https://docs.slack.dev/changelog/2026/12/09/slackbot-feedback-and-traces-api-methods
  - https://docs.slack.dev/changelog/2026/12/11/add-to-slack
  - https://docs.slack.dev/changelog/2026/12/11/admin-analytics-channels-methods
  - https://docs.slack.dev/changelog/2026/12/15/new-mcp-pin-tools
  - https://docs.slack.dev/changelog/2026/12/16/block-kit-docs-redesign
  - https://docs.slack.dev/changelog/2026/12/16/static-select-search-input
  - https://docs.slack.dev/changelog/2026/12/21/semantic-search
---

# Changelog 2026 (platform)

Platform, API, Block Kit, agent and Marketplace changes announced in 2026; developer tool releases are listed separately.

## Signature / Usage

Keep a search box on long static menus before the January 2027 default change.

```json
{
    "type": "static_select",
    "action_id": "office_select",
    "show_search_input": true,
    "placeholder": {
        "type": "plain_text",
        "text": "Search for an office"
    },
    "options": [
        {
            "text": {
                "type": "plain_text",
                "text": "Amsterdam"
            },
            "value": "ams"
        }
    ]
}
```

## Options / Props

### Upcoming deadlines

| When | Action |
| --- | --- |
| Jan 13 to Jan 20, 2027 | `static_select` without `show_search_input` loses its search box on desktop; set `true` if needed |
| February 2027 | `assistant_view` deprecated; move to `agent_view` and `agents.sessions.*` |
| No date | `assistant.threads.setStatus` will stop accepting `assistant:write`; use `chat:write` |

### Changes

| Date | Change | Impact | Source |
| --- | --- | --- | --- |
| Dec 21 | Natural-language search on docs.slack.dev | None | [link](https://docs.slack.dev/changelog/2026/12/21/semantic-search) |
| Dec 16 | `static_select` gains `show_search_input`; default changes | Default change from Jan 13, 2027; SDK support: `@slack/types` 3.6.0, Python SDK 3.53.0, Java SDK 1.61.0 | [link](https://docs.slack.dev/changelog/2026/12/16/static-select-search-input) |
| Dec 16 | Block Kit reference redesign with live preview and `blocks.validate` | Docs only | [link](https://docs.slack.dev/changelog/2026/12/16/block-kit-docs-redesign) |
| Dec 15 | MCP server: pin, unpin, list pins | Pin/unpin unavailable in Slack Connect channels | [link](https://docs.slack.dev/changelog/2026/12/15/new-mcp-pin-tools) |
| Dec 11 | `admin.analytics.channels.activity` and `.metadata` | Enterprise; `admin.analytics:read` | [link](https://docs.slack.dev/changelog/2026/12/11/admin-analytics-channels-methods) |
| Dec 11 | Add to Slack for organizations' own agents (manager app) | New feature | [link](https://docs.slack.dev/changelog/2026/12/11/add-to-slack) |
| Dec 9 | `slackbot.traces.list` (OTLP JSON), `slackbot.feedback.list` | Scope `slackbot.metrics:read`; org-wide install by org owner; admin must enable | [link](https://docs.slack.dev/changelog/2026/12/09/slackbot-feedback-and-traces-api-methods) |
| Dec 9 | New error `channel_conversion_in_progress` on `admin.conversations.setTeams` | Error checks on `could_not_set_teams_for_channel` must add it; wait and retry | [link](https://docs.slack.dev/changelog/2026/12/09/admin-conversations-set-teams-conversion-error) |
| Dec 7 | `todos.create`, `todos.update`, `todos.list` and MCP tools | User token with `todos:read` / `todos:write` | [link](https://docs.slack.dev/changelog/2026/12/07/todos-api) |
| Dec 4 | Bookmark folders (`type: local_folder`, `parent_id`, `include_folders`) | No new scope; each folder uses one of 15 channel tabs | [link](https://docs.slack.dev/changelog/2026/12/04/bookmarks-folders) |
| Dec 1 | Sandboxes allow 2 frontline members | Only sandboxes created after Nov 26, 2026; not basic ones | [link](https://docs.slack.dev/changelog/2026/12/01/sandbox-frontline-members) |
| Dec 1 | Marketplace update notifications for added permissions | Admin approval, then reinstall | [link](https://docs.slack.dev/changelog/2026/12/01/app-update-notifications) |
| Nov 30 | Standardized app authentication (`features.user_connections`) | New `apps.user.connection.*` methods, `user_connection_status_requested` event, auth provider block | [link](https://docs.slack.dev/changelog/2026/11/30/standardized-auth) |
| Nov 30 | `slackbot.skillSets.*` methods | New feature | [link](https://docs.slack.dev/changelog/2026/11/30/slackbot-skill-sets-api) |
| Nov 30 | PR tabs (max 10), keyed diffs, list and file-based HTML views in code channels | **Breaking**: `pr_status` only `open`/`draft`/`merged`/`closed`/`blocked`/`""` (`""` clears); `code_channel` rejects `pr_url`, `pr_number`, `pr_title`, `ci_url`, `ci_state`; `view_key` on a `diff` creates a new tab; `removeView` can return `ambiguous_view_key` | [link](https://docs.slack.dev/changelog/2026/11/30/slack-code-pr-tabs) |
| Nov 18 | Tasks tab for agents, on by default | Needs `agent_view` and `assistant:write`; disable with `features.app_home.agent_tasks_enabled: false` (pauses tasks) | [link](https://docs.slack.dev/changelog/2026/11/18/agent-tasks-tab) |
| Nov 13 | `admin.users.setRegular` with an org ID removes all Workspace Owner roles | Behavior change; new error `failed_to_set_regular_on_workspaces`; reapply with `admin.users.setOwner` per workspace | [link](https://docs.slack.dev/changelog/2026/11/13/admin-users-set-regular-org-demotion) |
| Nov 6 | Work Objects embeds: CSP must allow `*.slack-mcps.com` | Embeds fail if a required origin is missing; mobile also needs `slack-mcps-host.com` | [link](https://docs.slack.dev/changelog/2026/11/06/work-objects-embeds-frame-ancestors) |
| Nov 2 | Low-usage Marketplace criteria: under 10 active workspaces and under 20 MAU | Such submissions are not reviewed; 30-day resubmit wait | [link](https://docs.slack.dev/changelog/2026/11/02/slack-marketplace-submission-criteria) |
| Oct 29 | `layout` block (rows and columns) | Older clients show fallback blocks | [link](https://docs.slack.dev/changelog/2026/10/29/block-kit-layout-block) |
| Oct 28 | `slackbot.skills.*` and `admin.slackbot.skills.*` | New feature | [link](https://docs.slack.dev/changelog/2026/10/28/slackbot-skills-api) |
| Oct 7 | Slack Code developer docs; ephemeral code channels | New feature | [link](https://docs.slack.dev/changelog/2026/10/07/slack-code-for-devs) |
| Sep 1 | Marketplace needs 10 active installs (since July 2026) | Must hold throughout review | [link](https://docs.slack.dev/changelog/2026/09/01/slack-marketplace-install-requirement) |
| Aug 20 | Agent Sessions API; `assistant_view` deprecation announced | `agents.sessions.setStatus` / `rename` replace `assistant.threads.setStatus` / `setTitle` (old calls bridged for now); `agent_session_stopped` event | [link](https://docs.slack.dev/changelog/2026/08/20/agent-updates) |
| Aug 20 | Slack Code announced | New feature | [link](https://docs.slack.dev/changelog/2026/08/20/slack-code) |
| Jul 13 | Desktop notifications read blocks before top-level `text` | Mobile still uses `text` | [link](https://docs.slack.dev/changelog/2026/07/13/notification-changes) |
| Jul 2 | `app_context_changed` event; `app_context` on `message.im` and `app_home_opened` | Context sent if subscribed | [link](https://docs.slack.dev/changelog/2026/07/02/app-context) |
| Jun 30 | Agent messaging experience (`agent_view`) | New apps must use it; use `app_home_opened`, not `assistant_thread_started`; `thread_ts` optional for suggested prompts | [link](https://docs.slack.dev/changelog/2026/06/30/agent-messages-tab) |
| Jun 29 | `container` block | New feature | [link](https://docs.slack.dev/changelog/2026/06/29/block-kit-container-block) |
| Jun 18 | Slackbot MCP Client | Auth: Slack identity, none, Dynamic Client Registration, manual OAuth | [link](https://docs.slack.dev/changelog/2026/06/18/slackbot-mcp-client) |
| Jun 17 | System notifications now come from user `USLACK` | **Breaking** for code keyed on Slackbot's ID or name | [link](https://docs.slack.dev/changelog/2026/06/17/system-notifications) |
| Jun 16 | Data visualization block | New feature | [link](https://docs.slack.dev/changelog/2026/06/16/block-kit-data-visualization-block) |
| May 20 | Data table block | New feature | [link](https://docs.slack.dev/changelog/2026/05/20/block-kit-more-new-blocks) |
| May 13 | MCP tools: add reaction, create conversation, list members, list emoji, read files | New feature | [link](https://docs.slack.dev/changelog/2026/05/13/new-mcp-tools) |
| Apr 16 | Alert, card, carousel blocks; streaming methods accept blocks | New feature | [link](https://docs.slack.dev/changelog/2026/04/16/block-kit-new-blocks) |
| Mar 30 | PKCE generally available | Enabling marks a public client and cannot be undone without Slack support; PKCE refresh tokens expire in 30 days; required for custom URI scheme redirects; desktop redirects get no bot scopes | [link](https://docs.slack.dev/changelog/2026/03/30/pkce) |
| Mar 16 | Optional scopes (`bot_optional`, `user_optional`) | Users choose them at install; admins can pre-approve | [link](https://docs.slack.dev/changelog/2026/03/16/optional-scopes) |
| Mar 6 | Rich text / markdown: highlighted code, tables, task lists, dividers, header sizes | Rolling out | [link](https://docs.slack.dev/changelog/2026/03/06/block-kit-rich-text) |
| Mar 5 | `assistant.threads.setStatus` accepts `chat:write` | `assistant:write` to be dropped for this method | [link](https://docs.slack.dev/changelog/2026/03/05/set-status-scope-update) |
| Feb 17 | Slack MCP server; Data Access API becomes Real-time Search API | `assistant.search.context` moved from `search:read` to `search:read.public` (required), `.private`, `.im`, `.mpim` | [link](https://docs.slack.dev/changelog/2026/02/17/slack-mcp) |
| Feb 11 | `task_card`, `plan` blocks, URL source element | New `task_display_mode` and `chunks` on streaming methods | [link](https://docs.slack.dev/changelog/2026/02/11/task-cards-plan-blocks) |
| Feb 5 | Delayed Events replay | Recover events missed in an outage | [link](https://docs.slack.dev/changelog/2026/02/05/retry-events-feature) |

## Notes

- The Sep 1 entry requires 10 installs, while the Nov 2 entry only rejects apps that miss both the workspace and the user thresholds.
## Related

- [Changelog 2026 (tools and SDKs)](./changelog-2026-tools.md)
- [Changelog 2025](./changelog-2025.md)
- [Legacy features](./legacy-features.md)
