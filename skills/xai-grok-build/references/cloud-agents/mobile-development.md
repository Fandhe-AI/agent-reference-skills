---
source: https://docs.grok.com/build/agents-window/cloud-agent/mobile-development
---

# Get started with mobile development

Build and test iOS apps on [macOS Cloud Agents](./macos.md) and Android apps on [Linux Cloud Agents](./nested-virtualization.md).

## Signature / Usage

### What you need

| Platform | Environment |
| :-- | :-- |
| iOS | A macOS environment (`"platform": "macos"`) |
| Android, build and unit tests | A Linux environment |
| Android, emulator | A Linux environment with `"virtualization": "nested"` |

### iOS

#### Set up an iOS environment

1. **Pick your repository**

   In a new agent in the [Agents Window](../agents-window/agents-window.md), choose your app's repository.

2. **Run in the cloud**

   In the menu next to the branch, select **Cloud** under **Run on**.

3. **Choose macOS**

   Select the OS button next to **Cloud** (it shows **Ubuntu** by default), then select **macOS**.

4. **Send your task**

   Type your task and send it. Grok Build creates a macOS environment for the repository.

5. **Add an install script**

   In the [Cloud Agents dashboard](https://grok.com/dashboard/cloud-agents), open that environment and set **Install script** to the command that installs your app's dependencies, such as `pod install`.

6. **Run a Build**

   Save your changes to start a Build. Agents get your setup after it succeeds.

If the repository already has an environment, the OS selector defaults to that environment's OS, and you can switch it to **macOS** to reuse or create a macOS environment for the repository. If you pick a saved cloud environment instead of a repository, the OS selector is locked to that environment's OS.

To have the setup ready before agents start, [create a macOS environment](./macos.md#create-a-macos-environment) in the dashboard first.

An example `.cursor/environment.json` for an app that uses CocoaPods:

```json
{
  "platform": "macos",
  "install": "pod install"
}
```

To use the file, set the environment's **environment.json location** to it; see [Advanced: environment.json](./macos.md#advanced-environmentjson).

The table shows the Xcode versions and tools on the macOS machine.

| Area | macOS Cloud Agents |
| :-- | :-- |
| Default Xcode | Xcode 27.2 |
| Other installed Xcode | Xcode 26.6 |
| Installed tools | iOS Simulator, CocoaPods, and Homebrew |
| Pin an Xcode | Set `"macos": { "xcode": "<version>" }` in `.cursor/environment.json`, where `<version>` is `16.4`, `26.6`, `27.1`, or `27.2`, then run a Build. See [Choose an Xcode](./macos.md#choose-an-xcode). |

#### Build and run in the simulator

Builds for the simulator need no Apple account and no signing. Ask the agent to build, test, and run the app, or give it commands like these:

```bash
xcrun simctl list devices available
xcrun simctl boot 'iPhone 17'
xcodebuild -workspace MyApp.xcworkspace -scheme MyApp \
  -destination 'platform=iOS Simulator,name=iPhone 17' \
  -derivedDataPath build CODE_SIGNING_ALLOWED=NO build test
xcrun simctl install booted build/Build/Products/Debug-iphonesimulator/MyApp.app
xcrun simctl launch booted com.example.MyApp
```

Use a device name from the first command's output.

Open the agent's desktop to watch the simulator; see [Remote desktop control](https://docs.grok.com/build/agents-window/cloud-agent/capabilities#remote-desktop-control).

## Options / Props

### Android

#### Set up an Android environment

1. **Create a Linux environment**

   Create an environment for your repository. See [Cloud environment setup](https://docs.grok.com/build/agents-window/cloud-agent/setup).

2. **Turn on nested virtualization**

   On the environment page, under **Virtualization**, turn on **Nested virtualization**, or set `"virtualization": "nested"` in `.cursor/environment.json`.

3. **Install the Android SDK**

   In **Base install script** (`baseInstall`), run a script that installs the SDK, the emulator, and a system image, each at a pinned version.

4. **Run a Build**

   Save your changes to start a full Build.

Only the emulator needs nested virtualization, which gives the machine `/dev/kvm`. Builds, lint, and unit tests don't.

An example `.cursor/environment.json`:

```json
{
  "virtualization": "nested",
  "baseInstall": "bash .cursor/install-android-sdk.sh",
  "install": "ANDROID_HOME=$HOME/android-sdk ./gradlew assembleDebug"
}
```

Each script runs in its own shell, so `install` sets `ANDROID_HOME` again. To use the file, set the environment's **environment.json location** to it; see [Configuration in code](https://docs.grok.com/build/agents-window/cloud-agent/configuration-in-code).

An example `.cursor/install-android-sdk.sh`. It can run again on a later Build. Replace `<version>` with the [command-line tools](https://developer.android.com/studio#command-line-tools-only) build you pin:

```bash
set -euo pipefail
cd /tmp
export ANDROID_HOME="$HOME/android-sdk"
sdk="$ANDROID_HOME/cmdline-tools/latest/bin"
if [ ! -x "$sdk/sdkmanager" ]; then
  mkdir -p "$ANDROID_HOME/cmdline-tools"
  curl -fsSLo tools.zip "https://dl.google.com/android/repository/commandlinetools-linux-<version>_latest.zip"
  unzip -qo tools.zip -d "$ANDROID_HOME/cmdline-tools"
  mv "$ANDROID_HOME/cmdline-tools/cmdline-tools" "$ANDROID_HOME/cmdline-tools/latest"
fi
(yes || true) | "$sdk/sdkmanager" --licenses
"$sdk/sdkmanager" "platform-tools" "emulator" "platforms;android-35" "system-images;android-35;google_apis;x86_64"
echo no | "$sdk/avdmanager" create avd --force -n pixel -k "system-images;android-35;google_apis;x86_64"
```

The SDK tools and Gradle need a JDK. The default Linux image has OpenJDK 21 and `unzip`.

#### Run the emulator

Check that the machine has KVM, then start the emulator without a window and wait for Android to boot:

```bash
export ANDROID_HOME="$HOME/android-sdk"
export PATH="$ANDROID_HOME/emulator:$ANDROID_HOME/platform-tools:$PATH"
emulator -accel-check
emulator -avd pixel -no-window -gpu swiftshader_indirect -no-snapshot &
adb wait-for-device
until [ "$(adb shell getprop sys.boot_completed)" = 1 ]; do sleep 5; done
adb install app/build/outputs/apk/debug/app-debug.apk
```

`emulator -accel-check` reports "KVM ... is installed and usable" when nested virtualization works. A cold boot of the emulator can take a few minutes.

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/mobile-development (retrieved 2026-12-23)

## Related

- [cloud-agents index](./README.md)
