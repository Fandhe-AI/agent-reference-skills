---
source: https://developers.cloudflare.com/workers/local-development/
---

# Local development

Build, run, and test Worker code locally with Miniflare (a simulator running your Worker in a local `workerd` process). Bindings use local simulations by default and can connect to real resources via remote bindings.

## Signature / Usage

```sh
npx wrangler dev
# or, with the Cloudflare Vite plugin
npx vite dev
```

Remote binding configuration (`remote: true` on a binding):

```jsonc
{
	"name": "my-worker",
	// Set this to today's date
	"compatibility_date": "2026-11-03",

	"r2_buckets": [
		{
			"bucket_name": "screenshots-bucket",
			"binding": "screenshots_bucket",
			"remote": true,
		},
	],
}
```

```toml
name = "my-worker"
# Set this to today's date
compatibility_date = "2026-11-03"

[[r2_buckets]]
bucket_name = "screenshots-bucket"
binding = "screenshots_bucket"
remote = true
```

### Defaults

By default, `wrangler dev` / `vite dev` (with the Vite plugin) means:

- Your Worker code runs on your local machine.
- Bindings in your Wrangler configuration use local resources where supported.
- The local `workerd` runtime runs with `TZ=UTC` so that `Date` and `Intl` APIs observe UTC, matching production regardless of your machine's timezone.

Bindings use the same API calls (such as `env.MY_KV.put()`) as in a deployed environment. Local resources are initially empty (see `local-data.md`). Bindings connect to local simulations where supported. Bindings with no local simulation (Workers AI, Vectorize, Media Transformations, and mTLS) require a remote binding connection (see `bindings-per-env.md`). `wrangler dev --local` disables all remote binding connections: bindings without local support do not work in this mode, and the flag does not block outbound network requests from your Worker. Use it when you are offline or not logged in and your configuration would otherwise connect to a remote binding; without it, Wrangler can exit before starting the local server with `Failed to start the remote proxy session`.

### Remote bindings

Remote bindings connect to the deployed resource instead of the local simulation. Supported by Wrangler, the Cloudflare Vite plugin, and `@cloudflare/vitest-plugin`. The Worker still **executes locally**; only the resources change. Bindings without `remote: true` keep using local simulations.

#### Integration with environments

Combine with Workers Environments to protect production data:

```jsonc
{
	"name": "my-worker",
	// Set this to today's date
	"compatibility_date": "2026-11-03",

	"env": {
		"production": {
			"r2_buckets": [
				{
					"bucket_name": "screenshots-bucket",
					"binding": "screenshots_bucket",
				},
			],
		},
		"staging": {
			"r2_buckets": [
				{
					"bucket_name": "preview-screenshots-bucket",
					"binding": "screenshots_bucket",
					"remote": true,
				},
			],
		},
	},
}
```

```toml
name = "my-worker"
# Set this to today's date
compatibility_date = "2026-11-03"

[[env.production.r2_buckets]]
bucket_name = "screenshots-bucket"
binding = "screenshots_bucket"

[[env.staging.r2_buckets]]
bucket_name = "preview-screenshots-bucket"
binding = "screenshots_bucket"
remote = true
```

Running `wrangler dev -e staging` (or `CLOUDFLARE_ENV=staging vite dev`) runs the Worker locally, and calls to `env.screenshots_bucket` use `preview-screenshots-bucket`.

#### Recommended remote bindings

These bindings are recommended to have `remote: true` (they rely on Cloudflare's network or have complex backends not fully simulated locally).

Browser Run (the official text says there is no current local simulation; superseded: Browser Run now runs against local Chrome by default, see Notes):

```jsonc
{
	"browser": {
		"binding": "MY_BROWSER",
		"remote": true
	},
}
```

```toml
[browser]
binding = "MY_BROWSER"
remote = true
```

Workers AI (no current local simulation):

```jsonc
{
	"ai": {
		"binding": "AI",
		"remote": true
	},
}
```

```toml
[ai]
binding = "AI"
remote = true
```

Vectorize (no current local simulation):

```jsonc
{
	"vectorize": [
		{
			"binding": "MY_VECTORIZE_INDEX",
			"index_name": "my-prod-index",
			"remote": true
		}
	],
}
```

```toml
[[vectorize]]
binding = "MY_VECTORIZE_INDEX"
index_name = "my-prod-index"
remote = true
```

mTLS (no current local simulation; verifies certificate exchange and validation):

```jsonc
{
	"mtls_certificates": [
		{
			"binding": "MY_CLIENT_CERT_FETCHER",
			"certificate_id": "<YOUR_UPLOADED_CERT_ID>",
			"remote": true
			}
	]
}
```

```toml
[[mtls_certificates]]
binding = "MY_CLIENT_CERT_FETCHER"
certificate_id = "<YOUR_UPLOADED_CERT_ID>"
remote = true
```

Images (local simulation supports only a subset of features):

```jsonc
{
	"images": {
		"binding": "IMAGES" ,
		"remote": true
	}
}
```

```toml
[images]
binding = "IMAGES"
remote = true
```

If `remote: true` is not specified for Browser Run, Vectorize, mTLS, or Images, Cloudflare **will issue a warning**. If a Workers AI binding has `remote` set to `false`, Cloudflare will **produce an error**. If the property is omitted, Cloudflare connects to the remote resource and issues a warning to add the property.

Updated (see Notes): Wrangler also rejects `remote: false` for Media Transformations, Vectorize, and mTLS (in addition to Workers AI), and Browser Run now has a local Chrome simulation by default.

Dispatch Namespaces (Workers for Platforms) — run the dynamic dispatch Worker locally while connecting to the remote dispatch namespace:

```jsonc
{
	"dispatch_namespaces": [
		{
			"binding": "DISPATCH_NAMESPACE",
			"namespace": "testing",
			"remote":true
		}
	]
}
```

```toml
[[dispatch_namespaces]]
binding = "DISPATCH_NAMESPACE"
namespace = "testing"
remote = true
```

#### Unsupported remote bindings

Certain bindings are not supported for remote connections (with `remote: true`) during local development. Most of these use local simulations or local values. Wrangler ignores `remote: true` on most of these bindings and usually warns about an unexpected field. Version Metadata ignores it without a warning, and Queues continues routing to the local queue without a warning. See `bindings-per-env.md`.

- **Durable Objects**: always run locally for now (may be supported in the future).
- **Workflows**: only run locally for now.
- **Environment Variables (`vars`)**: intended to differ between local and deployed; configure via `.dev.vars` or Wrangler configuration.
- **Secrets**: expected to differ locally; use `.dev.vars`.
- **Static Assets**: always served from local disk.
- **Version Metadata**: not applicable or accurate for locally running code.
- **Containers**: container instances run locally through your local Docker-compatible engine and do not support remote binding connections.
- **Queues**: producer bindings send messages to the local queue, even if you set `remote: true`.
- **Rate Limiting**: local sessions should not share or affect deployed rate limits.
- **Federated credentials** and **OIDC tokens**: neither binding has a local signer. Wrangler 4.173.1 rejects `remote: true` for both; 4.174.0 added support (see Notes). Remote development (`wrangler dev --remote`) is a separate mode and lacks a deployed Worker identity. Inject a fake binding for offline tests or configure a Preview to test a real trust policy.

For use-cases needing these remotely, open a feature request in the `workers-sdk` repository.

#### Using remote resources with Durable Objects and Workflows

Two recommended patterns:

- **Local Durable Objects/Workflows with remote bindings:** with remote bindings enabled in Wrangler configuration, locally running Durable Objects and Workflows can access remote resources.
- **Accessing remote Durable Objects/Workflows via service bindings:** deploy a Worker that defines them, then configure a remote service binding in your local Worker pointing to the deployed Worker, which acts as a proxy interface to the remote bindings.

#### Connect to Access-protected Workers

If the Worker is protected by Cloudflare Access (the Worker, all Workers in the account, a `workers.dev` hostname, a Custom Domain, or another hostname/path routing to the Worker), Wrangler must authenticate with Access when connecting to remote bindings:

- **Interactive login** (local development): if a policy accepts user login, Wrangler launches the `cloudflared access login` flow in your browser. If the policy only allows service tokens, Wrangler skips the interactive flow and throws an error requiring service token credentials.
- **Service token** (CI / non-interactive): without a configured service token in a non-interactive environment, Wrangler throws an error.

Service token setup:

1. Create a service token: dashboard **Zero Trust** > **Access** > **Service Auth** > **Service Tokens**. The Client Secret is shown only once.
2. Add a Service Auth policy to the *existing* Access application that protects the Worker or hostname (**Action**: Service Auth; **Include**: the service token, or "Any Access Service Token"). Do not create a separate Access application for the same Worker or hostname — it can conflict.
3. Expose the credentials to Wrangler (in CI, store as secrets and expose to the step running Wrangler):

```sh
export CLOUDFLARE_ACCESS_CLIENT_ID=<CLIENT_ID>
export CLOUDFLARE_ACCESS_CLIENT_SECRET=<CLIENT_SECRET>
```

### Remote bindings API

The official local development page now only links to the Remote bindings proxy API in the Wrangler API reference (see `../commands/api.md`). Wrangler exposes programmatic utilities for tooling authors using Miniflare:

- `startRemoteProxySession`: starts a proxy session for a set of bindings; accepts options including an `auth` option with your Cloudflare account ID and API token. Returns `ready` (`Promise<void>`), `dispose` (`() => Promise<void>`), `updateBindings` (`(bindings: StartDevWorkerInput['bindings']) => Promise<void>`), `remoteProxyConnectionString`.
- `unstable_convertConfigBindingsToStartWorkerBindings`: converts the bindings in an `Unstable_Config` (from `unstable_readConfig`) into a structure passable to `startRemoteProxySession`. This conversion is temporary.
- `maybeStartOrUpdateRemoteProxySession`: takes an object with either a Wrangler config path (plus optional target environment) or the Worker name and its bindings, the current proxy session details (`null` or omitted if none), and optionally auth data. Returns the session details if started/updated, or `null` if no proxy session is needed (no remote bindings and no existing session).

Adapted (not in the official docs): the official import also lists the type-only `MiniflareOptions`, which does not exist at runtime in a JS module; see Notes.

```js
import { Miniflare } from "miniflare";
import { maybeStartOrUpdateRemoteProxySession } from "wrangler";

let mf;

let remoteProxySessionDetails = null;

async function startOrUpdateDevSession() {
	remoteProxySessionDetails = await maybeStartOrUpdateRemoteProxySession(
		{
			bindings: {
				MY_KV: {
					type: "kv_namespace",
					id: "kv-id",
					remote: true,
				},
			},
		},
		remoteProxySessionDetails,
	);

	const miniflareOptions = {
		scriptPath: "./worker.js",
		kvNamespaces: {
			MY_KV: {
				id: "kv-id",
				remoteProxyConnectionString:
					remoteProxySessionDetails?.session.remoteProxyConnectionString,
			},
		},
	};

	if (!mf) {
		mf = new Miniflare(miniflareOptions);
	} else {
		mf.setOptions(miniflareOptions);
	}
}

// ... tool logic that invokes `startOrUpdateDevSession()` ...

// ... once the dev session is no longer needed run
// `remoteProxySessionDetails?.session.dispose()`
```

### `wrangler dev --remote` (Legacy)

```sh
npx wrangler dev --remote
```

All Worker code is uploaded to a temporary preview environment on Cloudflare, and changes are uploaded on save. All bindings connect to remote resources; they cannot be configured to use local simulations. Not supported in the Vite plugin. Use it only for behavior specific to Cloudflare's network that cannot be simulated locally or tested via remote bindings.

- Iteration is significantly slower due to the upload step.
- A limit of 50 routes per zone is enforced.
- Python Workers do not support `--remote`; use remote bindings instead.

## Notes

- From wrangler 4.174.0, `remote: true` is supported on `federated_credentials` and `oidc_tokens` bindings in local development; the official page text still describes the 4.173.1 behavior. Source: https://github.com/cloudflare/workers-sdk/releases/tag/wrangler%404.174.0
- Corrected from the official docs: the official `remoteProxySessionDetails` example imports the type-only `MiniflareOptions` alongside `Miniflare` in a JS module; only `Miniflare` is imported here.
- Browser Run conflict inside the official docs: this page (https://developers.cloudflare.com/workers/local-development/) says "There is no current local simulation for Browser Run" and recommends `remote: true`, while the bindings matrix (https://developers.cloudflare.com/workers/local-development/bindings-per-env/, see [bindings-per-env.md](./bindings-per-env.md)) marks Browser Run with both a local simulation and a remote binding connection. The twins carry no dates, so which is newer cannot be determined. Practical rule: set `remote: true` on the `browser` binding for real headless-browser behavior (works under both readings); without it Wrangler issues a warning.
- Miniflare is not a hardened sandbox. Do not run untrusted or potentially malicious Worker code directly on your machine; run the whole development process inside a secure sandbox such as a virtual machine. This applies to `wrangler dev`, `vite dev`, `vite preview`, direct Miniflare use, and Miniflare-based testing tools.
- `remote: true` changes which resource your code accesses, but your Worker code still executes locally. Legacy `wrangler dev --remote` executes your code on Cloudflare.
- Data modification: writes, deletes, and updates on remote bindings affect actual data (preview or production).
- Billing: remote binding operations incur standard operational costs (KV operations, R2 storage/operations, AI requests, D1 usage).
- Network latency applies to remote bindings.
- The doc's API heading anchors reference `experimental_maybeStartOrUpdateProxySession` / `maybeStartOrUpdateRemoteProxySession` inconsistently; the example imports `maybeStartOrUpdateRemoteProxySession` from `wrangler`.
- Inbound TCP and gRPC (Local development page, `connect` listener): if your Worker implements a gRPC service in a `fetch()` handler, [test it with gRPC-Web](https://developers.cloudflare.com/workers/runtime-apis/grpc/#test-locally-with-grpc-web) on the development server's HTTP port. You only need a TCP listener if your Worker handles the raw connection. To receive raw TCP connections locally, export a `connect()` handler and configure a TCP listener. Exporting the handler alone does not create a listener; the port comes from this configuration. Connect TCP clients to `localhost:8788`:

```jsonc
{
	"connect": [{ "protocol": "tcp", "port": 8788 }],
}
```

The same page shows the `cloudflare.config.ts` form (used by `cf`) of this listener:

```ts
import { defineConfig, triggers } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig({
	worker: {
		name: "my-worker",
		entrypoint,
		compatibilityDate: "$today",
		triggers: [triggers.connect({ protocol: "tcp", port: 8788 })],
	},
});
```

- Browser Run (updated): by default, local development runs Puppeteer, Playwright, Chrome DevTools Protocol (CDP), and `.quickAction()` calls against local Chrome with limited feature support (https://developers.cloudflare.com/browser-run/faq/#does-local-development-support-all-browser-run-features). Use a remote binding to access Cloudflare's managed Browser Run service. This supersedes the earlier statement in this page that Browser Run has no local simulation.
- Media Transformations has no local simulation: use `remote: true` to transform videos while your Worker runs locally.

```jsonc
{
	"media": {
		"binding": "MEDIA",
		"remote": true
	}
}
```

- Remote-binding defaults: Workers AI and Media Transformations use remote resources by default; if you omit `remote`, Wrangler warns, and `remote: true` suppresses the warning. Vectorize and mTLS require `remote: true` to connect (omitting it warns and does not connect). Wrangler rejects `remote: false` for Workers AI, Media Transformations, Vectorize, and mTLS because none have a local simulation (Images does have one). Browser Run, Vectorize, mTLS, and Images: `remote: true` is recommended.
- Hyperdrive: set `remote: true` to use your deployed Hyperdrive configuration while your Worker runs locally; to connect directly to a database instead, configure `localConnectionString` without `remote: true`.
- For automated tests that must run completely offline without Cloudflare credentials or remote usage charges, see "Offline and local binding support" in `../vitest-integration/vitest-overview.md`.
- The official page also says you can start the development server with the Cloudflare CLI (`cf dev`, see the cloudflare-cli skill).
- Source: https://developers.cloudflare.com/workers/local-development/ (cloudflare-docs production `f49b5fc50`, fetched 2026-12-26)

## Related

- [Supported bindings per development mode](./bindings-per-env.md)
- [Environment variables and secrets](./environment-variables.md)
- [Adding local data](./local-data.md)
- [Choosing between Wrangler & Vite](./wrangler-vs-vite.md)
- [Wrangler commands](../commands/README.md)
