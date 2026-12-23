---
source: https://developers.cloudflare.com/r2/reference/cli-commands/
---

# R2 CLI commands

R2 commands in the Cloudflare CLI (`cf r2 ...`) and Wrangler (`wrangler r2 ...`). General Wrangler usage and configuration belong to the cloudflare-wrangler skill.

## Signature / Usage

### Cloudflare CLI (`cf`)

`cf r2` commands manage buckets, objects, temporary credentials, and Super Slurper migrations. They operate on remote R2 resources by default; pass `--local` to `cf r2 objects` commands to target local development state instead.

```sh
cf r2 buckets cors delete <bucket-name> [options]
cf r2 buckets cors get <bucket-name> [options]
cf r2 buckets cors replace <bucket-name> [options]
cf r2 buckets create [options]
cf r2 buckets delete <bucket-name> [options]
cf r2 buckets domains custom create <bucket-name> [options]
cf r2 buckets domains custom delete <domain> [options]
cf r2 buckets domains custom edit <domain> [options]
cf r2 buckets domains custom get <domain> [options]
cf r2 buckets domains custom list [options]
cf r2 buckets domains managed get <bucket-name> [options]
cf r2 buckets domains managed replace <bucket-name> [options]
cf r2 buckets edit <bucket-name> [options]
cf r2 buckets event-notifications create <queue-id> [options]
cf r2 buckets event-notifications delete <queue-id> [options]
cf r2 buckets event-notifications get <queue-id> [options]
cf r2 buckets event-notifications list [options]
cf r2 buckets get <bucket-name> [options]
cf r2 buckets jobs create <bucket-name> [options]
cf r2 buckets jobs get <job-id> [options]
cf r2 buckets jobs list [options]
cf r2 buckets lifecycle get <bucket-name> [options]
cf r2 buckets lifecycle replace <bucket-name> [options]
cf r2 buckets list [options]
cf r2 buckets local-uploads get <bucket-name>
cf r2 buckets local-uploads replace <bucket-name> [options]
cf r2 buckets locks delete <bucket-name> [options]
cf r2 buckets locks get <bucket-name> [options]
cf r2 buckets locks replace <bucket-name> [options]
cf r2 buckets metrics list
cf r2 buckets sippy disable <bucket-name> [options]
cf r2 buckets sippy enable <bucket-name> [options]
cf r2 buckets sippy get <bucket-name> [options]
cf r2 objects bulk-delete [options]
cf r2 objects delete <object-key> [options]
cf r2 objects get <object-key> [options]
cf r2 objects list [options]
cf r2 objects put <object-key> [options]
cf r2 temporary-credentials create [options]
cf r2 super-slurper connectivity-precheck source [options]
cf r2 super-slurper connectivity-precheck target [options]
cf r2 super-slurper jobs abort <job-id>
cf r2 super-slurper jobs create [options]
cf r2 super-slurper jobs delete <job-id>
cf r2 super-slurper jobs get <job-id>
cf r2 super-slurper jobs list [options]
cf r2 super-slurper jobs logs list [options]
cf r2 super-slurper jobs pause <job-id>
cf r2 super-slurper jobs progress <job-id>
cf r2 super-slurper jobs resume <job-id>
```

### Wrangler

```sh
npx wrangler r2 bucket create <NAME>
npx wrangler r2 bucket info <BUCKET>
npx wrangler r2 bucket delete <BUCKET>
npx wrangler r2 bucket list
npx wrangler r2 bucket cors set <BUCKET> --file <FILE>
npx wrangler r2 bucket cors delete <BUCKET>
npx wrangler r2 bucket cors list <BUCKET>
npx wrangler r2 bucket dev-url enable <BUCKET>
npx wrangler r2 bucket dev-url disable <BUCKET>
npx wrangler r2 bucket dev-url get <BUCKET>
npx wrangler r2 bucket domain add <BUCKET> --domain <DOMAIN> --zone-id <ZONE_ID>
npx wrangler r2 bucket domain remove <BUCKET> --domain <DOMAIN>
npx wrangler r2 bucket domain update <BUCKET> --domain <DOMAIN>
npx wrangler r2 bucket domain get <BUCKET> --domain <DOMAIN>
npx wrangler r2 bucket domain list <BUCKET>
npx wrangler r2 bucket lifecycle add <BUCKET> [NAME] [PREFIX]
npx wrangler r2 bucket lifecycle remove <BUCKET> --name <RULE>
npx wrangler r2 bucket lifecycle list <BUCKET>
npx wrangler r2 bucket lifecycle set <BUCKET> --file <FILE>
npx wrangler r2 bucket lock add <BUCKET> [NAME] [PREFIX]
npx wrangler r2 bucket lock remove <BUCKET> --name <RULE>
npx wrangler r2 bucket lock list <BUCKET>
npx wrangler r2 bucket lock set <BUCKET> --file <FILE>
npx wrangler r2 bucket notification create <BUCKET> --event-types <TYPE> --queue <QUEUE>
npx wrangler r2 bucket notification delete <BUCKET> --queue <QUEUE>
npx wrangler r2 bucket notification list <BUCKET>
npx wrangler r2 bucket sippy enable <NAME>
npx wrangler r2 bucket sippy disable <NAME>
npx wrangler r2 bucket sippy get <NAME>
npx wrangler r2 object get <OBJECTPATH>
npx wrangler r2 object put <OBJECTPATH>
npx wrangler r2 object delete <OBJECTPATH>
npx wrangler basin catalog enable <BUCKET_NAME>
npx wrangler basin catalog disable <BUCKET_NAME>
npx wrangler basin catalog get <BUCKET_NAME>
npx wrangler basin catalog compaction enable my-bucket --token <TOKEN>
npx wrangler basin catalog compaction enable my-bucket my-namespace my-table --target-size 256
npx wrangler basin catalog compaction disable my-bucket
npx wrangler basin catalog compaction disable my-bucket my-namespace my-table
npx wrangler basin catalog snapshot-expiration enable <BUCKET_NAME>
npx wrangler basin catalog snapshot-expiration disable <BUCKET_NAME>
```

## Options / Props

### `cf` commands and flags

All `cf` commands also accept `--dry-run` (validate and show what would happen without executing); commands that take a request body accept `--body` (raw JSON). Full per-flag descriptions: https://developers.cloudflare.com/r2/reference/cli-commands/

| Command | Flags |
|---------|-------|
| `cf r2 buckets cors delete <bucket-name>` | `--cf-r2-jurisdiction`, `--force` |
| `cf r2 buckets cors get <bucket-name>` | `--cf-r2-jurisdiction` |
| `cf r2 buckets cors replace <bucket-name>` | `--cf-r2-jurisdiction`, `--rules`, `--force` |
| `cf r2 buckets create` | `--cf-r2-jurisdiction`, `--location-hint`, `--name` (required), `--storage-class` |
| `cf r2 buckets delete <bucket-name>` | `--cf-r2-jurisdiction`, `--force` |
| `cf r2 buckets domains custom create <bucket-name>` | `--cf-r2-jurisdiction`, `--ciphers`, `--domain` (required), `--enabled` (required), `--min-tls`, `--zone-id` (required) |
| `cf r2 buckets domains custom delete <domain>` | `--bucket-name` (required), `--cf-r2-jurisdiction`, `--force` |
| `cf r2 buckets domains custom edit <domain>` | `--bucket-name` (required), `--cf-r2-jurisdiction`, `--ciphers`, `--enabled`, `--min-tls` |
| `cf r2 buckets domains custom get <domain>` | `--bucket-name` (required), `--cf-r2-jurisdiction` |
| `cf r2 buckets domains custom list` | `--bucket-name` (required), `--cf-r2-jurisdiction` |
| `cf r2 buckets domains managed get <bucket-name>` | `--cf-r2-jurisdiction` |
| `cf r2 buckets domains managed replace <bucket-name>` | `--cf-r2-jurisdiction`, `--enabled` (required), `--force` |
| `cf r2 buckets edit <bucket-name>` | `--cf-r2-jurisdiction`, `--cf-r2-storage-class` (required) |
| `cf r2 buckets event-notifications create <queue-id>` | `--bucket-name` (required), `--cf-r2-jurisdiction`, `--rules` (required) |
| `cf r2 buckets event-notifications delete <queue-id>` | `--bucket-name` (required), `--cf-r2-jurisdiction`, `--rule-ids`, `--force` |
| `cf r2 buckets event-notifications get <queue-id>` | `--bucket-name` (required), `--cf-r2-jurisdiction` |
| `cf r2 buckets event-notifications list` | `--bucket-name` (required), `--cf-r2-jurisdiction` |
| `cf r2 buckets get <bucket-name>` | `--cf-r2-jurisdiction` |
| `cf r2 buckets jobs create <bucket-name>` | `--cf-r2-jurisdiction`, `--cf-r2-data-catalog-check`, `--job-type` (required), `--prefix`, `--destination-storage-class`, `--source-storage-class`, `--force` |
| `cf r2 buckets jobs get <job-id>` | `--bucket-name` (required), `--cf-r2-jurisdiction` |
| `cf r2 buckets jobs list` | `--bucket-name` (required), `--job-type`, `--status`, `--max-keys`, `--continuation-token`, `--cf-r2-jurisdiction` |
| `cf r2 buckets lifecycle get <bucket-name>` | `--cf-r2-jurisdiction` |
| `cf r2 buckets lifecycle replace <bucket-name>` | `--cf-r2-jurisdiction`, `--rules`, `--force` |
| `cf r2 buckets list` | `--name-contains`, `--start-after`, `--per-page`, `--order`, `--direction`, `--cursor`, `--cf-r2-jurisdiction` |
| `cf r2 buckets local-uploads get <bucket-name>` | none |
| `cf r2 buckets local-uploads replace <bucket-name>` | `--enabled` (required) |
| `cf r2 buckets locks delete <bucket-name>` | `--cf-r2-jurisdiction`, `--force` |
| `cf r2 buckets locks get <bucket-name>` | `--cf-r2-jurisdiction` |
| `cf r2 buckets locks replace <bucket-name>` | `--cf-r2-jurisdiction`, `--rules`, `--force` |
| `cf r2 buckets metrics list` | none |
| `cf r2 buckets sippy disable <bucket-name>` | `--cf-r2-jurisdiction`, `--force` |
| `cf r2 buckets sippy enable <bucket-name>` | `--cf-r2-jurisdiction`, `--destination-access-key-id`, `--destination-provider`, `--destination-secret-access-key`, `--source-access-key-id`, `--source-bucket`, `--source-provider`, `--source-region`, `--source-secret-access-key`, `--source-client-email`, `--source-private-key`, `--source-bucket-url`, `--source-account-key`, `--source-account-name`, `--source-container`, `--source-sas-token` |
| `cf r2 buckets sippy get <bucket-name>` | `--cf-r2-jurisdiction` |
| `cf r2 objects bulk-delete` | `--bucket-name` (required), `--prefix` (deprecated, use a `prefixDelete` job via `cf r2 buckets jobs create`), `--cf-r2-jurisdiction`, `--cf-r2-data-catalog-check`, `--force` |
| `cf r2 objects delete <object-key>` | `--bucket-name` (required), `--cf-r2-jurisdiction`, `--force` |
| `cf r2 objects get <object-key>` | `--bucket-name` (required), `--cf-r2-jurisdiction`, `--if-none-match`, `--if-modified-since`, `--text` |
| `cf r2 objects list` | `--bucket-name` (required), `--per-page`, `--prefix`, `--delimiter`, `--cursor`, `--start-after`, `--cf-r2-jurisdiction` |
| `cf r2 objects put <object-key>` | `--bucket-name` (required), `--cf-r2-jurisdiction`, `--content-type`, `--content-length`, `--cf-r2-storage-class`, `--file` |
| `cf r2 temporary-credentials create` | `--cf-r2-jurisdiction`, `--actions`, `--bucket` (required), `--objects`, `--parent-access-key-id` (required), `--permission`, `--prefixes`, `--ttl-seconds` (required, default 900) |
| `cf r2 super-slurper connectivity-precheck source` | `--bucket` (required), `--endpoint`, `--keys`, `--path-prefix`, `--region`, `--secret-access-key-id`, `--secret-secret-access-key`, `--secret-client-email`, `--secret-private-key`, `--vendor` (required), `--jurisdiction` |
| `cf r2 super-slurper connectivity-precheck target` | `--bucket` (required), `--jurisdiction`, `--secret-access-key-id` (required), `--secret-secret-access-key` (required), `--vendor` (required) |
| `cf r2 super-slurper jobs abort <job-id>` | `--force` |
| `cf r2 super-slurper jobs abort-all` | `--force` |
| `cf r2 super-slurper jobs create` | `--overwrite`, `--source-bucket`, `--source-endpoint`, `--source-keys`, `--source-path-prefix`, `--source-region`, `--source-secret-access-key-id`, `--source-secret-secret-access-key`, `--source-secret-client-email`, `--source-secret-private-key`, `--source-vendor`, `--source-jurisdiction`, `--target-bucket`, `--target-jurisdiction`, `--target-secret-access-key-id`, `--target-secret-secret-access-key`, `--target-vendor` |
| `cf r2 super-slurper jobs delete <job-id>` | `--force` |
| `cf r2 super-slurper jobs get <job-id>` | none |
| `cf r2 super-slurper jobs list` | `--limit`, `--offset` |
| `cf r2 super-slurper jobs logs list` | `--job-id` (required), `--limit`, `--offset` |
| `cf r2 super-slurper jobs pause <job-id>` | none |
| `cf r2 super-slurper jobs progress <job-id>` | none |
| `cf r2 super-slurper jobs resume <job-id>` | none |

### Wrangler commands

| Command | Option | Description |
| --- | --- | --- |
| `r2 bucket create` | `--location` | Optional location hint for geographic placement |
| | `--storage-class`, `--s` | Default storage class for objects uploaded to this bucket |
| | `--jurisdiction`, `--J` | Jurisdiction where the bucket will be created |
| | `--use-remote` | Use a remote binding when adding the new resource to your config |
| | `--update-config` | Automatically update your config file with the new resource |
| | `--binding` | Binding name of this resource in your Worker |
| `r2 bucket info` | `--json` | Return bucket information as JSON (default false) |
| `r2 bucket cors set` | `--file` (required) | Path to the JSON file with the CORS configuration |
| | `--force`, `--y` | Skip confirmation |
| `r2 bucket domain add` | `--domain` (required), `--zone-id` (required) | Custom domain and its zone ID |
| | `--min-tls` | Minimum TLS version (defaults to 1.0 if not set) |
| `r2 bucket domain remove`, `r2 bucket domain get` | `--domain` (required) | Custom domain to remove / get |
| `r2 bucket domain update` | `--domain` (required), `--min-tls` | Update minimum TLS version |
| `r2 bucket lifecycle add` | `[NAME]` (alias `--id`), `[PREFIX]` | Unique rule name; prefix condition (empty for all prefixes) |
| | `--expire-days` / `--expire-date` | Expire objects after N days / after YYYY-MM-DD |
| | `--ia-transition-days` / `--ia-transition-date` | Transition to Infrequent Access after N days / after YYYY-MM-DD |
| | `--abort-multipart-days` | Abort incomplete multipart uploads after N days |
| | `--force`, `--y` | Skip confirmation and Basin Catalog validation prompt |
| `r2 bucket lifecycle remove`, `r2 bucket lock remove` | `--name` (alias `--id`, required) | Unique name of the rule to remove |
| `r2 bucket lifecycle set`, `r2 bucket lock set` | `--file` (required) | Path to the JSON configuration file |
| `r2 bucket lock add` | `--retention-days` / `--retention-date` / `--retention-indefinite` | Retain for N days / until YYYY-MM-DD / indefinitely |
| | `[PREFIX]` | Prefix condition (set to "" for all prefixes) |
| `r2 bucket notification create` | `--event-types` (alias `--event-type`, required) | `object-create` or `object-delete` |
| | `--queue` (required) | Queue receiving the messages |
| | `--prefix`, `--suffix` | Object prefix / suffix filters (regular expressions not supported) |
| | `--description` | Description for identifying the rule |
| `r2 bucket notification delete` | `--queue` (required), `--rule` | Queue of the rule; ID of the rule (without it, all rules for bucket and queue are deleted) |
| `r2 bucket sippy enable` | `--provider` (`"AWS"` or `"GCS"`), `--bucket` | Upstream provider and bucket |
| | `--region`, `--access-key-id`, `--secret-access-key` | AWS provider only |
| | `--service-account-key-file`, `--client-email`, `--private-key` | GCS provider only |
| | `--r2-access-key-id`, `--r2-secret-access-key` | Credentials for this R2 bucket |
| `r2 bucket cors delete`, `r2 bucket dev-url enable/disable`, `r2 bucket domain add/remove`, `r2 bucket lock add/set` | `--force` (`--y`) | Skip confirmation |
| `r2 bucket lifecycle set` | `--force` (`--y`) | Skip confirmation and Basin Catalog validation prompt |
| `r2 object delete` | `--force` (`--y`) | Skip Basin Catalog validation prompt |
| `r2 object get` | `<OBJECTPATH>` (`{bucket}/{key}`), `--file`/`--f`, `--pipe`/`--p` | Destination file; pipe to stdout |
| `r2 object put` | `--file`/`--f`, `--pipe`/`--p` | Path of file to upload; read from pipe |
| | `--content-type` (`--ct`), `--content-disposition` (`--cd`), `--content-encoding` (`--ce`), `--content-language` (`--cl`), `--cache-control` (`--cc`), `--expires` | HTTP metadata |
| | `--storage-class` (`--s`) | Storage class of the object |
| | `--force` (`--y`) | Skip Basin Catalog validation prompt |
| `r2 object get/put/delete` | `--local`, `--remote`, `--persist-to` | Local storage, remote storage, local persistence directory |

All `r2 bucket` commands also accept `--jurisdiction` (`--J`); `r2 object` commands accept `--jurisdiction` for the object's jurisdiction.

Global flags: `--version` (`-v`), `--cwd`, `--config` (`-c`), `--env` (`-e`), `--env-file`, `--install-skills` (default false), `--profile`.

## Notes

- Source: https://developers.cloudflare.com/r2/reference/cli-commands/ (cloudflare-docs production `71961e3c3c7862e3c5f3cad99e20e1c41f1a3466`, retrieved 2026-12-24). The page was renamed from `wrangler-commands` to `cli-commands` and now documents `cf` alongside Wrangler.
- Corrected from the official docs: the official global-flags block writes the aliases as `--v`, `--c` and `--e`; the real Wrangler short aliases are single-dash `-v`, `-c` and `-e`.
- Docs inconsistency: other R2 pages show `lifecycle remove` / `lock remove` with `--id <RULE_ID>` and `notification create` with `--event-type`; this reference lists `--name` (alias `--id`) and `--event-types` (alias `--event-type`), so both spellings work.
- `r2 bucket local-uploads enable|disable <BUCKET_NAME>` is documented on the Local uploads page but not listed on this Wrangler commands page.

## Related

- [Create new buckets](./buckets-create.md)
- [Object lifecycles](./buckets-object-lifecycles.md)
- [Bucket locks](./buckets-bucket-locks.md)
- [Event notifications](./buckets-event-notifications.md)
- [Sippy](./data-migration-sippy.md)
- [Local uploads](./buckets-local-uploads.md)
