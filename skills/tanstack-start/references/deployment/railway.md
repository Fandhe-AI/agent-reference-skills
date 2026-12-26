---
source: https://tanstack.com/start/latest/docs/framework/react/guide/hosting#railway--official-partner
---

# Railway

Official Hosting Partner.

## Signature / Usage

Railway runs TanStack Start as a Node.js service. For a new app, use the TanStack CLI's Railway option to add Nitro and a production start script:

```bash
npx @tanstack/cli@latest create my-app --deployment railway
```

For an existing Vite app, follow the [Nitro setup](./nitro.md) and add a `start` script that runs `node .output/server/index.mjs`. For an Rsbuild app, follow the [Node.js Rsbuild instructions](./node-docker.md) to serve the client assets and server bundle.

1. Push your app to GitHub and connect the repository to a Railway service.
2. Railpack installs dependencies, runs the build script, and starts the app.
3. In the service's networking settings, generate a public domain to open the app over HTTPS.

For a working example with a database, the [TanStack Start and PostgreSQL template](https://railway.com/deploy/tanstack-start?utm_medium=integration&utm_source=docs&utm_campaign=tanstack) deploys a Start app with Drizzle migrations and a private database connection.

The [Dispatch template](https://railway.com/deploy/tanstack-start-ai-railway-sandboxes?utm_medium=integration&utm_source=docs&utm_campaign=tanstack) shows how to use [TanStack AI's Railway sandbox provider](https://tanstack.com/ai/latest/docs/sandbox/providers-advanced#railway) in a Start app. Dispatch runs Claude Code in a sandbox for each task and saves the activity and result in PostgreSQL. Agent runs require an Anthropic API key and a Railway project token.

See [Railway's TanStack Start guide](https://railway.com/guides/tanstack-start?utm_medium=integration&utm_source=docs&utm_campaign=tanstack) for more details.

Nitro setup for an existing Vite app:

```tsx
// vite.config.ts
import { tanstackStart } from '@tanstack/react-start/plugin/vite'
import { defineConfig } from 'vite'
import { nitro } from 'nitro/vite'
import viteReact from '@vitejs/plugin-react'

export default defineConfig({
  plugins: [tanstackStart(), nitro(), viteReact()],
})
```

## Notes

- Source: https://github.com/TanStack/router/blob/release-2026-12-23-1819/docs/start/framework/react/guide/hosting.md (tag `release-2026-12-23-1819`, `@tanstack/react-start` 1.170.3, fetched 2026-12-26) (section: Railway)

## Related

- [Nitro](./nitro.md)
- [Node.js / Docker](./node-docker.md)
