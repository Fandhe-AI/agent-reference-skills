---
source: https://firebase.google.com/docs/remote-config/use-cases/limited-testing-group
---

# Limited testing group

Enable a feature only for internal testers, independent of the release cycle, by targeting a user property.

## Signature / Usage

Set the user property after a tester signs in.

Adapted (not in the official docs): the property of this use case replaces the one in the example. Snippet taken from https://firebase.google.com/docs/analytics/user-properties

```javascript
import { getAnalytics, setUserProperties } from "firebase/analytics";

const analytics = getAnalytics();
setUserProperties(analytics, { is_mydomain_employee: 'true' });
```

## Options / Props

| Step | What to do |
| --- | --- |
| 1 | At sign-in, check whether the user's email address belongs to your domain |
| 2 | If so, set the user property `is_mydomain_employee` to `true` |
| 3 | Create a condition on that user property and give the feature flag a conditional value |

## Notes

- For tests that follow the regular release cycle, use an alpha channel on Google Play or TestFlight instead.
- The property must be registered in Google Analytics before you can use it in a condition, and on web it can take several hours until it is available for targeting.
- This is targeting, not access control: the client sets the property. Protect internal data on the server.
- Source: https://firebase.google.com/docs/remote-config/use-cases/limited-testing-group (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Remote Config with Analytics](./config-analytics.md)
- [Client parameters and conditions](./parameters-client.md)
- [Use cases](./use-cases.md)
