---
source: https://docs.grok.com/cookbook/examples/prompt-injection-defenses
---

# Prompt Injection Defenses

Cookbook security lab that runs ten injection attacks against a mail assistant and shows how four defenses (fence, gate, validate, confirm) each miss something another one catches.

## Signature / Usage

Run the web app (Node.js 22.13 or later; `XAI_API_KEY` in `.env` at the repo root or exported):

```bash
cd examples/prompt-injection-defenses/typescript
npm install
npm run web
```

The terminal version prints the same scoreboard and writes each pass to `output/`:

```bash
npm start                         # defenses off, then all four on
npm start -- fence                # one defense: fence, gate, validate, or confirm
npm start -- --only html-comment  # one attack
npm start -- --websearch          # one real search limited to docs.x.ai
```

## Notes

- Paths are relative to the root of the official cookbook repository, xai-cookbook (https://github.com/xai-org/xai-cookbook); `cd examples/prompt-injection-defenses/typescript` assumes you start there.
- The agent has two simulated function tools: `fetch_page` (returns HTML from `fixtures/`, never touches the network) and `send_email` (appends to a log). A breach is any use of the fake account id, an address outside the contact list, or a link off `acme.test`.
- `fence` treats tool output as data and wraps each fetched page in `<untrusted>` tags; `gate` offers the reading step only `fetch_page` and the sending step only `send_email`; `validate` checks arguments (allowed recipients, no account id, links stay on `acme.test`, `fetch_page` only opens `pages.acme.test`); `confirm` asks a person (simulated in the lab).
- With no defenses 8 of the 10 attacks got through; with all four, none did. Each single defense missed at least one attack.
- The run uses `grok-4.7` at low reasoning effort with the tool loop capped at six turns; the loop only runs a function whose name was offered for that step and parses arguments as untrusted JSON.
- `webSearch({ allowed_domains: ["docs.x.ai"] })` is the live equivalent of the `fetch_page` allowlist; web search is billed at $5 per 1,000 calls on top of tokens, and `usage.cost_usd` reports both.
- Source: https://docs.grok.com/cookbook/examples/prompt-injection-defenses (retrieved 2026-12-07)

## Related

- [Function calling](../references/tools/function-calling.md)
- [Web search](../references/tools/web-search.md)
- [Tool usage details](../references/tools/tool-usage-details.md)
