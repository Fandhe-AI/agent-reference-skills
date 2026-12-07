---
source: https://docs.grok.com/build/features/cloud-send
---

# Cloud send

Cloud send hands the session you have open to a cloud agent, so the work carries on after you close the terminal. The agent starts with a copy of your conversation and your code, including uncommitted work. It needs Grok Build 2.0 or later: `grok --version` shows a version that starts with `2.`.

## Signature / Usage

`grok cloud send` starts a cloud agent without opening the TUI. Run it inside the repository:

```bash
# A new agent, from a message
grok cloud send -m "Fix the flaky checkout test"

# A saved session, with a message
grok cloud send --session <session-id> -m "Open the pull request"
```

## Options / Props

| Flag | What it does |
| ---- | ------------ |
| `-m`, `--message <text>` | The agent's first message. Required without `--session` |
| `--session <id>` | The session to send, by the ID `grok --resume` uses |
| `--model <name>` | The agent's model. Defaults to the session's, then your default model |
| `--push` | Push the current branch first if `origin` doesn't have it |

## Notes

- It refuses a detached HEAD, and a branch that isn't on `origin` unless you pass `--push`.
- This page covers sending from the Terminal UI. Where the work runs is covered by Cloud Agents in the Agents Window docs.
- Before you send: work in a git repository with an `origin` remote and at least one commit; connect source control for that repository on your Grok Build account so the cloud agent can clone it; finish or abort any merge, rebase, cherry-pick, or revert and resolve conflicts; wait for the running turn, and any subagents or side questions, to finish.
- Sending from the TUI: type `&` on an empty prompt (the border label reads `Send to cloud agent`), type what the agent should do next or leave it blank to continue the current task, then press `Enter`. To go back to a normal prompt without sending, clear the message and press `Backspace` or `Esc`.
- What the cloud agent receives: the conversation (as is, including contents of files the session read) and the session's model. If that model isn't available to cloud agents, the agent starts on your account's default model and the TUI says so. Images in your message aren't sent.
- Code comes from `origin`, not your computer. If your checkout matches your branch on `origin`, nothing is pushed. Otherwise unpushed commits, uncommitted changes, and untracked files are pushed to a new temporary branch on `origin`, and the agent starts from that.
- Your branch, staged changes, and files don't change. Commit hooks and commit signing don't run; the repository's pre-push hook does.
- The temporary branch leaves out files git ignores, and uncommitted files whose names match a fixed list of credential files, such as `.env`, `.env.local`, `*.pem`, `*.key`, and `.npmrc`, and anything under `.ssh/` or `.aws/`. Any other file that holds a secret is pushed, so add it to `.gitignore` before you send, and unstage it with `git restore --staged <file>` if you've run `git add` on it. A file you've already committed is sent whatever its name, edits included, and `.gitignore` doesn't change that.
- Stopping a send: press `Esc` or `Ctrl+C`. Grok deletes the temporary branch if it pushed one and puts your message back in the prompt. If you stop too late, the agent starts anyway and the TUI shows its link.
- After the agent starts, the TUI quits and prints a link to the agent's page and the temporary branch name if one was pushed. Prompts submitted during the send are printed as `Not sent:` lines. Follow the agent in the Grok Build web app, or run `grok cloud list --format text` to see your cloud agents with status and branch; `grok cloud get <id> --format text` adds the pull request link.
- The local session isn't changed; open it again with `grok --resume`. The temporary branch stays on `origin`; delete it with `git push origin --delete <branch>` when you're done.
- Troubleshooting: a send that can't begin says what's missing and keeps your message in the prompt. A later failure writes its reason in the session after `Couldn't send to cloud:`. `couldn't push the cloud agent's branch: …` is followed by git's own output; check that you can push to `origin`. After `Failed to start the cloud agent, though it may have been created; …`, run `grok cloud list --format text` before sending again so you don't start a second agent. If `&` types an ordinary `&` on an empty prompt, cloud agents are turned off; run `grok cloud list --format text`, whose reply names the setting.
- Grok Build's cloud send is a separate product feature from Claude Code (anthropic-claude-code-* skills), OpenAI Codex cloud (openai-codex skill), and OpenCode (opencode-usage skill).
- Source: https://docs.grok.com/build/features/cloud-send (retrieved 2026-12-07)

## Related

- [Sessions](./sessions.md)
- [Worktrees](./worktrees.md)
- [Remote control](./remote-control.md)
