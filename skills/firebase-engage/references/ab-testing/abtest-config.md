---
source: https://firebase.google.com/docs/ab-testing/abtest-config
---

# Remote Config experiments

Test parameter values on web, Android, and Apple apps, and keep deployments from stopping running experiments.

## Signature / Usage

List and inspect experiments. Snippet taken from https://firebase.google.com/docs/remote-config/automate-rc

```bash
firebase remoteconfig:experiments:list
```

```bash
firebase remoteconfig:experiments:get exp_promo_discount_2026
```

Change conditional values from a script without overwriting values that Firebase manages.

Adapted (not in the official docs): the official Kotlin function for the Admin SDK for Java is translated to the Admin SDK for Node.js.

```javascript
function updateConditionalValues(parameter, updatesByCondition) {
  const conditionalValues = (parameter.conditionalValues ??= {});
  for (const [conditionName, newValue] of Object.entries(updatesByCondition)) {
    const existingValue = conditionalValues[conditionName];
    if (
      existingValue &&
      ('experimentValue' in existingValue ||
        'personalizationValue' in existingValue ||
        'rolloutValue' in existingValue)
    ) {
      console.log(`Skipping Firebase-managed value for condition=${conditionName}`);
      continue;
    }
    conditionalValues[conditionName] = { value: newValue };
  }
}
```

## Options / Props

| Step in the console | Choice |
| --- | --- |
| Start | **Remote Config > Parameters > Create experiment**; the parameter must exist |
| Variants | Baseline plus at least one variant; weights cannot be changed after the start |
| Targeting | Reuse a condition, which is then locked, or create one |
| Exposure | 0 to 100% of the targeted users |
| Activation event | Limits the measurement, not the delivery; not supported on web |
| Goals | One primary metric and up to five others |
| Publish | The experiment is staged until **Publish changes** |

| Web condition | Note |
| --- | --- |
| Operating system, Browser, Device category | Need an **App ID** rule for a web app |
| Installation ID | Up to 50 IDs; use it for internal test devices |
| Custom signal | Client-side key-value signals |

| SDK | Minimum version | Real-time updates |
| --- | --- | --- |
| JavaScript | 12.8.0 | 12.15.0 |
| Android | 17.1.1 | 34.13.0 (BoM) |
| Apple | 4.5.0 | 12.13.0 |

## Notes

- On web the installation ID is stored in IndexedDB. Another browser, a private window, or cleared storage makes a new user, who can get another variant.
- Conditions are evaluated from top to bottom, and the first match wins. Put the experiment condition above broader ones.
- Experiments are part of the client template. A REST or Admin SDK update without `experimentValue` stops the experiment. Fetch the latest template, merge, then publish. The Admin SDK for Node.js keeps the field from version 13.9.0.
- Rolling back to a template without the experiment stops it. A stopped or expired experiment cannot be restarted, only duplicated.
- Stopping needs a publish. Remove an expired experiment from the parameter by hand, also after rolling out a variant; otherwise the parameter cannot be used for a new experiment.
- **Manage test devices** and the old **Drafts** tab no longer apply to Remote Config experiments. Target installation IDs instead.
- `app_install`, `app_remove`, and `app_update` cannot be activation events. The activation event must not be a metric of the same experiment.
- The page says that Crashlytics does not support web apps, so **Crash-free users** is not a goal for them. The Crashlytics docs describe a web preview; see the `crashlytics` category.
- The function was checked against the `firebase-admin` 14.7.0 types but not run.
- Source: https://firebase.google.com/docs/ab-testing/abtest-config (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/ab-testing/faq-and-troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Overview](./overview.md)
- [Automate Remote Config](../remote-config/automate-rc.md)
- [Rollouts](../remote-config/rollouts.md)
