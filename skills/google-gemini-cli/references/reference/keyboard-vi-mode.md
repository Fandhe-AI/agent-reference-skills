---
source: https://geminicli.com/docs/reference/keyboard-shortcuts
---

# Vi mode shortcuts

When vim mode is enabled with `/vim` or `general.vimMode: true`, Gemini CLI supports NORMAL and INSERT modes.

## Signature / Usage

```text
5j
3w
3dd
2cw
dfx
dtx
cFx
cTx
```

## Options / Props

### Mode switching

| Action | Keys |
| --- | --- |
| Enter NORMAL mode from INSERT mode | `Esc` |
| Enter INSERT mode at the cursor | `i` |
| Enter INSERT mode after the cursor | `a` |
| Enter INSERT mode at the start of the line | `I` |
| Enter INSERT mode at the end of the line | `A` |
| Insert a new line below and switch to INSERT | `o` |
| Insert a new line above and switch to INSERT | `O` |
| Clear input in NORMAL mode | `Esc Esc` |

### Navigation in NORMAL mode

| Action | Keys |
| --- | --- |
| Move left | `h` |
| Move down | `j` |
| Move up | `k` |
| Move right | `l` |
| Move to start of line | `0` |
| Move to first non-whitespace char | `^` |
| Move to end of line | `$` |
| Move forward by word | `w` |
| Move backward by word | `b` |
| Move to end of word | `e` |
| Move forward by WORD | `W` |
| Move backward by WORD | `B` |
| Move to end of WORD | `E` |
| Go to first line | `gg` |
| Go to last line | `G` |
| Go to line N | `N G` or `N gg` |

### Editing in NORMAL mode

| Action | Keys |
| --- | --- |
| Delete character under cursor | `x` |
| Delete to end of line | `D` |
| Delete line | `dd` |
| Change to end of line | `C` |
| Change line | `cc` |
| Delete forward word | `dw` |
| Delete backward word | `db` |
| Delete to end of word | `de` |
| Delete forward WORD | `dW` |
| Delete backward WORD | `dB` |
| Delete to end of WORD | `dE` |
| Change forward word | `cw` |
| Change backward word | `cb` |
| Change to end of word | `ce` |
| Change forward WORD | `cW` |
| Change backward WORD | `cB` |
| Change to end of WORD | `cE` |
| Delete to start of line | `d0` |
| Delete to first non-whitespace | `d^` |
| Change to start of line | `c0` |
| Change to first non-whitespace | `c^` |
| Delete from first line to here | `dgg` |
| Delete from here to last line | `dG` |
| Change from first line to here | `cgg` |
| Change from here to last line | `cG` |
| Undo last change | `u` |
| Repeat last command | `.` |

### Find, replace, yank, and paste in NORMAL mode

| Action | Keys |
| --- | --- |
| Find next matching character | `f{char}` |
| Find previous matching character | `F{char}` |
| Move until before next matching character | `t{char}` |
| Move until after previous matching char | `T{char}` |
| Repeat latest character find | `;` |
| Repeat latest character find in reverse | `,` |
| Delete character before cursor | `X` |
| Toggle case under cursor | `~` |
| Replace character under cursor | `r{char}` |
| Yank line | `yy` |
| Yank to end of line | `Y` or `y$` |
| Yank word / WORD | `yw`, `yW` |
| Yank to end of word / WORD | `ye`, `yE` |
| Paste after cursor | `p` |
| Paste before cursor | `P` |

## Notes

- Counts are supported for navigation commands. For example, `5j` moves down five lines and `3w` moves forward three words.
- Counts are also supported for editing commands. For example, `3dd` deletes three lines and `2cw` changes two words.
- Delete and change operators also compose with character-find motions, so commands such as `dfx`, `dtx`, `cFx`, and `cTx` are supported.
- The `/vim` command toggles vim mode; the preference is persisted. Gemini CLI's vi mode is distinct from the vim/editor modes of Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/reference/keyboard-shortcuts (v0.72.1, retrieved 2026-12-07)

## Related

- [keyboard-shortcuts.md](./keyboard-shortcuts.md)
- [slash-commands-general.md](./slash-commands-general.md)
