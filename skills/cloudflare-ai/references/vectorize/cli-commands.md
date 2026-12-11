---
source: https://developers.cloudflare.com/vectorize/reference/cli-commands/
---

# CLI commands (Vectorize)

Command names used with Vectorize in the Cloudflare CLI (`cf`) and Wrangler; Wrangler flag tables live in the cloudflare-wrangler skill.

## Signature / Usage

Cloudflare CLI (`cf`):

```sh
cf vectorize create [options]
cf vectorize delete <index-name>
cf vectorize get <index-name>
cf vectorize info <index-name>
cf vectorize list
cf vectorize metadata-indexes create <index-name> [options]
cf vectorize metadata-indexes delete <index-name> [options]
cf vectorize metadata-indexes list [options]
cf vectorize vectors bulk-delete [options]
cf vectorize vectors bulk-get [options]
cf vectorize vectors insert <index-name> [options]
cf vectorize vectors list [options]
cf vectorize vectors query <index-name> [options]
cf vectorize vectors upsert <index-name> [options]
```

Wrangler:

```sh
npx wrangler vectorize create <NAME>
```

## Options / Props

The table below lists the Wrangler commands. `cf` equivalents: `create` (`--name`, `--index-config-dimensions`, `--index-config-metric` `cosine` / `euclidean` / `dot-product`, `--index-config-preset`, `--description`), `metadata-indexes create <index-name> --property-name <name> --index-type string|number|boolean`, `vectors list --index-name <name> --result-count <n> --cursor <cursor>`, `vectors insert|upsert <index-name> --file <ndjson>`; every `cf` command also accepts `--dry-run` and `--body <json>`.

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `vectorize create` | command | — | Create an index (`--dimensions`, `--metric`, `--preset`, `--description`, `--json`, `--deprecated-v1`, `--use-remote`, `--update-config`, `--binding`). |
| `vectorize delete` | command | — | Delete an index (`--force` alias `-y`, `--deprecated-v1`). |
| `vectorize get` | command | — | Get an index by name. |
| `vectorize list` | command | — | List indexes. |
| `vectorize list-vectors` | command | — | List vector IDs (`--count` 1-1000, `--cursor`, `--json`). |
| `vectorize query` | command | — | Query an index (`--vector`, `--vector-id`, `--top-k` default 5, `--return-values` default false, `--return-metadata` default none, `--namespace`, `--filter`). |
| `vectorize insert` | command | — | Insert vectors from an NDJSON `--file` (`--batch-size` default 1000). |
| `vectorize upsert` | command | — | Upsert vectors from an NDJSON `--file` (`--batch-size` default 5000). |
| `vectorize get-vectors` | command | — | Fetch vectors by `--ids`. |
| `vectorize delete-vectors` | command | — | Delete vectors by `--ids`. |
| `vectorize info` | command | — | Index details, including last processed mutation. |
| `vectorize create-metadata-index` | command | — | Enable filtering on `--propertyName` with `--type` string, number, or boolean. |
| `vectorize list-metadata-index` | command | — | List metadata indexes. |
| `vectorize delete-metadata-index` | command | — | Delete a metadata index by `--propertyName`. |

## Notes

- Source: https://developers.cloudflare.com/vectorize/reference/cli-commands/ (cloudflare-docs production e254aca, retrieved 2026-12-10). The page was previously `/vectorize/reference/wrangler-commands/`. Vectorize CLI commands operate on remote indexes; Vectorize does not support `--local`.
- Full per-flag documentation and global flags: cloudflare-wrangler skill, commands/vectorize.md.
- Guides write the property flag as `--property-name`; the command reference writes `--propertyName`.

## Related

- [Binding API](./binding-api.md)
- [Create indexes](./create-indexes.md)
- [List vectors](./list-vectors.md)
- [Metadata filtering](./metadata-filtering.md)
