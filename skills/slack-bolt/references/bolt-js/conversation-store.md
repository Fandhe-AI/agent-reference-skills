---
source: https://docs.slack.dev/tools/bolt-js/legacy/conversation-store
---

# Conversation stores (legacy)

A conversation store saves state per conversation; the built-in one is in memory.

## Signature / Usage

Adapted (not in the official docs): a failed read rejects the returned promise.

```javascript
// A simple implementation of a conversation store with a Firebase-like database
class simpleConvoStore {
  set(conversationId, value, expiresAt) {
    // Returns a Promise
    return db()
      .ref('conversations/' + conversationId)
      .set({ value, expiresAt });
  }

  get(conversationId) {
    // Returns a Promise
    return new Promise((resolve, reject) => {
      db()
        .ref('conversations/' + conversationId)
        .once('value')
        .then((result) => {
          if (result !== undefined) {
            if (result.expiresAt !== undefined && Date.now() > result.expiresAt) {
              db()
                .ref('conversations/' + conversationId)
                .delete();

              reject(new Error('Conversation expired'));
            }
            resolve(result.value);
          } else {
            // Conversation not found
            reject(new Error('Conversation not found'));
          }
        })
        .catch(reject);
    });
  }
}
```

Register it with `convoStore: new simpleConvoStore()` in the `App` options.

## Options / Props

| Method | Parameters | Returns |
| --- | --- | --- |
| `set()` | `conversationId: string`, `value: any`, `expiresAt?: number` (ms) | `Promise` |
| `get()` | `conversationId: string` | `Promise` of the state |

## Notes

- Corrected from the official docs: `get()` had no handler for a rejected database read, so its promise never settled and the caller waited forever.
- `conversationContext()` is the built-in global middleware; use `context.updateConversation()` and `context.conversation`.
- `app.convoStore.get()` / `set()` are also available.
- Memory storage is not shared between instances; use a database then.
- The `convoStore` option type also accepts `false`.
- The source sample creates the `App` above the class declaration, which fails at runtime in JavaScript; declare the class first.

## Related

- [Middleware](./middleware.md)
