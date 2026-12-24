---
source: https://firebase.google.com/docs/hosting/functions
---

# Dynamic Page: Hosting Rewrite to a Function

Firebase Hosting serves static files and sends one path to a 2nd gen function. The CDN caches the response.

## Signature / Usage

### 1. Function (`functions/index.js`)

Adapted (not in the official docs): the `bigben` example with the 2nd gen API, with the cache header of the official page [Manage cache behavior](https://firebase.google.com/docs/hosting/manage-cache).

```javascript
const {onRequest} = require("firebase-functions/https");

function londonHours() {
  const hour = Number(new Intl.DateTimeFormat("en-GB", {
    timeZone: "Europe/London", hourCycle: "h23", hour: "numeric",
  }).format(new Date()));
  return hour % 12 || 12;
}

exports.bigben = onRequest({region: "us-central1"}, (req, res) => {
  res.set("Cache-Control", "public, max-age=300, s-maxage=600");
  res.status(200).send(`<!doctype html>
<html>
  <head><title>Time</title></head>
  <body>${"BONG ".repeat(londonHours())}</body>
</html>`);
});
```

### 2. `firebase.json`

Adapted (not in the official docs): a complete file with the rewrite.

```json
{
  "functions": {
    "source": "functions"
  },
  "hosting": {
    "public": "public",
    "ignore": ["firebase.json", "**/.*", "**/node_modules/**"],
    "rewrites": [
      {
        "source": "/bigben",
        "function": {
          "functionId": "bigben",
          "region": "us-central1",
          "pinTag": true
        }
      }
    ]
  }
}
```

### 3. Test, preview, deploy

```bash
firebase emulators:start --only functions,hosting
firebase deploy --only functions,hosting
```

Open `http://localhost:5000/bigben` for the local test.

## Notes

- Use `public` in `Cache-Control` only if the response is the same for all users.
- A static file with the same path has priority over the rewrite.
- The function is public. Hosting does not authenticate visitors.
- Hosting stops a request after 60 seconds.
- Source: https://firebase.google.com/docs/hosting/functions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Serve dynamic content with Cloud Functions](../references/hosting/functions.md)
- [Manage cache](../references/hosting/manage-cache.md)
