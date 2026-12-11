---
source: https://developers.cloudflare.com/kv/concepts/kv-namespaces/
---

# KV namespaces

A KV namespace is a key-value database replicated to Cloudflare's global network. Bind namespaces in your Worker configuration file (`cloudflare.config.ts` or Wrangler) or via the Cloudflare dashboard.

## Signature / Usage

`cloudflare.config.ts` (Cloudflare CLI `cf`):

```ts
import { bindings, defineConfig } from "cf/config";
import * as entrypoint from "./src/index.ts" with { type: "cf-worker" };

export default defineConfig({
	worker: {
		name: "my-worker",
		entrypoint,
		compatibilityDate: "<COMPATIBILITY_DATE>",
		env: {
			TEST_NAMESPACE: bindings.kv({ id: "<TEST_ID>" }),
		},
	},
});
```

Wrangler configuration file:

```jsonc
{
	"kv_namespaces": [
		{
			"binding": "<TEST_NAMESPACE>",
			"id": "<TEST_ID>"
		}
	]
}
```

## Options / Props

`bindings.kv()` in `cloudflare.config.ts` (the property key under `worker.env` is the binding name):

| Name | Type | Description |
|------|------|-------------|
| id | `string` (optional) | The ID of an existing KV namespace. Optional when deploying with `cf deploy` (which auto-provisions a namespace by default via `--provision`); required when targeting an existing namespace or running `cf kv` commands against it. |
| dev | `object` (optional) | Local development options. Set `dev: { remote: true }` to connect to the remote KV namespace during `cf dev`. |

Each entry of the Wrangler `kv_namespaces` array:

| Name | Type | Description |
|------|------|-------------|
| binding | `string` (required) | The binding name used to refer to the KV namespace. |
| id | `string` (required) | The ID of the KV namespace. |
| preview_id | `string` (optional) | The ID of the KV namespace used during `wrangler dev`. |

## Notes

- Source: https://developers.cloudflare.com/kv/concepts/kv-namespaces/ (cloudflare-docs production `9849621`, retrieved 2026-12-10).
- `cloudflare.config.ts` has no `preview_id` field. During `cf dev`, bindings use local storage by default unless `dev: { remote: true }` is set. To use a different namespace `id` for Worker Previews or modes, pass a function to `defineConfig(({ mode, isPreview }) => ...)`.
- KV namespace IDs are public and bound to your account.
- Namespaces can optionally be restricted to a jurisdiction (see `data-location.md`).
- Dashboard binding steps: **Workers & Pages** > select your Worker > **Settings** > **Bindings** > **Add** > **KV Namespace** > enter the variable name > select the namespace > **Deploy**.

## Related

- [kv-bindings.md](./kv-bindings.md)
- [data-location.md](./data-location.md)
- [kv-commands.md](./kv-commands.md)
