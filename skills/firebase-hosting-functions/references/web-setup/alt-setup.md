---
source: https://firebase.google.com/docs/web/alt-setup
---

# Alternative ways to add the SDK

Load the SDK from the CDN, or use it in a Node.js app. For most web apps, use [npm and a bundler](./setup.md).

## Signature / Usage

### CDN

Put the script at the end of `<body>`:

Adapted (not in the official docs): the two official snippets for the imports and for the initialization are one page here, without Analytics.

```html
<body>
  <!-- Insert this script at the bottom of the HTML, but before you use any Firebase services -->
  <script type="module">
    import { initializeApp } from 'https://www.gstatic.com/firebasejs/13.5.1/firebase-app.js'

    // Add Firebase products that you want to use
    import { getAuth } from 'https://www.gstatic.com/firebasejs/13.5.1/firebase-auth.js'
    import { getFirestore } from 'https://www.gstatic.com/firebasejs/13.5.1/firebase-firestore.js'

    // TODO: Replace the following with your app's Firebase configuration
    const firebaseConfig = {
      // ...
    };

    // Initialize Firebase
    const app = initializeApp(firebaseConfig);
  </script>
</body>
```

### Node.js client

For a client of an end user, such as a desktop app. For a server, use the [Admin SDK](../admin-setup/setup.md).

```bash
npm install --save firebase@13.5.1
```

Corrected: the official page loads `firebase/auth` for its side effects and uses `require("firebase")`. That is the API of version 8. `firebase` 13.5.1 has no main entry point, and `firebase/app` has no default export.

```javascript
import { initializeApp } from "firebase/app";
import { getAuth } from "firebase/auth";
import { getFirestore } from "firebase/firestore";

// TODO: Replace the following with your app's Firebase configuration
const firebaseConfig = {
  //...
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);
const auth = getAuth(app);
const db = getFirestore(app);
```

In a CommonJS file:

Adapted (not in the official docs): the same import with `require`.

```javascript
const { initializeApp } = require("firebase/app");
const { getFirestore } = require("firebase/firestore");
```

## Options / Props

| URL | Content |
| --- | --- |
| `https://www.gstatic.com/firebasejs/VERSION/firebase-app.js` | Core, required |
| `https://www.gstatic.com/firebasejs/VERSION/firebase-PRODUCT.js` | Product: `ai`, `analytics`, `app-check`, `auth`, `data-connect`, `database`, `firestore`, `functions`, `installations`, `messaging`, `performance`, `remote-config`, `storage` |
| `https://www.gstatic.com/firebasejs/VERSION/firebase-PRODUCT-compat.js` | Product with the namespaced API, for a normal `<script>` |

## Notes

- Use the same version for every URL. Different versions do not work together.
- Scripts with `type="module"` load after the page is parsed. Normal scripts need `defer`.
- Do not mix `import` and `require` of the SDK in one app. This creates two instances.
- Source: https://firebase.google.com/docs/web/alt-setup (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Setup](./setup.md)
- [Best practices and troubleshooting](./best-practices.md)
