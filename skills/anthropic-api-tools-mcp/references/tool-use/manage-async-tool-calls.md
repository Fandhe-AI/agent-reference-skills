<!-- source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/manage-async-tool-calls / last verified: 2026-12-10 -->

# Manage async tool calls

Send progress updates, show Claude's text to the user, end a call early, and handle responses you leave out of `messages`.

## Signature / Usage

```json
{
  "type": "tool_result",
  "tool_use_id": "toolu_01",
  "content": "Job 12: 120 of 228 tests done so far. FAILED test_login",
  "status": "running"
}
```

```json
{
  "role": "user",
  "content": [
    {
      "type": "tool_result",
      "tool_use_id": "toolu_01",
      "content": "Job 12: 227 passed, 1 failed: test_login"
    }
  ]
}
```

## Options / Props

### New result after a response you leave out

The `user` message you sent last is still the end of `messages`, so a new result goes in that same message (one result per call per message).

| In the message | New result | What to do |
| --- | --- | --- |
| Nothing for the call | Running or final | Add the new result to the message |
| The call's first running result | Final | Replace the block with the new result alone; keep what identifies the work (job ID) |
| The call's first running result | Running | Leave the block as it is and do not send the new output yet |
| A progress update | Running or final | Replace the block with one that has the output of both and the `status` of the new result |

## Notes

- Progress updates: a late result can be a running result. Say the work is still running, send only output you have not sent, and batch what arrives between requests (each update costs a request and response). If a running result already carried the last output, end the call with a final result with short `content` such as `Job 12 has finished.`; a `completed` result with no `content` is accepted, but Claude might call `wait` for more output.
- Show Claude's text: on some models, text before a tool call (including `wait`) can come back as an empty `thinking` block at the default `thinking.display`. If the application must show such reports, declare a send-to-user tool on the first request and tell Claude in the system prompt to use it for such reports, not for replies to the user's messages. The recommended wait-answer text helps less on Claude Fable 5 than on other models.
- End a call early (user cancels, process shuts down): unless you can still send the real outcome, (1) write a `failed` result whose `content` starts with what identifies the work, adds any unsent output, and ends with `This tool call was stopped before it finished. Its outcome is unknown.`; (2) add it to `messages`, replacing the last result if no Claude response follows it (keep a progress update's output); (3) answer any unanswered `tool_use` (such as a held wait call) in the same message with `A result arrived.` A `failed` result only tells Claude the call ended; stop the work in your own code. If you stopped working on the conversation, the result takes effect the next time you send it.
- A first running result carries no output because text saying the work is still running beside a final output can lead Claude to call `wait` and not report the outcome. A progress update may keep words such as "so far" since the API tells Claude a late result's `status`.
- On a message thread a later request cannot change an earlier message: edit your own copy and replay the conversation in a new thread.
- Source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/manage-async-tool-calls (fetched 2026-12-10)

## Related

- [make-tool-calls-async](./make-tool-calls-async.md)
- [async-tools](./async-tools.md)
- [async-tools-with-other-features](./async-tools-with-other-features.md)
- [async-tool-errors](./async-tool-errors.md)
