# Fetch in Scripts (React)

Let scripts in your Rive files send HTTPS requests from the React runtime. Available in `@rive-app/react-webgl2` `4.44.0+` once you opt in via API; off by default.

## Signature / Usage

Call `RuntimeLoader.setScriptFetch()` with a `ScriptFetchOptions` object listing the fetch sources your files need. The setting applies to every Rive file on the page, so call it once, outside your components. This means your web application defines what sources your Rive file is allowed to fetch from, so fetch calls to hosts outside `allowedHosts` are blocked.

```jsx
import { useRive, RuntimeLoader } from '@rive-app/react-webgl2';

// ScriptFetchOptions
RuntimeLoader.setScriptFetch({
  allowedHosts: ['api.example.com'],
});

export default function Scoreboard() {
  const { RiveComponent } = useRive({
    src: 'scoreboard.riv',
    stateMachine: 'State Machine 1',
    autoplay: true,
    autoBind: true,
  });

  return <RiveComponent />;
}
```

For an example of a script that calls `fetch()` and uses the response, see the [`loadImage` example](https://rive.app/docs/scripting/api-reference/interfaces/context#loadimage) in the scripting API reference.

Call `RuntimeLoader.setScriptFetch(false)` to turn it off again. Passing `true` turns it on with the default options, which let scripts reach every public host except your page's own. Prefer passing `allowedHosts`, as above.

## Options / Props

### `ScriptFetchOptions`

The options object you pass to `setScriptFetch()`. Every option is optional.

| Option | Description | Default |
| --- | --- | --- |
| `allowedHosts` | Hosts scripts can fetch from: an exact host (`"api.example.com"`), any subdomain (`"*.example.com"`, which doesn't match `example.com`), or any host (`"*"`). Use host names only, with no scheme, port, or path. An empty array allows none. | Every host except your page's own |
| `proxyUrl` | Address of a proxy page that requests go through instead of your page. See [Routing requests through a proxy iframe](#routing-requests-through-a-proxy-iframe). | None |
| `maxResponseBytes` | Largest response body, in bytes, that a script can read whole. `0` keeps the default. | 16 MiB |

Each call to `setScriptFetch()` replaces the previous options, and any option you leave out goes back to its default. To change one option, spread the current ones from `getScriptFetch()`:

```javascript
RuntimeLoader.setScriptFetch({
  ...RuntimeLoader.getScriptFetch(),
  maxResponseBytes: 32 * 1024 * 1024,
});
```

### How fetch in scripts is secured

On top of the core request rules every Rive runtime applies, the web runtime checks each request for the following:

- The host must match `allowedHosts`.
- Your page's own host is refused unless `allowedHosts` names it exactly. `"*"` doesn't include it.
- Requests don't send the browser's cookies, saved credentials, or referrer, and don't use the HTTP cache. A redirect fails the request. If you route fetch calls through a proxy, your proxy has control over these rules itself.

These checks limit where requests go, but they don't limit what a script sends.

The browser's CORS rules also apply. For a script to read a response, the server must allow your page's origin, or the proxy's origin if you use one.

Scripts can't reach `localhost`, IP addresses, or `http:` URLs, even during development, so test against an `https:` host.

### Enabling fetch in scripts safely

- **Turn it on only for files you trust.** Any script in any file on the page can send what it reads, such as View Model data your app binds, to the hosts it can reach.
- **List the exact hosts your files need.** Avoid `"*"`. Use `"*.example.com"` only when you control every subdomain.
- **Name your own host only when a file needs it.** Without a proxy, requests to your own host come from your page's origin, so your own APIs treat them as coming from your site, though without cookies.
- **Keep secrets out of files.** Anyone can read a key stored in a file or a script. Have scripts call your own backend, and let the backend add the key.
- **Set `maxResponseBytes` to what your files need.** Several whole responses can be held in the runtime's memory at once, and running out of memory can stop the runtime.
- **Allow the hosts in your page's CSP.** Without a proxy, requests leave from your page, so your [Content Security Policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP) needs `connect-src` for each host.

### Routing requests through a proxy iframe

With `proxyUrl`, the runtime loads a proxy page in a hidden, sandboxed iframe and sends each request to it instead. Host it on a separate domain, not a subdomain of your site. A proxy on your page's own origin isn't isolated from your page, and the runtime logs a warning. Allow the proxy's origin in your page's CSP `frame-src`. For setup steps, required response headers and troubleshooting, see [Fetch in Scripts (Web)](../runtimes-web/script-fetch.md#routing-requests-through-a-proxy-iframe).

## Notes

- Fetch in scripts is experimental. The API may change in a minor release without a major version bump.
- The core request rules (`https:` only, no `localhost` or IP address hosts, per-file concurrency, size and time limits) are on [security.md](../scripting-api-reference/security.md).
- Source: https://rive.app/docs/runtimes/react/script-fetch.md (fetched 2026-12-23)

## Related

- [useRive](./use-rive.md)
- [Fetch in Scripts (Web)](../runtimes-web/script-fetch.md)
- [Scripting Security](../scripting-api-reference/security.md)
