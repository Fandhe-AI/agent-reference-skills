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

2. Download the versioned archive for your platform from `https://dl.google.com/dl/cloudsdk/channels/rapid/downloads/<Package>` and verify its SHA256 checksum against the table below (version 596.0.2 shown):

   Adapted (not in the official docs): the official table lists versionless file names, which always serve the latest release; this skill pins the versioned 596.0.2 archive and the checksum measured for it.

   ```bash
   curl -fLO https://dl.google.com/dl/cloudsdk/channels/rapid/downloads/google-cloud-cli-596.0.2-linux-x86_64.tar.gz
   echo "afa23b16c3c9fafd20eaab4b538d945584d8d5696adcd4a4183f0cc878ca974b  google-cloud-cli-596.0.2-linux-x86_64.tar.gz" | shasum -a 256 -c -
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

Versioned archives of Google Cloud CLI 596.0.2 (SHA256 measured 2026-12-26 by downloading each file from `https://dl.google.com/dl/cloudsdk/channels/rapid/downloads/`):

| Platform | Package | Size (bytes) | SHA256 Checksum |
|---|---|---|---|
| Linux 64-bit (x86_64) | google-cloud-cli-596.0.2-linux-x86_64.tar.gz | 87918599 | afa23b16c3c9fafd20eaab4b538d945584d8d5696adcd4a4183f0cc878ca974b |
| Linux 64-bit (Arm) | google-cloud-cli-596.0.2-linux-arm.tar.gz | 85680606 | 30a6304684631dde78e612c28a341bb96428b88a119f988f026e5ed8c4212868 |
| Linux 32-bit (x86) | google-cloud-cli-596.0.2-linux-x86.tar.gz | 55593073 | b8ef9678aab9a27cd218f3e9aa7c0cfb1a7fc81fb94ab5fe54c4e8d3794e6804 |
| macOS 64-bit (x86_64) | google-cloud-cli-596.0.2-darwin-x86_64.tar.gz | 55715459 | 0c09479e1eb3b3ca53ec423d8c2e7f03ee92bee34b5a068f82dcce2f4d7c2cc4 |
| macOS 64-bit (arm64) | google-cloud-cli-596.0.2-darwin-arm.tar.gz | 55621367 | eed9504e0197f6cd0c49269ddd6118a2dbc0318dcea1aa7596aa108194034be0 |
| macOS 32-bit (x86) | google-cloud-cli-596.0.2-darwin-x86.tar.gz | 54066801 | 607ba269f42271b5323a47066c84c6e57510604abef5b6d812f83aaafc5f9021 |
| Windows 64-bit (x86_64) | google-cloud-cli-596.0.2-windows-x86_64.zip | 107483406 | 5be7c23d6554e82eb2544e19760243b1805edfcadbbd878bda958c0a571b1e1c |
| Windows 64-bit (x86_64) with Python bundled | google-cloud-sdk-596.0.2-windows-x86_64-bundled-python.zip | 107483406 | 5be7c23d6554e82eb2544e19760243b1805edfcadbbd878bda958c0a571b1e1c |
| Windows 32-bit (x86) | google-cloud-cli-596.0.2-windows-x86.zip | 104670298 | 86f794445159d0ba16f5a938fe42901868aca3f9e3e4c7b83638e7dfdd2771c3 |
| Windows 32-bit (x86) with Python bundled | google-cloud-sdk-596.0.2-windows-x86-bundled-python.zip | 104670298 | 86f794445159d0ba16f5a938fe42901868aca3f9e3e4c7b83638e7dfdd2771c3 |

## Notes

- Adapted from the official docs: the official table (retrieved 2026-12-26) lists the versionless names `google-cloud-cli-<platform>.tar.gz` / `.zip` (except the two "with Python bundled" rows, which are versioned), which always serve the latest release, with their checksums at that time. For a pinned install this page lists the versioned 596.0.2 archives with checksums measured on 2026-12-26. The Windows checksums match the official table; the Linux and macOS checksums in the official table differ from the 596.0.2 archives, so they belong to another build of the versionless files. For another version, replace `596.0.2` in the file name and compute the checksum from a trusted download.
- Scheduled (release 596.0.0, 2026-12-15): support for 32-bit platforms is to be dropped by the end of January 2027: https://docs.cloud.google.com/sdk/docs/release-notes (retrieved 2026-12-26)
- Run `install.sh --help` or `install.bat --help` for flags, including those for non-interactive installation.
- Previous versions are in the download archive in Cloud Storage: https://console.cloud.google.com/storage/browser/cloud-sdk-release, directly accessible at `https://storage.googleapis.com/cloud-sdk-release/<archive_name>`.
- The 64-bit and "with Python bundled" Windows archives are byte-identical (same size and checksum), as the official table also shows; likewise for 32-bit.
- Source: https://docs.cloud.google.com/sdk/docs/downloads-versioned-archives (retrieved 2026-12-26; CC BY 4.0, code samples Apache 2.0)

## Related

- [downloads-interactive.md](./downloads-interactive.md)
- [proxy-settings.md](./proxy-settings.md)
- [install-sdk.md](./install-sdk.md)
