<!-- source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tool-loop / last verified: 2026-12-10 -->

# Build an async tool loop

Tutorial: a complete Messages API loop that runs a slow tool in the background, answers wait calls, sends late results, and ends calls it stops.

## Signature / Usage

Client and tool declarations (the wait tool is the last entry):

```python
import threading
import time
from concurrent import futures

import anthropic
from anthropic.types import (
    ContentBlock,
    MessageParam,
    ToolResultBlockParam,
    ToolUnionParam,
)

client = anthropic.Anthropic(max_retries=10)

MAX_WAIT_SECONDS = 600

tools: list[ToolUnionParam] = [
    {
        "name": "run_tests",
        "description": "Run the test suite of one package. A run takes minutes.",
        "input_schema": {
            "type": "object",
            "properties": {
                "package": {"type": "string", "description": "The name of the package"}
            },
            "required": ["package"],
        },
    },
    {
        "name": "list_packages",
        "description": "List the packages in the repository.",
        "input_schema": {"type": "object", "properties": {}},
    },
    {"type": "wait_20261101", "name": "wait", "max_wait_seconds": MAX_WAIT_SECONDS},
]
```

Omitted: the official tutorial's helper code (`start_tests`, `take_finished`, `add_response`, `add_results`, the final cleanup that ends running calls) and the other six language versions. The loop below calls those helpers.

The loop:

```python
MAX_IDLE_SECONDS = 1800


def run_loop() -> None:
    while True:
        response = client.messages.create(
            model="claude-opus-5-6",
            max_tokens=1024,
            tools=tools,
            messages=messages,
        )
        for block in response.content:
            if block.type == "text":
                print(block.text)
        if response.stop_reason not in ("tool_use", "end_turn"):
            print(f"Claude stopped early: {response.stop_reason}")
            return
        calls = [block for block in response.content if block.type == "tool_use"]

        if not calls:
            add_response(response.content)
            late_results = take_finished(MAX_IDLE_SECONDS)
            if not late_results:
                return
            add_results(late_results)
            continue

        limit = 0
        if all(call.name == "wait" for call in calls):
            limit = MAX_WAIT_SECONDS
            for call in calls:
                timeout = call.input.get("timeout_seconds")
                if isinstance(timeout, int):
                    limit = min(limit, timeout)

        hold_start = time.monotonic()
        late_results = take_finished(limit)
        held_seconds = int(time.monotonic() - hold_start)
        first_results: list[ToolResultBlockParam] = []
        for call in calls:
            match call.name:
                case "run_tests":
                    first_results.append(start_tests(call.id, call.input))
                case "list_packages":
                    first_results.append(
                        {
                            "type": "tool_result",
                            "tool_use_id": call.id,
                            "content": "api, web",
                        }
                    )
                case "wait":
                    pass  # Answered after every new call has started
                case _:
                    first_results.append(
                        {
                            "type": "tool_result",
                            "tool_use_id": call.id,
                            "content": f"Unknown tool: {call.name}",
                            "status": "failed",
                        }
                    )

        if late_results:
            wait_answer = "A result arrived."
        elif running:
            wait_answer = f"No news. The wait ended after {held_seconds} seconds."
        else:
            wait_answer = "No call is running."
        for call in calls:
            if call.name == "wait":
                first_results.append(
                    {
                        "type": "tool_result",
                        "tool_use_id": call.id,
                        "content": wait_answer,
                    }
                )

        add_response(response.content)
        add_results([*first_results, *late_results])
```

## Options / Props

What the loop does after each kind of response:

| Claude's response | What the loop does |
| --- | --- |
| Calls `run_tests` | Starts the tests and answers right away with a running result |
| Calls `list_packages` | Answers right away with a final result even while the tests run |
| Calls only `wait` with no call running | Answers right away |
| Calls only `wait` while a call is running | Holds the wait call until a running call finishes or the time limit passes, then answers it and sends the late results in the same message |
| Calls `wait` and another tool | Answers every call right away (holding would delay the other tool's first result) |
| Ends its turn while a call is running | Waits up to 30 minutes for a running call to finish, then sends the late results; ends if none finishes |
| Ends its turn with no call running | Ends |
| Stops for another reason, such as `max_tokens` | Ends and leaves the response out of `messages` |

## Notes

- The program has a slow tool `run_tests` (stand-in sleeping 10 seconds) run in the background and a quick tool `list_packages`; it sends no progress updates. The client uses `max_retries=10` (SDK default is 2) so a short API overload does not end the loop while a call runs. Requires the latest SDK and a credential the SDK can find (C# needs .NET 9 or later).
- Rules the loop follows: late results that are ready go in the same message as the answers; the hold limit and wait-answer wording come from make-tool-calls-async.md; a response is stored only once each of its calls has a result, so an error during a hold cannot leave a call unanswered.
- Store history with two helpers: if a Claude response follows the last results, add a new `user` message; otherwise put new results in that same message and let a newer result of a call replace the older one (empty or left-out responses).
- Adapting it: replace the tools; give slow work a time limit and make sure the cleanup can stop it (child processes included); enforce risky steps per handle-async-tool-output-safely.md; answer failures with a `failed` result instead of letting an error end the loop (otherwise calls stay `running` and a later send can return the `unexpected tool_use_id` error); catch overload / connection errors and retry with delay and limit if work must outlast the SDK retries; set the post-turn wait longer than your slowest tool; repeat what identifies the work in errors; for progress updates change the result-collecting code and the add-results helper (see manage-async-tool-calls.md); stop waiting when the user sends a message; save `messages` right after the loop ends the calls.
- The tool runner does not support async tools, so the loop calls the API itself.
- Source: https://platform.claude.com/docs/en/agents-and-tools/tool-use/async-tool-loop (fetched 2026-12-10) (model, platform or error-code details updated 2026-12-23)

## Related

- [async-tools](./async-tools.md)
- [make-tool-calls-async](./make-tool-calls-async.md)
- [manage-async-tool-calls](./manage-async-tool-calls.md)
- [async-tool-errors](./async-tool-errors.md)
- [parallel-tool-use](./parallel-tool-use.md)
