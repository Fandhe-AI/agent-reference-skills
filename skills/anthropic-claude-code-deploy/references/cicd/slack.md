<!-- source: https://code.claude.com/docs/en/slack.md / last verified: 2026-12-10 -->

# Claude Code in Slack (retired)

The earlier Claude Code in Slack is retired. In a workspace that isn't connected to Claude Tag, `@Claude` replies that the workspace isn't set up for Claude Tag.

## Signature / Usage

```text
@Claude fix the TypeError in the user dashboard component
```

In a workspace that isn't connected to Claude Tag, the mention above gets a reply that the workspace isn't set up for Claude Tag instead of starting a session.

## Options / Props

| Plan | Replacement | Description |
|------|-------------|-------------|
| Team and Enterprise | Claude Tag | Use Claude Tag if it's in your channel; otherwise follow the Claude Tag setup overview. To move a workspace from the earlier version, follow the migration guide |
| Pro, Max, and Ultra | Projects or cloud sessions | Claude Tag isn't available on individual plans; start tasks in Projects if your account has them, or in cloud sessions |

## Notes

- The earlier Claude Code in Slack (Connect Claude account, routing modes, `/invite @Claude`, Create PR / View session actions) no longer works; the previous Pro / Max / Ultra setup path was removed from the official page.
- Claude Tag setup overview: https://claude.com/docs/claude-tag/admins/setup-overview ; overview: https://claude.com/docs/claude-tag/overview ; migration from the earlier version: https://claude.com/docs/claude-tag/admins/migrate-from-earlier
- Individual plans: Projects (https://code.claude.com/docs/en/claude-projects.md) or cloud sessions (https://code.claude.com/docs/en/claude-code-on-the-web.md).
- Claude Tag itself is documented on claude.com, not in this skill. Changelog entries for 2.1.334-2.1.341 add Claude Tag admin features (for example a read-only level for github.com repositories in 2.1.341).
- Source: https://code.claude.com/docs/en/slack.md, fetched 2026-12-10

### Claude Tag availability (v2.1.345)

- From the changelog only: Claude Tag in Slack moved from beta to generally available on Team and Enterprise plans.
- Source: https://code.claude.com/docs/en/changelog.md, fetched 2026-12-23

## Related

- [Claude Code GitHub Actions](./github-actions.md)
- [Code Review](./code-review.md)
