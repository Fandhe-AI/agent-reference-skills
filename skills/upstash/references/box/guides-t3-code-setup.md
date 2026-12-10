# Guide: Host T3 Code in a Remote Sandbox and Connect from the Desktop App

Run T3 Code in an Upstash Box and connect the T3 Code desktop app on your machine to it over SSH. The agent works in the box; you drive it from the desktop app.

## Signature / Usage

```bash
ssh -i ~/.ssh/upstash_box <box-id>@us-east-1.box.upstash.com

claude auth login      # or: codex login
```

Add the box to your SSH config (run on your machine, with your box ID in place of `<box-id>`), because T3 Code connects with a host name and has no field for a key:

```bash
cat >> ~/.ssh/config <<'EOF'

Host t3-box
  HostName us-east-1.box.upstash.com
  User <box-id>
  IdentityFile ~/.ssh/upstash_box
  IdentitiesOnly yes
EOF
```

Keep T3 Code's threads and settings on persistent storage (run in the box before the first connection):

```bash
mkdir -p /workspace/home/.t3 && ln -s /workspace/home/.t3 ~/.t3
```

## Options / Props

| Step | Action |
|---|---|
| 1 | Create a box with the default settings |
| 2 | Set up an SSH key (see Shell) and connect from your terminal with it; the same key is used from T3 Code. The command is also under the **SSH** tab of **Connect** on the box's page in the console |
| 3 | Sign in your agent inside the box (Claude Code and Codex are preinstalled); the login is saved in the box |
| 4 | Add the `t3-box` alias to `~/.ssh/config` |
| 5 | In the T3 Code desktop app: **Settings > Connections > Remote environments > Add environment**, choose **SSH**, enter `t3-box` as the host. T3 Code downloads its server into the box, starts it and forwards the port (the first connection is slower) |
| 6 | Add a project and start a thread; keep projects under `/workspace/home` |

## Notes

- There is no public URL or init command to set up; everything goes through the SSH connection. When the box has been idle it pauses, and the next time you open the app T3 Code connects and starts the server again
- If a thread says "Claude could not authenticate", the step 3 sign-in is missing: sign in and start a new thread
- The earlier version of this guide (fetched 2026-11-14) served T3 Code from a public URL with a pairing link and an Init Command; the docs rewrote it on 2026-11-22 to the desktop-app / SSH flow above, so the pairing-URL steps no longer apply
- Provider settings: https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-claude.md and https://github.com/pingdotgg/t3code/blob/main/docs/user/providers-codex.md
- Source: https://upstash.com/docs/box/guides/t3-code-setup (re-fetched 2026-12-10 from upstash/docs `cf874bcd`; no version pin on the site).

## Related

- [Shell](./shell.md)
- [Quickstart](./quickstart.md)
- [Snapshots](./snapshots.md)
