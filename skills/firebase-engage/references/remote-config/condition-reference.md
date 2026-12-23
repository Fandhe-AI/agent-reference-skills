---
source: https://firebase.google.com/docs/remote-config/condition-reference
---

# Remote Config condition expression reference

Elements and operators for the `expression` field of a condition in the REST API and Admin SDK.

## Signature / Usage

Audience:

```text
app.audiences.inAtLeastOne(['Audience 1', 'Audience 2'])
```

First open time, single bound and range:

```text
app.firstOpenTimestamp >= ('2022-10-31T14:37:47', 'America/Los_Angeles')
app.firstOpenTimestamp >= ('2022-11-01T00:00:00') && app.firstOpenTimestamp < ('2022-12-01T00:00:00')
```

Web operating system and browser:

```text
app.operatingSystemAndVersion.inOne([operatingSystemName('Macintosh') .version.==('10.15')])
app.browserAndVersion.inOne([browserName('Chrome').anyVersion])
```

Installation ID and country:

```text
app.firebaseInstallationId in ['eyJhbGciOiJFUzI1N_iIs5', 'eapzYQai_g8flVQyfKoGs7']
device.country in ['gb', 'us']
```

Language and fetch time.

Adapted (not in the official docs): the language tag for British English is `en-GB`, and the time condition uses the documented element name and operator.

```text
device.language in ['en-GB', 'en-US']
device.dateTime <= dateTime('2017-03-22T13:39:44')
```

Random percentage, with a seed, as a range, and both:

```text
percent('keyName') <= 10
percent between 20 and 60
percent('seedName') between 60 and 80
```

## Options / Props

A condition has three fields:

| Field | Description |
| --- | --- |
| `name` | Any name, up to 100 characters |
| `expression` | Expression that evaluates to `TRUE` or `FALSE` |
| `tagColor` | Optional console color: `BLUE`, `BROWN`, `CYAN`, `DEEP_ORANGE`, `GREEN`, `INDIGO`, `LIME`, `ORANGE`, `PINK`, `PURPLE`, `TEAL` |

Elements:

| Element | Based on | Operators |
| --- | --- | --- |
| `app.id` | Firebase App ID | `==` |
| `app.version` | Version number: `versionName` (Android), `CFBundleShortVersionString` (Apple) | `<`, `<=`, `==`, `!=`, `>=`, `>`, `.contains`, `.notContains`, `.exactlyMatches`, `.matches` |
| `app.build` | Build number (Apple and Android only) | Same as `app.version` |
| `app.audiences` | Analytics audiences | `.inAtLeastOne`, `.notInAtLeastOne`, `.inAll`, `.notInAll` |
| `app.firstOpenTimestamp` | Analytics `first_open` event | `<=`, `>` |
| `app.userProperty` | Analytics user property | Same as `app.version` |
| `app.operatingSystemAndVersion` | Operating system and version (web only) | `.inOne` |
| `app.browserAndVersion` | Browser and version (web only) | `.inOne` |
| `app.firebaseInstallationId` | Installation IDs | `in` |
| `app.customSignal` | Custom signal | Same as `app.version` |
| `version(app.customSignal)` | Custom signal compared as a semantic version | `<`, `<=`, `==`, `!=`, `>=`, `>` |
| `device.country` | ISO 3166-1 alpha-2 country code | `in` |
| `device.dateTime` | Time of the last fetch | `<=`, `>` |
| `device.language` | IETF language tag such as `pt-BR` | `in` |
| `device.os` | Operating system (Apple or Android) | `==`, `!=` |
| `percent` | Random percentile of the instance | `<=`, `>`, `between` |

Operators:

| Operator | Returns `TRUE` if |
| --- | --- |
| `.contains([...])` | Any target is a substring of the actual value |
| `.notContains([...])` | No target is a substring of the actual value |
| `.exactlyMatches([...])` | The actual value equals any target (case-sensitive) |
| `.matches([...])` | Any RE2 regular expression matches the value or part of it; anchor with `^` and `$` |
| `.inAtLeastOne([...])` | The user is in at least one listed audience |
| `.notInAtLeastOne([...])` | The user is not in at least one listed audience |
| `.inAll([...])` | The user is in every listed audience |
| `.notInAll([...])` | The user is in none of the listed audiences |
| `.inOne([...])` | The value matches any listed target |

## Notes

- Join elements with `&&`, with a space before and after it.
- Dates use ISO format with an optional time zone, for example `dateTime('2017-03-22T13:39:44', 'America/Los_Angeles')`. For `app.firstOpenTimestamp`, GMT applies if no zone is given.
- Numeric comparison of `app.version` supports only numeric versions such as `1.2.3`. Use `.matches` or `.contains` for suffixes such as `-beta`.
- The country comes from the request IP address, or from Analytics if its data is shared with Firebase.
- `percent` without a seed uses the default seed. A different seed selects a new random group.
- Official text corrections: for `app.build` and `app.version` the page says that `.notContains([123, 456])` is `TRUE` for 123 and 492 but `FALSE` for 999, which contradicts its own definition (123 gives `FALSE`; 492 and 999 give `TRUE`). For `app.customSignal` it describes `.notContains` with the text of `.contains`. It uses `'en-UK'` and names `UK` as a country code; the codes are `en-GB` and `GB`.
- The page lists only `<=` and `>` for `app.firstOpenTimestamp`, but its examples use `>=` and `<`. Validate such a template before publishing it.
- The condition name limit is 100 characters here and 256 characters in [Quotas and limits](./quotas-limits.md).
- Source: https://firebase.google.com/docs/remote-config/condition-reference (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Client parameters and conditions](./parameters-client.md)
- [Modify templates programmatically](./automate-rc.md)
- [Remote Config with Analytics](./config-analytics.md)
