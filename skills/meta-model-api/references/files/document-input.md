---
source: https://github.com/meta-models/legal-agent-workshop/blob/0e32178548680a2ec8c78b883c1d501afc33cdef/agent/agent_kit/document_text.py
---

# Document input

Pass an uploaded PDF or image to the Responses API as an `input_file` part.

## Signature / Usage

Upload once and remember the id by content hash:

```python
def _file_id(client: OpenAI, root: Path, document: dict) -> str:
    registry_path = cache(root) / "files.json"

    def registry() -> dict:
        return json.loads(registry_path.read_text()) if registry_path.is_file() else {}

    with _REGISTRY_LOCK:
        known = registry().get(document["sha256"])
    if known:
        return known
    with (root / "workspace/inbox" / document["file"]).open("rb") as stream:
        file_id = client.files.create(file=stream, purpose="user_data").id
    with _REGISTRY_LOCK:
        current = registry()
        current[document["sha256"]] = file_id
        registry_path.write_text(json.dumps(current, indent=2))
    return file_id
```

A JSON-mode call:

```python
def ask(client: OpenAI, content: list) -> str:
    """One JSON-mode model call. Returns the output text."""
    response = client.responses.create(
        model=model(),
        input=[{"role": "user", "content": content}],
        text={"format": {"type": "json_object"}},
    )
    return cast(Response, response).output_text
```

The content list given to `ask`:

```python
            [
                {
                    "type": "input_text",
                    "text": prompt
                    + (f"\nYour previous output was invalid: {error}" if error else ""),
                },
                {"type": "input_file", "file_id": file_id},
            ],
```

## Options / Props

Parameters shown in legal-agent-workshop at 0e32178; not an exhaustive list.

| Name | Description |
| --- | --- |
| `input_file.file_id` | Id returned by the Files API |
| `text.format` | `{"type": "json_object"}` |

## Notes

- The cookbook has no code for document input; this page relies on the legal-agent-workshop source.
- `json_object` does not enforce a schema. The workshop parses the output, checks its shape, and retries with the error appended.
- The workshop caches file ids without handling expiry; the sources do not state how long files are kept.
- Text inside a document is untrusted input to the model.
- `model()`, `cache()`, and `_REGISTRY_LOCK` are defined by the workshop module; `prompt`, `error`, `file_id`, and the imports (including `cast` and `Response`) are outside the excerpts.
- Source: https://github.com/meta-models/legal-agent-workshop/blob/0e32178548680a2ec8c78b883c1d501afc33cdef/agent/agent_kit/document_text.py (commit 0e32178; retrieved 2026-12-23)

## Related

- [Upload a file](./upload.md)
- [Structured output](../chat-completions/structured-output.md)
