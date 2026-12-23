# BrowserContext, Browser, and BrowserType

## BrowserContext

A `BrowserContext` is an isolated browser session. Each context has its own cookies, storage, and permissions. Pages within a context share these, but contexts are isolated from each other. In `@playwright/test`, a fresh context is created for each test by default via the `context` fixture.

```ts
import { test, expect } from "@playwright/test";

test("example", async ({ context, page }) => {
  // page already belongs to a fresh context
  await page.goto("https://example.com");

  // Open a second page in the same context (shares cookies/storage)
  const page2 = await context.newPage();
  await page2.goto("https://example.com/other");
});
```

### Methods

| Method | Signature |
|--------|-----------|
| `addCookies` | `(cookies: Array<{ name: string; value: string; url?: string; domain?: string; path?: string; expires?: number; httpOnly?: boolean; secure?: boolean; sameSite?: "Strict" \| "Lax" \| "None" }>) => Promise<void>` |
| `addInitScript` | `(script: Function \| string \| { path?: string; content?: string }, arg?: Serializable, options?: { exposeFunctions?: boolean }) => Promise<Disposable>` (`exposeFunctions` v1.62; returns a `Disposable` that removes the init script) |
| `browser` | `() => Browser \| null` |
| `clearCookies` | `(options?: { domain?: string \| RegExp; name?: string \| RegExp; path?: string \| RegExp }) => Promise<void>` |
| `clearPermissions` | `() => Promise<void>` |
| `close` | `(options?: { reason?: string }) => Promise<void>` |
| `cookies` | `(urls?: string \| string[]) => Promise<Array<Cookie>>` |
| `exposeBinding` | `(name: string, callback: Function) => Promise<Disposable>` (the `handle` option was removed in v1.60) |
| `exposeFunction` | `(name: string, callback: Function) => Promise<void>` |
| `grantPermissions` | `(permissions: string[], options?: { origin?: string }) => Promise<void>` |
| `newCDPSession` | `(page: Page \| Frame) => Promise<CDPSession>` |
| `newPage` | `(options?: { background?: boolean }) => Promise<Page>` (`background` v1.66: open the page in the background, without selecting it and bringing it to front; default `false`) |
| `pages` | `() => Array<Page>` |
| `removeAllListeners` | `(type?: string, options?: { behavior?: "wait" \| "ignoreErrors" \| "default" }) => Promise<void>` |
| `route` | `(url: string \| RegExp \| ((url: URL) => boolean), handler: (route: Route, request: Request) => void, options?: { times?: number }) => Promise<void>` |
| `routeFromHAR` | `(har: string, options?: { notFound?: "abort" \| "fallback"; update?: boolean; updateContent?: "embed" \| "attach"; updateMode?: "full" \| "minimal"; url?: string \| RegExp }) => Promise<void>` |
| `routeWebSocket` | `(url: string \| RegExp \| ((url: URL) => boolean), handler: (ws: WebSocketRoute) => void) => Promise<void>` |
| `serviceWorkers` | `() => Array<Worker>` |
| `setDefaultNavigationTimeout` | `(timeout: number) => void` |
| `setDefaultTimeout` | `(timeout: number) => void` |
| `setExtraHTTPHeaders` | `(headers: Record<string, string>) => Promise<void>` |
| `setGeolocation` | `(geolocation: { latitude: number; longitude: number; accuracy?: number } \| null) => Promise<void>` |
| `setOffline` | `(offline: boolean) => Promise<void>` |
| `storageState` | `(options?: { indexedDB?: boolean; opfs?: boolean; credentials?: boolean; path?: string }) => Promise<{ cookies: Array<Cookie>; origins: Array<{ origin: string; localStorage: Array<{ name: string; value: string }> }> }>` (`indexedDB` v1.51; `opfs` v1.63, origin private file system, not supported in ephemeral WebKit contexts; `credentials` v1.61, includes virtual WebAuthn credentials with private keys and signature counters) |
| `setStorageState` | `(storageState: string \| object) => Promise<void>` (v1.59; clears the existing cookies, local storage, IndexedDB entries, origin private file system entries and virtual WebAuthn credentials, then sets the new storage state; when it contains credentials the virtual WebAuthn authenticator is installed, preventing real authenticators from working in this context) |
| `isClosed` | `() => boolean` (v1.59) |
| `unroute` | `(url: string \| RegExp \| ((url: URL) => boolean), handler?: Function) => Promise<void>` |
| `unrouteAll` | `(options?: { behavior?: "wait" \| "ignoreErrors" \| "default" }) => Promise<void>` |
| `waitForEvent` | `(event: string, optionsOrPredicate?: Function \| { predicate?: Function; timeout?: number }) => Promise<Object>` |

```ts
// Cookies
await context.addCookies([
  { name: "session", value: "abc123", domain: ".example.com", path: "/" },
]);
const cookies = await context.cookies("https://example.com");
await context.clearCookies();
await context.clearCookies({ name: /^session/ });

// Permissions
await context.grantPermissions(["geolocation"], {
  origin: "https://example.com",
});
await context.clearPermissions();

// Geolocation
await context.setGeolocation({ latitude: 48.8566, longitude: 2.3522 });

// Offline mode
await context.setOffline(true);

// Init script (runs in every new page in this context)
await context.addInitScript(() => {
  window.__TEST_MODE__ = true;
});

// Route all API calls in the context
await context.route("**/api/**", async (route) => {
  await route.fulfill({ status: 200, body: "{}" });
});

// Storage state (for reusing authentication)
const storageState = await context.storageState({ path: "auth.json" });

// Create a new page in this context
const page = await context.newPage();

// Wait for a new page event (popup)
const pagePromise = context.waitForEvent("page");
await page.getByRole("link", { name: "Open" }).click();
const newPage = await pagePromise;
```

### Properties

| Property | Type | Description |
|----------|------|-------------|
| `clock` | `Clock` | Clock for time manipulation |
| `request` | `APIRequestContext` | API request context for direct HTTP calls |
| `tracing` | `Tracing` | Tracing control |
| `credentials` | `Credentials` | Virtual WebAuthn authenticator (v1.61) |
| `debugger` | `Debugger` | Programmatic pause/resume (v1.59) |

`Credentials` (v1.61) is a virtual WebAuthn authenticator scoped to the context: it answers `navigator.credentials.create()` / `get()` in pages so tests can use passkeys without hardware. `install()` must be called before the page first touches `navigator.credentials`. Credentials can be persisted via `storageState({ credentials: true })`. See `credentials.md` for the full API.

```ts
await context.credentials.install();
const cred = await context.credentials.create("example.com", { signCount: 5 });
await page.goto("https://example.com/login");
```

`Debugger` (v1.59, `context.debugger`) controls the Playwright debugger. `pausedDetails()` returns `{ location: { file; line?; column? }; title } | null` (`null` if not paused); `requestPause()` configures the debugger to pause before the next action is executed (throws if already paused; unlike `page.pause()`, which pauses immediately at the call site); `resume()` resumes script execution; `next()` resumes and pauses again before the next action; `runTo(location: { file: string; line?: number; column?: number })` resumes and pauses when an action originates from the given source location (`resume`, `next` and `runTo` throw if the debugger is not paused). The `pausedStateChanged` event is emitted when the debugger pauses or resumes.

```ts
await context.debugger.requestPause();
context.debugger.on("pausedStateChanged", () => {
  console.log(context.debugger.pausedDetails());
});
```

```ts
// Use context-level API request
const response = await context.request.get("https://api.example.com/data");

// Tracing
await context.tracing.start({ screenshots: true, snapshots: true });
// ... run test actions ...
await context.tracing.stop({ path: "trace.zip" });
```

### Events

| Event | Callback Argument | Description |
|-------|-------------------|-------------|
| `close` | `BrowserContext` | Context closed |
| `console` | `ConsoleMessage` | Console message from any page |
| `dialog` | `Dialog` | Dialog from any page |
| `dialogClosed` | `Dialog` | Dialog closed in any page (v1.63) |
| `download` | `Download` | Download started in any page (v1.60) |
| `frameAttached` / `frameDetached` / `frameNavigated` | `Frame` | Frame lifecycle in any page (v1.60) |
| `pageClose` / `pageLoad` | `Page` | Page closed / `load` fired in any page (v1.60) |
| `page` | `Page` | New page created in context |
| `request` | `Request` | Request issued from any page |
| `requestfailed` | `Request` | Request failed in any page |
| `requestfinished` | `Request` | Request completed in any page |
| `response` | `Response` | Response received in any page |
| `serviceworker` | `Worker` | Service worker created |
| `weberror` | `WebError` | Uncaught error from any page |

```ts
context.on("page", async (page) => {
  console.log("New page opened:", page.url());
});

context.on("request", (request) => {
  console.log(`>> ${request.method()} ${request.url()}`);
});
```

---

## Browser

The `Browser` is launched by `BrowserType` and can create multiple isolated `BrowserContext` instances. In `@playwright/test`, you typically use the `browser` fixture.

### Methods

| Method | Signature |
|--------|-----------|
| `browserType` | `() => BrowserType` |
| `close` | `(options?: { reason?: string }) => Promise<void>` |
| `contexts` | `() => BrowserContext[]` |
| `isConnected` | `() => boolean` |
| `newBrowserCDPSession` | `() => Promise<CDPSession>` |
| `newContext` | `(options?: BrowserContextOptions) => Promise<BrowserContext>` |
| `newPage` | `(options?: BrowserContextOptions) => Promise<Page>` |
| `removeAllListeners` | `(type?: string, options?: { behavior?: "wait" \| "ignoreErrors" \| "default" }) => Promise<void>` |
| `bind` | `(title: string, options?: { workspaceDir?: string; metadata?: Record<string, any>; host?: string; port?: number }) => Promise<{ endpoint: string }>` (v1.59; binds the browser to a named pipe or web socket, making it available for other clients to connect to; `title` identifies the browser server, `workspaceDir` is its working directory, `metadata` is JS only; when `host` or `port` is specified a web socket server is created instead of a named pipe, `port: 0` lets the OS pick an available port) |
| `unbind` | `() => Promise<void>` (v1.59; unbinds the browser server previously bound with `bind()`) |
| `startTracing` | `(page?: Page, options?: { categories?: string[]; path?: string; screenshots?: boolean }) => Promise<void>` |
| `stopTracing` | `() => Promise<Buffer>` |
| `version` | `() => string` |

### Events

| Event | Callback Argument | Description |
|-------|-------------------|-------------|
| `disconnected` | `Browser` | Browser disconnected |

```ts
import { test } from "@playwright/test";

test("multiple contexts", async ({ browser }) => {
  // Create two isolated contexts
  const context1 = await browser.newContext();
  const context2 = await browser.newContext();

  const page1 = await context1.newPage();
  const page2 = await context2.newPage();

  // These pages do not share cookies or storage
  await page1.goto("https://example.com");
  await page2.goto("https://example.com");

  await context1.close();
  await context2.close();
});

// newContext with options
const context = await browser.newContext({
  viewport: { width: 1280, height: 720 },
  locale: "en-US",
  timezoneId: "America/New_York",
  geolocation: { latitude: 40.7128, longitude: -74.006 },
  permissions: ["geolocation"],
  colorScheme: "dark",
  userAgent: "custom-agent",
  httpCredentials: { username: "user", password: "pass" },
  ignoreHTTPSErrors: true,
  storageState: "auth.json",
  // `dir` is optional: if not specified, videos are stored in `artifactsDir`
  recordVideo: {
    dir: "videos/",
    size: { width: 1280, height: 720 },
    fps: 25, // default 25; Firefox and WebKit capture up to 25 fps
    showActions: {
      duration: 500, // ms, default 500
      position: "top-right", // default
      cursor: "pointer", // or "none"
      style: { title: "font-size: 24px", highlight: "outline: 2px solid red" },
    },
  },
});

// httpCredentials also accepts an array (v1.63) for multiple origins
// httpCredentials: [{ username: "a", password: "x", origin: "https://a.example" }, ...]

// Shortcut: newPage creates a new context + page
const page = await browser.newPage({ locale: "fr-FR" });
```

---

## BrowserType

`BrowserType` provides methods to launch or connect to a browser. Access via `chromium`, `firefox`, or `webkit` from Playwright.

### Methods

| Method | Signature |
|--------|-----------|
| `connect` | `(wsEndpoint: string, options?: { exposeNetwork?: string; headers?: Record<string, string>; launchOptions?: ConnectLaunchOptions; slowMo?: number; timeout?: number }) => Promise<Browser>` (`launchOptions` v1.66) |
| `connectOverCDP` | `(endpointURL: string, options?: { headers?: Record<string, string>; slowMo?: number; timeout?: number; artifactsDir?: string; noDefaults?: boolean }) => Promise<Browser>` |
| `executablePath` | `() => string` |
| `launch` | `(options?: LaunchOptions) => Promise<Browser>` |
| `launchPersistentContext` | `(userDataDir: string, options?: LaunchOptions & BrowserContextOptions) => Promise<BrowserContext>` |
| `launchServer` | `(options?: LaunchOptions & { allowedHosts?: string[]; host?: string; port?: number; wsPath?: string }) => Promise<BrowserServer>` (`allowedHosts` v1.66) |
| `name` | `() => string` |

`ConnectLaunchOptions` is the name of the object type in the API docs; `types.d.ts` (v1.66.1) has no type with this name, so do not import it.

### Key Launch Options

| Option | Type | Description |
|--------|------|-------------|
| `headless` | `boolean` | Run in headless mode (default: `true`) |
| `channel` | `string` | Browser channel (`"chrome"`, `"msedge"`, etc.) |
| `slowMo` | `number` | Slow down operations by ms |
| `args` | `string[]` | Additional browser arguments |
| `proxy` | `{ server: string; bypass?: string; username?: string; password?: string }` | Network proxy settings |
| `downloadsPath` | `string` | Path for downloads |
| `chromiumSandbox` | `boolean` | Enable Chromium sandbox |
| `executablePath` | `string` | Path to a browser executable |
| `timeout` | `number` | Launch timeout in ms (default: 30000) |
| `tracesDir` | `string` | Directory for traces |

`locateOnlyVisible` (v1.66, `boolean`, default `false`) is accepted by `Browser.newContext`, `Browser.newPage` and `BrowserType.launchPersistentContext`: locators in the context find only visible elements (see `../core-concepts/locators.md`).

```ts
import { chromium, firefox, webkit } from "@playwright/test";

// Launch a browser directly (outside of test fixtures)
const browser = await chromium.launch({ headless: false, slowMo: 50 });
const page = await browser.newPage();
await page.goto("https://example.com");
await browser.close();

// Launch with a specific channel
const browser2 = await chromium.launch({ channel: "chrome" });

// Launch persistent context (retains user data between runs)
const context = await chromium.launchPersistentContext("/tmp/user-data", {
  headless: false,
});
const page2 = context.pages()[0] || (await context.newPage());

// Connect to a remote browser
const browser3 = await chromium.connect("ws://localhost:3000");

// Get browser name and path
console.log(chromium.name()); // "chromium"
console.log(chromium.executablePath());
```

### Connecting to a running browser or server (v1.66)

`connect` `launchOptions` passes browser launch options (`args`, `channel`, `headless`, `proxy`, `slowMo`, `timeout` and others) to a server that launches a browser for each connection. The server ignores the options that it does not allow.

`connectOverCDP` also accepts these URLs:

- `remote-debugging://<channel>`: a browser with remote debugging enabled, for example `remote-debugging://msedge`. A bare channel name such as `chrome` is the same as `remote-debugging://chrome`.
- `extension://<channel>/<profile directory>`: the tabs of a browser profile, through the Playwright Extension, for example `extension://chrome/Profile 1`. Playwright opens the connect page of the extension in that profile, and the user selects the tabs to share. Without the profile directory, Playwright uses the `Default` profile.

```js
const browser = await chromium.connectOverCDP('extension://chrome', {
  timeout: 120_000,
});
const context = browser.contexts()[0];
console.log(context.pages().map(page => page.url()));
```

Both forms accept a URL-encoded `userDataDir` parameter; `extension://` also accepts `executablePath` (URL-encode the values, for example with `encodeURIComponent` or `URLSearchParams`). With an extension URL the `headers` option is not sent; it carries the options of the connection:

| Header | Description |
| --- | --- |
| `x-playwright-extension-token` | Token of the extension. With it, the user does not have to approve the connection. Without it, the user must approve before `timeout` expires |
| `x-playwright-extension-client-name` | Client name that the extension shows to the user |
| `x-playwright-extension-tab-group` | Pass `false` to keep the tabs out of a tab group |
| `x-playwright-extension-tab-group-title` | Title of the tab group |
| `x-playwright-extension-tab-group-color` | `green`, `blue`, `purple`, `orange`, `pink`, `cyan`, `yellow` or `red` |
| `x-playwright-extension-background` | Pass `true` to keep the tabs from becoming active |
| `x-playwright-extension-close-tabs-on-disconnect` | Pass `true` to close the tabs of the connection, including the ones the user picked, on disconnect |

### launchServer access control

`launchServer` `host` defaults to `localhost`, accepting connections only from the loopback interface. `allowedHosts` (v1.66) lists the `Host` header values that the server accepts, for example `['playwright:3000']` behind a reverse proxy; each value must match exactly (with the port when the header has one) and `['*']` accepts any value. The list replaces the default one: by default a server on a loopback address accepts only `localhost`, `127.0.0.1` and `[::1]` with any port, to protect it from DNS rebinding, and a server on another address accepts any value.

> **Warning**: The Browser Server has no authentication. A client that can reach the listening port and knows the `wsPath` gets full control of the browser and can act as the OS user that started the server. When you pass an explicit `host`, restrict access to the port with your network configuration (firewall, private network or authenticating proxy). Do not rely on the `wsPath` alone; it is sent in plain text over `ws://`.

## Notes

- Without `page.on('dialog')` or `context.on('dialog')` listeners, dialogs are automatically dismissed, except `beforeunload` dialogs, which are automatically accepted.
- `setOffline` affects HTTP requests. WebSocket behavior while offline depends on the browser and on whether the connection is already established; see `../core-concepts/emulation.md`.

Removed in v1.60 (release notes "Breaking changes"):

- `logger` option of `BrowserType.connect` and `BrowserType.connectOverCDP` — removed.
- `handle` option of `exposeBinding` (BrowserContext and Page) — removed.
- `videosPath` / `videoSize` context options — removed; use `recordVideo` (`{ dir, size }`).
- `Locator.ariaRef()` — removed; use `page.getByRef()` (v1.64).

`recordVideo` object fields (`recordVideo` context option, JS): `dir?` (defaults to `artifactsDir`), `size?`, `fps?` (default `25`), `showActions?` (`duration`, `position`, `fontSize` (deprecated, use `style.title`), `cursor`, `style` with `point` / `highlight` / `title` CSS declarations). In Python / Java / C# the flat options are `recordVideoDir`, `recordVideoSize` and `recordVideoFps` (also accepted by `launchPersistentContext`). Make sure to await `BrowserContext.close()` for videos to be saved.

Added in v1.59–v1.60: `BrowserType.launch` `artifactsDir` (v1.59), `connectOverCDP` `noDefaults` (v1.60) and `artifactsDir` (v1.61), `Browser` `context` event (v1.60), `Tracing.startHar` / `stopHar` (v1.60).

- Source: https://playwright.dev/docs/api/class-cdpsession (microsoft/playwright v1.65.1 `docs/src/api/class-cdpsession.md`)
- Source: https://playwright.dev/docs/release-notes (microsoft/playwright v1.66.1 `docs/src/release-notes-js.md`)
- Source: https://playwright.dev/docs/api/class-browsertype (microsoft/playwright v1.66.1 `docs/src/api/class-browsertype.md`)
- Source: https://playwright.dev/docs/api/class-browsercontext (microsoft/playwright v1.66.1 `docs/src/api/class-browsercontext.md`)

### Changes in v1.65

- `CDPSession.send()` accepts `timeout` (milliseconds to wait for the response, default `0` = no timeout) and, in JavaScript, `signal` (an `AbortSignal` that cancels the operation and makes it throw).
- Cookie matching follows RFC 6265. With a URL, `browserContext.cookies()` and `apiRequestContext.cookies()` no longer return host-only cookies for subdomains or `Path=/api` cookies for `/apiv2`, and a `Path=/foo/` cookie does not match `/foo`. `APIRequestContext` sends a cookie without a name as `Cookie: x` instead of `Cookie: =x`, and stores `Set-Cookie: token` as a cookie without a name.
- The credentials in the `proxy` launch / context option now answer only proxy challenges and are no longer sent to websites. To authenticate on a website, use `httpCredentials`.
- `BrowserType.connectOverCDP` `endpointURL` may also be a browser channel name such as `chrome` or `msedge`, to connect to a browser with remote debugging enabled in its default user data directory. On Linux, Playwright uses `CHROME_USER_DATA_DIR` when set; otherwise it uses `CHROME_CONFIG_HOME`, then `XDG_CONFIG_HOME`, then `~/.config`.

### Changes in v1.66

- Cookies added with a `url` use the RFC 6265 default path, without its final slash: `https://example.com/api/login` produces a cookie with path `/api` instead of `/api/`. Set `path` and `domain` explicitly if you need a specific scope (breaking change).
