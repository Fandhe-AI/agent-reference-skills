---
source: https://developers.cloudflare.com/ai-search/get-started/cli/
---

# Get started: CLI (cf or Wrangler)

Create and manage AI Search instances from the command line with the Cloudflare CLI (`cf`, recommended for new projects) or Wrangler (use the CLI the project already uses).

## Signature / Usage

Cloudflare CLI (`cf`):

Adapted (not in the official docs): the official `--source developers.cloudflare.com` is replaced with `example.com`, because a website data source can only crawl domains onboarded onto the same Cloudflare account; replace `example.com` with your own registered domain. The three `create` lines are alternatives (they share the name `my-instance`).

```sh
npm install --global cf
cf auth login

# Create the instance with ONE of the following (same name, so pick one):
# built-in storage,
cf ai-search create my-instance
# or a website as the data source,
cf ai-search create my-instance --type web-crawler --source example.com
# or an R2 bucket as the data source.
cf ai-search create my-instance --type r2 --source my-bucket

cf ai-search stats my-instance
cf ai-search search my-instance "What is Cloudflare?"
```

Wrangler:

Adapted (not in the official docs): `npm i wrangler` installs Wrangler locally, so the commands run it with `npx`; the official page calls bare `wrangler`. The `--source developers.cloudflare.com` of the official page is replaced with `example.com` (use your own registered domain; see Notes). The three `create` lines are alternatives (they share the name `my-instance`).

```sh
npm i wrangler
npx wrangler login

# Create the instance with ONE of the following (same name, so pick one):
npx wrangler ai-search create my-instance
npx wrangler ai-search create my-instance --type web-crawler --source example.com
npx wrangler ai-search create my-instance --type r2 --source my-bucket

npx wrangler ai-search stats my-instance
npx wrangler ai-search search my-instance --query "What is Cloudflare?"
```

The instance is created in the `default` namespace. To create it in another namespace, pass `--namespace` (or `-n` in Wrangler):

```sh
cf ai-search create my-instance --namespace my-namespace
```

## Notes

- Adapted from the official docs: the website data source can only crawl domains onboarded onto the same Cloudflare account (see data-source-website.md), so the official `--source developers.cloudflare.com` example would not work for most accounts; `example.com` stands in for your own domain.
- Source: https://developers.cloudflare.com/ai-search/get-started/cli/ (cloudflare-docs production e254aca, retrieved 2026-12-10). The page was previously "Wrangler CLI" at `/ai-search/get-started/wrangler/`; the `cf` tab was added.
- Upload files to a built-in-storage instance with `cf ai-search items upload my-instance --file <PATH>`, the dashboard, or the Items REST API (with Wrangler: dashboard or REST API).
- R2-backed instances need a service API token. Wrangler registers one automatically if the account has none. With `cf`, first run `cf ai-search tokens create` and pass `--token-id <TOKEN_ID>`, or create your first R2-backed instance in the dashboard (see service-api-token.md).
- `search` takes the query as a positional argument in `cf` and as `--query` in Wrangler. `--type web-crawler` only crawls domains onboarded to the same Cloudflare account.
- The three `create` commands are alternatives for different data sources; running all of them fails on the duplicate name.
- Corrected from the official docs: after a local `npm i wrangler`, bare `wrangler` is not on `PATH` unless installed globally, so Wrangler commands use `npx wrangler`; use `yarn add wrangler` (not `yarn install wrangler`) if using Yarn.
- R2 data sources and `wrangler r2`: see the cloudflare-storage skill. Full command list: cli-commands.md.

## Related

- [CLI commands](./cli-commands.md)
- [R2 data source](./data-source-r2.md)
- [Website data source](./data-source-website.md)
- [Service API token](./service-api-token.md)
