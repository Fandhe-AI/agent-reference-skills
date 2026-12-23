---
source: https://developers.cloudflare.com/d1/best-practices/query-d1/
---

# Query a database

D1 understands SQLite semantics. Three ways to interact: the Workers Binding API (data plane), the REST API (control plane), and CLI commands (`cf` or Wrangler; Wrangler commands use REST APIs).

## Signature / Usage

```js
export default {
    async fetch(request, env) {
        const {pathname} = new URL(request.url);
        const companyName1 = `Bs Beverages`;
        const companyName2 = `Around the Horn`;
        const stmt = env.DB.prepare(`SELECT * FROM Customers WHERE CompanyName = ?`);

        if (pathname === `/RUN`) {
            const returnValue = await stmt.bind(companyName1).run();
            return Response.json(returnValue);
        }

        return new Response(
            `Welcome to the D1 API Playground!
						\nChange the URL to test the various methods inside your index.js file.`,
        );
    },
};
```

```sh
npx wrangler d1 execute prod-d1-tutorial --command="SELECT * FROM Customers"
```

Cloudflare CLI (`cf`): query a D1 database by its UUID (returned by `cf d1 list`). `cf d1 query` targets your remote database by default; to query a local development database use `cf d1 raw` with `--local`:

```sh
cf d1 query <DATABASE_ID> --sql "SELECT * FROM Customers"
```

```sh
cf d1 raw <DATABASE_ID> --sql "SELECT * FROM Customers" --local
```

D1 REST API (curl example for the query endpoint):

Adapted from the official docs: the URL is double-quoted with `${var}` expansion and `params` is added; see Notes.

```bash
curl -X POST "https://api.cloudflare.com/client/v4/accounts/${ACCOUNT_ID}/d1/database/${DATABASE_ID}/query" \
    -H "Authorization: Bearer ${CLOUDFLARE_API_TOKEN}" \
    -H 'Content-Type: application/json' \
    -d '{"sql":"SELECT * FROM myTable WHERE field = ? OR field = ?;","params":["value1","value2"]}'
```

Conditional atomic updates: check the condition and write in the same `UPDATE ... WHERE ... RETURNING ...` statement. If the `UPDATE` matches no rows, `first()` returns `null`. This example assumes `accounts.id` is unique and balances use whole credits:

```ts
export interface Env {
	DB: D1Database;
}

interface AccountRow {
	id: string;
	balance: number;
}

async function debitAccount(
	env: Env,
	accountId: string,
	amount: number,
): Promise<Response> {
	if (!Number.isSafeInteger(amount) || amount <= 0) {
		return Response.json(
			{ error: "Amount must be a positive safe integer" },
			{ status: 400 },
		);
	}

	const result = await env.DB.prepare(
		"UPDATE accounts SET balance = balance - ? WHERE id = ? AND balance >= ? RETURNING id, balance",
	)
		.bind(amount, accountId, amount)
		.first<AccountRow>();

	if (result === null) {
		return Response.json(
			{ error: "Insufficient balance or account not found" },
			{ status: 409 },
		);
	}

	return Response.json({ id: result.id, balance: result.balance });
}
```

```sql
-- Extract the temperature value
SELECT json_extract(sensor_reading, '$.measurement.temp_f')-- returns "77.4" as TEXT
```

## Notes

- Source: https://developers.cloudflare.com/d1/best-practices/query-d1/ (cloudflare-docs production `71961e3c3c7862e3c5f3cad99e20e1c41f1a3466`, retrieved 2026-12-24).
- Because D1 does not support interactive `BEGIN`/`COMMIT` transactions, a `SELECT` precondition check followed by a separate `UPDATE` is a race: two concurrent requests can both pass the check before either write commits. To commit multiple writes together use `env.DB.batch([...])`. If your code needs to branch on the result of a read within the same transaction, consider a SQLite-backed Durable Object (cloudflare-stateful skill).
- Workers Binding API requires: bind the D1 database to your Worker, prepare a statement, run the statement.
- The REST API primarily interacts with the control plane (create/manage databases).
- Adapted from the official docs: the official curl example expands `$ACCOUNT_ID` and `$DATABASE_ID` unquoted in the URL and sends no `params` values for its two `?` placeholders. Here the URL is double-quoted with `${var}` expansion (the token in the header uses the same form), and `params` is added with one value per placeholder (`value1` and `value2` are placeholder values).
- For foreign keys and JSON querying, see the Define foreign keys and Query JSON pages.
- D1 is SQLite-based; for SQL Server see the mssql skill, for Postgres-based Supabase see the supabase skill.

## Related

- [Workers Binding API](./worker-binding-api.md)
- [SQL statements](./sql-statements.md)
- [Define foreign keys](./foreign-keys.md)
- [Query JSON](./query-json.md)
- [CLI commands](./cli-commands.md)
