---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/08_muse_ember/03_find_the_one_photo/README.md
---

# Search a photo library with one prompt

Muse Ember describes every photo once, then answers questions from a single prompt holding all descriptions.

## Signature / Usage

Client and indexing prompt:

```python
MODEL = os.environ.get("EMBER_MODEL", "muse-ember-1.1")
# The OpenAI SDK does not auto-read MODEL_API_KEY, so pass it explicitly.
client = OpenAI(base_url=os.environ.get("MODEL_API_BASE", "https://api.meta.ai/v1"),
                api_key=os.environ["MODEL_API_KEY"], max_retries=8, timeout=300)
PROMPT = ("For each photo below, write a 40-to-50-word description of what it shows: the main subject, the setting, "
          "colors, any visible text, and distinctive details someone might search for. Return only JSON: "
          '{"descriptions": [{"id": "<photo id>", "text": "<description>"}]}, one entry per photo, in the given order.')
```

Describe a batch of photos, with retries until every id has a description:

```python
def describe(batch):
    content = [{"type": "text", "text": PROMPT}]
    for i in batch:
        content += [{"type": "text", "text": f"Photo id: {i}"}, {"type": "image_url", "image_url": {"url": data_url(i)}}]
    for _ in range(3):
        r = client.chat.completions.create(model=MODEL, messages=[{"role": "user", "content": content}],
                                           reasoning_effort="minimal")
        m = re.search(r"\{.*\}", r.choices[0].message.content or "", re.S)
        try:
            got = {d["id"]: " ".join(d["text"].split()) for d in json.loads(m.group(0))["descriptions"]}
        except (AttributeError, ValueError, KeyError, TypeError):
            continue
        if all(got.get(i) for i in batch):
            return {i: got[i] for i in batch}
    raise SystemExit(f"no complete descriptions for {batch[0]}..{batch[-1]} after 3 attempts")
```

Ask over the whole index with streaming:

```python
        prompt = (f"[{uuid.uuid4()}]\nThis is the index of a photo library: one line per photo, `id | description`.\n\n"
                  f"{index}\n\nQuestion: {a.question}\nAnswer with the single best id first, then one short sentence on why.")
        while time.time() < t0:
            time.sleep(0.001)
        start, first, text, usage = time.time(), None, [], None
        stream = client.chat.completions.create(model=model, messages=[{"role": "user", "content": prompt}],
                                                reasoning_effort=a.effort, stream=True,
                                                stream_options={"include_usage": True},
                                                extra_body={"prompt_cache_key": str(uuid.uuid4())})
        for chunk in stream:
            if chunk.usage:
                usage = chunk.usage.model_dump()
            for choice in chunk.choices:
                if choice.delta.content:
                    first = first or time.time() - start
                    text.append(choice.delta.content)
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `EMBER_MODEL` | Model that writes the index; default `muse-ember-1.1` |
| `MODEL_API_BASE` | Base URL; default `https://api.meta.ai/v1` |
| `--workers` | Concurrent requests in `build_index.py`; default 12, lower it on `429` |
| `--effort` | `reasoning_effort` for `ask.py`; default `low` |
| `extra_body.prompt_cache_key` | A random key per request here, to force a fresh read |

## Notes

- The scripts need Pillow and photos from a companion recipe. Photos and manifest (CC BY 2.0) are not copied here.
- A model can pair a correct description with a wrong id. Verify the id against the index before acting.
- In your own application keep the index as a stable prefix so that prompt caching applies.
- At the pinned commit the recipe README says `muse-ember-1.0` bills requests over 200K input tokens at long-context rates and `muse-ember-1.1` has no long-context premium. Pricing can change.
- `a`, `index`, `model`, `t0`, `data_url`, and the imports are defined elsewhere in the two scripts. The `client` above is the one in `build_index.py`; the streaming excerpt is from `ask.py`, which builds its own `client` with `timeout=900`.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/08_muse_ember/03_find_the_one_photo/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/08_muse_ember/03_find_the_one_photo/build_index.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/08_muse_ember/03_find_the_one_photo/ask.py (commit a734562; retrieved 2026-12-23)

## Related

- [Vision input](../references/chat-completions/vision-input.md)
- [Prompt caching](../references/chat-completions/prompt-caching.md)
