---
source: https://docs.expo.dev/router/web/api-routes/
---

# API Routes

Create server endpoints with Expo Router by adding `+api.ts` files to the **app** directory. Handlers run on a server (WinterCG-compliant environment) and use the standard `Request` / `Response` objects.

## Signature / Usage

```ts
// src/app/hello+api.ts
export function GET(request: Request) {
  return Response.json({ hello: 'world' });
}
```

Dynamic segment with route params as the second argument:

```ts
// src/app/blog/[post]+api.ts
export async function GET(request: Request, { post }: Record<string, string>) {
  return Response.json({ ... });
}
```

Enable server output in app config (SDK 58 and later: API routes are enabled by default with `web.output: "server"`):

```json
{
  "web": {
    "output": "server"
  }
}
```

Combine API routes with prerendered HTML (SDK 58 and later):

```json
{
  "expo": {
    "web": { "output": "static" },
    "plugins": [["expo-router", { "apiRoutes": true }]]
  }
}
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `GET`, `POST`, `PUT`, `PATCH`, `DELETE`, `HEAD`, `OPTIONS` | exported functions | Executed when the matching HTTP method is received. Unsupported methods return `405: Method not allowed`. |
| `apiRoutes` (`expo-router` plugin) | boolean | `true` enables API routes with `static` output. `false` disables them while keeping the rendering mode. Enabling requires `static` or `server` output; an explicit `false` is accepted in any output mode. |
| `origin` (`expo-router` plugin) | string | Base URL that relative `fetch('/path')` requests resolve to in production. In development, relative fetches target the dev server origin. |

Server code can use the `expo-server` Runtime API (`StatusError`, `origin()`, `environment()`, `runTask()`, `deferTask()`, `setResponseHeaders()`); see [Server runtime](./server-runtime.md).

## Notes

- Distinct from other frameworks: this is not the Next.js App Router route handler API nor the hono / fastify server APIs. `+api.ts` files and `expo-server` are Expo Router specific. See the nextjs-app, hono and fastify skills for those frameworks.
- API route filenames cannot have platform-specific extensions (**hello+api.web.ts** does not work).
- Errors thrown during a request return `500: Internal server error`.
- Bundled with Expo CLI and Metro; server routes can read all environment variables (not only `EXPO_PUBLIC_`). Secret stripping from the client bundle requires `expo/metro-config` in **metro.config.js**. Client code importing a secret includes it in the client bundle for all files in **src/app** other than `+api.ts` files.
- Production requires a deployed server. Export with `npx expo export --platform web` (add `--no-ssg` to export only server code); test locally with `npx expo serve`.
- Native deployment is alpha. Set `origin` in the `expo-router` plugin, or use `EXPO_UNSTABLE_DEPLOY_SERVER=1` for automatic versioned deployment during Expo Build (not supported with **app.config.js** / **app.config.ts**; skip with `EXPO_NO_DEPLOY=1`; logs in `.expo/logs/deploy.log`; does not run in `EXPO_OFFLINE` mode).
- Hosting on third-party services (Bun, Express, Netlify, Vercel adapters) is described in [Server runtime](./server-runtime.md).
- Known limitations: no dynamic imports (everything but Node.js built-ins is bundled into one file, so libraries with multiple platform binaries such as `sharp` cannot be used); ESM is not supported at runtime (code is transpiled to CommonJS).
- Source: https://docs.expo.dev/router/web/api-routes/ (docs/pages/router/web/api-routes.mdx at main commit 6c77f16); the official docs now name the services Expo Hosting / Expo Update / Expo Build (previously EAS Hosting / EAS Update / EAS Build).
- Pinned: documentation fetched 2026-12-23, Expo SDK 58.

## Related

- [Server runtime](./server-runtime.md)
- [Server (expo-server)](./server.md)
- [Server middleware](./middleware.md)
- [Data loaders](./data-loaders.md)
- [Server rendering](./server-rendering.md)
