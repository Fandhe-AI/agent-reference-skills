---
source: https://firebase.google.com/docs/reference/rules/rules.timestamp
---

# Timestamp

Point in time in UTC with nanosecond accuracy (`Timestamp`) and the functions that create it (`timestamp.`).

## Signature / Usage

```
// Timestamp for 1984-01-02T00:00:00Z
timestamp.date(1984, 1, 2);
```

Snippet taken from https://firebase.google.com/docs/reference/rules/rules.firestore.Request

```
// Make sure that 'myServerTimestampField' was set using a
// server-side timestamp.
request.time == request.resource.data.myServerTimestampField
```

## Options / Props

### `timestamp` namespace

| Function | Returns | Description |
| --- | --- | --- |
| `timestamp.date(year, month, day)` | Timestamp | From integers |
| `timestamp.value(epochMillis)` | Timestamp | From milliseconds since the epoch |

### `Timestamp` type

| Method | Returns | Description |
| --- | --- | --- |
| `date()` | Timestamp | Year, month and day only |
| `time()` | Duration | Time portion |
| `year()`, `month()`, `day()` | Integer | Parts of the date |
| `dayOfWeek()` | Integer | 1 to 7 |
| `dayOfYear()` | Integer | 1 to 366 |
| `hours()`, `minutes()`, `seconds()`, `nanos()` | Integer | Parts of the time |
| `toMillis()` | Integer | Milliseconds since the epoch |

## Notes

- All values are in UTC.
- The type and the namespace have different pages in the official reference. They differ only in the case of the name, so they are one page here.
- Source: https://firebase.google.com/docs/reference/rules/rules.Timestamp (type, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rules.timestamp (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Duration](./duration.md)
- [cloud.firestore variables and functions](./firestore.md)
