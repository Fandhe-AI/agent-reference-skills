---
source: https://firebase.google.com/docs/reference/rules/rules.debug
---

# debug

Prints values during the evaluation of a condition. It works only in the Firestore emulator.

## Signature / Usage

```
// firestore.rules
// Nested debug calls in the following match block....
match /carts/{cartID} {
  allow create: if request.auth != null && request.auth.uid == request.resource.data.ownerUID;
    allow read, update, delete: if
      debug(
        debug(request.auth.uid) == debug(resource.data.ownerUID)
      );
  }
...

// firestore-debug.log
// ...produce logfile output like the following.
string_value: "alice" // for debug(request.auth.uid)

string_value: "alice" // for debug(resource.data.ownerUID)

bool_value: true      // for the outermost enclosing debug() call
...
```

## Notes

- Call `debug()` only inside conditions. Calls can be nested.
- The output goes to `firestore-debug.log`. Each entry starts with the data type, for example `string_value` or `map_value`.
- In production the function has no effect. There are no log levels.
- The log contains user IDs and document data. Do not commit it.
- The rules examples are excerpts. Nest them under `service cloud.firestore` and `match /databases/{database}/documents`, in a file that starts with `rules_version = '2';`. They do not need a version 2 feature.
- Source: https://firebase.google.com/docs/reference/rules/rules.debug (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Emulator reports](../rules/emulator-reports.md)
- [Unit tests](../rules/unit-tests.md)
