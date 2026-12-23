---
source: https://firebase.google.com/docs/database/security/core-syntax
---

# Core syntax of Realtime Database rules

Rules are JavaScript-like expressions in a JSON document whose structure follows the data.

## Signature / Usage

```text
{
  "rules": {
    "parent_node": {
      "child_node": {
        ".read": <condition>,
        ".write": <condition>,
        ".validate": <condition>,
      }
    }
  }
}
```

### Capture variables

```json
{
  "rules": {
    "rooms": {
      // this rule applies to any child of /rooms/, the key for each room id
      // is stored inside $room_id variable for reference
      "$room_id": {
        "topic": {
          // the room's topic can be changed if the room id has "public" in it
          ".write": "$room_id.contains('public')"
        }
      }
    }
  }
}
```

Reject unknown children:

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

### Rules cascade

```json
{
  "rules": {
     "foo": {
        // allows read to /foo/*
        ".read": "data.child('baz').val() === true",
        "bar": {
          /* ignored, since read was allowed already */
          ".read": false
        }
     }
  }
}
```

### Rules are not filters

```json
{
  "rules": {
    "records": {
      "rec1": {
        ".read": true
      },
      "rec2": {
        ".read": false
      }
    }
  }
}
```

Reading `/records` fails as a whole. Reading `/records/rec1` succeeds:

Adapted (not in the official docs): the examples are rewritten from the namespaced API to the modular API.

```js
import { getDatabase, ref, get } from "firebase/database";

const db = getDatabase();
get(ref(db, "records")).then((snap) => {
  // success method is not called
}, (err) => {
  // error callback triggered with PERMISSION_DENIED
});

get(ref(db, "records/rec1")).then((snap) => {
  // SUCCESS!
}, (err) => {
  // error callback is not called
});
```

Adapted (not in the official docs): the missing `.json` suffix is added.

```bash
curl https://docs-examples.firebaseio.com/rest/records.json
# response returns a PERMISSION_DENIED error
```

## Options / Props

| Rule type | Purpose |
| --- | --- |
| `.read` | When data may be read |
| `.write` | When data may be written |
| `.validate` | What a valid value looks like |

## Notes

- Without a `.read` or `.write` rule at or above a path, access is denied.
- A deeper rule can only grant more access. It cannot revoke what a parent granted.
- `.validate` rules do not cascade: all of them, at every level, must be satisfied.
- Path keys are strings, so comparing a `$` variable with a number always fails. Convert the number: `$key === newData.val()+''`.
- When a node has both a `$` rule and a rule for its own key, the official page says access is denied if any of the conditions is `false`. The comment in the `$other` example above says that a `$` variable covers only the keys without a rule of their own. Both give the same result in the official example, but write the complete condition in the specific rule and test it in the emulator.
- Corrected: the official `curl` examples request `/rest/records/` without `.json`. The REST guide requires that suffix.
- The Realtime Database rules and data examples keep the `//` comments as the official page writes them. They are not strict JSON, so a JSON parser rejects them.
- Source: https://firebase.google.com/docs/database/rest/start (`.json` suffix, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/security/core-syntax (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Rule conditions](./security-rules-conditions.md)
- [Rules behavior](../rules/rules-behavior.md)
- [Insecure rules](../rules/insecure-rules.md)
