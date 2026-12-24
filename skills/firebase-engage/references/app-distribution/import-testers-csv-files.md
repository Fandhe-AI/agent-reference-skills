---
source: https://firebase.google.com/docs/app-distribution/import-testers-csv-files
---

# Import testers from CSV files

Add many testers to a group with one file.

## Signature / Usage

```text
ali@example.com
bri@example.com,This is Ignored,This also
cal@example.com,Cal Nguyen (ignored)
```

## Options / Props

| Column | Content |
| --- | --- |
| First | Email address |
| Others | Ignored |

## Notes

- Create a group first, then upload the file in the **Testers & Groups** tab of the App Distribution page.
- By default a group can have at most 200 testers; the console can request a higher limit at no cost.
- The file contains personal data. Do not commit it to a repository.
- Source: https://firebase.google.com/docs/app-distribution/import-testers-csv-files (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Add and remove testers](./add-remove-testers.md)
