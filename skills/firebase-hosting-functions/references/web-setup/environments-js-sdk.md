---
source: https://firebase.google.com/docs/web/environments-js-sdk
---

# Supported environments

Browsers and other runtimes that the JavaScript SDK supports, scripts to allow in a Content Security Policy, and polyfills.

## Signature / Usage

### Content Security Policy with Trusted Types

```text
Content-Security-Policy: require-trusted-types-for 'script'; trusted-types firebase-js-sdk-policy
```

This example only turns on Trusted Types; it does not list which scripts may load. If your policy also has `script-src`, allow the scripts in the table below.

### Cloud Storage uploads in React Native

To upload a base64 string, add `atob`:

```bash
npm install base-64
```

```javascript
import { decode } from 'base-64';

if(typeof atob === 'undefined') {
  global.atob = decode;
}
```

## Options / Props

### Runtimes other than browsers

| Product | React Native | Node.js 18+ | Chrome extension | Cordova |
| --- | --- | --- | --- | --- |
| AI Logic, Cloud Functions, Realtime Database | Yes | Yes | Yes | Yes |
| Authentication (*) | Yes | Yes | Yes | Yes |
| Cloud Firestore | Without persistence | Without persistence | Yes | Yes |
| Cloud Storage | Without uploads | Yes | Yes | Yes |
| SQL Connect | Yes | Yes | No | No |
| App Check | Custom provider | Custom provider | No | No |
| Cloud Messaging | No | No | Yes | No |
| Remote Config | No | No | Yes | Yes |
| Analytics, Crashlytics, Installations, Performance Monitoring | No | No | No | No |

### Scripts that products load

| Product | URL |
| --- | --- |
| Analytics | `https://www.googletagmanager.com/gtag/js` |
| App Check with reCAPTCHA v3 | `https://www.google.com/recaptcha/api.js` |
| App Check with reCAPTCHA Enterprise | `https://www.google.com/recaptcha/enterprise.js` |
| Authentication, popup and redirect | `https://apis.google.com/js/api.js` |
| Authentication, phone | `https://www.google.com/recaptcha/api.js` |
| Authentication with reCAPTCHA Enterprise | `https://www.google.com/recaptcha/enterprise.js` |

## Notes

- (*) Phone sign-in and OAuth with a popup or redirect do not work outside browsers.
- Current Edge, Firefox, Chrome, and Safari support all products. Exceptions: Firestore persistence in Edge, and Cloud Messaging in mobile Edge.
- If the Trusted Types policy `firebase-js-sdk-policy` is not allowed, these products cannot load their scripts, and the console shows an error that names the policy.
- If the page loads more than one copy of the SDK, also add `'allow-duplicates'` to `trusted-types`.
- For old browsers, let `@babel/preset-env` add polyfills. Importing all of `core-js` makes the page larger.
- Source: https://firebase.google.com/docs/web/environments-js-sdk (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Setup](./setup.md)
- [Best practices and troubleshooting](./best-practices.md)
