---
source: https://developers.cloudflare.com/containers/concepts/placement/
---

# Placement

How Cloudflare places Container instances and how Durable Object jurisdiction affects placement. With the `durable_object` scheduling policy, your Durable Object starts a Container instance on demand through `ctx.container.start()`, and Cloudflare selects a suitable location based on request routing, available capacity, and image availability. Application-level placement constraints apply to the `default` scheduling policy.

## Signature / Usage

Placement constraints for applications that use the `default` scheduling policy, set in `cloudflare.config.ts`:

```ts
import { defineConfig, defineContainer, exports } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

const myContainer = defineContainer({
	name: "my-container",
	image: { reference: "docker.io/my-org/my-image:latest" },
	constraints: {
		regions: ["ENAM", "WNAM"],
		jurisdiction: "fedramp",
	},
});

export default defineConfig({
	worker: {
		name: "my-container-worker",
		entrypoint,
		compatibilityDate: "$today",
		exports: {
			MyContainer: exports.durableObject({
				storage: "sqlite",
				container: myContainer,
			}),
		},
	},
	containers: [myContainer],
});
```

Or in Wrangler configuration:

```jsonc
{
  "$schema": "./node_modules/wrangler/config-schema.json",
  "containers": [
    {
      "class_name": "MyContainer",
      "image": "docker.io/my-org/my-image:latest",
      "constraints": {
        "regions": [
          "ENAM",
          "WNAM"
        ],
        "jurisdiction": "fedramp"
      }
    }
  ]
}
```

```toml
[[containers]]
class_name = "MyContainer"
image = "docker.io/my-org/my-image:latest"

[containers.constraints]
regions = ["ENAM", "WNAM"]
jurisdiction = "fedramp"
```

## Options / Props

### Regions (`constraints.regions`)

| Name | Type | Default | Description |
|------|------|---------|-------------|
| ENAM | string | — | Eastern North America |
| WNAM | string | — | Western North America |
| EEUR | string | — | Eastern Europe |
| WEUR | string | — | Western Europe |
| APAC | string | — | Asia Pacific |
| SAM | string | — | South America |
| ME | string | — | Middle East (limited capacity) |
| OC | string | — | Oceania (limited capacity) |
| AFR | string | — | Africa (limited capacity) |

### Jurisdictions (`constraints.jurisdiction`)

| Name | Type | Default | Description |
|------|------|---------|-------------|
| eu | string | — | EEUR, WEUR; EU data residency |
| us | string | — | ENAM, WNAM; US data residency |
| fedramp | string | — | ENAM, WNAM; FedRAMP regions |

## Notes

- Placement and routing: a Container and its associated Durable Object are not guaranteed to run in the same location. Requests to a running Container reach that instance regardless of where they originate; after it stops, the next start may use a different location.
- Jurisdiction (`durable_object` policy): Container placement uses the jurisdiction of its associated Durable Object namespace (configured through the Durable Objects data location API). The `durable_object` policy does not support application-level regional constraints or application-level EU and US jurisdiction settings. Jurisdiction controls where instances run, not where images or snapshots are stored; confirm the supported image workflow with your account team if storage location is a requirement.
- The `regions` and `jurisdiction` constraints below apply to applications that use the `default` scheduling policy.
- Limited-capacity regions (ME, OC, AFR) cannot be used exclusively: include at least one other region, or contact support for dedicated access.
- When both `jurisdiction` and `regions` are set, the regions must be valid for that jurisdiction (`jurisdiction: "eu"` with `regions: ["ENAM"]` is invalid).
- Source conflict: this page's jurisdiction table lists `eu`, `us`, and `fedramp`, while the Wrangler configuration key reference (cloudflare-wrangler skill) lists only `eu` and `fedramp`. Treat `us` as unconfirmed for the Wrangler key and prefer `regions: ["ENAM", "WNAM"]` for US-only placement. The wrangler 4.176.0 release notes also list `us` as a `constraints.jurisdiction` value (https://github.com/cloudflare/workers-sdk/releases/tag/wrangler%404.176.0), but the key reference still lists only `eu` and `fedramp`.
- `constraints` is a `containers` key in `cloudflare.config.ts` or the Wrangler configuration; the cloudflare-wrangler skill owns the full key table (see wrangler-configuration.md for a summary).
- Source: https://developers.cloudflare.com/containers/concepts/placement/ (cloudflare-docs production `9849621`, fetched 2026-12-10).

## Related

- [Architecture and lifecycle](./architecture.md)
- [Wrangler configuration](./wrangler-configuration.md)
