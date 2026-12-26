<!-- source: https://code.claude.com/docs/en/desktop-ios-simulator.md / last verified: 2026-12-23 -->

# Test iOS apps in the simulator

Claude Code Desktop opens your app in the iOS Simulator pane when Claude builds, runs, or checks it. Public beta on macOS; available on Pro, Max, Ultra, Team, and Enterprise plans, except Enterprise organizations with a HIPAA configuration enabled, and not with a third-party provider.

## Signature / Usage

```text
Build the app and run it in the simulator to check the onboarding flow.
```

The pane opens automatically when Claude launches the app in a simulator, in local sessions only. You can also open it yourself: once the session has a simulator attached or Claude Code detects iOS app work, an **iOS Simulator** button appears in the session's title bar; click **Attach simulator** (or pick a device from the device menu next to it; picking a shut-down device boots it). To target a specific device, name it in the request, for example "run it on the iPhone SE simulator".

## Options / Props

| Requirement | Value |
|------|-------------|
| Claude Desktop | v1.24012.0 or later |
| OS | A Mac with macOS 15 or later |
| Xcode | With the iOS platform installed; Xcode 26.x or Xcode 27 is recommended and the pane works with either |

If more than one Xcode is installed, the pane uses the one `xcode-select` points at.

```bash
sudo xcode-select -s /Applications/Xcode-26.4.app
```

Check the selected install with `xcode-select -p`, then quit and reopen Claude Desktop so the pane uses the newly selected Xcode.

### Keep simulator tools on with a required sandbox

> **Warning**: with `allowMobileSimulatorToolsOutsideSandbox: true`, build scripts and apps that Claude runs with the simulator tools run on the Mac outside the sandbox.

To keep a required sandbox and turn the tools back on (Desktop v5.1231.0+), set it wherever you require the sandbox (server-managed settings, the Mac, or both; in the `com.anthropic.claudecode` MDM profile if that profile sets any policy key). It has no effect while `disableMobileSimulatorTools` or, on the Mac, `allowedWorkspaceFolders` is set. Use the Boolean `true`, then quit and reopen Desktop.

```json
{
  "sandbox": {
    "enabled": true,
    "allowUnsandboxedCommands": false
  },
  "allowMobileSimulatorToolsOutsideSandbox": true
}
```

## Notes

- In the desktop app Claude controls the simulator directly: no computer use and no macOS Accessibility or Screen Recording permissions needed; from the CLI, Claude reaches the simulator through computer use instead
- When you give Claude access to a device, Claude can receive screenshots of it and app debugging data, such as the text of the elements on its screen.
- Claude needs a local session to use the pane. Claude drives simulated devices only, not a physical iPhone or iPad
- Controlling the simulator yourself: tap and swipe on an iPhone or iPad screen; **Cmd+Shift+H** Home, **Cmd+L** lock, **Cmd+Up Arrow** / **Cmd+Down Arrow** volume; **Cmd+Right Arrow** rotates a quarter turn clockwise; **Cmd+S** screenshot and **Cmd+R** screen recording (saved to your Desktop); **Detach simulator** stops streaming without shutting the device down. If a **Display** menu is shown, lower **Frame rate** or **Resolution** if the pane strains your Mac
- **Select element** (Claude Desktop v18.58791.0+): click it under the device (or **More actions** > **Select element**), click an element, then **Add to chat**; click it again to resume tapping. Claude receives a picture of the element and its accessibility label and value
- You and Claude drive the same device; while the **Claude is using this device** badge shows, hold off tapping
- Closing or minimizing the pane keeps the device attached and usable by Claude unless it goes unused long enough to shut down; click **iOS Simulator** in the title bar to show it again
- Parallel sessions: with no simulator named, Claude picks a running one no other session is using (skipping in-use ones needs v18.35363.0+), though another session can install its build there once a response finishes; a named simulator is used even if in use. Name a different one per session, such as iPhone 17 and iPhone 17 Pro
- When every running simulator is in use, the limit is about one running simulator per 8 GB of Mac memory: below it Claude boots another; at it Claude boots a shut-down one you named or that the task needs, otherwise asks before booting (asking requires v18.35363.0+)
- Desktop shuts down simulators it booted when you quit the app, when you archive every session that attached the simulator, or 10 minutes after you detach a device; also after about 60 minutes without use once Claude is idle in every local session (about 10 minutes for all but the most recently used one when attached devices reach one per 8 GB; v19.9903.0+). Devices booted outside Desktop are never shut down automatically. The pane's shutdown button shuts down the attached device right away
- Consent: the first time Claude uses a device, the desktop app asks you to allow it (covers controlling that device and taking screenshots). Screenshots are sent to Anthropic and kept under your normal conversation retention settings, so don't sign in to real accounts on that device. To use a device without giving Claude access, click **Attach simulator**, then **Cancel** beside **Always allow**, or **Continue** followed by **Cancel** in the next dialog, depending on the button you see; click **Let Claude use it** later to give access
- Unless strict sandbox mode blocks them, three actions still follow the session's permission mode after you allow a device: opening a URL on the device, building the app (`xcodebuild`; checking an in-progress build doesn't prompt), and installing and launching the app
- Turn off access in the desktop app's settings. Organization-wide, the tools are off when `disableMobileSimulatorTools` is set, when the sandbox is required (`sandbox.enabled: true` and `sandbox.allowUnsandboxedCommands: false` in managed settings; Desktop v5.1231.0+, your own taps still work), or when Desktop's `allowedWorkspaceFolders` policy is set on the Mac (v5.1231.0+). `requireCoworkFullVmSandbox` disables the pane and tools entirely
- Strict sandbox mode in user, project, or local settings makes the simulator tools refuse build, run, and open URL actions. Either run the app from Xcode and have Claude tap and screenshot, or turn off **Strict sandbox mode** in **Settings > Code** / **Claude Code** and remove `"allowUnsandboxedCommands": false` from settings files (this also lets Claude retry shell commands outside the sandbox; a committed `.claude/settings.json` edit affects teammates)
- Troubleshooting: if the pane doesn't open, state the goal explicitly ("run the app in the iOS Simulator and tap through the signup flow"), confirm Xcode and iOS simulators are installed, check for policy, HIPAA, or third-party provider restrictions, and update to v1.24012.0 or later. If it says no simulators were found, download the iOS simulator runtime from Xcode's settings or run `xcodebuild -downloadPlatform iOS`
- Simulator devices: managed in Device Hub on Xcode 27, or under **Window > Devices and Simulators** on Xcode 26 and earlier
- tvOS and visionOS (Claude Desktop v18.35363.0+, plus the matching simulator runtime and a device created in Device Hub or **Devices and Simulators**; **Add simulator…** creates only iOS simulators): tell Claude which simulator to use. Apple TV uses the on-screen remote or arrow keys, **Return**, **Esc**; Apple Vision Pro uses click to tap and the **Look** / **Move** pads (Claude can't look around or move through the room)
- iPhone Duo: needs Claude Desktop v4.29.0 or later and Xcode 27.1 or later with its iOS simulator runtime (iOS 27.1). Name the device in your request, or pick it from the pane's device list (**Add simulator…** adds an iPhone Duo device type). Fold it with the three pose buttons next to the rotate button (**Closed**, **Half open**, **Open**; drag the slider above them for an angle in between), or ask Claude for a pose or a half-open hinge angle from 1 to 179 degrees. Before a layout check Claude may ask whether to export Xcode's agent skills to your personal skills folder, after which Claude Code loads them in your other projects too.
- Source: https://code.claude.com/docs/en/desktop-ios-simulator.md (fetched 2026-12-23)
- Source: https://code.claude.com/docs/en/desktop-ios-simulator.md (retrieved 2026-12-26; only the access-data item was added, so `last verified` is unchanged)

## Related

- [Desktop application](./desktop.md)
- [Get started with the desktop app](./desktop-quickstart.md)
