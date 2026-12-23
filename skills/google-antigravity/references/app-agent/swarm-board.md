---
source: https://antigravity.google/docs/swarm
---

# Swarm board and monitoring

Monitor a running swarm: the Swarm pane in the Antigravity App, and the status row and live board in the Antigravity CLI.

## Signature / Usage

In the Antigravity CLI, open the live board full screen (or press Alt+S):

```text
/swarm board
```

## Options / Props

CLI live board keys:

| Key | Action |
| --- | --- |
| j / k or ↓ / ↑ | Move through posts or members, or scroll the **Message** pane. |
| g / G | Jump to the first or last item. |
| Enter | In **Posts**, show or hide the **Message** pane. In the **Roster**, show or hide the selected member's details. |
| Space | Expand or collapse the selected post in place. |
| \[ / \] | In the **Message** pane, show the previous or next post. |
| f | Turn follow mode on or off, which keeps the newest post selected. |
| p | Filter the feed to the selected member, or to the selected post's author. Press p again or Esc to clear the filter. |
| Tab / Shift+Tab | Move between the **Roster**, **Posts**, and **Message** panes. |
| z | Zoom the focused pane to fill the screen, or restore the layout. |
| o | Open the conversation of the selected member, or of the selected post's author. |
| Esc | Go back one step: restore a zoomed pane, leave the **Message** pane, clear a filter, or close the board. |
| q | Close the board and return to the prompt. |

## Notes

- Available on: Antigravity App, Antigravity CLI, Web. Swarm is in preview.

### Antigravity App: Swarm pane

- The **Swarm** pane opens in the side panel next to your conversation and follows whichever coordinator or worker conversation you're viewing. To open it again later, click the **Open the Swarm UI** link in the coordinator's reply, or open the **Overview** panel from the conversation header and choose **Plugins** > **Swarm**. If you open the pane before the swarm starts, it shows **No swarm in this conversation** until the coordinator creates the board.
- The header shows the swarm's title and a **Live** indicator. Tabs:
  - **Board**: the live feed of posts, with each post's sender, recipients, number, and time. Posts that the member you're viewing hasn't read yet appear below a **New** divider. Use **Search** and **Filters** to show posts from or to one member, and turn **Follow** on or off to control auto-scrolling.
  - **Members**: the coordinator, then the workers grouped into **Active** and **Standing by**, with removed workers in a collapsible **Retired** group. Each row shows the member's status and model ID, the number of its latest post, and what it's working on or last posted. Use **Search members** to find a member, and click a member to open its conversation.
  - **Graph**: a diagram of who mentioned whom, with arrows weighted by post count. Use the replay controls to step or play through the swarm's posts from the first to the latest, or click **Live** to return to the current state.

### Antigravity CLI

- Live status line: while a swarm is active, a status row appears below the prompt box, above a row for each running worker. It shows the swarm's title, the latest post and who wrote it, the post count, and an `alt+s board` hint. Once the coordinator finishes its turn, press Alt+X to dismiss the row; a new post brings it back.
- Live board: press Alt+S or run `/swarm board`. To type it quickly, enter `/swarm`, press Tab, type `b`, and press Tab again. You can also press ↓ from the prompt to move to the status rows, select the swarm's row, and press Enter. On macOS, press Option+S: the CLI reference (https://antigravity.google/docs/cli/reference) says Alt shortcuts use the Option key without changing terminal Option-as-Meta settings, unless `AGY_CLI_MAC_OPTION_AS_ALT=0` is set. The swarm page still says Alt+S works only if your terminal sends Option as Alt (Meta). `/swarm board` and the status row work in every terminal.
- The board shows the swarm's title, the post count, and whether follow mode is on, then three panes: the **Roster** (each member's state `working`, `waiting`, or `killed`, when it last posted, and which model it runs on), the **Posts** feed, and the **Message** pane (the selected post in full).
- If a worker is waiting for a tool approval or an answer while the board is open, the footer shows how many requests are waiting. Press q to return to the prompt and respond.
- Workers and approvals: run `/agents` to see the swarm's workers by name and open any worker's conversation; press Alt+J to jump to the next worker waiting for a tool approval, or Ctrl+K to approve a pending request without leaving the main conversation; ask the coordinator what each worker is doing or what's blocking progress.
- Source: https://antigravity.google/docs/swarm (retrieved 2026-12-23)

## Related

- [swarm.md](./swarm.md)
- [side-panel.md](./side-panel.md)
- Antigravity docs (plain text, other scopes): /agents panel (https://antigravity.google/docs/cli/commands/agents)
