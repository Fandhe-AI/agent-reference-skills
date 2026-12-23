<!-- source: https://platform.claude.com/docs/en/build-with-claude/thinking/examples/think-with-tools-across-turns / last verified: 2026-12-23 -->

# Thinking in tool and multi-turn workflows

A worked two-turn tool-use round trip that preserves thinking blocks correctly, and how interleaved thinking changes the flow.

## Signature / Usage

Ask a question with a tool available:

Adapted (not in the official docs): the imports are added.

```python
import anthropic
from anthropic.types import Message, MessageParam, ToolParam

client = anthropic.Anthropic()

get_record: ToolParam = {
    "name": "get_record",
    "description": "Get a product or supplier record by ID.",
    "input_schema": {
        "type": "object",
        "properties": {"id": {"type": "string"}},
        "required": ["id"],
    },
}

SYSTEM = (
    "After each tool result, reflect on what it shows and "
    "plan your next step before you act."
)

messages: list[MessageParam] = []


def send() -> Message:
    response = client.messages.create(
        model="claude-opus-5-6",
        max_tokens=16000,
        thinking={"type": "adaptive", "display": "summarized"},
        system=SYSTEM,
        tools=[get_record],
        messages=messages,
    )
    for block in response.content:
        match block.type:
            case "thinking" if block.thinking:
                print(f"[thinking] {block.thinking}")
            case "tool_use":
                print(f"[tool_use] {block.input['id']}")
            case "text":
                print(f"[text] {block.text}")
    return response


def ask(question: str) -> None:
    print(f"> {question}")
    messages.append({"role": "user", "content": question})
    send()


ask("Will product MUG-7 sell out before a reorder lands?")
```

Return tool results with the thinking:

Adapted (not in the official docs): the imports are added.

```python
import anthropic
from anthropic.types import Message, MessageParam, ToolParam, ToolResultBlockParam

client = anthropic.Anthropic()

RECORDS = {
    "MUG-7": "stock: 140, weekly sales: 45, supplier: SUP-2",
    "MUG-9": "stock: 300, weekly sales: 30, supplier: SUP-2",
    "SUP-2": "lead time: 4 weeks, minimum order: 200 units",
}

get_record: ToolParam = {
    "name": "get_record",
    "description": "Get a product or supplier record by ID.",
    "input_schema": {
        "type": "object",
        "properties": {"id": {"type": "string"}},
        "required": ["id"],
    },
}

SYSTEM = (
    "After each tool result, reflect on what it shows and "
    "plan your next step before you act."
)

messages: list[MessageParam] = []


def send() -> Message:
    response = client.messages.create(
        model="claude-opus-5-6",
        max_tokens=16000,
        thinking={"type": "adaptive", "display": "summarized"},
        system=SYSTEM,
        tools=[get_record],
        messages=messages,
    )
    for block in response.content:
        match block.type:
            case "thinking" if block.thinking:
                print(f"[thinking] {block.thinking}")
            case "tool_use":
                print(f"[tool_use] {block.input['id']}")
            case "text":
                print(f"[text] {block.text}")
    return response


def ask(question: str) -> None:
    print(f"> {question}")
    messages.append({"role": "user", "content": question})
    while True:
        response = send()
        # Send the response back whole, thinking blocks included
        messages.append({"role": "assistant", "content": response.content})
        if response.stop_reason != "tool_use":
            break
        results: list[ToolResultBlockParam] = [
            {
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": RECORDS.get(str(block.input["id"]), "Not found"),
            }
            for block in response.content
            if block.type == "tool_use"
        ]
        messages.append({"role": "user", "content": results})


ask("Will product MUG-7 sell out before a reorder lands?")
```

## Notes

- Send the assistant message whole, with every `thinking` and `redacted_thinking` block in its original order (editing, reordering, or dropping some blocks of a run is a 400 error). A tool loop is one assistant turn; keep one thinking setting per turn (changing it between a call and its result serves that request with thinking off, without an error).
- `tool_choice` `any` / `tool` works with adaptive thinking except on models that don't support forced tool use (Fable 5.2 / 5.1, Mythos 5.2 / 5.1, Opus 5.6 / 5.5, Sonnet 5.6 / 5.5); extended thinking rejects it.
- `max_tokens` applies to each request, not the whole turn; thinking from earlier requests of the turn stays in context and is billed as input.
- With adaptive thinking Claude can think again after a tool result when the result calls for it; a request that only processes tool results can skip thinking at any effort level.
- `build-with-claude/thinking-tool-workflows` now redirects to `thinking/examples/think-with-tools-across-turns`; the rules are in `thinking/reference/tool-use`.
- Adapted (not in the official docs): the Python examples import the types they use in annotations; without the imports the function definitions raise `NameError` on Python 3.13 and earlier.
- Source: https://platform.claude.com/docs/en/build-with-claude/thinking/examples/think-with-tools-across-turns, https://platform.claude.com/docs/en/build-with-claude/thinking/reference/tool-use (retrieved 2026-12-23)

## Related

- [thinking.md](./thinking.md)
- [extended-thinking.md](./extended-thinking.md)
