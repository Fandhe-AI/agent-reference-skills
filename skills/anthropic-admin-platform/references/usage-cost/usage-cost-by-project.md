<!-- source: https://platform.claude.com/docs/en/manage-claude/usage-cost-analytics-api/projects-and-project-tags / last verified: 2026-12-23 -->

# Usage and cost by project and project tag (beta, Claude Enterprise)

Group or filter Usage and Cost Analytics API reports by claude.ai project, project tag, or chat / session tag, to charge costs back to departments or codes. Beta, only for Claude Enterprise organizations with access to project tags.

## Signature / Usage

Cost for a month by project and project tag (use your own tag key in place of `cost_code`):

```bash
curl -g "https://api.anthropic.com/v1/organizations/analytics/cost?\
starting_at=2026-11-01T00:00:00Z&\
ending_at=2026-12-01T00:00:00Z&\
group_by[]=claude_project_id&\
group_by[]=tags.claude_project[cost_code]&\
limit=1000" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: analytics-usage-cost-2026-08-24" \
  -H "x-api-key: $ANTHROPIC_API_KEY"
```

Include tags on chats and Claude Code / Cowork sessions too (`claude_apps` in place of `claude_project`):

```bash
curl -g "https://api.anthropic.com/v1/organizations/analytics/cost?\
starting_at=2026-12-01T00:00:00Z&\
ending_at=2027-01-01T00:00:00Z&\
group_by[]=tags.claude_apps[cost_code]&\
limit=1000" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: analytics-usage-cost-2026-08-24" \
  -H "x-api-key: $ANTHROPIC_API_KEY"
```

## Options / Props

| To get | Send |
|--------|------|
| One row for each project | `group_by[]=claude_project_id` |
| One row for each tag value | `group_by[]=tags.claude_project[<key>]` |
| Only named projects | `claude_project_ids[]=claude_proj_...` |
| Only usage with that tag value | `tags[claude_project][<key>][]=CC-4410` (empty value: usage with no value) |
| Project and chat / session tags | `tags.claude_apps[<key>]` to group, `tags[claude_apps][<key>][]` to filter |

Limits when grouping by project or project tag (`claude_project_id`, project tags, `cost_type` and `token_type` do not count as other dimensions):

| Other dimensions in `group_by[]` | `time_bucket_width` | Longest range | Project tags in `group_by[]` |
|------|------|------|------|
| None | `1d` or not set | 31 days | Up to 5 |
| None | `1h` | 3 days | Up to 1 |
| None | `1m` | 6 hours | Up to 1 |
| One or more (such as `model`) | `1d` or not set | 3 days | Up to 5 |
| One or more | `1h` / `1m` | Not supported | Not supported |

`claude_project_id` counts toward the five-dimension limit of `group_by`; project tags do not. A request can filter by up to 20 tag values in total. `tags.claude_apps` with `claude_project_id` needs `1d` or no `time_bucket_width`; with any other tag the longest range is 3 days. A request that groups by project or project tag cannot also group or filter by `rbac_group_id`.

## Notes

- Uses the same beta header `analytics-usage-cost-2026-08-24` and an Analytics API key with `read:analytics`. `ending_at` is required with `time_bucket_width` or another dimension. Use `curl -g` so brackets are sent as written.
- Tag filter keys and values are part of the URL and can appear in request logs; to keep a value out, group by the tag and use that value's rows. In requests values are case-sensitive and keys are not.
- Usage counts toward the value its project had when the usage occurred; usage outside a project has no project tag value. `null` marks no project or no value. Past months can change.
- Project names are not in reports: look up `claude_proj_` IDs with Get Chat Project Usage and `chan_` IDs with Get Project Usage (Claude Enterprise Analytics API). An upgraded project can appear under both IDs.
- A parent organization's key cannot group or filter by project tag (`400`); grouping by `claude_project_id` works only if every organization it reads has project tags.
- Source: https://platform.claude.com/docs/en/manage-claude/usage-cost-analytics-api/projects-and-project-tags, https://platform.claude.com/docs/en/manage-claude/usage-cost-analytics-api/projects-and-project-tags/rules-and-limits (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/manage-claude/usage-cost-analytics-api/projects-and-project-tags/chat-and-session-tags (retrieved 2026-12-23)

## Related

- [usage-cost-analytics-api](./usage-cost-analytics-api.md)
- [project-tags](../admin-api/project-tags.md)
