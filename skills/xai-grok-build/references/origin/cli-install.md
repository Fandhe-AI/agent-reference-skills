---
source: https://docs.grok.com/build/agents-window/origin/cli
---

# Install the Origin CLI

The Origin CLI (`origin`) installs, signs in, and manages Origin repositories from the terminal. It is separate from `grok`, the Grok Build TUI.

## Signature / Usage

Install on macOS, Linux and Windows (WSL):

Adapted (not in the official docs): the official one-line `curl ... | sh` is split into download, inspect, run.

```bash
curl -fsSL https://downloads.cursor.com/origin/install.sh -o origin-install.sh
less origin-install.sh
sh origin-install.sh
```

The installer puts the binary at `~/.local/bin/origin`. If your shell says `command not found: origin`, add that directory to your `PATH`.

For zsh:

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

For bash:

```bash
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

Windows (PowerShell, native Windows, not WSL):

Adapted (not in the official docs): the official one-line `irm ... | iex` is split into download, inspect, run.

```powershell
irm https://downloads.cursor.com/origin/install.ps1 -OutFile origin-install.ps1
Get-Content origin-install.ps1
.\origin-install.ps1
```

The installer puts `origin.exe` in `%LOCALAPPDATA%\cursor\bin` and adds that directory to your user `PATH`. Open a new terminal to pick it up.

Verify and sign in:

```bash
origin --version
```

```bash
origin auth login
```

Complete the browser flow with the Grok Build account that has Origin access. Signing in also sets up the git credential helper, so `git push` and `git pull` against Origin remotes work without further setup.

Manage repositories:

```bash
origin repo create my-project
origin repo delete acme/my-project
```

`origin repo create` without a slash creates the repository in your account's namespace. `origin repo delete` always takes the full `org/name`.

Update:

```bash
origin update
```

## Notes

- Origin is currently released in early beta.
- Grok Build agents can drive the same commands. Ask the agent to store a project on Origin and it can install the CLI, sign in, create the repo, set the remote, and push. To teach another coding agent the CLI, run `origin agent setup`. It installs a skill that tells the agent to read `origin agent prompt`, a usage guide written for your installed version.
- The `origin agent setup` skill is an agent-instruction file for Origin; it is not related to Claude Code Agent Skills (anthropic-claude-code-extend) or OpenAI Codex skills (openai-codex) beyond targeting those agents as install harnesses.
- Source: https://docs.grok.com/build/agents-window/origin/cli (retrieved 2026-12-07)
- Adapted from the official docs: the piped one-line installers (`curl ... | bash` / `curl ... | sh` / `irm ... | iex`) are split into download, inspect, run so the script can be reviewed before it executes.

## Related

- [Commands](./cli-commands.md)
- [Pull request commands](./cli-pull-requests.md)
- [Stack commands](./cli-stacks.md)
- [Create a repository](./create-repository.md)
- [Clone, push & pull](./git.md)
