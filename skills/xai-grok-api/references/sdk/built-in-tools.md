---
source: https://docs.grok.com/developers/sdk/typescript/tools
---

# Built-in tools (web search, X search, code execution, collections)

Server-side built-in tools that SpaceXSI executes during the response, constructed with typed helpers from `@grok/sdk/tools`.

## Signature / Usage

```typescript
import { Grok } from '@grok/sdk';
import { webSearch } from '@grok/sdk/tools';

const client = new Grok();

const response = await client.responses.create({
  model: 'grok-4.7',
  input: 'What are the latest developments in commercial spaceflight?',
  tools: [webSearch()],
});

console.log(response.toText());
console.log(response.usage.num_server_side_tools_used);
```

```typescript
import { xSearch } from '@grok/sdk/tools';

const response = await client.responses.create({
  model: 'grok-4.7',
  input: 'What has SpaceXSI announced on X since September 2026?',
  tools: [xSearch({ allowed_x_handles: ['xai'], from_date: '2026-09-01' })],
});
```

```typescript
await stream
  .on('server_tool_call', call => {
    if (call.type === 'custom_tool_call') console.log(call.name, call.input);
  })
  .done();
```

```typescript
import { codeExecution } from '@grok/sdk/tools';

const response = await client.responses.create({
  model: 'grok-4.7',
  input: 'What is the standard deviation of 12, 15, 19, 22, and 31?',
  tools: [codeExecution()],
});
```

```typescript
import { collectionsSearch } from '@grok/sdk/tools';

const response = await client.responses.create({
  model: 'grok-4.7',
  input: 'What does our refund policy say about digital purchases?',
  tools: [collectionsSearch({ vector_store_ids: ['your-collection-id'], max_num_results: 10 })],
});
```

## Options / Props

| Helper | Tool type | Description |
| --- | --- | --- |
| `webSearch()` | `web_search` | Searches the web; options include `allowed_domains`, `excluded_domains`, and `user_location`. |
| `xSearch()` | `x_search` | Searches posts on X; options include `allowed_x_handles`, `excluded_x_handles`, `from_date`, and `to_date`. |
| `codeExecution()` | `code_interpreter` | Writes and runs Python code in a sandbox. |
| `collectionsSearch()` | `file_search` | Searches collections listed in `vector_store_ids`. |
| `imageGeneration()` | `image_generation` | Creates or edits images within a response. |
| `mcp()` | `mcp` | Invokes tools on a remote MCP server at `server_url`, identified by `server_label`. |

## Notes

- Each helper returns a plain tool object, so you can also write `{ type: 'web_search' }` directly. The `Tool` type autocompletes known tool types and accepts newer types released after your SDK version, though only the helpers validate each tool's options. Full options: https://docs.grok.com/developers/tools/overview, https://docs.grok.com/developers/tools/web-search, https://docs.grok.com/developers/tools/x-search, https://docs.grok.com/developers/tools/code-execution, https://docs.grok.com/developers/tools/collections-search.
- X search: `allowed_x_handles` and `excluded_x_handles` each accept up to 20 handles and cannot be combined. Set `enable_image_understanding` or `enable_video_understanding` to let the model inspect media in posts. `to_date` is exclusive, so a single day spans from that date to the next (`xSearch({ from_date: '2026-10-01', to_date: '2026-10-02' })`). When dates are omitted, the model selects the range.
- When streaming, each finished X search arrives in the `'server_tool_call'` listener as a `custom_tool_call` whose `name` is the search executed (such as `x_keyword_search`) and whose `input` is a JSON string of search arguments.
- The code execution sandbox ships with common Python libraries installed, and `codeExecution()` takes no options.
- Source: https://docs.grok.com/developers/sdk/typescript/tools (retrieved 2026-12-07)

## Related

- [Remote MCP tool](https://docs.grok.com/developers/sdk/typescript/tools)
- [Image generation tool](https://docs.grok.com/developers/sdk/typescript/tools)
- [Function calling](https://docs.grok.com/developers/sdk/typescript/tools)
