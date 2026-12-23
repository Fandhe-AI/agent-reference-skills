---
source: https://developers.cloudflare.com/containers/configuration/environment-variables/
---

# Environment variables

Runtime variables the container runtime sets automatically, plus user-defined variables passed in the `env` option of `ctx.container.start()`.

## Signature / Usage

Adapted (not in the official docs): the official fragment is shown inside a Durable Object method, because `this` is undefined at the top level of a Worker module.

```js
import { DurableObject } from "cloudflare:workers";

export class MyContainer extends DurableObject {
	startContainer() {
		const container = this.ctx.container;
		container.start({
			image: container.images.base,
			enableInternet: false,
			env: {
				MY_CUSTOM_VAR: "value",
				ANOTHER_VAR: "another_value",
			},
		});
	}
}
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| CLOUDFLARE_APPLICATION_ID | string | — | ID of the Containers application. |
| CLOUDFLARE_COUNTRY_A2 | string | — | ISO 3166-1 Alpha 2 code of the country the container is placed in. |
| CLOUDFLARE_LOCATION | string | — | Name of the location the container is placed in. |
| CLOUDFLARE_REGION | string | — | Region name. |
| CLOUDFLARE_DURABLE_OBJECT_ID | string | — | ID of the Durable Object instance the container is bound to; useful to identify instances on the dashboard. |

## Notes

- User-defined variables are passed in the `env` option of [`ctx.container.start()`](https://developers.cloudflare.com/containers/api/durable-object-container/#start). In production, processes started with `exec()` do not receive them, except `PATH`. Local Docker development can inherit them. To make your code work in both environments, pass the variables in the `env` option of `exec()`.
- Outbound HTTPS interception: if you use `NODE_EXTRA_CA_CERTS` to trust the interception CA (see outbound-traffic.md), set it before Node.js starts. For the main container process, set it in your Dockerfile with `ENV`, in the entrypoint, or in the `env` option of `start()`. For a process that you launch with `exec()`, pass it in the `env` option of that call.
- Migration: the deprecated `Container` class from `@cloudflare/containers` set these through `envVars`; the migration guide maps `envVars` to the `env` option of `start()`. See api-comparison.md.
- Adapted from the official docs: the `start()` fragment is wrapped in a Durable Object method.
- Source: https://developers.cloudflare.com/containers/configuration/environment-variables/ (cloudflare-docs production `71961e3c3`, fetched 2026-12-24).
- Keep secrets in Worker secrets and pass only required values at start; avoid putting real secrets in source-controlled configuration.

## Related

- [API comparison](./api-comparison.md)
- [Handle outbound traffic](./outbound-traffic.md)
- [Durable Object Container API](./durable-object-container.md)
