<!-- source: https://code.claude.com/docs/en/claude-projects.md / last verified: 2026-12-23 -->

# Let Claude coordinate ongoing work with Projects

A project is one ongoing conversation where Claude coordinates a stream of related work, starting a thread (usually a cloud session) for each task. Threads run in parallel, share the project's repositories, instructions, and memory, and can be checked and steered from a phone.

## Signature / Usage

Project instructions (**Project settings > General > Project instructions**, up to 16,000 characters) are sent to every new thread:

```text
This project holds p95 latency for the payments API under 200 ms: profiling, query and caching fixes, and the dependency upgrades that come with them, in the payments-api repository.

- Branch from main and open one draft pull request per thread.
- Before you call work done, run `make test` and `make lint` and paste the summary lines in your final message.
- If you can't reach something you need, such as a repository, a secret, an API, or a connector, say exactly what's missing in your first message and stop. Don't substitute, mock, or guess.
- Don't merge, force-push, or change CI configuration without asking me in the thread.
```

Run a thread on your own computer through Remote Control (needs Claude Code v2.1.280 or later on that computer):

```bash
# In the folder the task needs; add --spawn worktree in a git repository
claude remote-control
```

Then choose **Work locally** from the **+** menu beside the message box and click **Allow once** on the **Allow Claude to work in a folder on your device** card.

## Options / Props

Project settings (changed at claude.ai/code or in the desktop app, not in `settings.json`; changes reach new threads only):

| Setting | Section | What it controls |
| --- | --- | --- |
| Name and icon | General | The project's name and icon in the sidebar |
| Initial goal | Memory | The project's one-line goal |
| Coordinator model and effort | General | The model and effort level for Claude in the project conversation |
| Thread model and effort | General | The model and effort level for threads |
| Project instructions | General | Standing rules every new thread receives |
| Let this project and other projects message each other | General | Messaging with your other projects, on by default |
| Project repositories | Environment | The repositories new cloud threads clone |
| Cloud environment | Environment | The cloud environment new cloud threads run in |
| Plugins | Plugins | The plugins that load into each new cloud thread |
| Usage | Usage | Token use by thread and by model |
| Memory | Memory | The project's memory files |
| Auto-continue when usage limits reset | General | Whether a thread or the conversation that stops at a usage limit continues on its own when the limit resets (on by default; applies to the whole project) |
| Restart Claude | General | Restarts the project conversation when Claude stops responding there |
| Pause, Archive, Delete | General | Stops, hides, or removes the project |

**Overview** pane thread groups:

| Group | What's in it |
| --- | --- |
| Ready for review | Threads whose pull request is open and awaiting review |
| Waiting on you | Threads that need your reply or approval, or that failed |
| Working | Threads still running |
| Landing | Threads whose pull request is approved or queued to merge |
| Idle | Threads that finished and aren't waiting on anything |
| Resolved | Threads marked done: by you, by Claude after the last step such as merging, or automatically after a week with no activity |

What threads pick up from repositories:

| In each repository | In a cloud thread |
| --- | --- |
| `CLAUDE.md`, `.claude/CLAUDE.md`, `.claude/rules/` at the repository root | Loaded from every repository when the thread starts; subdirectory `CLAUDE.md` files and path-specific rules aren't loaded |
| Skills under `.claude/skills/` | Not loaded; enable the skill for your claude.ai account instead |
| Agents and commands under `.claude/` | Not loaded; run the thread as a Remote Control session |
| MCP servers in `.mcp.json` | Not loaded; use the connectors on your claude.ai account |
| Plugins enabled in `.claude/settings.json` | Not loaded; add in **Project settings > Plugins** |
| Permission rules, hooks, and `env` in `.claude/settings.json` | Not applied / not run; approve inside the thread, set variables in the cloud environment, or run the thread as a Remote Control session |

## Notes

- Public beta on Pro, Max, Ultra, Team, and Enterprise plans (as of 2026-12-23; the 2026-11-14 version of the page said Team and Enterprise weren't available yet). If **Projects** doesn't appear in the sidebar at claude.ai/code or in the desktop app Code tab, check under **More**. Pro, Max, and Ultra: rolling out gradually, join the waitlist. Team and Enterprise: an Owner must turn Projects on (see the organization setup subsection below). Enterprise **Standard** and **Chat** seats select **Projects** at claude.ai; their seat doesn't include Claude Code, so the Code tab isn't available. If the button reads **Get started** instead of **New project**, upgrade or archive the listed existing claude.ai projects first.
- Available at claude.ai/code, in the desktop app, and in the Claude mobile app (iOS / Android); not in the terminal CLI, the VS Code extension, or the JetBrains plugin (this describes use with a Claude account).
- Team and Enterprise have no **Continue in project** option: on Team use **Move to project** for a cloud session; on Enterprise (or if neither option shows) start a project, describe the session's work, or push the branch, add its repository, and tell Claude the branch name.
- Create from scratch via **New project** (only Name is required; goal and **Context** are optional; add a goal later under **Project settings > Memory**), or from an existing cloud session via **Continue in project** in its sidebar menu, then **Continue as new project** or an existing project. A local session connected through Remote Control gets the same menu at claude.ai/code, unless **Require trusted devices** is on for your account.
- On your first project, Claude takes a turn on its own (using your plan): it may start a read-only exploring thread and post **Setup recommendations** (repositories, scheduled tasks), which you switch off or accept with **Update setup**. Routing: quick questions are answered in place, new work goes to a new or existing thread, and Claude can propose threads in a **Suggested threads** list.
- GitHub setup: connect GitHub once, install the Claude GitHub App on the repositories (an organization owner must approve on organization-owned repositories), and authorize SSO for organizations that enforce SAML SSO. Cloud thread repository errors: `Couldn't start the session — Claude doesn't have GitHub access to this project's repository`, `Unable to access your repository`, and `Claude can't access` a repository (install or reconnect link). Claude can only add repositories from a GitHub owner the project already uses; a thread can add a repository to itself (that thread only, clone happens mid-task so its `CLAUDE.md` isn't loaded at start). A project doesn't need a repository; threads deliver files to the project's **Library**.
- Running a thread on your computer: needs Claude Code v2.1.280 or later; connect the folder via the desktop app (Remote Control dropdown set to **Continue and start new sessions** or **Only start new sessions**, folder added to **Folders**; on Team and Enterprise Remote Control must be on for the organization) or `claude remote-control` (with `--spawn worktree` for per-thread worktrees), choose **Work locally** from the **+** menu, then **Allow once** on the card. The thread uses auto mode unless `claude remote-control` is started with `--settings` and `permissions.defaultMode` picks another mode, and uses that machine's files, MCP servers, hooks, and permission rules.
- Tuning: preferences you give Claude (thread limits, update cadence, "propose before starting") are saved to project memory and followed, but are not hard caps.
- Skills, plugins, connectors in threads: enable skills for your claude.ai account (repository `.claude/skills/` don't load); add plugins in **Project settings > Plugins**; MCP tools come from your claude.ai connectors (the project conversation itself has none); install CLI tools in the environment's setup script. Turning a connector off from the **+** menu in a thread saves that as your account default.
- **Overview** pane: reopen with the **Threads** button (dot when something waits on you); also **Library** and **Scheduled tasks**. Desktop app notifications are configurable under **Notifications** in the project's sidebar menu. Open a thread to read it, steer it in its own message box, answer prompts, or **Stop** / Esc.
- **Pause** interrupts everything; **Archive** hides the project and archives its threads (scheduled tasks don't run); **Delete** is permanent (branches and PRs on GitHub are unaffected).
- Usage: cache lifetime is an hour on Pro, Max, and Ultra within plan limits, so reviving an old idle thread re-reads its whole conversation; prefer a fresh thread. Threads stopped at the five-hour or weekly limit auto-continue after reset unless **Auto-continue when usage limits reset** is off. Going past plan limits needs usage credits. A thread watching a PR wakes and uses your plan when CI fails or a comment arrives.
- Common messages: `Claude hasn't responded` (**Restart Claude**), `Claude ran out of context on this turn`, `Claude is out of date on your device` (Claude Code older than v2.1.280), `Reached the turn limit` (`CLAUDE_CODE_MAX_TURNS`), `The project's environment was removed`, `Lost contact with your folder` (wake the computer or restart the desktop app / `claude remote-control`).
- Source: https://code.claude.com/docs/en/claude-projects.md (fetched 2026-12-23)
- Prerequisites for code work: GitHub repositories on github.com (not GitHub Enterprise Server, GitLab, or Bitbucket), push access for your connected GitHub account, and the Claude GitHub App installed. A `/web-setup` token alone is not enough for a project's cloud threads.
- A new project runs every thread on Opus at high effort (conversation at low effort), which draws on your plan fastest.
- Cloud threads work on a new branch from the default branch, and watch their pull request with auto-fix turned on. The enforced limit is 500 new threads per day across your projects; a thread limit you ask for is a preference, not a cap.
- Threads run in auto mode when the thread's model supports it. A permission prompt is answered inside that thread; telling Claude in the project conversation to go ahead doesn't reach it.
- Project memory (files under **Project settings > Memory**, listed under **Auto memory**; every cloud thread reads the index file `MEMORY.md` at start and opens other files when needed, and you can delete any file except `MEMORY.md`) is separate from the auto memory of your local sessions and from repository `CLAUDE.md`. A thread run on your computer starts with project instructions but not memory files.
- Files and folders (uploaded files appear under `/mnt/project-files`): up to 1,000 files and 2 GB at a time, single file up to 480 MB; uploaded folders skip hidden files and `node_modules`; up to 10 folders and Google Drive folders combined (single files don't count). Uploads are copies; re-upload and choose **Replace** to update.
- A thread on your computer can't run while **Require trusted devices** is on for your account, and it pauses while the computer is asleep (in the desktop app, set **Keep computer awake for Claude Code** to **While Remote Control is on**).
- A project belongs to one user: no sharing, no moving threads between projects, no merging projects. **Move to project** (Pro, Max, Ultra, and Team with Projects; not Enterprise; may be under the **Move** submenu) moves a claude.ai chat or cloud session into a thread (messages and files you attached, not files Claude made).
- Warning: the archived original of a moved chat or cloud session is deleted automatically, 14 days after the move at the earliest (some originals aren't, such as anything moved before you first saw the 14-day notice). The deletion can't be stopped for a chat; to keep a cloud session, unarchive it within 14 days.
- A local session can be moved with **Move to project** in the desktop app's session menu (if shown): your messages (including pasted text), Claude's replies, and title, folder path, remote host, and tool names move, plus attached files other than code and text files in the session folder; tool output and the folder's code and text files don't (push the branch and add the repository first). The app sends the repository address and any remote host name to Anthropic when you open the menu and when you move, and archives the original. If the session has a worktree, keep uncommitted changes first.
- A cloud thread's sandbox pauses between turns; if it can't be resumed, the thread continues from a fresh clone and uncommitted changes can be lost.
- Distinct from Claude Tag (Slack-channel Claude for Team and Enterprise), subagents (side tasks inside one session), agent teams, and the earlier claude.ai chat / Cowork Projects.

### Message another project (Pro, Max, Ultra)

In the project conversation, say what to send and name the project. The first time, Claude shows the message and asks: **Allow once**, **Always allow** (both projects may message each other), or **Deny**. Replies appear in the sending conversation. To stop, turn off **Let this project and other projects message each other** under **Project settings > General** (this also clears **Always allow**).

### Turn Projects on for a Team or Enterprise organization

An Owner turns on three settings in this order: **Cloud sessions** (Organization settings > Claude Code), **Chat and Cowork unified** (Organization settings > Capabilities), then **Project coordinator** (Organization settings > Projects). Confirm at claude.ai/code/projects/browse that a **New project** button appears (the **New project** button on the claude.ai chat or Cowork Projects page also creates classic projects, so it doesn't prove Projects are on).

```text
Organization settings > Claude Code    -> Cloud sessions                (on)
Organization settings > Capabilities   -> Chat and Cowork unified       (on)
Organization settings > Projects       -> Project coordinator (Beta)    (on)
```

- Not available to organizations with HIPAA enabled, Zero Data Retention, customer-managed encryption keys (CMEK), or some custom data retention settings (**Project coordinator** then shows "Projects isn't available for organizations with a custom data retention period"). On Enterprise, members need a seat type other than **Lite**, such as **Standard** or **Chat**.
- Custom roles need six permissions (Organization settings > Roles): **Chat**, **Code execution and file creation**, **Chat and Cowork unified**, and **Projects** in the Chat section, plus **Claude Code** and **Claude Code cloud sessions** in the Claude Code section (Standard and Chat seats need those two as well). A role missing one shows **On for some roles** beside the **Project coordinator** toggle, where **Edit role access** adds them. A role that uses **All generally available** also needs the **Projects** permission because Projects are in beta.
- Members keep their classic projects. A member can upgrade a classic project they created (not a shared or archived one) from its page: the new project gets copies of instructions, files, and memory, and its `UPGRADE-NOTES.md` lists anything skipped; the original is archived and can be restored with **Restore**.
- Turning **Project coordinator** off lets members still open, read, pause, archive, and delete projects but not send messages or start threads, and cloud scheduled tasks in a project skip their runs. Already-running threads aren't interrupted: ask members to pause cloud-thread projects, or quit the desktop app or `claude remote-control` for threads on their own computer. On a Team plan the setting can be on by default, and you can turn it off.
- Billing and data exports: see the Help Center article "Turn on the new version of projects for your Team or Enterprise organization".

## Related

- [claude-code-on-the-web](./claude-code-on-the-web.md)
- [mobile](./mobile.md)
- [web-quickstart](./web-quickstart.md)
