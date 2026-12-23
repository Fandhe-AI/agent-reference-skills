---
source: https://firebase.google.com/docs/remote-config/get-started
---

# Get started with Remote Config

Entry points for adding Remote Config to a web app or a Node.js server.

## Signature / Usage

Web client. Snippet taken from https://firebase.google.com/docs/remote-config/web/get-started

```javascript
import { fetchAndActivate } from "firebase/remote-config";

fetchAndActivate(remoteConfig)
  .then(() => {
    // ...
  })
  .catch((err) => {
    // ...
  });
```

Node.js server (Preview). Snippet taken from https://firebase.google.com/docs/remote-config/server

```javascript
import { initializeApp } from "firebase-admin/app";
import { getRemoteConfig } from "firebase-admin/remote-config";

// Initialize Firebase
const firebaseApp = initializeApp();
```

## Options / Props

| Target | Start here | Sample |
| --- | --- | --- |
| Web | [web-get-started.md](./web-get-started.md) | [quickstart-js](https://github.com/firebase/quickstart-js/tree/master/remote-config) |
| Node.js server | [server.md](./server.md) | [functions-samples](https://github.com/firebase/functions-samples/tree/main/Node/call-vertex-remote-config-server) |
| Template automation (Admin SDK, REST, CLI) | [automate-rc.md](./automate-rc.md) | [quickstart-nodejs](https://github.com/firebase/quickstart-nodejs/blob/master/config) |

## Notes

- The web and server packages share the function name `getRemoteConfig()` but are different APIs: `firebase/remote-config` runs only in browsers, `firebase-admin/remote-config` only in trusted server environments.
- Omitted: the Apple, Android, Flutter, Unity, and C++ guides linked from the official page.
- Source: https://firebase.google.com/docs/remote-config/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Overview](./overview.md)
- [Templates and versioning](./templates.md)
- [Loading strategies](./loading.md)
- [Use cases](./use-cases.md)
