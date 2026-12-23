---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/02_voice_coding_agent/voice_coding_agent.py
---

# Client-side delegation

With `"type": "CLIENT"`, the voice model hands a request to your own code, which does the work and returns text for the model to speak.

## Signature / Usage

In the handshake:

```python
            "delegation": {"type": "CLIENT"},
            "delegation_instructions": DELEGATION_INSTRUCTIONS.format(repo=repo.name),
```

```python
DELEGATION_INSTRUCTIONS = """## Delegated Backend Capabilities

The backend is a coding agent working in the user's project, {repo}. It can:
- Read and explain the project's code.
- Edit files to fix bugs or make changes.
- Run commands, such as the tests.

## When to delegate

Delegate anything the user wants looked at, changed, tested or explained in their code or project, and say briefly \
that you're on it. Coding tasks take a while, so keep talking with the user meanwhile. Don't delegate requests to \
stop or cancel, or the user's yes or no to a confirmation: the app handles those itself.

## Progress notes

Developer notes starting "Agent:" report the agent's progress. Use them if the user asks how it's going, and don't \
read them out otherwise. When a developer instruction asks you to confirm a task or give an update, do it in one \
short sentence.
"""
```

The hand-off carries only an id:

```python
            elif kind == "conversation.delegation.created":
                await self.on_delegation(message["delegation_id"])
```

Take the request from the transcript, including the turn that is not final yet:

```python
    def recent_turns(self) -> list[tuple[str, str]]:
        """The conversation so far, with the latest user turn even if its final transcript hasn't arrived."""
        if self.turn_recorded or not self.turn_text:
            return self.transcript
        return [*self.transcript, ("User", self.turn_text)]
```

Return the result:

```python
    async def deliver(self, delegation_id: str, answer: str) -> None:
        """Hand the result back: a delegation_output item, then response.create so the model says it. Both can be
        sent while the model is still talking; the reply with the result follows."""
        item = {
            "type": "commentary",
            "role": "delegation_output",
            "delegation_id": delegation_id,
            "content": [{"type": "input_text", "text": clip(answer)}],
        }
        await self.ws.send(event("conversation.item.create", item=item))
        await self.ws.send(event("response.create"))
```

Ask for approval before work with side effects:

```python
    async def approve(self, request: str) -> bool:
        """Ask by voice, with the terminal as a fallback. No answer within APPROVAL_TIMEOUT counts as no."""
        print(f"\n{'=' * 72}\n  Approve this coding task? Say yes or no, or type y or n and press Return.\n"
              f"  {request[:200]}\n{'=' * 72}", flush=True)  # fmt: skip
        self.approval = asyncio.get_running_loop().create_future()
        self.question_reply, self.answers_after = None, None
        # The next reply is the question; answers count once it has ended.
        self.question_sent = True
        await self.developer(
            "Before the coding agent starts, ask the user in one short question whether it should go ahead with "
            f'this: "{request[:300]}". Then wait for their answer, and don\'t delegate it.',
            reply=True,
        )
        try:
            ok = await asyncio.wait_for(self.approval, APPROVAL_TIMEOUT)
        except TimeoutError:
            ok = False
        finally:
            self.approval, self.question_sent = None, False
        print(f"  {'Approved' if ok else 'Not approved'}.", flush=True)
        return ok
```

```python
    def answer_approval(self, text: str, turn: int) -> bool:
        """Take a user turn as the answer to the approval question if it can be one: a short yes or no, said
        after the question was asked. A request said earlier ("Okay, can you fix the tests?"), or the question
        itself heard back through the microphone, doesn't count."""
        if not self.approval or self.approval.done() or self.answers_after is None:
            return False
        if turn <= self.answers_after or len(text.split()) > MAX_ANSWER_WORDS:
            return False
        # "No" first: "not now, okay?" is a no.
        for words, answer in ((NO_WORDS, False), (YES_WORDS, True)):
            if words.search(text):
                self.approval_reply = (turn, answer)
                self.approval.set_result(answer)
                return True
        return False
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `session.delegation` | `{"type": "CLIENT"}` |
| `session.delegation_instructions` | What your backend can do and when to hand over; starts with `## Delegated Backend Capabilities` |
| `conversation.delegation.created` | Event with `delegation_id` |
| `item.type` | `"commentary"` |
| `item.role` | `"delegation_output"` |
| `item.delegation_id` | The id from the event, treated as opaque |
| `item.content` | `[{"type": "input_text", "text": "…"}]` |

## Notes

- Without `delegation_instructions`, the model does not delegate at all in this mode. The text is limited to 4,096 tokens.
- Answer every hand-off, also when nothing ran: a declined approval, a busy backend, or an error.
- Do not parse `delegation_id`; the recipe's `AGENTS.md` calls it opaque.
- Return plain sentences that are easy to speak. A text item over 1,024 tokens is rejected, and then the user hears nothing.
- You need not wait for the model to stop talking before you send the result. It is spoken in the next reply.
- The request comes from a speech transcript and can be wrong. For anything destructive, read the task back or show it, and wait for a clear answer.
- Accept only a short yes or no from a turn that starts after the question, and check "no" first. No answer within 60 seconds counts as no.
- The model may hand over the user's "yes", "no", or "stop" as a new task. Handle those words in your code.
- The recipe's `--yes` flag skips the approval.
- The source's backend is the Muse Code CLI. That part is left out here.
- `answers_after` is set when the question's `response.done` arrives; that code is omitted. `NO_WORDS`, `YES_WORDS`, `MAX_ANSWER_WORDS` (6), and `APPROVAL_TIMEOUT` (60) are constants there. `developer()` and `clip()` are described in [Developer notes](./developer-notes.md).
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/02_voice_coding_agent/voice_coding_agent.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/02_voice_coding_agent/AGENTS.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/02_voice_coding_agent/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/10_muse_realtime_voice/04_livekit_and_pipecat/README.md (commit a734562; retrieved 2026-12-23)

## Related

- [Server-side delegation](./server-delegation.md)
- [Developer notes](./developer-notes.md)
- [LiveKit Agents](./livekit.md)
- [Pipecat](./pipecat.md)
