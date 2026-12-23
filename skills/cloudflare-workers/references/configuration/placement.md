---
source: https://developers.cloudflare.com/workers/configuration/placement/
---

# Placement

By default a Worker runs in the data center closest to the request. Placement runs it closer to back-end infrastructure (databases, APIs) to reduce round-trip latency. Options are Smart Placement, explicit region, or a probed host or hostname.

## Signature / Usage

Adapted (not in the official docs): only `mode` is active; the mutually exclusive keys are commented out; see Notes.

```jsonc
{
	"placement": {
		// Use one of the following options (mutually exclusive):
		"mode": "smart", // Cloudflare automatically places your Worker closest to the upstream with the most requests
		// "region": "gcp:us-east4", // Explicit cloud region to run your Worker closest to - e.g. "gcp:us-east4" or "aws:us-east-1"
		// "host": "db.example.com:5432", // A host to probe (TCP/layer 4) - e.g. a database host - and place your Worker closest to
		// "hostname": "api.example.com", // A hostname to probe (HTTP/layer 7) - e.g. an API endpoint - and place your Worker closest to
	},
}
```

Adapted (not in the official docs): only `mode` is active; the mutually exclusive keys are commented out; see Notes.

```toml
[placement]
# Use one of the following options (mutually exclusive):
mode = "smart"
# region = "gcp:us-east4"
# host = "db.example.com:5432"
# hostname = "api.example.com"
```

Configuration file keys: see the cloudflare-wrangler skill.

### Multiple Workers (edge authentication with a placed back-end)

Split edge work like authentication and routing from back-end work like database queries, and connect the two Workers with an HTTP service binding that calls `fetch()` on the placed Worker's default entrypoint. `auth-worker` runs at the edge (no placement); `app-worker` is placed near the database and handles data queries in its default `fetch()` handler.

`app-worker` trusts the `X-User-Id` header. This is safe only because `workers_dev` and `preview_urls` are `false` and no public routes are configured. Set `preview_urls` (`previewUrls` in `cloudflare.config.ts`) to `false` on existing Workers too, because setting `workers_dev` to `false` alone leaves existing Version URLs active.

`auth-worker` configuration (`cloudflare.config.ts`, then Wrangler):

```ts
import { bindings, defineConfig } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig({
  worker: {
  	name: "auth-worker",
  	entrypoint,
  	// Set this to today's date
  	compatibilityDate: "2026-12-23",
  	env: {
  		APP: bindings.worker({ worker: "app-worker" }),
  	},
  },
});
```

```jsonc
{
	"name": "auth-worker",
	"main": "src/index.ts",
	// Set this to today's date
	"compatibility_date": "2026-12-23",
	"upload_source_maps": true,
	"services": [{ "binding": "APP", "service": "app-worker" }],
}
```

```ts title="auth-worker/src/index.ts"
interface Env {
	APP: Fetcher;
}

export default {
	async fetch(request: Request, env: Env): Promise<Response> {
		const authHeader = request.headers.get("Authorization");
		if (!authHeader?.startsWith("Bearer ")) {
			return new Response("Unauthorized", { status: 401 });
		}

		const userId = await validateToken(authHeader.slice(7));
		if (!userId) {
			return new Response("Invalid token", { status: 403 });
		}

		// Call the placed back-end Worker's default fetch() handler.
		// Pass metadata in headers or the body because ctx.props resets to {} on remote hops.
		const headers = new Headers(request.headers);
		headers.set("X-User-Id", userId);
		const placedRequest = new Request(request, { headers });

		return env.APP.fetch(placedRequest);
	},
};

async function validateToken(token: string): Promise<string | null> {
	return token === "valid" ? "user-123" : null;
}
```

`app-worker` configuration (`cloudflare.config.ts`, then Wrangler):

```ts
import { bindings, defineConfig } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig({
  worker: {
  	name: "app-worker",
  	entrypoint,
  	// Set this to today's date
  	compatibilityDate: "2026-12-23",
  	workersDev: false,
  	previewUrls: false,
  	placement: {
  		region: "aws:us-east-1",
  	},
  	env: {
  		DB: bindings.d1({ name: "my-database" }),
  	},
  },
});
```

```jsonc
{
	"name": "app-worker",
	"main": "src/index.ts",
	// Set this to today's date
	"compatibility_date": "2026-12-23",
	"workers_dev": false,
	"preview_urls": false,
	"upload_source_maps": true,
	"placement": {
		// Use one of the following options (mutually exclusive):
		// "mode": "smart", // Cloudflare automatically places your Worker closest to the upstream with the most requests
		"region": "aws:us-east-1", // Explicit cloud region to run your Worker closest to (for example, "gcp:us-east4" or "aws:us-east-1")
		// "host": "db.example.com:5432", // A host to probe (TCP/layer 4), such as a database host
		// "hostname": "api.example.com", // A hostname to probe (HTTP/layer 7), such as an API endpoint
	},
	"d1_databases": [
		{
			"binding": "DB",
			"database_name": "my-database",
			"database_id": "<DATABASE_ID>",
		},
	],
}
```

```ts title="app-worker/src/index.ts"
interface Env {
	DB: D1Database;
}

export default {
	// Default fetch() handler runs near your database - multiple queries stay fast
	async fetch(request: Request, env: Env): Promise<Response> {
		// Safe because workers_dev and preview_urls are false and no public routes are configured
		const userId = request.headers.get("X-User-Id");
		if (!userId) {
			return new Response("Missing user ID", { status: 400 });
		}

		const url = new URL(request.url);

		if (url.pathname === "/user") {
			const user = await env.DB.prepare("SELECT * FROM users WHERE id = ?")
				.bind(userId)
				.first();
			return Response.json(user);
		}

		if (url.pathname === "/listings") {
			// Multiple round-trips to the DB are low-latency when placed nearby
			const user = await env.DB.prepare("SELECT * FROM users WHERE id = ?")
				.bind(userId)
				.first();
			const listings = await env.DB.prepare(
				"SELECT * FROM listings WHERE owner_id = ?",
			)
				.bind(userId)
				.all();
			const reviews = await env.DB.prepare(
				"SELECT * FROM reviews WHERE listing_id IN (SELECT id FROM listings WHERE owner_id = ?)",
			)
				.bind(userId)
				.all();

			return Response.json({
				user,
				listings: listings.results,
				reviews: reviews.results,
			});
		}

		return new Response("Not found", { status: 404 });
	},
};
```

### Scheduled handlers (Cron Triggers)

`scheduled()` handlers are not placed directly. To run scheduled work in a placed location, add a service binding to the same Worker (or a separate placed Worker) and call `await env.SELF.fetch(...)` from `scheduled()`. Use an explicit Placement Hint (`region`, `host`, or `hostname`) instead of `mode: "smart"` for low-traffic or cron-only Workers: Smart Placement needs steady `fetch()` traffic from multiple locations, otherwise it reports `INSUFFICIENT_INVOCATIONS` and runs locally.

Turning off `workers.dev` and Version URLs with no public routes blocks external requests from reaching the `fetch()` handler. If this Worker also serves public traffic, check a shared secret header before running scheduled work.

```ts
import { bindings, defineConfig, triggers } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig({
  worker: {
  	name: "my-cron-worker",
  	entrypoint,
  	// Set this to today's date
  	compatibilityDate: "2026-12-23",
  	workersDev: false,
  	previewUrls: false,
  	placement: {
  		region: "aws:us-east-1",
  	},
  	triggers: [triggers.scheduled({ schedule: "*/15 * * * *" })],
  	env: {
  		SELF: bindings.worker({ worker: "my-cron-worker" }),
  	},
  },
});
```

```jsonc
{
	"name": "my-cron-worker",
	"main": "src/index.ts",
	// Set this to today's date
	"compatibility_date": "2026-12-23",
	"workers_dev": false,
	"preview_urls": false,
	"triggers": {
		"crons": ["*/15 * * * *"],
	},
	"placement": {
		"region": "aws:us-east-1",
	},
	"services": [{ "binding": "SELF", "service": "my-cron-worker" }],
}
```

```ts
interface Env {
	SELF: Fetcher;
}

export default {
	async scheduled(
		controller: ScheduledController,
		env: Env,
		ctx: ExecutionContext,
	): Promise<void> {
		// Route scheduled work through the placed default fetch() handler
		const response = await env.SELF.fetch("https://internal/cron", {
			method: "POST",
			headers: { "X-Cron": controller.cron },
		});

		await response.body?.cancel();

		if (!response.ok) {
			throw new Error(`Scheduled job failed with status ${response.status}`);
		}
	},

	async fetch(request: Request, env: Env): Promise<Response> {
		// Runs in the data center selected by the Placement Hint
		const cron = request.headers.get("X-Cron");
		// Perform database queries or back-end API calls here
		return new Response(`Processed cron: ${cron ?? "manual"}`);
	},
};
```

### Measure Smart Placement

Query the `workerPlacementAdaptiveGroups` dataset with the GraphQL Analytics API. The `placementUsed` dimension shows whether Smart Placement routed each request. This query returns the P90 request duration by client data center:

```graphql
query GetWorkerPlacementPerformance(
  $accountTag: String!
  $scriptName: String
  $datetimeStart: Time
  $datetimeEnd: Time
) {
  viewer {
    accounts(filter: { accountTag: $accountTag }) {
      workerPlacementAdaptiveGroups(
        limit: 10000
        filter: {
          scriptName: $scriptName
          datetime_geq: $datetimeStart
          datetime_leq: $datetimeEnd
        }
      ) {
        quantiles {
          requestDurationP90
        }
        dimensions {
          placementUsed
          clientColoCode
        }
      }
    }
  }
}
```

## Options / Props

| Option | Best for | Configuration |
| --- | --- | --- |
| Smart | Multiple back-end services, or unknown infrastructure locations | `mode = "smart"` |
| Region | Single back-end service in a known cloud region | `region` |
| Host | Single back-end service not in a major cloud provider | `host` or `hostname` |

Supported region identifiers:

| Provider | Format | Examples |
| --- | --- | --- |
| AWS | `aws:{region}` | `aws:us-east-1`, `aws:us-west-2`, `aws:eu-central-1` |
| GCP | `gcp:{region}` | `gcp:us-east4`, `gcp:europe-west1`, `gcp:asia-east1` |
| Azure | `azure:{region}` | `azure:westeurope`, `azure:eastus`, `azure:southeastasia` |

Smart Placement status (Workers API `GET /accounts/$ACCOUNT_ID/workers/services/$WORKER_NAME`):

| Status | Description |
| --- | --- |
| *(not present)* | The Worker has not been analyzed yet. It runs in the default location closest to the request. |
| `SUCCESS` | The Worker was analyzed and will be optimized by Smart Placement. |
| `INSUFFICIENT_INVOCATIONS` | The Worker has not received enough requests from multiple locations to make a placement decision. |
| `UNSUPPORTED_APPLICATION` | Smart Placement made the Worker slower and reverted the placement. This state is rare (fewer than 1% of Workers). |

## Notes

- Smart Placement is per Worker and available on all Workers plans. It analyzes request duration in different Cloudflare locations regularly, considers the Worker's performance and added forwarding latency, and forwards only if a candidate location is significantly faster. It only considers locations where the Worker has previously run. Analysis may take up to 15 minutes and needs consistent traffic from multiple locations. Dashboard: Worker > Settings > General > Placement > Smart.
- By default 1% of requests are not routed with Smart Placement as a baseline; request duration is measured at the data center closest to the end user.
- Source: https://developers.cloudflare.com/workers/configuration/placement/ (cloudflare-docs production 548ef49a0, fetched 2026-12-24)
- Placement Hints (`region`, `host`, `hostname`): use when the exact back-end location is known and single-homed (primary database, VM, Kubernetes cluster). Workers still run on Cloudflare's network (not inside cloud regions) in the data center with the lowest latency to the specified region; at extremely high request volumes Cloudflare may run instances across a more distributed area. No failover regions needed.
- `host` (layer 4, TCP CONNECT checks) and `hostname` (layer 7, HTTP HEAD checks) are probed from public IP ranges (not Cloudflare IP ranges) and rechecked at intervals. Host-based placement is experimental. Probes do not work for broadcast, anycast, multicast, or replicated resources.
- Limitations (Smart Placement and Placement Hints): placement only affects `fetch()` event handlers on a Worker's default entrypoint. It does not affect RPC methods, named entrypoints, or `scheduled()` handlers; Workers without a `fetch()` handler are ignored; static assets are always served from the location nearest to the request (assets fetched via the static assets binding are served from where the Worker runs).
- Placement does not forward `ctx.props` across remote hops: on a remote hop `ctx.props` is `{}`, while local calls keep their `props`. Pass caller metadata in request headers or the body. If the Worker relies on `ctx.props`, call it through RPC methods or a named entrypoint, which placement does not affect.
- `cf-placement` response header (when placement is enabled): `remote-LHR` means routed with placement to a data center near London; `local-EWR` means it ran in the ingress data center near Newark without a remote hop. Inside a placed Worker, `request.cf.colo` reports where the request entered Cloudflare's network, not where the Worker ran. The header may be removed before Smart Placement exits beta.
- Durable Objects provide automatic placement without configuration; SQLite storage queries are effectively zero-latency because compute and data are colocated. Do as much work as possible inside the Durable Object and return a composite result.

- `validateToken` in the official `auth-worker` example is a placeholder that accepts the literal token `valid`; replace it with real token verification before deploying.

- Adapted from the official docs: the official snippets set `mode`, `region`, `host` and `hostname` all at once even though the comment says they are mutually exclusive (and the TOML variant has no such comment) in the first example under Signature / Usage. Only `mode` is left active there; the other keys are commented out so the snippet is a valid single-option configuration.

## Related

- [Service bindings](../bindings-rpc/README.md)
- [Handlers and context](../handlers-context/README.md)
- [Routes and domains](./routing-overview.md)
