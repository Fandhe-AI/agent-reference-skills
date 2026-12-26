# vercel ci

Enable or disable repositories for Vercel CI (Beta) and inspect, read logs of, search, or rerun CI runs.

## Signature / Usage

```bash
vercel ci ls
vercel ci inspect
vercel ci logs --failed
```

```bash
vercel ci enable
vercel ci enable --remote origin --scope your-team
vercel ci disable --remote upstream --scope your-team --non-interactive
vercel ci ls --all-branches --status failed
vercel ci inspect your_run_id_here --attempt 1
vercel ci logs --task 'web#test' --level error --level fatal
vercel ci grep "out of memory" --all-branches --status failed --runs 50
vercel ci rerun your_run_id_here --wait
```

```bash
vercel ci env list
vercel ci env add API_TOKEN
vercel ci env add API_URL --type config --value https://api.example.com
vercel ci env update API_TOKEN
vercel ci env remove your_variable_name_here
```

## Options / Props

### enable / disable

| Option | Description |
|--------|-------------|
| `--remote <NAME>` | Select an existing Git remote without the picker. Required with multiple remotes in non-interactive mode |
| `--json` | Print the repository settings and result as JSON (`disable` writes an `outcome` of `disabled` or `unchanged`) |

### ls (alias list)

| Option | Description |
|--------|-------------|
| `--git-branch <name>` | Runs for this branch. Defaults to the current branch. `--branch` is a deprecated alias |
| `--all-branches` | Runs across every branch. Can't combine with `--git-branch` or `--commit` |
| `--commit <sha>` | Filter by commit on the current or selected branch |
| `--status <status>` | `queued`, `running`, `succeeded`, `failed`, `canceled`, or `skipped` |
| `-n, --limit <number>` | Results per page. Default 20, max 100 |
| `--next <cursor>` | Next page, using a cursor from the previous response |

### inspect [run]

| Option | Description |
|--------|-------------|
| `--attempt <number>` | Specific attempt. Defaults to the latest |
| `--wait` | Wait up to 10 minutes for completion; exits `1` if the run fails or you cancel it. Stopping the wait doesn't cancel the run |

### logs [run]

| Option | Description |
|--------|-------------|
| `--failed` | Only failed tasks. Can't combine with `--follow` |
| `--task <name>` | Select a task such as `web#test`. Repeatable |
| `--level <level>` | Filter by log level. Repeatable |
| `--grep <text>` | Match text in log lines across the run, ignoring case |
| `--attempt <number>` | Specific attempt. Defaults to the latest |
| `-n, --limit <number>` | Maximum tasks. Default 10, max 25 |
| `--follow`, `-f` | Stream one task's logs. Requires one `--task`. JSON output uses JSON Lines |

### grep \<text\>

| Option | Description |
|--------|-------------|
| `--git-branch <name>` | Branch to search. Defaults to the current branch. `--branch` is a deprecated alias |
| `--all-branches` | Search every branch. Can't combine with `--git-branch` |
| `--status <status>` | Filter by the latest attempt's status |
| `--runs <number>` | Maximum recent runs to search. Default 20, max 50. The search may stop early; the CLI reports incomplete results |
| `--level <level>` | Same log levels as `logs`. Repeatable |

### env (Vercel CLI 68.3.0 or later)

| Command / option | Description |
|--------|-------------|
| `env list` (alias `ls`) | Variable names, types, and last-updated times; values are never shown |
| `env add <name>` | `--type secret` (default, write-only) or `--type config` (readable through the API) |
| `env update <name>` | Replace the value of an existing variable |
| `env remove <name>` (alias `rm`) | Removing makes it unavailable to future runs |
| `--value <value>` | `add`, `update`; `-` reads stdin; prompts when omitted |
| `--confirm-name <name>` | `remove`: approve without a prompt. `-y, --yes` is deprecated; agents can't approve removals with it |
| `--remote <name>` | All `env` subcommands; required with multiple remotes in non-interactive mode |
| `--json` | All `env` subcommands; non-interactive mode returns JSON automatically |

To let a task read a variable, declare it in `turbo.json`.

## Notes

- You need admin or write access to the repository for `enable`, and the sole remote is used even when it isn't named `origin` (`enable`, `disable`, `env`).
- Vercel CI is in Beta. Use Vercel CLI 64.3.1 or later. Run from a GitHub repository with an `origin` remote, or pass `--remote <NAME>` when enabling or disabling.
- `enable`: the repository must connect to a project on the selected team and to no projects on other teams. With one remote the CLI selects it; with several it prompts. Re-running leaves settings unchanged.
- `disable`: update Vercel CLI first; sign in with `vercel login` or pass `--token`. Non-interactive mode returns JSON automatically. Pass `--remote` for JSON or non-interactive use with multiple remotes.
- `inspect` and `logs` without a run ID use the current commit. `rerun [run]` starts a new attempt of a finished run; without an ID it selects a failed run for the current commit, and succeeded or skipped runs need an ID. `rerun --wait` waits up to 10 minutes and exits `1` if the new attempt fails.
- Log levels: `trace`, `debug`, `command`, `info`, `warn`, `error`, `systemError`, `fatal`.
- Every subcommand accepts `--json`; all except `env` also accept `--format json` (`-F json`) as a deprecated equivalent.
- Source: https://vercel.com/docs/cli/ci (fetched 2026-12-26)

## Related

- [global-options.md](./global-options.md)
- [login.md](./login.md)
