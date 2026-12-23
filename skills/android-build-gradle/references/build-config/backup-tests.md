# Automated backup and restore tests (testOptions.backupTests)

Experimental AGP 9.5 test suite that runs JUnit 5 host tests on the development machine. The tests seed app data on connected devices through adb, back up and restore the app through the Android backup framework, and check that the data is intact.

## Signature / Usage

```properties
# gradle.properties
android.experimental.testSuiteSupport=true
android.experimental.enableBackupTest=true
```

```kotlin
android {
    testOptions {
        backupTests {
            create("backupTest") {
                backupTestLibraryVersion = "1.0.0-alpha07"
            }
        }
    }
}
```

```bash
./gradlew :app:testDebugBackupTestDefaultTestSuite
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `backupTestLibraryVersion` | `String` | AGP-version-based default | Version of the `androidx.test.backup` libraries that AGP adds to the suite, such as `"1.0.0-alpha07"`. The examples on the source page require 1.0.0-alpha06 or higher. |
| `targetVariants` | collection | variants of `testBuildType` (`debug` by default) | Build variants that the suite tests, such as `targetVariants.add("demoDebug")`. A debuggable variant is recommended. |
| `hostJar { dependencies { ... } }` | block | — | Extra dependencies for the host tests (for example Truth). |
| `testApk { ... }` | block | — | Extra dependencies for the test APK that holds device actions. |

### Transport modes

| Mode | Scenario |
|------|----------|
| `LOCAL` | A backup to the local backup transport of the device. The backup data stays on the device. |
| `CLOUD_ENCRYPTED` | A cloud backup from a device with client-side encryption. |
| `CLOUD_UNENCRYPTED` | A cloud backup from a device that does not have client-side encryption. |
| `DEVICE_TO_DEVICE` | A device-to-device transfer, for example over a cable or Wi-Fi. |

### Built-in storage domains

| Storage domain | Data |
|----------------|------|
| `StorageDomain.Preference` | A key in a `SharedPreferences` file. |
| `StorageDomain.DataStorePreference` | A key in a Preferences DataStore file. |
| `StorageDomain.Database` | A row in a SQLite database table. |
| `StorageDomain.TextFile` | A text file in the app's internal storage. |
| `StorageDomain.BinaryFile` | A binary file in the app's internal storage. |
| `StorageDomain.ExcludedData` | Wraps another storage domain whose data should not be restored, such as data excluded by backup rules. |

### Requirements and compatibility

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| Gradle | 9.6.0 | 9.6.0 or higher |
| JDK | 17 | 17 or higher |
| Android Studio | Rabbit 2 Canary 1 | Rabbit 2 or later |
| AGP | 9.5.0-alpha06 | 9.5.0 or later |
| `androidx.test.backup` libraries | 1.0.0-alpha01 | 1.0.0-alpha07 or higher |

### Host test example

Source directories follow the suite name: host tests in `src/{suiteName}/test/kotlin/`, device actions in `src/{suiteName}/androidTest/kotlin/`.

```kotlin
package com.example.myapp

import androidx.test.backup.host.BackupRestoreController
import androidx.test.backup.host.BackupRestoreExtension
import androidx.test.backup.host.BackupTransportMode
import androidx.test.backup.host.StorageDomain
import java.nio.file.Path
import kotlinx.coroutines.runBlocking
import org.junit.jupiter.api.Test
import org.junit.jupiter.api.extension.ExtendWith
import org.junit.jupiter.api.io.TempDir

@ExtendWith(BackupRestoreExtension::class)
class SettingsBackupTest {

    @Test
    fun settingsSurviveBackupAndRestore(
        device: BackupRestoreController,
        @TempDir outputDir: Path,
    ): Unit = runBlocking {
        device.runBackupRestoreFlow(
            storages = listOf(
                StorageDomain.Preference(
                    prefName = "settings",
                    key = "channels",
                    value = setOf("news", "alerts"),
                ),
                StorageDomain.DataStorePreference(
                    dataStoreName = "user_prefs",
                    key = "font_scale",
                    value = 1.25f,
                ),
                StorageDomain.Database(
                    dbName = "notes.db",
                    table = "notes",
                    primaryKeyCol = "id",
                    primaryKeyVal = 1,
                    columnValues = mapOf("title" to "Groceries"),
                ),
                StorageDomain.TextFile(
                    path = "drafts/note.txt",
                    content = "Buy milk",
                ),
                // Check that a file excluded by backup rules isn't restored.
                StorageDomain.ExcludedData(
                    StorageDomain.TextFile(
                        path = "auth/session.txt",
                        content = "temp-token",
                    )
                ),
            ),
            outputDir = outputDir,
            mode = BackupTransportMode.LOCAL,
        )
    }
}
```

## Notes

- Experimental: the official page states the APIs and DSL syntax might change between alpha releases.
- JUnit 5 ignores test methods that return a value, so declare the `Unit` return type explicitly (`fun myTest(...): Unit = runBlocking { ... }`).
- `check`, `test`, and `connectedCheck` do not run backup and restore test suites; run the suite task explicitly. The task name is `test{Variant}{SuiteName}DefaultTestSuite`; the HTML report is at `{module}/build/reports/tests/{taskName}/index.html`.
- A device or emulator on Android 12 (API level 31) or higher connected through adb is required. Cloud and device-to-device modes also need Google Play services on the device and a debuggable build. Devices on API level 36.1 or higher require Google Play services 26.33.30 or higher.
- `clearAppData` force-stops the app before clearing data (1.0.0-alpha07).
- `runBackupRestoreFlow` batches consecutive built-in `StorageDomain` seed and verify actions on the same device into one device run, and `BackupRestoreController` skips stopping the app or launching its UI before backup unless the app is in the stopped state (1.0.0-alpha05). Test reports show step details, device metadata, host logs, and the failed step.
- Since 1.0.0-alpha06 `BackupRestoreController.reinstallApp` exists, and `runBackupRestoreFlow` takes `resetMode`: `AppResetMode.CLEAR_DATA`, or `AppResetMode.REINSTALL` to reinstall the app before restoring. `REINSTALL` cannot be used with `BackupTransportMode.LOCAL`. On API level 34 and lower, clearing app data can retain a recently restored restore key; use `REINSTALL` or `reinstallApp` to clear it.
- Since 1.0.0-alpha06 `CLOUD_UNENCRYPTED` backups exclude authentication data such as restore credentials, and `performBackup` / `performRestore` succeed when a backup contains only authentication data. `runBackupRestoreFlow` still fails in that case unless all its storage domains are `CustomData` or `ExcludedData`.
- Since 1.0.0-alpha07 device actions can use `ActivityScenario` and Espresso (add their dependencies to the suite's `testApk` block). Device actions require exclusive access to `UiAutomation` and fail immediately if another session is active. The runner reserves the `actionClass`, `argsFile`, `debug`, `redirect_dir`, and `runToken` argument keys.
- `runOnDevice` restarts the app process when it starts instrumentation, which stops an activity previously started by `launchApp`; to test foreground startup work, launch and await the activity inside a device action.
- Before each test, app data is cleared and non-one-time granted runtime permissions are preserved when possible (`IsolationPolicy.AUTOMATIC`). On API levels 31 to 34 it also waits up to 10 seconds after a cloud or device-to-device restore in the same test run. `@Isolation(IsolationPolicy.MANUAL)` turns off automatic clearing.
- If you declare dependencies manually, update `androidx.test.backup:backup` and `androidx.test.backup:backup-host` together.
- Device list: AGP passes online connected devices in adb order. With the `ANDROID_SERIAL` environment variable set, the list includes only the matching online devices; every listed device must then be connected, with at least one online, or Gradle fails before tests start. Serial properties and the `serial` parameter of `@Device` override the AGP list.
- Serial precedence: `androidx.test.backup.device.serial.{role}`, then `serial.{name}` (for a logical `@Device(serial = "{name}")` value), then a literal `@Device` `serial`, then `androidx.test.backup.device.serials`, then `androidx.test.backup.device.serial`. A `serial` value with no property binding whose device is not online fails the test instead of falling back to another device.
- To choose devices without putting serial numbers in tests, give each device parameter a role with `@Device(role = "...")` and bind it with the `androidx.test.backup.device.serial.{role}` system property (`-D`) when running the tests.
- `@Device` filters devices with `serial`, `api`, `minApi`, and `maxApi`.
- A restore fails when Android skips the app in any transport mode (for example a version downgrade without `android:restoreAnyVersion="true"`, a signing certificate mismatch, or missing package metadata). It also fails when Google Play services skips the app during a cloud or device-to-device restore (common causes: an application ID starting with `com.google.` or `com.android.`, an empty backup, or `android:allowBackup="false"`; to test an app with such an application ID use `LOCAL`, and for other apps restores that contain only a restore credential can still succeed with `performRestore` or a `CustomData` flow), or when Google Play services is older than 26.33.30 for such a restore on API level 36.1 or higher.
- Security: backup files from the `CLOUD_ENCRYPTED` and `DEVICE_TO_DEVICE` modes contain the restore key without encryption. Treat them as secrets, and do not attach raw archives to shared reports.
- Custom data (for example Proto DataStore or Room) is tested with `BackupDeviceAction` classes passed to `StorageDomain.CustomData(populateAction, verifyAction, ...)`. Since 1.0.0-alpha06 the arguments are `populateArgs` and `verifyArgs` (pass both or neither) instead of `args`. In 1.0.0-alpha04 `BackupDeviceAction.phase` was removed; remove `override val phase` from custom actions.
- With AGP 9.6.0-alpha04 or higher (preview), the report system properties `androidx.test.backup.report.captureLogcatOnPass` and `androidx.test.backup.report.includeRawArchives` are available.
- Known limitations: Android Studio does not support test suites yet (run from the command line); Firebase Test Lab is not supported; tests clear app data and change backup settings, so use dedicated test devices.
- Not covered here: the Restore Credentials test code, Java (`...Async`) variants, the device action examples, and the step-by-step `performBackup` / `performRestore` flow; see the source page.
- Source: https://developer.android.com/studio/preview/backup-restore-testing (fetched 2026-12-23; page last updated 2026-12-21 UTC).
- Source: https://developer.android.com/studio/preview/backup-restore-testing-release-notes (fetched 2026-12-23; 1.0.0-alpha07 dated December 16, 2026).
- The `testOptions` DSL for unit tests and `testBuildType` is owned by the testOptions page; test authoring in general belongs to the `android-testing` skill.

## Related

- [testOptions](./test-options.md)
- [gradle.properties](./gradle-properties.md)
- [AGP 9.5 Release Notes](../releases/agp-9-5-release-notes.md)
