---
source: https://docs.slack.dev/reference/methods/agents.conversations.setView
---

# agents.conversations.setView

Creates or updates a tabbed view in a code channel: HTML, diff, Block Kit, canvas, Slack List or GitHub pull request.

## Signature / Usage

```http
POST https://slack.com/api/agents.conversations.setView
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api agents.conversations.setView` |
| JavaScript (Bolt) | `app.client.agents.conversations.setView` |
| Python (Bolt) | `app.client.agents_conversations_setView` |
| Java (Bolt) | `app.client().agentsConversationsSetView` |

Example success response:

```json
{
  "ok": true,
  "channel_id": "C9876543210",
  "view_id": "Ct1234567890",
  "file_id": "F1234567890",
  "canvas_id": "F1234567890",
  "content_version": 1,
  "type": "canvas"
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | `code_channels:manage` |
| User token scopes | — |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Special rate limits apply. |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Auth token with the `code_channels:manage` scope; it has to be a granular bot token. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `channel_id` | string | yes | — | ID of the code channel where the view is rendered. |
| `type` | — | no | `html` | View kind (default `html`): `html` needs exactly one of `content` or `file_id`; `diff` needs `content`; `block_kit` `blocks`; `canvas` `canvas_id`; `list` `list_id`; `pull_request` `pr_url` and `view_key`. `html` and `block_kit` also need `view_key`. |
| `view_key` | string | no | — | Stable ID you assign (1-256 characters), e.g. a source file path or `owner/repo#number`; the same `view_key` and `type` update one view. Required for `html`, `block_kit`, `pull_request`. For `diff`, omit to write the Code tab or pass it for a keyed diff tab. Ignored for `canvas` and `list`. |
| `content` | string | no | — | A complete self-contained HTML document (`html`) or raw unified diff (`diff`, required). At least 1 character, at most 1,000,000 bytes, else `content_too_large`. For `html`, send exactly one of `content` or `file_id`. |
| `file_id` | — | no | — | `html` only: ID of an HTML file uploaded by your bot, used instead of `content`. Same 1,000,000 byte cap; not combinable with `csp`. Your app owns the file, so to change the view upload a new one and call again with the same `view_key`. Ignored for other types. |
| `blocks` | — | no | — | Block Kit blocks for the tab; required for `block_kit`, otherwise ignored. |
| `canvas_id` | — | no | — | Encoded ID of a canvas you can access; required for `canvas`, otherwise ignored. |
| `list_id` | — | no | — | Encoded Slack List ID; required for `list`, otherwise ignored. The list must be agent-created or already shared in the channel; an existing tab for it is reused with its access level. |
| `pr_url` | string | no | — | `pull_request` only (required there, ignored elsewhere): github.com PR URL such as `https://github.com/borant/billing/pull/42`, stored canonically. Max 2048 characters. |
| `access_level` | string | no | — | Channel access to the canvas tab for `canvas` views, default `write`; `comment` lets members read and comment but not edit. The list view guidance also applies it to `list` views (default `write`, capped at the agent's own access for lists it did not create). Values: `read`, `write`, `comment`. |
| `agent_content_hash` | string | no | — | `canvas` only: opaque hash (max 128 characters) of the markdown your agent last wrote to the canvas, kept so it can later detect human edits. |
| `base_branch` | string | no | — | `diff` only, display label for the base branch (max 255). Without `view_key` it sets the channel's; with one it is stored on that diff, where omitting keeps the stored value (or shows the channel's) and an empty string clears it. |
| `head_branch` | string | no | — | `diff` only, display label for the head branch (max 255). Without `view_key` it sets the channel's; with one it is stored on that diff, where omitting keeps the stored value (or shows the channel's) and an empty string clears it. |
| `name` | string | no | — | Tab label (max 256), overriding legacy `label`. `html`, `block_kit`, `pull_request` default to the last path segment of `view_key` without `.html`/`.htm`; keyed diffs to `Diff`; `canvas` and `list` show their own title. Ignored for the Code tab diff. |
| `label` | string | no | — | Deprecated alias of `name` (max 256). Defaults to the final segment of `view_key` minus any `.html` or `.htm`; `Diff` for keyed diffs. |
| `csp` | object | no | — | CSP domain declarations for the view; the server accepts only `https://` origins that are not private, reserved or internal hosts, and stores them. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `canvas_not_found` | No accessible canvas matches the given `canvas_id`. |
| `canvas_tab_creation_failed` | Adding the canvas as a channel tab failed, e.g. the channel already has the 15-tab maximum. |
| `channel_not_found` | The specified value isn't a valid channel. |
| `content_file_id_conflict` | An `html` view got both `content` and `file_id`; pass only one. |
| `content_too_large` | View content (from `content` or the `file_id` file's bytes) exceeds the 1 MB maximum. |
| `csp_file_id_conflict` | `csp` can't accompany `file_id`; views attached by reference use the default Content-Security-Policy. |
| `file_already_attached` | The `file_id` file is already on a view or tab in this channel under a different `view_key`; upload a separate file per view. |
| `file_content_fetch_failed` | Reading the contents of the `file_id` file failed; retrying the call is safe. |
| `file_editing_disabled` | With file editing disabled by the org, `html`, `diff` and `block_kit` views cannot be created or updated; `canvas` and `list` views still work. |
| `file_empty` | The `file_id` file is empty; upload an HTML document with content. |
| `file_not_found` | `file_id` is not a live file on this team uploaded by the calling bot, or the file is quarantined (tombstoned or restricted). |
| `file_not_ready` | The `file_id` upload is still processing or held for DLP review (orgs scanning every upload); retry shortly and safely, but cap retries since a DLP-blocked file keeps failing this way. |
| `file_sharing_blocked` | Sharing the `file_id` file to this channel is blocked, e.g. by its sharing restrictions or the channel's Slack Connect file policy. |
| `free_team_canvas_tab_already_exists` | The channel's free-plan workspace allows at most 1 canvas tab, and one already exists. |
| `invalid_blocks` | The `blocks` value did not pass Block Kit validation. |
| `invalid_csp_domain` | A declared CSP domain is invalid; domains must be `https://` origins and not private, reserved or internal hosts. |
| `invalid_file_encoding` | The contents of the `file_id` file are not valid UTF-8. |
| `invalid_file_type` | `file_id` must be an HTML file uploaded by the calling bot (`.html` filename or `text/html` type) that does not back another view. |
| `invalid_pr_url` | `pr_url` does not point to a pull request. |
| `invalid_view_type` | `type` is not a known view type, or the workspace does not yet have `pull_request` views. |
| `list_not_found` | `list_id` is not a List you can access, or is neither created by this agent nor already shared in the channel. |
| `missing_required_arg` | The view type's required argument is absent (`html`: `content` or `file_id`; `diff`: `content`; `block_kit`: `blocks`; `canvas`: `canvas_id`; `list`: `list_id`; `pull_request`: `pr_url` or `view_key`); blank `content` also triggers this when it would create a keyed diff. |
| `not_agent_channel` | The channel given is not a code channel. |
| `not_authorized` | The caller is neither an authorized agent bot nor a member of the channel. |
| `not_view_owner` | Another agent bot created the view (keyed diffs have owners too) and only it can update it; the Code tab diff (a `diff` without `view_key`) can be updated by any of the channel's agent bots. |
| `pr_link_failed` | The view was saved (no rollback) but the channel's pull request link, which routes GitHub activity, was not updated; repeat the call, noting that even a repeat that writes nothing still updates the link and can return this error. |
| `properties_update_failed` | Conflicting writes to the channel kept the `diff` from being saved; retrying is safe. |
| `too_many_pull_request_views` | The channel is at the 10 `pull_request` view limit; remove one with `agents.conversations.removeView` before adding. |
| `too_many_views` | Either the channel is at 10 views not of the `pull_request` kind (Code tab and keyed diffs included), or it sits in a free-plan workspace and has an `html` view already, of which only 1 is permitted. |
| `unsupported_pr_host` | `pr_url` must point to a `github.com` pull request; other hosts are unsupported. |
| `view_creation_failed` | The view could not be added as a channel tab, e.g. the channel is at 15 tabs. `html`, `block_kit`, `list` and keyed diff view tabs count, as do tabs added by people. |
| `view_source_conflict` | `view_key` belongs to a view made the other way (`content` versus `file_id`); remove the view first or use a different `view_key`. |

### Warnings

| Code | Meaning |
| --- | --- |
| `github_not_connected` | The `pull_request` view was saved but cannot load until the Slack Code GitHub App is installed and approved for that repository; meanwhile you can send the changes as a `diff` view for review. |

## Notes

- Upsert: a repeat call for the same key updates the view and bumps `content_version` (PR views differ). Only the creating agent bot may update a view (`not_view_owner`); the ownerless Code tab diff (`view_id` `code`) can be replaced or removed by any of the channel's agent bots. A missing type-specific argument: `missing_required_arg`.
- Limits: 10 `pull_request` views plus 10 of other types (diffs included); 15 non-built-in tabs shared with people-added tabs (Code tab diff and PR views exempt). Full tabs: `view_creation_failed` or, for canvas, `canvas_tab_creation_failed`. Free plan: one `html` view (`too_many_views`), one canvas tab (`free_team_canvas_tab_already_exists`).
- `html` runs sandboxed with a restricted CSP. `content` plus `file_id` returns `content_file_id_conflict`; switching a key between them, `view_source_conflict`; `csp` with `file_id`, `csp_file_id_conflict`. A new file gives a new `view_id`; removal leaves the file for you to delete. Org file editing off: `html`, `diff`, `block_kit` return `file_editing_disabled`.
- `diff` takes `git diff` output (commit metadata is ignored). Blank `content` clears an existing keyed diff but cannot create one; `properties_update_failed` is safe to retry. `view_key` is unique only per type, so keep keys distinct across types: if several views share the passed key, `agents.conversations.removeView` returns `ambiguous_view_key` and removes nothing.
- PR views: github.com only (`unsupported_pr_host`). `ok` does not mean the tab loads; without an approved Slack Code GitHub App you get `github_not_connected` (view still saved). Unchanged `pr_url` and `name` write nothing; a new PR bumps `content_version`. `pr_link_failed`: repeat the call. `setView` alone does not start activity routing: it needs an approved app installation covering the repository, and Slack must have read the PR for a channel viewer.
- Link from a message with a `rich_text` `channel` element: `channel_id` is the code channel, `tab_id` the `view_id` (`code` for the Code tab), never `file_id`, `canvas_id` or `list_id`; `view_id`s starting `pr-` cannot be linked. `block_kit` interactions send `block_actions` / `block_suggestion` only to the owning bot.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [agents methods](./README.md)
- [Scopes](../../scopes/README.md)
