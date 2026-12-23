---
source: https://firebase.google.com/docs/functions/callable
---

# Call functions from your app

HTTPS callable functions: a server `onCall` handler plus the client SDK `httpsCallable()`, with Authentication, FCM, and App Check tokens attached automatically.

## Signature / Usage
It's important to keep in mind that HTTP callable functions are similar but **not identical to** HTTP functions. To use HTTP callable functions you must use the client SDK for your platform together with the backend API (or implement the protocol). Callables have these key difference from HTTP functions:

- With callables, Firebase Authentication tokens, FCM tokens, and App Check tokens, when available, are automatically included in requests.
- The trigger automatically deserializes the request body and validates auth tokens.
### Write the callable
```javascript
// Dependencies for callable functions.
const {onCall, HttpsError} = require("firebase-functions/https");
const {logger} = require("firebase-functions");

// Dependencies for the addMessage function.
const {getDatabase} = require("firebase-admin/database");
const sanitizer = require("./sanitizer");
```
```javascript
// Saves a message to the Firebase Realtime Database but sanitizes the
// text by removing swearwords.
exports.addmessage = onCall((request) => {
  // ...
});
```
The `request` parameter contains the client data and the context, such as `auth`. Run the checks in [Handle errors](#handle-errors) before this code, because `text` is untrusted input and `request.auth` is undefined for unauthenticated calls:
```javascript
// Message text passed from the client.
const text = request.data.text;
// Authentication / user information is automatically added to the request.
const uid = request.auth.uid;
const name = request.auth.token.name || null;
const picture = request.auth.token.picture || null;
const email = request.auth.token.email || null;
```
### Send back the result
```javascript
// returning result.
return {
  firstNumber: firstNumber,
  secondNumber: secondNumber,
  operator: "+",
  operationResult: firstNumber + secondNumber,
};
```
The sanitized text from the message text example is returned both to the client and to the Realtime Database. In Node.js, this can be done asynchronously using a JavaScript promise:

Adapted (not in the official docs): the closing parenthesis and semicolon that the official snippet is missing are added.
```javascript
// Saving the new message to the Realtime Database.
const sanitizedMessage = sanitizer.sanitizeText(text); // Sanitize message.

return (
  getDatabase()
    .ref("/messages")
    .push({
      text: sanitizedMessage,
      author: {uid, name, picture, email},
    })
    .then(() => {
      logger.info("New Message written");
      // Returning the sanitized message to the client.
      return {text: sanitizedMessage};
    })
);
```
Your function must return a value or, in the case of Node.js, a Promise that resolves with a value. Otherwise, the function may terminate before data is sent back to the client. See [Terminate functions](./terminate-functions.md) for guidance.
### Streaming results
To efficiently stream results that are generated over time, such as from a number of separate API requests or a generative AI API, check the `acceptsStreaming` property on your callable request. When this property is set to `true`, you can stream results back to the client with `response.sendChunk()`.

Adapted (not in the official docs): the guard checks that `locations` is an array of valid coordinates with a bounded length.
```javascript
// Example limit on the number of parallel forecast requests.
const MAX_LOCATIONS = 20;

const isCoordinate = (value, limit) =>
  Number.isFinite(value) && Math.abs(value) <= limit;

exports.getForecast = onCall(async (request, response) => {
  const locations = request.data?.locations;
  if (!Array.isArray(locations) || locations.length === 0) {
    throw new HttpsError("invalid-argument", "Missing locations to forecast");
  }
  if (locations.length > MAX_LOCATIONS) {
    throw new HttpsError("invalid-argument", "Too many locations to forecast");
  }
  const allValid = locations.every(
    (location) =>
      isCoordinate(location?.latitude, 90) &&
      isCoordinate(location?.longitude, 180),
  );
  if (!allValid) {
    throw new HttpsError("invalid-argument", "Invalid latitude or longitude");
  }

  // fetch forecast data for all requested locations
  const allRequests = locations.map(
    async ({latitude, longitude}) => {
      const forecast = await weatherForecastApi(latitude, longitude);
      const result = {latitude, longitude, forecast};

      // clients that support streaming will have each
      // forecast streamed to them as they complete
      if (request.acceptsStreaming) {
        response.sendChunk(result);
      }

      return result;
    },
  );

  // Return the full set of data to all clients
  return Promise.all(allRequests);
});
```
1. If the client requests a streaming response: `response.sendChunk(data)` sends the data piece immediately.
2. If the client does not request a streaming response: `response.sendChunk()` does nothing for that call. The full response is sent once all data is ready.

To determine whether the client is requesting a streaming response, check the `request.acceptsStreaming` property. For example, if `request.acceptsStreaming` is false, you might decide to skip any resource-intensive work specifically related to preparing or sending individual chunks, as the client isn't expecting an incremental delivery.

Receive the stream on the web:
```javascript
// Get the callable by passing an initialized functions SDK.
const getForecast = httpsCallable(functions, "getForecast");

// Call the function with the `.stream()` method to start streaming.
const { stream, data } = await getForecast.stream({
  locations: favoriteLocations,
});

// The `stream` async iterable returned by `.stream()`
// will yield a new value every time the callable
// function calls `sendChunk()`.
for await (const forecastDataChunk of stream) {
  // update the UI every time a new chunk is received
  // from the callable function
  updateUi(forecastDataChunk);
}

// The `data` promise resolves when the callable
// function completes.
const allWeatherForecasts = await data;
finalizeUi(allWeatherForecasts);
```
### CORS
Use the `cors` option to control which origins can access your function.

By default, callable functions have CORS configured to allow requests from all origins. To allow some cross-origin requests, but not all, pass a list of specific domains or regular expressions that should be allowed. For example:

Adapted (not in the official docs): the official regular expression `/firebase\.com$/` also matches origins such as `https://evilfirebase.com`, so it is anchored to `firebase.com` and its subdomains.
```javascript
const { onCall } = require("firebase-functions/v2/https");

exports.getGreeting = onCall(
  { cors: [/^https:\/\/([a-z0-9-]+\.)*firebase\.com$/, "https://flutter.com"] },
  (request) => {
    return "Hello, world!";
  }
);
```
To forbid cross-origin requests, set the `cors` policy to `false`.
### Handle errors
To ensure the client gets useful error details, return errors from a callable by throwing (or for Node.js returning a Promise rejected with) an instance of `functions.https.HttpsError` or `https_fn.HttpsError`. The error has a `code` attribute that can be one of the values listed in gRPC [Status codes](https://github.com/grpc/grpc/blob/master/doc/statuscodes.md). The errors also have a string `message`, which defaults to an empty string. They can also have an optional `details` field with an arbitrary value. If an error other than an HTTPS error is thrown from your functions, your client instead receives an error with the message `INTERNAL` and the code `internal`.
```javascript
// Checking attribute.
if (!(typeof text === "string") || text.length === 0) {
  // Throwing an HttpsError so that the client gets the error details.
  throw new HttpsError(
    "invalid-argument",
    "The function must be called " +
      'with one arguments "text" containing the message text to add.',
  );
}
// Checking that the user is authenticated.
if (!request.auth) {
  // Throwing an HttpsError so that the client gets the error details.
  throw new HttpsError(
    "failed-precondition",
    "The function must be " + "called while authenticated.",
  );
}
```
### Deploy
Adapted (not in the official docs): the function name matches the export.
```
firebase deploy --only functions:addmessage
```
### Set up the web client
```bash
npm install firebase@13.5.1 --save
```
```javascript
import { initializeApp } from 'firebase/app';
import { getFunctions } from 'firebase/functions';

const app = initializeApp({
    projectId: '### CLOUD FUNCTIONS PROJECT ID ###',
    apiKey: '### FIREBASE API KEY ###',
    authDomain: '### FIREBASE AUTH DOMAIN ###',
  });
const functions = getFunctions(app);
```
> **Note:** To call a function running in any [location](https://firebase.google.com/docs/functions/locations) other than `us-central1`, you must set the appropriate value at initialization. For example, on Android you would initialize with `getInstance(FirebaseApp app, String region)`.
### Call the function
Adapted (not in the official docs): the function name matches the export.
```javascript
import { getFunctions, httpsCallable } from "firebase/functions";

const functions = getFunctions();
const addMessage = httpsCallable(functions, 'addmessage');
addMessage({ text: messageText })
  .then((result) => {
    // Read result of the Cloud Function.
    /** @type {any} */
    const data = result.data;
    const sanitizedMessage = data.text;
  });
```
### Handle errors on the client
The client receives an error if the server threw an error or if the resulting promise was rejected.

If the error returned by the function is of type `function.https.HttpsError`, then the client receives the error `code`, `message`, and `details` from the server error. Otherwise, the error contains the message `INTERNAL` and the code `INTERNAL`. See guidance for how to [handle errors](#handle-errors) in your callable function.

Add `.catch((error) => { ... })` to the call and read `error.code`, `error.message`, and `error.details`.
### Client timeout
By default, the Cloud Functions client SDKs use a 70-second timeout for callable requests. If a callable function takes longer than 70 seconds to complete, the client SDK terminates the request with a `DEADLINE_EXCEEDED` (`deadline-exceeded`) error---even if you configured a longer server-side timeout.

To support long-running callable functions, you must increase the timeout on **both** the server and the client:

1. Increase the server-side function timeout (see [Set timeout and memory allocation](./manage-functions.md)).
2. Increase the client-side timeout when configuring the callable reference in your app:
Adapted (not in the official docs): the function name matches the export.
```javascript
import { getFunctions, httpsCallable } from "firebase/functions";

const functions = getFunctions();
const addMessage = httpsCallable(functions, 'addmessage', {
  timeout: 300000,  // 300 seconds in milliseconds (default is 70000)
});
const result = await addMessage({ text: messageText });
```
### App Check
Before you launch your app, you should enable [App Check](https://firebase.google.com/docs/app-check/cloud-functions) to help ensure that only your apps can access your callable function endpoints.

## Notes
- By default, callable functions allow requests from all origins. Restrict `cors`, check `request.auth`, and enable App Check enforcement before launch.
- `request.auth` is undefined for unauthenticated calls; check it before reading `request.auth.uid`.
- Adapted: the server sample exports `addmessage`, but the official deploy and client samples use `addMessage`, which does not exist. They use `addmessage` here.
- Omitted: the namespaced web API, Apple, Android, C++, Unity, and the experimental Dart SDK.
- Adapted: the missing `);` is added to the server snippet, the streaming sample validates the type, number, and coordinate range of `locations` (`MAX_LOCATIONS` is an example value), and the CORS regular expression is anchored.
- The streaming sample does not check `request.auth`, so any client that can reach the function can trigger the external API calls. Add the authentication check and App Check enforcement when the data is not public.
- Source: https://firebase.google.com/docs/functions/callable (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Protocol specification for https.onCall](./callable-reference.md)
- [Manage functions](./manage-functions.md)
- [Run functions locally](./local-emulator.md)
- [Auth blocking triggers](./auth-blocking-events.md)
