---
source: https://developers.cloudflare.com/workers/local-development/bindings-per-env/
---

# Supported bindings per development mode

Matrix of which bindings support local simulations, remote binding connections, and legacy remote development.

## Signature / Usage

Local development (`wrangler dev` and the Cloudflare Vite plugin): Worker code always executes locally; bindings use local resources by default where supported, with per-binding remote connections available.

Snippet taken from https://developers.cloudflare.com/workers/local-development/#example-configuration (the matrix page itself has no code example).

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

| Binding | Local support | Remote binding connections |
| --- | --- | --- |
| **AI** | ❌ | ✅ |
| **Assets** | ✅ | ❌ |
| **Analytics Engine** | ✅ | ✅ |
| **Browser Run** | ✅ <sup>2</sup> | ✅ |
| **D1** | ✅ | ✅ |
| **Durable Objects** | ✅ | ❌ <sup>1</sup> |
| **Containers** | ✅ | ❌ |
| **Email Bindings** | ✅ <sup>3</sup> | ✅ |
| **Federated credentials** | ❌ <sup>8</sup> | Version-dependent <sup>8</sup> |
| **Flagship** | ✅ | ✅ |
| **Hyperdrive** | ✅ <sup>5</sup> | ✅ |
| **Images** | ✅ <sup>4</sup> | ✅ |
| **KV** | ✅ | ✅ |
| **Media Transformations** | ❌ | ✅ |
| **mTLS** | ❌ | ✅ |
| **OIDC tokens** | ❌ <sup>8</sup> | Version-dependent <sup>8</sup> |
| **Queues** | ✅ | ❌ <sup>6</sup> |
| **R2** | ✅ | ✅ |
| **Rate Limiting** | ✅ | ❌ |
| **Service Bindings (multiple Workers)** | ✅ | ✅ |
| **Stream** | ✅ <sup>7</sup> | ✅ |
| **Vectorize** | ❌ | ✅ |
| **Workflows** | ✅ | ❌ <sup>1</sup> |

Footnotes (from the official page; numbering follows the page's footnote order, where the markers in the table above are rendered as plain superscripts):

1. For Durable Objects and Workflows, see "Using remote resources with Durable Objects and Workflows" in `overview.md`.
2. Local development runs Puppeteer, Playwright, CDP, and `.quickAction()` calls against local Chrome with limited feature support. Wrangler downloads Chrome on first use if it is not already cached. Set `remote: true` to use Cloudflare's managed Browser Run service.
3. Local simulation logs outgoing emails and saves message content and attachments to local files without delivering them.
4. Local simulation supports image metadata and a subset of transformations. Set `remote: true` for the full Images API.
5. Set `localConnectionString` to connect directly to a database without Hyperdrive. Set `remote: true` to use your deployed configuration.
6. `remote: true` does not make Queue producer bindings send to deployed queues in local development. Messages stay in the local Queues environment.
7. Local simulation stores videos without transcoding them and does not support `createDirectUpload()`.
8. Federated credentials and OIDC tokens have no local signer. Wrangler 4.173.1 and the Cloudflare Vite plugin 2.0.3 do not support remote connections for these bindings. Full remote development (`wrangler dev --remote`) is separate and does not provide a deployed Worker identity.

For automated tests that need to run offline without Cloudflare credentials, see "Offline and local binding support" in `../vitest-integration/vitest-overview.md`.

### Remote development

Supported only in `wrangler dev --remote` — there is no Vite plugin equivalent. All Worker code is uploaded and executed on Cloudflare, and bindings always connect to remote resources. Local development with remote binding connections is recommended instead.

| Binding | Remote development |
| --- | --- |
| **AI** | ✅ |
| **Assets** | ✅ |
| **Analytics Engine** | ✅ |
| **Browser Run** | ✅ |
| **D1** | ✅ |
| **Durable Objects** | ✅ |
| **Containers** | ❌ |
| **Email Bindings** | ✅ |
| **Federated credentials** | ❌ |
| **Flagship** | ✅ |
| **Hyperdrive** | ✅ |
| **Images** | ✅ |
| **KV** | ✅ |
| **Media Transformations** | ✅ |
| **mTLS** | ✅ |
| **OIDC tokens** | ❌ |
| **Queues** | ❌ |
| **R2** | ✅ |
| **Rate Limiting** | ✅ |
| **Service Bindings (multiple Workers)** | ✅ |
| **Stream** | ✅ |
| **Vectorize** | ✅ |
| **Workflows** | ❌ |

## Notes

- Browser Run conflict inside the official docs: this matrix marks Browser Run as supporting local simulations, but the local development guide (https://developers.cloudflare.com/workers/local-development/, see [overview.md](./overview.md)) states "There is no current local simulation for Browser Run". The twins carry no dates, so which is newer cannot be determined. Practical rule: set `remote: true` on the `browser` binding for real headless-browser behavior; without it Wrangler issues a warning.
- Footnote 1 (the source table links the marker to a page-level footnote; rendered here as a plain superscript): for Durable Objects and Workflows, see "Using remote resources with Durable Objects and Workflows" in `overview.md` for recommended workarounds.
- Updated against the 2026-12-10 revision: the "Local simulations" column is now "Local support"; Browser Run, Email Bindings, Hyperdrive, Images, and Stream carry footnotes; Hyperdrive supports remote binding connections; Queues remote binding connections are marked unsupported (footnote 6); Stream is a new row; Workflows share footnote 1 with Durable Objects. This supersedes the earlier Browser Run conflict note above.
- Footnote 8 describes wrangler 4.173.1 / Vite plugin 2.0.3. From wrangler 4.174.0, `@cloudflare/vite-plugin` 2.1.0 and `@cloudflare/vitest-plugin` 1.12.0, `remote: true` is supported on both bindings (the Worker must already be deployed; the token subject is `worker:<script tag>:dev`). Sources: https://github.com/cloudflare/workers-sdk/releases/tag/wrangler%404.174.0 , https://github.com/cloudflare/workers-sdk/releases/tag/%40cloudflare%2Fvite-plugin%402.1.0 , https://github.com/cloudflare/workers-sdk/releases/tag/%40cloudflare%2Fvitest-plugin%401.12.0
- Source: https://developers.cloudflare.com/workers/local-development/bindings-per-env/ (cloudflare-docs production `71961e3`, fetched 2026-12-24)

## Related

- [Local development](./overview.md)
- [Choosing between Wrangler & Vite](./wrangler-vs-vite.md)
