---
source: https://developers.cloudflare.com/cf/projects/cloudflare-config/
---

# Configure the Worker

## Signature / Usage

The `worker` object supports these fields:

| Field                | Required    | Purpose                                                                          |
| -------------------- | ----------- | -------------------------------------------------------------------------------- |
| `name`               | Yes         | Sets the Worker name                                                             |
| `compatibilityDate`  | Yes         | Selects a Workers runtime compatibility date                                     |
| `entrypoint`         | Conditional | Selects the Worker module                                                        |
| `assets`             | No          | Sets runtime request behavior for built assets                                   |
| `cache`              | No          | Configures Worker cache behavior                                                 |
| `compatibilityFlags` | No          | Turns on runtime compatibility flags                                             |
| `domains`            | No          | Publishes the Worker to custom domains                                           |
| `env`                | No          | Declares bindings and inline values                                              |
| `exports`            | No          | Configures named Worker, Durable Object, and Workflow exports                    |
| `limits`             | No          | Sets CPU and subrequest limits                                                   |
| `logpush`            | No          | Sends trace events to Workers Logpush                                            |
| `observability`      | No          | Configures logs, traces, and sampling                                            |
| `placement`          | No          | Configures smart or targeted placement                                           |
| `previewUrls`        | No          | Controls [version preview URLs](https://developers.cloudflare.com/workers/versions-and-deployments/version-urls/) |
| `tailConsumers`      | No          | Sends events to Tail Workers                                                     |
| `triggers`           | No          | Declares routes, queues, schedules, and sockets                                  |
| `unsafe`             | No          | Passes unsupported metadata through to deployment                                |
| `workersDev`         | No          | Controls the `workers.dev` route                                                 |

The `assets` object controls runtime behavior only. It configures HTML
handling, not-found handling, and whether matching requests run the Worker
first. It does not select the asset source.

Use `domains` for custom domains. Use `triggers.fetch()` for routes.

### Minimum Worker configuration

Snippet taken from https://developers.cloudflare.com/cf/projects/cloudflare-config/

```ts
import { defineConfig } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig({
	worker: {
		name: "example-worker",
		entrypoint,
		compatibilityDate: "<COMPATIBILITY_DATE>",
	},
});
```

## Options / Props

The `worker` object has 21 top-level fields. Rows with a dotted name describe nested properties. `[]` marks an array element. `Required` for a nested property applies when its parent object is set.

| Field | Required | Type | Description |
| --- | --- | --- | --- |
| `name` | Yes | `string` | The name of the Worker. |
| `compatibilityDate` | Yes | `string` | The [compatibility date](https://developers.cloudflare.com/workers/configuration/compatibility-dates/) in `yyyy-mm-dd` format. The Worker gets the runtime behavior changes made up to this date. |
| `compatibilityFlags` | No | `string[]` | [Compatibility flags](https://developers.cloudflare.com/workers/configuration/compatibility-flags/) that turn individual runtime behavior changes on or off, regardless of `compatibilityDate`. |
| `entrypoint` | No | `string \| WorkerModule` | The Worker's entrypoint module. Import it with the `cf-worker` import attribute so that types are inferred from it, or set its path. Omit it for a Worker that only serves static assets. |
| `assets` | No | `object` | How requests are routed to the Worker's [static assets](https://developers.cloudflare.com/workers/static-assets/). The build tool determines which files are assets. |
| `assets.htmlHandling` | No | `"auto-trailing-slash" \| "drop-trailing-slash" \| "force-trailing-slash" \| "none"` | How requests for HTML files are handled. Refer to [HTML handling](https://developers.cloudflare.com/workers/static-assets/routing/advanced/html-handling/). Default: `"auto-trailing-slash"` |
| `assets.notFoundHandling` | No | `"single-page-application" \| "404-page" \| "none"` | How requests that do not match an asset are handled. Refer to [Routing behavior](https://developers.cloudflare.com/workers/static-assets/#routing-behavior). Default: `"none"` |
| `assets.basePath` | No | `string` | The URL path prefix that assets are served from, such as `"/docs"`. Refer to [Serving a subdirectory](https://developers.cloudflare.com/workers/static-assets/routing/advanced/serving-a-subdirectory/). Default: `"/"` |
| `assets.runWorkerFirst` | No | `string[] \| boolean` | Whether requests [invoke the Worker first](https://developers.cloudflare.com/workers/static-assets/routing/worker-script/#run-your-worker-script-first), before assets are matched. `true` applies to all requests, and path patterns to matching requests. Patterns prefixed with `!` are excluded. Default: `false` |
| `domains` | No | `Array<string \| CustomDomain>` | [Custom domains](https://developers.cloudflare.com/workers/configuration/routing/custom-domains/) that serve the Worker. A string serves production traffic. Use a `CustomDomain` object to also, or only, serve Previews. Domain settings are applied when the Worker is deployed. Preview uploads use the existing domains without applying them. |
| `domains[].hostname` | Yes | `string` | The hostname, such as `"app.example.com"`. |
| `domains[].production` | Yes | `boolean` | Whether the hostname serves production traffic. |
| `domains[].previews` | Yes | `boolean` | Whether subdomains of the hostname serve [Previews](https://developers.cloudflare.com/workers/previews/custom-domains/). |
| `triggers` | No | `Trigger[]` | Event triggers that invoke the Worker: fetch routes, queue consumers, cron schedules, Email Routing addresses, and raw sockets. Create entries with `triggers.fetch()`, `triggers.queue()`, `triggers.scheduled()`, `triggers.email()`, or `triggers.connect()`. Refer to [Declare triggers](./config-triggers.md#declare-triggers). |
| `tailConsumers` | No | `object[]` | [Tail Workers](https://developers.cloudflare.com/workers/observability/logs/tail-workers/) that receive the Worker's tail events in their `tail()` handler. |
| `tailConsumers[].worker` | Yes | `string` | The name of the Tail Worker. |
| `cache` | No | `object` | [Workers Cache](https://developers.cloudflare.com/workers/cache/configuration/) settings for the Worker. |
| `cache.enabled` | Yes | `boolean` | Whether caching is enabled. |
| `cache.crossVersionCache` | No | `boolean` | Whether cached responses are shared between Worker versions. Default: `false` |
| `placement` | No | `object` | [Placement](https://developers.cloudflare.com/workers/configuration/placement/) settings, which control where the Worker runs. |
| `placement.mode` | No | `"off" \| "smart" \| "targeted"` | The placement mode. |
| `placement.hint` | No | `string` | A location hint that Smart Placement uses to place the Worker. |
| `placement.region` | No | `string` | The cloud region to run the Worker near, such as `"aws:us-east-1"`. |
| `placement.host` | No | `string` | The host and port to run the Worker near, such as `"db.example.com:5432"`. |
| `placement.hostname` | No | `string` | The hostname to run the Worker near, such as `"api.example.com"`. |
| `limits` | No | `object` | [Limits](https://developers.cloudflare.com/workers/platform/limits/) for each invocation of the Worker. They are enforced when deployed, not during local development. |
| `limits.cpuMs` | No | `number` | The maximum CPU time per invocation, in milliseconds. |
| `limits.subrequests` | No | `number` | The maximum number of subrequests per invocation. |
| `logpush` | No | `boolean` | Whether the Worker's trace events are sent to [Workers Logpush](https://developers.cloudflare.com/workers/observability/logs/logpush/). This does not create a Logpush job. Default: `false` |
| `observability` | No | `object` | [Observability](https://developers.cloudflare.com/workers/observability/) settings for the Worker's logs and traces. |
| `observability.enabled` | No | `boolean` | Whether logs are enabled. Shorthand for `logs.enabled`. |
| `observability.headSamplingRate` | No | `number` | The fraction of requests that are logged, from `0` to `1`. Default: `1` |
| `observability.redactQueryString` | No | `boolean` | Whether query strings are removed from request URLs in logs and traces. Default: `false` |
| `observability.issues` | No | `object` | [Workers Issues](https://developers.cloudflare.com/workers/observability/issues/) settings. |
| `observability.issues.enabled` | No | `boolean` | Whether Issues are enabled. |
| `observability.logs` | No | `object` | [Workers Logs](https://developers.cloudflare.com/workers/observability/logs/workers-logs/) settings. |
| `observability.logs.enabled` | No | `boolean` | Whether logs are enabled. |
| `observability.logs.headSamplingRate` | No | `number` | The fraction of requests that are logged, from `0` to `1`. Default: `1` |
| `observability.logs.invocationLogs` | No | `boolean` | Whether [invocation logs](https://developers.cloudflare.com/workers/observability/logs/workers-logs/#invocation-logs) are recorded. Default: `true` |
| `observability.logs.persist` | No | `boolean` | Whether logs are stored by Cloudflare, where they can be queried in the dashboard. Default: `true` |
| `observability.logs.destinations` | No | `string[]` | The names of the [OpenTelemetry destinations](https://developers.cloudflare.com/workers/observability/opentelemetry-export/) that logs are exported to. |
| `observability.traces` | No | `object` | [Tracing](https://developers.cloudflare.com/workers/observability/traces/) settings. |
| `observability.traces.enabled` | No | `boolean` | Whether traces are enabled. |
| `observability.traces.headSamplingRate` | No | `number` | The fraction of requests that are traced, from `0` to `1`. Default: `1` |
| `observability.traces.persist` | No | `boolean` | Whether traces are stored by Cloudflare, where they can be queried in the dashboard. Default: `true` |
| `observability.traces.destinations` | No | `string[]` | The names of the [OpenTelemetry destinations](https://developers.cloudflare.com/workers/observability/opentelemetry-export/) that traces are exported to. |
| `access` | No | `object` | [Cloudflare Access](https://developers.cloudflare.com/workers/configuration/cloudflare-access/) settings for the Worker. |
| `access.dev` | No | `object` | Simulated Access authentication for [local development](https://developers.cloudflare.com/workers/configuration/cloudflare-access/#test-ctxaccess-locally). |
| `access.dev.aud` | Yes | `string` | The Access application audience tag (`aud`). |
| `access.dev.identity` | No | `Record<string, unknown>` | The identity returned by `ctx.access.getIdentity()`. |
| `images` | No | `object` | [Cloudflare Images](https://developers.cloudflare.com/images/) settings for the Worker. To use Images from the Worker's code, add an Images binding to `env`. |
| `images.urlTransformations` | No | `object` | Settings for [transformation URLs](https://developers.cloudflare.com/images/optimization/transformations/url/#worker-configuration) under `/cdn-cgi/image/`. |
| `images.urlTransformations.enabled` | Yes | `boolean` | Whether transformation URLs are enabled. Set it to `false` to disable them, overriding any zone setting. |
| `images.urlTransformations.allowedOrigins` | No | `string[]` | The origins that source images can be fetched from, without the protocol, such as `"images.example.com"`, `"*.example.com"`, or `"images.example.com/uploads/"`. When set, only these origins are allowed, and the Worker's own zone is not implied. `["*"]` allows any origin, which lets anyone use the Worker to transform images from any site. Up to 10 entries. |
| `workersDev` | No | `boolean` | Whether the Worker is served on its [`workers.dev`](https://developers.cloudflare.com/workers/configuration/routing/workers-dev/) URL, `<name>.<subdomain>.workers.dev`. Defaults to `true` when the Worker has no fetch triggers or `domains`, and `false` otherwise. |
| `previewUrls` | No | `boolean` | Whether [Version URLs](https://developers.cloudflare.com/workers/versions-and-deployments/version-urls/), such as `<version-prefix>-<name>.<subdomain>.workers.dev`, and `workers.dev` Preview URLs are enabled. Defaults to the value of `workersDev`. |
| `experimental` | No | `object` | Experimental features. They may change or be removed without a major version bump. |
| `experimental.streamingTailConsumers` | No | `object[]` | [Tail Workers](https://developers.cloudflare.com/workers/observability/logs/tail-workers/) that receive the Worker's tail events in their `tailStream()` handler. |
| `experimental.streamingTailConsumers[].worker` | Yes | `string` | The name of the Tail Worker. |
| `experimental.firstPartyWorker` | No | `boolean` | Whether the Worker is an internal-only first-party Worker. |
| `unsafe` | No | `object` | Worker settings that this config does not model, passed through without validation. |
| `unsafe.metadata` | No | `Record<string, unknown>` | Fields added to the Worker's upload metadata, which override fields set by the rest of the config. |
| `unsafe.capnp` | No | `object` | Cap'n Proto schemas to upload with the Worker, as source schemas or a compiled schema. |
| `unsafe.capnp.basePath` | No | `string` | The directory that `sourceSchemas` are resolved from. |
| `unsafe.capnp.sourceSchemas` | No | `string[]` | The paths of the `.capnp` source schemas. |
| `unsafe.capnp.compiledSchema` | No | `string` | The path of a compiled schema. |
| `env` | No | `Record<string, Binding \| false \| null \| undefined>` | Bindings on the Worker's `env` object, keyed by name. Create entries with the `bindings` methods, such as `bindings.kv()`. Entries set to `false`, `null`, or `undefined` are omitted, so bindings can be included conditionally. Refer to [Declare bindings](./config-bindings-1.md#declare-bindings). |
| `exports` | No | `Record<string, Export>` | Settings for the Worker's exports, keyed by export name: `default` or the name of an exported class. Create entries with `exports.worker()`, `exports.durableObject()`, or `exports.workflow()`. Refer to [Declare exports](./config-exports-1.md#declare-exports). |

## Notes

- Source: https://developers.cloudflare.com/cf/projects/cloudflare-config/ (cloudflare-docs 0601837, retrieved 2026-12-23)
- Source: https://developers.cloudflare.com/cf/projects/config-explorer/ (Generated from `@cloudflare/config` 1.3.1, retrieved 2026-12-23) for the descriptions of the top-level fields.
- Source: https://registry.npmjs.org/@cloudflare/config/-/config-1.3.1.tgz (`@cloudflare/config` 1.3.1, `dist/public-sxv8fecx.d.mts`, MIT) for types and for nested properties, including those without their own explorer entry, such as `assets.notFoundHandling`, `observability.headSamplingRate`, the targeted `placement` forms, and `domains[]`.
- The field table of the guide lists 18 fields. The explorer and the published types also have `access`, `images`, and `experimental`.
- `placement.mode` is required in the `"off"` / `"smart"` form and optional in the `"targeted"` form, which takes one of `region`, `host`, or `hostname`.
- At least one of `production` and `previews` in a `CustomDomain` object must be `true` (published types).
- `unsafe.capnp` takes one of two forms: `basePath` with `sourceSchemas` (both required), or `compiledSchema` alone (required).
- `experimental.firstPartyWorker` is marked `@internal` in the published types.

## Related

- [cloudflare.config.ts overview](./config-overview.md)
- [Declare triggers](./config-triggers.md)
- [Declare exports](./config-exports-1.md)
- [Binding builder reference](./config-bindings-2.md)
