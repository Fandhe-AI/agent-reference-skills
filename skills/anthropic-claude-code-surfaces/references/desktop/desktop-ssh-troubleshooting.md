<!-- source: https://code.claude.com/docs/en/desktop-ssh-troubleshooting.md / last verified: 2026-12-23 -->

# Troubleshoot SSH sessions

Fix SSH connections that fail and SSH sessions that stop in Claude Desktop. Follow any instructions in the message first; read the full error with **View details** on the error card or **Technical details** under **Test connection**. Send `Blocked by policy` and organization-settings messages to your administrator. Third-party provider deployments also have the [third-party SSH guide](https://claude.com/docs/third-party/claude-desktop/ssh-remote-sessions).

## Signature / Usage

Reproduce the connection in a terminal (PowerShell on Windows, not Git Bash or WSL), using the `ssh` command under **View details** or the connection's values:

```bash
ssh -v -i ~/.ssh/id_ed25519 -p 2222 devbox
```

## Options / Props

| Message | What to check |
|------|----------|
| `Host did not respond`, `Host unreachable`, `Host name not found`, `Connection refused`, `Connection timed out`, `Network error`, `SSH handshake failed`, `Host closed the connection` | Try in a terminal; slow machines (over 30 seconds), jump hosts, and `ProxyCommand` need a longer `ConnectTimeout` |
| `SSH key not accepted`, `Password or code not accepted`, `Sign in to <host> again` | Set **SSH host** and **SSH key (optional)** to what you pass to `ssh`, or sign in again; send the admin your username, `ssh -v` output, and key fingerprint (`ssh-keygen -l -f`) |
| `Proxy or jump host didn’t connect`, `Check the proxy or jump host for <host>` | Read the jump host's or `ProxyCommand`'s output under **View details**; if it doesn't show the cause, try the connection in a terminal |
| `Change how you reach <host>’s jump host`, or a jump host reached through a `ProxyCommand` asks for a password or code | Replace the `ProxyCommand` line with `ProxyJump <jump host>`, or write the command as `ssh -W %h:%p <jump host>` (`ssh`, not its absolute path; move options such as `-i` into the jump host's `Host` entry) |
| `Host key changed or not trusted`, `SSH host key verification failed`, `Host denied (verification failed)` | Compare fingerprints before trusting (see Notes) |
| `Claude may stop connecting to <host>`, `Incompatible SSH server` | Old encryption method: for `SSH key exchange` update OpenSSH on the server (on the jump host if the text says `jump host`), add `ecdh-sha2-nistp521` to each `KexAlgorithms` line in its `sshd_config` and `sshd_config.d/` files whose list doesn't start with `-`, and reload `sshd` if you edited any; for a DSA key create an ECDSA key with `ssh-keygen -t ecdsa -b 384` (don't overwrite an existing file), `ssh-add`, add the public key to servers; for host key type, cipher, or MAC ask the admin to update the server |
| `Remote setup failed`, `Couldn’t set up Claude Code on <host>` | Login worked but copy or start failed: `[CLI_UNRESPONSIVE]` retry after a minute; `[LINE_NOT_RUN]` check `ForceCommand` wrappers or command filters; otherwise check remote requirements |
| `Session was interrupted` | **Try again** or send `continue`, unless the card says to send your message again |
| `<host> doesn’t have this conversation` | Restore `~/.claude/projects/`; **Start fresh** can't return to the earlier conversation |
| `Lost connection to Claude Code on <host>` | Check on the remote machine whether the work finished before **Continue here anyway**, which can repeat it |
| `Couldn’t access this folder` (macOS remote) | Move the project out of `~/Desktop`, `~/Documents`, `~/Downloads`, or an admin enables full disk access for remote users (gives every remote user the whole disk) |
| `Can’t reach <host>, and automatic retries have stopped.` | **Retry**, then check `ssh` in a terminal |
| `The connection from <host> to the API failed`, certificate errors | Set proxy and CA variables on the Linux remote machine (below) |

### Timeouts

Set `ConnectTimeout` in the host's `~/.ssh/config` entry (keep it above any `Host *` entry), then restart Desktop: more than 90 seconds plus any approval waits for jump hosts and `ProxyCommand`; more than the response time for machines slower than the 30-second default. A login that waits for phone approval must be approved within 75 seconds.

### Windows: built-in SSH client messages

`ProxyJump isn’t supported`, `Kerberos isn’t supported`, or `Host key can’t be checked` mean Desktop uses its built-in client, which also ignores settings such as `CertificateFile`. Replace a Microsoft Store install with the download buttons, check `ssh -V` shows `OpenSSH_for_Windows_` 9.4 or later (install the **OpenSSH Client** optional feature or updates), then restart Desktop.

### Proxy, certificate, and container setups

On a Linux remote machine, variables from `/etc/profile`, `~/.profile`, `~/.zshrc`, and similar files may not reach SSH sessions. Set them in `~/.claude/settings.json`, keeping existing keys:

```json
{
  "env": {
    "HTTPS_PROXY": "http://proxy.example.com:8080",
    "NODE_EXTRA_CA_CERTS": "/etc/ssl/certs/example-ca.pem"
  }
}
```

If another file sets the same variable it can take precedence: find it with `ssh devbox env`, change it, and stop the helper processes (this interrupts running tasks).

`Proxy program not found` on a macOS or Linux computer is about the `ProxyCommand` that runs on your own computer, not on the remote machine: give the program's full path in the `ProxyCommand` in your local `~/.ssh/config`, or export a `PATH` that includes its folder in your local shell startup file (such as `~/.zshrc`), then quit and reopen Desktop.

To run a session inside a container with no SSH port, connect with a `ProxyCommand` (`RemoteCommand` entries run on the outer machine):

```text
Host devbox-container
  User dev
  ProxyCommand ssh build.example.com docker exec -i devbox /usr/sbin/sshd -i
```

### Reach a port on the remote machine

Desktop leaves port forwarding off, so forward it yourself and open `http://localhost:3000`:

```bash
ssh -N -L 3000:localhost:3000 devbox
```

`open failed: administratively prohibited` means `AllowTcpForwarding` must be enabled in `sshd_config`. On a macOS 15.5 or later remote machine, `No route to host` for local network devices needs the network added to the Mac's allowed local networks.

### Missing MCP servers and plugin hooks

- Enter `/mcp` in the prompt box and read the server's status line. `Needs a browser sign-in on <host>.` requires running the server's command (such as `mcp-remote`) on the remote machine, approving in your browser, and passing the `http://localhost:` redirect URL back; see the source page for the steps.
- Desktop can omit a copied plugin's hooks (for example when either side runs Windows). Follow the in-app step, install the programs the hook calls, or install the plugin on the remote machine; organizations that rely on a blocking hook define it in the remote managed settings.

## Notes

- A rebuilt machine presents a new key, and so does an interception: if nothing changed, don't connect. Trust a key only when its fingerprint matches the machine's own (**Review new key** > **Trust new key** replaces every saved key for the host). `ssh -v -S none` shows the fingerprints `ssh` already trusts; remove a bad one with `ssh-keygen -R "<name>" -f <file>`.
- Don't run `claude --resume` on the remote machine for a conversation whose Claude Code process is still running; add `--fork-session` to continue in a copy (both still work on the same files).
- Logs: **Help > Troubleshooting** > the item starting with **Show Logs** (**in Finder** / **in File Explorer** / **in File Manager** by OS) saves a zip with `ssh.log` to Downloads; check it before sending, as it can include names and environment details.
- Source: https://code.claude.com/docs/en/desktop-ssh-troubleshooting.md (fetched 2026-12-23)

## Related

- [SSH sessions in Claude Desktop](./desktop-ssh.md)
- [Manage SSH sessions for your organization](./desktop-ssh-admin.md)
