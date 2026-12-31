---
source: https://docs.slack.dev/ai/slack-code/pr-tabs
---

# Code channel PR tabs

A `pull_request` view shows a github.com PR read live with each viewer's GitHub account.

## Signature / Usage

```http
POST /api/agents.conversations.setView
{
    "channel_id": "C9876543210",
    "type": "pull_request",
    "view_key": "borant/billing#42",
    "name": "Migrate billing cron",
    "pr_url": "https://github.com/borant/billing/pull/42"
}
```

```json
{
    "ok": true,
    "channel_id": "C9876543210",
    "view_id": "Ct0123456789",
    "file_id": "",
    "content_version": 1,
    "type": "pull_request",
    "pr_url": "https://github.com/borant/billing/pull/42"
}
```

Remove the Code tab diff once a PR tab covers the work:

```http
POST /api/agents.conversations.removeView
{
    "channel_id": "C9876543210",
    "view_id": "code"
}
```

## Options / Props

### Requirements to load

| Requirement | Detail |
| --- | --- |
| Slack Code GitHub App | Installed on a GitHub organization (not a personal account) |
| Slack approval | Admin approves under **Feature Access** > **Slack Code** > **GitHub organizations** |
| Viewer account | GitHub connected in Slack |
| Viewer permission | **GitHub in Slack Code**; on by default for owners, admins and full members |

### `pr_status` (set via `setProperties`)

| Value | Meaning |
| --- | --- |
| `open` | A PR is ready for review |
| `draft` | Open PRs are drafts |
| `merged` | Merged, none open |
| `closed` | All closed unmerged |
| `blocked` | An open PR needs the user (changes requested, failing checks, conflicts) |
| `""` | Clears the status |

Suggested rollup precedence: `blocked`, `open`, `draft`, `merged`, `closed`.

### Errors

| Error | Method | Action |
| --- | --- | --- |
| `missing_required_arg` | `setView` | Pass `pr_url` and `view_key` |
| `invalid_view_type` | `setView` | PR tabs unavailable; send a `diff` |
| `invalid_pr_url` | `setView` | Use an `https://` PR URL |
| `unsupported_pr_host` | `setView` | github.com only |
| `too_many_pull_request_views` | `setView` | Remove one |
| `not_view_owner` | `setView`, `removeView` | Another bot owns it; use a new `view_key` or leave it |
| `ambiguous_view_key` | `removeView` | Use `view_id` |
| `pr_link_failed` | `setView`, `setProperties` | Saved, but linking failed; repeat the call |
| `invalid_pr_status` | `setProperties` | Nothing saved |
| `invalid_arguments` | `setProperties` | Remove `pr_url`, `pr_number`, `pr_title`, `ci_state`, `ci_url` from `code_channel` |

## Notes

- Prefer PR tabs; use `diff` for changes without a github.com PR. Open a draft PR early, one tab per PR.
- Without an approved installation covering the repository, `setView` saves the view but returns the `github_not_connected` warning; also send a `diff`. A GitHub organization shows as **Pending approval** only if the app is installed after a PR view was added; otherwise an admin enters its name manually.
- Some Enterprise organizations get PR tabs between mid-December 2026 and early January 2027; until then `invalid_view_type` is returned.
- `pr_url` form: `https://github.com/<owner>/<repo>/pull/<number>`. GitHub Enterprise Server, GitLab and Bitbucket are unsupported.
- Up to 10 PR views per channel, separate from the 15-tab limit.
- Keep one `view_key` per PR; treat `view_id` as opaque. New PR tabs go ahead of existing ones.
- Slack never sets `pr_status`; an invalid value (including wrong case) saves nothing, and omitting it keeps the value.
- PR activity is routed once a tab has loaded for a channel viewer; removing the view (unless another `pull_request` view in the channel links the same PR) or renaming the GitHub org/repo stops it (after a rename, add views with new URLs).
- PR content is not stored in Slack, so it is not searchable or exported (diff content is stored as a file). Tabs work on desktop, web, iOS and Android.

## Related

- [Channel properties](./slack-code-properties.md)
- [Lifecycle](./slack-code-lifecycle.md)
