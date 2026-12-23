---
source: https://docs.grok.com/build/agents-window/origin/cli/reference/commands
---

# Origin CLI

Create repositories, open and merge pull requests, and manage stacks on Origin (early beta) with the `origin` CLI.

## Signature / Usage

Install and sign in first (see install-update.md and auth-login.md in this directory).

### Create and delete repositories

```bash
origin repo create my-project
```

`origin repo create` without a slash creates the repository in your account's namespace.

> **Warning**: `origin repo delete` deletes a repository and always takes the full `org/name`. `-y, --yes` skips the confirmation prompt and is required in a non-interactive shell.

```bash
origin repo delete acme/my-project
```

### Other repository commands

```text
origin repo list
origin repo view acme/checkout
origin repo rename checkout-api
origin repo edit --visibility private
origin repo clone acme/checkout
origin repo doctor
origin repo create-mirrored acme/checkout
origin repo from-github acme/checkout
origin repo mirror status
origin repo access list
```

### Target a repository

Most commands infer the repository from the `origin` git remote. Override it with `-R, --repo` in `org/name` format, or set `ORIGIN_REPO`:

```bash
origin pr list -R acme/checkout
```

### Pull requests

```bash
origin pr view 13        # pull request 13
origin pr view my-branch # pull request for my-branch
origin pr view           # pull request for the current branch
```

```text
origin pr create -t "Fix CI"
origin pr list
origin pr status
origin pr diff
origin pr checks
origin pr requirements
origin pr watch
origin pr checkout 13
origin pr edit -t "New title"
origin pr ready
origin pr review --approve
origin pr review dismiss <review-id> -m "Fixed in the latest version"
origin pr comment -b "LGTM"
origin pr reviewer search ada
origin pr thread list
origin pr refresh
```

Search across repositories (name the organization with `org:` or the repository with `repo:`):

```bash
origin pr search 'org:acme author:@me is:open'
origin pr list --search 'org:acme author:@me is:merged merged:>=2026-08-01' -L 200 --json number,title,repo,url
```

Limit a diff to some paths by listing them after `--`:

```bash
origin pr diff 123 -- src/ '*.md'
```

> **Warning**: `origin pr merge` merges now unless you pass `--auto`. Merging a pull request in a stack lands every open pull request from the stack root through it in one commit. `--bypass-rules` merges through your ruleset bypass.

```text
origin pr merge
origin pr close
origin pr reopen
```

`origin pr checks` exits `0` when every check passed, `1` when a check failed or there are no checks, and `8` while checks are pending.

Scripts that gate on "all threads resolved":

```text
origin pr thread list --unresolved --json id | jq length
```

### Stacks

```bash
origin pr create --stack-on 122 --title "Add widget colors" --body-file body.md
origin pr edit 123 --stack-on 122
origin stack view
```

Keep a stack current before you push to a branch in it:

```bash
origin stack get
origin stack restack
origin stack push
```

```text
origin stack sync
origin stack restack-remote
origin stack restack --dry-run
origin stack move --onto main
origin stack track --onto add-sizes
origin stack freeze add-sizes
origin stack up
origin stack down
origin stack top
origin stack bottom
```

> **Warning**: `origin pr edit --clear-stack` removes a pull request's stack parent. Don't use it after a parent merges, because it splits the stack. `origin stack delete -f` deletes even when work could be lost.

```text
origin stack delete add-sizes
origin stack delete-branch 122
```

### Labels, rulesets, and namespaces

```text
origin label list
origin label create bug -c d73a4a
origin label edit bug -n defect
origin ruleset list
origin ruleset create --input ruleset.json
origin ruleset update <id> --enforcement active
origin ruleset import --from-github rules.json
origin namespace access list acme
origin namespace access set acme --user dana@acme.com --role Admin
```

> **Warning**: these commands delete a label, a ruleset, or a repository mirror connection (`detach` permanently disconnects a repository from GitHub). Each asks for confirmation unless you pass `-y, --yes`.

```text
origin label delete defect
origin ruleset delete <id>
origin repo mirror detach
```

### Apps, SSH keys, and raw API requests

```text
origin app list
origin app create --name ci-bot --generate-key ci-bot.pem
origin app webhook ping
origin ssh-key add ~/.ssh/id_ed25519.pub -t work-laptop
origin ssh-key list
origin api /repos/{owner}/{repo}
```

### Agent guide, completion, config, and help

```text
origin agent prompt
origin agent setup
origin config get-channel
```

```bash
origin completion >> ~/.zshrc
```

```bash
origin --help
origin repo --help
origin repo create --help
```

```bash
origin pr --help
origin pr create --help
origin pr thread --help
```

## Notes

- Source: https://docs.grok.com/build/agents-window/origin/cli/reference/commands (retrieved 2026-12-24)
- Source: https://docs.grok.com/build/agents-window/origin/cli/reference/pull-requests (retrieved 2026-12-24)
- Source: https://docs.grok.com/build/agents-window/origin/cli/reference/stacks (retrieved 2026-12-24)
- Source: https://docs.grok.com/build/agents-window/origin/cli (retrieved 2026-12-24)
- Origin is currently released in early beta. The Origin CLI (`origin`) is separate from `grok`, the Grok Build TUI.
- Origin never rebases a branch for you. `origin stack restack` rebases onto your local trunk, so run `origin stack get` or `origin stack sync` first.
- Stack commands exit `2` when they refuse and change nothing, for example on a dirty working tree.
- Environment variables: `CURSOR_AUTH_TOKEN`, `CURSOR_API_KEY`, `CURSOR_ORIGIN_ENDPOINT`, `ORIGIN_REPO`, `NO_COLOR`.
- `origin agent setup` installs a skill that tells your coding agent to read `origin agent prompt`. This is Origin's own skill installer, not a Claude Code, OpenAI Codex or OpenCode feature (see the anthropic-claude-code-extend, openai-codex and opencode-usage skills).

## Related

- [Origin CLI install](../references/origin/cli-install.md)
- [Origin CLI commands](../references/origin/cli-commands.md)
- [Origin pull request commands](../references/origin/cli-pull-requests.md)
- [Origin stack commands](../references/origin/cli-stacks.md)
