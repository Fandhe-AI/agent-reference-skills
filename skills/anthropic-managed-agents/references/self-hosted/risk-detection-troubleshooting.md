<!-- source: https://platform.claude.com/docs/en/managed-agents/self-hosted/risk-detection/troubleshooting / last verified: 2026-12-10 -->

# Risk detection troubleshooting

What the console, the emails, and the server log show when risk detection doesn't work, and how to fix it.

## Signature / Usage

Search the server log before you restart the server. On Docker Compose:

```bash
docker compose logs migrate cma-server
```

On Kubernetes:

```bash
kubectl -n cma-server logs -l anthropic.com/role=server --tail=-1 --prefix
```

Run `docker compose up` only in a terminal with no `ANTHROPIC_`, `CMA_`, `SSL_CERT_`, or proxy variables set. Use the same `COMPOSE_FILE` value or `-f` options that started the stack.

## Checks

### Risk detection isn't in the console

- **Authorization service:** off if you use your own authorization service.
- **Tenants:** off on a server set up for several tenants or to reject calls with no workspace. The startup log has `risk_detection.serve stays off`.
- **Release:** [upgrade your server](./upgrade.md) to a release that includes risk detection.
- **Setting:** if `risk_detection.serve` is `false`, remove it from the settings file and apply the change. On Docker Compose, if `.env` sets `CMA_RISK_DETECTION__SERVE`, delete that line and follow the Docker Compose restart step in [Email](./email.md).
- **Database tables:** if the startup log has `the database has not applied`, run the migration again. On Kubernetes, apply the change (which runs it). On Docker Compose, run `docker compose up -d` and then `docker compose restart cma-server`. Otherwise run `cma-server migrate` and restart the servers.
- **Database privileges:** if the startup log has `lacks privileges` or `could not be checked`, the servers' database role needs privileges on the new tables. On Kubernetes, set `migrate.grantTo` in your values file to the role's name and apply the change. If you run `cma-server migrate` yourself, set `CMA_STORE__MIGRATE_GRANT_TO` to the servers' role and run the command as the role that owns the tables. Then restart the servers.
- **Proxy:** have every proxy pass `/cma-server/console/features` with the caller's `Authorization` header.

### The page says "Last check couldn't start"

Look in the server log for the reason. The server's setup stopped the check, for example because `inference.provider` is `gateway`. If an earlier check completed, the page shows **Failed** instead.

### The page says "Failed" or "Last check didn't finish"

Click **Run check**, or wait for the next check. If it fails again, search the server log for `call failed`, where `status` is your inference provider's answer. Check that the server's inference credential can call `claude-haiku-5-5`, and that you've met the provider's requirements. A check also fails if the server shuts down while it runs.

### The page says "Risk detection limit reached"

Wait until 12:00 AM UTC, when the daily spend limit resets. Then click **Run check**, or wait for the daily check. The page can also show **Couldn't check any sessions**. To stay under the limit, an administrator can select fewer agents.

### A check never finishes

Wait for it to clear. If the server crashes during a check, that check blocks new checks and clears 20 hours after it started. Turning risk detection off and on doesn't clear it. Until then, the server log can show `waits for an open run`.

### Some sessions weren't reviewed

Search the server log for `call failed`, `no usable reply`, `session not reviewed`, and `session left out`. These lines name the sessions. The page shows only a count, such as **Last checked 6 of 9 sessions**. If the gap grows, the server might have lost access to the model. Sessions are also left out if they're too large or the check reached a limit.

## Email

- **No email arrives for a flagged session:** risk detection emails only when a daily check finds new high-risk sessions. A check that fails or reaches the spend limit sends no email. It never emails about sessions a daily check found while the server had no `mail` settings. It emails about a dismissed session only if a later review flags it again. After a restart fails a daily check, the email waits for the next daily check. If an email was due, send a test email (see [Email](./email.md)) and search the server log for `risk detection email` and `refused some addresses`.
- **Emails have no link to the console:** set `console.url` and apply the change.

## Paused agents

- **An agent is paused again after you resume it:** it still meets the automatic-pause rule, so the next check can pause it again.
- **You can't resume an agent:** ask an administrator. Only an administrator can resume an agent that risk detection or an administrator paused. If the agent's page has no **Resume**, risk detection might be off on the server.

## Settings errors

The server log shows messages that contain this text. The `check-mail` command also shows the mail ones. After a fix, restart the server as in [Email](./email.md).

| Message | Fix |
| ----- | ----- |
| `mail.port: 465 is a port for TLS from the first byte` | Use port `587`. |
| `mail.username is set and the mail password is not` | Set `CMA_MAIL__PASSWORD`, or remove `mail.username`. |
| `the CMA_MAIL__PASSWORD environment variable is set and mail.username is not` | Set `mail.username`, or remove the variable. |
| `must be one plain email address` | Write `local@domain` with no display name. |
| `the server does not offer the upgrade` | Use a mail server or port that offers STARTTLS. |
| `the certificate is signed by an authority this host does not trust` | Use a certificate from an authority that your server trusts. To trust your own, see "Trust your own certificate authority" in [Email](./email.md). |
| `the certificate is not valid for the configured host` | Set `mail.host` to a name on the certificate. |
| `the server offers no sign-in form this sender can use` | Turn on `PLAIN` or `LOGIN` sign-in on the mail server. |
| `the server answered 535` | Fix `mail.username` or the password. |
| `i/o timeout`, `connection refused`, or `lookup` | Check `mail.host` and `mail.port`, and that your server can reach them directly. |
| `a key is written twice` | Merge the two sections with the same name in the settings file. |
| `console.url is not an https URL` | Use an `https` address. |
| `console.url carries a path` | Give only the scheme, host, and port. |

## Notes

- Source: https://platform.claude.com/docs/en/managed-agents/self-hosted/risk-detection/troubleshooting.md (fetched 2026-12-10).

## Related

- [Risk detection](./risk-detection.md)
- [Settings, results, and limits](./risk-detection-settings-and-limits.md)
- [Email](./email.md)
- [Upgrade](./upgrade.md)
