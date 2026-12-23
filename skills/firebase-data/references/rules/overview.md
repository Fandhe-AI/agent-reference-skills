---
source: https://firebase.google.com/docs/rules
---

# Firebase Security Rules

Security Rules stand between your data and malicious users for Cloud Firestore, Realtime Database and Cloud Storage. They live outside the app, so client bugs cannot change what is enforced.

## Signature / Usage

Cloud Firestore and Cloud Storage use `match` and `allow` statements:

```
service <<name>> {
  // Match the resource path.
  match <<path>> {
    // Allow the request if the following conditions are true.
    allow <<methods>> : if <<condition>>
  }
}
```

Realtime Database rules are JSON:

```json
{
  "rules": {
    "<<path>>": {
    // Allow the request if the condition for each method is true.
      ".read": <<condition>>,
      ".write": <<condition>>
    }
  }
}
```

## Options / Props

| Aspect | Description |
| --- | --- |
| Flexibility | Custom rules that follow your app's structure and can use your own data to authorize access |
| Granularity | As broad or as narrow as needed |
| Independent security | Defined in the console or with the Firebase CLI, so clients do not enforce security |

| Step | Action |
| --- | --- |
| Integrate | Set up the product SDKs |
| Write | Write rules for each product the app uses |
| Test | Use the emulators before production |
| Deploy | Use the Firebase console or the Firebase CLI |

## Notes

- Rules are applied as `OR` statements, not `AND`. If several rules match a path and any condition grants access, access is granted, so a broad rule cannot be narrowed by a more specific one. Keep matched paths from overlapping; overlaps are reported as compiler warnings.
- You must define rules for each Firebase product you use.
- Cloud Firestore and Cloud Storage rules build on the Common Expression Language (CEL); Realtime Database rules use a JavaScript-like syntax in a JSON document.
- The Admin SDKs bypass Security Rules; server access is controlled with IAM.
- The Realtime Database rules examples keep the `//` comments as the official page writes them. They are rules files, not strict JSON, so a JSON parser rejects them.
- Source: https://firebase.google.com/docs/rules (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Rules language](./rules-language.md)
- [Rules behavior](./rules-behavior.md)
- [Get started](./get-started.md)
