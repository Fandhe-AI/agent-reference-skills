---
source: https://developers.cloudflare.com/ai-search/cli-commands/
---

# CLI commands (ai-search)

Manage AI Search instances, namespaces, items, indexing jobs, and tokens from the command line with the Cloudflare CLI (`cf`) or Wrangler.

## Signature / Usage

Cloudflare CLI (`cf`) command list (every command also takes `--dry-run` and `--body <json>`; instance commands take `--namespace`, default `default`):

```sh
cf ai-search chat-completions <instance-id> [options]
cf ai-search create <id> [options]
cf ai-search delete <instance-id> [options]
cf ai-search get <instance-id> [options]
cf ai-search list [options]
cf ai-search move <instance-id> [options]
cf ai-search multi-chat-completions [options]
cf ai-search multi-search [query] [options]
cf ai-search purge-cache <instance-id> [options]
cf ai-search search <instance-id> [query] [options]
cf ai-search stats <instance-id> [options]
cf ai-search update <instance-id> [options]
cf ai-search items chunks <item-id> [options]
cf ai-search items delete <item-id> [options]
cf ai-search items download <item-id> [options]
cf ai-search items get <item-id> [options]
cf ai-search items list [options]
cf ai-search items logs <item-id> [options]
cf ai-search items sync <item-id> [options]
cf ai-search items upload <instance-id> [options]
cf ai-search items upsert <instance-id> [options]
cf ai-search jobs cancel <job-id> [options]
cf ai-search jobs create <instance-id> [options]
cf ai-search jobs get <job-id> [options]
cf ai-search jobs list [options]
cf ai-search jobs logs <job-id> [options]
cf ai-search namespace create <namespace> [options]
cf ai-search namespace delete <namespace>
cf ai-search namespace get <namespace>
cf ai-search namespace list [options]
cf ai-search namespace update <namespace> [options]
cf ai-search tokens create <name> [options]
cf ai-search tokens delete <token-id>
cf ai-search tokens get <token-id>
cf ai-search tokens list [options]
cf ai-search tokens update <token-id> [options]
```

Wrangler commands:

```sh
npx wrangler ai-search list
npx wrangler ai-search create <NAME>
npx wrangler ai-search get <NAME>
npx wrangler ai-search update <NAME>
npx wrangler ai-search delete <NAME>
npx wrangler ai-search stats <NAME>
npx wrangler ai-search search <NAME> --query "What is Cloudflare?"
npx wrangler ai-search namespace list
npx wrangler ai-search namespace create <NAME>
npx wrangler ai-search namespace get <NAME>
npx wrangler ai-search namespace update <NAME>
npx wrangler ai-search namespace delete <NAME>
npx wrangler ai-search jobs list <NAME>
npx wrangler ai-search jobs create <NAME>
npx wrangler ai-search jobs get <NAME> <JOB-ID>
npx wrangler ai-search jobs cancel <NAME> <JOB-ID>
npx wrangler ai-search jobs logs <NAME> <JOB-ID>
```

## Options / Props

Common to instance commands (`list`, `create`, `get`, `update`, `delete`, `stats`, `search`, `jobs *`):

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `--namespace`, `-n` | string | `default` | Namespace. Not offered on `namespace *` commands. For `create` the source lists no default. |
| `--json` | boolean | `false` | Clean JSON output (all commands except `delete`). |
| `--page` | number | `1` | Page number (`list`, `namespace list`, `jobs list`, `jobs logs`). |
| `--per-page` | number | — | Page size. |
| `--force`, `-y` | boolean | `false` | Skip confirmation (`delete`, `namespace delete`, `jobs cancel`). |

`create <NAME>` (name unique within its namespace):

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `--source` | string | — | R2 bucket name or web URL. |
| `--type` | string | — | Source type (`r2`, `web-crawler`). |
| `--parse-type` | string | `sitemap` | `web-crawler` only: `sitemap` or `discover`. |
| `--source-jurisdiction` | string | — | R2 jurisdiction (e.g. `eu`, `fedramp`); `--type r2` only. |
| `--embedding-model` | string | — | Embedding model. |
| `--generation-model` | string | — | LLM for chat completions. |
| `--chunk-size` | number | — | Min `64`. |
| `--chunk-overlap` | number | — | Chunk overlap. |
| `--max-num-results` | number | — | Max results per query. |
| `--reranking` | boolean | — | Enable reranking. |
| `--reranking-model` | string | — | Reranking model. |
| `--hybrid-search` | boolean | — | Enable hybrid search. |
| `--cache` | boolean | — | Response caching. |
| `--score-threshold` | number | — | 0 to 1. |
| `--prefix` | string | — | R2 key prefix. |
| `--include-items` | array | — | Glob patterns to include. |
| `--exclude-items` | array | — | Glob patterns to exclude. |
| `--custom-metadata` | array | — | `field_name:data_type` (`text`, `number`, `boolean`, `datetime`); repeatable. |
| `--custom-metadata-schema` | string | — | JSON file path (array of `{ field_name, data_type }`); exclusive with `--custom-metadata`. |

`update <NAME>`: `--generation-model`, `--chunk-size`, `--chunk-overlap`, `--max-num-results`, `--reranking`, `--reranking-model`, `--hybrid-search`, `--cache`, `--score-threshold`, and `--paused` (boolean, pause or resume). The official reference also lists `--embedding-model` here; see Notes.

`search <NAME>`:

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `--query` | string (required) | — | Search text. |
| `--max-num-results` | number | — | Override max results. |
| `--score-threshold` | number | — | Override min score (0-1). |
| `--reranking` | boolean | — | Override reranking. |
| `--filter` | array | — | `key=value`, repeatable (e.g. `--filter type=docs --filter lang=en`). |

`namespace list`: `--search` (string; filter by name or description). `namespace create` / `update`: `--description` (string, max 256 chars). `jobs create`: `--description` (string).

Global flags (every command): `--version`/`-v`, `--cwd`, `--config`/`-c`, `--env`/`-e`, `--env-file`, `--install-skills`, `--profile`.

## Notes

- Source: https://developers.cloudflare.com/ai-search/cli-commands/ (cloudflare-docs production e254aca, retrieved 2026-12-10). The page was previously "Wrangler CLI" at `/ai-search/wrangler-commands/`. The `cf` tab is auto-generated from the API and lists one flag per request field (for example `cf ai-search create` has `--source`, `--type`, `--embedding-model`, `--ai-search-model`, `--index-method-vector`, `--index-method-keyword`, `--indexing-options-file-summary`, `--indexing-options-keyword-tokenizer`, `--indexing-options-use-ocr`, `--source-params-*`, `--public-endpoint-params-*`); run `cf ai-search <command> --help` for the full flag list. The flag tables below describe the Wrangler commands.
- `cf ai-search create` infers `r2` when `--source` is a non-HTTP value and `web-crawler` for an HTTP(S) source; with no source and no type it creates a managed upload-only instance.
- Source inconsistency: the official Wrangler reference lists `--embedding-model` ("Update the embedding model") for `ai-search update`, but the configuration pages state the embedding model is set at creation and cannot be changed afterwards (it fixes the vector dimensions). Treat it as a `create` option; to change models, create a new instance.
- Corrected from the official docs: the source prints short aliases as `--v`, `--c`, `--e`, `--n`, `--y`; Wrangler short aliases are single-dash (`-v`, `-c`, `-e`, `-n`, `-y`).
- `jobs create` triggers a sync; user-triggered syncs have a 30 second cooldown.
- `ai-search create` can register the service API token for R2 sources automatically; see service-api-token.md.
- Wrangler install, config, and global behavior: cloudflare-wrangler skill.

## Related

- [Get started: CLI](./get-started-cli.md)
- [Syncing](./syncing.md)
- [Namespaces](./namespaces.md)
