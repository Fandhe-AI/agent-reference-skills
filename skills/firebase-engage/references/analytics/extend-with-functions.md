---
source: https://firebase.google.com/docs/analytics/extend-with-functions
---

# Extend Analytics with Cloud Functions

Run a 1st gen function when an Apple or Android app logs a conversion event.

## Signature / Usage

Adapted (not in the official docs): the v1 import is added, missing values are handled, and the call to the sample's own FCM helper is replaced by a log line.

```javascript
const functions = require("firebase-functions/v1");

exports.sendCouponOnPurchase = functions.analytics
  .event("in_app_purchase")
  .onLog((event) => {
    const user = event.user;
    const uid = user?.userId; // The user ID set via the setUserId API.
    if (!uid) {
      return null;
    }
    const purchaseValue = event.valueInUSD ?? 0; // Amount of the purchase in USD.
    const userLanguage = user.deviceInfo?.userDefaultLanguage; // The user language in language-country format.

    // For purchases above 500 USD, we send a coupon of higher value.
    functions.logger.info("Coupon", {highValue: purchaseValue > 500, userLanguage});
    return null;
  });
```

## Options / Props

| `AnalyticsEvent` field | Content |
| --- | --- |
| `name`, `params` | Event name and parameters |
| `valueInUSD` | Value in USD, optional |
| `reportingDate`, `logTime`, `previousLogTime` | Dates and times |
| `user` | `userId`, `userProperties`, `deviceInfo`, `geoInfo`, `appInfo`, `bundleInfo`; optional |

## Notes

- Web conversion events do not trigger functions. Mark the event as a conversion event under **Analytics > Events**.
- Analytics triggers exist only for 1st gen functions; `firebase-functions/v1` can be used next to 2nd gen functions in one codebase.
- `userId` is only set if the app calls `setUserId()`.
- Background functions can run more than once for one event. Make coupon delivery idempotent.
- Field names come from the `firebase-functions` 7.4.1 type definitions. The function was checked against them but not run. The full sample is [coupon-on-purchase](https://github.com/firebase/functions-samples/tree/main/Node-1st-gen/coupon-on-purchase).
- Source: https://firebase.google.com/docs/analytics/extend-with-functions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Measure ecommerce](./measure-ecommerce.md)
- [User ID](./userid.md)
