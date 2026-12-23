# Auto Backup for Apps

Automatically backs up an app's shared preferences, internal storage files, and databases to the user's Google Drive (25 MB free quota, most-recent copy only) so data survives reinstall or device transfer, without writing a custom `BackupAgent`.

## Signature / Usage

```xml
<!-- AndroidManifest.xml -->
<application
    android:allowBackup="true"
    android:dataExtractionRules="@xml/data_extraction_rules"
    android:fullBackupContent="@xml/backup_rules">
    ...
</application>
```

```xml
<!-- res/xml/data_extraction_rules.xml (API 31+, Android 12+) -->
<data-extraction-rules>
    <cloud-backup>
        <include domain="sharedpref" path="."/>
        <exclude domain="sharedpref" path="device.xml"/>
    </cloud-backup>
    <device-transfer>
        <include domain="database" path="."/>
    </device-transfer>
</data-extraction-rules>
```

```xml
<!-- res/xml/backup_rules.xml (API 30 and lower) -->
<full-backup-content>
    <include domain="sharedpref" path="."/>
    <exclude domain="sharedpref" path="device.xml"/>
</full-backup-content>
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `android:allowBackup` | manifest attribute | `true` | Master switch for participating in Auto Backup / key-value backup. |
| `android:dataExtractionRules` | manifest attribute | — | Points to the `<data-extraction-rules>` XML used on API 31+; supersedes `fullBackupContent` on those versions. |
| `android:fullBackupContent` | manifest attribute | — | Points to the `<full-backup-content>` XML used on API 30 and lower. |
| `<cross-platform-transfer platform="ios">` | XML element (API 36.1+) | — | Rules for cross-platform transfers, inside `<data-extraction-rules>`. |
| `disableIfNoEncryptionCapabilities` | attribute of `<cloud-backup>` | — | Back up to the cloud only if the backup can be encrypted; device-to-device transfers still run. |
| `PackageManager.PROPERTY_USE_RESTRICTED_BACKUP_MODE` | manifest property inside `<application>` (API 36+) | — | Set to `false` to opt out of restricted backup mode. |
| `domain` | attribute (`root` \| `file` \| `database` \| `sharedpref` \| `external` \| `device_*`) | — | Storage area an `<include>`/`<exclude>` rule applies to. |
| `<include>` / `<exclude>` | XML element | — | If any `<include>` is present, only matching paths are backed up; `<exclude>` removes paths and takes precedence. |
| `BackupAgent.onQuotaExceeded(backupDataBytes, quotaBytes)` | method (override) | — | Called when the app's data exceeds the 25 MB quota; no cloud backup occurs until data shrinks below it. |
| `BackupAgent.onRestoreFinished()` | method (override) | — | Notification fired after a restore completes. |
| `android:fullBackupOnly` + `android:backupAgent` | manifest attributes | — | Registers a custom `BackupAgent` subclass for file-based (non key-value) backup logic. |

## Notes

- Backed up automatically: shared preferences, `getFilesDir()` / `getDir()` files, `SQLiteOpenHelper`/database files, `getExternalFilesDir()` files. The Auto Backup guide lists these among the defaults, so no XML is needed to include them; `domain="external"` in an `<include>`/`<exclude>` rule only targets that directory (e.g. to exclude it or restrict the backup set). Never backed up: `getCacheDir()`, `getCodeCacheDir()`, `getNoBackupFilesDir()`.
- A custom `BackupAgent` (`onBackup`/`onRestore`/`onFullBackup`) is only needed for key-value backup or custom logic beyond what the XML rules express; most apps only need the manifest + XML configuration above.
- Preferences DataStore (`*.preferences_pb`) and Proto DataStore files live in `files/datastore/` and are included in Auto Backup and device-to-device transfers by default. Keep sensitive data in a separate DataStore file and exclude it with `<exclude domain="file" path="datastore/secure_state.preferences_pb"/>` in both `<cloud-backup>` and `<device-transfer>` of `data_extraction_rules.xml` (API 31+), and in `<full-backup-content>` of the `backup_rules.xml` referenced by `fullBackupContent` (API 30 and lower). The DataStore guide ("Device backup and restore", https://developer.android.com/topic/libraries/architecture/datastore) shows a `<device-to-device>` element for transfers, but the Auto Backup guide's `data-extraction-rules` syntax defines `<device-transfer>`; use `<device-transfer>`. A missing `<device-transfer>` section leaves that mode fully enabled.
- Backups run roughly nightly when the device is idle, on Wi-Fi, and ≥24 hours since the last backup — never guaranteed on a fixed schedule.
- Restricted backup mode: during backup and restore the app's main activity isn't launched, content providers aren't initialized, broadcasts aren't received, and the base `Application` class is instantiated instead of the declared subclass. Android 15 (API 35) and lower always use it. On Android 16+, apps targeting 15 or lower default to it, apps targeting 16+ are decided by the system and backup transport, and `PROPERTY_USE_RESTRICTED_BACKUP_MODE=false` opts out.
- Source: https://developer.android.com/identity/data/autobackup (retrieved 2026-12-23)
- The `android:allowBackup` attribute itself is also listed (without the Auto Backup XML rules) in the android-platform-core skill's `application` element reference.

## Related

- [App-specific storage](./app-specific-storage.md)
- [SharedPreferences](./shared-preferences.md)
- [Cache management and StorageManager](./cache-management.md)
