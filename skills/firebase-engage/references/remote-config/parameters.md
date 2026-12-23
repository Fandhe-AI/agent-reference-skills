---
source: https://firebase.google.com/docs/remote-config/parameters
---

# Remote Config parameters and conditions

Parameters are key-value pairs, conditions are targeting rules that select conditional values; both live in client and server templates.

## Signature / Usage

Two conditions and a parameter with a default and a conditional value, as template JSON.

Adapted (not in the official docs): the excerpt keeps one of the two parameters, and the country code for the United Kingdom is `gb`. Snippet taken from https://firebase.google.com/docs/remote-config/automate-rc

```json
{
  "conditions": [{
    "name": "android_english",
    "expression": "device.os == 'android' && device.country in ['us', 'gb']",
    "tagColor": "BLUE"
  }, {
    "name": "tenPercent",
    "expression": "percent <= 10",
    "tagColor": "BROWN"
  }],
  "parameters": {
    "welcome_message": {
      "defaultValue": {
        "value": "Welcome to this sample app"
      },
      "conditionalValues": {
        "tenPercent": {
          "value": "Welcome to this new sample app"
        }
      },
      "description": "The sample app's welcome message"
    }
  }
}
```

## Options / Props

| Feature | Client templates | Server templates |
| --- | --- | --- |
| Environments | Apple, Android, web, Flutter, Unity, C++ apps | Cloud Run, Cloud Functions for Firebase, GKE, backend services |
| SDKs | Firebase client SDKs | Admin SDK (Node.js, Python, Go, Java) |
| Evaluation | Evaluated by the backend on fetch, cached on the device, activated by app code | Loaded into server memory, evaluated per request |
| Condition rules | App version, platform, language, country, Analytics audiences and user properties, random percentile, first open, custom signals | Random percentage, custom signals |
| Typical uses | Rollouts, promotions, themes, A/B Testing, personalization | AI prompts and models, server-side flags, rate limits, routing |

| Concept | Description |
| --- | --- |
| Parameter key | Up to 256 characters, starts with an underscore or an English letter, can include numbers |
| Parameter value | Stored as a string; the console can validate it as String, Boolean, Number, or JSON |
| Default value | In-app default in code, plus a template default in the backend |
| Rule | One criterion evaluated against client metadata or the request context |
| Condition | Named set of rules that must all be `true` |
| Conditional value | Used when its condition is `true`; if several are, the highest-priority condition wins |
| Parameter group | Visual and logical grouping. A parameter belongs to at most one group, keys stay unique, and SDK code does not change |

## Notes

- Do not store confidential data in parameter keys or values; end users can read the parameters available to their app instance.
- Every publish stores a new template version that you can compare and roll back to; see [Templates](./templates.md).
- Limits: 3,000 parameters, 2,000 conditions, and 1,000,000 characters across all values. This page says "per project" for parameters, while [Quotas and limits](./quotas-limits.md) says per template type.
- Official example correction: the source JSON uses `'uk'`, but `device.country` takes ISO 3166-1 alpha-2 codes, and the condition reference uses `'gb'`.
- Server template details: [Parameters and conditions in server templates](https://firebase.google.com/docs/remote-config/parameters/server).
- Source: https://firebase.google.com/docs/remote-config/parameters (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Client parameters and conditions](./parameters-client.md)
- [Condition reference](./condition-reference.md)
- [Server environments](./server.md)
- [Quotas and limits](./quotas-limits.md)
