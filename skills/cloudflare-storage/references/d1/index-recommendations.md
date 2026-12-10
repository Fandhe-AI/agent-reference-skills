---
source: https://developers.cloudflare.com/d1/observability/metrics-analytics/index-recommendations/
---

# Index recommendations

D1 Insights recommends indexes for your D1 databases. Each recommendation includes a `CREATE INDEX` statement, the queries it is expected to speed up, and usage metrics for those queries.

## Signature / Usage

List recommendations for every database in your account (the API token needs the **D1 Read** permission when using the REST API):

```sh
npx cf d1 insights recommendations
```

List recommendations for specific databases:

```sh
npx cf d1 insights recommendations --database-id <DATABASE_ID_1>,<DATABASE_ID_2>
```

REST API:

```sh
curl "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT_ID/d1/insights/recommendations" \
	--header "Authorization: Bearer $CLOUDFLARE_API_TOKEN"
```

```sh
curl "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT_ID/d1/insights/recommendations?database_id=$DATABASE_ID_1,$DATABASE_ID_2" \
	--header "Authorization: Bearer $CLOUDFLARE_API_TOKEN"
```

Check or change the Insights setting (CLI):

```sh
npx cf d1 insights settings get
```

```json
{
	"ai_enabled": true
}
```

```sh
npx cf d1 insights settings update --ai-enabled=false
```

REST API for the setting (Account Settings Read to check, Account Settings Write to change):

```sh
curl "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT_ID/d1/insights/settings" \
	--header "Authorization: Bearer $CLOUDFLARE_API_TOKEN"
```

```sh
curl --request PUT "https://api.cloudflare.com/client/v4/accounts/$ACCOUNT_ID/d1/insights/settings" \
	--header "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
	--json '{ "ai_enabled": false }'
```

## Options / Props

Recommendations are sorted from highest to lowest estimated impact. The CLI and API accept these options:

| API parameter | CLI flag | Description |
| --- | --- | --- |
| `database_id` | `--database-id` | Only return recommendations for these databases, up to 50. A database that does not exist or is in another account returns no results. |
| `limit` | `--limit` | Number of recommendations per page, from 1 to 100 (default: `20`). |
| `cursor` | `--cursor` | `result_info.next_cursor` from the previous page. Pass the same `database_id` values as the previous request. |

## Notes

- Source: https://developers.cloudflare.com/d1/observability/metrics-analytics/index-recommendations/ (cloudflare-docs production `9849621`, retrieved 2026-12-10). New page; the Metrics and analytics page moved to `metrics-analytics/index`.
- In the dashboard, the **Metrics** tab of a database has a **Recommendations** card listing up to 10 recommendations, highest impact first. `result_info.next_cursor` is `null` on the last page. When the Insights setting is off, the list is empty.
- An index lets D1 find rows without scanning a whole table, which makes queries faster and lowers rows-read charges. Indexes also use storage and add work to every write, so review each recommendation before you change your schema.
- How they are generated: for a database with recent queries that scan many more rows than they return, D1 sends the query statements, their usage, and the database schema to Workers AI, which suggests indexes. D1 checks that each suggestion is a single valid `CREATE INDEX` statement but does not run it or check it against your schema, so test it before applying. Each analysis replaces the previous recommendations; recommendations that are not refreshed expire after 7 days. You cannot request an analysis on demand.
- The Insights setting controls whether D1 sends your account's query data to Workers AI and applies to every database in the account. Turning it off stops recommendations in the dashboard and API; other D1 features and billing are unaffected. Recommendations generated less than 7 days earlier show again if you turn it back on. Only account administrators can change the setting.
- `cf d1 insights` and `wrangler d1 insights` (experimental) are different commands; see `cli-commands.md`.

## Related

- [Metrics and analytics](./metrics-analytics.md)
- [Find slow and expensive queries](./find-expensive-queries.md)
- [Use indexes](./use-indexes.md)
- [CLI commands](./cli-commands.md)
