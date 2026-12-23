---
source: https://docs.cloud.google.com/shell/docs/quotas-limits
---

# Quotas and limits

Cloud Shell uses quotas and system limits to help maintain fairness and reduce spikes in resource use. Quotas have default values you can typically request adjustments for; system limits are fixed values that can't be changed.

## Signature / Usage

### Viewing your weekly Cloud Shell quota

Click **Session information** and then click **Usage quota**. A dialog displays the hours remaining in your quota, the total number of hours, and the date and time the quota resets. If you reach your quota, wait until that time or upgrade to Cloud Workstations, which has no weekly usage limitations.

### Clearing disk space

If the storage reaches 100% capacity or runs out of file system inodes, Cloud Shell cannot create temporary files such as lock files, write shell history, or establish terminal sessions, and starting a session fails. If you see `no space left on device`, or cannot connect for this reason:

1. If the terminal cannot start normally, open [Safe mode](./how-cloud-shell-works.md) with `https://console.cloud.google.com/?cloudshell=true&cloudshellsafemode=true`.
2. Check persistent disk block usage:

   ```sh
   df -h /home
   ```

3. Check file system inode usage (thousands of small files can prevent file creation even when disk space appears to be available):

   ```sh
   df -i /home
   ```

4. Remove build caches and temporary files.

   > **Warning:** the `rm -rf` below permanently deletes these cache directories. Check what they contain first; the `du` command below shows only their sizes. The official command also deletes `.m2/repository`, but that directory can hold artifacts you installed locally that cannot be downloaded again, so it is not in the removal below: delete only individual artifacts there that you have confirmed you can download again.

   Adapted (not in the official docs): the user name is held in one variable guarded by `${cs_user:?}` with quoted paths, and a size check of the same directories is added before the removal.

   ```sh
   cs_user="${SUDO_USER:-$USER}"
   du -sh -- "/home/${cs_user:?}/.cache" "/home/${cs_user:?}/.npm" "/home/${cs_user:?}/.m2/repository" "/home/${cs_user:?}/.gradle/caches" "/home/${cs_user:?}/.gradle/wrapper"
   ```

   Adapted (not in the official docs): same guarded variable and quoted paths as the size check above; `.m2/repository` is left out.

   ```sh
   cs_user="${SUDO_USER:-$USER}"
   rm -rf -- "/home/${cs_user:?}/.cache" "/home/${cs_user:?}/.npm" "/home/${cs_user:?}/.gradle/caches" "/home/${cs_user:?}/.gradle/wrapper"
   ```

5. Clean up Python bytecode files. Preview the directories first:

   Adapted (not in the official docs): the user name is guarded as in step 4, and `-prune` lists only the topmost match.

   ```sh
   cs_user="${SUDO_USER:-$USER}"
   # Preview directories that will be removed
   find "/home/${cs_user:?}" -type d -name "__pycache__" -prune
   ```

   Then remove them:

   Adapted (not in the official docs): the official single fence is split so that the preview and the removal are run separately; the user name is guarded as in step 4, and `-prune` stops `find` from entering a directory it is about to remove.

   ```sh
   cs_user="${SUDO_USER:-$USER}"
   # Remove them
   find "/home/${cs_user:?}" -type d -name "__pycache__" -prune -exec rm -rf {} +
   ```

6. Re-check block and inode usage to confirm space was freed:

   ```sh
   df -h /home
   df -i /home
   ```

7. If you used Safe mode, click **More**, click **Default Mode**, and then click **Restart**.

### SSH public keys

Each Cloud Shell environment stores a maximum of 10 SSH public keys. You can add public keys with the Cloud Shell API (`users.environments.addPublicKey` or `users.environments.start`), which `gcloud cloud-shell` commands also use when connecting over SSH. When you add a new distinct key to an environment that already has 10, Cloud Shell permanently removes the oldest registered key; removed keys can't be restored. Adding a key that is already registered has no effect.

### Corporate proxies, firewalls, and SSL inspection

With forward proxies, firewalls, or solutions that perform active SSL/TLS inspection (such as Zscaler), the terminal connection might fail: it hangs on **Connecting to your Cloud Shell instance**, shows **Google Cloud Shell is temporarily unavailable. Try connecting in a few minutes.**, or the browser developer tools show failed WebSocket upgrade handshakes or repeated connection timeouts. The network administrator must:

1. Permit bidirectional `WSS` and `HTTPS` traffic to port 443 for `*.cloudshell.dev`, `shell.cloud.google.com`, `ssh.cloud.google.com`, and `ide.cloud.google.com`, and exempt each of these endpoints from SSL/TLS inspection with a bypass rule.
2. Permit bidirectional `HTTPS` traffic to port 443 for `*.googleapis.com`, `*.gstatic.com`, `console.cloud.google.com`, and `accounts.google.com`.
3. Check that forward proxies support the HTTP/1.1 `Upgrade: websocket` and `Connection: Upgrade` headers.
4. Check that proxy TCP and WebSocket idle timeouts for `*.cloudshell.dev` and `shell.cloud.google.com` allow long-lived idle connections.

### Required `.bashrc` content

Cloud Shell can produce errors if the `.bashrc` file is modified or deleted. The `.bashrc` file must contain the following lines:

```sh
  if [ -f "/google/devshell/bashrc.google" ]; then
    source "/google/devshell/bashrc.google"
  fi
```

### `gcloud` output formatting

By default, Cloud Shell enables gcloud accessibility features, so table output is rendered as a flattened list. To restore boxed tables for many commands, append the following to the end of your `$HOME/.bashrc` file:

```bash
gcloud config set accessibility/screen_reader false
```

## Options / Props

| Limit | Value |
| --- | --- |
| Default weekly Cloud Shell usage quota | 50 hours |
| Non-interactive sessions | Ended automatically after 40 minutes |
| Maximum session length | 12 hours (new session can start immediately) |
| Inactive VM | Terminates if the session is inactive for 40 minutes; changes outside `$HOME` are lost |
| SSH public keys per environment | 10 (adding another permanently removes the oldest) |
| `$HOME` persistent disk | 5 GB (per user, across projects; counts all files incl. installed software) |
| `$HOME` recycling | Deleted if you delete it or don't access Cloud Shell for 120 days (email notification first) |
| First connection | Can take up to 25 seconds (home disk creation); subsequent connections about five seconds; slower if unused for a week |
| Users | Not available to users younger than 18 or whose age is unknown |
| Editor extensions | Installation of custom Cloud Shell Editor extensions is not supported |
| Browsers | Latest Google Chrome, Mozilla Firefox, Microsoft Edge, Microsoft Internet Explorer 11+, Apple Safari 8+; Safari in private browser mode is not supported |

## Notes

- Adapted from the official docs: the official cache removal is a single `rm -rf` of `/home/${SUDO_USER:-$USER}/...` paths; here the user name goes through `${cs_user:?}` with quoted paths, a `du -sh` size check comes first, and `.m2/repository` is not deleted because locally installed artifacts there may not be recoverable. The `find` preview and removal are split into two fences, with the same `${cs_user:?}` guard and `-prune` added.
- Cloud Shell is intended for interactive use only. Coin mining and network scanning using Cloud Shell are strictly prohibited; violating the Terms of Service results in Cloud Shell being disabled for your account.
- If your session is terminated and can't be re-established because you violated a service limit or the terms of service, Cloud Shell displays an error with additional information; to appeal, open a ticket with details on your workload at Google Cloud console Support (https://console.cloud.google.com/support).
- The majority of these limits are not present in Cloud Workstations.
- To prevent `$HOME` deletion due to 120 days of inactivity, start a session. For sensitive data you want to store long term, consider Cloud Storage.
- Third-party cookies: the Cloud Shell Editor can't load if third-party cookies are disabled (default in many browsers' private modes). You can still use it in its own window via **Open in New Window**, or by navigating to port 970 using Web Preview.
- Ephemeral mode offers faster connection performance but all files you create in your session are lost on session end.
- The page's `.bashrc` snippet keeps its two-space inner indentation from the source.
- Source: https://docs.cloud.google.com/shell/docs/quotas-limits (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [how-cloud-shell-works.md](./how-cloud-shell-works.md)
- [using-cloud-shell.md](./using-cloud-shell.md)
- [using-web-preview.md](./using-web-preview.md)
- [resetting-cloud-shell.md](./resetting-cloud-shell.md)
