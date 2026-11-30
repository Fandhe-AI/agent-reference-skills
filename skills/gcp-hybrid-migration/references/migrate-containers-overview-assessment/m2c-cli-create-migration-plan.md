---
source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/create-a-migration-plan
---

# Create a migration plan

After copying the source machine's file system, `m2c analyze` analyzes it and writes a migration plan, `config.yaml`, in a new directory under the specified output path. The plan is then used to generate migration artifacts. The plugin (`-p`) and the `-r` resource options differ per workload.

## Signature / Usage

### Linux VM container

Brackets mark optional options.

```text
./m2c analyze \
  -s PATH_TO_COPIED_FILESYSTEM \
  -p linux-vm-container \
  -o ANALYSIS_OUTPUT_PATH \
  [ -r skip_size_checks=SKIP_SIZE_CHECKS  ] \
  [ -r big_files_threshold_mb=SIZE_IN_MB ]
```

### Tomcat

Retrieve `catalina-home` and `catalina-base` from the running Tomcat server process:

```bash
ps aux | grep catalina
```

```bash
./m2c analyze \
  -s PATH_TO_COPIED_FILESYSTEM \
  -p tomcat-container \
  -o ANALYSIS_OUTPUT_PATH \
  -r catalina-home=PATH_TO_CATALINA_HOME \
  -r catalina-base=PATH_TO_CATALINA_BASE \
  -r java-version=JAVA_VERSION
```

### WebSphere (Liberty and traditional, `websphere-container` plugin)

Optional: set up the `binaryAppScanner.jar` (not needed to migrate Liberty workloads and keep their Java environment). Download `binaryAppScannerInstaller.jar` from IBM Support (you must accept the license agreement), then extract:

```bash
java -jar binaryAppScannerInstaller.jar --acceptLicense --verbose INSTALL_LOCATION
```

```bash
./m2c analyze \
  -s PATH_TO_COPIED_FILESYSTEM \
  -p websphere-container \
  -o ANALYSIS_OUTPUT_PATH \
  -r websphere-profile=WEBSPHERE_PROFILE \
  -r websphere-home=WEBSPHERE_HOME \
  -r websphere-java-home=WEBSPHERE_JAVA_HOME \
  -r target-profile=TARGET_PROFILE \
  -r target-version=TARGET_VERSION \
  -r target-edition=TARGET_EDITION \
  -r target-se=TARGET_SE \
  -r target-ee=TARGET_EE \
  -r target-vendor=TARGET_VENDOR \
  -r target-base-image=TARGET_BASE_IMAGE \
  --volume PATH_TO_BINARYAPPSCANNER:/binaryAppScanner.jar
```

### WebSphere traditional (`websphere-traditional-container` plugin, deprecated)

The source says this plugin was supported for existing customers only until December 2023 and is no longer available after that (see Notes).

Retrieve `WAS_HOME` (where WebSphere Application Server traditional is installed, such as `/opt/IBM/WebSphere/AppServer/`) from the running process:

```bash
ps aux | grep WAS_HOME
```

```bash
./m2c analyze \
  -s PATH_TO_COPIED_FILESYSTEM \
  -p websphere-traditional-container -o ANALYSIS_OUTPUT_PATH \
  -r was-home=PATH_TO_WAS_HOME \
  --volume PATH_TO_BINARYAPPSCANNER:/binaryAppScanner.jar
```

### JBoss

```bash
ps aux | grep jboss.home.dir
```

```bash
./m2c analyze \
  -s PATH_TO_COPIED_FILESYSTEM \
  -p jboss-container \
  -o ANALYSIS_OUTPUT_PATH \
  -r jboss-home=PATH_TO_JBOSS_HOME
```

### Apache

```bash
./m2c analyze \
  -s PATH_TO_COPIED_FILESYSTEM \
  -p apache-container \
  -o ANALYSIS_OUTPUT_PATH
```

### WordPress

```bash
./m2c analyze \
  -s PATH_TO_COPIED_FILESYSTEM \
  -p wordpress-container \
  -o ANALYSIS_OUTPUT_PATH
```

### Windows IIS services

```bash
./m2c analyze -s PATH_TO_IMAGE -p windows-iis-container -o ANALYSIS_OUTPUT_PATH
```

## Options / Props

### Placeholders common to all plugins

| Placeholder | Meaning |
|---|---|
| `PATH_TO_COPIED_FILESYSTEM` | path to the copied file system directory |
| `PATH_TO_IMAGE` | (Windows IIS) path to the source machine disk image; specify more than one image with multiple `-s` flags (`-s PATH_TO_IMAGE_1 -s PATH_TO_IMAGE_2...-s PATH_TO_IMAGE_N`) |
| `ANALYSIS_OUTPUT_PATH` | the folder where the analysis output is created |

### Linux VM container options (optional)

| Option | Description |
|---|---|
| `skip_size_checks` (`SKIP_SIZE_CHECKS`) | Default `false`: the CLI checks the image layers and artifact generation fails with an error if their total size exceeds 15 GB. Set to `true` to skip the size check |
| `big_files_threshold_mb` (`SIZE_IN_MB`) | File size threshold in MB; for a larger file the CLI adds a comment in the generated plan suggesting to exclude it from the container image |

### Tomcat options

| Option | Description |
|---|---|
| `catalina-home` | path to the root of the Tomcat installation |
| `catalina-base` | path to the root of the runtime configuration of the Tomcat instance being migrated; separate multiple bases with a colon |
| `java-version` | Java version of the container in `X.Y` format; the default is `11.0` |

### WebSphere options (all optional)

| Option | Description |
|---|---|
| `websphere-profile` | WebSphere profile used in the source VM. Format: \[Liberty\|Traditional\] |
| `websphere-home` | path to the application server installation in the source VM |
| `websphere-java-home` | path to the Java installation in the source VM |
| `target-profile` | profile in the target container. Format: \[Liberty\|Traditional\]; defaults to the source profile |
| `target-version` | WebSphere version in the target container; defaults to the source version |
| `target-edition` | edition in the target container. Format: \[Base\|Core\|Open\|ND\]; defaults to the source edition |
| `target-se` | Java SE version. Format: \[SE8\|SE11\|SE17\]; defaults to the source Java SE |
| `target-ee` | Java EE or Jakarta EE version. Format: \[EE7\|EE8\|EE9\|EE10\]; defaults to the source |
| `target-vendor` | Java vendor. Format: \[IBM Corporation\|Oracle Corporation\]; defaults to the source Java vendor |
| `target-base-image` | base image to use for the target container |
| `PATH_TO_BINARYAPPSCANNER` | path to the `binaryAppScanner.jar` file on the local machine |

### Other plugin options

| Plugin | Option | Description |
|---|---|---|
| `websphere-traditional-container` | `was-home` | path to the WebSphere Application Server traditional installation |
| `jboss-container` | `jboss-home` | path to the JBoss installation (`JBOSS_HOME`) |

## Notes

- Deprecated: "The `websphere-traditional` plugin is now deprecated. For existing customers, this plugin is still supported till December 2023, after which it will no longer be available. If you're new to WebSphere workload modernization, then use the `websphere-container` plugin with the Migrate to Containers CLI instead."
- `binaryAppScanner.jar` is part of the IBM WebSphere Application Server Migration Toolkit for Application Binaries; the installer command accepts the IBM license agreement (`--acceptLicense`), which you must read and accept in the IBM download. If it is already installed, check the version with `java -jar binaryAppScanner.jar --version` and compare it with the version in the IBM license shown when you download the file. If you specify `/tmp` as the target directory, the jar is at `/tmp/wamt/binaryAppScanner.jar`.
- The `[ -r ... ]` and `[USERNAME@]` forms are synopsis notation for optional parts, not shell syntax, so the Linux VM container block is tagged `text`.
- The source ends by linking the per-workload customization pages (Linux VMs, Tomcat, WebSphere Liberty, WebSphere traditional, JBoss, Apache, WordPress, Windows IIS services), which belong to another category.
- Source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/create-a-migration-plan (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [m2c-cli-copy-file-system.md](./m2c-cli-copy-file-system.md)
- [m2c-cli-generate-artifacts-and-cleanup.md](./m2c-cli-generate-artifacts-and-cleanup.md)
- [m2c-cli-migrate-data.md](./m2c-cli-migrate-data.md)
