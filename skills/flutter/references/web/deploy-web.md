---
source: https://docs.flutter.dev/deployment/web
---

# Build and release a web app

Prepare and release a web app. During development `flutter run -d chrome` builds a debug version; this page covers release builds, content hashing and HTTP caching, production Wasm deployment, Firebase Hosting, and the mobile-browser viewport.

## Signature / Usage

```console
flutter build web
```

To build with WebAssembly (Wasm), pass the `--wasm` flag:

```console
flutter build web --wasm
```

Output (including assets) goes to the `/build/web` directory. To validate the release build, launch a web server (for example `python -m http.server 8000`, or the `dhttpd` package), serve `/build/web`, and open `localhost:8000`.

### Additional build flags

Pass `--release` (default), `--profile`, or `--debug` to `flutter build web`. To override the default compiler optimization level, pass `--optimization-level=LEVEL` (`-O0` through `-O4` for `dart2wasm`; `-O1` through `-O4` for `dart2js`).

### Source maps

```console
flutter build web --source-maps
```

Creates separate `.js.map` or `.wasm.map` files (or both) in `build/web` without adding binary overhead to the compiled output.

### Web content hashing

Requires Flutter 3.50 or later. Pass `--web-content-hash` to enable automatic content-based cache busting across deployments:

```console
flutter build web --wasm --web-content-hash
```

When you pass `--web-content-hash`, Flutter inserts an eight-character truncated SHA-256 content hash (`HASH`) before the file extension of compiled entrypoints and every file under `build/web/assets/**` (for example `main.dart.js` becomes `main.dart.HASH.js`, `logo.png` becomes `logo.HASH.png`, and the extensionless `NOTICES` file becomes `NOTICES.HASH`). The flag works with release, profile, and debug builds, and with both JavaScript-only and `--wasm` builds. Flutter records the hashed entrypoint and asset manifest filenames in the `_flutter.buildConfig` object, written to `flutter_bootstrap.js` (and also to `index.html` when `index.html` inlines `{{flutter_bootstrap_js}}` or `{{flutter_build_config}}`). The hashed asset manifests map each asset key to its hashed filename, so `rootBundle`, `Image.asset`, and fonts resolve hashed assets automatically.

Code that references hashed files by a fixed URL (such as `assets/...` paths in `index.html`, CSS, or a JavaScript `fetch()` call) receives a `404 Not Found`; load assets through `rootBundle` or the asset APIs instead. `flutter build web --web-content-hash` fails with an error when `web/index.html` or a custom `web/flutter_bootstrap.js` references `main.dart.js` or calls the deprecated `loadEntrypoint()` method, when `web/index.html` neither loads nor inlines `flutter_bootstrap.js`, or when a custom `web/flutter_bootstrap.js` omits the `{{flutter_build_config}}` token. To migrate an older project, run `flutter create . --platforms web` or follow the Customize app initialization page.

### precache_manifest.json

When `--web-content-hash` is enabled, `flutter build web` writes `build/web/precache_manifest.json` (a bill of materials) that custom PWA service workers or Workbox pipelines can consume:

```json
{
  "version": 1,
  "entries": [
    {
      "url": "flutter_bootstrap.js",
      "hash": "a1b2c3d4",
      "size": 10432,
      "urlHashed": false
    },
    {
      "url": "main.dart.f215ce97.wasm",
      "hash": "f215ce97",
      "size": 1842104,
      "urlHashed": true
    }
  ]
}
```

Pass `revision: entry.urlHashed ? null : entry.hash` to Workbox so URL-hashed files aren't double-cached with query parameters.

Each `url` value is a path relative to `build/web`, without a leading `/` or `--base-href` prefix, and the manifest sorts entries by `url`. The manifest omits dotfiles, `flutter_service_worker.js`, source maps (`*.map`), `*.symbols` files, and `*.info.json` files. When you build with `--no-web-resources-cdn`, the manifest includes `canvaskit/**` files with `"urlHashed": false`; otherwise it omits them.

### Deploy WebAssembly in production

`flutter build web --wasm` produces a dual-target bundle in `build/web`: `main.dart.wasm` and its JS runtime module `main.dart.mjs` (`dart2wasm`), plus `main.dart.js` (`dart2js`) as the fallback. At startup `flutter_bootstrap.js` probes the browser's WebAssembly capabilities and falls back to `main.dart.js` when the browser lacks the required Wasm features or isn't enabled in `wasmAllowList`.

Inline the bootstrap script in `web/index.html` by replacing the external `<script src="flutter_bootstrap.js" async></script>` tag with an inline `<script>` containing `{{flutter_bootstrap_js}}`. Trim initial bundle weight with `--enable-wasm-deferred-loading`, and self-host engine binaries with `--no-web-resources-cdn`.

To serve assets from a CDN, configure `assetBase` and `entrypointBaseUrl` in `_flutter.loader.load({ config: ... })` (and `canvasKitBaseUrl` when self-hosting engine binaries), or reference the `$FLUTTER_STATIC_ASSETS_URL` placeholder in `web/index.html` and pass the CDN prefix with the trailing `/`:

Adapted (not in the official docs): the command is assembled from the page's prose (flag, example URL and trailing `/`).

```console
flutter build web --static-assets-url=https://cdn.example.com/
```

### Deploying to Firebase Hosting

Adapted (not in the official docs): the four commands are combined from separate blocks of the page.

```console
npm install -g firebase-tools
firebase init hosting
flutter build web
firebase deploy
```

During `firebase init hosting`: select an existing Firebase project or create a new one; when asked for the public directory, enter `build/web`; choose whether to configure the site as a single-page application (rewriting all URLs to `/index.html`); choose whether to set up automatic builds and deploys with GitHub; if `build/web/index.html` already exists, answer `no` when asked whether to overwrite it. To run `flutter build web` automatically on every deploy, add `"predeploy": ["flutter build web"]` to the `"hosting"` section of `firebase.json` (see the Web FAQ for recommended `Cache-Control` headers and SPA rewrite rules). `firebase deploy` no longer builds the app for you, and the `webframeworks` experiment is no longer part of the flow.

### Mobile browser viewport

To render edge-to-edge on mobile browsers and populate `SafeArea` and `MediaQuery.paddingOf` from the browser's CSS `env(safe-area-inset-*)` insets, add `viewport-fit=cover` to `web/index.html` (included as a commented-out option in newly created templates):

```html
<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">
```

## Options / Props

Build modes:

| Build mode | WebAssembly (`--wasm`) | JavaScript (default) | Purpose |
| --- | --- | --- | --- |
| `--release` (default) | `-O2` (minified, stripped symbols) | `-O4` (minified) | Production deployment |
| `--profile` | `-O2 --no-strip-wasm` (readable function and type names) | `-O4` (unminified symbols) | Performance and memory profiling |
| `--debug` | `-O0` (assertions enabled) | `-O1` (assertions enabled) | Development testing |

Minification:

| Type of web app build | Code minified? | Tree shaking performed? |
| --- | --- | --- |
| debug | No | No |
| profile | No | Yes |
| release | Yes | Yes |

Artifacts with `--web-content-hash` (an 8-character truncated SHA-256 content hash `HASH` is inserted before the file extension of compiled entrypoints and all files under `build/web/assets/**`, and the hashed filenames are recorded in `_flutter.buildConfig`):

| Artifact group | Files in `build/web` | Recommended `Cache-Control` |
| --- | --- | --- |
| Hashed immutable files | `main.dart.HASH.js`, `main.dart.HASH.wasm`, `main.dart.HASH.mjs`, their `.js.map` and `.mjs.map` source maps (if you host them), and all files under `assets/**` (including `AssetManifest.HASH.bin`, `AssetManifest.bin.HASH.json`, `FontManifest.HASH.json`, `NOTICES.HASH`, fonts, images, `shaders/**`, and `packages/**`) | `public, max-age=31536000, immutable` |
| Unhashed bootstrap and root files | `index.html`, `flutter_bootstrap.js`, `flutter.js`, `flutter.js.map`, `manifest.json`, `version.json`, `favicon.png`, `icons/**`, other files copied from `web/` (such as `404.html`), `flutter_service_worker.js`, `precache_manifest.json`, `canvaskit/**`, and `main.dart.wasm.map` (with `--source-maps`) | `no-cache` (or `max-age=0, must-revalidate`) |

Server configuration for production Wasm:

| Need | Configuration |
| --- | --- |
| Multi-threaded rendering | `Cross-Origin-Opener-Policy: same-origin` and `Cross-Origin-Embedder-Policy: credentialless` (Chromium and Firefox) or `require-corp` (all browsers, including Safari; Safari doesn't support `credentialless`) on the document response (enables `SharedArrayBuffer`) |
| Fallback | Without cross-origin isolation, the Wasm build falls back to single-threaded rendering on supported browsers; if your host can't set these headers, see the embedding guide (`/platform-integration/web/embedding-flutter-web#coexist-with-third-party-scripts`) |
| Wasm MIME type | `Content-Type: application/wasm` for all `.wasm` files (`main.dart.wasm` and self-hosted engine binaries) |
| Static pre-compression | Brotli (`br`) and Gzip (`gzip`) for `.wasm`, `.mjs`, `.js`, fonts, and `assets/**` manifests |

## Notes

- Exclude source maps from public hosting: standard deployment tools upload all files in `build/web/`. If source maps are public, browser DevTools download them automatically, exposing un-minified symbol names, class hierarchies, and local file paths. Upload `.map` files to your private error-monitoring service (such as Sentry or Datadog) during CI/CD and exclude `*.map` from public hosting (for example `"ignore": ["**/*.map"]` in `firebase.json`, or strip them before deployment).
- `--web-content-hash` does not yet support deferred imports (`deferred as`) in either JavaScript (`dart2js`) or WebAssembly (`dart2wasm` / `--enable-wasm-deferred-loading`) builds. The page also states `--enable-wasm-deferred-loading` is incompatible with `--web-content-hash`.
- Overlay deployments: when release `N` is deployed, open tabs still running `N-1` may lazily fetch assets carrying `N-1` hashes. Retain at least the previous release's hashed `main.dart.*` and `assets/**` files alongside release `N` (or prune old hashes after a 24-72 hour grace window), update `index.html` and `flutter_bootstrap.js` atomically last, and exclude `/assets/**`, `/canvaskit/**`, `/icons/**`, and `/main.dart.*` from SPA `/index.html` catch-all rewrites so missing assets return a genuine `404` instead of `200 text/html`.
- By default the app loads CanvasKit and Skwasm (`canvaskit.wasm`, `skwasm.wasm`, and related files) from the `www.gstatic.com` CDN under a URL versioned by the Flutter engine revision. Flutter still copies an unhashed `canvaskit/` directory into `build/web`, used only with `--no-web-resources-cdn`; because those files keep the same names across Flutter upgrades, don't serve your own copy of `canvaskit/**` with `immutable` caching, and give them revalidating cache headers. With `--enable-wasm-deferred-loading` and custom asset routing, provide a `wasmDeferredModulesLoader` callback to fetch deferred `.wasm` modules from the CDN.
- Render an HTML loading shell in `web/index.html` (or update the DOM from the `onEntrypointLoaded` callback in `flutter_bootstrap.js`) so users get feedback while the engine initializes. Release builds tree-shake font icons automatically (`--no-tree-shake-icons` only when debugging dynamic icon code points).
- Adapted from the official docs: the `--static-assets-url` command line is assembled from the page's prose (flag, example URL and trailing-`/` requirement are verbatim), and the Firebase commands are combined from separate blocks.
- For a complete `firebase.json` caching example see the Web FAQ page ("How do I configure my cache headers?").
- An existing app whose `web/index.html` already has `viewport-fit=cover` is honored in Flutter 3.50 and later (the app renders behind cutouts unless wrapped in `SafeArea`); see the viewport-fit-cover breaking change page. In 3.50 and later, route strings passed to `SystemNavigator.routeInformationUpdated` preserve percent-encoded sequences (such as `%2F`, `%26`, `%23`, `%20`) in the browser URL bar and history instead of decoding them with `Uri.decodeComponent`.
- Other hosting options named in the source: GitHub Pages and Google Cloud Hosting.
- `npm install -g firebase-tools` modifies the global npm environment; run it in a disposable or trusted environment.
- This covers deploying Flutter web builds (static output in `build/web`); it is distinct from Vercel (vercel skill) and Next.js (nextjs-app skill) deployment.
- Source: https://docs.flutter.dev/deployment/web (flutter/website `b3fb139`, fetched 2026-12-23).
- Corrected in the 2026-12 docs (previously `webframeworks` experiment + `Flutter Web` framework prompt + implicit `flutter build web --release` on deploy): the Firebase Hosting section now uses plain `firebase init hosting` with public directory `build/web`, a separate `flutter build web`, and `firebase deploy`.

## Related

- [Wasm](./wasm.md)
- [Customize app initialization](./initialization.md)
- [Web images](./web-images.md)
- [Adding Flutter to any web application](./embedding-flutter-web.md)
- [Web FAQ](./web-faq.md)
- [Web viewport-fit=cover SafeArea support](../release/viewport-fit-cover-safe-area.md)
