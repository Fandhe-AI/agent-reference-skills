---
source: https://firebase.google.com/docs/functions/http-events
---

# HTTP triggers

`onRequest` runs a function for HTTP requests (`GET`, `POST`, `PUT`, `DELETE`, `OPTIONS`), with optional region, timeout, and CORS settings.

## Signature / Usage

### Configure CORS (Cross-Origin Resource Sharing)

Use the `cors` option to control which origins can
access your function. By default, HTTP functions don't have CORS configured,
meaning that any cross-origin request to your function results in this error:

```
request has been blocked by CORS policy: No 'Access-Control-Allow-Origin' header is present on the requested resource.
```

You can also explicitly disable CORS by setting the `cors` option to `false`
for your function.

To allow some cross-origin requests, but not all, you can pass a list of specific domains or regular expressions that should be allowed. For example, if you own the domains `firebase.com` and `flutter.com`, and `firebase.com` can have many subdomains:

Adapted (not in the official docs): the regular expression is anchored to the `https` scheme and a domain boundary.
```javascript
const { onRequest } = require("firebase-functions/v2/https");

exports.sayHello = onRequest(
  { cors: [/^https:\/\/([a-z0-9-]+\.)*firebase\.com$/, "https://flutter.com"] },
  (req, res) => {
    res.status(200).send("Hello world!");
  }
);
```

If your function should be openly available, for example if it's serving a
public API or website, set the `cors` policy to `true`.

### Trigger a function with an HTTP request

The examples are based on a "time server" sample that formats the current server time as specified in a URL query parameter. The function name is the export name, `date`.

Adapted (not in the official docs): the sample is assembled into one function; `format` is read without assuming a parsed body, its type and length are checked, and `moment` is imported.
```javascript
const {onRequest} = require("firebase-functions/https");
const logger = require("firebase-functions/logger");
const moment = require("moment");

exports.date = onRequest(
  {timeoutSeconds: 1200, region: ["us-west1", "us-east1"]},
  (req, res) => {
    const format = req.query.format ?? req.body?.format ?? "LLL";
    if (typeof format !== "string" || format.length > 64) {
      res.status(400).send("format must be a string of at most 64 characters.");
      return;
    }
    const formattedDate = moment().format(format);
    logger.log("Sending formatted date:", formattedDate);
    res.status(200).type("text/plain").send(formattedDate);
  },
);
```

Always end an HTTP function with `send()`, `redirect()`, or `end()`. Otherwise, your function might continue to run and be forcibly terminated by the system.

See also [Sync, async, and promises](./terminate-functions.md).

### Using existing Express apps

Using the app as the argument for the request handler, you can pass a full app to an HTTP function:

```javascript
const { onRequest } = require('firebase-functions/v2/https');

const express = require('express');
const app = express();

// Add middleware to authenticate requests
app.use(myMiddleware);

// build multiple CRUD interfaces:
app.get('/:id', (req, res) => res.send(Widgets.getById(req.params.id)));
app.post('/', (req, res) => res.send(Widgets.create()));
app.put('/:id', (req, res) => res.send(Widgets.update(req.params.id, req.body)));
app.delete('/:id', (req, res) => res.send(Widgets.delete(req.params.id)));
app.get('/', (req, res) => res.send(Widgets.list()));

// Expose Express API as a single Cloud Function:
exports.widgets = onRequest(app);
```

### Invoke an HTTP function

After you deploy an HTTP function, you can invoke it through its own unique URL. Use the exact URL output from the CLI after deployment. For example, the URL to invoke `date()` looks like this:

Corrected (differs from the official docs): the region in the URL is one of the regions that `date()` is deployed to (`us-west1` or `us-east1`).
```
https://us-west1-<project-id>.cloudfunctions.net/date
```

With Express app routing, the function name is added as a prefix to the URL paths in the app you define.

### Integrating with Firebase Hosting

You can connect an HTTP function to Firebase Hosting. Requests on your
Firebase Hosting site can be proxied to specific HTTP functions. This also
allows you to use your own custom domain with an HTTP function. Learn more about
[connecting Cloud Functions to Firebase Hosting](../hosting/functions.md).

## Options / Props

| Option | Description |
|---|---|
| `region` | HTTP functions may specify an array of regions as well as a single region. When multiple regions are specified, a separate function instance will be deployed for each region. |
| `timeoutSeconds` | HTTP functions may specify a timeout of up to one hour. |
| `cors` | You can set this to `true` to allow all origins or a `string`, `regex`, or `array` to specify allowed origins. Defaults to false/no CORS policies if not explicitly set. |

## Notes

- CORS only restricts which browser origins can read a response. It is not authentication: anyone can call a public HTTP function directly. Verify the caller (for example, a Firebase Auth ID token), use App Check where it applies, or limit who may invoke the function with the `invoker` option.
- Adapted: the official CORS regular expression `/firebase\.com$/` also matches origins such as `https://evilfirebase.com`.
- Adapted: the official sample reads `format` from the query and then overwrites it with `req.body.format`, and passes it to `moment().format()` unchecked.
- Corrected: the official sample deploys `date()` to `us-west1` and `us-east1` but shows its URL with `us-central1`.
- In the `widgets` Express example, `myMiddleware` and `Widgets` are placeholders. `express` must be listed in the `dependencies` of your `package.json`, and the middleware must authenticate and authorize every route that changes data.
- Requests that arrive through Firebase Hosting time out after 60 seconds, whatever the function timeout is. See [Serving dynamic content with Cloud Functions](../hosting/functions.md).
- Source: https://firebase.google.com/docs/functions/http-events (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Call functions from your app](./callable.md)
- [Sync, async, and promises](./terminate-functions.md)
- [Optimize networking](./networking.md)
- [Hosting: serve dynamic content with Cloud Functions](../hosting/functions.md)
