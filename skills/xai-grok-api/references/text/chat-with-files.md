---
source: https://docs.grok.com/developers/model-capabilities/files/chat-with-files
---

# Chat with files

Attach files to a conversation by public URL or uploaded file ID; document search is enabled automatically, turning the request into an agentic workflow.

## Signature / Usage

Attach by public URL (`file_url`) or uploaded file (`file_id`):

```json
{"type": "input_file", "file_url": "https://example.com/document.pdf"}
```

```json
{"type": "input_file", "file_id": "file-abc123"}
```

Basic chat with a single file (OpenAI SDK, Python):

```python
response = client.responses.create(
    model="grok-4.7",
    input=[
        {
            "role": "user",
            "content": [
                {"type": "input_text", "text": "What was the total revenue in this report?"},
                {"type": "input_file", "file_url": "https://docs.x.ai/assets/api-examples/documents/sales-report.txt"}
            ]
        }
    ]
)

final_answer = response.output[-1].content[0].text
print(f"Answer: {final_answer}")
```

xAI SDK:

```python
chat.append(user(
    "What was the total revenue in this report?",
    file(url="https://docs.x.ai/assets/api-examples/documents/sales-report.txt"),
))
```

Combine with code execution for data files:

```python
chat = client.chat.create(
    model="grok-4.7",
    tools=[code_execution()],  # Enable code execution
)
```

## Notes

- Upload files first via the Files API and reference by `file_id` for non-public or sensitive documents; `file_url` needs no upload step.
- Multiple `input_file` entries can be attached to one message; combine with images (`input_image`) and with the code execution tool (`tools: [{ type: "code_interpreter" }]` in the JavaScript OpenAI SDK example). The model reads the file, writes and runs Python in a sandboxed environment, and returns results.
- Multi-turn: use `previous_response_id` (Responses API) or `use_encrypted_content=True` in the xAI SDK to preserve file context across turns.
- Limitations: file attachments with document search are agentic requests and do not support batch mode (`n > 1`); streaming is recommended for observability; highly unstructured or very long documents may need more processing and more tokens; `grok-4.7` is recommended; file attachments require agentic-capable models that support server-side tools.
- This is the xAI Grok API, which is OpenAI-compatible; the OpenAI API itself is covered by the openai-api-core skill.
- Source: https://docs.grok.com/developers/model-capabilities/files/chat-with-files (retrieved 2026-12-07)

## Related

- [Generate text](./generate-text.md)
- [Conversation state](./conversation-state.md)
- [Image understanding (Chat Completions)](./image-understanding-legacy.md)
