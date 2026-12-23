---
source: https://docs.grok.com/build/agents-window/cloud-agent/nested-virtualization
---

# Nested virtualization

Nested virtualization gives a Cloud Agent's VM hardware virtualization, so the agent can run VMs of its own. On Linux the agent gets `/dev/kvm` and can boot the Android emulator, QEMU, or Firecracker. On [Windows](./windows.md) it can run WSL 2 and Docker inside a WSL 2 distribution. You turn it on per [environment](https://docs.grok.com/build/agents-window/cloud-agent/setup).

## Signature / Usage

### When to turn it on

Turn it on when agents need to run a VM:

- The Android emulator, for instrumented and Espresso tests (`connectedAndroidTest`), installing and launching the app, and [computer use](https://docs.grok.com/build/agents-window/cloud-agent/capabilities#computer-use) on the running app.
- QEMU, Firecracker, and other tools that need KVM.
- WSL 2 on Windows, including Docker inside a WSL 2 distribution.

Gradle and Bazel builds, lint, and JVM unit tests don't need it. Leave it off for environments that don't run VMs, and their agents get a default VM.

### Turn it on

#### In the Cloud Agents dashboard

1. **Open the environment**

   Open the environment in the [Cloud Agents dashboard](https://grok.com/dashboard/cloud-agents).

2. **Turn on the switch**

   Under **Virtualization**, turn on **Nested virtualization**. Changing it starts a full rebuild of the environment.

3. **Start a new agent**

   When the Build succeeds, start a new agent. Agents that were already running keep the VM they started with.

When the dashboard doesn't let you start Builds for the environment, the switch doesn't start one. The change then reaches agents started afterwards, which start without the environment's Build until the next one succeeds.

#### In environment.json

Set `virtualization` in the environment's configuration or in a committed `.cursor/environment.json`:

```json
{
  "install": "./gradlew dependencies",
  "virtualization": "nested"
}
```

`virtualization` takes `"nested"` or `"default"`. Leaving it out is the same as `"default"`, a default VM. It works in Linux and Windows environments.

When the environment reads [a committed file](https://docs.grok.com/build/agents-window/cloud-agent/configuration-in-code), the dashboard shows the setting as read-only. Change it in the file on the default branch, then run a Build.

## Options / Props

### What the agent gets

On Linux, the agent's user can read and write `/dev/kvm` without `sudo`. Install the Android SDK and emulator in your `baseInstall` or `install` script. To check KVM from an agent:

```bash
[ -r /dev/kvm ] && [ -w /dev/kvm ] && echo "KVM ready"
"$ANDROID_HOME/emulator/emulator" -accel-check
```

`emulator -accel-check`, from the SDK's `emulator` folder, reports whether KVM is installed and usable.

On Windows, the VM has the WSL package and the Windows features WSL 2 needs, with no Linux distribution installed. To check it, install a distribution and read its kernel name, which ends in `microsoft-standard-WSL2`:

```powershell
wsl --install -d Ubuntu --no-launch
wsl -d Ubuntu -e uname -r
```

`wsl --install` downloads the distribution from releases.ubuntu.com. When the environment's network allowlist blocks that host, the command fails with `WININET_E_CANNOT_CONNECT`. Allow the host, or import a root file system you can download, such as the `ubuntu:24.04` image from Docker Hub saved as a `.tar` or `.tar.gz` file:

```powershell
wsl --import Ubuntu C:\wsl\Ubuntu C:\wsl\ubuntu-24.04-rootfs.tar.gz --version 2
wsl -d Ubuntu -e uname -r
```

Once the Windows hypervisor runs, Windows reports the CPU's virtualization as off or hidden, so check WSL 2 itself. A Windows agent can't run a VM inside its VM: a WSL 2 distribution has no `/dev/kvm`, and Hyper-V VMs, the Windows Hypervisor Platform, and the Android emulator don't start. Run the Android emulator in a Linux environment.

### How builds and agents pick it up

A VM gets nested virtualization when it starts, and a running agent never gains it. An agent that starts from a [Build](./builds.md) gets the setting that Build was made with, so after you change it, agents start with the old setting until the new Build succeeds.

- An agent you start from a draft Build gets the draft's setting, so you can try nested virtualization before you save it. This applies to agents started by the person who ran the draft Build.
- A fork keeps the VM of the agent it forks from.
- When the environment asks for nested virtualization but the agent can't get it, such as when the agent starts from a Build made without it, the agent starts on a default VM.
- The setup agent asks you before it turns nested virtualization on, and for an Android app it asks whether agents will run the emulator. It keeps an existing `virtualization` value when it updates the environment.

### Limits

- Linux and Windows environments only.
- It has no effect while your team requires [self-hosted machines](./self-hosted.md).
- VMs with nested virtualization run on machines that support it. When none is free, an agent can fail to start.

### Troubleshooting

**Why doesn't the agent have /dev/kvm?**

Check that the environment's **Nested virtualization** setting is on, or that `.cursor/environment.json` on the default branch sets `"virtualization": "nested"`, and that a Build succeeded after the change. Then start a new agent.

**Why does emulator -accel-check fail when /dev/kvm exists?**

Run `ls -l /dev/kvm` and check that the agent's user can read and write it. Include that output and the `-accel-check` output when you contact [support@x.ai](mailto:support@x.ai).

**Why did an agent with nested virtualization fail to start?**

When no machine with nested virtualization is free, the start can fail. Start the agent again. If its work doesn't need a VM, turn the setting off.

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/nested-virtualization (retrieved 2026-12-23)

## Related

- [cloud-agents index](./README.md)
