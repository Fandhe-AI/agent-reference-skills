---
source: https://geminicli.com/docs/cli/tutorials/plan-mode-steering
---

# Use Plan Mode with model steering for complex tasks

Combine Plan Mode's structured research and design environment with model steering's real-time hints to guide Gemini CLI toward the implementation plan you need.

## Signature / Usage

Enter Plan Mode with a task that requires research:

```text
/plan I want to implement a new notification service using Redis.
```

Steer the research phase while the spinner is active:

```text
"Don't forget to check packages/common/queues for the existing Redis config."
```

Refine the design mid-turn:

```text
"Actually, let's use a Publisher/Subscriber pattern instead of a simple queue for this service."
```

Approve and implement:

```text
"Looks perfect. Let's start the implementation."
```

## Notes

- This is an experimental feature under active development and may need to be enabled under `/settings`.
- Prerequisites: Gemini CLI installed and authenticated; Plan Mode and model steering both enabled in settings.
- Why combine: Plan Mode typically follows a linear path (research, propose, draft). Steering lets you direct the research (correct a wrong directory or missing dependency), iterate mid-draft (suggest a different architectural pattern), and speed up the loop (provide context without waiting for the research turn to finish).
- Step 2 result: Gemini CLI acknowledges the hint and incorporates it immediately; its next turn explores the suggested directory (it may call tools like `list_directory` or `grep_search`).
- Step 3 result: the agent stops drafting the current plan, re-evaluates the design, and starts a new draft using the Pub/Sub pattern.
- Step 4: after reviewing the final `.md` plan file, approving makes Gemini CLI exit Plan Mode and move to implementation.
- Tips: be specific (for example "use the existing `Logger` class in `src/utils`"); steer early during research; use steering for non-obvious knowledge (for example "We are planning to deprecate this module next month").
- Plan Mode here is Gemini CLI's, distinct from Claude Code plan mode (anthropic-claude-code) and OpenAI Codex planning (openai-codex).
- Source: https://geminicli.com/docs/cli/tutorials/plan-mode-steering (v0.72.1)

## Related

- [task-planning.md](./task-planning.md)
- [skills-getting-started.md](./skills-getting-started.md)
