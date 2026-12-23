---
source: https://firebase.google.com/docs/ab-testing/abtest-inappmessaging
---

# In-App Messaging experiments

Test variants of one in-app message on Android and Apple apps.

## Signature / Usage

The console identifies a test device by its installation auth token. The official page has this web variant next to the mobile ones.

Adapted (not in the official docs): the result of `getToken()` is awaited because it returns a promise, the app is initialized, and the token is refreshed as in the mobile examples.

```javascript
import { initializeApp } from "firebase/app";
import { getInstallations, getToken } from "firebase/installations";

const firebaseConfig = {
  // ...
};

const app = initializeApp(firebaseConfig);
const installations = getInstallations(app);
const installationAuthToken = await getToken(installations, /* forceRefresh */ true);
```

## Options / Props

| Step in the console | Choice |
| --- | --- |
| Start | **A/B Testing > Create experiment > In-App Messaging**, or **Messaging > In-App Messaging > New experiment** |
| Targeting | App, version, audience, user property, country, language, first open, last engagement |
| Percentage of target users | 0.01 to 100% |
| Variants | Baseline message and variants; **Compare variants** shows them side by side |
| Goals | Goal metric and other metrics |
| Scheduling | Start and end date, and triggers for all variants |

## Notes

- In-App Messaging has no web SDK, so the web code does not make a browser a target of these experiments. For web experiments use [Remote Config](./abtest-config.md), which selects test devices by installation ID.
- The token is a credential of the installation. Do not write it to shared logs.
- Add the test device with **Manage test devices** in the menu of a draft experiment.
- Data after at least 7 days indicates a leader. **Roll out variant** then creates a normal campaign from it.
- The code was checked against the `@firebase/installations` 0.6.25 types but not run. The top-level `await` needs an ES module.
- Source: https://firebase.google.com/docs/ab-testing/abtest-inappmessaging (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Overview](./overview.md)
- [In-App Messaging](../in-app-messaging/overview.md)
