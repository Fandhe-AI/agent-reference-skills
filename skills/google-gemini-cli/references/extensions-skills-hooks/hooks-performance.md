---
source: https://geminicli.com/docs/hooks/best-practices#performance
---

# Hooks performance best practices

Keep hooks fast, cache expensive work, choose the right event, and filter with matchers.

## Signature / Usage

Adapted (not in the official docs): the source shows the sequential and the parallel form in one block, which declares `data1` and `data2` twice (a `SyntaxError`); the two forms are split into separate blocks.

```javascript
// Sequential operations are slower
const data1 = await fetch(url1).then((r) => r.json());
const data2 = await fetch(url2).then((r) => r.json());
```

```javascript
// Prefer parallel operations for better performance
// Start requests concurrently
const p1 = fetch(url1).then((r) => r.json());
const p2 = fetch(url2).then((r) => r.json());

// Wait for all results
const [data1, data2] = await Promise.all([p1, p2]);
```

Caching:

```javascript
const fs = require('fs');
const path = require('path');

const CACHE_FILE = '.gemini/hook-cache.json';

function readCache() {
  try {
    return JSON.parse(fs.readFileSync(CACHE_FILE, 'utf8'));
  } catch {
    return {};
  }
}

function writeCache(data) {
  fs.writeFileSync(CACHE_FILE, JSON.stringify(data, null, 2));
}

async function main() {
  const cache = readCache();
  const cacheKey = `tool-list-${(Date.now() / 3600000) | 0}`; // Hourly cache

  if (cache[cacheKey]) {
    // Write JSON to stdout
    console.log(JSON.stringify(cache[cacheKey]));
    return;
  }

  // Expensive operation
  const result = await computeExpensiveResult();
  cache[cacheKey] = result;
  writeCache(cache);

  console.log(JSON.stringify(result));
}
```

Matcher filtering:

```json
{
  "matcher": "write_file|replace",
  "hooks": [
    {
      "name": "validate-writes",
      "type": "command",
      "command": "./validate.sh"
    }
  ]
}
```

## Notes

- Hooks run synchronously, so slow hooks delay the agent loop.
- Adapted from the official docs: the sequential and parallel `fetch` examples are one block in the source and redeclare `data1` / `data2`; they are shown as two blocks, each a fragment inside an `async` function (or an ES module, for top-level `await`).
- Cache especially for hooks that run frequently (like `BeforeTool` or `AfterModel`).
- `AfterAgent` fires once per turn after the model finishes its final response (quality validation, retries, final logging). `AfterModel` fires after every chunk of LLM output (real-time redaction, PII filtering, monitoring). If you only need the final completion, use `AfterAgent`.
- Instead of matching all tools with `*`, specify only the tools you need; this saves the overhead of spawning a process for irrelevant events.
- For large inputs (like `AfterModel` with a large context), standard JSON parsing can be slow; if you need one field, consider streaming parsers or lightweight extraction, though for most shell scripts `jq` is sufficient.
- Gemini CLI hooks are a separate system from Claude Code hooks (anthropic-claude-code-extend), OpenAI Codex hooks (openai-codex), and OpenCode plugin hooks (opencode-usage).
- Source: https://geminicli.com/docs/hooks/best-practices (v0.72.1, retrieved 2026-12-07)

## Related

- [hooks-debugging.md](./hooks-debugging.md)
- [hooks-development-practices.md](./hooks-development-practices.md)
