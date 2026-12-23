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

Create the key file, then enter the key in a prompt that does not echo it:

```bash
#!/bin/bash
set -euo pipefail
umask 077
PROXY_SAN='DNS:<proxy-host>'
DEST=/etc/agent-proxy
OWNER=agent-proxy
WORK=$(mktemp -d)
trap 'status=$?; rm -rf "$WORK"; [ "$status" = 0 ] && echo OK || echo FAIL' EXIT
case $PROXY_SAN in *'<'*) echo 'Set PROXY_SAN first' >&2; exit 1 ;; esac
if [ -e "$DEST/interception-ca.pem" ] || [ -e "$DEST/tls.crt" ]; then
  echo "$DEST already holds certificates" >&2; exit 1
fi
case $DEST in /*) ;; *) echo 'Set DEST to a full path' >&2; exit 1 ;; esac
GROUP=$(id -gn "$OWNER")
[ -d "$DEST" ] || install -d -m 755 "$DEST"
if [ ! -O "$DEST" ] || [ -n "$(find "$DEST" -prune \( -perm -020 -o -perm -002 \))" ]; then
  echo "Another account owns or can write $DEST" >&2; exit 1
fi
[ -w "$DEST" ]
cd "$WORK"

printf '%s\n' '[req]' 'distinguished_name=dn' '[dn]' '[ca]' 'basicConstraints=critical,CA:TRUE' \
  'keyUsage=critical,keyCertSign,cRLSign' 'subjectKeyIdentifier=hash' > ca-conf
for ca in interception-ca serving-ca; do
  openssl req -x509 -config ca-conf -extensions ca -newkey rsa:3072 -nodes -days 1825 \
    -subj "/CN=Agent proxy $ca $(date -u +%Y%m%d%H%M%S)" -keyout "${ca}-key" -out "${ca}.crt"
done
cat interception-ca-key interception-ca.crt > interception-ca.pem

openssl req -new -config ca-conf -newkey rsa:2048 -nodes -subj "/CN=agent proxy" \
  -keyout tls.key -out tls-request
printf '%s\n' "subjectAltName=$PROXY_SAN" 'extendedKeyUsage=serverAuth' \
  'authorityKeyIdentifier=keyid' > tls-ext
openssl x509 -req -in tls-request -CA serving-ca.crt -CAkey serving-ca-key \
  -set_serial "0x$(openssl rand -hex 16)" -days 1825 -extfile tls-ext -out tls.crt
openssl verify -CAfile serving-ca.crt -purpose sslserver tls.crt
if grep -l 'PRIVATE KEY' ./*.crt; then exit 1; fi

install -m 644 interception-ca.crt serving-ca.crt "$DEST"
install -m 600 -o "$OWNER" -g "$GROUP" tls.key interception-ca.pem "$DEST"
install -m 644 tls.crt "$DEST"
```

```bash
sudo -u agent-proxy bash /usr/local/sbin/save-agent-proxy-key
```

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
