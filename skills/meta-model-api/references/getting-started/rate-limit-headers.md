---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/09_error_handling.ipynb
---

# Rate limit headers

Every response carries the current rate limit budget in `x-ratelimit-*` headers.

## Signature / Usage

```python
raw = client.chat.completions.with_raw_response.create(
    model="muse-spark-1.3",
    messages=[{"role": "user", "content": "Say hi."}],
)

for header in (
    "x-ratelimit-remaining-requests",
    "x-ratelimit-limit-requests",
    "x-ratelimit-remaining-tokens",
    "x-ratelimit-limit-tokens",
):
    print(f"{header}: {raw.headers.get(header)}")

completion = raw.parse()  # the usual completion object is still available
print("->", completion.choices[0].message.content)
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Header | Meaning |
| --- | --- |
| `x-ratelimit-remaining-requests` | Remaining request budget |
| `x-ratelimit-limit-requests` | Request limit |
| `x-ratelimit-remaining-tokens` | Remaining token budget |
| `x-ratelimit-limit-tokens` | Token limit |

## Notes

- Read the headers with `with_raw_response`, then call `raw.parse()` for the usual completion object. Slow down as `remaining` drops instead of waiting for `429`.
- At the pinned commit the API fundamentals README mentions per-team free-tier limits of 2,400 requests/min and 800,000 tokens/min. These are volatile figures, not an official limits table.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/09_error_handling.ipynb (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/README.md (commit a734562; retrieved 2026-12-23)

## Related

- [Errors and retry](./errors-and-retry.md)
