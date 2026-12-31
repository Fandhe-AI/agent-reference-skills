---
source:
  - https://docs.slack.dev/changelog/2025/01/16/slack-cli
  - https://docs.slack.dev/changelog/2025/01/30/data-access-api
  - https://docs.slack.dev/changelog/2025/02/03/block-kit-markdown
  - https://docs.slack.dev/changelog/2025/02/13/slack-cli
  - https://docs.slack.dev/changelog/2025/02/27/slack-cli-release
  - https://docs.slack.dev/changelog/2025/02/27/slack-cli
  - https://docs.slack.dev/changelog/2025/03/10/api-site-migration-launch
  - https://docs.slack.dev/changelog/2025/03/17/files-upload-extension
  - https://docs.slack.dev/changelog/2025/03/19/slack-cli
  - https://docs.slack.dev/changelog/2025/03/27/api-site-sunsetting
  - https://docs.slack.dev/changelog/2025/03/27/slack-cli
  - https://docs.slack.dev/changelog/2025/04/10/slack-cli-goes-open-source
  - https://docs.slack.dev/changelog/2025/04/10/slack-cli
  - https://docs.slack.dev/changelog/2025/04/11/classic-apps-extension
  - https://docs.slack.dev/changelog/2025/04/24/slack-cli
  - https://docs.slack.dev/changelog/2025/05/08/slack-cli
  - https://docs.slack.dev/changelog/2025/05/22/slack-cli
  - https://docs.slack.dev/changelog/2025/05/29/rate-limit-changes-for-non-marketplace-apps
  - https://docs.slack.dev/changelog/2025/05/29/tos-updates
  - https://docs.slack.dev/changelog/2025/06/03/rate-limits-clarity
  - https://docs.slack.dev/changelog/2025/06/05/api-site-sunsetting-update
  - https://docs.slack.dev/changelog/2025/06/05/slack-cli
  - https://docs.slack.dev/changelog/2025/06/19/slack-cli
  - https://docs.slack.dev/changelog/2025/07/03/slack-cli
  - https://docs.slack.dev/changelog/2025/07/08/slack-marketplace
  - https://docs.slack.dev/changelog/2025/07/17/slack-cli
  - https://docs.slack.dev/changelog/2025/07/21/featured-workflow-api
  - https://docs.slack.dev/changelog/2025/07/29/classic-apps-extension
  - https://docs.slack.dev/changelog/2025/07/31/slack-cli
  - https://docs.slack.dev/changelog/2025/08/14/block-kit-table-block
  - https://docs.slack.dev/changelog/2025/08/14/slack-cli
  - https://docs.slack.dev/changelog/2025/08/26/field-deprecation
  - https://docs.slack.dev/changelog/2025/08/28/slack-cli
  - https://docs.slack.dev/changelog/2025/08/28/welcome-to-docs-slack-dev
  - https://docs.slack.dev/changelog/2025/09/02/list-api
  - https://docs.slack.dev/changelog/2025/09/11/slack-cli
  - https://docs.slack.dev/changelog/2025/09/25/slack-cli
  - https://docs.slack.dev/changelog/2025/10/09/slack-cli
  - https://docs.slack.dev/changelog/2025/10/13/api-terms-update
  - https://docs.slack.dev/changelog/2025/10/21/slack-cli
  - https://docs.slack.dev/changelog/2025/10/22/work-objects
  - https://docs.slack.dev/changelog/2025/10/28/oauth-page
  - https://docs.slack.dev/changelog/2025/10/7/chat-streaming
  - https://docs.slack.dev/changelog/2025/11/06/slack-cli
  - https://docs.slack.dev/changelog/2025/11/20/slack-cli
  - https://docs.slack.dev/changelog/2025/12/04/slack-cli
  - https://docs.slack.dev/changelog/2025/12/08/classic-apps-deprecation-paused
---

# Changelog 2025

Slack platform and Slack CLI changes announced in 2025, newest first, with deadlines and breaking changes marked.

## Signature / Usage

Start from the agent templates published with chat streaming (Bolt for Python shown).

```zsh
slack create --template slack-samples/bolt-python-assistant-template
slack run
```

## Options / Props

### Deadlines and breaking changes

| Item | State |
| --- | --- |
| `files.upload` | Deprecation moved to November 12, 2025 |
| Classic apps | May 25, 2026, then November 16, 2026, then paused (Dec 8); no new classic apps |
| `conversations.history` / `replies` | Non-Marketplace commercial apps: 1 request per minute, `limit` 15; new apps and new installs from May 29, 2025 |
| `team.preferences.list` | `allow_message_deletion` no longer returned |
| CLI `deno` command | Removed |

### Platform changes

| Date | Change | Impact | Source |
| --- | --- | --- | --- |
| Dec 8 | Classic app migration paused | Still legacy; migrate to a Slack app anyway | [link](https://docs.slack.dev/changelog/2025/12/08/classic-apps-deprecation-paused) |
| Oct 28 | Redesigned two-column OAuth page | UI only | [link](https://docs.slack.dev/changelog/2025/10/28/oauth-page) |
| Oct 22 | Work Objects GA: `entity_details_requested`, `entity.presentDetails`, `chat.unfurl` support | New feature | [link](https://docs.slack.dev/changelog/2025/10/22/work-objects) |
| Oct 13 | API Terms update for Real-Time Search and Data Access APIs | Clarifies third-party obligations | [link](https://docs.slack.dev/changelog/2025/10/13/api-terms-update) |
| Oct 7 | `chat.startStream`, `appendStream`, `stopStream`; `feedback_buttons`, `icon_button`, `context_actions`; SDK `chat_stream` helper | New feature | [link](https://docs.slack.dev/changelog/2025/10/7/chat-streaming) |
| Sep 2 | `slackLists.*` methods public | New feature | [link](https://docs.slack.dev/changelog/2025/09/02/list-api) |
| Aug 28 | docs.slack.dev replaces api.slack.com docs; RSS/Atom feeds | App settings stay on api.slack.com | [link](https://docs.slack.dev/changelog/2025/08/28/welcome-to-docs-slack-dev) |
| Aug 26 | `allow_message_deletion` deprecated in `team.preferences.list` | Field no longer returned | [link](https://docs.slack.dev/changelog/2025/08/26/field-deprecation) |
| Aug 14 | Block Kit `table` block | New feature | [link](https://docs.slack.dev/changelog/2025/08/14/block-kit-table-block) |
| Jul 29 | Classic apps date moved to Nov 16, 2026 | Superseded by the pause | [link](https://docs.slack.dev/changelog/2025/07/29/classic-apps-extension) |
| Jul 21 | `workflows.featured.add` / `list` / `remove` / `set` | New feature | [link](https://docs.slack.dev/changelog/2025/07/21/featured-workflow-api) |
| Jul 8 | Marketplace install minimum lowered from 10 to 5 workspaces (from Aug 11) | Later raised back to 10 in 2026 | [link](https://docs.slack.dev/changelog/2025/07/08/slack-marketplace) |
| Jun 5 | api.slack.com docs retirement moved to end of August 2025 | Redirects provided | [link](https://docs.slack.dev/changelog/2025/06/05/api-site-sunsetting-update) |
| Jun 3 | Internal customer-built apps keep old rate limits | Clarification | [link](https://docs.slack.dev/changelog/2025/06/03/rate-limits-clarity) |
| May 29 | Rate limits for `conversations.history` / `replies` cut from Tier 3 to Tier 1 | **Limit change** for unlisted commercial apps; internal apps 50+ per minute, `limit` 1000 | [link](https://docs.slack.dev/changelog/2025/05/29/rate-limit-changes-for-non-marketplace-apps) |
| May 29 | API Terms: Marketplace is the only commercial distribution channel; data-use limits | Immediate for new apps, June 30, 2025 for existing | [link](https://docs.slack.dev/changelog/2025/05/29/tos-updates) |
| Apr 11 | Classic apps date moved to May 25, 2026 | Superseded | [link](https://docs.slack.dev/changelog/2025/04/11/classic-apps-extension) |
| Mar 27 | api.slack.com documentation to be retired | See Jun 5 | [link](https://docs.slack.dev/changelog/2025/03/27/api-site-sunsetting) |
| Mar 17 | `files.upload` deprecation postponed | **Deadline** November 12, 2025 | [link](https://docs.slack.dev/changelog/2025/03/17/files-upload-extension) |
| Mar 10 | New docs sites in beta | Docs only | [link](https://docs.slack.dev/changelog/2025/03/10/api-site-migration-launch) |
| Feb 3 | `markdown` block | For apps using AI features | [link](https://docs.slack.dev/changelog/2025/02/03/block-kit-markdown) |
| Jan 30 | Data Access API limited release | Needs Agents & AI Apps feature | [link](https://docs.slack.dev/changelog/2025/01/30/data-access-api) |

### Slack CLI

| Date | Version | Change and impact | Source |
| --- | --- | --- | --- |
| Dec 4 | 3.10.0 | `app unlink`; `--permission-type=reader` / `owner` for collaborators (deployed Deno apps) | [link](https://docs.slack.dev/changelog/2025/12/04/slack-cli) |
| Nov 20 | 3.9.2 | Deno hooks 1.5.0 supports `deno bundle` | [link](https://docs.slack.dev/changelog/2025/11/20/slack-cli) |
| Nov 6 | 3.9.1 | Internal updates | [link](https://docs.slack.dev/changelog/2025/11/06/slack-cli) |
| Oct 21 | 3.9.0 | Work Objects `entity_types` in manifests | [link](https://docs.slack.dev/changelog/2025/10/21/slack-cli) |
| Oct 9 | 3.8.1 | Dependency security fix | [link](https://docs.slack.dev/changelog/2025/10/09/slack-cli) |
| Sep 25 | 3.8.0 | `samples --list`; `--branch`, `--template` of `samples` deprecated (use `create`) | [link](https://docs.slack.dev/changelog/2025/09/25/slack-cli) |
| Sep 11 | 3.7.0 | Installer can fall back to `$HOME/.local/bin`; reads `features.search` | [link](https://docs.slack.dev/changelog/2025/09/11/slack-cli) |
| Aug 28 | 3.6.1 | Installer no longer ships `deno`; install it separately, including in CI | [link](https://docs.slack.dev/changelog/2025/08/28/slack-cli) |
| Aug 14 | 3.6.0 | `runtime_not_found` error; `install` handles remote-manifest Bolt apps | [link](https://docs.slack.dev/changelog/2025/08/14/slack-cli) |
| Jul 31 | 3.5.2 | Announces `deno` removal from installer on Sept 1, 2025 | [link](https://docs.slack.dev/changelog/2025/07/31/slack-cli) |
| Jul 17 | 3.5.1 | Feedback prompt on install errors | [link](https://docs.slack.dev/changelog/2025/07/17/slack-cli) |
| Jul 3 | 3.5.0 | Bolt samples in `slack samples`, `--language` filter | [link](https://docs.slack.dev/changelog/2025/07/03/slack-cli) |
| Jun 19 | 3.4.0 | macOS architecture detection; Deno 2 preparation releases | [link](https://docs.slack.dev/changelog/2025/06/19/slack-cli) |
| Jun 5 | 3.3.0 | Apple silicon support; template URL and `--source` fixes | [link](https://docs.slack.dev/changelog/2025/06/05/slack-cli) |
| May 22 | 3.2.0 | `app settings` command; readable manifest source names | [link](https://docs.slack.dev/changelog/2025/05/22/slack-cli) |
| May 8 | 3.1.0 | `feedback --name platform-improvements` renamed to `slack-platform` (old name until next major) | [link](https://docs.slack.dev/changelog/2025/05/08/slack-cli) |
| Apr 24 | 3.0.5 | Docs links updated | [link](https://docs.slack.dev/changelog/2025/04/24/slack-cli) |
| Apr 10 | 3.0.4 | Fixed `hooks.json` error URL | [link](https://docs.slack.dev/changelog/2025/04/10/slack-cli) |
| Apr 10 | (open source) | CLI published at `slackapi/slack-cli` | [link](https://docs.slack.dev/changelog/2025/04/10/slack-cli-goes-open-source) |
| Mar 27 | 3.0.2 | Help and feedback URL updates | [link](https://docs.slack.dev/changelog/2025/03/27/slack-cli) |
| Mar 19 | 3.0.1 | `--token`, `--app`, `--team` combinations fixed | [link](https://docs.slack.dev/changelog/2025/03/19/slack-cli) |
| Feb 27 | 3.0.0 | `slack.json` renamed `.slack/hooks.json` (old still read); Bolt JS/Python support; `slack init` | [link](https://docs.slack.dev/changelog/2025/02/27/slack-cli-release) |
| Feb 27 | (removal) | **Breaking**: `deno` command and `slack.yaml` / `project.ts` support removed | [link](https://docs.slack.dev/changelog/2025/02/27/slack-cli) |
| Feb 13 | 2.33.0 | Commands run from project subdirectories | [link](https://docs.slack.dev/changelog/2025/02/13/slack-cli) |
| Jan 16 | 2.32.1 | Better `npm` import bundling on `deploy`; `--force` skips hosted pre-run check | [link](https://docs.slack.dev/changelog/2025/01/16/slack-cli) |

## Related

- [Changelog 2026 (platform)](./changelog-2026.md)
- [Changelog 2026 (tools and SDKs)](./changelog-2026-tools.md)
- [Legacy features](./legacy-features.md)
