---
source: https://docs.grok.com/build/whats-new
---

# The new Grok Build CLI

The new Grok Build CLI combines the best of the two CLIs, the Grok CLI and the `agent` CLI. It keeps the Grok terminal interface and runs a new, improved version of Grok Build's agent harness underneath, with features like third-party models, agent messaging, dynamic workflows, Remote Control, and cloud send.

## Signature / Usage

Check whether you are on the unified CLI (a version starting with `2.` is the new CLI):

```bash
grok --version
```

Install the new CLI on macOS or Linux.

Adapted (not in the official docs): the official one-line installer pipes a remote script straight into a shell; split into download, inspect, run.

```bash
curl -fsSL https://x.ai/cli/unified/install.sh -o install.sh
less install.sh
bash install.sh
```

If you already use one of the two CLIs, update it instead:

| You use | Run |
| --- | --- |
| The legacy Grok CLI | `grok update --channel unified` |
| The legacy `agent` CLI | `cursor-agent update --channel grok` |

### Going back to an earlier version

For organization-managed teams, ask your admin instead.

| You got the new CLI by | Run |
| --- | --- |
| Updating the legacy Grok CLI | `grok update --legacy-stable` |
| Installing with the install script on macOS or Linux | Download the legacy script from `https://x.ai/cli/install.sh`, inspect it, run it, then run `grok update --legacy-stable` |
| Updating the legacy `agent` CLI | `cursor-agent update --channel cursor` |

If `grok update --legacy-stable` fails with `unexpected argument`, run `grok update --stable`.

## Notes

- The Remote Control page (https://docs.grok.com/build/features/remote-control) says sessions can be followed from the Grok Build app on iOS or Android; the release text below names only iOS as an example.
- Adapted (not in the official docs): the official table gives the script row as a one-line `curl ... | bash && grok update --legacy-stable` pipe; it is rewritten above as download, inspect, run.
- For organization-managed teams, an admin has to unify your plans first (per the official note).
- In each rollback case, your settings, sessions, and sign-ins stay on disk.
- Agent messaging: agents in one session can message each other while they work. The main agent can correct a subagent without stopping it, and subagents can pass each other what they found. Each message shows as a row in the transcript, and you can open a running subagent and send it a message yourself.
- Dynamic workflows: a workflow is a JavaScript module that runs many subagents in the background and returns one result. Save it as `.grok/workflows/<name>.js`, or in `~/.grok/workflows/` for every project, and start it with `/<name>`. `/workflow runs` shows each phase and its agents. When you start a Rhai workflow by name, Grok converts it to a `.js` file beside it and starts the new one.
- Remote Control: lets you follow and steer a session on this computer from another device, such as Grok Build for iOS. Commands, file edits, and tests still run on this computer. Run `/remote`, press `Enter` on the **Remote Control** row to turn it on, then approve each device you pair.
- Cloud send: hands the session you're in to a cloud agent, so the work carries on after you close the terminal. Type `&` on an empty prompt, add a message if you want one, and press `Enter`. From a shell, `grok cloud send -m "<task>"` starts a cloud agent with a new prompt. Both need a git repository with an `origin` remote. Grok pushes your local changes there on a new branch, including unpushed commits and uncommitted files, so check that none of them hold secrets.
- Third-party models: `/model` now lists third-party and open models next to Grok, depending on your plan. `/model example-large` moves the current session to Example Large (a placeholder name in the source), and the conversation carries over.
- Grok Build's subagents, workflows and plugins are its own; they are not the same as those of Claude Code, OpenAI Codex or OpenCode (see anthropic-claude-code-extend, openai-codex, opencode-usage).
- Source: https://docs.grok.com/build/whats-new (retrieved 2026-12-24; product naming re-checked against the source 2026-12-10)

## Related

- [Terminal UI overview](./overview.md)
- [Slash commands](./slash-commands.md)
- [Workflows](./workflows.md)
- [CLI reference](./cli-reference.md)
