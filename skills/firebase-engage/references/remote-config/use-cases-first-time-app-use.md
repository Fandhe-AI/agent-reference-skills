---
source: https://firebase.google.com/docs/remote-config/use-cases/first-time-app-use
---

# Custom experience by first open time

Offer onboarding flows or rewards depending on when a user first opened the app.

## Signature / Usage

JSON value of the `extra_coins_splash` parameter for new users:

```json
{"banner_text": "Welcome! Enjoy some extra coins!", "bonus_coins": 15, "max_display_retries": 2}
```

Value for users who joined in July.

Adapted (not in the official docs): a trailing colon that makes the JSON invalid is removed.

```json
{"banner_text": "Thanks for being a loyal user!", "bonus_coins": 30, "max_display_retries": 2}
```

## Options / Props

| Conditional value | First open rule |
| --- | --- |
| New users | A specific app, First open after a date and time in the future |
| Existing user group | First open between July 1 and August 1 |

## Notes

- Use the in-app default as the parameter default. Both groups receive their values with the next fetch after publishing.
- Other uses: a different onboarding flow for new users, or features shown only to users who joined after a date.
- First open targeting needs Google Analytics, enabled during the first open; see [Remote Config with Analytics](./config-analytics.md).
- The official page calls the parameter both `extra_coin_splash` and `extra_coins_splash`; use one name.
- Next steps: compare banner messages and bonus amounts with A/B Testing or [personalization](./personalization.md).
- Source: https://firebase.google.com/docs/remote-config/use-cases/first-time-app-use (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Condition reference](./condition-reference.md)
- [JSON configurations](./use-cases-json-configurations.md)
- [Use cases](./use-cases.md)
