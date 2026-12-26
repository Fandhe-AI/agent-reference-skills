# Neon Postgres

Serverless Postgres on the Vercel Marketplace (Lakebase Postgres), with database branching, autoscaling, and scale to zero.

## Signature / Usage

Provision from the CLI:

```bash
vercel install neon
```

Skip the prompts in CI or scripted flows:

```bash
vercel install neon --name my-database --billing-plan free -e production -e preview
```

Connect with the Neon serverless driver (`npm install @neondatabase/serverless`). This quick start creates a table, writes rows over HTTP, and reads them back over WebSockets; run it with `node --env-file=.env index.js` in a project with `"type": "module"`:

```javascript
import { neon, Pool } from '@neondatabase/serverless';

const sql = neon(process.env.DATABASE_URL);

// HTTP: one-shot queries
await sql`CREATE TABLE IF NOT EXISTS posts (id serial PRIMARY KEY, title text NOT NULL)`;
await sql`INSERT INTO posts (title) VALUES (${'First post'})`;

// HTTP: multiple queries in one non-interactive transaction
await sql.transaction([
  sql`INSERT INTO posts (title) VALUES (${'Second post'})`,
  sql`INSERT INTO posts (title) VALUES (${'Third post'})`,
]);

// WebSockets: a node-postgres-compatible Pool (Node.js 22 and later have a built-in WebSocket)
const pool = new Pool({ connectionString: process.env.DATABASE_URL });
const { rows } = await pool.query('SELECT * FROM posts ORDER BY id');
console.log(rows);
await pool.end();
```

## Options / Props

Connection paths:

| Path | For | Billing |
| --- | --- | --- |
| Vercel-Managed Integration (native, "Neon Postgres") | New Neon users who want one Vercel bill | Through Vercel |
| Neon-Managed Integration (connectable account, "Neon") | An existing Neon account or project | Through Neon |
| Manual connection (environment variables) | Custom CI/CD | Through Neon |

The two managed integrations cannot coexist in the same Vercel project.

Environment variables set by the Vercel-Managed Integration:

| Variable | Purpose |
| --- | --- |
| `DATABASE_URL` | Pooled connection string (PgBouncer) |
| `DATABASE_URL_UNPOOLED` | Direct connection string |
| `PGHOST`, `PGHOST_UNPOOLED`, `PGUSER`, `PGDATABASE`, `PGPASSWORD` | Raw pieces to build custom strings (`PGPASSWORD` is not set with OIDC token authentication) |
| `POSTGRES_*` | Legacy, for backwards compatibility with Vercel Postgres templates |
| `NEON_PROJECT_ID` | ID of the Neon project behind the database |
| `NEON_AUTH_BASE_URL`, `VITE_NEON_AUTH_URL` | Managed Better Auth endpoints (when enabled on the production branch) |

Further variables are added when the matching Neon service is enabled (Realtime, Data API, Object Storage, AI Gateway, Neon Functions). See the integration guide.

## Notes

- The Neon-Managed Integration sets `DATABASE_URL` and `DATABASE_URL_UNPOOLED` (and, if selected, the `PG*` variables) for Production and Development; Preview values are injected per deployment
- Preview branching (select **Preview** under **Create database branch for deployment**) creates a `preview/<git-branch>` branch for each Git branch with a Preview Deployment and injects its connection variables at deployment time. Each preview branch gets its own compute, which counts toward the concurrently active compute limit
- Preview branch cleanup: Vercel-Managed follows Vercel's deployment retention policy (preview deployments are kept for 6 months by default, so branches can persist long after a PR closes); Neon-Managed triggers on Git branch deletion
- Scale to zero suspends the compute after 5 minutes of inactivity. The setting is fixed on the Free plan; paid plans can change or disable it
- Other features: autoscaling, read replicas (separate computes on the same storage), instant restore and Time Travel queries within the history window (up to 7 days on Launch, 30 days on Scale)
- Plans are Free, Launch, and Scale (paid plans are usage-based). Changing the plan of the Vercel-Managed Integration affects all databases in the installation
- Put the database in the same region as your Vercel Functions (the default `iad1` matches Neon's `aws-us-east-1`)
- Deleting a database, or uninstalling the Vercel-Managed Integration, deletes the underlying Neon projects and their data
- Database browser in the Vercel dashboard: project > **Storage** tab > the database > **Database** section (**Query**, **Data Editor**, **Schema** tabs). Requires **Owner** permissions
- Source: https://neon.com/docs/guides/vercel-overview (fetched 2026-12-26)
- Source: https://neon.com/docs/guides/vercel-managed-integration (fetched 2026-12-26)
- Source: https://neon.com/docs/guides/neon-managed-vercel-integration (fetched 2026-12-26)
- Source: https://neon.com/docs/serverless/serverless-driver (fetched 2026-12-26)
- Source: https://neon.com/docs/introduction/branching (fetched 2026-12-26)
- Source: https://neon.com/docs/introduction/scale-to-zero (fetched 2026-12-26)
- Source: https://neon.com/docs/introduction/autoscaling and https://neon.com/docs/introduction/read-replicas (fetched 2026-12-26)
- Source: https://neon.com/pricing.md (fetched 2026-12-26)
- Source: https://vercel.com/docs/marketplace-storage (fetched 2026-12-26; install commands, database browser)

## Related

- [Marketplace Overview](./overview.md)
- [Upstash Redis](./upstash.md)
- [Supabase](./supabase.md)
