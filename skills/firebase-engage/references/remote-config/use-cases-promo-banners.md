---
source: https://firebase.google.com/docs/remote-config/use-cases/promo-banners
---

# Platform and locale-specific promotional banners

Show a promotional splash page whose image depends on platform, locale, and time.

## Signature / Usage

Condition on the device language.

Adapted (not in the official docs): the language tag for British English is `en-GB`. Snippet taken from https://firebase.google.com/docs/remote-config/condition-reference

```text
device.language in ['en-GB', 'en-US']
```

## Options / Props

| Element | Description |
| --- | --- |
| `promo_splash_graphic` | Parameter whose value is the URL of a static image, hosted for example in Cloud Storage |
| Conditional values | Different URLs for platforms and for the most important locales |
| Date/Time condition | Starts or ends the promotion at a specific time |

## Notes

- With a real-time listener the app fetches the change soon after publishing, and you activate it when it suits the UI.
- The backend APIs can change the values from a scheduled job; see [Modify templates programmatically](./automate-rc.md).
- A time condition is evaluated when the app fetches, so a cached value can stay active after the end time. This follows from the definition of `device.dateTime` as the time of the last fetch.
- Source: https://firebase.google.com/docs/remote-config/use-cases/promo-banners (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Condition reference](./condition-reference.md)
- [Real-time updates on web](./web-real-time.md)
- [Use cases](./use-cases.md)
