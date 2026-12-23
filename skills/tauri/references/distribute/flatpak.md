---
source: https://v2.tauri.app/distribute/flatpak/
---

# Flatpak

Distribute a Tauri app as a Flatpak via Flathub. The source page (titled "Flathub") has two tabs: Open Source and Closed Source.

## Signature / Usage

Build and test locally (closed source flow):

```sh
flatpak install flathub org.flatpak.Builder
flatpak install flathub org.gnome.Platform//51 org.gnome.Sdk//51
flatpak run org.flatpak.Builder --force-clean --user --install --disable-cache --repo flatpak-repo flatpak flatpak-builder.yaml
flatpak run <your flatpak id>
flatpak -y --user update <your flatpak id>
```

Install `flatpak` from your distribution (example for Debian; Arch: `sudo pacman -S --needed flatpak`, Fedora: `sudo dnf install flatpak`, Gentoo: `sudo emerge --ask sys-apps/flatpak`) and `flatpak-builder` from Flathub as `org.flatpak.Builder` (it avoids distro packaging issues and includes `flatpak-builder-lint`):

```sh
sudo apt install flatpak
flatpak install flathub org.flatpak.Builder
```

Optional: check your manifest for Flathub readiness with `flatpak run --command=flatpak-builder-lint org.flatpak.Builder manifest flatpak-builder.yaml`.

### Closed Source tab

Steps: install `flatpak` and `org.flatpak.Builder`; install the runtime; build the `.deb` of your tauri app; create an AppStream MetaInfo file; create the manifest; install and test; submit to Flathub.

Manifest `flatpak-builder.yaml`:

```yaml
id: <identifier>

runtime: org.gnome.Platform
runtime-version: '51'
sdk: org.gnome.Sdk

command: <main_binary_name>
finish-args:
  - --socket=wayland # Permission needed to show the window
  - --socket=fallback-x11 # Permission needed to show the window
  - --device=dri # OpenGL, not necessary for all projects
  - --share=ipc
  - --talk-name=org.kde.StatusNotifierWatcher # Optional: needed only if your app uses the tray icon
  - --filesystem=xdg-run/tray-icon:create # Optional: needed only if your app uses the tray icon - see an alternative way below
  # - --env=WEBKIT_DISABLE_COMPOSITING_MODE=1 # Optional: may solve some issues with black webviews on Wayland

modules:
  - name: binary
    buildsystem: simple

    sources:
      # A reference to the previously generated flatpak metainfo file
      - type: file
        path: flatpak.metainfo.xml
      # If you use GitHub releases, you can target an existing remote file
      - type: file
        url: https://github.com/your_username/your_repository/releases/download/v1.0.1/yourapp_1.0.1_amd64.deb
        sha256: 08305b5521e2cf0622e084f2b8f7f31f8a989fc7f407a7050fa3649facd61469 # This is required if you are using a remote source
        only-arches: [x86_64] # This source is only used on x86_64 Computers
      # You can also use a local file for testing
      # - type: file
      #   path: yourapp_1.0.1_amd64.deb
    build-commands:
      - set -e

      # Extract the deb package
      - mkdir deb-extract
      - ar -x *.deb --output deb-extract
      - tar -C deb-extract -xf deb-extract/data.tar.gz

      # Copy binary
      - 'install -Dm755 deb-extract/usr/bin/<main_binary_name> /app/bin/<main_binary_name>'

      # Copy additional resources only if the deb contains them:
      - 'if [ -d deb-extract/usr/lib/<product_name> ]; then mkdir -p /app/lib/<product_name> && cp -r deb-extract/usr/lib/<product_name>/. /app/lib/<product_name> && chmod -R u+rwX,go+rX,go-w /app/lib/<product_name>; fi'

      # Copy desktop file + ensure the right icon is set
      - sed -i 's/^Icon=.*/Icon=<identifier>/' deb-extract/usr/share/applications/<product_name>.desktop
      - install -Dm644 deb-extract/usr/share/applications/<product_name>.desktop /app/share/applications/<identifier>.desktop

      # Copy icons
      - install -Dm644 deb-extract/usr/share/icons/hicolor/128x128/apps/<main_binary_name>.png /app/share/icons/hicolor/128x128/apps/<identifier>.png
      - install -Dm644 deb-extract/usr/share/icons/hicolor/32x32/apps/<main_binary_name>.png /app/share/icons/hicolor/32x32/apps/<identifier>.png
      - install -Dm644 deb-extract/usr/share/icons/hicolor/256x256@2/apps/<main_binary_name>.png /app/share/icons/hicolor/256x256@2/apps/<identifier>.png
      - install -Dm644 flatpak.metainfo.xml /app/share/metainfo/<identifier>.metainfo.xml
```

Tray icon without changing the manifest (saves the tray image into the cache folder where the app already has permission):

```rust
use tauri::{tray::TrayIconBuilder, Manager};

TrayIconBuilder::new()
  .icon(app.default_window_icon().unwrap().clone())
  .temp_dir_path(app.path().app_cache_dir().unwrap()) // will save to the cache folder ($XDG_CACHE_HOME) where the app already has permission
  .build(app)
  .unwrap();
```

Submitting to Flathub: fork `https://github.com/flathub/flathub/fork`, clone with `git clone --branch=new-pr git@github.com:your_github_username/flathub.git`, `cd flathub`, `git checkout -b your_app_name`, add your manifest to the branch, commit and push, open a pull request against the `new-pr` branch. After review and approval you receive an invitation to edit your app's repository.

### Open Source tab

1. Get tools:

```sh
git submodule add https://github.com/flatpak/flatpak-builder-tools.git
(cd flatpak-builder-tools/node/flatpak_node_generator && pipx install .) # Change this to your prefered installation method
```

2. Generate sources (Yarn shown; NPM uses `npm /path/to/your/lock/file/package-lock.json`):

```sh
flatpak-node-generator --no-requests-cache -o node-sources.json yarn /path/to/your/lock/file/yarn.lock
python3 flatpak-builder-tools/cargo/flatpak-cargo-generator.py -o cargo-sources.json src-tauri/Cargo.lock
```

3. Create the metainfo (`org.your.id`, `launchable`, `name`, `developer`, `content_rating`, `keywords`, `branding`, `summary`, `metadata_license`, `project_license`, `url`, `supports`, `description`, `screenshots`, `releases`, `update_contact`); including it in the deb bundle is recommended but not required:

```json
"linux": {
  "deb": {
    "files": {
      "/usr/share/metainfo/org.your.id.metainfo.xml": "relative/path/from/your/tauri.conf.json/to/your/org.your.id.metainfo.xml"
    }
  }
}
```

4. Create the manifest:

```yaml
id: org.your.id

runtime: org.gnome.Platform
runtime-version: '51'
sdk: org.gnome.Sdk

command: tauri-app
finish-args:
  - --socket=wayland # Permission needed to show the window
  - --socket=fallback-x11 # Permission needed to show the window on legacy windowing systems
  - --device=dri # OpenGL, not necessary for all projects
  - --share=ipc
sdk-extensions:
  - org.freedesktop.Sdk.Extension.node20
  - org.freedesktop.Sdk.Extension.rust-stable
build-options:
  append-path: /usr/lib/sdk/node20/bin:/usr/lib/sdk/rust-stable/bin

modules:
  - name: your-command
    buildsystem: simple
    env:
      HOME: /run/build/your-module
      CARGO_HOME: /run/build/your-module/src-tauri
      XDG_CACHE_HOME: /run/build/your-module/flatpak-node/cache
      yarn_config_offline: 'true'
      yarn_config_cache: /run/build/your-module/flatpak-node/yarn-cache
    sources:
      - type: git
        url: https://github.com/Your-Github-Username/Your-Git-Repo.git
        tag: v1.2.2
      - cargo-sources.json
      - node-sources.json
    build-commands:
      - echo -e 'yarn-offline-mirror "/run/build/your-module/flatpak-node/yarn-mirror"\nyarn-offline-mirror-pruning true' > /run/build/your-module/.yarnrc
      - mkdir -p src-tauri/.cargo && echo -e '[source.crates-io]\nreplace-with = "vendored-sources"\n\n[source.vendored-sources]\ndirectory = "/run/build/your-module/cargo/vendor"' > src-tauri/.cargo/config.toml
      - yarn install --offline --immutable --immutable-cache --inline-builds
      - yarn run tauri build -- -b deb
      - ar -x src-tauri/target/release/bundle/deb/*.deb
      - tar -xf src-tauri/target/release/bundle/deb/your-app/data.tar.gz
      - install -Dm755 src-tauri/target/release/bundle/deb/your-app/data/usr/bin/your-command /app/bin/your-command
      - install -Dm644 src-tauri/target/release/bundle/deb/your-app/data/usr/share/applications/your-app.desktop /app/share/applications/org.your.id.desktop
      - install -Dm644 src-tauri/target/release/bundle/deb/your-app/data/usr/share/icons/hicolor/128x128/apps/your-app.png /app/share/icons/hicolor/128x128/apps/your-app.png
      - install -Dm644 src-tauri/target/release/bundle/deb/your-app/data/usr/share/icons/hicolor/32x32/apps/your-app.png /app/share/icons/hicolor/32x32/apps/your-app.png
      - install -Dm644 src-tauri/target/release/bundle/deb/your-app/data/usr/share/icons/hicolor/256x256@2/apps/your-app.png /app/share/icons/hicolor/512x512/apps/your-app.png
      - install -Dm644 src-tauri/target/release/bundle/deb/your-app/data/usr/share/icons/hicolor/scalable/apps/your-app.svg /app/share/icons/hicolor/scalable/apps/your-app.svg

      - install -Dm644 src-tauri/target/release/bundle/deb/your-app/data/usr/share/metainfo/org.your.id /app/share/metainfo/org.your.id
```

5. Submit to Flathub: same fork / `new-pr` branch pull-request flow as above.

## Notes

- The additional-resources copy is wrapped in an `if [ -d ... ]` guard (upstream copies unconditionally, which fails for apps without bundled resources).
- The tray snippet is adjusted from the source to compile on v2: added `use tauri::{tray::TrayIconBuilder, Manager};` and `.build(app)` (the source calls `.build()` without the manager argument).
- Both the install command and the manifest use GNOME runtime 51 (tauri-docs@e79774e; earlier pins installed 46 while the manifest said 47). The Gnome 51 runtime includes all dependencies of the standard Tauri app with their correct versions.
- If your binary needs more libraries than the default tauri app, add them to the manifest. Including a locally built `.so` is only suitable for fast local development; build the library from source inside the flatpak for the final build.
- Added `--install` to the flatpak-builder command: the source only exports to `flatpak-repo` (despite its `# Install the flatpak` comment), so the following `flatpak run` would fail on first use.
- Step 1 runs the generator install in a subshell so step 2's paths (`flatpak-builder-tools/...`, `src-tauri/Cargo.lock`) resolve from the project root; the source leaves the shell inside `flatpak_node_generator`.
- The source uses `find ... -exec chmod 644`, which strips execute bits from bundled helper executables; `chmod -R u+rwX,go+rX,go-w` keeps them.
- Runtime 51 (and the `node20` SDK extension) is what the source uses; GNOME runtimes are supported for about a year, so check the currently supported version with `flatpak remote-info flathub org.gnome.Platform//<version>` and bump `runtime-version` / the install command before submitting to Flathub.
- The source names the binary `<executable_name>` in the install line but `<main_binary_name>` elsewhere; unified to `<main_binary_name>` so `command` resolves.
- The Open Source manifest above is the official one, unmodified and not build-verified. It does not agree with itself in places: the module is named `your-command` while its paths use `/run/build/your-module`, `command` is `tauri-app` while the install line writes `/app/bin/your-command`, and `ar -x` is given a `.deb` path without an output directory, so the archive members are not extracted to the `deb/your-app/` paths used by the next lines. Check these before use; the Closed Source manifest is a separate starting point.
- The Flatpak card is commented out of the official distribute overview page, but this page exists.
- Source: https://github.com/tauri-apps/tauri-docs/blob/6856fac941d56366b3f6dc72436674b9427b05fb/src/content/docs/distribute/flatpak.mdx — tauri-apps/tauri-docs@6856fac (fetched 2026-12-23)

## Related

- [debian](./debian.md)
- [bundle-linux config](../config/bundle-linux.md)
- [tray icon (Rust API)](../rust-api/tray.md)
