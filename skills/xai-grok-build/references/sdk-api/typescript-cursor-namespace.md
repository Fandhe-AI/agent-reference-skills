---
source: https://docs.grok.com/build/agents-window/sdk/typescript
---

# TypeScript SDK: The Cursor Namespace

Account-level reads, catalog reads, interactive login and process-wide SDK configuration: `Cursor.auth`, `Cursor.configure()`, `Cursor.me()`, `Cursor.models.list()`, `Cursor.repositories.list()`.

## Signature / Usage

```typescript
import { Cursor } from "@cursor/sdk";

await Cursor.auth.login();

const status = await Cursor.auth.status();
// { status: "logged-in", backendUrl, email?, apiKeyExpiresAtMs? }
// | { status: "logged-out" }

await Cursor.auth.logout();
```

### Cursor.configure()

```typescript
function Cursor.configure(options: CursorConfigureOptions): void;

interface CursorConfigureOptions {
  local?: {
    store?: LocalAgentStore | null;
    useHttp1ForAgent?: boolean | null;
    workspaceScanCacheTtlMs?: number | null;
  };
}
```

```typescript
import { Cursor, JsonlLocalAgentStore } from "@cursor/sdk";

Cursor.configure({
  local: {
    store: new JsonlLocalAgentStore("/var/lib/cursor-agents"),
    useHttp1ForAgent: true,
  },
});
```

### Cursor.me()

```typescript
function Cursor.me(options?: CursorRequestOptions): Promise<SDKUser>;

interface CursorRequestOptions {
  apiKey?: string;
}

interface SDKUser {
  apiKeyName: string;
  userId?: number;
  userEmail?: string;
  userFirstName?: string;
  userLastName?: string;
  createdAt: string;
}
```

### Cursor.models.list()

```typescript
function Cursor.models.list(options?: CursorRequestOptions): Promise<SDKModel[]>;

type SDKModel = ModelListItem;

interface ModelListItem {
  id: string;
  displayName: string;
  description?: string;
  aliases?: string[];
  parameters?: ModelParameterDefinition[];
  variants?: ModelVariant[];
}

interface ModelParameterDefinition {
  id: string;
  displayName?: string;
  values: Array<{ value: string; displayName?: string }>;
}

interface ModelVariant {
  params: ModelParameterValue[];
  displayName: string;
  description?: string;
  isDefault?: boolean;
}
```

```typescript
const models = await Cursor.models.list();
const composer = models.find((model) => model.id === "composer-2.5");

console.log(composer?.parameters);
// [
//   {
//     id: "fast",
//     displayName: "Fast",
//     values: [
//       { value: "false" },
//       { value: "true", displayName: "Fast" },
//     ],
//   },
// ]
```

### Cursor.repositories.list()

```typescript
function Cursor.repositories.list(options?: CursorRequestOptions): Promise<SDKRepository[]>;

interface SDKRepository {
  url: string;
}
```

## Options / Props

### Cursor.auth.login() options

| Option | Description |
| :--- | :--- |
| `backendUrl` | API base URL. Defaults to `CURSOR_BACKEND_URL`, then production. |
| `websiteUrl` | Browser login base URL. Defaults to `CURSOR_WEBSITE_URL`, then production. |
| `openBrowser` | `true` (default) opens the system browser when that is likely to work; `false` never opens one; a function is a custom opener. Skipped in SSH sessions or when `NO_OPEN_BROWSER` is set. |
| `onLoginUrl` | Called with the login URL before waiting, so the host can display it. When omitted and no browser opened, the URL is written to stderr. |
| `signal` | `AbortSignal` that cancels the wait; `login` then throws an `AuthenticationError`. |
| `store` | Where to persist the credentials. Defaults to `~/.cursor/sdk/auth.json`; pass `null` to only receive the key in the result. |
| `apiKeyName` | Display name of the minted key in the dashboard's API-keys list. |
| `apiKeyTtlMs` | Lifetime of the minted key in milliseconds. Defaults to 90 days. |

### Cursor.configure() local options

| Option | Description |
| :--- | :--- |
| `local.store` | Default local agent store when a call omits `local.store`. The SDK uses on-disk SQLite through `node:sqlite`; when that module is unavailable, `Agent.create()` throws a `ConfigurationError` unless you configure `JsonlLocalAgentStore` or another store here. |
| `local.useHttp1ForAgent` | Force local agent backend streams to use HTTP/1.1 with SSE instead of HTTP/2. Useful behind proxies or on fetch stacks that don't support HTTP/2.<br><br>Bun defaults to HTTP/1.1 due to upstream HTTP/2 compatibility issues. |
| `local.workspaceScanCacheTtlMs` | How long the SDK reuses a workspace scan (rules, skills, `AGENTS.md`, ignore files), in milliseconds. Defaults to 20 seconds. Raise it in a long-lived host serving a checkout that only changes on deploy; the trade is freshness, since a rule added after the process started can go unseen for this long. The `CURSOR_RIPWALK_CACHE_TTL_MS` environment variable sets the same value. |

## Notes

- The read methods take an optional `{ apiKey }` and otherwise fall back to `CURSOR_API_KEY`, then to a stored browser login. Credential resolution order everywhere in the SDK: explicit `apiKey`, then `CURSOR_API_KEY`, then the stored login.
- `Cursor.auth.login()` opens the Grok Build website's login page in a browser, waits for completion, and mints a user API key (90 days by default) stored in `~/.cursor/sdk/auth.json`. It returns `{ apiKey, email?, apiKeyExpiresAtMs }`. Use `FileCredentialStore` or `InMemoryCredentialStore` to provide a custom `store` to `login()`, `status()`, or `logout()`. The stored login does not read credentials from a local Grok Build app installation.
- `Cursor.configure()` sets defaults for local agents that apply to later `Agent.*` calls. Fields on an individual call override these values; pass `null` to clear a previous default.
- Best practices for `Cursor.models.list()`: discover rather than hard-code (cache the result; ids and parameter shapes can change); pass parameters explicitly when the model expects them (otherwise the run uses each parameter's first allowed value; for Router always pass `optimize_for`); resolve by capability rather than id. Preset `variants` already contain valid `params`. The catalog is account- and team-specific.
- `Cursor.repositories.list()` returns the GitHub repositories connected for the calling user's team. Cloud only.
- Source: https://docs.grok.com/build/agents-window/sdk/typescript (retrieved 2026-12-07)

## Related

- Grok Build Router (https://docs.grok.com/build/agents-window/sdk/typescript; added to this skill in a later split PR)
- [Creating agents](./typescript-create-agent.md)
- [Resuming and managing agents](./typescript-agent-management.md)
