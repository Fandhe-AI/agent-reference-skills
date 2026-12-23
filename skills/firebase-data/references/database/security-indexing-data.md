---
source: https://firebase.google.com/docs/database/security/indexing-data
---

# Index your data

Declare the keys you query with the `.indexOn` rule so that the server, not the client, filters the data.

## Signature / Usage

For `orderByChild()`. This index covers data stored under `/dinosaurs`, whose children have `height` and `length`:

```json
{
  "rules": {
    "dinosaurs": {
      ".indexOn": ["height", "length"]
    }
  }
}
```

For `orderByValue()`, with data such as `"scores": { "bruhathkayosaurus": 55, ... }`:

```json
{
  "rules": {
    "scores": {
      ".indexOn": ".value"
    }
  }
}
```

## Notes

- Place `.indexOn` at the node that is the parent of the items you query. It can appear at any level of the rules.
- Keys and priorities are indexed automatically.
- Client SDK queries work without an index during development, but get slower as data grows. REST queries require the index and fail without it.
- Find missing indexes with the [profiler](./usage-profile.md), which reports the rule to add.
- The rules above contain only indexes and therefore deny all reads and writes. Add them to your existing rules.
- Corrected: the official text says the first example is placed at the root because the data is stored there. The example places the index under `dinosaurs`.
- Source: https://firebase.google.com/docs/reference/security/database (`.indexOn`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/rest/save-data (error without an index, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/security/indexing-data (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Lists of data](./web-lists-of-data.md)
- [Security Rules](./security.md)
- [Profile a database](./usage-profile.md)
