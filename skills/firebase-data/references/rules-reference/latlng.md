---
source: https://firebase.google.com/docs/reference/rules/rules.latlng
---

# LatLng

Geographic point (`LatLng`) and the function that creates it (`latlng.`).

## Signature / Usage

```
latlng.value(45.0, 90.0)
```

## Options / Props

| Member | Returns | Description |
| --- | --- | --- |
| `latlng.value(lat, lng)` | LatLng | From two floats |
| `distance(other)` | Float | Distance in meters |
| `latitude()` | Float | -90.0 to 90.0 |
| `longitude()` | Float | -180.0 to 180.0 |

## Notes

- In a rule, the type name is `latlng` (`value is latlng`).
- The type and the namespace have different pages in the official reference. They differ only in the case of the name, so they are one page here.
- Source: https://firebase.google.com/docs/reference/rules/rules.LatLng (type, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/rules/rules.latlng (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Data validation](../rules/data-validation.md)
