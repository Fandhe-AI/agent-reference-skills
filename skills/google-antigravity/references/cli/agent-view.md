---
source: https://antigravity.google/docs/cli/agent-view
---

# Agent View

A full-screen split view in Antigravity CLI that lists your conversations beside the live conversation pane (requires v1.6.0; v1.6.1 or later is recommended on the page).

## Signature / Usage

Available on: Antigravity CLI

Agent View is a keyboard-driven split workspace in Antigravity CLI that places a live, urgency-sorted list of your conversations beside your active chat. Use it to monitor parallel sessions across repositories, preview the latest turn, approve or deny pending requests inline, and search your full conversation history without juggling terminal tabs.

Agent View pairs with a persistent shared local CLI server (`agy server`) so multiple terminals share live state and active work keeps running after you detach or lose an SSH connection.

> **Note**: Agent View and the shared local CLI server require Antigravity CLI `v1.6.0` or later. Use `v1.6.1` or later so Agent View, its shortcuts, and **Agent View on Start** work immediately at launch, including when offline. Run `agy update` to upgrade.

Agent View in Antigravity CLI: inspect parallel conversations, approve a pending command inline, run full-text search, switch layouts, and detach from the shared local server.

### When to use Agent View

Antigravity CLI includes three views for working with conversations and agents. Choose the one that matches your task:

| View | How to open | Best for |
| --- | --- | --- |
| **Agent View** | `agy agentview` or Alt + \[ (Option + \[ on macOS) | Monitoring parallel conversations side by side, answering approvals inline, and searching full conversation text |
| **`/resume`** | `/resume` inside a session | Picking a single past conversation to reopen, grouping by workspace, or importing a conversation from the Antigravity App |
| **`/agents`** | `/agents` inside a session | Switching custom agents and inspecting or stopping background subagents inside your active conversation |

### Quick start

To try the core Agent View workflow in your terminal, do the following:

1. Launch Agent View from a project directory:

    ```bash
    agy agentview
    ```

    It opens in split view with the conversation list focused on the left and a chat pane on the right. It also attaches to the shared local CLI server, or starts one in the background if none is running.

2. Use the arrow keys to move through the list, and press Space to preview the highlighted conversation’s latest turn in the **digest dock** at the bottom of the list.

3. Press Enter to open the highlighted conversation in the chat pane, or press n to start a new conversation in your current workspace. To start a shared session in a different repository, open another terminal there and run `agy --server` (or `agy agentview`).

4. Return focus to the list with Option + \[ on macOS or Alt + \[ on Windows and Linux.

5. When you want to step away, run `/detach` in the chat prompt (or close the terminal). Active turns keep running on the shared server; run `agy agentview` later to reattach.

Press ? while the list is focused to view all active shortcuts, or press Esc (with no active search) to close Agent View and return to a single conversation.

### Preview and approve inline

The **digest dock** at the bottom of the list column shows the selected conversation’s latest turn—your prompt, the latest result or active step, any pending approval, and the workspace and step count—without switching out of your active chat.

Press Space while the list is focused to cycle the dock:

- **First press (open):** Opens the dock at its default height.
- **Second press (grow or close):** Expands the dock (up to half the list column) when the digest overflows and more lines can fit. If everything already fits, closes the dock instead.
- **Third press (close):** Closes the expanded dock.

Reading a digest inspects stored turn steps directly and **never calls a model or uses quota**. It also works for idle local history conversations that aren’t open in another standalone terminal, and stays hidden when the selected row is already your active conversation in the chat pane (even in list-only layout). Viewing an unread conversation’s digest for 1 second marks it read once you move away, close the dock, focus the chat pane, or close Agent View. While the dock shows a row in **Working**, it refreshes automatically every 2 seconds for local sessions (and every 10 seconds for cloud Remote Agents sessions).

**Approve or deny a pending request:** To answer a pending command or tool permission request from the list without opening the conversation, do the following:

1. Highlight a row in **Needs you** (or a waiting row in **Pinned**) and press Space to open the digest dock.

2. If the request is truncated, press Space again (or drag the dock’s top border up) until the full request and the `[1] allow once` and `[2] deny…` actions appear. If the request still doesn’t fit, press Enter to review and answer it in the chat pane.

3. Press 1 to allow the request once, or press 2 to deny it.

4. If you pressed 2, type an optional reason at the `Deny · reason:` prompt in the footer and press Enter, or press Esc to cancel and leave the approval open. Leave the reason blank to deny without a message; when you provide a reason, the CLI sends it to the conversation as a follow-up message after the denial succeeds.

Inline approvals include built-in safety guards:

- **Full request required:** The CLI enables 1 and 2 only when the entire command or permission target fits on screen inside the dock.
- **File edits and questions open in chat:** File edits and writes don’t show a diff in the dock, and interactive questions or choices require your full response. Press Enter to open those conversations in the chat pane instead.
- **400 ms arming delay and no key repeat:** Whenever the dock opens, the cursor moves, or the pending request changes, 1 and 2 wait 400 ms before arming. Early presses and held-key repeats reset the timer, so holding a key never approves a request.
- **Single-use and exact-match:** Each press answers only the exact step and request shown in the dock, and only once. If another attached terminal already responded, the footer shows `Already answered in another terminal`.

## Options / Props

### Launch options

Pass flags or an initial query to open Agent View directly in a filtered view:

```bash
# Jump straight to conversations waiting on your input or approval
agy agentview --needs-you

# Open Agent View with an initial search query or filter
agy agentview webhook
agy agentview "s:unread w:payments-api"

# Open Agent View on your cloud Remote Agents sessions
agy agentview --remote-agent

# Run in an isolated standalone session without the shared server
agy --no-server agentview
```

The `agy agentview` subcommand accepts these arguments and flags:

| Flag or argument | Default | Description |
| --- | --- | --- |
| **`--needs-you`** | `false` | Show only conversations waiting on your approval, choice, or input. |
| **`--remote-agent`** | `false` | Open Agent View on your Remote Agents cloud conversations instead of local sessions. |
| **`[search]`** | — | Optional initial search query or filter. Pass `--` before search terms that begin with `-`. |

To open Agent View without leaving an existing session, press Option + \[ on macOS or Alt + \[ on Windows and Linux. If that shortcut types a curly quote (`“`) on macOS, see Keyboard shortcuts to enable Option as Meta/Alt.

> **Tip**: Global flags such as `--no-server`, `--server`, and `--add-dir` must come **before** the `agentview` subcommand (for example, `agy --no-server agentview`). Opening Agent View from an already-running standalone `agy` session keeps that session standalone; it doesn’t start or attach to the shared server mid-session.

### Layouts and display

Agent View arranges four layouts along a single track, from the full-width conversation list on the left to a single conversation on the right:

```text
list only ⇄ split (list) ⇄ split (chat) ⇄ conversation only
```

Use these shortcuts from anywhere in the CLI to move along the track:

| Action | macOS | Windows and Linux |
| --- | --- | --- |
| Step one layout left (or open Agent View) | Option + \[ | Alt + \[ |
| Step one layout right (toward single chat) | Option + \] | Alt + \] |
| Step left when no text cursor moves | Option + ← | Alt + ← |
| Step right when no text cursor moves | Option + → | Alt + → |

The bracket shortcuts always step between layouts. From **conversation only**, stepping left jumps straight to **split (list focused)** so you can browse right away. From **list only**, stepping right moves one stop at a time back through **split (list focused)**, **split (chat focused)**, and **conversation only**. Pressing Esc while the list is focused (with no active search) closes Agent View directly back to **conversation only**.

The arrow shortcuts move the cursor by one word first inside text inputs (the prompt, search bar, and footer prompts), and step only when the input is empty or the cursor is already at that end of the text. Holding an arrow shortcut across a prompt won’t accidentally switch layouts; Agent View waits for a brief pause after a word move before stepping. In Vim editor mode, Normal mode ignores word-motion keys, so the arrow shortcuts step right away.

> **Note**: On macOS terminals without Kitty keyboard protocol support (such as default Terminal.app), pressing Option + \[ may type a curly quote (`“`) instead of stepping layouts. Turn on **Use Option as Meta key** (or **Option as Alt**) in your terminal settings, or remap the shortcuts.

On terminals that are at least **110 columns** wide, split view places the conversation list on the left (30% of the width by default, between 48 and 60 columns) and the active conversation pane on the right. On narrower terminals, the conversation pane stacks below the list. Switching between conversations preserves each conversation’s selected model and keeps unsent prompt drafts in memory (up to 64 conversations) while Agent View is open.

**Mouse controls:** Agent View also supports mouse input alongside keyboard navigation:

- **Select or open a row:** Click a conversation row to select it and focus the list. Double-click a row to open it in the conversation pane.
- **Fold a section:** Click a section header to collapse or expand it.
- **Scroll the list:** Use the mouse wheel over the list column.
- **Resize panes:** Drag the split divider or the digest dock’s top border to resize it (down to a 40-column minimum list width in side-by-side view). Double-click either border to reset it to its default size.
- **Answer approvals or dismiss notices:** Click the inline approval buttons in the digest dock, or click `×` on the shared-server update strip.

#### Full-screen mode

Agent View uses your terminal’s alternate screen (full-screen mode) whenever your terminal supports it, even if `altScreenMode` is set to `"default"` (**native terminal (inline)**) or `"never"`. While Agent View is open, inline mode is disabled in `/settings`. When you return to the **conversation only** layout, the CLI restores your saved **Rendering Mode**.

Because full-screen mode captures mouse events for scrolling, resizing, and **Copy on Select** (`copyOnSelect`), adjust text selection as needed:

- **Use native terminal selection:** Hold Shift (or Option on macOS) while dragging with your mouse.
- **Turn off automatic copy on drag:** Set **Copy on Select** to `off` in `/settings` (or `"copyOnSelect": false` in `settings.json`).
- **Stay in full-screen mode for single chats:** Set **Rendering Mode** to **full screen (altscreen)** (`"altScreenMode": "always"`) in `/settings` for flicker-free long sessions and locked scroll position while streaming.

### Sections and status

Agent View sorts your conversations into six sections, ordered by what needs your attention first:

| Section | What it holds |
| --- | --- |
| **Pinned** | Conversations you pinned, regardless of state or age, ordered by urgency. Shared across local CLI sessions (and with the Antigravity App and the web for Remote Agents sessions). |
| **Needs you** | Conversations waiting on you for an approval, a choice, or input (including requests from their subagents). Unanswered requests leave **Needs you** after 7 days. |
| **Working** | Conversations with an active turn running. |
| **Unread** | Conversations that finished since you last viewed them, or that you marked unread. Rows you read stay in place (so the list doesn’t jump while you browse) until you focus the chat pane, fold **Unread**, or close Agent View. |
| **Recent** | Other conversations active within the last 3 days. Shows the top 10 rows with a **Show more** / **Show less** toggle. |
| **Older** | Conversations older than 3 days, loaded 20 at a time as you scroll past the end or press Enter to load more, plus older matches from search. |

Each row shows a status glyph, the conversation title, any waiting prompt label (`Approve`, `Choose`, `Input`, or `Error`, prefixed with the subagent name when a subagent is waiting), and its relative age:

| Glyph | Meaning |
| --- | --- |
| `◆` | Waiting on you (needs approval, a choice, or input). |
| `●` | Working or unread, distinguished by your color scheme. A working row’s dot blinks between `●` and `○`. |
| `○` | Steady hollow dot: open in another standalone terminal (read-only; shows `open in another terminal`). |
| _(none)_ | Idle and already read. |

Archived conversations are hidden from the default list; search for `s:archived` to view or restore them. Headless mode sessions (`-p` and `--input-format stream-json`) remain visible in Agent View.

> **Note**: Conversations open in a **separate standalone** terminal (for example, a bare `agy` tab not attached to the same shared server) are read-only so two processes never overwrite each other’s saved state. They appear only in **Pinned** (when pinned), **Recent**, or **Older**—not in **Needs you**, **Working**, or **Unread**. To share live control across terminals, launch them with `agy agentview` or `agy --server`, or set `sharedServer` to `"attach"` or `"auto-start"` (see Shared local CLI server).

**Alerts when collapsed:** Even when you return to a single conversation, the CLI keeps you aware of blocked sessions:

- **Status line:** Displays a live count (such as `⚑ 2 need you`) and the shortcut hint to open Agent View whenever at least one conversation waits on you.
- **Terminal window title:** Prepends the waiting count to your window title (including custom `title` scripts) and restores your original title on exit, unless you turned title updates off.
- **Notifications:** When **Notifications** (`notifications`) is enabled in `/settings`, the CLI rings the terminal bell and sends a desktop notification once per new waiting request while your terminal is unfocused.

### Search and filter

Press / while the list is focused to open the search bar under the header. Agent View filters visible rows immediately as you type and searches the full text of past conversation messages after a brief pause, highlighting matching words in titles and showing the matched passage beneath each row (and in the digest dock’s **Match** line).

**Filter syntax:** Combine free-text words, `"exact phrases"`, and filter prefixes in the search bar (or in `agy agentview "<query>"`):

| Filter | Alias | Matches |
| --- | --- | --- |
| `s:needs` | `s:blocked` | Conversations waiting on your approval, choice, or input. |
| `s:running` | `s:working` | Conversations with an active turn running. |
| `s:unread` | — | Unread conversations. |
| `s:idle` | — | Conversations that aren’t waiting, running, or unread. |
| `s:pinned` | — | Pinned conversations. |
| `s:archived` | — | Archived conversations (hidden by default; listed under **Recent** and **Older**). |
| `w:<workspace>` | — | Conversations whose workspace path matches `<workspace>` (for example, `w:payments-api`). |
| `title:<text>` | — | Conversations whose title matches `<text>`. Quote multi-word values when combining with free text (for example, `webhook title:"store test"`). |

When a query begins with `title:` (after any `s:` or `w:` filters), Agent View treats the rest of the text as a single title-only phrase and skips full-text message search (for example, `s:needs title: auth bug`). To combine a title filter with full-text message search, place the free-text words before `title:` (for example, `webhook title:"store test"`). Wrap a literal query in quotes (for example, `"title: foo"`) to search for that text instead.

**Search bar actions:** While typing in the search bar, you can navigate results and act on the selected row without leaving search:

- **Move the cursor:** Use the arrow, page, and Tab keys to move across matching rows and sections.
- **Open a match:** Press Enter to open the selected conversation in the chat pane while keeping your filter active in the list (or to fold a section header). When you return to the list, press Esc to clear the filter.
- **Manage a match:** Rename, archive, restore, or delete the selected row with its function key (see Manage conversations).
- **Run a slash command:** The search bar opens empty, so type a built-in slash command including its leading `/` and press Enter. Typing `/new` or `/clear` opens a fresh conversation inside the Agent View pane; other built-in slash commands (such as `/detach`) close Agent View and run as they would from the prompt (skill prompts aren’t run from the search bar).
- **Clear the search:** Press Esc to clear the query and return to the full list.

### Manage conversations

While the list is focused, you can manage any conversation (except read-only rows open in another standalone terminal) directly from the keyboard:

| Action | Key | Behavior |
| --- | --- | --- |
| **Start a conversation** | n | Opens a new conversation in your current workspace (like `/new`) and focuses its prompt. |
| **Pin or unpin** | p | Moves the conversation into or out of **Pinned** (shared across local CLI sessions, or with the Antigravity App and the web in `--remote-agent` sessions). |
| **Mark unread or read** | u | Toggles the unread state on an idle conversation. |
| **Stop active work** | s | Immediately stops the selected running or waiting conversation without a confirmation prompt, including its subagents and background tasks. |
| **Rename** | F2 | Opens an inline rename prompt in the footer. Press Enter to save or Esc to cancel. |
| **Archive or restore** | F3 | Archives the conversation (shared across local CLI sessions, or with the Antigravity App and the web in `--remote-agent` sessions). If it has active work, the footer asks to confirm **Stop & archive**. Under `s:archived`, restores the conversation. |
| **Undo archive** | z | Restores the most recently archived conversation while the `Archived · z undo` footer notice is visible (8 seconds). |
| **Delete** | F4 | Prompts for confirmation in the footer, then permanently deletes the conversation. |

To start a parallel conversation in a **different** repository and keep it controllable from Agent View, open a terminal in that repository and run `agy --server` or `agy agentview` (a bare `agy` starts standalone by default). If you archive or delete the conversation that’s open in the chat pane, Agent View replaces the pane with a fresh conversation. For bulk disk-space cleanup and offline database compaction, see Listing, cleaning, and compacting saved conversations.

### Keyboard shortcuts

On macOS, Alt shortcuts use the Option key (set `AGY_CLI_MAC_OPTION_AS_ALT=0` to disable automatic Option-as-Alt normalization). In terminals without Kitty keyboard protocol support, if Option + \[ types a curly quote (`“`) instead of stepping layouts, turn on **Use Option as Meta key** (or **Option as Alt**) in your terminal settings, or remap `agent_view.focus_left` and `agent_view.focus_right` in `keybindings.json`. While the conversation pane has focus, keys go to the conversation just as in single-conversation view.

**Layout shortcuts** work from anywhere in the CLI:

| Action | Default keys | `keybindings.json` key |
| --- | --- | --- |
| Step one layout left / open Agent View | Alt + \[ / Alt + ← | `agent_view.focus_left` |
| Step one layout right | Alt + \] / Alt + → | `agent_view.focus_right` |
| Jump straight to list-only layout | _(unbound)_ | `agent_view.only` |
| Jump straight to conversation-only layout | _(unbound)_ | `agent_view.conversation_only` |

**List shortcuts** apply while the conversation list is focused:

| Action | Default keys | `keybindings.json` key |
| --- | --- | --- |
| Move cursor up | ↑ / k | `agent_view.up` (remaps `"k"`; ↑ uses `navigation.up`) |
| Move cursor down | ↓ / j | `agent_view.down` (remaps `"j"`; ↓ uses `navigation.down`) |
| Move up / down by a page | PgUp / PgDn | `navigation.page_up`, `navigation.page_down` |
| Move up / down by half a page | Shift + ↑ / Shift + ↓ | `navigation.half_page_up`, `navigation.half_page_down` |
| Jump to first row | g | `agent_view.top` |
| Jump to last row | Shift + G | `agent_view.bottom` |
| Previous section | \[ / { / Shift + Tab | `agent_view.prev_section` |
| Next section | \] / } / Tab | `agent_view.next_section` |
| Fold / unfold section | ← / → | `navigation.left`, `navigation.right` |
| Open row, toggle header, toggle **Show more**, or load older | Enter | `cli.enter` |
| Open, grow, or close digest dock | Space | `agent_view.digest` |
| Allow docked approval once | 1 | _(not remappable)_ |
| Deny docked approval (with optional reason) | 2 | _(not remappable)_ |
| Start a new conversation in the pane | n | `agent_view.new` |
| Pin or unpin conversation | p | `agent_view.pin` |
| Mark idle conversation unread or read | u | `agent_view.unread` |
| Stop running or waiting conversation | s | `agent_view.stop` |
| Rename conversation | F2 | `item.rename` |
| Archive or restore conversation | F3 | `agent_view.archive` |
| Undo last archive | z | `agent_view.undo` |
| Delete conversation | F4 | `item.delete` |
| Dismiss shared-server update notice | x | `agent_view.dismiss_notice` |
| Open search bar | / | `agent_view.search` |
| Show live shortcut list | ? | `agent_view.help` |
| Clear search, or return to conversation | Esc | `cli.escape` |

#### Remap shortcuts

To override or bind Agent View actions, add their action names to `~/.gemini/antigravity-cli/keybindings.json`. Default `agent_view.*` bindings aren’t written to the file automatically; only the entries you add are stored. Setting an action to `[]` unbinds it:

```json
{
  "agent_view.digest": ["q"],
  "agent_view.only": ["alt+shift+left"],
  "agent_view.conversation_only": ["alt+shift+right"]
}
```

Keep these rules in mind when customizing Agent View keys:

- **List keys stay scoped to the list:** `agent_view.*` list actions replace only the list’s default keys for that action and don’t affect typing in the chat pane. They can’t reuse a layout shortcut or a global navigation key that Agent View already uses.
- **Layout keys can’t type text:** Because layout actions run before the prompt or list sees the key, the CLI ignores bindings to plain printable characters or `space` (alone or with `shift`), as well as keys already bound to an unmoved list action.
- **Approval keys are fixed:** 1 and 2 can’t be remapped. Press ? in the list at any time to see your active bindings.

### Troubleshooting

| Symptom | Cause | Resolution |
| --- | --- | --- |
| Option + \[ types `“` on macOS instead of opening Agent View | Your terminal doesn’t use the Kitty keyboard protocol and isn’t sending Option as Meta/Alt. | Turn on **Use Option as Meta key** (or **Option as Alt**) in your terminal settings, or remap `agent_view.focus_left` and `agent_view.focus_right`. |
| `flags provided but not defined` for `--no-server` or `--server` | A global flag was passed after `agentview`. | Put global flags before the subcommand: `agy --no-server agentview`. |
| `no shared CLI server is running` | You ran `agy --server` when no shared server or Remote Control daemon is active. | Run `agy server start` (or `agy remote-control start`), or launch with `agy agentview` to start one automatically. |
| `shared CLI server requires saved CLI credentials` | No valid OAuth session is stored, or your credentials expired. | Run `agy login` to sign in, then retry `agy server start` or `agy agentview`. |
| `Status: unreachable` in `agy server status` | A process holds `cli-server.lock` but isn’t answering health checks. | Run `agy server restart --force` (or check `~/.gemini/antigravity-cli/daemon/cli-server.log`). If managed by Remote Control, run `agy remote-control stop && agy remote-control start`. |
| `shared server (pid <pid>) is managed by remote-control` | You ran `agy server stop` or `agy server restart` against a Remote Control daemon. | Use `agy remote-control stop` and `agy remote-control start` so you don’t lose the Remote Control tunnel. |
| Row shows `○` and `open in another terminal` | That conversation is active in a separate standalone CLI process. | Interact with it in the owning terminal, or close that session and launch both terminals against the shared server (`agy agentview` or `agy --server`). |
| 1 and 2 don’t respond in the digest dock | The request is truncated, is a file edit or question, is still in its 400 ms arming delay, or was already answered. | Press Space again to expand the dock so the full command fits, pause briefly before pressing, or press Enter to answer in the conversation pane. |
| `--server is only supported for interactive local sessions` | `--server` was combined with `-p`, `--remote-agent`, `--remote-control`, `GEMINI_API_KEY`, or Application Default Credentials. | Omit `--server` to run that session in its default mode. |

## Notes

- Source: https://antigravity.google/docs/cli/agent-view (retrieved 2026-12-23). Images and on-page navigation links are not reproduced.

## Related

- [Shared local CLI server](./shared-local-server.md)
- [CLI slash commands](./reference-slash-commands.md)
