---
source: https://firebase.google.com/docs/remote-config/use-cases/json-configurations
---

# JSON configurations

Group the settings of a complex entity, such as a login system, in one JSON parameter.

## Signature / Usage

Example of a JSON parameter value. Snippet taken from https://firebase.google.com/docs/remote-config/use-cases/first-time-app-use

```json
{"banner_text": "Welcome! Enjoy some extra coins!", "bonus_coins": 15, "max_display_retries": 2}
```

## Options / Props

| Approach | Effect |
| --- | --- |
| One parameter per value | Tedious to configure, hard to understand and maintain |
| One JSON parameter, for example `login` | Related values are edited and published together |

## Notes

- The console has a JSON validator and formatter: click the `{}` icon while editing the parameter.
- The SDK returns the value as a string. Read it with `getValue(remoteConfig, key).asString()`, parse it with `JSON.parse()`, and handle a parse error.
- Source: https://firebase.google.com/docs/remote-config/use-cases/json-configurations (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Parameters and conditions](./parameters.md)
- [First-time app use](./use-cases-first-time-app-use.md)
- [Use cases](./use-cases.md)
