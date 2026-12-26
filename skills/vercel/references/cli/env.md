# vercel env

Manage environment variables in Vercel Projects: list, add, update, remove, pull to file, and run commands with env vars.

## Signature / Usage

```bash
vercel env list --environment [environment]
vercel env list --environment preview --git-branch [gitbranch]
vercel env add [name] --environment [environment]
vercel env add [name] --environment production,preview
vercel env add [name] --environment preview --git-branch [gitbranch]
vercel env update [name] --environment [environment]
vercel env update [name] --environment preview --git-branch [gitbranch]
vercel env remove [name] --environment [environment]
vercel env remove API_TOKEN --environment production --confirm-name API_TOKEN
vercel env set API_URL=https://api.example.com LOG_LEVEL=info --environment preview,development --type config
vercel env set --file .env.preview --environment preview --git-branch feature-x
vercel env pull [file]
vercel env pull --environment=preview --git-branch=feature-branch
vercel env pull .env.deployment --deployment dpl_xxx
vercel env run -- next dev
vercel env run -e production -- next build
vercel env run -e preview --git-branch feature-x -- next dev
```

## Options / Props

| Name | Description |
|------|-------------|
| `--environment` | `add`, `list`, `remove`, `update`, `pull`: target environment (`development`, `preview`, `production`, or a custom environment); `add` accepts a comma-separated list. Needs Vercel CLI 64.6.0 or later for `add`, `list`, `remove`, `update` |
| `-e, --environment` | `run`: environment to pull variables from, default `development`; accepts `development`, `preview`, `production`, or a custom environment name |
| `--git-branch` | Git branch for branch-specific variables. Only Preview variables can target a branch. Needs Vercel CLI 64.6.0 or later for `add`, `list`, `remove`, `update` |
| `--type config\|secret` | Store the variable as Config or Secret |
| `--sensitive` | Maps to `--type secret` |
| `--no-sensitive` | Maps to `--type config` (`add` only) |
| `--visibility` | Deprecated alias of `--type` |
| `--value` | Value to store (used in the official `add` examples) |
| `--deployment <ID>` | `pull`: pull the build variables of a specific deployment (`dpl_...`) directly; with `--project`, fails if the deployment does not belong to it. `--id` is a deprecated alias. Write to a separate file: pulling a different deployment drops local-only keys |
| `--json` | Structured output for `list`, `add`, `remove`, `set`. `list --json` includes readable variable values, so keep it out of public logs |
| `--guidance` | `add`, `list`: request suggestions for the next command |
| `--force` | `add`: overwrite existing env var of the same target without prompting |
| `--yes` | Skip confirmation when `pull` overwrites a file, accept default choices with `add`, or update with `update`. Deprecated for `remove` |
| `--confirm-name <NAME>` | `remove`: approve the removal by naming the variable; agents must pass it after a person approves |

## Notes

- Breaking change (docs `vercel env` last_updated 2026-08-24 per changelog "Environment variables now use Config and Secret types"): each variable is stored as Config or Secret, replacing the Sensitive toggle. Success output includes a `Type` line (`Config` or `Secret`)
- Default type per target:

| Target | Default type | Override |
|--------|--------------|----------|
| Production | `secret` | `--no-sensitive` or `--type config` |
| Preview | `secret` | `--no-sensitive` or `--type config` |
| Development | `config` | `--sensitive` or `--type secret` (Secrets are allowed in Development) |
| Custom environments | `secret` | `--no-sensitive` or `--type config` |

- `vercel env update` keeps the variable's current type by default; `--type secret` changes Config to Secret. To change Secret to Config, remove the variable and add it again with `--type config`
- Using `--sensitive` / `--no-sensitive` with a conflicting `--type` returns an error
- In an interactive terminal the CLI asks `Environment Variable type?` unless you pass a type flag, `--yes`, `--value`, or stdin. Variables with a public framework prefix such as `NEXT_PUBLIC_` are stored as Config
- Official examples: `vercel env add API_KEY --environment production --value "sk_live_..." --sensitive --yes` (Secret); `vercel env add API_URL --environment production --type config --yes` (Config); `vercel env add API_URL --environment production --value "https://api.example.com" --no-sensitive --yes` (Config)
- Values can come from stdin: `vercel env add [name] --environment [environment] < [file]`, or `cat ~/.npmrc | vercel env update NPM_RC --environment preview --yes` (`--yes` skips the update confirmation, which piped input cannot answer). Piping with `echo` saves the value in shell history, so it is not recommended for secrets
- `vercel env pull` exports to a file (default: `.env.local`, Development variables unless `--environment`); `vercel env run` injects without writing to disk
- For `vercel build` / `vercel dev`, use `vercel pull` instead
- The team policy "Enforce Sensitive Environment Variables" is deprecated and the CLI no longer enforces it locally; the replacement policy is "Separate Production Secret Values"
- `vercel env pull` records the team, project, environment, Git branch, and deployment in the target file. When the pull target file exists and these settings match, or the file has no record of a previous pull, the CLI merges into it: local-only variables are kept (CLI logs `Kept <KEYS> ...`), `VERCEL_OIDC_TOKEN` and the Vercel-managed analytics variables (`VERCEL_ANALYTICS_ID`, `VERCEL_SPEED_INSIGHTS_ID`, `VERCEL_WEB_ANALYTICS_ID`) are never preserved from the local file, and for Secrets whose values cannot be read the CLI keeps the real local value or writes a placeholder. According to the official page, if any of these settings change on the next pull, the CLI removes local-only keys and doesn't reuse local values for Secret variables that Vercel can't return (the 69.5.0 release note below differs for variables added by hand); use separate files for different environments or branches to keep those values
- The `--` separator is required for `vercel env run -- <command>`; flags after `--` are passed to your command
- Not confirmed in the current official page: the earlier positional forms (`env ls [environment] [gitbranch]`, `env add [name] [environment] [gitbranch]`, `env rm [name] [environment]`) and the `ls` / `rm` aliases; the official examples use `list` / `remove` with `--environment` and `--git-branch`
- `vercel env set` (Vercel CLI 69.0.0 or later) sets one or more variables in a single request. It takes `NAME=VALUE` arguments or `--file <PATH>` (`-` for stdin), requires `-e, --environment` (repeat or comma-separate), and accepts `--force`, `--git-branch` (only when Preview is the sole environment), `--type`, `-p, --project`, `--json`. Without `--type`, names with a public prefix or a Development-only target are stored as `config`, others as `secret`. Read secrets from a file to keep them out of shell history
- Release notes (vercel@69.0.0): `env ls`, `rm`, `pull`, and `update` now stop when `--scope` selects a team that does not own the project of the linked directory or of `VERCEL_ORG_ID` / `VERCEL_PROJECT_ID`, as `env add` and `env run` already did (before, they ignored `--scope` and read or changed the linked project's variables). `--scope` wins over the directory: the commands report `missing_project` and ask for `--project`. A `--scope` that disagrees with the two variables, or a `scope` in `vercel.json` that disagrees with the link, reports `target_conflict`.
- Release notes (vercel@69.5.0): `env pull` keeps variables added by hand to an env file such as `.env.local` when the pull is for a different project, environment, Git branch, or deployment. A file written by an earlier CLI version has no list of pulled names, so every variable already in it counts as pulled and a pull for a different context removes it; only variables added after the first pull with this version are kept. `.vercel/.env.<environment>.local` of `vercel pull` keeps the earlier behavior. This differs from the official `vercel env` page, which says a change of context removes local-only keys.
- Release notes (vercel@69.8.0): when `vercel env add` reports a duplicate, the CLI guides you to check the existing Environment Variable scopes before updating a value.
- Release notes (vercel@69.9.0): `env add` and `env update` read piped stdin to the end, so multiline values such as PEM keys are no longer cut off after the first chunk. Input stops at 1 MiB, and the read fails if stdin stays open with no new input for 5 seconds, so a partial value is never saved. `env update --value` now ignores piped stdin, as `env add` does (before, piped stdin won over `--value`).
- Release notes (vercel@69.9.0): `env pull` warns when a project pull writes a `VERCEL_OIDC_TOKEN` for an environment other than Development. That token is always a Development token, so it can't reach that environment's resources.
- Source: https://vercel.com/docs/cli/env (fetched 2026-12-26)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [pull.md](./pull.md)
- [dev.md](./dev.md)
- [build.md](./build.md)
