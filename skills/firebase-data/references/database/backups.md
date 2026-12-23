---
source: https://firebase.google.com/docs/database/backups
---

# Backups, import and export

The Blaze plan offers automatic daily backups of data and Security Rules to a Cloud Storage bucket. The console imports and exports JSON by hand.

## Signature / Usage

### Automatic backups

In the console, open **Databases & Storage** > **Realtime Database** > **Backups** and follow the setup. You can also start a manual backup there, for example before changing code.

### Restore

Download the file and decompress it if needed:

```bash
gunzip <DATABASE_NAME>.json.gz  # Will unzip to <DATABASE_NAME>.json
```

Then use **Import JSON** on the **Data** tab, or send the file:

Adapted (not in the official docs): the credential is an OAuth2 access token in the `Authorization` header instead of a database secret in the URL.

```bash
curl -H "Authorization: Bearer <ACCESS_TOKEN>" 'https://<DATABASE_NAME>.firebaseio.com/.json?print=silent' -X PUT -d @<DATABASE_NAME>.json
```

### Import and export in the console

1. On the **Data** tab, select a node.
2. Choose **Export JSON** to download the node and all its children, or **Import JSON** and select a file.

## Options / Props

| File | Name |
| --- | --- |
| Data | `YYYY-MM-DDTHH:MM:SSZ_<DATABASE_NAME>_data.json` |
| Rules | `YYYY-MM-DDTHH:MM:SSZ_<DATABASE_NAME>_rules.json` |

| Setting | Effect |
| --- | --- |
| Gzip (default) | Adds `.gz`; files may shrink to a third |
| 30-day lifecycle | Deletes **every** file in the bucket after 30 days, including files you put there |

## Notes

- **The restore request replaces the whole database.** Data written since the backup is lost. Make a new backup first and check the database name.
- Outside `us-central1` the host is `<DATABASE_NAME>.<REGION>.firebasedatabase.app`.
- One write is limited to 256 MB over REST. For a very large database, contact Firebase Support.
- Setup creates a bucket and gives Firebase `WRITER` permission on it. Do not store other data there.
- The backup hour is assigned by Firebase and does not change when you start a manual backup.
- The feature is free, but Cloud Storage charges for the files.
- Data exports contain user data. Restrict access to the bucket and to downloaded files.
- Source: https://firebase.google.com/docs/database/manage-data-console (import and export, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/rest/auth (`Authorization` header, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/usage/limits (write size, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/locations (URL format, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/backups (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Authenticate REST requests](./rest-auth.md)
- [Limits](./usage-limits.md)
