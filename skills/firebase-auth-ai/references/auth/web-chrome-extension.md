---
source: https://firebase.google.com/docs/auth/web/chrome-extension
---

# Chrome Extensions (Web)

Sign users in to a Manifest V3 Chrome extension, either with the `firebase/auth/web-extension` entry point or, for methods that load remote code, through an offscreen document with an iframe.

## Signature / Usage

### Use the web-extension entry point

These methods only need imports from `firebase/auth/web-extension` (Web SDK 10.8.0 or later): email and password, email link, anonymous, custom token, and `signInWithCredential` after handling the provider sign-in yourself.

```javascript
import { getAuth, signInWithEmailAndPassword } from 'firebase/auth/web-extension';

const auth = getAuth();
signInWithEmailAndPassword(auth, email, password)
  .then((userCredential) => {
    // Signed in
    const user = userCredential.user;
    // ...
  })
  .catch((error) => {
    const errorCode = error.code;
    const errorMessage = error.message;
  });
```

### Use offscreen documents

Pop-up and redirect sign-in (including linking and re-authentication), phone sign-in with reCAPTCHA, SMS MFA with reCAPTCHA, and reCAPTCHA Enterprise protection load code from outside the extension package, which Manifest V3 blocks. Load that code in an iframe inside an [offscreen document](https://developer.chrome.com/docs/extensions/reference/api/offscreen) and proxy the result to the extension. The steps below use `signInWithPopup`.

#### 1. Publish a web page to load in the iframe

Any host works, including Firebase Hosting.

```html
<!DOCTYPE html>
<html>
  <head>
    <title>signInWithPopup</title>
    <script src="signInWithPopup.js"></script>
  </head>
  <body><h1>signInWithPopup</h1></body>
</html>
```

For federated sign-in, add your extension to **Authorized domains**:

```text
chrome-extension://CHROME_EXTENSION_ID
```

Allow these URLs in the manifest's `content_security_policy`: `https://apis.google.com`, `https://www.gstatic.com`, `https://www.googleapis.com`, `https://securetoken.googleapis.com`.

The page script (`signInWithPopup.js`) authenticates and answers over `postMessage`:

Adapted (not in the official docs): accept messages only from your own extension's origin and the parent frame, and tell the parent frame when the listener is registered.

```javascript
import { signInWithPopup, GoogleAuthProvider, getAuth } from'firebase/auth';
import { initializeApp } from 'firebase/app';
import firebaseConfig from './firebaseConfig.js'

const app = initializeApp(firebaseConfig);
const auth = getAuth();

// This code runs inside of an iframe in the extension's offscreen document.
// This gives you a reference to the parent frame, i.e. the offscreen document.
// You will need this to assign the targetOrigin for postMessage.
const PARENT_FRAME = document.location.ancestorOrigins[0];
// Replace with the origin of your own extension.
const ALLOWED_EXTENSION_ORIGINS = ['chrome-extension://CHROME_EXTENSION_ID'];

// This demo uses the Google auth provider, but any supported provider works.
// Make sure that you enable any provider you want to use in the Firebase Console.
// https://console.firebase.google.com/project/_/authentication/providers
const PROVIDER = new GoogleAuthProvider();

function sendResponse(result) {
  globalThis.parent.self.postMessage(JSON.stringify(result), PARENT_FRAME);
}

globalThis.addEventListener('message', function({data, origin, source}) {
  if (!ALLOWED_EXTENSION_ORIGINS.includes(origin) || origin !== PARENT_FRAME ||
      source !== globalThis.parent) {
    return;
  }
  if (data?.initAuth) {
    // Opens the Google sign-in page in a popup, inside of an iframe in the
    // extension's offscreen document.
    // To centralize logic, all respones are forwarded to the parent frame,
    // which goes on to forward them to the extension's service worker.
    signInWithPopup(auth, PROVIDER)
      .then(sendResponse)
      .catch(sendResponse)
  }
});

// Tell the offscreen document that the listener above is registered.
if (ALLOWED_EXTENSION_ORIGINS.includes(PARENT_FRAME)) {
  globalThis.parent.postMessage({iframeReady: true}, PARENT_FRAME);
}
```

#### 2. Add the `offscreen` permission

Adapted (not in the official docs): add the missing colon after `"manifest_version"`.

```json
{
  "name": "signInWithPopup Demo",
  "manifest_version": 3,
  "background": {
    "service_worker": "background.js"
  },
  "permissions": [
    "offscreen"
  ]
}
```

#### 3. Add the offscreen document

```html
<!DOCTYPE html>
<script src="./offscreen.js"></script>
```

Adapted (not in the official docs): accept only messages sent by the iframe from the hosting site's origin, and start the authentication flow only after the iframed page reports that it is ready.

```javascript
// This URL must point to the public site
const _URL = 'https://example.com/signInWithPopupExample';
const iframe = document.createElement('iframe');
iframe.src = _URL;

// Resolves when the iframed page reports that its message listener is registered.
// Listen before appending the iframe so that the notification isn't missed.
const iframeReady = new Promise((resolve) => {
  function handleReadyMessage({data, origin, source}) {
    if (origin !== new URL(_URL).origin || source !== iframe.contentWindow ||
        data?.iframeReady !== true) {
      return;
    }
    globalThis.removeEventListener('message', handleReadyMessage);
    resolve();
  }
  globalThis.addEventListener('message', handleReadyMessage);
});
document.documentElement.appendChild(iframe);
chrome.runtime.onMessage.addListener(handleChromeMessages);

function handleChromeMessages(message, sender, sendResponse) {
  // Extensions may have an number of other reasons to send messages, so you
  // should filter out any that are not meant for the offscreen document.
  if (message.target !== 'offscreen') {
    return false;
  }

  function handleIframeMessage({data, origin, source}) {
    if (origin !== new URL(_URL).origin || source !== iframe.contentWindow ||
        typeof data !== 'string') {
      return;
    }
    try {
      if (data.startsWith('!_{')) {
        // Other parts of the Firebase library send messages using postMessage.
        // You don't care about them in this context, so return early.
        return;
      }
      data = JSON.parse(data);
      self.removeEventListener('message', handleIframeMessage);

      sendResponse(data);
    } catch (e) {
      console.log(`json parse failed - ${e.message}`);
    }
  }

  iframeReady.then(() => {
    globalThis.addEventListener('message', handleIframeMessage, false);

    // Initialize the authentication flow in the iframed document. You must set the
    // second argument (targetOrigin) of the message in order for it to be successfully
    // delivered.
    iframe.contentWindow.postMessage({"initAuth": true}, new URL(_URL).origin);
  });
  return true;
}
```

#### 4. Set it up from the service worker

Adapted (not in the official docs): remove the unused `getAuth` import, which collides with the `getAuth` function declared below, and declare the `creating` variable that the code uses. Also don't log the authentication result, log only the error code, make `getAuth` an `async` function so that a `sendMessage` failure reaches the caller, rethrow the error in `firebaseAuth` so that a failure isn't returned as a result, and reset `creating` in `finally` so that a failed document creation can be retried.

```javascript
const OFFSCREEN_DOCUMENT_PATH = '/offscreen.html';

// A global promise to avoid concurrency issues
let creating;

// Chrome only allows for a single offscreenDocument. This is a helper function
// that returns a boolean indicating if a document is already active.
async function hasDocument() {
  // Check all windows controlled by the service worker to see if one
  // of them is the offscreen document with the given path
  const matchedClients = await clients.matchAll();
  return matchedClients.some(
    (c) => c.url === chrome.runtime.getURL(OFFSCREEN_DOCUMENT_PATH)
  );
}

async function setupOffscreenDocument(path) {
  // If we do not have a document, we are already setup and can skip
  if (!(await hasDocument())) {
    // create offscreen document
    if (creating) {
      await creating;
    } else {
      creating = chrome.offscreen.createDocument({
        url: path,
        reasons: [
            chrome.offscreen.Reason.DOM_SCRAPING
        ],
        justification: 'authentication'
      });
      try {
        await creating;
      } finally {
        creating = null;
      }
    }
  }
}

async function closeOffscreenDocument() {
  if (!(await hasDocument())) {
    return;
  }
  await chrome.offscreen.closeDocument();
}

async function getAuth() {
  const auth = await chrome.runtime.sendMessage({
    type: 'firebase-auth',
    target: 'offscreen'
  });
  if (auth?.name === 'FirebaseError') {
    throw auth;
  }
  return auth;
}

async function firebaseAuth() {
  await setupOffscreenDocument(OFFSCREEN_DOCUMENT_PATH);

  const auth = await getAuth()
    .catch(err => {
      if (err.code === 'auth/operation-not-allowed') {
        console.error('You must enable an OAuth provider in the Firebase' +
                      ' console in order to use signInWithPopup. This sample' +
                      ' uses Google by default.');
      } else {
        console.error(err.code);
      }
      throw err;
    })
    .finally(closeOffscreenDocument)

  return auth;
}
```

Calling `firebaseAuth()` in the service worker creates the offscreen document, loads the site in the iframe, and proxies the result back. `firebaseAuth()` rejects when authentication fails, so call it inside `try`/`catch`.

## Options / Props

| Entry point | Use in |
| --- | --- |
| `firebase/auth/web-extension` | Extension code such as background scripts, service workers, and popup scripts |
| `firebase/auth` | Only inside the offscreen iframe, which runs in a standard web page context |

## Notes

- Source: https://firebase.google.com/docs/auth/web/chrome-extension (retrieved 2026-12-23)
- `CHROME_EXTENSION_ID` and `https://example.com/signInWithPopupExample` are placeholders.
- Enable every provider that you use in the Firebase console; `auth/operation-not-allowed` means none is enabled for the flow.
- The result posted to the extension contains user data and tokens. Don't post it to `*`. Don't log it either.
- Adapted: the official service worker sample logs the whole authentication result and error object; the result log is removed and only `err.code` is logged.
- Adapted: the official iframe script acts on any `message` event and replies to whatever origin embedded the page, and the offscreen script does not check the sender. Both now verify the origin and source.
- Adapted: the official offscreen script posts `initAuth` without waiting for the iframe to load, so the first request can be lost. The iframe page now sends `{iframeReady: true}` after registering its listener, and the offscreen script waits for it.
- Adapted: the official `getAuth` uses an `async` Promise executor, so a rejected `sendMessage` leaves the promise pending and the offscreen document is never closed. `getAuth` is now an `async` function that throws `FirebaseError`.
- Adapted: the official `firebaseAuth` handles the error in `.catch` without rethrowing, so a failed sign-in resolves like a successful one. It now rethrows after logging, and `.finally` still closes the offscreen document.
- Adapted: the official manifest is not valid JSON without the colon, and the official service worker script has a duplicate `getAuth` declaration and assigns the undeclared `creating` variable.

## Related

- [Google Sign-In](./web-google-signin.md)
- [Phone sign-in](./web-phone-auth.md)
- [Custom Auth dependencies](./web-custom-dependencies.md)
