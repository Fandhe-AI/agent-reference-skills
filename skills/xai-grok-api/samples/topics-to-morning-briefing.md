---
source: https://docs.grok.com/cookbook/examples/topics-to-morning-briefing
---

# Topics to Morning Briefing

Cookbook scheduled research job that searches a fixed time window on 𝕏 and the web, remembers covered stories, caps cost per run, and voices a short briefing.

## Signature / Usage

Run the web app (Node.js 22.13 or later; `XAI_API_KEY` in `.env` at the repo root or exported):

```bash
cd examples/topics-to-morning-briefing/typescript
npm install
npm run web
```

Make a briefing from the terminal:

```bash
npm start
```

Schedule it with cron (add with `crontab -e`; replace `/path/to/node/bin` with the folder that `dirname "$(which node)"` prints):

```
0 7 * * * cd /path/to/xai-cookbook/examples/topics-to-morning-briefing/typescript && PATH="/path/to/node/bin:$PATH" npm start -- --max-cost 0.75 >> "$HOME/morning-briefing.log" 2>&1
```

Or keep it running in a terminal:

```bash
npm start -- --every 1d
```

## Notes

- Paths are relative to the root of the official cookbook repository, xai-cookbook (https://github.com/xai-org/xai-cookbook); `cd examples/topics-to-morning-briefing/typescript` assumes you start there.
- `researchTopic()` streams a `grok-4.7` request with `xSearch({ from_date, to_date })` and `webSearch()` and a JSON schema in `text.format`. X Search takes whole days in UTC and the source found `to_date` effectively exclusive despite the docs, so the window ends tomorrow to include today.
- `usage.cost_usd` (converted from `usage.cost_in_usd_ticks`) arrives only when a request is done; a topic starts only if it fits under the cost cap (default $1, `--max-cost`) at the cost of the priciest topic so far.
- `client.voice.speak()` voices each script; `stripInvalidSpeechTags()` removes unknown tags and `stripCitations()` removes leftover citation markup. `client.voice.list()` lists the built-in voices.
- X Search is billed at $5 per 1,000 posts fetched, web search at $5 per 1,000 calls, and speech at $15 per million characters.
- Source: https://docs.grok.com/cookbook/examples/topics-to-morning-briefing (retrieved 2026-12-07)

## Related

- [X Search](../references/tools/x-search.md)
- [Web search](../references/tools/web-search.md)
- [Cost tracking](../references/getting-started/cost-tracking.md)
- [Voice overview](../references/media/voice-overview.md)
