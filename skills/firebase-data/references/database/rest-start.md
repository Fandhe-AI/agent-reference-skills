---
source: https://firebase.google.com/docs/database/rest/start
---

# Get started with the REST API

Any Realtime Database URL is a REST endpoint: append `.json` and send an HTTPS request.

## Signature / Usage

Create the database in the console first (see [Get started on the Web](./web-start.md)), then read a path:

Snippet taken from https://firebase.google.com/docs/database/rest/retrieve-data

```bash
curl 'https://docs-examples.firebaseio.com/fireblog/posts.json?print=pretty'
```

## Options / Props

| Method | SDK equivalent | Page |
| --- | --- | --- |
| `GET` | `get()` | [Retrieve data](./rest-retrieve-data.md) |
| `PUT` | `set()` | [Save data](./rest-save-data.md) |
| `PATCH` | `update()` | [Save data](./rest-save-data.md) |
| `POST` | `push()` | [Save data](./rest-save-data.md) |
| `DELETE` | `remove()` | [Save data](./rest-save-data.md) |

| Database URL | Location |
| --- | --- |
| `DATABASE_NAME.firebaseio.com` | `us-central1` |
| `DATABASE_NAME.REGION.firebasedatabase.app` | All other locations |

## Notes

- A request without credentials only succeeds where Security Rules allow public access. See [Authenticate requests](./rest-auth.md).
- From a privileged server, prefer the Admin SDK. The Node.js and Java SDKs also hold one connection open, which costs less than many short REST requests. The Python and Go SDKs use the REST API.
- Choose locked mode when creating the database. Test mode lets anyone read and overwrite the data.
- Source: https://firebase.google.com/docs/database/rest/retrieve-data (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rest/database (methods, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/rest/start (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Authenticate requests](./rest-auth.md)
- [Structure data](./web-structure-data.md)
