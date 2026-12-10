<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/email / last verified: 2026-12-10 -->

# Email

Connect your self-hosted Claude Managed Agents server to an SMTP server so that it can send risk detection alerts and tell you when it pauses an agent. Risk detection emails you when a daily check finds new high-risk sessions and when it pauses an agent. Set up email once, on the server, before you turn on risk detection. Access to self-hosted Claude Managed Agents is requested through your Anthropic account team.

## Signature / Usage

Add your SMTP server to the settings file (see [configuration reference](./configuration-reference.md)). Every email goes to all addresses in `recipients`, and each recipient sees the others. Emails link to the address in `console.url`.

```yaml
mail:
  host: smtp.example.com
  from: cma-server@example.com
  recipients:
    - alerts@example.com
  username: mailer
console:
  url: https://cma.example.com
```

If the file already has a `console` section, add `url` to it; the server doesn't start with two `console` sections. On Kubernetes, put the settings under `config` in your existing `server` block (Helm keeps only the last of two blocks with the same name and shows no error). With the quickstart's mock sign-in provider, the file is `compose.config.oidc.yaml`.

## Before you begin

- **A release that includes risk detection:** [upgrade every server](./upgrade.md) first.
- **An SMTP server:** it must offer STARTTLS with a certificate your server trusts (you can trust your own certificate authority, below). Your server must reach it directly on port 587 unless you set another port.

## Set up email

Set the password as `CMA_MAIL__PASSWORD` in the server's environment. If the SMTP server needs no sign-in, remove `username` and set no password.

Docker Compose: add the password to `.env` in single quotes. Write a single quote in the password as `\'`. The password can't have a backslash at the end or right before a single quote.

```text
CMA_MAIL__PASSWORD='your-password'
```

Kubernetes: to keep the password out of your shell history, run this on its own, type the password, and press Enter:

```bash
IFS= read -rs SMTP_PASSWORD
```

Then add it to the `cma-server-keys` Secret with this command, which keeps the Secret's other keys. If `server.secretName` is set, use that name instead. If your values file has `earlierNames: true`, find the names to use in "Kubernetes: the names of your objects" in [Upgrade](./upgrade.md).

```bash
[ -n "$SMTP_PASSWORD" ] && printf '{"data":{"CMA_MAIL__PASSWORD":"%s"}}' "$(printf %s "$SMTP_PASSWORD" | base64 | tr -d '\n')" \
  | kubectl -n cma-server patch secret cma-server-keys --type merge --patch-file /dev/stdin
unset SMTP_PASSWORD
```

The command prints `patched` when it works.

Then restart the server (a restart fails a check that is running).

- Docker Compose: use a terminal with no `ANTHROPIC_`, `CMA_`, `SSL_CERT_`, or proxy variables set, and the same `COMPOSE_FILE` value or `-f` options that started the stack. Run `docker compose up -d --force-recreate cma-server`, and check that `docker compose ps cma-server` shows `healthy`. If it doesn't, run `docker compose logs migrate cma-server`.
- Kubernetes: follow "Apply a change to the settings file" in [configuration reference](./configuration-reference.md).

## Check the result

Send a test email to each recipient. Replace `user@example.com` with the address.

Docker Compose (on an Arm host, replace `linux_amd64` with `linux_arm64`):

```bash
docker compose exec cma-server /opt/cma-server/bin/linux_amd64/cma-server check-mail \
  -config /etc/cma-server/config.yaml -to user@example.com
```

Kubernetes:

```bash
kubectl -n cma-server exec deployment/cma-server -- /usr/local/bin/cma-server check-mail \
  -config /etc/cma-server/config.yaml -to user@example.com
```

The command says whether the SMTP server accepted the email. If it fails, see settings errors in [troubleshooting](./risk-detection-troubleshooting.md). To confirm the servers use the settings, find `risk detection digest email: on` in the startup log. Then [turn on risk detection](./risk-detection-setup.md).

## Implementation details

### Trust your own certificate authority

- **Docker Compose:** if `.env` already sets `SSL_CERT_FILE`, add the certificate to that file. Otherwise save it beside `docker-compose.yml` as `ca.pem`, and run `chmod go+r ca.pem`. Uncomment the mount to `/etc/cma-server/ca.pem` in `docker-compose.yml`, and set `SSL_CERT_FILE=/etc/cma-server/ca.pem` in `.env`. If the `cma-server` service has its own `volumes:` list, add the mount there too. At each upgrade, copy `ca.pem` and repeat the `docker-compose.yml` edits before you start the new stack.
- **Kubernetes:** if `server.trustedCA.configMapName` is set, add the certificate to that ConfigMap's `ca.pem` because other connections can use it. Otherwise run `kubectl -n cma-server create configmap cma-trusted-ca --from-file=ca.pem`, and set that value to `cma-trusted-ca`.

Then restart the server as in "Set up email" above.

## Options / Props

Email settings. On Docker Compose and Kubernetes, put every setting except the password in the settings file. If you set any `mail` setting other than the password, the server doesn't start without the three required ones.

| Setting / Environment variable | Default | Description |
| ----- | ----- | ----- |
| `mail.host` / `CMA_MAIL__HOST` | None | Required. The hostname or IP address of the SMTP server with no port. The SMTP server's certificate must match it. On Docker Compose, use the full hostname. |
| `mail.port` / `CMA_MAIL__PORT` | `587` | The port of the SMTP server. Your server connects only with STARTTLS, and it doesn't start if you set `465`. |
| `mail.from` / `CMA_MAIL__FROM` | None | Required. The address the emails come from. It can't include a display name. |
| `mail.recipients` / `CMA_MAIL__RECIPIENTS` | None | Required. The addresses that get every alert, each with no display name. |
| `mail.username` / `CMA_MAIL__USERNAME` | None | The name your server signs in to the SMTP server with. Set both this and `mail.password`, or set neither. With only one, your server can't send email (for when it also doesn't start, see [risk detection settings](./risk-detection-settings-and-limits.md)). |
| `mail.password` / `CMA_MAIL__PASSWORD` (environment only) | None | The password for `mail.username`. |
| `console.url` / `CMA_CONSOLE__URL` | None | The address where people open the [console](./console.md). It must use `https` and have no path. Plain `http` works only for a loopback address or `localhost`. The alerts link to it; without it they have no link. |

## Notes

- This is a server-level feature of self-hosted Claude Managed Agents (you host the whole service); it exists so risk detection can send alerts. For what each label in the settings table means, see the "How to read the tables" section of [configuration reference](./configuration-reference.md).
- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/email.md (fetched 2026-12-10).

## Related

- [Risk detection](./risk-detection.md)
- [Risk detection setup](./risk-detection-setup.md)
- [Risk detection troubleshooting](./risk-detection-troubleshooting.md)
- [Configuration reference](./configuration-reference.md)
- [Console on your server](./console.md)
