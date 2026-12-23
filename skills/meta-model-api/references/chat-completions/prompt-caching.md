---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/05_prompt_caching.ipynb
---

# Prompt caching

Caching of a repeated leading prefix is automatic; `prompt_cache_key` is optional.

## Signature / Usage

```python
def ask(question, prefix, cache_key):
    response = client.chat.completions.create(
        model="muse-spark-1.3",
        messages=[
            {"role": "developer", "content": prefix},
            {"role": "user", "content": question},
        ],
        prompt_cache_key=cache_key,
    )
    usage = response.usage
    details = usage.prompt_tokens_details
    cached = details.cached_tokens if details else 0
    return usage.prompt_tokens, cached
```

```python
prompt_tokens, cached = ask("How do I reset a password?", DEVELOPER_PROMPT, CACHE_KEY)
print(f"Call 1 (cold): {prompt_tokens} prompt tokens, {cached} cached")

prompt_tokens, cached = ask("How do I add a teammate?", DEVELOPER_PROMPT, CACHE_KEY)
print(f"Call 2 (warm): {prompt_tokens} prompt tokens, {cached} cached")
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `prompt_cache_key` | Stable key per shared prefix; raises the hit rate at scale |
| `prompt_cache_retention` | `"in_memory"` or `"24h"`; a hint, not a guarantee |
| `usage.prompt_tokens_details.cached_tokens` | Tokens served from cache |

## Notes

- The match runs from the start of the prompt, so put stable content first and per-request content (timestamps, request IDs, the question) last.
- A unique key per user or session lowers the hit rate.
- `DEVELOPER_PROMPT` (a long, fixed knowledge-base string) and `CACHE_KEY` (a key generated once and reused for both calls) are defined earlier in the notebook.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/05_prompt_caching.ipynb (commit a734562; retrieved 2026-12-23)

## Related

- [Long context](./long-context.md)
- [Input tokens](../responses/input-tokens.md)
