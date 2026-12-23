---
source: https://developers.cloudflare.com/cf/agents/
---

# Use cf with coding agents

Coding agents can use `cf` to work with your Cloudflare account. Commands return JSON and describe their own inputs, so an agent can find and run the right command without prior knowledge of `cf`.

## Signature / Usage

### Setup

Install `cf` globally so every agent session can run it. Inside a project that installs `cf` as a dependency, the global command runs the project's copy.

```sh
npm install --global cf
```

Sign in. Sign-in opens a browser page where a person approves access, so that step is completed by the user. Unattended agents use an API token instead.

```sh
cf auth login
```

### Find commands

`cf` has more than 2,900 commands. Instead of reading help for every product, an agent can describe the task, inspect the best match, and then run it.

```sh
cf cli search "create D1 database"
```

The search runs locally and needs no credentials. Put the task in quotes. `cf cli search` takes the whole task as one argument, and unquoted words after the first fail as unknown commands. It returns up to five matches as a JSON array, best match first. These are the first two matches for this search:

```json
[
  {
    "command": "cf d1 create",
    "summary": "Create D1 Database"
  },
  {
    "command": "cf d1 update",
    "summary": "Update D1 Database"
  }
]
```

Inspect the API request of the chosen command:

```sh
cf schema d1 create
```

Preview the request with `--dry-run`, then run the command without it:

```sh
cf d1 create --name my-database --dry-run
```

### Find Cloudflare documentation

`cf docs search` finds guides, tutorials, and examples across Cloudflare products. The search uses live Cloudflare documentation and requires an Internet connection, but no Cloudflare login. It returns up to five ranked JSON results, each with a `title`, `description`, and `url`. Put the query in quotes.

```sh
cf docs search "proxy a DNS record"
```

Fetch a result's URL with the `Accept: text/markdown` header to read the complete page as Markdown:

```sh
curl -H "Accept: text/markdown" \
  https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/baseline/proxy-dns-records/
```

Use `cf cli search` to find commands and `cf docs search` to find documentation. Keep both kinds of search generic: do not include account IDs, domains, email addresses, tokens, or other identifying information.

### Paginate list results

Paginated `cf` list commands print page items on standard output and write API pagination metadata to standard error as a single line prefixed with `result_info:`:

```txt
result_info: {"page":1,"per_page":20,"count":20,"total_count":45,"total_pages":3}
```

Omit `--quiet` (`-q`) when reading pagination metadata, because `--quiet` suppresses the `result_info:` line. Do not merge `stderr` into `stdout` with `2>&1` when piping to `jq` or a JSON parser.

The following example captures `stdout` and `stderr` separately and paginates `cf d1 list` without assuming `total_pages` is present:

```sh
page=1
per_page=50

while :; do
  items_file=$(mktemp)
  err_file=$(mktemp)

  if ! cf d1 list --page "$page" --per-page "$per_page" >"$items_file" 2>"$err_file"; then
    cat "$err_file" >&2
    rm -f "$items_file" "$err_file"
    exit 1
  fi

  # Process page items from standard output
  jq -r '.[].name' "$items_file"

  count=$(jq 'length' "$items_file")
  count=${count:-0}
  result_info=$(sed -n 's/^result_info: //p' "$err_file" | tail -n 1)
  rm -f "$items_file" "$err_file"

  # Use total_pages when present, otherwise derive it from total_count and per_page
  total_pages=$(printf '%s' "$result_info" | jq -r '
    .total_pages // (
      if (.total_count != null and (.per_page // 0) > 0)
      then (((.total_count + .per_page - 1) / .per_page) | floor)
      else empty
      end
    )
  ')
  page_size=$(printf '%s' "$result_info" | jq -r '.per_page // empty')
  page_size=${page_size:-$per_page}

  if [ -n "$total_pages" ] && [ "$page" -ge "$total_pages" ]; then
    break
  fi
  if [ "$count" -eq 0 ] || [ "$count" -lt "$page_size" ]; then
    break
  fi

  page=$((page + 1))
done
```

### Work in Wrangler projects

To migrate a project with an agent, ask it to follow these steps. Preview the migration without writing files:

```sh
cf migrate --dry-run
```

Run the migration:

```sh
cf migrate
```

Then resolve the `TODO(@cloudflare)` comments in the generated `cloudflare.config.ts`; choices that cannot be made automatically go back to the user. The build fails until every required item is resolved.

## Options / Props

### Command output

| Output | Behavior |
| --- | --- |
| Results | Standard output, as JSON. When standard output is not a terminal, it contains only the result. |
| Messages, pagination metadata, errors | Standard error. A failed command exits with a non-zero status. |
| Lists | Page items as JSON (usually an array, or an object wrapping the items), one page per call. Paging options differ between commands, so check `--help`. |
| Changes that return no data | Print nothing to standard output. |
| Raw content (an R2 object, an image from a Workers AI model) | Unchanged on standard output. Redirect it to a file. |
| JSON formatting | Indented whether or not standard output is a terminal. Colors only in a terminal. |

### `cf schema` result

| Field | Description |
| --- | --- |
| `operationId`, `httpMethod`, `path` | The API request that the command sends. |
| `pathParams`, `queryParams` | Parameters under their API names, such as `account_id`, with type and whether required. |
| `hasRequestBody`, `requestBodyFields` | Body fields that the command also accepts as options, under the option names, with a description. A field inside an object gets a combined name, such as `read-replication-mode` for `read_replication.mode`, and array fields show the type `string`. |

`cf schema` covers generated API commands. For a command's arguments and options, or for a command such as `cf deploy`, run the command with `--help`. For some bodies, the field list is incomplete or empty; pass the complete body with `--body` and check the API reference for its shape.

### Pagination stop conditions

| Condition | Action |
| --- | --- |
| `total_pages` present | Use it. |
| `total_pages` absent, `total_count` and `per_page` present | Ceiling division: `Math.ceil(total_count / per_page)`. |
| Empty list, empty output, or fewer items than the page size | Stop. |
| Cursor-based commands | Pass `result_info.cursor` on the next call; stop when it is absent or empty. |

Some endpoints omit `result_info` altogether, so determine when to stop defensively.

## Notes

- Source: https://developers.cloudflare.com/cf/agents/ (cloudflare-docs 0601837, retrieved 2026-12-23)
- Preview changes with `--dry-run`. Dry runs need no credentials.
- In a non-interactive session, a destructive command without `--force` prints `Aborted.` to standard error, makes no change, and exits with status `1`.
- For `cf workers delete`, `--force` only skips the confirmation prompt. `--delete-with-references` allows deletion even when other Workers still reference the target Worker. To delete a referenced Worker, pass `--delete-with-references` and confirm when prompted. In a non-interactive session, pass both flags instead.
- `--local` works only for a few resources that local development provides, mainly KV keys, D1 databases through `cf d1 raw`, `cf d1 migrations list`, and `cf d1 migrations apply`, and R2 objects. Commands without a local equivalent, including `cf d1 query`, return an error instead of calling the Cloudflare API. Refer to [Local resource data](https://developers.cloudflare.com/cf/projects/#local-resource-data).
- In a project that has a Wrangler configuration file but no `cloudflare.config.ts`, `cf init .`, `cf dev`, `cf build`, and `cf deploy` stop without changing files in non-interactive sessions. Run `cf migrate` first; see [migrate.md](../wrangler-migration/migrate.md).
- Unattended agents, such as in CI, cannot complete `cf auth login`. Set `CLOUDFLARE_API_TOKEN` instead; it takes priority over any stored login. To give an agent separate credentials for one project on your own machine, bind a named profile to the project directory (see [get-started.md](./get-started.md)).
- Root and group `--help` output starts with a note to use `cf cli search` first. A command's own `--help` shows its usage as plain text. If a command does not exist, `cf` lists the closest matches.
- When `cf dev` runs inside a supported coding agent, the development server also prints the URL and main routes of the [Local Explorer API](https://developers.cloudflare.com/workers/local-development/local-explorer/#use-with-ai-agents), which can read and change the data in local bindings and query local traces and logs.
- Before running workloads, consider [spending limits or email alerts](https://developers.cloudflare.com/billing/manage/spend-management/) for Workers and Durable Objects. Each limit applies to the product across the account; reaching it can interrupt other applications on the same account. Choose an email alert for notification without blocking usage.
- The official page shows examples for an agent instructions file; they are not reproduced here. Its yarn and pnpm install variants are also omitted.
- For Wrangler's `wrangler d1` commands, see the cloudflare-wrangler skill. [Agent setup](https://developers.cloudflare.com/agent-setup/) covers Cloudflare Skills and MCP servers.

## Related

- [resources.md](./resources.md)
- [ci.md](./ci.md)
- [get-started.md](./get-started.md)
