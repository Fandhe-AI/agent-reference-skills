# Encore Integration

Route `/api/auth/*` through an Express 5 app on the Encore Cloud SDK and protect a `/profile` route with the session cookie.

```bash
mkdir encore-auth && cd encore-auth
npm init -y
npm pkg set type=module
npm install better-auth express@5
npm install -D @types/express@5 @types/node
```

```bash
npm install @encore.dev/sdk
encore app init
```

`auth.ts`:

```ts
import { DatabaseSync } from "node:sqlite";
import { betterAuth } from "better-auth";

export const auth = betterAuth({
  baseURL: "http://api.localhost:4000",
  database: new DatabaseSync("auth.sqlite"),
  emailAndPassword: { enabled: true },
});
```

`encore.gateway.json`:

```json
{
  "name": "api"
}
```

`encore.service.json`:

```json
{
  "name": "accounts",
  "lang": "typescript",
  "entry": "server.ts",
  "api": {
    "specs": [{ "name": "accounts", "type": "http", "prefix": "/" }],
    "expose": [
      { "gateway": "api", "path": "/api/auth/{*rest}" },
      { "gateway": "api", "path": "/profile" }
    ]
  }
}
```

`server.ts`:

```ts
import { run } from "@encore.dev/sdk";
import { fromNodeHeaders, toNodeHandler } from "better-auth/node";
import express from "express";
import { auth } from "./auth.ts";

const app = express();

app.all("/api/auth/*splat", toNodeHandler(auth));
app.use(express.json());

app.get("/profile", async (req, res) => {
  const session = await auth.api.getSession({
    headers: fromNodeHeaders(req.headers),
  });

  if (!session?.user) {
    res.sendStatus(401);
    return;
  }

  res.json({ id: session.user.id, email: session.user.email });
});

await run(app);
```

## Notes

- Source: https://www.better-auth.com/docs/integrations/encore (better-auth v1.7.32 docs)
- The two JSON files are `encore.gateway.json` and `encore.service.json`, placed next to `encore.app.json`; the gateway is named `api`, so the default local URL is `http://api.localhost:4000`
- Mount `toNodeHandler(auth)` before `express.json()` so Better Auth can read the request body
- For the SQLite example, set `BETTER_AUTH_SECRET`, create the tables with `npx auth@latest migrate`, then start with `encore run` in the same shell (see references/integrations/encore.md)
- For a frontend on another origin, add it to `trustedOrigins` and allow credentials in the gateway CORS policy
