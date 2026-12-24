---
source: https://firebase.google.com/docs/remote-config/parameters/client
---

# Parameters and conditions in client templates

How client templates resolve parameter values, and the rule types available for conditions.

## Signature / Usage

Create a parameter group with the REST API: get the template, add `parameterGroups`, and publish the whole template with an HTTP PUT.

Adapted (not in the official docs): the elided `version` object is left out so that the excerpt is valid JSON.

```json
{
  "parameters": {},
  "parameterGroups": {
    "new menu": {
      "description": "New Menu",
      "parameters": {
        "pumpkin_spice_season": {
          "defaultValue": {
            "value": "true"
          },
          "description": "Whether it's pumpkin spice season."
        }
      }
    }
  }
}
```

Set custom signals on web before fetching.

Adapted (not in the official docs): the import is added, the `remoteConfig` instance is passed, and the promise is awaited. Snippet taken from https://firebase.google.com/docs/remote-config/web/get-started

```javascript
import { setCustomSignals } from "firebase/remote-config";

let customSignals = {
  "city": "Tokyo",
  "preferred_event_category": "sports"
};

await setCustomSignals(remoteConfig, customSignals);
```

## Options / Props

Value priority:

| Step | In the backend, on fetch | In the app, on `get` |
| --- | --- | --- |
| 1 | Conditional value of the topmost condition that is `true` | Fetched and activated value (persistent) |
| 2 | Template default value | In-app default value |
| 3 | No value, if the parameter does not exist or is set to "Use in-app default" | Static value, such as `0`, `false`, or an empty string |

Rule types in the console:

| Rule type | Operators | Notes |
| --- | --- | --- |
| App | == | App ID: bundle ID (Apple) or package name (Android) |
| App version | String: exactly matches, contains, does not contain, contains regular expression. Numeric: <, <=, =, !=, >, >= | Android and Apple; needs an App ID rule. Numeric operators support only versions such as `1.2.3`, without `-beta` or `-rc` suffixes |
| Build number | Same as app version | Apple and Android only; needs an App ID rule |
| Platform | == | iOS, Android, Web |
| Operating system | == | Web apps; needs an App ID rule for a web app |
| Browser | == | Web apps; needs an App ID rule for a web app |
| Device category | is, is not | `mobile`; web apps only |
| Languages | is in | One or more device languages |
| Country/Region | is in | From the request IP address, or from Analytics if its data is shared with Firebase |
| User audience(s) | Includes at least one | Needs an App ID rule. A user can match late, because Analytics must first add them to the audience |
| User property | String and numeric operators | The client sets only strings; numeric operators convert them. Automatically collected user properties are not available |
| User in random percentage | Slider 0-100 (REST: `<=`, `>`, `between`) | Persistent per app instance and seed |
| Imported segment | is in | Needs [imported segments](https://firebase.google.com/docs/projects/import-segments) |
| Date/Time | Before, After | Device time zone or a specified one, compared with the fetch time |
| First open | Before, After | Needs the Analytics SDK, enabled during the first open. JavaScript SDK 12.8.0 or later |
| Installation ID | is in | Up to 50 IDs |
| User exists | none | All users of all apps in the project |
| Custom signal | String, numeric, and version operators | Web signals are strings or numbers |

Custom signal limits:

| Item | Limit |
| --- | --- |
| Signals per app instance | 100; setting a signal to `null` unsets it |
| Signal name | 250 characters |
| Signal value | 500 characters, 250 with regular expressions |

## Notes

- All rules of a condition must be `true`. A rule without a value, for example because no signal was sent, is `false`.
- Experiments, rollouts, and personalizations are evaluated in the same top-to-bottom condition order as other conditional values. If the instance is not exposed, is in a rollout's control group, or is in an experiment variant with no change, evaluation continues with lower-priority conditions.
- Console: Remote Config, Conditions page to add, edit, reorder, or delete conditions, then Publish changes. Deleting a condition also removes the conditional values that use it.
- Data types (`String`, `Boolean`, `Number`, `JSON`) are validated before a template update but do not change what the SDK returns; use the matching getter. The page calls the REST field `value_type`; the REST definition (revision 20261215) names it `valueType`.
- String comparisons are case-sensitive. Regular expressions use RE2 and match all or part of the value; use `^` and `$` to anchor them.
- Percentages: use the same seed to address the same users across conditions, for example 0-5% and 5-10% for two non-overlapping groups, or different seeds to reshuffle. A seed has 1 to 32 characters: alphanumeric, dots, hyphens, underscores.
- Exceeding a custom signal limit prevents all signals of that call from being set. In `@firebase/remote-config` 0.10.1 the web SDK logs an error and the promise still resolves.
- Custom signals need JavaScript SDK 11.2.0 or later.
- Parameter group names have up to 256 characters. Update REST clients to handle groups if you also use the console.
- Limited IPv6 support: with IP-based access policies the console may not load data and clients may get `PERMISSION_DENIED`. Use IPv4 or allow the Firebase IP ranges.
- The console shows a fetch percentage per conditional value (last 24 hours), search over keys, values, and conditions, and who last changed a parameter or condition.
- Omitted: platform-specific columns for Apple, Android, and Flutter SDK versions.
- Source: https://firebase.google.com/docs/remote-config/parameters/client (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Parameters overview](./parameters.md)
- [Condition reference](./condition-reference.md)
- [Remote Config with Analytics](./config-analytics.md)
- [Modify templates programmatically](./automate-rc.md)
