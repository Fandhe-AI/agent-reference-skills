---
source: https://v2.tauri.app/security/csp/
---

# Content Security Policy (CSP)

Tauri restricts the Content Security Policy of your HTML pages to reduce or prevent the impact of common web vulnerabilities such as cross-site scripting (XSS).

## Signature / Usage

Example CSP configuration from the Tauri `api` example (`tauri/examples/api/src-tauri/tauri.conf.json`). The `'unsafe-inline'` in `style-src` has no effect once Tauri adds nonces and hashes to that directive (see Notes):

```json
"csp": {
  "default-src": "'self' customprotocol: asset:",
  "connect-src": "ipc: http://ipc.localhost",
  "font-src": ["https://fonts.gstatic.com"],
  "img-src": "'self' asset: http://asset.localhost blob: data:",
  "style-src": "'unsafe-inline' 'self' https://fonts.googleapis.com"
}
```

## Notes

- The `csp` value lives at `app > security > csp` in `tauri.conf.json` (string or directive map); `app > security > devCsp` overrides it in development, and `dangerousDisableAssetCspModification` disables the injected nonces/hashes (config.schema.json SecurityConfig).
- Local scripts are hashed; styles and external scripts are referenced using a cryptographic nonce, which prevents unallowed content from being loaded. At compile time Tauri appends its nonces and hashes to the relevant CSP attributes of bundled code and assets automatically.
- CSP protection is only enabled if set in the Tauri configuration file. Make it as restrictive as possible, only allowing hosts you trust, preferably your own.
- Avoid loading remote content such as scripts served over a CDN; any untrusted file can introduce new attack vectors.
- When using Rust to develop your frontend, or if your frontend otherwise uses WebAssembly, include `'wasm-unsafe-eval'` as a `script-src`.
- Every application developer needs to tailor the CSP to their own needs. See MDN for `script-src`, `style-src` and CSP Sources.
- Avoid allowing `data:` and `blob:` scheme URLs in `script-src` (such as `script-src data: blob: ...`): this allows attackers to bypass the protection from the injected nonces and hashes. These execute under a CSP such as `script-src data: blob: 'nonce-rAnd0m';`, so do not allow them:

```html
<script src="data:text/javascript,alert(document.cookie)"></script>
<script src="blob:https://app.localhost/abc-123"></script>
```

- Tauri adds nonces and hashes to `style-src` and `script-src`. When a directive lists a nonce or a hash, browsers [ignore `'unsafe-inline'`](https://w3c.github.io/webappsec-csp/#allow-all-inline) in it, so the `'unsafe-inline'` in the example above no longer has any effect, and neither would one in `script-src`. Styles and scripts that the app or its libraries add at run time (new `<style>` or inline `<script>` elements) are then blocked; this often shows up only in the built app ([tauri#3427](https://github.com/tauri-apps/tauri/issues/3427)).
- If `'unsafe-inline'` is needed, set `dangerousDisableAssetCspModification` to only the directives Tauri should leave as written: `["style-src"]`, `["script-src"]`, or both. Tauri still adds its nonces and hashes to any directive left out.
- Source: https://github.com/tauri-apps/tauri-docs/blob/6856fac941d56366b3f6dc72436674b9427b05fb/src/content/docs/security/csp.mdx — tauri-apps/tauri-docs@6856fac (fetched 2026-12-23)

## Related

- [HTTP Headers](./http-headers.md)
- [Asset Protocol](./asset-protocol.md)
- [Application Lifecycle Threats](./lifecycle.md)
