---
source: https://geminicli.com/docs/cli/auto-memory
---

# Auto Memory

Auto Memory is an experimental feature that mines past Gemini CLI sessions in the background and proposes durable memory updates and reusable Agent Skills. Each candidate is reviewed before it becomes available to future sessions.

## Signature / Usage

Enable it in `~/.gemini/settings.json` (or `.gemini/settings.json` in one project), then restart Gemini CLI:

```json
{
  "experimental": {
    "autoMemory": true
  }
}
```

Review extracted items with the slash command:

```text
/memory inbox
```

To disable, set the flag back to `false` and restart:

```json
{
  "experimental": {
    "autoMemory": false
  }
}
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `experimental.autoMemory` | boolean | Off by default. Requires a restart because the extraction service starts during session boot. |

### Prerequisites

- Gemini CLI installed and authenticated.
- At least one idle project session with 10 or more user messages. Auto Memory ignores active, trivial, and sub-agent sessions.

### How it works

Auto Memory runs as a background task on session startup. It does not block the UI, consume interactive turns, or surface tool prompts.

1. Eligibility scan: indexes recent sessions from `~/.gemini/tmp/<project>/chats/`. Sessions are eligible only if idle for at least three hours and containing at least 10 user messages.
2. Lock acquisition: a lock file in the project's memory directory coordinates across CLI instances so extraction runs at most once at a time. A state file records processed session versions, and extraction is throttled.
3. Candidate extraction: a background extraction agent reviews the session index, reads sessions that look like they contain durable memory or repeated procedural workflows, and drafts candidates. It defaults to creating no artifacts unless the evidence is strong.
4. Safety boundaries: candidates go to a review inbox. Auto Memory cannot directly edit active memory files, settings, credentials, or project `GEMINI.md` files.
5. Patch validation: skill update patches are parsed and dry-run before they are surfaced. Memory patches are parsed, target-allowlisted, and applied atomically only when you approve them from the inbox.
6. Notification: when a run produces new candidates, Gemini CLI surfaces an inline message with the number of waiting items.

### Reviewing items in `/memory inbox`

The dialog groups pending items into new skills, skill updates, and memory updates. From there you can:

- Read the full `SKILL.md` body before deciding.
- Promote a skill to your user (`~/.gemini/skills/`) or workspace (`.gemini/skills/`) directory.
- Discard a skill you do not want.
- Apply or reject a `.patch` proposal against an existing skill.
- Review memory diffs before they touch active files.
- Apply or dismiss private and global memory patches. Private patches target the project memory directory; global patches target only `~/.gemini/GEMINI.md`.

## Notes

- Experimental feature under active development.
- Auto Memory complements direct memory-file editing: the agent can still persist explicit user instructions by editing the appropriate Markdown memory file. Auto Memory infers candidates from past sessions, writes reviewable patches or skill drafts, and never applies them without approval.
- Promoted skills become discoverable in the next session. Applied memory patches update the underlying memory files and reload memory for the current session.
- Disabling stops the background service on the next session start. Existing inbox items remain on disk; drain them with `/memory inbox` first or remove the project memory directory manually.
- Data and privacy: only reads local session files, but uses model calls to analyze selected transcript content, so transcript excerpts may be sent to the configured model. The extraction agent is instructed to redact secrets, tokens, and credentials and never copy large tool outputs verbatim. Drafts are not automatically loaded into any session.
- Limitations: the extraction agent runs on a preview Gemini Flash model; the current session is never considered (only sessions idle three hours or more); shared project `GEMINI.md` instructions are not auto-extractable (it can propose private project memory, global personal memory, and skills); inbox items are stored per project, so skills extracted in one workspace are not visible from another until promoted to the user-scope skills directory.
- These are Gemini CLI Agent Skills and memory files, distinct from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage) skills and memory.
- Source: https://geminicli.com/docs/cli/auto-memory (v0.72.1, retrieved 2026-12-07)

## Related

- [Checkpointing](./checkpointing.md)
- [Rewind](./rewind.md)
