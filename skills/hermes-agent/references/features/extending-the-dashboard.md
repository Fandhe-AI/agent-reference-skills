# Extending the Dashboard

Deprecated (slated for removal): themes, UI plugins, and backend plugins for the legacy web dashboard (`hermes dashboard`). For new UI extensions that work in both Hermes Desktop and the gateway Webapp, the official docs point to the Desktop Plugin SDK. All three are drop-in at runtime: no repo clone, no build step.

## Signature / Usage

```yaml
# ~/.hermes/dashboard-themes/neon.yaml
name: neon
label: Neon
description: Pure magenta on black

palette:
  background: "#000000"
  midground: "#ff00ff"
```

```json
// ~/.hermes/plugins/my-plugin/dashboard/manifest.json
{
  "name": "my-plugin",
  "label": "My Plugin",
  "icon": "Sparkles",
  "version": "1.0.0",
  "tab": { "path": "/my-plugin", "position": "after:skills" },
  "entry": "dist/index.js"
}
```

```javascript
// ~/.hermes/plugins/my-plugin/dashboard/dist/index.js (plain IIFE)
(function () {
  const SDK = window.__HERMES_PLUGIN_SDK__;
  const { React } = SDK;
  const { Card, CardContent } = SDK.components;
  function MyPage() {
    return React.createElement(Card, null,
      React.createElement(CardContent, null, "Hello from my custom dashboard tab."));
  }
  window.__HERMES_PLUGINS__.register("my-plugin", MyPage);
})();
```

## Theme keys

| Key | Description |
|-----|-------------|
| `palette.background` / `midground` / `foreground` | 3-layer palette (`{hex, alpha}` or bare hex); all shadcn tokens derive via `color-mix()` |
| `palette.warmGlow` | `rgba(...)` vignette color |
| `palette.noiseOpacity` | 0-1.2 grain multiplier |
| `typography.fontSans` / `fontMono` / `fontDisplay` / `fontUrl` / `baseSize` / `lineHeight` / `letterSpacing` | Font stacks, external stylesheet, sizing |
| `layout.radius` | Any CSS length; maps to `--radius` |
| `layout.density` | `compact` (0.85x) / `comfortable` (1.0x, default) / `spacious` (1.2x) |
| `layoutVariant` | `standard` (default, 1600px) / `cockpit` (260px left rail, `sidebar` slot) / `tiled` (full width) |
| `assets` | `bg`, `hero`, `crest`, `logo`, `sidebar`, `header`, `custom.<name>` as `--theme-asset-<name>` CSS vars (`-raw` variant too); `bg` is auto-wired |
| `componentStyles` | Buckets: `card`, `header`, `footer`, `sidebar`, `tab`, `progress`, `badge`, `backdrop`, `page`; camelCase to `--component-<bucket>-<kebab>` |
| `colorOverrides` | Keys: `card`, `cardForeground`, `popover`, `popoverForeground`, `primary`, `primaryForeground`, `secondary`, `secondaryForeground`, `muted`, `mutedForeground`, `accent`, `accentForeground`, `destructive`, `destructiveForeground`, `success`, `warning`, `border`, `input`, `ring` |
| `customCSS` | Raw CSS in a scoped `<style data-hermes-theme-css>`; capped at 32 KiB per theme |

Built-in themes: `default` (Hermes Teal), `default-large`, `midnight`, `ember`, `mono`, `cyberpunk`, `rose`. Selection persists to `config.yaml` under `dashboard.theme`; the font picker override persists under `dashboard.font`.

## Manifest fields

| Field | Required | Description |
|-------|----------|-------------|
| `name` | Yes | Unique plugin identifier |
| `label` | Yes | Nav tab display name |
| `description` | No | Short description |
| `icon` | No | Lucide icon name, default `Puzzle`; mapped: `Activity`, `BarChart3`, `Clock`, `Code`, `Database`, `Eye`, `FileText`, `Globe`, `Heart`, `KeyRound`, `MessageSquare`, `Package`, `Puzzle`, `Settings`, `Shield`, `Sparkles`, `Star`, `Terminal`, `Wrench`, `Zap` |
| `version` | No | Semver, default `0.0.0` |
| `tab.path` | Yes | URL path for the tab |
| `tab.position` | No | `"end"` (default), `"after:<path>"`, `"before:<path>"` |
| `tab.override` | No | Built-in route (`"/"`, `"/sessions"`, `"/config"`, ...) to replace; first plugin wins |
| `tab.hidden` | No | Register component and slots without a nav tab |
| `slots` | No | Documentation aid only; real registration via `registerSlot()` |
| `entry` | Yes | JS bundle relative to `dashboard/`, default `dist/index.js` |
| `css` | No | CSS file injected as `<link>` |
| `api` | No | Python file with a FastAPI `router` (or a `dashboard_backend`, see Notes), mounted at `/api/plugins/<name>/` |

## Slots

```javascript
window.__HERMES_PLUGINS__.registerSlot("my-plugin", "sidebar", MySidebar);
```

| Slot | Location |
|------|----------|
| `backdrop` | Inside `<Backdrop />`, above noise layer |
| `header-left` / `header-right` / `header-banner` | Top bar before brand / before switchers / strip below nav |
| `sidebar` | Cockpit rail; rendered only when `layoutVariant === "cockpit"` |
| `pre-main` / `post-main` | Above / below route outlet |
| `footer-left` / `footer-right` | Footer cells (replace default) |
| `overlay` | Fixed layer above everything |
| `<page>:top` / `<page>:bottom` | For pages `sessions`, `analytics`, `logs`, `cron`, `skills`, `config`, `env`, `docs`, `chat` (`chat` only with embedded chat) |

## SDK (`window.__HERMES_PLUGIN_SDK__`)

| Member | Description |
|--------|-------------|
| `React`, `hooks.*` | `useState`, `useEffect`, `useCallback`, `useMemo`, `useRef`, `useContext`, `createContext` |
| `components.*` | `Card`, `CardHeader`, `CardTitle`, `CardContent`, `Badge`, `Button`, `Input`, `Label`, `Select`, `SelectOption`, `Separator`, `Tabs`, `TabsList`, `TabsTrigger`, `PluginSlot` |
| `api` | Typed client (`getStatus`, `getSessions`, `getConfig`, ...) |
| `fetchJSON` | Authenticated JSON fetch for plugin routes; `fetchJSON` and `authedFetch` only call the dashboard's own origin (an absolute URL to another host is rejected rather than sent the session token; use plain `fetch` for third-party URLs) |
| `utils` | `cn`, `timeAgo`, `isoTimeAgo` |
| `useI18n` | i18n hook |

## Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/dashboard/themes` | GET | List themes + active name |
| `/api/dashboard/theme` | PUT | Set active theme, body `{"name": "midnight"}` |
| `/api/dashboard/plugins` | GET | List discovered plugins |
| `/api/dashboard/plugins/rescan` | GET | Force rescan without restart |
| `/dashboard-plugins/<name>/<path>` | GET | Static assets from `dashboard/` |
| `/api/plugins/<name>/*` | * | Plugin backend routes |

## Notes

- Layout: `~/.hermes/plugins/<name>/dashboard/{manifest.json, dist/index.js, dist/style.css, plugin_api.py}`. Discovery priority: `~/.hermes/plugins/` (`user`), `<repo>/plugins/...` (`bundled`), `./.hermes/plugins/` (`project`, requires `HERMES_ENABLE_PROJECT_PLUGINS`).
- This page covers the web dashboard only. The native desktop app (`hermes desktop`) has a separate `@hermes/plugin-sdk`; only the backend `plugin_api.py` namespace is shared. The CLI skin system is unrelated to dashboard themes.
- Backend routes are mounted once at startup, not on rescan; the module exports `router = APIRouter()` or, for request-scoped session summaries, `dashboard_backend` instead: an object whose `build_router(services)` method returns a FastAPI `APIRouter`, in either isolation mode. Call `services.recent_sessions(10)` inside a request handler so the selected profile supplies the rows (session IDs, titles, sources and message counts, not message text).
- Routes sit behind the dashboard auth gate: an unauthenticated HTTP request gets `401` before the plugin route runs; when sign-in is required, a WebSocket upgrade without a credential is also rejected before the plugin handler runs (HTTP `403` for the refused handshake); requests to a disabled plugin's routes are rejected at request time. Avoid `--host 0.0.0.0` with untrusted plugins: an authenticated session can reach their routes too.
- A user plugin's tab, files and backend are served only while it is turned on with `hermes plugins enable <directory name>` (its `plugin.yaml` name or its dashboard `name` also counts, each only when no other installed plugin has that name); a plugin in `plugins.disabled` is never served. A dashboard `name` that is another installed plugin's name (including bundled platform, provider and backend plugins such as `telegram`, `openai` or `kanban`) is not registered, so give each plugin its own `name` in `dashboard/manifest.json`. If a tab disappeared after an update, change `name` there and enable the plugin by its directory name.
- Backend routes read session history through the storage interface (`persistence_assembly`: `open_persistence_reader(profile_scope().profile_dir)` and `store.sessions.count_sessions()` in a plain `def` route) instead of the former `hermes_state.SessionDB`; see Session Storage in the developer guide.
- A plugin has up to 2 seconds after script load to call `register()`. The `name` passed to `register()` must match `manifest.json` `name`.
- `colorOverrides` are scoped to the active theme and cleared on switch. A re-registered `(plugin, slot)` replaces the earlier one.
- Dashboard plugins are installed by directory layout, not pip entry point.
- Don't block the event loop: with the default `plugins.isolation: in_process`, API handlers run on the gateway's event loop shared with every other dashboard, Desktop and chat request, so a blocking handler (`time.sleep`, a synchronous HTTP client, a long file scan) delays them all (a 3 s sleep delays an unrelated `/api/status` by seconds and can time out Desktop's connection). Use `async def` with async I/O, or `await asyncio.to_thread(...)` (a plain `def` handler also runs in a worker thread). `plugins.isolation: host` runs handlers in a separate plugin host process: a slow handler delays only that profile's hosted plugin requests, and one with no answer after 60 s gets HTTP 504.
- On a gateway serving several profiles, a request for a profile other than the gateway's own sees that profile's `plugins/<name>/dashboard/`, then the root `~/.hermes/plugins/<name>/dashboard/` (the profile's own copy wins a same-name conflict), then the bundled ones, gated by that profile's `plugins.enabled` / `plugins.disabled`. Its plugin API (a root plugin's included) runs in that profile's plugin host, never inside the gateway.
- v1.1.1: `services.services` is the plugin's own `Services` for the request's profile; read it inside a handler (it keeps the profile, and raises `RuntimeError` when the plugin is not active there). A portable `plugin.json` package's `config_schema` `type: secret` entries declare the variables it may read and save. `services.reconcile_platforms()` restarts only the plugin's own platforms after a settings change.
- Source: https://hermesagent.com/docs/user-guide/features/extending-the-dashboard (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)

### Migration (v0.22 -> v0.23)

- Doc wording changed from "no `npm run build`" to "no `pnpm run build`"; the drop-in runtime model is unchanged.

## Related

- [Web Dashboard](./web-dashboard.md)
- [Skins](./skins.md)
- [Plugins](./plugins.md)
