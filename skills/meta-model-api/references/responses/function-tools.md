---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/03_use_cases/13_macos_cua/python/metacua/muse_spark.py
---

# Function tools

Function tools on the Responses API, as used by the `metacua` computer-use backend.

## Signature / Usage

Tool definitions are flat (no nested `function` object):

```python
    def _tools(self) -> List[Dict[str, Any]]:
        return [
            {
                "type": "function",
                "name": spec.name,
                "description": spec.description,
                "parameters": spec.schema,
            }
            for spec in agent_tool_specs(
                include_bash=self.config.allow_bash,
                batched=self.config.batched_actions,
            )
        ]
```

The request:

```python
    def send(self, system: str, conversation: List[Dict[str, Any]]) -> LLMResult:
        url = self.config.base_url + "/responses"
        body: Dict[str, Any] = {
            "model": self.config.model,
            "instructions": system,
            "input": retain_most_recent_images(conversation, self.config.max_images),
            "tools": self._tools(),
            "stream": False,
            "store": False,
            "parallel_tool_calls": False,
            "max_output_tokens": 4096,
            "reasoning": {"effort": api_reasoning_effort(self.config.effort)},
        }
        obj = http_post_json(
            url,
            headers={"Authorization": f"Bearer {self.config.api_key}"},
            body=body,
        )
```

Reading function calls:

```python
            elif item_type == "function_call":
                args_string = item.get("arguments") or "{}"
                try:
                    parsed = json.loads(args_string)
                except (ValueError, TypeError):
                    parsed = {}
                if not isinstance(parsed, dict):
                    parsed = {}
                calls.append(
                    LLMToolCall(
                        id=item.get("call_id") or "",
                        name=item.get("name") or "",
                        input=parsed,
                    )
                )
```

Returning results, with an image in the last one:

```python
        for index, run in enumerate(runs):
            output_text = ("ERROR: " + run.output) if run.is_error else run.output
            output: Any = output_text
            if index == len(runs) - 1:
                content: List[Dict[str, Any]] = [{"type": "input_text", "text": output_text}]
                if screenshot is not None:
                    content.append(
                        {
                            "type": "input_text",
                            "text": "Screen observation after the action:",
                        }
                    )
                    content.append(self._image_block(screenshot))
                else:
                    content.append({"type": "input_text", "text": "[screenshot unavailable]"})
                output = content
            items.append(
                {
                    "type": "function_call_output",
                    "call_id": run.call_id,
                    "output": output,
                }
            )
        return items
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `tools[]` | `type: "function"`, `name`, `description`, `parameters` |
| `parallel_tool_calls` | `False` in `metacua` so computer actions stay serial |
| `instructions` | System prompt for the request |
| `function_call` | Output item with `call_id`, `name`, `arguments` (JSON string) |
| `function_call_output` | Input item with `call_id` and `output` (string or content list) |
| `incomplete_details.reason` | `max_output_tokens` when truncated |

## Notes

- Computer use here is the application's own function tools, not a built-in tool of the API.
- The source falls back to `{}` for unparsable arguments. Validate arguments against your schema before executing anything.
- `metacua` adds a `bash` tool only when `--allow-bash` is given, and the default is off. Leave it off unless the environment is disposable.
- This backend drops `reasoning` items from replayed history; other code in these sources replays them. See [Reasoning replay](./reasoning-replay.md).
- `http_post_json`, `agent_tool_specs`, `api_reasoning_effort`, `retain_most_recent_images`, `LLMResult`, and `LLMToolCall` are helpers of the recipe; `item`, `calls`, `runs`, `items`, and `screenshot` come from the surrounding methods.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/03_use_cases/13_macos_cua/python/metacua/muse_spark.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/03_use_cases/13_macos_cua/python/README.md (commit a734562; retrieved 2026-12-23)

## Related

- [Agent loop](./agent-loop.md)
- [Chat tool calling](../chat-completions/tool-calling.md)
