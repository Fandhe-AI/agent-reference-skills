# vite-plugin

| Name | Description | Path |
|------|-------------|------|
| Vite plugin overview | Full-featured Vite and Workers runtime integration, features, use cases | [overview.md](./overview.md) |
| Migrate from v1 to v2 | Vite plugin v2 differences: `cloudflare.config.ts`, `cf deploy`, `.cloudflare/output`, `ssr` environment | [v2-migration.md](./v2-migration.md) |
| Add a Vite frontend to an existing Worker | SPA + API + WebSocket from one Worker with a sibling `frontend` directory (v2, `cf`) | [existing-worker.md](./existing-worker.md) |
| Vite+ on Workers | Using Vite+ (`vp`) with the Cloudflare Vite plugin, Oxlint preset for Workers | [vite-plus.md](./vite-plus.md) |
| Get started | Create a standalone Worker with Vite and the plugin | [get-started.md](./get-started.md) |
| Tutorial | React SPA with an API Worker, build, preview, deploy | [tutorial.md](./tutorial.md) |
| API | `cloudflare()`, `PluginConfig`, `AuxiliaryWorkerConfig` options | [api.md](./api.md) |
| Cloudflare Environments | `CLOUDFLARE_ENV`, local dev secrets, Vite modes | [cloudflare-environments.md](./cloudflare-environments.md) |
| Debugging | `/__debug` DevTools and VS Code launch config | [debugging.md](./debugging.md) |
| Migrating from wrangler dev | Input/output config, ignored and replaced options | [migrating-from-wrangler-dev.md](./migrating-from-wrangler-dev.md) |
| Non-JavaScript modules | Importable `.txt` / `.html` / `.sql` / `.bin` / `.wasm` modules | [non-javascript-modules.md](./non-javascript-modules.md) |
| Programmatic configuration | `config` option: object, function, in-place edit, merging | [programmatic-configuration.md](./programmatic-configuration.md) |
| Secrets | `.dev.vars` handling in dev, build and preview | [secrets.md](./secrets.md) |
| Static Assets | Client build detection, `assets` config, ASSETS binding, headers/redirects | [static-assets.md](./static-assets.md) |
| Vite Environments | Worker-to-Vite-environment naming, `ssr` for frameworks | [vite-environments.md](./vite-environments.md) |
