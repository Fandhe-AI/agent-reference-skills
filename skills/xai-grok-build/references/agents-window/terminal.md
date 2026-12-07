---
source: https://docs.grok.com/build/agents-window/agent/tools/terminal
---

# Terminal

Grok Build runs shell commands directly in your terminal. Your Run Mode controls when commands run, when Grok Build asks, and when terminal commands enter the sandbox.

## Signature / Usage

Use the `CURSOR_AGENT` environment variable in your shell config to detect when Grok Build is running and skip initializing fancy prompts or themes.

Adapted (not in the official docs): the official `if` branch contains only a comment, which is a syntax error in zsh and bash; the condition is inverted so that the theme loads only outside Grok Build.

```bash
# ~/.zshrc - disable Powerlevel10k when Grok Build runs
if [[ -z "$CURSOR_AGENT" ]]; then
  [[ -r ~/.p10k.zsh ]] && source ~/.p10k.zsh
fi
```

```bash
# ~/.bashrc - fall back to a simple prompt in Grok Build sessions
if [[ -n "$CURSOR_AGENT" ]]; then
  PS1='\u@\h \W \$ '
fi
```

## Notes

- Some shell themes (for example, Powerlevel9k/Powerlevel10k) can interfere with the inline terminal output. If output looks truncated or misformatted, disable the theme or switch to a simpler prompt when Grok Build runs.
- The sandbox runs terminal commands in a restricted environment that blocks unauthorized file access and network activity. See Run modes for platform requirements, network modes, environment variables, and `sandbox.json`.
- Adapted from the official docs: the zsh example had an empty `then` branch (comment only), which does not parse; it now sources the theme only when `CURSOR_AGENT` is unset.
- The source text still contains the Cursor-named variable `CURSOR_AGENT`.
- Distinct from Claude Code, OpenAI Codex, and OpenCode shell tools; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/agent/tools/terminal (retrieved 2026-12-07)

## Related

- [Run modes](./run-modes.md)
- [Agent security](./agent-security.md)
