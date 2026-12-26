# vercel alerts

List recent alerts for a linked project, a specific project, or an entire team. Supports AI investigation summaries, acknowledge / mute, and audit log export.

## Signature / Usage

```bash
vercel alerts
vercel alerts --all
vercel alerts --type usage_anomaly --since 2026-03-01T00:00:00.000Z
vercel alerts inspect <groupId>
vercel alerts --view acknowledged
vercel alerts --view muted --json
vercel alerts --limit 25
vercel alerts acknowledge <group>
vercel alerts unacknowledge <group>
vercel alerts mute <group>
vercel alerts unmute <group>
vercel alerts audit-log export ag_abc123 --scope my-team --output ./audit-log.csv
```

## Options / Props

| Name | Shorthand | Description |
|------|-----------|-------------|
| `--project` | `-p` | Filter by project name or ID; overrides linked project |
| `--all` | `-a` | Show team-wide alerts; cannot combine with `--project` |
| `--type` | | Filter by alert type (repeatable or comma-separated: `usage_anomaly`, `error_anomaly`, `custom_alert`) |
| `--ai` | | Print AI investigation summaries instead of table output |
| `--since` | `-s` | Start of time range: ISO 8601 or relative duration (`1h`, `7d`, counted back from now). Default: last 24 hours (three months with `--view`) |
| `--until` | `-u` | End of time range (same formats as `--since`); `--since` must be earlier |
| `--limit` | `-n` | Max alert groups to return (1–100) |
| `--view` | | `acknowledged` or `muted` lists groups in that state (last three months by default; no `--ai`) |
| `--next` | | Cursor for the next page; use the same `--view` |
| `--json` | | Print JSON for scripting (returns a `groups` array) |

`inspect <groupId>`: `--json`, `-p, --project`, `-a, --all` (team-wide scope).

### acknowledge / unacknowledge, mute / unmute

`acknowledge` marks a group as acknowledged (notifications continue); `unacknowledge` clears it. Both accept `--json`. `mute` suppresses matching detections across the project, including in other groups; running it shows a preview. `unmute` removes the mute rules.

| Option | Commands | Description |
|--------|----------|-------------|
| `--duration <duration>` | `mute` | `1m` to `365d` or `forever`; default `24h` |
| `--detection <detection>` | `mute` | Mute one detection pattern (default: all patterns of the group) |
| `--confirm-name <group>` | `mute`, `unmute` | Confirm the group ID after reviewing the preview |
| `--effects-digest <digest>` | `mute`, `unmute` | Agents must pass the digest from the preview after a person approves; if effects change, get approval again |
| `--json` | all four | Structured output |

### audit-log export \<group\>

Exports a group's audit log as CSV (Enterprise team, user with access to alert and audit logs). Vercel emails a download link when the export finishes.

| Option | Description |
|--------|-------------|
| `-o, --output <path>` | File, directory, or `-` for stdout. Required unless `--no-wait` |
| `--force` | Replace the specified file (needs a file path) |
| `--no-wait` | Return the export ID without downloading (omit `--output` and `--force`) |
| `--timeout <duration>` | Wait up to 3 minutes by default, at most 24 hours; the export continues after a timeout |
| `--json` | Export details as JSON; incompatible with `--output -` |

### rules (deprecated)

The official page maps `rules` 1:1 to `vercel monitors` (`rules ls` to `monitors ls`, `schema` to `schema`, `create` to `monitors add`, `inspect` to `inspect`, `rm` to `monitors remove`, `update` to `update`) with the same options and request bodies, but JSON output keys differ. They keep working. The table below documents the previous page content.

`rules` subcommands:

| Subcommand | Alias | Options | Description |
|------------|-------|---------|-------------|
| `rules ls` | `list` | `-p, --project`, `-a, --all`, `--type` (repeatable / comma-separated), `--format` | List alert rules for a project (default linked) or the whole team |
| `rules schema` | | `--type`, `--format` | Show rule types, request fields, constraints, examples |
| `rules create` | `add` | `--body <file>`, `-p, --project`, `-a, --all` (built-in rule for every project), `--format` | Create a rule from a JSON body file; body must set `type` (e.g. `built-in`) |
| `rules inspect <ruleId>` | `get` | `--format` | Show one rule |
| `rules update <ruleId>` | `patch` | `--body <file>`, `-p, --project`, `-a, --all`, `--format` | Patch a rule or change its project scope |
| `rules rm <ruleId>` | `remove`, `delete` | `--confirm-name <ruleId>`, `-y, --yes` (deprecated; agents cannot use it), `--format` | Delete a rule; use `vercel monitors remove` instead |

## Notes

- Default scope: linked project from the last 24 hours
- `--all` requires team context
- Rule IDs (e.g. `ar_abc123`) are returned by `rules create` and shown by `rules ls`. `rules ls` retrieves every page; JSON output is `{ "rules": [...] }` (`rules schema`: `{ "schemaVersion", "ruleTypes" }`; `create` / `inspect` / `update`: `{ "rule": {...} }`; `rm`: `{ "ok": true, "ruleId", "deleted": true }`)
- Rule scope on create: set `ruleScope` in the body, or pass `--project`, or `--all` (built-in rules); do not combine `ruleScope` with `--project` / `--all`. A linked project does not supply the scope automatically
- Migration of saved rule bodies: the `alertTypes` field is rejected. Use top-level `type` and (built-in) `triggers`; `projectId` becomes `ruleScope` / `--project` / `--all`; `autosubscribeOwnersInKnock` becomes `notificationSettings.enableTeamOwnerNotifications`. Built-in filters use the schema's syntax, e.g. `statusGroup:5xx` instead of the previous OData expression
- `rules ls --type built-in` lists built-in rules; legacy trigger types such as `usage_anomaly` and `error_anomaly` are still accepted for compatibility
- The official page documents `--json` (list and `inspect`); the `--format` flag in the table above applies to the previous docs revision of the `rules` subcommands
- Release notes (vercel@68.2.0): `vercel alerts --view acknowledged` and `vercel alerts --view muted` list acknowledged and muted alert groups, and `vercel alerts acknowledge`, `unacknowledge`, `mute`, and `unmute` change them. Pagination time bounds stay stable across pages, linked-project list defaults are preserved, and remote terminal text is sanitized. Partial mute failures are reported without claiming completion. `inspect` JSON preserves the legacy group fields and adds current actions separately. Mute-rule changes preview their project-wide effects and require approval before any writes; timed mutes start after approval so time spent at the prompt does not invalidate short durations; mute approvals are bound to the affected patterns and rules, not to repeated detections, ordering, or display-only updates (an actual mutation change requires reapproval). Extending an existing mute preserves the approved group revision before creating group-wide mutes, so newly arriving patterns still require approval. Help examples use the API's `ag_` group ID prefix.
- Release notes (vercel@68.7.0): `vercel monitors remove` takes `--confirm-name <ID>` in place of `--yes`, and the deprecated `vercel alerts rules remove` gets the same approval. Agents can no longer remove a monitor with `--yes`; without `--confirm-name` they get `confirmation_required` (exit 2) with the preview in `data.effects`. People and scripts keep today's exit codes, and `--yes` still works for them with a deprecation warning until the next major (with `--json` the warning goes in the result's `warnings`). Use `vercel monitors remove` (see [monitors.md](./monitors.md)), because the `alerts rules` commands are deprecated
- Release notes (vercel@68.1.0): `vercel monitors add` and `vercel monitors update` accept `--file <PATH>` and inline JSON `--data <JSON>` (with `-` for stdin), keeping `--body <PATH>` as a hidden deprecated alias. The release note names only the monitors commands; it does not say whether the deprecated `alerts rules create` / `update` gained the same options
- Source: https://vercel.com/docs/cli/alerts (fetched 2026-12-26)
- Source: https://vercel.com/docs/cli/monitors (`remove`, fetched 2026-12-24)

## Related

- [activity.md](./activity.md)
