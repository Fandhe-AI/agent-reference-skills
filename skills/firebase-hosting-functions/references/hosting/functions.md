---
source: https://firebase.google.com/docs/hosting/functions
---

# Serve dynamic content with Cloud Functions

Pair Cloud Functions for Firebase with Firebase Hosting to generate dynamic content or build REST APIs as microservices.

## Signature / Usage

See the [serverless overview](https://firebase.google.com/docs/hosting/serverless-overview) for use cases and samples.

### Set up Cloud Functions

Use the latest Firebase CLI with [Hosting initialized](./quickstart.md). If Cloud Functions is not set up, run this from the project root and select JavaScript; the code lives in the `functions` directory:

```
firebase init functions
```

### Create and test an HTTPS function

Replace the contents of `/functions/index.js` with a function that replies with a `BONG` for each hour of the day:

Adapted (not in the official docs): the function is written with the 2nd gen `onRequest` API instead of `firebase-functions/v1`, and the HTML syntax is fixed. The hour is read in the `Europe/London` time zone and converted to a 12-hour count.
```javascript
const {onRequest} = require('firebase-functions/https');

function londonHours() {
  const hour = Number(new Intl.DateTimeFormat('en-GB', {
    timeZone: 'Europe/London', hourCycle: 'h23', hour: 'numeric',
  }).format(new Date()));
  return hour % 12 || 12;
}

exports.bigben = onRequest((req, res) => {
  const hours = londonHours();
  res.status(200).send(`<!doctype html>
    <head>
      <title>Time</title>
    </head>
    <body>
      ${'BONG '.repeat(hours)}
    </body>
  </html>`);
});
```

Test with the [Local Emulator Suite](https://firebase.google.com/docs/emulator-suite), then open the URL that the CLI prints, for example `http://localhost:5001/PROJECT_ID/us-central1/bigben`:

```
firebase emulators:start
```

### Direct HTTPS requests to your function

Add a [rewrite rule](./full-config.md) under the `hosting` section of `firebase.json`:

Adapted (not in the official docs): the missing comma after `region` is added.
```text
"hosting": {
  // ...

  // Add the "rewrites" attribute within "hosting"
  "rewrites": [ {
    "source": "/bigben",
    "function": {
      "functionId": "bigben",
      "region": "us-central1",  // optional (see note below)
      "pinTag": true            // optional (see note below)
    }
  } ]
}
```

Run `firebase emulators:start` again and visit the locally hosted site URL with `bigben` appended, usually `http://localhost:5000/bigben`.

**`region`**: if omitted, the CLI attempts to detect the region from the function's source code (defaulting to `us-central1`) or from the deployed function. A function in multiple regions requires `region`.

**`pinTag`** (2nd gen only): keeps the function in sync with the static resources and Hosting config, and allows previewing rewrites on preview channels. The "pinned" function is deployed together with Hosting, even with `firebase deploy --only hosting`, and is rolled back when you roll back the site. After adding `pinTag` to an *existing* rewrite, deploy it to the "live" channel first. It relies on [Cloud Run tags](https://cloud.google.com/run/docs/rollouts-rollbacks-traffic-migration#tags), limited to 1000 tags per service and 2000 per region, so after hundreds of deploys the oldest versions of a site may stop working.

For the best performance, colocate functions with Hosting in `us-west1`, `us-central1`, `us-east1`, `europe-west1`, or `asia-east1`.

> [!NOTE]
> **Note:** Firebase Hosting has a 60-second request timeout. Even if the function has a longer timeout, you receive `504` if it needs more than 60 seconds. For longer compute time, consider an [App Engine flexible environment](https://cloud.google.com/appengine/docs/flexible/).

When Hosting forwards traffic, the function receives the full original path and query string (a request to `/bigben/hello/world?foo=bar` arrives intact), so handle the entire URL. Supported methods are `GET`, `POST`, `HEAD`, `PUT`, `DELETE`, `PATCH`, and `OPTIONS`; others like `REPORT` or `PROPFIND` are not supported.

### Deploy

Deploying to production requires the [Blaze pricing plan](https://firebase.google.com/pricing). Set [scaling options](../functions/manage-functions.md) for production.

```
firebase deploy --only functions,hosting
```

The function is then reachable at `PROJECT_ID.web.app/bigben`, `PROJECT_ID.firebaseapp.com/bigben`, and `CUSTOM_DOMAIN/bigben`.

### Use a web framework

Run in the `functions` directory:

```
npm install express --save
```

Adapted (not in the official docs): the examples use the 2nd gen `onRequest` import. The `/` route serves the page, and `/api` returns the `BONG` count as JSON. `londonHours` reads the hour in the `Europe/London` time zone and converts it to a 12-hour count.
```javascript
const {onRequest} = require('firebase-functions/https');
const express = require('express');
const app = express();

function londonHours() {
  const hour = Number(new Intl.DateTimeFormat('en-GB', {
    timeZone: 'Europe/London', hourCycle: 'h23', hour: 'numeric',
  }).format(new Date()));
  return hour % 12 || 12;
}

app.get('/', (req, res) => {
  const hours = londonHours();
  res.send(`
    <!doctype html>
    <head>
      <title>Time</title>
      <link rel="stylesheet" href="/style.css">
      <script src="/script.js"></script>
    </head>
    <body>
      <p>In London, the clock strikes:
        <span id="bongs">${'BONG '.repeat(hours)}</span></p>
      <button onClick="refresh(this)">Refresh</button>
    </body>
  </html>`);
});

app.get('/api', (req, res) => {
  const hours = londonHours();
  res.json({bongs: 'BONG '.repeat(hours)});
});

exports.app = onRequest(app);
```

The static files `script.js` and `style.css` come from the [sample repository](https://github.com/firebase/functions-samples/tree/Node-8/quickstarts/big-ben/public). Direct all requests to the `app` function in `firebase.json`:

```
{
 "hosting": {
   // ...

   // Add the "rewrites" attribute within "hosting"
   "rewrites": [ {
     "source": "**",
     "function": "app"
   } ]
 }
}
```

Static files in the `public` directory take precedence over rewrites.

### Add middleware

```
npm install --save cors
```

Express runs middleware and routes in registration order, so `app.use(cors)` must come before the routes. The file below shows the order with the `/api` route.

Adapted (not in the official docs): the lines are shown as a complete `/functions/index.js` with the `/api` route of the previous example (add the `/` route after `app.use(cors)` in the same way), and CORS allows only your own origin instead of every origin (`origin: true`). The hour is computed by `londonHours` as in the previous example.
```javascript
const {onRequest} = require('firebase-functions/https');
const express = require('express');
const cors = require('cors')({origin: ['https://example.com']});
const app = express();

app.use(cors);

function londonHours() {
  const hour = Number(new Intl.DateTimeFormat('en-GB', {
    timeZone: 'Europe/London', hourCycle: 'h23', hour: 'numeric',
  }).format(new Date()));
  return hour % 12 || 12;
}

app.get('/api', (req, res) => {
  const hours = londonHours();
  res.json({bongs: 'BONG '.repeat(hours)});
});

exports.app = onRequest(app);
```

## Notes

- `onRequest` functions behind Hosting are public. Authenticate and authorize requests in the function; CORS is not access control.
- Adapted: the official walk-through imports `firebase-functions/v1`. `pinTag` is rejected for 1st gen functions by `firebase-tools` 16.0.1, and it also rejects `pinTag` for a function that sets `minInstances`.
- Corrected: the official JSON lacks a comma after `"region"`, and writes `PROFIND` for `PROPFIND`.
- Corrected: the official functions compute `(getHours() % 12) + 1`, which gives 1 at noon and 12 at 11 a.m., and use the server's local time on the assumption that London is UTC+1. They now read the `Europe/London` hour (which follows daylight saving time) and use `hour % 12 || 12`.
- Corrected: the official step adds `app.use(cors)` to the app without saying where. Placed after the routes of the previous example, which respond without calling `next`, it has no effect on them.
- Omitted: the official note that Node.js 10 and higher require the Blaze plan, and the warning about Firebase CLI versions older than 7.7.0 creating private functions.
- Source: https://firebase.google.com/docs/hosting/functions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [HTTP triggers](../functions/http-events.md)
- [Configure hosting behavior](./full-config.md)
- [Manage cache behavior](./manage-cache.md)
- [Serve dynamic content with Cloud Run](./cloud-run.md)
