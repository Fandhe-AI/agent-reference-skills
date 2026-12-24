---
source: https://firebase.google.com/docs/analytics/web/user-properties
---

# User properties on web

Describe segments of your users, for example by language preference, with `setUserProperties()`.

## Signature / Usage

```javascript
import { getAnalytics, setUserProperties } from "firebase/analytics";

const analytics = getAnalytics();
setUserProperties(analytics, { favorite_food: 'apples' });
```

## Options / Props

| Limit | Value |
| --- | --- |
| Properties per project | 25 |
| Names | Case-sensitive |
| Reserved names | `Age`, `Gender`, `Interest` |

## Notes

- Create a custom definition under **Analytics > Custom Definitions** first; then set the property in the app.
- After registration it can take several hours until reports include the property.
- The official text calls the method `setUserProperty()`. The web SDK only has `setUserProperties()`, as in the example.
- Do not store personally identifiable information in user properties.
- Source: https://firebase.google.com/docs/analytics/web/user-properties (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [User ID](./userid.md)
- [Log events](./web-events.md)
