---
source: https://firebase.google.com/docs/emulator-suite/emulator-suite-ui-query-logs
---

# Emulator UI log query syntax

Filter the logs in the Emulator Suite UI with `key=value` expressions and text searches.

## Signature / Usage

```text
// Find info logs only.
level=info

// Find logs for the `sayHelloWorld` function.
metadata.emulator.name=functions
metadata.function.name=sayHelloWorld

// Find any log mentioning `"hello world"`.
hello world  // turns into `search="hello world"` internally

// Return any Hosting `POST` requests.
metadata.emulator.name=hosting
search=POST
```

JSON that your code logs is available under `user`:

```javascript
console.log(JSON.stringify({hello: "world"}))
```

Query it with `user.hello="world"` or `user.hello=world`.

## Options / Props

| Key | Value |
| --- | --- |
| `level` | `warn`, `info`, `error` |
| `search` | Text for a fuzzy search |
| `metadata.emulator.name` | `firestore`, `functions`, `database`, `pubsub`, `hosting`, `storage` |
| `metadata.function.name` | Function name in your code |
| `user.<field>` | Field of the JSON that your code logged |

## Notes

- Expressions separated by spaces or newlines are combined with a logical `AND`, for example `search=github search=com`. The `and` keyword is not supported.
- A query without a key is one `search` term, including its spaces.
- Quotes work only on values in `key=value` expressions. They are required when the value contains spaces or newlines.
- The syntax works only in the Emulator UI. Emulators write more logs to `*-debug.log` files in the project directory, for example `firestore-debug.log`.
- Source: https://firebase.google.com/docs/emulator-suite/emulator-suite-ui-query-logs (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Connect your app and prototype](./connect_and_prototype.md)
- [Write and view logs](../functions/writing-and-viewing-logs.md)
