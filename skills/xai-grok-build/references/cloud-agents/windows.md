---
source: https://docs.grok.com/build/agents-window/cloud-agent/windows
---

# Windows Cloud Agents

Cloud Agents can also run on Windows, each on its own isolated Windows virtual machine, using the same environments, Builds, and secrets as Linux Cloud Agents; the environment's platform decides which one an agent runs.

## Signature / Usage

Commit a `.cursor/environment.json` that sets `"platform": "windows"`, then create an environment from that repository and set its **environment.json location** to the file:

```json
{
  "platform": "windows",
  "install": "pnpm install --frozen-lockfile",
  "terminals": [{ "name": "Web app", "command": "pnpm dev" }]
}
```

PowerShell keeps going after a program fails, and only the last program's exit code reaches the Build, so check the exit code after each program:

```powershell
pnpm install --frozen-lockfile
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
pnpm build
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
```

Installers that need administrator rights elevate without a prompt; to elevate your own step, use `Start-Process -Verb RunAs -Wait -PassThru` and check the exit code (`3010` also means success for MSI installers):

```powershell
$p = Start-Process msiexec.exe -ArgumentList '/i', 'build-tools.msi', '/qn' -Verb RunAs -Wait -PassThru
if ($p.ExitCode -ne 0 -and $p.ExitCode -ne 3010) { exit $p.ExitCode }
```

## Options / Props

| Area | Windows Cloud Agents |
| :-- | :-- |
| Operating system | Windows Server 2022 Datacenter |
| Installed tools | Git for Windows and winget, plus Node.js (with pnpm and Yarn), Python 3, GNU make, and FFmpeg once a Build succeeds |
| `baseInstall`, `install`, `start`, and `terminals` | Windows PowerShell 5.1 by default; Git Bash with `"shell": "bash"` |
| Agent's shell | Windows PowerShell 5.1 |
| Repositories | `C:\agent\repos\<repo>` |

| Feature | Windows | Notes |
| :-- | :-- | :-- |
| Computer use and screen recording | Supported | |
| Remote desktop control | Supported | |
| Shared terminal sessions | Supported | PowerShell and Git Bash |
| Forks | Supported | Processes your `start` command started keep running |
| Hooks in `.cursor/hooks.json` | Supported | Run in PowerShell; team hooks marked only for Linux are skipped |
| Rules and skills | Supported | |
| Snapshots, Dockerfiles, and custom images | Not yet | Use `baseInstall` and `install` |
| Docker, WSL, and nested virtualization | Not yet | Use a Linux environment |
| HTTP secrets, team header rules, and extra trusted CA certificates | Not yet | Use ordinary secrets |
| AWS IAM roles | Not yet | The agent doesn't start when a role applies |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/windows (retrieved 2026-12-10)
- Available to a limited set of accounts: if the **Platform** setting is missing or **Windows** shows "Not enabled for you", you don't have access; ask support@x.ai.
- Dashboard path: **New environment**, pick repositories, name and scope, **Skip & save**, then open the environment and set **Platform** to **Windows** (this removes any Dockerfile, image, or snapshot); edit scripts and add secrets; saving starts a Build. A successful Build is needed before agents get your setup.
- `platform` is `"ubuntu"` (default when omitted) or `"windows"`. `build`, `image`, and `snapshot` aren't allowed on Windows; use `baseInstall` and `install`. `shell` (Windows only) is `"powershell"` (default) or `"bash"` (Git Bash). When an environment reads a committed file, the file decides the platform, not the dashboard.
- Scripts: `npm`, `pnpm`, `pip`, and `go` work in either shell; Linux-only commands such as `apt-get` don't (use winget or the vendor's installer). Windows Server 2022 has no `sudo`. If the environment uses a network allowlist, add installers' download hosts (winget downloads from `cdn.winget.microsoft.com`).
- Builds: start from Grok Build's Windows image, clone repositories, run `baseInstall`, run `install`, save the disk. Before the first successful Build, agents start from the plain image, skip `install`, and can't use computer use. Incremental builds work with one difference (see builds-incremental.md). The agent's git token is stored inside the VM.
- Troubleshooting: "Windows cloud agents are not enabled for this account" means switch **Platform** back to **Ubuntu** or remove `"platform": "windows"`; "Windows environments boot a golden disk and cannot set build, image, or snapshot" means remove those keys; "Windows environments cannot be set up by an agent yet" means configure it yourself; an agent running Linux means check **Platform** or the branch's `.cursor/environment.json`; an agent unexpectedly on Windows can come from a personal Windows environment via the environment resolution order; computer use needs a successful Build, then a new agent.
- Distinct from Windows app tooling skills in this repository and from Claude Code, OpenAI Codex, and OpenCode; this page describes Grok Build Cloud Agents VMs only. The source text still contains Cursor names (`.cursor/`).

## Related

- [setup.md](./setup.md)
- [builds.md](./builds.md)
- [builds-incremental.md](./builds-incremental.md)
- [security-network.md](./security-network.md)
