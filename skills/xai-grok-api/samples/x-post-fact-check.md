---
source: https://docs.grok.com/cookbook/examples/x-post-fact-check
---

# X Post Fact-Check

Cookbook fact-checker that reads a post on 𝕏, splits it into claims, researches each claim in parallel with web and 𝕏 search, and writes a note citing only returned sources.

## Signature / Usage

Run the web app (Node.js 22.13 or later; `XAI_API_KEY` in `.env` at the repo root or exported):

```bash
cd examples/x-post-fact-check/typescript
npm install
npm run web
```

Check a post from the terminal (add `--deep` for deep research):

```bash
npm start -- https://x.com/unusual_whales/status/2106776609457844610
```

## Notes

- Paths are relative to the root of the official cookbook repository, xai-cookbook (https://github.com/xai-org/xai-cookbook); `cd examples/x-post-fact-check/typescript` assumes you start there.
- `readPost()` streams a `grok-4.7` request with `xSearch()` and uses `enable_image_understanding` and `enable_video_understanding` to read a post's media; it returns the post and up to four claims as JSON.
- `checkClaim()` researches each claim in its own request with `webSearch()` and `xSearch()`, all at once. The request sets `include: ["web_search_call.action.sources"]`, and the `citation` event lists the pages and posts returned. Sources not among the citations are dropped, and a verdict without a kept source becomes "not enough evidence".
- `writeNote()` uses an `enum` of the kept source numbers and `minItems: 1` so every sentence can only cite returned sources.
- `--deep` switches the research to `grok-4.20-multi-agent`, where `reasoning.effort` sets how many agents work on each claim (low or medium is four, high or xhigh is 16). It accepts built-in tools but not your own functions.
- X Search is billed at $5 per 1,000 posts fetched and web search at $5 per 1,000 searches. A check cost about 15 to 40 cents.
- Source: https://docs.grok.com/cookbook/examples/x-post-fact-check (retrieved 2026-12-07)

## Related

- [X Search](../references/tools/x-search.md)
- [Web search](../references/tools/web-search.md)
- [Citations](../references/tools/citations.md)
- [Multi-agent](../references/text/multi-agent.md)
