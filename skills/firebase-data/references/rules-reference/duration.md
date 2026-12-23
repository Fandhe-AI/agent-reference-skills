---
source: https://firebase.google.com/docs/reference/rules/rules.duration_
---

# Duration

Time span with nanosecond accuracy (`Duration`) and the functions that create it (`duration.`).

## Signature / Usage

```
duration.value(1, 'w') // Create a duration for 1 week of time.
```

```
duration.abs(duration.value(-10, 's')) == duration.value(10, 's')
```

## Options / Props

### `duration` namespace

| Function | Returns | Description |
| --- | --- | --- |
| `duration.value(magnitude, unit)` | Duration | From an integer and a unit |
| `duration.time(hours, mins, secs, nanos)` | Duration | From four integers |
| `duration.abs(duration)` | Duration | Absolute value |

| Unit | Description |
| --- | --- |
| `w` | Weeks |
| `d` | Days |
| `h` | Hours |
| `m` | Minutes |
| `s` | Seconds |
| `ms` | Milliseconds |
| `ns` | Nanoseconds |

### `Duration` type

| Method | Returns | Range |
| --- | --- | --- |
| `seconds()` | Integer | -315,576,000,000 to +315,576,000,000 |
| `nanos()` | Integer | -999,999,999 to +999,999,999 |

## Notes

- The arguments must not be null.
- The type and the namespace have different pages in the official reference. They differ only in the case of the name, so they are one page here.
- Source: https://firebase.google.com/docs/reference/rules/rules.Duration (type, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rules.duration_ (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Timestamp](./timestamp.md)
