---
source: https://firebase.google.com/docs/remote-config/parameters/server
---

# Parameters and conditions in server templates

How server templates (Preview) resolve parameter values, and the two condition types they support.

## Signature / Usage

Pass a randomization ID and custom signals when you evaluate the template. Snippet taken from https://firebase.google.com/docs/remote-config/server

```javascript
// Add template parameters to `config`. Evaluates the
// template and returns the parameter value assigned to
// the group assigned to the {randomizationId} and version.
const config = template.evaluate({
  randomizationId: "2ac93c28-c459-4760-963d-a3974ec26c04",
  version: "1.0",
  platform: "Android"
});
```

## Options / Props

| Condition type | Operators | Notes |
| --- | --- | --- |
| User in random percentage | Slider, down to 0.0001% | Persistent per randomization ID and seed. A seed has 1 to 32 characters: alphanumeric, dots, hyphens, underscores |
| Custom signal, text | exactly matches, contains, does not contain, contains regex | Case-sensitive; several values possible; regular expressions in RE2 format, anchored with `^` and `$` |
| Custom signal, numbers | <, <=, =, !=, >, >= | Up to 10 digits on each side of the decimal point |
| Custom signal, versions | <, <=, =, !=, >, >= | For example `2.1.0` |

| Priority | Value used during evaluation |
| --- | --- |
| 1 | Conditional value of the topmost condition that is `true` |
| 2 | Default value of the template |
| 3 | No template value, if the parameter does not exist or is set to "Use in-app default"; the default from your server code applies |

## Notes

- Needs `firebase-admin` 12.1.0 or later; custom signals need 12.5.0 or later. The feature is in Preview: no SLA or deprecation policy applies.
- The server downloads the complete template and evaluates it for each request.
- Example: add the parameters `prompt` and `model_name`, create a custom signal condition on `platform` for each target platform, and pass `platform` in the context.
- A rule without a value, for example because the signal was not passed, is `false`.
- Data types, parameter groups, condition order, search, limits, and the IPv6 restriction work as in client templates; see [Client parameters and conditions](./parameters-client.md).
- The Admin SDK for Node.js 14.7.0 tests regular expressions with the JavaScript `RegExp` engine, so keep to syntax that RE2 and JavaScript share.
- Source: https://firebase.google.com/docs/remote-config/parameters/server (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Server environments](./server.md)
- [Manage server templates](./templates-server.md)
- [Client parameters and conditions](./parameters-client.md)
