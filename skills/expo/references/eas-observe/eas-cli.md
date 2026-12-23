---
source: https://docs.expo.dev/eas/observe/eas-cli/
---

# Expo Observe: EAS CLI and AI agents

Everything in the dashboard is available from the terminal with `eas observe` commands, and to AI agents through the Expo MCP Server or the CLI.

## Signature / Usage

Log in with `eas login`. Commands read the project ID from the app config, or take `--project-id`:

```sh
eas observe:metrics-summary --project-id <project-id>
```

### Metrics, routes, and sessions

```sh
# All metrics, last 60 days, both platforms
eas observe:metrics-summary

# One metric, last 14 days, iOS only
eas observe:metrics-summary --metric tti --days 14 --platform ios

# Several metrics, each in its own table
eas observe:metrics-summary --metric tti --metric cold_launch

# Choose which statistics to display
eas observe:metrics-summary --metric tti --stat median --stat p90
```

```sh
# Slowest time to interactive this week
eas observe:metrics tti --sort slowest --days 7 --limit 20

# Samples from one release
eas observe:metrics tti --app-version 1.2.0

# Next page of results
eas observe:metrics tti --after <cursor>
```

```sh
# Inspect a known session
eas observe:session <session-id>

# Pick a session from the slowest time to interactive events
eas observe:session --event-name tti --sort slowest --days 7
```

### Errors and feedback

```sh
# Fatal errors from the last 7 days
eas observe:errors --severity fatal --days 7

# Occurrences of one error, with stack traces
eas observe:errors --fingerprint <fingerprint>
```

```sh
# Feedback IDs with report counts and average ratings
eas observe:feedback --days 7

# Reports of one feedback ID
eas observe:feedback checkout

# Reports with a message and a rating of 1 on a 1 to 5 scale
eas observe:feedback checkout --has-message --rating 1 --rating-scale 1-5

# New reports across all feedback IDs
eas observe:feedback --status new
```

> **Warning**: `observe:feedback:set-status` changes shared data on the report (`new` also clears the notes and who set the previous status). It needs the Developer role or above and a user login; verify on a test report first.

```sh
# Mark a report as done, with notes
eas observe:feedback:set-status <report-id> done --notes "Fixed in 1.2.0"

# Move a report back to new
eas observe:feedback:set-status <report-id> new
```

### AI agents

```sh
claude plugin install expo@claude-plugins-official
```

```sh
codex plugin add expo2@openai-curated-remote
```

```sh
npx skills add expo/skills
```

## Options / Props

| Command | Shows |
| --- | --- |
| `observe:metrics-summary` | Aggregates per app version (`--metric`, `--stat min\|median\|max\|average\|p80\|p90\|p99\|eventCount`) |
| `observe:metrics <metric>` | Samples (`--sort oldest\|newest\|slowest\|fastest`, `--limit` up to 100) |
| `observe:routes` | Navigation metrics by route (`--metric nav_cold_ttr\|nav_warm_ttr\|nav_tti`, `--route-name`, `--limit` up to 200) |
| `observe:session [id]` | One session's timeline (or pick with `--event-name`, `--sort`) |
| `observe:events [name]` | User-defined and SDK events (`--all-events`, `--session-id`) |
| `observe:errors` | Errors grouped by fingerprint (`--severity fatal\|error`, `--fingerprint`) |
| `observe:feedback` | Feedback per ID, or reports with `--all-reports` or a report filter |
| `observe:feedback:view <id>` | One feedback report |
| `observe:feedback:set-status <id> <status>` | Set `new`, `reviewed`, or `done` (`--notes`) |
| `observe:event <id>` | One metric, event, or error |
| `observe:versions` | App versions, builds, and updates |

Common flags: `--platform android\|ios`, `--days`, `--start` / `--end`, `--environment`, `--project-id`, `--json` (implies `--non-interactive`), `--app-version`, `--build-number`, `--update-id`, `--after <cursor>`. Default range: last 60 days.

Startup metric names: `tti`, `ttr`, `cold_launch`, `warm_launch`, `bundle_load`, `update_download`. Navigation names (SDK 56+): `nav_cold_ttr`, `nav_warm_ttr`, `nav_tti`.

### Example prompts

```text Investigate a slow launch
TTI on iOS got slower in 2.4.0. Find the slowest samples, tell me whether the
cause looks like code or conditions, and show me one session that explains it.
```

## Notes

- Except `observe:feedback:set-status`, the commands only read and need the Runner role. In other CI services, use a robot user's token in `EXPO_TOKEN` (never commit it).
- `observe:feedback*` needs EAS CLI 28.5.0 or later. Some data depends on the plan.
- The Expo MCP Server tools are read-only, sign in with OAuth at `https://mcp.expo.dev/mcp`, count toward Expo MCP Server usage, and have no tool that lists errors. Review third-party plugins and skills before installing them.
- Source: https://docs.expo.dev/eas/observe/eas-cli/ (docs/pages/eas/observe/eas-cli.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/observe/ai-agents/ (docs/pages/eas/observe/ai-agents.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Feedback](./feedback.md)
- [EAS CLI reference](../eas-submit-workflows/eas-cli.md)
