---
source: https://docs.grok.com/build/agents-window/agent/security/run-modes
---

# Run modes

Run Modes control how the Grok Build agent runs tool calls and when Grok Build interrupts you for approval, for shell commands, MCP tools, and Fetch calls. This page covers the Agents Window; for the Terminal UI see Permissions in the Terminal UI (https://docs.grok.com/build/features/permissions).

## Signature / Usage

Configure in the desktop application under **Settings > Agents > Approvals & Execution**. Auto-review reads `permissions.json`:

```json
{
  "autoRun": {
    "allow_instructions": [],
    "block_instructions": [
      "Every AWS CLI command should go through approval first.",
      "Every command that modifies Kubernetes resources should go through approval first."
    ]
  }
}
```

Sandbox read access in `sandbox.json`:

```json
{
  "readBoundary": "workspace",
  "additionalReadPaths": ["/opt/shared/design-tokens", "~/notes/*.md"]
}
```

## Options / Props

### Modes

| Mode | What runs without asking | Sandbox | Classifier | Use it when |
| :--- | :--- | :--- | :--- | :--- |
| **Auto-review** | Allowlisted calls run immediately. Other shell commands run in the sandbox when possible. Calls that do not use the sandbox go to the Auto-review classifier. | Yes, for shell commands | Yes | You want fewer prompts with a safety review before higher-risk calls run. |
| **Allowlist** | Actions in your allowlist run without approval. With sandboxing enabled, supported shell commands can run in the sandbox. | Optional, for shell commands | No | You want deterministic behavior with a small set of trusted repeat actions. |
| **Run Everything** | Every tool call runs automatically. | No | No | You accept the risk and want zero prompts. |

### Configuration files

| Location | Scope |
| :--- | :--- |
| `~/.cursor/permissions.json` | Applies to all project directories on your machine. |
| `<project-dir>/.cursor/permissions.json` | Applies to one project directory. Commit it when the project should share the same guidance. |
| `~/.cursor/sandbox.json` | Applies to all project directories on your machine. |
| `<project-dir>/.cursor/sandbox.json` | Applies to one project directory. Commit it when the project should share the same sandbox rules. |

### Sandbox default behavior for terminal commands

| Access | Default sandbox behavior for terminal commands |
| :--- | :--- |
| **Workspace files** | Read and write access inside the workspace. `.cursorignore` can hide files from the agent. |
| **Protected paths** | Grok Build protects paths like `.git/config`, `.git/hooks`, `.vscode`, `.cursorignore`, and sensitive Grok Build config files. |
| **Network** | Blocked by default, then opened by your network mode and `sandbox.json`. |
| **Temporary files** | With Read access set to **System**, sandboxed commands can write to the host's `/tmp` and platform temp directories. With Read access set to **Workspace**, they get a private temp folder for the project in `$TMPDIR` instead, and that folder keeps its files between commands. Set `disableTmpWrite` to `true` in `sandbox.json` to turn off temp writes in both modes. With Workspace on Linux, set `privateTmp` to `true` in `sandbox.json` to make `/tmp` inside sandboxed commands that same private folder. |

### Read access (requires Grok Build 3.23 or later)

| Mode | Behavior |
| :--- | :--- |
| **System** | The agent can read files outside the workspace without approval. This is the default. |
| **Workspace** | The agent reads freely inside the workspace. Anything outside needs your approval unless it's on your Read Allowlist. |

### Network access

| Mode | Behavior |
| :--- | :--- |
| **sandbox.json Only** | Network is limited to domains in your `sandbox.json` allowlist. Grok Build defaults are not added. |
| **sandbox.json + Defaults** | Your allowlist plus Grok Build's built-in defaults for common package managers and language tools. This is the default. |
| **Allow All** | All network access is allowed in the sandbox, regardless of `sandbox.json`. |

### Sandbox environment variables

| Variable | Platforms | Description |
| :--- | :--- | :--- |
| `CURSOR_SANDBOX` | macOS, Linux | Set to `"seatbelt"` (macOS) or `"native"` (Linux) when the process is running inside the sandbox. |
| `CURSOR_ORIG_UID` | macOS, Linux | The UID of the user who launched Grok Build, captured before the sandbox applies any namespace or identity changes. |
| `CURSOR_ORIG_GID` | macOS, Linux | The GID of the user who launched Grok Build, captured before sandbox identity changes. |
| `CURSOR_SANDBOX_LANDLOCK_STATUS` | Linux | Reports the active sandbox backend: `fully_enforced` (Landlock), `bubblewrap` (Bubblewrap fallback). Useful for diagnostics. |

### Other protections

| Protection | What it does |
| :--- | :--- |
| **Browser Protection** | Prevents the agent from automatically running Browser tools. |
| **File-Deletion Protection** | Prevents the agent from automatically deleting files, including `rm` commands. |
| **External-File Protection** | Prevents the agent from automatically creating, modifying or deleting files outside the workspace. |

### Changelog

| Grok Build version | Date | Change |
| :--- | :--- | :--- |
| **3.23** | Oct 1, 2026 | Read access added a Workspace mode that asks before the agent reads files outside the workspace, with a Read Allowlist and a team read policy. |
| **3.6** | May 29, 2026 | Auto-review shipped as the recommended default. |
| **3.5** | May 22, 2026 | **Ask Every Time** was deprecated. New users cannot choose it. Use **Allowlist** with an empty allowlist for the same behavior. **Run in Sandbox** was folded into **Allowlist** with sandboxing enabled. |

## Notes

### How Auto-review works

- Applies to shell, MCP, and Fetch tool calls. Allowlisted calls run outside the sandbox; other shell commands run in the sandbox when they can; shell commands that can't use the sandbox, sandboxed commands that fail, and other calls go to an LLM classifier on the Grok Build backend. A sandboxed command that fails on a sandbox restriction can be rerun outside the sandbox, and the classifier reviews that rerun.
- The classifier can make read-only `ReadFile`, `Grep`, `Glob`, and `ListDir` calls on your machine. When it blocks a call, Grok Build can try another approach or show you an approval prompt.
- Auto-review is not a security boundary; the classifier can allow a call you would have blocked or block one you would have allowed.
- Classifier models: today Gemini 3.5 Flash Lite, with Haiku as the fallback. Enterprise model access controls apply to both. Keep Claude 4.5 Haiku allowed for the team; blocking it can disable Auto-review in **Settings > Agents > Approvals & Execution** and members then use Allowlist. If Auto-review is grayed out, enable Claude 4.5 Haiku in Team Settings, fully quit and reopen Grok Build. Gemini 3.5 Flash Lite is only available in Grok Build as a model for Auto-review.
- Configuration is not required. You can ask the Grok Build agent to edit `permissions.json`. If both files exist they are merged; a team Auto-review configuration defined in the dashboard takes priority and the user-level and project-level files are ignored. `allow_instructions` describe actions Auto-review should lean toward allowing; `block_instructions` describe actions it should lean toward blocking.
- `permissions.json` steers which calls Auto-review runs automatically and which it reviews; `sandbox.json` controls what a sandboxed command can reach. Neither is needed to get started.

### Sandboxing

- Grok Build Nightly reads the per-user file from `~/.cursor-nightly/sandbox.json`. The legacy CLI (`cursor-agent`) always reads `~/.cursor/sandbox.json`. The project-level file works in every build. For the Grok Build Terminal UI (`grok`), configure sandboxing under `[sandbox]` in `config.toml`. If both files exist they are merged with the project-level file taking priority; team-admin policies and hardcoded security rules layer on top.
- Some commands need full system access and bypass the sandbox; Grok Build indicates this and asks for approval.
- macOS: Seatbelt through `sandbox-exec` (Grok Build v2.0 or later, no extra setup). Linux: Landlock and seccomp; requires kernel 6.2 or later with Landlock v3 support (`CONFIG_SECURITY_LANDLOCK=y`) and unprivileged user namespaces enabled. If requirements are not met, Grok Build falls back to asking for approval before running commands.
- Read allowlist: absolute folder paths allow everything under them; globs with `*` allow matching files (sandboxed commands can't match globs, so they get read access to the pattern's parent folder); `~` expands to the home directory. A value in `sandbox.json` replaces the one in Grok Build settings, and the project file wins over the per-user file. Read access doesn't apply in Run Everything mode. In the legacy CLI (`cursor-agent`), set `sandbox.readBoundary` in `cli-config.json` and add `Read(...)` entries to `permissions.allow`; `sandbox.json` overrides both.
- Team read policy: Enterprise admins can set it in Team Settings > Security & automation, or for an organization group. **Read Controls** modes: System (member's choice) or Workspace (for every member). The team **Read Allowlist** adds to each member's own list; turn off **Read Control User Extensions** to apply only the team list.
- Linux UID: the sandbox remaps the process to UID 0 inside a user namespace, so `id -u` and `$UID` return 0. Read `CURSOR_ORIG_UID` and `CURSOR_ORIG_GID` for the host IDs. The `${CURSOR_ORIG_UID:-$(id -u)}` fallback also works outside the sandbox where the variables are not set.
- Team controls: admins can override available modes, configure sandbox networking rules, and set a team read policy in the web dashboard; team settings take precedence over individual and project configuration.
- Cloud Agents do not use Run Modes; they run inside their own dedicated machine and never ask you to approve an action.
- The source text still contains Cursor names, paths and URLs (`~/.cursor/`, `cursor-agent`, `CURSOR_*` variables, downloads.cursor.com).
- Distinct from Claude Code, OpenAI Codex, and OpenCode permissions and sandbox; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/agent/security/run-modes (retrieved 2026-12-24; product naming re-checked against the source 2026-12-10)

### Linux AppArmor setup (remote environments and legacy CLI only)

Local desktop installations need no setup; the desktop package ships the AppArmor profile. If sandbox creation fails with a user-namespace permissions error on a distribution that restricts user namespaces through AppArmor, install the package, then restart Grok Build or your CLI session.

Debian / Ubuntu:

Adapted (not in the official docs): the `sudo dpkg -i` install command is omitted; install the downloaded package with administrator privileges.

```bash
curl -fsSL https://downloads.cursor.com/lab/enterprise/cursor-sandbox-apparmor_0.6.0_all.deb -o cursor-sandbox-apparmor.deb
```

RHEL / Fedora:

Adapted (not in the official docs): the `sudo rpm -i` install command is omitted; install the downloaded package with administrator privileges.

```bash
curl -fsSL https://downloads.cursor.com/lab/enterprise/cursor-sandbox-apparmor-0.6.0-1.noarch.rpm -o cursor-sandbox-apparmor.rpm
```

### Docker and container automation

Because the sandbox remaps the UID on Linux, use the `CURSOR_ORIG_*` variables:

```bash
docker run --rm \
  --user "${CURSOR_ORIG_UID:-$(id -u)}:${CURSOR_ORIG_GID:-$(id -g)}" \
  -v "$PWD:/work" -w /work \
  my-image build
```

### Default allowed network domains

Default domains for **sandbox.json + Defaults**:

```text
*.cloudflarestorage.com
*.docker.com
*.docker.io
*.googleapis.com
*.githubusercontent.com
*.gvt1.com
*.public.blob.vercel-storage.com
*.yarnpkg.com
alpinelinux.org
anaconda.com
apache.org
apt.llvm.org
archive.ubuntu.com
archlinux.org
awscli.amazonaws.com
azure.com
binaries.prisma.sh
bitbucket.org
centos.org
cloudflarestorage.com
cocoapods.org
codeload.github.com
cpan.org
crates.io
debian.org
dl.google.com
docker.com
docker.io
dot.net
dotnet.microsoft.com
eclipse.org
fedoraproject.org
files.pythonhosted.org
fonts.gstatic.com
gcr.io
ghcr.io
github.com
gitlab.com
golang.org
google.com
goproxy.io
gradle.org
haskell.org
hashicorp.com
hex.pm
index.crates.io
java.com
java.net
json-schema.org
json.schemastore.org
k8s.io
launchpad.net
maven.org
mcr.microsoft.com
metacpan.org
microsoft.com
mise.run
nodejs.org
npm.duckdb.org
npmjs.com
npmjs.org
nuget.org
oracle.com
packagecloud.io
packages.microsoft.com
packagist.org
pkg.go.dev
playwright.azureedge.net
ppa.launchpad.net
proxy.golang.org
pub.dev
public.blob.vercel-storage.com
public.ecr.aws
pypa.io
pypi.org
pypi.python.org
pythonhosted.org
quay.io
registry.npmjs.org
registry.yarnpkg.com
repo.maven.apache.org
ruby-lang.org
rubygems.org
rubyonrails.org
rustup.rs
rvm.io
security.ubuntu.com
sh.rustup.rs
sourceforge.net
spring.io
static.crates.io
static.rust-lang.org
sum.golang.org
swift.org
ubuntu.com
visualstudio.com
yarnpkg.com
ziglang.org
```

## Related

- [Agent security](./agent-security.md)
- [MCP](./mcp.md)
