---
source: https://firebase.google.com/docs/database/security/rules-conditions
---

# Conditions in Realtime Database rules

Use the signed-in user, existing and new data, other paths and query parameters in rule expressions.

## Signature / Usage

### Authentication

```json
{
  "rules": {
    "users": {
      "$uid": {
        ".read": "auth !== null && auth.uid === $uid"
      }
    }
  }
}
```

Custom claims:

```json
{
  "rules": {
    "frood": {
      // A towel is about the most massively useful thing an interstellar
      // hitchhiker can have
      ".read": "auth.token.hasEmergencyTowel === true"
    }
  }
}
```

### Existing and new data

```text
// we can write as long as old data or new data does not exist
// in other words, if this is a delete or a create, but not an update
".write": "!data.exists() || !newData.exists()"
```

### Other paths

```text
".write": "root.child('allow_writes').val() === true &&
          !data.parent().child('readOnly').exists() &&
          newData.child('foo').exists()"
```

### Validation

Dates in the format YYYY-MM-DD between 1900 and 2099:

```text
".validate": "newData.isString() &&
              newData.val().matches(/^(19|20)[0-9][0-9][-\\/. ](0[1-9]|1[012])[-\\/. ](0[1-9]|[12][0-9]|3[01])$/)"
```

The `widget` example with nested `.validate` rules is in [Data validation](../rules/data-validation.md). Using `.write` instead of `.validate` for the same checks is **not** equivalent:

```json
{
  "rules": {
    // this variant will NOT allow deleting records (since .write would be disallowed)
    "widget": {
      // a widget must have 'color' and 'size' in order to be written to this path
      ".write": "newData.hasChildren(['color', 'size'])",
      "size": {
        // the value of "size" must be a number between 0 and 99, ONLY IF WE WRITE DIRECTLY TO SIZE
        ".write": "newData.isNumber() && newData.val() >= 0 && newData.val() <= 99"
      },
      "color": {
        // the value of "color" must exist as a key in our mythical valid_colors/ index
        // BUT ONLY IF WE WRITE DIRECTLY TO COLOR
        ".write": "root.child('valid_colors/'+newData.val()).exists()"
      }
    }
  }
}
```

Both of these invalid writes succeed with that variant:

Adapted (not in the official docs): the first request body is quoted as valid JSON, and the comments name the `size` rule instead of the `color` rule.

```bash
# ALLOWED? Even though size is invalid, widget has children color and size,
# so write is allowed and the .write rule under size is ignored
curl -X PUT -d '{"size": 99999, "color": "red"}' \
https://docs-examples.firebaseio.com/rest/securing-data/example.json

# ALLOWED? Works even if widget does not exist, allowing us to create a widget
# which is invalid and does not have a valid color.
# (allowed by the write rule under "size")
curl -X PUT -d '99' \
https://docs-examples.firebaseio.com/rest/securing-data/example/size.json
```

### Query-based rules

```json
"baskets": {
  ".read": "auth.uid !== null &&
            query.orderByChild === 'owner' &&
            query.equalTo === auth.uid" // restrict basket access to owner of basket
}
```

Adapted (not in the official docs): the queries are rewritten from the namespaced API to the modular API.

```js
import { getDatabase, ref, query, orderByChild, equalTo, onValue } from "firebase/database";
import { getAuth } from "firebase/auth";

const db = getDatabase();
const auth = getAuth();

// Would succeed
onValue(query(ref(db, "baskets"), orderByChild("owner"), equalTo(auth.currentUser.uid)), cb);

// Would fail with PermissionDenied
onValue(ref(db, "baskets"), cb);
```

Limit how much a client can download:

Adapted (not in the official docs): the key `messages` is quoted, as JSON requires.

```json
"messages": {
  ".read": "query.orderByKey &&
            query.limitToFirst <= 1000"
}
```

Adapted (not in the official docs): the queries are rewritten from the namespaced API to the modular API, and `orderByKey()` is added to the allowed query.

```js
import { getDatabase, ref, query, orderByKey, limitToFirst, onValue } from "firebase/database";

const db = getDatabase();

// Would fail with PermissionDenied
onValue(ref(db, "messages"), cb);

// Would succeed
onValue(query(ref(db, "messages"), orderByKey(), limitToFirst(1000)), cb);
```

## Options / Props

| Variable | Meaning |
| --- | --- |
| `auth` | `null` before sign-in; otherwise `provider`, `uid` and `token` (contents of the ID token, including custom claims) |
| `data` / `newData` | Data before the write / merged result after the write |
| `root` | Root of the database before the write |
| `$name` | Key captured from the path; always a string |

| `query.` expression | Type |
| --- | --- |
| `query.orderByKey`, `query.orderByPriority`, `query.orderByValue` | boolean |
| `query.orderByChild` | string (relative path) or null |
| `query.startAt`, `query.endAt`, `query.equalTo` | string, number, boolean or null |
| `query.limitToFirst`, `query.limitToLast` | number or null |

## Notes

- An error in an expression rejects the operation, so check for null and invalid data.
- `.validate` runs only after a `.write` rule grants access, is skipped for deletes and rejects the whole write if it fails on any child. Express format checks with `.validate`.
- The `messages` rule limits the size of a read but grants it to everyone, because it has no `auth` condition. Combine both. The `baskets` rule covers reads only.
- The multi-line strings follow the official page. They are rules, not strict JSON.
- Rules do not replace input validation in the client.
- Corrected: the official text introduces the user as `request.auth`. That variable belongs to Cloud Firestore and Cloud Storage rules; Realtime Database rules use `auth`, as all examples on the page do.
- Corrected: the official query for `messages` relies on a "default order by key". A query without an order-by function uses the priority index in `@firebase/database` 1.1.8, so the example calls `orderByKey()` to satisfy `query.orderByKey`.
- Corrected: the official text describes the `messages` rule as ordered by priority. The rule checks `query.orderByKey`.
- Source: https://firebase.google.com/docs/reference/security/database (variables, retrieved 2026-12-23)
- Source: https://www.npmjs.com/package/@firebase/database/v/1.1.8 (default query index, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/security/rules-conditions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Core syntax](./security-core-syntax.md)
- [Rules and Authentication](../rules/rules-and-auth.md)
- [Data validation](../rules/data-validation.md)
