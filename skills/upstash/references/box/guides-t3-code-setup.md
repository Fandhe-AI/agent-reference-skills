# Guide: Host T3 Code in a Remote Sandbox and Connect from the Desktop App

Run T3 Code in an Upstash Box and use it from the T3 Code desktop app with T3 Connect. Create a box with **Keep alive** (**Fixed**) turned on.

## Signature / Usage

Run these in the box's **Terminal** tab. The first line keeps T3 Code's data on persistent storage.

Adapted (not in the official docs): the official one-liner pipes the installer straight into `sh`; download and inspect it first.

```bash
mkdir -p /workspace/home/.t3 && ln -s /workspace/home/.t3 ~/.t3
curl -fsSL https://t3.codes/install.sh -o t3-install.sh
less t3-install.sh
sh t3-install.sh
export PATH="$HOME/.local/bin:$PATH"
```

Link the box to your T3 account, then approve the printed code in the desktop app (account menu → **T3 Connect**):

```bash
t3 connect --for you@example.com
```

Start T3 Code:

```bash
TUNNEL_TRANSPORT_PROTOCOL=http2 nohup t3 serve --no-lan > /tmp/t3.log 2>&1 &
```

To start it again after a restart, set this as the box's init command:

```bash
TUNNEL_TRANSPORT_PROTOCOL=http2 nohup ~/.local/bin/t3 serve --no-lan > /tmp/t3.log 2>&1 &
```

## Options / Props

| Step | Action |
| --- | --- |
| 1 | Create a keep-alive box |
| 2 | Install T3 Code in the box |
| 3 | `t3 connect` and approve in the desktop app (ignore `Background service not ready`) |
| 4 | `t3 serve`; `t3 connect status` should end with `Tunnel connected` |
| 5 | In the desktop app the box appears as an environment: create a project, connect Claude Code or Codex, start a thread |

## Notes

- Keep-alive boxes require a paid plan; on the free plan `keepAlive: true` fails with a `403` error (Source: https://upstash.com/docs/box/overall/keep-alive, fetched 2026-12-24 from upstash/docs `1edb649b`)
- History: earlier versions of this guide used a public pairing URL, then the desktop app over SSH; the current guide uses T3 Connect
- Adapted: the installer is downloaded and inspected before running, instead of piping it into `sh`
- Source: https://upstash.com/docs/box/guides/t3-code-setup (fetched 2026-12-24 from upstash/docs `1edb649b`)

## Related

- [Keep Alive](./keep-alive.md)
- [Quickstart](./quickstart.md)
- [Snapshots](./snapshots.md)
