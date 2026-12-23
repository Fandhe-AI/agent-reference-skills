---
source: https://docs.grok.com/build/agents-window/cloud-agent/macos
---

# macOS Cloud Agents

Use macOS Cloud Agents to build and test Mac and iOS apps with Xcode and the iOS Simulator.

## Signature / Usage

### Getting started


Start a macOS agent from the [Agents Window](../agents-window/agents-window.md). You need a plan that includes [Cloud Agents](./overview.md#how-to-access) and, to work in a repository, a connected repository provider.

1. **Pick a project**

   In a new agent, choose **Start from scratch**, a repository, or a cloud environment.

2. **Run in the cloud**

   In the menu next to the branch, select **Cloud** under **Run on**.

3. **Choose macOS**

   Select the OS button next to **Cloud** (it shows **Ubuntu** by default), then select **macOS**.

4. **Send your task**

   Type your task and send it.

With **Start from scratch**, the agent's machine has no repository, because Grok Build doesn't create a draft repository on macOS. If you pick a repository that has no environment, Grok Build creates a macOS environment for it with no setup scripts, and agents started for that repository from Slack, GitHub, Linear, or automations can then run on macOS too.

If the repository already has an environment, the OS selector shows that environment's OS. Switch it to **macOS** to reuse or create a macOS environment for the repository. If you pick a saved cloud environment instead of a repository, the OS selector is locked to that environment's OS; to change it, see [Create a macOS environment](#create-a-macos-environment).

### Create a macOS environment

macOS environments use the same [setup](https://docs.grok.com/build/agents-window/cloud-agent/setup), [Builds](./builds.md), and secrets as Linux environments. The **Platform** setting picks the OS.

Create the environment first when you want its setup ready before agents start. Agents get your setup after the environment's first successful Build.


#### In the dashboard

1. **Create the environment**

   In the [Cloud Agents dashboard](https://grok.com/dashboard/cloud-agents), select **New environment**, pick your repositories, and name it.

2. **Set the platform**

   Set **Platform** to **macOS**. If you don't see **Platform**, set **environment.json location** to **None**.

3. **Choose who sets it up**

   Select **Start agent** to let an agent set it up, or **Skip & save** to set it up yourself. If **Start agent** isn't shown, select **Save**.

4. **Add scripts and secrets**

   If you set it up yourself, add your scripts and secrets; see [Scripts on macOS](#scripts-on-macos).

5. **Run a Build**

   Save your changes to start a Build, and follow it under **Builds**.

To switch an existing environment, open it and set **Platform** to **macOS**. This removes any Dockerfile, image, or snapshot.

#### Advanced: environment.json

Commit a `.cursor/environment.json` that sets `"platform": "macos"`, then create an environment from that repository and set its **environment.json location** to the file:

```json
{
  "platform": "macos",
  "macos": { "xcode": "26.6" },
  "install": "pnpm install --frozen-lockfile",
  "terminals": [{ "name": "Web app", "command": "pnpm dev" }]
}
```

How `platform` works:

- **Values**: `"ubuntu"`, `"windows"`, or `"macos"`. Without `platform`, the environment runs Ubuntu.
- **Not allowed on macOS**: `build`, `image`, and `snapshot`. Put your setup in `baseInstall` and `install` instead; see [How macOS builds work](#how-macos-builds-work).
- **`shell`**: leave it out. macOS runs your commands in bash, and `"powershell"` isn't allowed.
- **`baseInstall`**: the base layer of a macOS environment, in place of a Dockerfile, image, or snapshot.
- **Pinning Xcode**: `"macos": { "xcode": "<version>" }` makes that Xcode the default during a Build. The versions are `16.4`, `26.6`, `27.1`, and `27.2`; see [Choose an Xcode](#choose-an-xcode).
- **Which setting wins**: when an environment reads a committed file, the file decides the platform, not the dashboard.

## Options / Props

> [!NOTE]
> Beta
>
> macOS Cloud Agents are in beta. Behavior, [pricing, and limits](#pricing-and-limits) may change.

### The macOS machine

Every macOS agent runs on its own virtual machine. The table shows what's installed on it and which shell runs your environment's commands. To adapt Linux scripts, see [Scripts on macOS](#scripts-on-macos).

| Area | macOS Cloud Agents |
| :-- | :-- |
| Operating system | macOS 26 Tahoe on Apple silicon |
| Xcode | Xcode 27.2, the default, and Xcode 26.6, with iOS simulators (watchOS, tvOS, and visionOS runtimes are not preinstalled) |
| Installed tools | Homebrew, Node.js (with pnpm and Yarn), Python (with uv), Ruby (with CocoaPods), Go, Rust, Java, mise, Git LFS, and GNU tools with a `g` prefix |
| `baseInstall`, `install`, `start`, and `terminals` | `/bin/bash` (bash 3.2) |
| Agent's shell | bash |
| Terminal tab | zsh |
| Repositories | `/agent/repos/<repo>` |

When an agent sleeps, its machine keeps its files but not its memory. Processes and terminal sessions end, so start dev servers again after the agent wakes.

### Scripts on macOS

Your `baseInstall`, `install`, `start`, and `terminals` commands run in `/bin/bash`. Most Linux scripts work with small changes.

#### Write for bash 3.2

`/bin/bash` on macOS is bash 3.2. It has no `mapfile`, no associative arrays, and no `${var,,}`. Use `2>&1 |` in place of `|&`.

#### Set your own PATH

The login shell is zsh. Installers write `PATH` and other variables to `~/.zshrc` and `~/.zprofile`, which your scripts don't read. Set the variables your script needs in the script.

#### Use BSD or GNU tools

The default command-line tools are the BSD versions, so some GNU options fail. For example, `sed -i` needs a suffix argument, as in `sed -i ''`. The GNU tools are also installed with a `g` prefix, such as `gsed` and `gdate`.

#### Install packages

Install packages with Homebrew (`brew install`) as the normal user, without `sudo`. Linux-only commands such as `apt-get` don't work. Machine-wide installs, such as a `.pkg` or files under `/usr/local` or `/Library`, need root: run them with `sudo`. `sudo` doesn't ask for a password.

#### Choose an Xcode

Xcode 27.2 is the default, and Xcode 26.6 is also installed. Each installed Xcode is at `/Applications/Xcode-<version>.app`.

To pin an Xcode for the environment, set `"macos": { "xcode": "<version>" }` in `.cursor/environment.json` and run a Build. The pin takes effect through the Build, which makes that Xcode the default before `baseInstall` and `install` run. If the image doesn't include that version, the Build installs it with its iOS Simulator runtime, without an Apple ID. The versions are `16.4`, `26.6`, `27.1`, and `27.2`.

Don't switch or install Xcode in `baseInstall` or `install`. Agents that start before the first successful Build use the image's default Xcode. To use another installed Xcode before then, or for one command, set `DEVELOPER_DIR`:

```bash
DEVELOPER_DIR=/Applications/Xcode-26.6.app/Contents/Developer xcodebuild -version
```

An Xcode whose major version is lower than the macOS major version works from the command line only, with `xcodebuild` and `xcrun`; its app doesn't open. Your own scripts can't download Xcode from Apple, because the download needs an Apple ID. Simulator runtimes download without an account, as in `xcodebuild -downloadPlatform iOS`, but each is several GB.

### How macOS builds work

macOS Builds work as they do on Linux; see [Cloud Agent builds](./builds.md). Each macOS Build:

1. Starts from Grok Build's macOS image.
2. Clones your repositories.
3. Makes the pinned Xcode the default, if `macos.xcode` is set, and runs `baseInstall`.
4. Runs `install`.
5. Saves the disk.

Considerations:

- **Before the first successful Build:** macOS agents start from the plain image and run your `install` command at every start. A start fails when `install` runs for more than 90 minutes, a limit you can't change.
- **Install timeout:** in a Build, `baseInstall` and `install` share the Build's [Install timeout](./builds.md#manage-builds), which you can set from 5 to 300 minutes (90 by default).
- **Busy capacity:** when every Mac is in use, a Build waits for a free Mac instead of failing.
- **Missing saved image:** if a Build's saved image is missing or deleted, the next agent start falls back to the plain image.
- **Incremental builds:** macOS environments always run a full Build.
- **Secrets:** `install` gets the same secrets as on Linux; see [Secrets and network](#secrets-and-network).

### Secrets and network

Secrets reach your scripts and the agent as environment variables, and `install` gets the same secrets as on Linux; see [How secrets work with builds](./builds.md#how-secrets-work-with-builds). [Network access](https://docs.grok.com/build/agents-window/cloud-agent/security-network#network-access) modes and allowlists apply as they do on Linux. HTTP secrets don't apply; see [Feature support](#feature-support).

Teams with Privacy Mode, [Customer Managed Encryption Keys (CMEK)](../enterprise/privacy-and-data-governance.md#data-encryption), or a dedicated deployment can't run macOS agents yet.

Git access works for repositories on GitHub (github.com), Origin, and Bitbucket Cloud, with all of an agent's repositories on one Git host. GitHub Enterprise Server, GitLab, Azure DevOps, Bitbucket Data Center, workspaces with repositories on more than one Git host, and Git hosts that agents reach through a tunnel aren't supported on macOS yet.

### Feature support

The table shows which Cloud Agent features work on macOS. For shells, scripts, Builds, and secrets, see the sections above.

| Feature | macOS | Notes |
| :-- | :-- | :-- |
| [Computer use](https://docs.grok.com/build/agents-window/cloud-agent/capabilities#computer-use) | Supported | |
| [Remote desktop control](https://docs.grok.com/build/agents-window/cloud-agent/capabilities#remote-desktop-control) | Supported | |
| Shared terminal sessions | Supported | Sessions end when the agent sleeps |
| Hooks in `.cursor/hooks.json` | Supported | Run in bash; team hooks marked only for Windows are skipped |
| Rules and skills | Supported | |
| Forks | Not yet | A fork starts on a new machine without the source machine's files |
| Snapshots, Dockerfiles, and custom images | Not yet | Use `baseInstall` and `install` |
| Docker and nested virtualization | Not yet | Use a Linux environment |
| HTTP secrets, team header rules, and extra trusted CA certificates | Not yet | Use ordinary secrets |
| AWS IAM roles | Not yet | The agent doesn't start when a role applies |
| Signed commits | Not yet | Pushes to a repository that requires signed commits fail |

A macOS agent's machine runs for at most 7 days.

### Pricing and limits

macOS Cloud Agents are available on every [plan that includes Cloud Agents](../agents-window/models-and-pricing.md#plans), at no extra cost during beta. Fair use and capacity limits apply, and Grok Build may throttle or restrict abusive usage.

### Troubleshooting

**Why do I see "macOS environments boot a fixed image and cannot set build, image, or snapshot"?**

Remove `build`, `image`, and `snapshot` from the environment's configuration or from `.cursor/environment.json`.

**Why do I see "macOS environments run their scripts in bash, so "shell" can't be "powershell""?**

Remove `shell` from the environment's configuration or from `.cursor/environment.json`.

**Why do I see "macOS environments cannot be set up by an agent yet"?**

The setup agent can't set up this environment yet. Configure the environment yourself; see [Create a macOS environment](#create-a-macos-environment).

**Why do I see "macOS machines are not available for this account"?**

Grok Build can't start a macOS machine for this agent. This happens with Privacy Mode or a dedicated deployment; see [Secrets and network](#secrets-and-network). Use a Linux environment, or email [support@x.ai](mailto:support@x.ai).

**Why do I see "macOS cloud agents are not available for a team with a customer-managed encryption key"?**

Your team encrypts Cloud Agent data with its own key ([CMEK](../enterprise/privacy-and-data-governance.md#data-encryption)), and that key can't encrypt a macOS agent's machine yet. Use a Linux environment.

**Why do I see "No capacity is available for this machine type"?**

Every macOS machine is in use. Try again later.

**Why did my dev server stop?**

The agent slept, and its processes ended. Start the server again, or add it to `terminals` so it starts with each agent.

**Why is the agent running Linux?**

Check that the environment's **Platform** is **macOS**, or that `.cursor/environment.json` on the branch the agent used sets `"platform": "macos"`. Agents started without a chosen environment use the [environment resolution order](https://docs.grok.com/build/agents-window/cloud-agent/configuration-in-code#environment-resolution-order).

**Why is an agent running on macOS?**

Agents started from Slack, GitHub, Linear, or automations use the [environment resolution order](https://docs.grok.com/build/agents-window/cloud-agent/configuration-in-code#environment-resolution-order). A personal or team macOS environment for a repository can make those agents run on macOS. To stop this, open that environment and set **Platform** to **Ubuntu**.

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/macos (retrieved 2026-12-23)

## Related

- [cloud-agents index](./README.md)
