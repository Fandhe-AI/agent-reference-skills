---
source: https://docs.cloud.google.com/sdk/docs/downloads-versioned-archives
---

# Versioned archives

Downloadable, versioned archives for each gcloud CLI release. Each contains a self-contained installation in a directory named `google-cloud-sdk` that can be copied to any location.

## Signature / Usage

Best for non-interactive installation of a specific version: scripting and CI where updates must not break scripts, automated deployments to many machines that must stay in sync, installs behind a proxy or firewall, or when you do not want an interactive install.

1. Check your OS bit width: Linux / macOS `getconf LONG_BIT`; Windows **Control Panel** > **System** > **System Type**. On macOS also check the hardware name (x86_64, arm64, or x86):

   ```bash
   uname -m
   ```

2. Download the versioned archive for your platform from `https://dl.google.com/dl/cloudsdk/channels/rapid/downloads/<Package>` and verify its SHA256 checksum against the table below (version 596.0.1 shown):

   Adapted (not in the official docs): the official table lists versionless file names, which always serve the latest release; this skill pins the versioned 596.0.1 archive and the checksum measured for it.

   ```bash
   curl -fLO https://dl.google.com/dl/cloudsdk/channels/rapid/downloads/google-cloud-cli-596.0.1-linux-x86_64.tar.gz
   echo "75a98e5fd27078170a9ad33ff87a630d1248595cacf91b464a9c341b2213de61  google-cloud-cli-596.0.1-linux-x86_64.tar.gz" | shasum -a 256 -c -
   ```
3. Extract to any location (preferably your Home folder).
4. Run the install script from the extracted folder root (adds tools to `PATH`, prints instructions for `bash` completion on Linux/macOS, and offers usage reporting).

   Linux or macOS:

   ```bash
   ./google-cloud-sdk/install.sh
   ```

   Screen reader mode:

   ```bash
   ./google-cloud-sdk/install.sh --screen-reader=true
   ```

   Windows:

   ```
   .\google-cloud-sdk\install.bat
   ```

5. Initialize.

   Linux or macOS:

   ```bash
   ./google-cloud-sdk/bin/gcloud init
   ```

   Windows:

   ```
   .\google-cloud-sdk\bin\gcloud init
   ```

If you answered `n` to modifying your profile, source these files in your profile instead (replace `/path/to/gcloud`): Bash `path.bash.inc` (PATH) and `completion.bash.inc` (completion); Zsh `path.zsh.inc` and `completion.zsh.inc`; Fish `path.fish.inc` (PATH).

## Options / Props

Versioned archives of Google Cloud CLI 596.0.1 (SHA256 measured 2026-12-24 by downloading each file from `https://dl.google.com/dl/cloudsdk/channels/rapid/downloads/`):

| Platform | Package | Size (bytes) | SHA256 Checksum |
|---|---|---|---|
| Linux 64-bit (x86_64) | google-cloud-cli-596.0.1-linux-x86_64.tar.gz | 87918545 | 75a98e5fd27078170a9ad33ff87a630d1248595cacf91b464a9c341b2213de61 |
| Linux 64-bit (Arm) | google-cloud-cli-596.0.1-linux-arm.tar.gz | 85680422 | e0fff126166fb79a68c069db7603c8614a934160ca2077330f822359b8323b00 |
| Linux 32-bit (x86) | google-cloud-cli-596.0.1-linux-x86.tar.gz | 55593251 | 8eddcbed52f797b2a2e5d297a87765111b8222ddd47d0a39093eb81f31122cd2 |
| macOS 64-bit (x86_64) | google-cloud-cli-596.0.1-darwin-x86_64.tar.gz | 55714579 | 295e463724b6c30d22b8cf7c8ad2412b5daf4c925d39389afa62319d670d1239 |
| macOS 64-bit (arm64) | google-cloud-cli-596.0.1-darwin-arm.tar.gz | 55619107 | 1d1a08e750c51f2d5864fec2b56231771e47718f80c887fab887d7a73730f3f3 |
| macOS 32-bit (x86) | google-cloud-cli-596.0.1-darwin-x86.tar.gz | 54066555 | 4e588f5b8b17e0222e2d515f066c915d37f40f6f8631a3485bb0d816deb89915 |
| Windows 64-bit (x86_64) | google-cloud-cli-596.0.1-windows-x86_64.zip | 107482583 | 8be90bd934a9b0f896f18ac287bddbbd57ff67ba8a0017ba851968d09aac027f |
| Windows 64-bit (x86_64) with Python bundled | google-cloud-sdk-596.0.1-windows-x86_64-bundled-python.zip | 107482583 | 8be90bd934a9b0f896f18ac287bddbbd57ff67ba8a0017ba851968d09aac027f |
| Windows 32-bit (x86) | google-cloud-cli-596.0.1-windows-x86.zip | 104669352 | a33eeb59216b5dab822df15cce23e76970b3f9ff7c8553e50e520412c52b5eb1 |
| Windows 32-bit (x86) with Python bundled | google-cloud-sdk-596.0.1-windows-x86-bundled-python.zip | 104669352 | a33eeb59216b5dab822df15cce23e76970b3f9ff7c8553e50e520412c52b5eb1 |

## Notes

- Adapted from the official docs: the official table (retrieved 2026-12-24) lists the versionless names `google-cloud-cli-<platform>.tar.gz` / `.zip` (except the two "with Python bundled" rows, which are versioned), which always serve the latest release, with their checksums at that time. For a pinned install this page lists the versioned 596.0.1 archives with checksums measured on 2026-12-24. The Windows checksums match the official table; the Linux and macOS checksums in the official table differ from the 596.0.1 archives, so they belong to another build of the versionless files. For another version, replace `596.0.1` in the file name and compute the checksum from a trusted download.
- Scheduled (release 596.0.0, 2026-12-15): support for 32-bit platforms is to be dropped by the end of January 2027: https://docs.cloud.google.com/sdk/docs/release-notes (retrieved 2026-12-24)
- Run `install.sh --help` or `install.bat --help` for flags, including those for non-interactive installation.
- Previous versions are in the download archive in Cloud Storage: https://console.cloud.google.com/storage/browser/cloud-sdk-release, directly accessible at `https://storage.googleapis.com/cloud-sdk-release/<archive_name>`.
- The 64-bit and "with Python bundled" Windows archives are byte-identical (same size and checksum), as the official table also shows; likewise for 32-bit.
- Source: https://docs.cloud.google.com/sdk/docs/downloads-versioned-archives (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [downloads-interactive.md](./downloads-interactive.md)
- [proxy-settings.md](./proxy-settings.md)
- [install-sdk.md](./install-sdk.md)
