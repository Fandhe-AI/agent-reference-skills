<!-- source: https://code.claude.com/docs/en/self-hosted-agent-proxy-setup.md / last verified: 2026-12-23 -->

# Set up the self-hosted Agent Proxy

Public beta, Linux. Prepare a dedicated VM or pod, make the CAs and listener certificate, issue the Agent Proxy key, start the service, and point runners at it.

## Signature / Usage

Turn off auto-update for the proxy account (`~/.claude/settings.json`):

```json
{
  "env": {
    "DISABLE_AUTOUPDATER": "1"
  }
}
```

Create an empty key file at the path that the systemd unit names (to replace a key, skip this step, because the command empties a file that already exists):

```bash
sudo install -m 600 -o agent-proxy -g agent-proxy /dev/null /etc/agent-proxy/agent-proxy-key
```

Save the key script as `/usr/local/sbin/save-agent-proxy-key`, owned by root at mode 755:

```bash
#!/bin/bash
set -eu
KEY_FILE=/etc/agent-proxy/agent-proxy-key
[ -t 0 ] || { echo 'Run this in a terminal' >&2; exit 1; }
[ -f "$KEY_FILE" ] && [ -w "$KEY_FILE" ] || { echo "Can't write $KEY_FILE" >&2; exit 1; }
read -rs -p 'Agent proxy key: ' KEY
echo
[ -n "$KEY" ] || { echo 'No key entered' >&2; exit 1; }
printf '%s' "$KEY" > "$KEY_FILE"
echo Saved
```

Start the script as the proxy's account, and wait for `Agent proxy key:` before you issue the key. If `sudo -l` lists `log_input`, `log_ttyin`, or `LOG_INPUT`, `sudo` can record the key: sign in as root without `sudo`, and replace `sudo -u agent-proxy` with `runuser --pty -u agent-proxy --`:

```bash
sudo -u agent-proxy bash /usr/local/sbin/save-agent-proxy-key
```

Then issue the key at claude.ai under **Organization settings > Cloud environments** (your self-hosted environment, **Configuration** tab, **Agent proxy keys**, **Issue agent proxy key**) and enter it at the script's prompt; the script prints `Saved`.

Download the proxy:

```bash
sudo -u agent-proxy -H /var/lib/agent-proxy/.local/bin/claude self-hosted-agent-proxy download --key-file /etc/agent-proxy/agent-proxy-key
```

Check the listener from a machine in the runners' network:

```bash
timeout 10 openssl s_client -connect <proxy-host>:8443 -CAfile serving-ca.crt -verify_hostname <proxy-host> -verify_return_error -brief </dev/null
```

## Options / Props

| Item | Requirement |
| --- | --- |
| Permission | Manage the whole organization to issue the Agent Proxy key; Claude Tag set up (Owner or Claude Tag admin saves bundles) |
| Host | Linux VM (x86-64 or Arm64) separate from runners, or a Kubernetes pod |
| Proxy account | Non-root `agent-proxy`, no `sudo`, home folder mode 700, its own Claude Code v2.1.352+ |
| Checks | `curl http://127.0.0.1:8081/readyz` answers 200; `claude self-hosted-agent-proxy doctor --key-file <path>` passes |
| Runners | `--agent-proxy-url https://<proxy-host>:8443` (or `SELF_HOSTED_RUNNER_AGENT_PROXY_URL`), v2.1.352+, git 2.31+, proxy CAs trusted |

## Notes

- Protect the proxy VM and disk: identities that sessions can use (runner identity, the proxy's cloud identity, bundle or secrets-file credentials) must give no route to the machines, disks, images or secrets of the proxy, runners or orchestrator.
- Before issuing the environment's first key, update every runner to v2.1.352+; replacing a runner interrupts its sessions. The key appears once; don't put it on a command line, in chat, or in shell traces.
- Network: runners' outbound goes to the proxy only (no internet, internal hosts, DNS or metadata; leave `HTTPS_PROXY` unset); the proxy takes connections only from the runners' network or a TLS terminator, and its outbound should block internal ranges sessions don't need.
- Allow each host sessions need in a bundle, including git hosts cloned over HTTPS. A new domain entry is **Read-only** until you change its methods (`git clone` needs `POST`). Don't rely on method and path limits alone; limit each credential's permissions at the service.
- Run runners as non-root with no capabilities; never pass the runner's starting secret in command arguments. A `claude` that doesn't support the proxy ignores the address without an error, so wrappers and hooks must pass the runner's environment through.
- Check runners use the proxy: `last_poll_at` in `/healthz` shows a time, `claude self-hosted-runner decode-token` answers `this is a proxy session token`, and (with no other runner on the proxy) a session doesn't start while the proxy is stopped.
- The official page also has the CA script, systemd unit, nftables and Kubernetes egress rules, and egress check script; they are not copied here.
- Source: https://code.claude.com/docs/en/self-hosted-agent-proxy-setup.md, fetched 2026-12-23

## Related

- [Self-hosted Agent Proxy](./self-hosted-agent-proxy.md)
- [Deploy behind the Agent Proxy](./self-hosted-agent-proxy-deploy.md)
- [Agent Proxy reference](./self-hosted-agent-proxy-reference.md)
- [Update and troubleshoot the Agent Proxy](./self-hosted-agent-proxy-troubleshooting.md)
