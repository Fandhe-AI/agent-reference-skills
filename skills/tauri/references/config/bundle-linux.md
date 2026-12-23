---
source: https://v2.tauri.app/reference/config/#linuxconfig
---

# LinuxConfig / DebConfig / RpmConfig / PacmanConfig / AppImageConfig

Configuration for Linux bundles (`bundle.linux`): AppImage, Debian (`.deb`), RPM (`.rpm`) and Pacman (`pacman`, Arch Linux). Also covers `DebCompression` and `RpmCompression`.

## Signature / Usage

```json
{
  "bundle": {
    "linux": {
      "appimage": { "bundleMediaFramework": false, "files": {} },
      "deb": { "files": {} },
      "rpm": { "epoch": 0, "files": {}, "release": "1" },
      "pacman": { "files": {} }
    }
  }
}
```

## Options / Props

### LinuxConfig

`additionalProperties: false`.

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `appimage` | AppImageConfig | `{"bundleMediaFramework": false, "files": {}}` | Configuration for the AppImage bundle. |
| `deb` | DebConfig | `{"files": {}}` | Configuration for the Debian bundle. |
| `rpm` | RpmConfig | `{"epoch": 0, "files": {}, "release": "1"}` | Configuration for the RPM bundle. |
| `pacman` | PacmanConfig | `{"files": {}}` | Configuration for the Pacman bundle. Added in 2.13.0. |

### AppImageConfig

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `bundleMediaFramework` | boolean | `false` | Include additional gstreamer dependencies needed for audio and video playback. This also bundles Tauri's GStreamer plugin so audio and video can be streamed over `asset://`. This increases the bundle size by ~15-35MB depending on your build system. |
| `files` | object (string to string) | `{}` | The files to include in the AppImage binary. |

### DebConfig

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `depends` | string[] \| null | — | The list of deb dependencies your application relies on. |
| `recommends` | string[] \| null | — | The list of deb dependencies your application recommends. |
| `provides` | string[] \| null | — | The list of dependencies the package provides. |
| `conflicts` | string[] \| null | — | The list of package conflicts. |
| `replaces` | string[] \| null | — | The list of package replaces. |
| `files` | object (string to string) | `{}` | The files to include on the package. |
| `section` | string \| null | — | The section in the Debian control file. |
| `priority` | string \| null | — | Priority of the Debian package; default `optional`. Recognized: `required`, `important`, `standard`, `optional`, `extra`. |
| `changelog` | string \| null | — | Path of the uncompressed changelog file, stored at `/usr/share/doc/package-name/changelog.gz`. |
| `desktopTemplate` | string \| null | — | Path to a custom desktop file Handlebars template. Available variables: `categories`, `comment` (optional), `exec`, `exec_arg`, `icon`, `name`, `mime_type` (optional) and `long_description`. `exec_arg` is the `Exec` field code with a leading space: ` %U` when deep link schemes are configured, ` %F` when only file associations are, and empty otherwise, so launchers pass the opened URLs or files to the app; use it as `Exec={{exec}}{{exec_arg}}`. |
| `preInstallScript` | string \| null | — | Script executed before the package is unpacked. |
| `postInstallScript` | string \| null | — | Script executed after the package is unpacked. |
| `preRemoveScript` | string \| null | — | Script executed before the package is removed. |
| `postRemoveScript` | string \| null | — | Script executed after the package is removed. |
| `compression` | DebCompression \| null | — | Compression algorithm and level. Defaults to `Gzip` with level 6. Added in 2.13.0. |

### RpmConfig

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `depends` | string[] \| null | — | The list of RPM dependencies your application relies on. |
| `recommends` | string[] \| null | — | The list of RPM dependencies your application recommends. |
| `provides` | string[] \| null | — | The list of RPM dependencies your application provides. |
| `conflicts` | string[] \| null | — | RPM dependencies your application conflicts with; they must not be present for the package to be installed. |
| `obsoletes` | string[] \| null | — | RPM dependencies your application supersedes; if this package is installed, packages listed as "obsoletes" are automatically removed. |
| `release` | string | `"1"` | The RPM release tag. |
| `epoch` | integer (uint32) | `0` | The RPM epoch. |
| `files` | object (string to string) | `{}` | The files to include on the package. |
| `desktopTemplate` | string \| null | — | Path to a custom desktop file Handlebars template (`categories`, `comment` (optional), `exec`, `exec_arg`, `icon`, `name`, `mime_type` (optional) and `long_description`; `exec_arg` as in `DebConfig`). |
| `preInstallScript` | string \| null | — | Script executed before the package is unpacked. |
| `postInstallScript` | string \| null | — | Script executed after the package is unpacked. |
| `preRemoveScript` | string \| null | — | Script executed before the package is removed. |
| `postRemoveScript` | string \| null | — | Script executed after the package is removed. |
| `compression` | RpmCompression \| null | — | Compression algorithm and level. Defaults to `Gzip` with level 6. |

### PacmanConfig

Configuration for Pacman bundles (see https://wiki.archlinux.org/title/PKGBUILD). The package license is `bundle > license` (`unknown` when it is not set), and `bundle > licenseFile` is installed to `/usr/share/licenses/<pkgname>/`. `additionalProperties: false`. Added in 2.13.0.

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `pkgname` | string \| null | — | The package name. Defaults to the kebab-cased product name with the `-bin` suffix the AUR requires for packages that ship prebuilt binaries, for instance `my-app-bin`. When the name ends with `-bin`, the package also provides and conflicts with the name without the suffix. |
| `pkgrel` | string \| null | — | The package release number, to be incremented when the package changes but the app version does not, for instance to fix a packaging mistake. Reset it to `1` on new versions. Defaults to `1`. |
| `epoch` | integer (uint32) \| null | — | Forces the package to be seen as newer than any previous version with a lower epoch, used when the versioning scheme changes. Must not be decreased. |
| `maintainer` | string \| null | — | The package maintainer, written to the `# Maintainer:` comment the AUR expects at the top of the PKGBUILD, for instance `Jane Doe <jane at example dot com>`. Defaults to the app authors. |
| `depends` | string[] \| null | — | List of softwares that must be installed for the app to build and run. |
| `optdepends` | string[] \| null | — | Optional packages that enable additional features of the app, but are not required to run it. Each entry is the package name, optionally followed by `: ` and the reason, for instance `libappindicator-gtk3: tray icon support`. |
| `provides` | string[] \| null | — | Additional packages that are provided by this app. |
| `conflicts` | string[] \| null | — | Packages that conflict or cause problems with the app. All these packages and packages providing this item will need to be removed. |
| `replaces` | string[] \| null | — | Only use if this app replaces some obsolete packages, for example if you rename any package. |
| `files` | object (string to string) | `{}` | The files to include on the package. Maps the path on the package to the path of the file to include (relative to the current working directory). |
| `desktopTemplate` | string \| null | — | Path to a custom desktop file Handlebars template. Available variables: `categories`, `comment` (optional), `exec`, `icon` and `name`. |
| `install` | string \| null | — | Path to the install script, a bash script that defines any of the `pre_install`, `post_install`, `pre_upgrade`, `post_upgrade`, `pre_remove` and `post_remove` functions pacman runs when the package is installed, upgraded or removed. It is written next to the PKGBUILD as `<pkgname>.install` and must be published with it. |
| `changelog` | string \| null | — | Path to the changelog file, shown by `pacman -Qc`. It is written next to the PKGBUILD as `<pkgname>.changelog` and must be published with it. |
| `source` | string[] \| null | — | Source of the package to be stored at PKGBUILD. PKGBUILD is a bash script, so version can be referred as `${pkgver}`. To publish the package to the AUR, upload the generated `.tar.gz` archive and set the first entry to its download URL. `${pkgver}` has `-` (and any `:`, `/` or whitespace) replaced with `_`, `${_pkgver}` is the app version as is. The first entry is saved under the archive name and its checksum is written to `sha512sums_<arch>`; additional entries are not verified (`SKIP`). Defaults to the local archive file name. The sources are architecture specific (`source_<arch>`), so the PKGBUILDs generated for each target architecture can be merged into one that supports all of them by combining their `arch`, `source_<arch>` and `sha512sums_<arch>` entries. |

### DebCompression (discriminated by `type`)

| `type` | `level` | Description |
| --- | --- | --- |
| `gzip` | uint32 (required) | Gzip compression level (0-9) |
| `zstd` | int32 (required) | Zstd compression level (-131072 - 22) |
| `xz` | uint32 (required) | Xz compression level (0-9) |
| `bzip2` | uint32 (required) | Bzip2 compression level (1-9) |
| `none` | — | Disable compression |

### RpmCompression (discriminated by `type`)

| `type` | `level` | Description |
| --- | --- | --- |
| `gzip` | uint32 (required) | Gzip compression level (0-9) |
| `zstd` | int32 (required) | Zstd compression level (-131072 - 22) |
| `xz` | uint32 (required) | Xz compression level (0-9) |
| `bzip2` | uint32 (required) | Bzip2 compression level (1-9) |
| `none` | — | Disable compression |

## Notes

- The `pacman` target is part of `"all"`, so Linux builds that bundle all targets now also produce the pacman package (2.13.0); list the targets explicitly in `bundle > targets` to opt out. The generated `.tar.gz` contains a `PKGBUILD` and `.SRCINFO` ready to be published to the AUR.
- 2.13.0: on Linux, audio and video elements can play `asset://` URLs through a GStreamer plugin. The `deb`, `rpm` and `pacman` bundles ship it in `/usr/lib/<productName>/gstreamer-1.0`, the `appimage` bundle includes it when `appimage > bundleMediaFramework` is enabled, and `tauri dev` puts it in the tools directory (2.13.0 downloaded it; since 2.13.1 it is embedded in the bundler and extracted there). It is used only when `app > security > assetProtocol > enable` is set and reads the requested file directly, so playback is not restricted by `assetProtocol > scope`. In 2.13.0 the plugin was downloaded at bundle time.
- Source: `tauri-apps/tauri@tauri-v2.13.0` `crates/tauri-schema-generator/schemas/config.schema.json` (`definitions.LinuxConfig`, `AppImageConfig`, `DebConfig`, `RpmConfig`, `RpmCompression`, `PacmanConfig`, `DebCompression`).
- 2.13.1 (tauri-bundler 2.11.1): the `asset://` GStreamer plugin is embedded in the bundler instead of being downloaded when building Linux bundles or running `tauri dev`.
- Source: https://github.com/tauri-apps/tauri/blob/tauri-bundler-v2.11.1/crates/tauri-bundler/CHANGELOG.md (fetched 2026-12-23)

## Related

- [BundleConfig](./bundle-config.md)
- [Configuration (root Config)](./overview.md)
