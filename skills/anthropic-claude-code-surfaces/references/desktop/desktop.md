<!-- source: https://code.claude.com/docs/en/desktop.md / last verified: 2026-12-23 -->

# Desktop application

Full reference for the **Code** tab of Claude Desktop: parallel sessions with Git isolation, drag-and-drop pane layout, integrated terminal and file editor, side chats, computer use, voice calls, visual diff review, app previews, PR monitoring, connectors, and enterprise configuration.

## Signature / Usage

Each conversation in the Code tab is a **session**: its own chat history, project folder, and code changes. Configure four things before sending the first message: **Environment** (Local / Cloud / SSH / WSL), **Project folder**, **Model**, and **Permission mode**. If the prompt box is in the middle of the window, use the menus under it instead (see Centered prompt box below).

```text
Environment: Local | Cloud | SSH connection | WSL (Windows)
Project folder: <path or repo>
Model: <model picker in the row under the prompt box>
Permission mode: Manual | Accept edits | Plan | Auto | Bypass permissions
```

Preview server configuration lives in `.claude/launch.json` at the project root:

```json
{
  "version": "0.0.1",
  "configurations": [
    {
      "name": "my-app",
      "runtimeExecutable": "npm",
      "runtimeArgs": ["run", "dev"],
      "port": 3000
    }
  ]
}
```

## Options / Props

### Permission modes

| Mode | Settings key | Behavior |
|------|-------------|----------|
| Manual | `default` | Claude asks before editing files or running commands; default mode |
| Accept edits | `acceptEdits` | Auto-accepts file edits and common filesystem commands; still asks before other terminal commands |
| Plan | `plan` | Reads files and runs commands to explore, then proposes a plan before starting the work |
| Auto | `auto` | Runs without routine prompts; a background classifier checks actions such as shell commands and network requests against your request. Requires Claude Opus 4.6 or later, Sonnet 4.6 or later, Haiku 5.5, or a Fable model; no separate Settings toggle. Admins can turn it off with `disableAutoMode` |
| Bypass permissions | `bypassPermissions` | Skips most permission prompts; checks can still stop actions no mode auto-approves and desktop actions such as deleting a session (archiving one is not prompted). Equivalent to `--dangerously-skip-permissions`. Enable "Allow bypass permissions mode" in **Settings > Code** or **Settings > Claude Code** on Pro, Max, and Ultra; on Team and Enterprise there is no Settings toggle and organization policy controls it. Only for sandboxed containers or VMs |

A mode you pick in a local session is remembered per folder and outranks a `defaultMode` in the project's `.claude/` settings, except Plan, which applies to the current session only. A new local session can still start in a `defaultMode` from `~/.claude/settings.json` or managed settings, so check the selector before the first message. Cloud sessions support Accept edits (corresponds to `default`; file edits are pre-approved), Plan, and Auto (not Bypass permissions, including in a self-hosted environment). The selector lists `dontAsk` for a new local, SSH, or WSL session only when `permissions.defaultMode` is `dontAsk` in server-managed settings, the computer's managed settings, or (local only) `~/.claude/settings.json`; it needs Claude Desktop v18.57950.0+ in a WSL session and v5.11492.0+ with a third-party provider. You can also set the mode from **Permission mode** in the prompt box's **+** menu. Earlier versions labeled the modes Ask permissions, Auto accept edits, and Plan mode.

### `.claude/launch.json` configuration fields

| Field | Type | Description |
|------|------|-------------|
| `name` | string | Unique identifier for this server |
| `runtimeExecutable` | string | Command to run, e.g. `npm`, `yarn`, `node` |
| `runtimeArgs` | string[] | Arguments passed to `runtimeExecutable` |
| `port` | number | Port the server listens on; defaults to 3000 |
| `cwd` | string | Working directory relative to project root; use `${workspaceFolder}` for project root |
| `env` | object | Extra environment variables (no secrets; use local environment editor for secrets) |
| `autoPort` | boolean | `true` finds a free port automatically; `false` fails on conflict (use when OAuth callbacks or CORS allowlists need an exact port); unset gives the next free port, except when started through an `npm`/`yarn`/`pnpm`/`bun` script with a hardcoded or uninspectable port not passed in `runtimeArgs`, where the server stays stopped. Before Claude Desktop v2.37337.0, unset asks once and saves the answer |
| `program` | string | Standalone script to run with `node` (alternative to `runtimeExecutable`) |
| `args` | string[] | Arguments passed to `program` |
| `url` | string | Address the preview opens instead of `http://localhost:<port>`; localhost URLs must match origin/port exactly, external URLs prompt once |

### Enterprise managed settings keys

| Key | Description |
|------|-------------|
| `permissions.disableBypassPermissionsMode` | `"disable"` prevents enabling Bypass permissions mode |
| `disableAutoMode` | `"disable"` removes Auto from the mode selector. Also accepted under `permissions` |
| `autoMode` | Customize auto mode classifier trust/block rules |
| `browserExternalPageTools` | `"disabled"` blocks Claude's tools on external Browser pane pages; users can still browse, local dev server previews unaffected |
| `disableMobileSimulatorTools` | `true` (JSON boolean; the string `"true"` is ignored) blocks Claude's iOS Simulator tools; the pane stays usable for the user's own taps |
| `allowMobileSimulatorToolsOutsideSandbox` | JSON boolean `true` keeps Claude's iOS Simulator tools on where managed settings require the sandbox; set it wherever you require the sandbox. Build scripts and apps Claude runs with those tools then run on the Mac outside the sandbox. Requires Claude Desktop v5.1231.0+ (see `desktop-ios-simulator.md`) |
| `disableBrowserExternalNavigation` | `true` (JSON boolean) blocks all external navigation in the Browser pane for users and Claude; localhost previews unaffected; HTML previews in SSH/WSL sessions don't run scripts |
| `disableRemotePreviewScripts` | `true` (JSON boolean) turns off only scripts in HTML previews in SSH and WSL sessions. Not read from the remote machine or WSL distribution. Requires Claude Desktop v5.1231.0+ |
| `sshConfigs` | Pre-configure SSH connections. Users can't delete managed connections or edit anything but their own **Worktree folder** (details in `desktop-ssh-admin.md`) |
| `sshHostCommands` | SSH connections whose host comes from a command; ignored in server-managed settings. Requires Desktop v3.6556.0+ (macOS/Linux) or v4.16336.0+ (Windows, where Desktop must also connect through the OpenSSH client), Claude account sign-in (details in `desktop-ssh-admin.md`) |
| `sshHostAllowlist` | Restrict SSH sessions to hostname patterns; empty array disables SSH sessions. Managed settings only (details in `desktop-ssh-admin.md`) |
| `disableDesktopLocalSessions` | `true` (JSON boolean) turns off Code sessions that run on the device, leaving SSH and cloud sessions. Managed settings only. Requires Claude Desktop v1.37937.0+ |
| `disableSshSavedPasswords` | JSON boolean `true` stops Desktop offering to remember SSH passwords and from using saved ones (does not delete them). Managed settings only; with server-managed settings set it in both places. Requires Claude Desktop v1.49585.0+ |
| `managedMcpServers` | Push MCP server configs to all users (third-party deployments only). Each entry sets a transport of `"http"`, `"sse"`, or `"stdio"`, connection details, and optionally a `toolPolicy` map restricting which tools users can invoke. Deliver through the managed settings file, MDM, or a Claude apps gateway policy's `desktop` block (the gateway server needs Claude Code v2.1.232+). Claude Code reads a same-named setting of its own with a different entry shape |

Feature-off keys (`browserExternalPageTools`, `disableMobileSimulatorTools`, `disableBrowserExternalNavigation` need Desktop v4.4212.0+; `disableRemotePreviewScripts` needs v5.1231.0+) set in a computer's highest-ranked MDM policy or managed settings file stay off even if server-managed settings leave them unset. Don't use a user-level `HKCU` registry value for this.

## Notes

- In `.claude/launch.json`, top-level `autoVerify: false` disables automatic post-edit verification (screenshots, error checks) per project
- File transfers: connectors can receive local files or offer files to save (not with `-p`); Claude asks before the first file to each connector, and on Team and Enterprise an owner turns on **File transfers** (changelog 2.1.354)
- Worktrees are stored in `<project-root>/.claude/worktrees/` by default; each session gets its own isolated worktree copy of the project
- Cloud sessions run on Anthropic-managed VMs and continue after closing the app; SSH sessions run on a remote machine you connect to (see `desktop-ssh.md`); WSL sessions run inside a WSL 2 distribution (see `desktop-wsl.md`)
- Computer use is a research preview (macOS 14+ and Windows; Pro, Max, or Ultra; public beta on Team and Enterprise, which needs Claude Desktop v18.33141.0 or later and an Owner turning it on at Organization settings > Capabilities; some organizations can't turn it on) that controls the actual desktop and is off by default: turn on **Enable computer use** under **Settings > Capabilities** (macOS also needs Accessibility and Screen Recording permissions). Claude prefers connectors, Bash, Claude in Chrome, and the iOS Simulator pane before screen control. Per-app access tiers are fixed by app category: View only (browsers, trading platforms), Click only (terminals, IDEs), Full control (everything else); approvals last for the session
- Desktop and CLI share configuration files (`CLAUDE.md`, `~/.claude/settings.json`, `~/.claude.json`, `.mcp.json`, hooks, skills) but Desktop lacks `--print`/scripting, agent teams, and full third-party provider routing by default
- `/desktop` in the CLI moves a terminal session into Desktop: macOS, Windows, and Linux outside WSL, with a Claude subscription, or with a Claude Console account or API key (v2.1.347+, or v2.1.339+ with feature-flag fetching on; not through an LLM gateway). Not available on a third-party provider or in a Claude apps gateway session
- `claude --desktop` (v2.1.285+) opens Desktop from your shell without starting a terminal session; add `--continue` for the most recent conversation in this directory, or `--resume <session-id>` (the ID from `/status`; a name doesn't work). Inside Desktop, `/resume` picks up a session started from the CLI (local sessions only, not SSH, WSL, or cloud)
- On macOS 15 or later, and on Windows with a Pro, Max, or Ultra plan, computer use can also run in the background in approved apps while you keep working. Computer Use isn't available in the Linux desktop app
- Panes such as the diff or terminal can pop out into their own window and dock back
- When one body of work needs many cloud sessions, use a project: Claude starts and tracks the sessions for you from one conversation (see `claude-projects.md`)
- Source: https://code.claude.com/docs/en/desktop.md (fetched 2026-12-23)
- The first block under Signature / Usage is an editorial outline of the official UI steps, not an official example.
- Source: https://code.claude.com/docs/en/changelog.md (2.1.354, fetched 2026-12-23)

### Layout and workspace

- Centered prompt box: the folder menu (first control under the box) picks the folder, with cloud repositories under **Repositories** and saved environments under **Environments**; the **Runs on** menu (second control) picks **Local** or **Cloud**, with SSH and WSL under **Other machines**, and has **Branch** and **Worktree** at the bottom for one local Git folder
- Voice call (public beta on Pro, Max, Ultra, and Team): **Talk to Claude** in the prompt box, **End call** to hang up; answer permission prompts and plan approvals on screen
- Current layout: environment selector, project folder, **Worktree** toggle, permission mode, and model sit in the row under the prompt box; saved local and SSH environments and the session details panel exist only here. If a new session shows the environment above the prompt box you have the earlier layout: update Desktop to v2.37337.0+ (v3.1623.0+ with a third-party provider on your computer; v4.29.0+ with a third-party provider on your organization's infrastructure)
- Pane layout, terminal, file editor, and view modes require Claude Desktop v1.2581.0+. Panes: chat, diff, browser, terminal, file, plan, tasks, subagent, and the iOS Simulator on macOS. Close the focused pane with **Cmd+\\** / **Ctrl+\\**; the **Minimize** pane button needs v4.0.0+ (v5.11492.0+ with a third-party provider; not in a cloud session's Browser pane). The terminal is available in local and SSH sessions, but not in some WSL sessions or some SSH sessions on a Windows remote machine. In SSH sessions on a Linux machine and in WSL sessions you can edit most text files (v19.28495.1+); cloud sessions, SSH sessions on macOS or Windows machines, and third-party provider SSH/WSL sessions are view-only. File pane edits auto-save unless **Auto save** is unchecked in the pane's **⋯** menu
- Shortcuts (macOS keys; on Windows/Linux **Cmd** becomes **Ctrl**, **Cmd+Option** becomes **Alt**): **Cmd+/** show shortcuts, **Cmd+N** new session, **Cmd+Shift+D** diff pane, **Cmd+Shift+B** Browser pane, **Cmd+Shift+S** select element in the Browser, **Ctrl+\`** terminal, **Cmd+;** side chat (or `/btw`), **Ctrl+O** cycle view modes (Normal / Thinking / Verbose; also under the session's **⋯** menu > **Transcript view** or **View options**), **Cmd+Shift+M** / **Cmd+Shift+I** / **Cmd+Shift+E** permission mode / model / effort menus, **Cmd+Option+1-9** select environment on the new session screen, **Cmd+Ctrl+W** take the focused session out of split view. `Shift+Tab` doesn't cycle permission modes in Desktop
- Split view: hold **Option** (macOS) or **Alt** (Windows) and click a session, or right-click the session and choose **Open in** > **Split view** / **New window**
- Check context with the **Context** card (current layout) or the usage ring; `/context` prints a per-category breakdown, `/compact` summarizes early
- Side chats (local, SSH, WSL) read the main thread but add nothing back and aren't saved to disk. The tasks pane (**Background tasks** from the side panel or **View options** in the title bar's **⋯** menu) shows subagents, background shell commands, and dynamic workflows
- Code review: `/code-review` shows a **Code review** card in local, SSH, and WSL sessions with **Walk through in diff** and **Apply fixes**
- PR monitoring (**⋯** menu beside the PR title in the **Changes** card): **Auto-fix** (also addresses new review comments, left by someone other than you, from authors with push access or a GitHub App) and **Merge when ready** (GitHub auto-merge; squash unless the repository disallows it or the base branch uses a merge queue; in SSH and WSL sessions only for github.com PRs that list your account as the author). Requires the GitHub CLI (`gh`) installed and authenticated; in SSH sessions set up `git` and `gh` on the remote machine yourself. **Auto-archive sessions after PR merge or close** is in Settings (not cloud or still-running sessions)
- Worktrees: default location `<project-root>/.claude/worktrees/`; custom location via **Worktree location** in Settings (local) or **Worktree folder** on the SSH connection; **Branch prefix** in Settings; `.worktreeinclude` copies gitignored files. Uncommitted changes in an archived session's worktree can be lost (Desktop asks, or removes worktree and changes about 30 days after the session is archived or last opened). **Worktree** is off by default; with several folders, pick which to isolate under **Branch**. Remove an added folder from the **Environment** card (v18.57950.1+); Claude can still reach it through a parent folder, `permissions.additionalDirectories`, or Auto / Bypass permissions mode
- Instructions and memory (local session; Pro, Max, Ultra, Team, or Enterprise; v18.19841.0+): **Instructions** / **Memory** on the **Environment** card view and edit the folder's `CLAUDE.md` and auto memory; SSH and WSL sessions can view them
- Move a claude.ai chat into the Code tab (rolling out): **Move to Claude Code** on the chat, or `@` it in a local session's prompt. A copy of the chat (possibly with files and tool results) stays on your computer even if the chat is deleted, outside the organization's custom chat retention period
- Work across sessions: Claude can list (20 most recent, local/SSH/WSL only, not cloud, CLI, or VS Code sessions), read, message, rename, and archive other Code tab sessions; archiving asks for approval except in Auto and Bypass permissions mode. Messages are checked against the receiving session's `crossSessionInbound` (`refuse` drops them); before Claude Code v2.1.234 every message to a session without cross-session messaging was dropped
- Suggested tasks: **Start**, **Do it here**, **Options**, **Start all** cards in local and SSH sessions on the current layout; a **Suggested task** card elsewhere
- Continue in another surface: the session's **⋯** menu > **Open in** > **Cloud** (conversation carried as a summary; not for SSH or WSL sessions) or an editor / file manager
- Remote Control: the **Use Remote Control from your phone and other devices** dropdown in **Settings > Code** or **Settings > Claude Code** sets **Off**, **Only continue existing sessions** (new sessions connect), **Only start new sessions** (other devices can start sessions in your folders), or **Continue and start new sessions**; some versions show a **Connect new sessions to Remote Control** switch instead. New sessions connect accordingly unless `remoteControlAtStartup` is `false` in managed settings (managed `false` requires Claude Desktop v4.4212.0+). Turn off per session, in Settings, or with `disableRemoteControl: true` in `~/.claude/settings.json` (an already-connected session can stay connected)
- Dispatch is retired; send work from your phone with the mobile app (see the Dispatch help article to save memory and chats)
- Connectors are MCP servers with a graphical flow (**+** > **Add connectors**, manage under **Customize** > **Connectors**) in local and SSH sessions with a Claude account. Skills: local sessions load `~/.claude/skills/` (SSH reads the remote host's) plus skills enabled for your claude.ai account, except under `disableSideloadFlags`. Plugins: **+** > **Add plugins** in local and SSH sessions; not in cloud or WSL sessions

### Preview and Browser pane

- Claude auto-verifies after every edit by default (`"autoVerify": false` in `launch.json`, or **Auto-verify changes** in the Browser pane's **⋯** menu, under **More settings** if not shown); in an SSH session Claude has no Browser pane tools, so forward the port yourself (see `desktop-ssh-troubleshooting.md`). **Keep cookies**, **Clear browsing data**, and **Browser tools** (Settings) control browser state; **Cmd+Shift+B** / **Ctrl+Shift+B** opens the Browser
- Local sessions open HTML, PDF, and video links from Claude's reply in the Browser pane; external links ask once whether to open there or in your default browser (**Cmd**/**Ctrl**-click always uses the default browser). Browser cookies are lost after quitting in SSH sessions regardless of **Keep cookies**
- Clicking an HTML file path in an SSH or WSL session previews it; the notice above the preview says whether scripts or web content are blocked (`This preview doesn't load anything from the web` means scripts run; `This preview doesn't run scripts or load anything from the web` means Desktop before v4.23118.0 or scripts turned off by policy). Set `disableRemotePreviewScripts` or `disableBrowserExternalNavigation` to turn scripts off
- On external sites, when auto mode is available its safety classifiers review Claude's write actions in every permission mode (Claude Code v2.1.345+ can skip this in Bypass permissions mode); on financial, high-risk, and internal company sites Claude might ask even in Auto and Bypass permissions modes. Each site needs its own approval (**Allow once**, **Always allow**, **Deny**). The Browser uses a clean profile; use Claude in Chrome to act as you in logged-in sessions
- `launch.json` `url` for a localhost address must be the server's origin alone (no path or query) with a port matching `port`; with no command it attaches to a server you already run; it must be `http` or `https` and carry no credentials. Set secrets for dev servers in your shell profile (macOS/Linux) or user/system environment variables (Windows), or the local environment editor, then restart Desktop; `env` in `launch.json` is committed

```json
{
  "version": "0.0.1",
  "configurations": [
    {
      "name": "my-app",
      "runtimeExecutable": "npm",
      "runtimeArgs": ["run", "dev"],
      "port": 8443,
      "url": "https://localhost:8443"
    }
  ]
}
```

### Environments and environment variables

- Environments: Local, Cloud (Anthropic-managed by default; continues after the app closes), SSH, WSL. A saved environment (**New environment** at the bottom of the selector) records where Claude runs and, for local and SSH, the folders. On first open of the current layout, Desktop creates up to eight environments from the local and SSH folders you used most in the last month
- Saved environments: controls around the prompt box; under a centered box, folder menu > **Environments** > **New environment** (**Runs on** dropdown or tabs: **Your computer** / **Local**, **SSH**, **Cloud**); edit with the gear icon. The earlier layout has no saved local environments
- Set variables for local sessions in a saved local environment (**Environment variables**, one `KEY=value` per line) or for every local session in the `env` key of `~/.claude/settings.json` (ignored if the variable is already in the environment Desktop starts the session with). Dev servers don't get these; set them in your shell profile, Windows environment variables, or the local environment editor (stored encrypted on your machine), then restart Desktop
- Desktop sets some variables itself and its value wins in local sessions: `API_TIMEOUT_MS` is `900000` (use the CLI for a longer timeout) and `ANTHROPIC_BASE_URL` is Anthropic's API host when signed in with a Claude account (use Desktop's third-party inference configuration for a gateway). `PATH`: Desktop doesn't read PowerShell profiles on Windows; set it in user or system environment variables, then restart Desktop. Before Claude Code v2.1.304 exported variables aren't passed to commands Claude runs
- `MAX_THINKING_TOKENS=0` in a saved local environment turns off extended thinking on the Anthropic API except on Opus 5.5, Sonnet 5.5, Haiku 5.5, and Fable models, which always think; on Opus 5 also select effort `high` or lower before the session starts. On models with adaptive reasoning a positive `MAX_THINKING_TOKENS` number is ignored; Opus 4.6 and Sonnet 4.6 accept `CLAUDE_CODE_DISABLE_ADAPTIVE_THINKING=1` for a fixed budget
- Local sessions on managed devices: when `disableDesktopLocalSessions` is set, the local entry is grayed out (**Disabled by your organization**) and new sessions default to the first SSH connection

### Enterprise and device management

- Admin console controls: **Desktop**, **Cloud sessions**, **Remote Control**. In Enterprise organizations with HIPAA, all three are off by default; applying the HIPAA configuration can turn **Desktop** off (an Owner turns it on), and with the unified HIPAA configuration an Owner can turn on **Cloud sessions** and **Remote Control**
- Which managed settings reach a session: local sessions read the managed settings file on disk (plus admin-console settings on Anthropic's API with an eligible login, after which most of the file is ignored by default); cloud sessions get server-managed settings only (self-hosted environments also read the runner image's file); SSH sessions read the remote host's file unless a higher-ranked source applies, while Desktop reads `sshConfigs`, `sshHostAllowlist`, `disableSshSavedPasswords`, and `disableDesktopLocalSessions` locally; Cowork sessions never fetch admin-console settings. The `env` key can't choose a provider or model in local, SSH, WSL, or Cowork sessions. See `desktop-ssh-admin.md`
- Telemetry for Code tab sessions: set `CLAUDE_CODE_ENABLE_TELEMETRY` and `OTEL_*` in the `env` block of Claude Code managed settings; the admin console's Cowork OpenTelemetry form applies to Cowork sessions only
- Some keys behave differently in the Code tab (they still apply in the terminal): `askUserQuestionTimeout`, `awaySummaryEnabled`, `bashEditDiffEnabled`, `defaultShell`, `fileSuggestion`, `modelPicker` (use `availableModels`), `pluginTrustMessage`, `prUrlTemplate`, `respectGitignore`, `respondToBashCommands`, `showClearContextOnPlanAccept`, `skipDangerousModePermissionPrompt`, `verbose` / `viewMode`, `worktree.baseRef` / `worktree.sparsePaths` / `worktree.symlinkDirectories`
- `companyAnnouncements` (Claude Desktop v5.1231.0+): users see one announcement, picked at random, the first time they open the Code tab after starting the app
- Device policies: macOS preference domain `com.anthropic.claudefordesktop` (Jamf, Kandji), Windows registry `SOFTWARE\Policies\Claude`, Linux root-owned `/etc/claude-desktop/managed-settings.json` (refused if anyone but root can write to it or its folder; distinct from Claude Code's managed settings file). Policies include enabling Claude Code, controlling auto-updates on macOS and Windows, and a custom deployment URL
- `forceLoginOrgUUID` in the Claude Desktop policy (v1.2581.0+; `HKLM` on Windows) restricts sign-in to a claude.ai organization ID and, unlike Claude Code's `forceLoginMethod` / `forceLoginOrgUUID` managed settings, also stops Desktop using a person's own API key or Console account. A wrong ID locks out your organization; don't deploy it alone with a Claude Console organization's ID; Desktop before v2.37337.0 ignores an Enterprise Admin Console configuration once it is set; Desktop ignores users' own third-party inference configuration after it is set
- Network: HTTPS 443 to `anthropic.com`, `*.anthropic.com`, `claude.ai`, `*.claude.ai`, `claude.com`, `*.claude.com`, `claude.app`, `*.claude.app`, `*.claudeusercontent.com`, `*.claudemcpcontent.com`; browser checks also need `hcaptcha.com`, `*.hcaptcha.com`, and `challenges.cloudflare.com`. With IP allowlisting, route `bridge.claudeusercontent.com` through the same egress as `claude.ai` and `api.anthropic.com`. Artifacts may also load fonts (`fonts.googleapis.com`, `fonts.gstatic.com`) and libraries (`cdnjs.cloudflare.com`, `cdn.jsdelivr.net`, `cdn.tailwindcss.com`, `code.jquery.com`, `unpkg.com`)
- Deployment: macOS via MDM with the `.pkg` installer; Windows via the MSIX package

### Stop Claude from using Desktop's own tools

Add deny rules for Desktop's MCP servers to the managed settings that reach the session (the remote machine's for SSH; extend settings to WSL for WSL). `allowedMcpServers` / `deniedMcpServers` can't block them.

```json
{
  "permissions": {
    "deny": [
      "mcp__ccd_*", "mcp__terminal", "mcp__scheduled-tasks",
      "mcp__Claude_Browser", "mcp__computer-use", "mcp__claude-in-chrome",
      "mcp__Claude_Code_iOS_Simulator", "mcp__mcp-registry", "mcp__visualize"
    ]
  }
}
```

If the machine has no managed settings yet, also set `parentSettingsBehavior` to `"merge"` so Desktop's policies keep applying. These rules also remove the CLI's `computer-use` and `claude-in-chrome` servers where it reads the same settings. Desktop can add servers later: find names as `mcp_server_name` in `tool_decision` events and replace spaces or `.` with `_`.

### Coming from the CLI

- Desktop and the CLI run the same engine, can run at once on one project, and share `CLAUDE.md` / `CLAUDE.local.md`, `~/.claude.json` and `.mcp.json` MCP servers, hooks, skills, and `~/.claude/settings.json`. Desktop also loads MCP servers from `claude_desktop_config.json` into local Code tab sessions; the CLI doesn't (macOS and WSL: `claude mcp add-from-claude-desktop`)
- `claude --desktop` has the same requirements as `/desktop` (see above); `/resume` in Desktop continues the same session, so `claude --resume` still finds it
- CLI flag equivalents: `--model` = model picker; `--permission-mode` = mode selector; `--dangerously-skip-permissions` = Bypass permissions; `--add-dir` = **Add folder** (local and SSH) or several repositories (cloud); `--verbose` = Verbose view mode; `--allowedTools` / `--disallowedTools` have no per-session equivalent; `--print` / `--output-format` are not available; `MAX_THINKING_TOKENS` see the thinking notes above
- Not available in Desktop: inline code suggestions, agent teams (use dynamic workflows), and terminal-dialog commands (no-argument forms like `/permissions` reply `isn't available in this environment`; `/config` opens **Settings > Code** or **Settings > Claude Code**). Third-party providers route through a gateway or Claude Desktop on 3P. Computer use isn't in the Linux app

### Troubleshooting

- For an SSH connection or session that fails, see `desktop-ssh-troubleshooting.md`
- Check your version: **Claude > About Claude** (macOS) or **Help > About Claude** (Windows). In a local session `/status` shows the Claude Code version, which is Desktop's own copy and can differ from the terminal `claude`; update with **Check for Updates…** (or the Microsoft Store; hidden when auto-updates are off) and start a new session
- 403 / authentication: sign out and in, confirm an active paid plan (Pro, Max, Ultra, Team, or Enterprise), fully quit and reopen the app if the CLI works but Desktop doesn't. Blank screen: restart, check for updates (Linux: apt), allow the CDN hosts, check Event Viewer on Windows
- `Failed to load session` means the folder may be gone, Git LFS may be missing, or permissions block access. "Git is required" for worktree sessions: install Git; "Git LFS is required…": install Git LFS and run `git lfs install`. A cloud branch that doesn't exist locally: copy the branch name from the session, then `git fetch origin <branch-name>`

## Related

- [SSH sessions](./desktop-ssh.md)
- [Manage SSH sessions for your organization](./desktop-ssh-admin.md)
- [Troubleshoot SSH sessions](./desktop-ssh-troubleshooting.md)
- [Get started with the desktop app](./desktop-quickstart.md)
- [Claude Desktop on Linux (beta)](./desktop-linux.md)
- [Claude Code Desktop in WSL](./desktop-wsl.md)
- [Test iOS apps in the simulator](./desktop-ios-simulator.md)
- [Schedule recurring tasks in Claude Code Desktop](./desktop-scheduled-tasks.md)
