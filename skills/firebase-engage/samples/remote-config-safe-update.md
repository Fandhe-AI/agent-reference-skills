---
source: https://firebase.google.com/docs/ab-testing/faq-and-troubleshooting
---

# Update a Remote Config template safely

Change conditional values of one parameter from Node.js without stopping experiments, rollouts, or personalizations.

## Signature / Usage

Adapted (not in the official docs): the check from the official Kotlin example is translated to Node.js and combined with the get, validate, and publish calls of the Admin SDK guide.

```javascript
const { initializeApp } = require('firebase-admin/app');
const { getRemoteConfig } = require('firebase-admin/remote-config');

initializeApp();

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

async function updateParameter(name, updatesByCondition) {
  const config = getRemoteConfig();
  // Always start from the active template
  const template = await config.getTemplate();

  const parameter = template.parameters[name];
  if (!parameter) {
    throw new Error(`Parameter ${name} does not exist`);
  }
  for (const conditionName of Object.keys(updatesByCondition)) {
    if (!template.conditions.some((condition) => condition.name === conditionName)) {
      throw new Error(`Condition ${conditionName} does not exist`);
    }
  }
  updateConditionalValues(parameter, updatesByCondition);

  // Rejects if the template is invalid
  await config.validateTemplate(template);
  // Rejects if someone else published in the meantime
  const updated = await config.publishTemplate(template);
  console.log('Published version', updated.version?.versionNumber);
}

updateParameter('welcome_message', { tenPercent: 'Welcome to this new sample app' })
  .catch((error) => {
    console.error(error);
    process.exitCode = 1;
  });
```

## Notes

- Publishing reaches apps immediately. Try the script in a test project first.
- Do not pass `{ force: true }` to `publishTemplate()`. It skips the ETag check and can overwrite an experiment that was started in the meantime. After a version conflict, run the script again.
- `firebase-admin` 13.9.0 or later is needed; older versions drop `experimentValue` when reading the template.
- `template.parameters` contains only parameters outside of groups. For grouped ones use `template.parameterGroups[group].parameters`.
- The script was checked against the `firebase-admin` 14.7.0 types but not run.
- Source: https://firebase.google.com/docs/ab-testing/faq-and-troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/remote-config/automate-rc (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Automate Remote Config](../references/remote-config/automate-rc.md)
- [Remote Config experiments](../references/ab-testing/abtest-config.md)
