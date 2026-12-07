---
source: https://antigravity.google/docs/cli/conversations#listing-cleaning-and-compacting-saved-conversations
---

# agy conversations (list, clean, compact)

List, clean, or compact saved conversations from your shell without launching the TUI.

## Signature / Usage

```bash
agy conversations <subcommand> [flags] [args]
```

Run `agy conversations --help` (or `agy conversations <subcommand> --help`) for subcommands (`list`, `clean`, `compact`).

```bash
# List the 20 largest saved conversations (default)
agy conversations list

# Sort by oldest first and show up to 50 rows
agy conversations list --sort age --limit 50

# Show all saved conversations without truncation
agy conversations list --limit 0
```

```bash
# Preview conversations older than 30 days without modifying disk
agy conversations clean --older-than 30d --dry-run

# Delete conversations older than 30 days while keeping the 10 most recent
agy conversations clean --older-than 30d --keep-recent 10

# Preview conversation trees using at least 100MB on disk
agy conversations clean --min-size 100MB --dry-run

# Delete specific conversations by full ID or unambiguous prefix
agy conversations clean 0f6f107f-c720-4c9a-8e12-7d4b1f9a2c08

# Delete non-interactively in a script
agy conversations clean --older-than 30d --yes
```

```bash
# Preview idle conversations >= 10 MB eligible for compaction
agy conversations compact --dry-run

# Compact eligible idle conversations (keeps originals as backups)
agy conversations compact

# Compact specific conversations by full ID or unambiguous prefix
agy conversations compact 0f6f107f-c720-4c9a-8e12-7d4b1f9a2c08

# Restore a conversation from its pre-compact backup
agy conversations compact --undo 0f6f107f-c720-4c9a-8e12-7d4b1f9a2c08

# Delete all pre-compact backups to permanently free disk space
agy conversations compact --delete-backups

# Delete a specific backup non-interactively
agy conversations compact --delete-backups 0f6f107f-c720-4c9a-8e12-7d4b1f9a2c08 --yes
```

## Options / Props

### list

| Flag | Default | Description |
| --- | --- | --- |
| **`--sort`** | `size` | Sort order: `size` (largest first, with ties broken by most recently modified) or `age` (oldest first). |
| **`--limit`** | `20` | Maximum number of conversations to display. Pass `0` to show all saved conversations. |

### clean

| Flag / Argument | Default | Description |
| --- | --- | --- |
| **`--older-than`** `<duration>` | — | Match conversations older than the specified duration (for example, `30d`, `2w`, `24h`). Supports `d` (days), `w` (weeks), and standard duration units (`h`, `m`, `s`). Evaluated against the latest modification time across a main conversation and its subagents. |
| **`--keep-recent`** `<N>` | `0` | Always keep the `<N>` most recently modified main conversations (and their subagents), even if they match other filters. |
| **`--min-size`** `<size>` | — | Match conversations whose combined on-disk footprint is at least this size (for example, `50MB`, `500KB`, `1GB`, `1.5GB`; supports `B`, `KB`/`KiB`, `MB`/`MiB`, `GB`/`GiB` in base-1024 units). Evaluated against the total size of a main conversation and all of its descendant subagents. |
| **`[id...]`** | — | One or more full conversation IDs (from `agy conversations list`) or unambiguous ID prefixes. If a prefix matches multiple conversations, pass a longer prefix. Cannot be combined with rule filters. |
| **`--dry-run`** | `false` | Preview matched conversations and active skips without deleting or modifying any files on disk. |
| **`--yes`**, **`-y`** | `false` | Skip the interactive `[y/N]` confirmation prompt. Required when running non-interactive commands unless `--dry-run` is set. |

### compact

| Flag / Argument | Default | Description |
| --- | --- | --- |
| **`[id...]`** | — | Optional full conversation IDs or unambiguous prefixes. For compaction, targets only these conversations (ignoring the 10 MB threshold). Required with `--undo`; optional with `--delete-backups` (omit to delete all backups). |
| **`--dry-run`** | `false` | Preview matched conversations or backups without modifying disk. |
| **`--undo`** | `false` | Restore the specified conversation IDs from their pre-compact backups. Mutually exclusive with `--delete-backups`. |
| **`--delete-backups`** | `false` | Permanently delete pre-compact backups (all backups, or only the specified IDs) so disk space is freed. Once deleted, compaction cannot be undone. Mutually exclusive with `--undo`. |
| **`--yes`**, **`-y`** | `false` | Skip the interactive `[y/N]` confirmation prompt. Required when running non-interactive commands unless `--dry-run` is set. |

## Notes

- `list` reports ID (usable with `agy -r <id>` or `agy --conversation <id>`), on-disk SIZE (including write-ahead log files), last MODIFIED, STATUS (`active` if open in another Antigravity CLI or App process, otherwise `idle`), and TITLE. It is strictly read-only. If pre-compact backups exist it also prints backup count, size, directory, and undo/delete commands.
- `clean` requires at least one rule filter (`--older-than`, `--keep-recent`, `--min-size`) or one or more conversation IDs; IDs cannot be combined with rule filters. Rule filters evaluate each main conversation together with all descendant subagents as one subtree; subtrees are removed bottom-up (subagents first). A tree preview is printed before deleting or with `--dry-run`.
- `compact` differs from the in-session `/compact` (which summarizes prompt context): it deduplicates repeated metadata and reclaims free database pages offline. Without IDs it selects idle SQLite conversations at least 10 MB on disk, not modified in the last 10 minutes, not open in another process, and without an existing pre-compact backup. With explicit IDs the 10 MB threshold is ignored but the other checks still apply.
- Compaction never edits the original in place: it writes a deduplicated, vacuumed copy, skips conversations whose copy is not smaller or whose source changed mid-run, preserves the original modification timestamp, swaps the copy in, and moves the original to `conversations_precompact/` inside your app data directory.
- Caution: `--undo` replaces the compacted database with the original snapshot; turns added after compaction are discarded.
- Safety: `clean` and `compact` skip conversations open in another Antigravity CLI or App process (for `clean`, an active member skips the whole subtree). Deleting a conversation with `clean` also removes its pre-compact backup. Artifact files (implementation plans, walkthroughs) are preserved. Non-interactive shells refuse to modify files unless `--yes` (`-y`) or `--dry-run` is passed. Run with `--dry-run` first.
- Available on: Antigravity CLI.
- Source: https://antigravity.google/docs/cli/conversations (retrieved 2026-12-07)

## Related

- [conversations.md](./conversations.md)
- [command-compact.md](./command-compact.md)
