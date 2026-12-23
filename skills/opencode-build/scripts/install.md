---
source: https://opencode.ai/docs/build/sdk/
---

# Install client, SDK, and AI packages

Commands to add the OpenCode network client (`@opencode/client`), the embedded SDK (`@opencode/sdk`), the model library (`@opencode/ai`, Rust crate `opencode-ai`), and their Effect variants.

## Signature / Usage

### Network client (JavaScript)

Source: https://opencode.ai/docs/build/client/

```sh
bun add @opencode/client
```

### Network client (Effect)

Source: https://opencode.ai/docs/build/client/effect/

```sh
bun add @opencode/client effect@4.0.1
```

Node-only local background service entrypoint (`@opencode/client/effect/service`):

```sh
bun add @effect/platform-node@4.0.1
```

### Embedded SDK

Source: https://opencode.ai/docs/build/sdk/

```sh
bun add @opencode/sdk
```

### Embedded SDK (Effect)

Source: https://opencode.ai/docs/build/sdk/effect/

```sh
bun add @opencode/sdk effect@4.0.1
```

### Embedded SDK on Cloudflare Durable Objects

Source: https://opencode.ai/docs/build/sdk/cloudflare/

```sh
bun add @opencode/sdk
```

Wrangler configuration required by the guide:

```jsonc title="wrangler.jsonc"
{
  "compatibility_flags": ["nodejs_compat"]
}
```

### AI library (JavaScript)

Source: https://opencode.ai/docs/build/ai/

```sh
bun add @opencode/ai
```

### AI library (Effect)

Source: https://opencode.ai/docs/build/ai/effect/

```sh
bun add @opencode/ai effect@4.1.0
```

### AI library (Rust)

Source: https://opencode.ai/docs/build/ai/rust/ (needs Rust 1.88 or later)

```sh
cargo add opencode-ai
```

## Notes

- For the JavaScript packages the official docs use `bun add` only; no npm / pnpm / yarn equivalents are documented.
- `@opencode/client` connects to an OpenCode server over the network; `@opencode/sdk` hosts OpenCode in-process with no HTTP listener.
- `build/sdk/cloudflare` is OpenCode's own `@opencode/sdk/workerd` profile for Durable Objects and is distinct from cloudflare-agents and cloudflare-sandbox-containers.
- The Effect variants use the `effect` npm package (v4, pinned `4.0.1` in the client and SDK docs and `4.1.0` in the AI docs), unrelated to React's `useEffect`.
- `@opencode/ai` calls model providers directly, without running OpenCode.
- Sources: the pages above (OpenCode v2.6.7, tag `v2.6.7`, commit e78283a, retrieved 2026-12-23)

## Related

- [Plugin development commands](./plugin-dev.md)
- https://opencode.ai/docs/build/ai/
- https://opencode.ai/docs/build/client/
- https://opencode.ai/docs/build/sdk/
