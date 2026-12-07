---
source: https://geminicli.com/docs/extensions
---

# Gemini CLI extensions overview

Gemini CLI extensions package prompts, MCP servers, custom commands, themes, hooks, sub-agents, and agent skills into a shareable, installable format.

## Signature / Usage

Adapted (not in the official docs): the fence language is changed from bash to text because these lines are typed into the interactive Gemini CLI session, not a shell.

```text
/extensions list
```

```bash
gemini extensions list
```

```bash
gemini extensions install https://github.com/gemini-cli-extensions/workspace
```

## Notes

- Use the interactive `/extensions` command to verify installed extensions and their status; `gemini extensions` is the terminal command group.
- Install an extension by providing its GitHub repository URL. Advanced options: see [extension-manage-commands.md](./extension-manage-commands.md).
- Paths: users who want to use extensions manage and install them; builders create from a template, follow best practices, and publish to the gallery (https://geminicli.com/extensions/browse/).
- Gemini CLI extensions are a Gemini CLI mechanism and are a different product from Claude Code plugins (anthropic-claude-code-extend), OpenAI Codex plugins (openai-codex), OpenCode plugins (opencode-usage), and Google Antigravity features of similar name.
- Adapted from the official docs: the fence language of the in-session slash command / `@` prompt examples on this page is changed from `bash` to `text` because they are typed into the interactive Gemini CLI session, not a shell.
- Source: https://geminicli.com/docs/extensions (v0.72.1, retrieved 2026-12-07)

## Related

- [extension-manage-commands.md](./extension-manage-commands.md)
- [writing-extensions.md](./writing-extensions.md)
- [extension-best-practices.md](./extension-best-practices.md)
- [extension-releasing.md](./extension-releasing.md)
