---
source: https://firebase.google.com/docs/remote-config/use-cases
---

# Remote Config use cases

Common ways to use Remote Config parameters and conditions.

## Signature / Usage

Every use case reads a parameter in the app and changes its value or conditions in the template.

Adapted (not in the official docs): the misspelled key is corrected. Snippet taken from https://firebase.google.com/docs/remote-config/web/get-started

```javascript
import { getValue } from "firebase/remote-config";

const val = getValue(remoteConfig, "welcome_message");
```

## Options / Props

| Use case | Description |
| --- | --- |
| [Percentage rollouts](./use-cases-percentage-rollouts.md) | Release a feature to a random subset of users first |
| [Promotional banners](./use-cases-promo-banners.md) | Banners by platform, locale, and time |
| [First-time app use](./use-cases-first-time-app-use.md) | Onboarding or rewards based on the first open time |
| [Limited testing groups](./use-cases-limited-testing-group.md) | Test a feature with internal users through a user property |
| [JSON configurations](./use-cases-json-configurations.md) | Group related settings in one JSON parameter |
| [Slack or email updates](./use-cases-slack-email-updates.md) | Notify the team when a template is published |
| [Minimum app version](./use-cases-minimum-version.md) | Prompt for or require an app update |

## Notes

- Source: https://firebase.google.com/docs/remote-config/use-cases (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Overview](./overview.md)
- [Rollouts](./rollouts.md)
- [Personalization use cases](./personalization-use-cases.md)
