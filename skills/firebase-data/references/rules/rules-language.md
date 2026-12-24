---
source: https://firebase.google.com/docs/rules/rules-language
---

# Security Rules language

Cloud Firestore and Cloud Storage share a CEL-based language; Realtime Database uses JSON with JavaScript-like expressions.

## Signature / Usage

### Cloud Firestore and Cloud Storage structure

```
service <<name>> {
  // Match the resource path.
  match <<path>> {
    // Allow the request if the following conditions are true.
    allow <<methods>> : if <<condition>>
  }
}
```

```
rules_version = '2';
service cloud.firestore {
...
}
```

Partial and complete `match` paths:

```
// Given request.path == /example/hello/nested/path the following
// declarations indicate whether they are a partial or complete match and
// the value of any variables visible within the scope.
service firebase.storage {
  // Partial match.
  match /example/{singleSegment} {   // `singleSegment` == 'hello'
    allow write;                     // Write rule not evaluated.
    // Complete match.
    match /nested/path {             // `singleSegment` visible in scope.
      allow read;                    // Read rule is evaluated.
    }
  }
  // Complete match.
  match /example/{multiSegment=**} { // `multiSegment` == /hello/nested/path
    allow read;                      // Read rule is evaluated.
  }
}
```

Rules that grant access are combined with `OR`:

Adapted (not in the official docs): `imageId.matches('*.png')` is changed to `imageId.matches('.*[.]png')`.

```
service firebase.storage {
  // Allow the requestor to read or delete any resource on a path under the
  // user directory.
  match /users/{userId}/{anyUserFile=**} {
    allow read, delete: if request.auth != null && request.auth.uid == userId;
  }

  // Allow the requestor to create or update their own images.
  // When 'request.method' == 'delete' this rule and the one matching
  // any path under the user directory would both match and the `delete`
  // would be permitted.

  match /users/{userId}/images/{imageId} {
    // Whether to permit the request depends on the logical OR of all
    // matched rules. This means that even if this rule did not explicitly
    // allow the 'delete' the earlier rule would have.
    allow write: if request.auth != null && request.auth.uid == userId && imageId.matches('.*[.]png');
  }
}
```

Overlapping methods in the same path are errors:

```
service bad.example {
  match /rules/with/overlapping/methods {
    // This rule allows reads to all authenticated users
    allow read: if request.auth != null;

    match another/subpath {
      // This secondary, more specific read rule causes an error
      allow get: if request.auth != null && request.auth.uid == "me";
      // Overlapping write methods in the same path cause an error as well
      allow write: if request.auth != null;
      allow create: if request.auth != null && request.auth.uid == "me";
    }
  }
}
```

### Functions

```
service cloud.firestore {
  match /databases/{database}/documents {
    // True if the user is signed in or the requested data is 'public'
    function signedInOrPublic() {
      return request.auth.uid != null || resource.data.visibility == 'public';
    }

    match /cities/{city} {
      allow read, write: if signedInOrPublic();
    }

    match /users/{user} {
      allow read, write: if signedInOrPublic();
    }
  }
}
```

```
function isAdmin(userId) {
  return exists(/databases/$(database)/documents/admins/$(userId));
}
function isAuthorOrAdmin(userId, article) {
  let isAuthor = article.author == userId;
  // `||` is short-circuiting; isAdmin called only if isAuthor == false.
  return isAuthor || isAdmin(userId);
}
```

Keep helpers that serve one collection inside its `match` block:

```
service cloud.firestore {
  match /databases/{database}/documents {
    // Shared across multiple collections: keep at root scope
    function isSignedIn() {
      return request.auth != null;
    }

    match /orders/{orderId} {
      // Specific to orders: define inside the match block
      function isValidOrder() {
        return request.resource.data.total > 0;
      }

      allow create: if isSignedIn() && isValidOrder();
    }
  }
}
```

### Realtime Database

Rules mirror the data structure:

```json
{
  "rules": {
    "messages": {
      "$message": {
        // only messages from the last ten minutes can be read
        ".read": "data.child('timestamp').val() > (now - 600000)",

        // new messages must have a string content and a number timestamp
        ".validate": "newData.hasChildren(['content', 'timestamp']) &&
                      newData.child('content').isString() &&
                      newData.child('timestamp').isNumber()"
      }
    }
  }
}
```

`$` variables alongside constant paths:

```json
{
  "rules": {
    "widget": {
      // a widget can have a title or color attribute
      "title": { ".validate": true },
      "color": { ".validate": true },

      // but no other child paths are allowed
      // in this case, $other means any key excluding "title" and "color"
      "$other": { ".validate": false }
    }
  }
}
```

Data-based and query-based conditions:

```
".write": "root.child('allow_writes').val() === true &&
          !data.parent().child('readOnly').exists() &&
          newData.child('foo').exists()"
```

```
"baskets": {
  ".read": "auth.uid !== null &&
            query.orderByChild === 'owner' &&
            query.equalTo === auth.uid" // restrict basket access to owner of basket
}
```

```js
db.ref("baskets").orderByChild("owner")
                 .equalTo(auth.currentUser.uid)
                 .on("value", cb)                 // Would succeed
```

## Options / Props

| Construct | Description |
| --- | --- |
| `rules_version = '2';` | Opts in to the latest language version; without it the `v1` engine is used |
| `service` | `cloud.firestore` or `firebase.storage`; one per source file |
| `match` | Path pattern; nested paths are relative to the parent |
| `allow` | Grants methods when the condition is true; without a condition it always allows |
| `function` | Reusable conditions |
| `{variable}` | Single-segment wildcard, a `string` |
| `{variable=**}` | Recursive wildcard, a `path` |

| Method | Requests |
| --- | --- |
| `read` | Any read request |
| `write` | Any write request |
| `get` | Read a single document or file |
| `list` | Read queries and collections |
| `create` | Firestore: write new documents. Storage: write file contents, including overwriting an existing file |
| `update` | Firestore: write to existing documents. Storage: update the metadata of an existing file only |
| `delete` | Delete data |

| Operator | Description | Associativity |
| --- | --- | --- |
| `a[i] a() a.f` | Index, call, field access | left to right |
| `!a -a` | Unary negation | right to left |
| `a/b a%b a*b` | Multiplicative | left to right |
| `a+b a-b` | Additive | left to right |
| `a>b a>=b a<b a<=b` | Relational | left to right |
| `a in b` | Existence in list or map | left to right |
| `a is type` | Type comparison: `bool`, `int`, `float`, `number`, `string`, `list`, `map`, `timestamp`, `duration`, `path`, `latlng` | left to right |
| `a==b a!=b` | Comparison | left to right |
| `a && b` | Conditional AND | left to right |
| `a \|\| b` | Conditional OR | left to right |
| `a ? true_value : false_value` | Ternary | left to right |

| Condition variable | Description |
| --- | --- |
| `request.auth` | Authentication token claims, including custom claims |
| `request.method` | A standard or custom method |
| `request.params` | Data not tied to `request.resource`; empty for standard methods |
| `request.path` | Path of the target resource, relative to the service |
| `resource` | Current value in the service; referencing it costs at most one read |

| Realtime Database element | Description |
| --- | --- |
| `.read` / `.write` | Grant read or write access |
| `.validate` | Check structure and content after `.write` grants access |
| `now`, `root`, `data`, `newData`, `auth` | Predefined variables: time, tree before the write, data before the write, data after the write, token |
| `query.orderByKey` / `orderByPriority` / `orderByValue` | True when the query is ordered that way |
| `query.orderByChild`, `startAt`, `endAt`, `equalTo`, `limitToFirst`, `limitToLast` | Query parameters, or null when unset |

## Notes

- Adapted: `'*.png'` is not a valid RE2 expression. `matches()` tests the whole string, so `'.*[.]png'` expresses "ends with .png" (Rules reference for `rules.String`).
- The storage examples that use `match /example/...` or `match /users/...` directly under `service firebase.storage` illustrate matching only; deployable Storage rules nest paths under `match /b/{bucket}/o`.
- `signedInOrPublic()` shows function syntax only. With `allow read, write`, it lets every signed-in user write, so it is not a recommended rule.
- Corrected: the official method table describes `create` as "Write new documents or files". The Cloud Storage core syntax page says `create` applies to writes to file contents and `update` to updates to pre-existing file metadata, so in Storage an overwrite is a `create`. To block overwrites, add `resource == null` to the `create` condition.
- A function body ends with a single `return`. In `v2`, up to 10 `let` bindings may precede it. Functions cannot loop, call external services or recurse.
- The official pages give different limits for the call depth: 20 on this page and in the limits table for Cloud Firestore, 10 on the rules conditions pages for [Cloud Firestore](https://firebase.google.com/docs/firestore/security/rules-conditions) and [Cloud Storage](https://firebase.google.com/docs/storage/security/rules-conditions). The Cloud Storage page also allows any number of `let` bindings. Stay within a depth of 10 and 10 bindings to satisfy all of them.
- Cloud Firestore and Cloud Storage rules for the CLI must be kept in separate files.
- Very deep expressions can fail deployment (`HTTP 503`, or `HTTP 400` when the compiled ruleset exceeds 250 KB). Helpers at the root `service` scope are compiled into every child `match`.
- Recursive wildcards propagate permissive rules to all nested paths.
- The Realtime Database rules examples keep the `//` comments and the strings that span lines as the official page writes them. They are rules files, not strict JSON, so a JSON parser rejects them.
- Version: the examples without a `rules_version` line run as version 1, the default. The two functions `isAdmin` and `isAuthorOrAdmin` are an excerpt: put them inside `match /databases/{database}/documents` of a `service cloud.firestore` block, because `isAdmin` uses `$(database)`, and start the file with `rules_version = '2';`, because `let` needs version 2.
- `get` and `list` in Cloud Firestore: the official pages name no version for them. Rules for collection group queries need version 2.
- `get` and `list` in Cloud Storage: `list` needs version 2. The official pages name no version for `get`.
- Source: https://firebase.google.com/docs/reference/rules/rules.String (`matches`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/security/core-syntax (`match /b/{bucket}/o`, `create` / `update`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/rules/rules-language (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Rules behavior](./rules-behavior.md)
- [Rules and Authentication](./rules-and-auth.md)
