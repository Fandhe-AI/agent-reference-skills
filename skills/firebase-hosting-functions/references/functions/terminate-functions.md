---
source: https://firebase.google.com/docs/functions/terminate-functions
---

# Sync, async, and promises

Terminate functions correctly so that the instance stays alive until the work finishes and does not run longer than needed.

## Signature / Usage
### Return the promise of asynchronous work
Snippet taken from https://firebase.google.com/docs/functions/database-events
Adapted (not in the official docs): the function exits when `original` is not a string.
```javascript
// Listens for new messages added to /messages/:pushId/original and creates an
// uppercase version of the message to /messages/:pushId/uppercase
// for all databases in 'us-central1'
exports.makeuppercase = onValueCreated(
  "/messages/{pushId}/original",
  (event) => {
    // Grab the current value of what was written to the Realtime Database.
    const original = event.data.val();
    // Exit when the value is not a string.
    if (typeof original !== "string") {
      return null;
    }
    logger.log("Uppercasing", event.params.pushId, original);
    const uppercase = original.toUpperCase();
    // You must return a Promise when performing
    // asynchronous tasks inside a function, such as
    // writing to the Firebase Realtime Database.
    // Setting an "uppercase" sibling in the
    // Realtime Database returns a Promise.
    return event.data.ref.parent.child("uppercase").set(uppercase);
  },
);
```
- Resolve functions that perform **asynchronous** processing (also known as "background functions") by returning a [JavaScript promise](https://developer.mozilla.org/en/docs/Web/JavaScript/Reference/Global_Objects/Promise).
- Terminate **HTTP functions** with `res.redirect()`, `res.send()`, or `res.end()`.
- Terminate a **synchronous** function with a `return;` statement.

> [!CAUTION]
> **Caution:** In all cases, be careful to avoid any situation in which the function's result actually retriggers the function --- for example, a function triggered by writes to a specific Realtime Database path that concludes by writing to that same path.
### Promises
Promises are a modern alternative to callbacks for asynchronous code. A promise represents an operation and the future value it may return. It also lets you propagate errors similar to try/catch in synchronous code. You can read about promises in the Firebase SDK on [The Firebase Blog](https://firebase.googleblog.com/2016/01/keeping-our-promises-and-callbacks_76.html), and promises in general on [MDN](https://developer.mozilla.org/en/docs/Web/JavaScript/Reference/Global_Objects/Promise).

When you return a JavaScript promise to a function, that function keeps running until the promise is resolved or rejected. To indicate that a function has completed its work successfully, the promise should be resolved. To indicate an error, the promise should be rejected. This means you only need to handle errors that you want to.

## Notes
- The code sample is borrowed from the Realtime Database triggers page.
- Omitted: the sample on this page uses the pre-1.0 `onWrite(event => event.data.ref...)` signature, which does not work with current SDKs.
- If a background function does not return a promise that settles after its asynchronous work, the instance can shut down before the work completes.
- Adapted: the uppercase sample exits when `original` is missing or not a string, because any client with write access can store another type and `toUpperCase()` would throw.
- Source: https://firebase.google.com/docs/functions/terminate-functions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Retry asynchronous functions](./retries.md)
- [Realtime Database triggers](./database-events.md)
- [Cloud Firestore triggers](./firestore-events.md)
