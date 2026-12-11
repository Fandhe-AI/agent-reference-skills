---
source: https://developers.cloudflare.com/workers/wrangler/commands/workers-for-platforms/
---

# Workers for Platforms

Wrangler commands for managing Workers for Platforms dispatch namespaces.

## Signature / Usage

```sh
npx wrangler dispatch-namespace list
npx wrangler dispatch-namespace get <NAME>
npx wrangler dispatch-namespace create <NAME>
npx wrangler dispatch-namespace delete <NAME>
```

## Options / Props

| Command | Argument | Type | Required | Description |
| --- | --- | --- | --- | --- |
| `dispatch-namespace list` | — | — | — | List all dispatch namespaces |
| `dispatch-namespace get` | `<NAME>` | string | yes | Name of the dispatch namespace (Get information about a dispatch namespace) |
| `dispatch-namespace create` | `<NAME>` | string | yes | Name of the dispatch namespace (Create a dispatch namespace) |
| `dispatch-namespace delete` | `<NAME>` | string | yes | Name of the dispatch namespace (Delete a dispatch namespace) |

## Notes

- You must delete all user Workers in the dispatch namespace before it can be deleted.
- Each command also accepts the global flags; see the global flags page.
- Removed from this page: `dispatch-namespace rename`. The official page no longer documents it and states that you cannot rename a dispatch namespace; `wrangler dispatch-namespace rename` returns error `100413`. To use a different name, create a new namespace (see the Workers for Platforms dispatch namespace documentation).
- Source: https://developers.cloudflare.com/workers/wrangler/commands/workers-for-platforms/ (cloudflare-docs production `e254aca`, fetched 2026-12-10)

## Related

- [Global flags](./global-flags.md)
- [Workers](./workers.md)
