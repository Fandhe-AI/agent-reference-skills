---
source: https://antigravity.google/docs/troubleshooting
---

# App troubleshooting

Fix common problems with starting the Antigravity App, signing in, and errors you might see in chat.

## Signature / Usage

Snippet taken from the sections below:

```bash
antigravity-app --ozone-platform-hint=auto
```

## Options / Props

### Quick reference

| What you see | Go to |
| --- | --- |
| Blank or dark window on launch | [App shows a blank window](#app-shows-a-blank-window) |
| App times out or closes while starting | [App doesn’t finish starting](#app-doesnt-finish-starting) |
| Download failed during install or update, or the App stops updating | [Download or update fails](#download-or-update-fails) |
| Browser doesn’t open, sign-in never finishes, or your account can’t sign in | [Sign-in doesn’t finish](#sign-in-doesnt-finish) |
| Sign-in times out on a work network | [Sign-in times out behind a proxy](#sign-in-times-out-behind-a-proxy) |
| `Missing X server` or `$DISPLAY` error on ChromeOS | [ChromeOS display errors](#chromeos-display-errors) |
| **Model unavailable, retrying** | [Model unavailable, retrying](#model-unavailable-retrying) |
| **Agent execution terminated due to error** | [Agent execution terminated due to error](#agent-execution-terminated-due-to-error) |

Tip

Many startup and sign-in problems are already fixed in recent releases. Before you try anything else, update to the latest version from the [download page](https://antigravity.google/download).

### App shows a blank window

#### Symptom

The App opens to a blank or dark window and never loads.

#### Cause

A known cause is antivirus or endpoint security software interfering with the App while it loads.

#### Resolution

1. Update to the latest version from the [download page](https://antigravity.google/download).
2. If you use antivirus or endpoint security software, allow Antigravity in it.
3. Quit the App fully and open it again.
4. If the window is still blank on the latest version, you can’t reach the in-app feedback form, so get help from the [FAQ](https://antigravity.google/docs/faq/) instead. Gemini Enterprise users on macOS can find the App log path in [Collect diagnostic logs for support](https://antigravity.google/docs/business/troubleshooting#collect-diagnostic-logs-for-support).

### App doesn’t finish starting

#### Symptom

The App times out while starting, or closes right after you open it.

#### Cause

The App runs a background service on your computer. Startup can fail if security software blocks that service or if your disk is full.

#### Resolution

1. Quit the App fully and open it again.
2. If you use antivirus or endpoint security software, check that it isn’t blocking Antigravity.
3. Free up disk space. A full disk can cause the App to crash while writing logs (version 2.40.0 fixed full-disk crashes).
4. Update to the latest version from the [download page](https://antigravity.google/download).

### Download or update fails

#### Symptom

Installing or updating the App fails with a download error, or the App stops updating.

#### Cause

The download was interrupted, or a firewall or proxy on your network blocks the hosts the App uses to check for and download updates. When the update hosts are blocked, the App stops updating without showing an error.

#### Resolution

- Download the latest installer directly from the [download page](https://antigravity.google/download) and install it.
- **Upgrading from an older Linux install:** See [Upgrading from an older Linux install](https://antigravity.google/docs/getting-started/#upgrading-from-an-older-linux-install) to switch to the auto-updating `.deb` or `.AppImage` package.
- On a work network, ask your administrator to allow the update and download hosts listed in [Network allowlists and mTLS endpoints](https://antigravity.google/docs/business/networking#network-allowlists-and-mtls-endpoints).

### Sign-in doesn’t finish

#### Symptom

The browser doesn’t open when you click sign in, the App stays on the sign-in screen after the browser says you’re signed in, or the App says your account can’t sign in.

#### Resolution

- **If the browser doesn’t open,** select **Copy sign-in link**, paste the link into your browser, and finish signing in there.
- **If the App keeps waiting after you sign in,** select **Back** on the sign-in screen and sign in again.
- **If the App says your account can’t sign in,** check the account requirements for your account type:
  - Personal Google Account: [Why can’t I sign in with my personal Google Account?](https://antigravity.google/docs/faq#why-cant-i-sign-in-with-my-personal-google-account)
  - Google Workspace account: [Can I use Antigravity with my Google Workspace account?](https://antigravity.google/docs/faq#can-i-use-antigravity-with-my-google-workspace-account)
  - Gemini Enterprise: sign in with **Use Business Account**, and see [Common sign-in and license issues](https://antigravity.google/docs/business/troubleshooting#common-sign-in-and-license-issues).
- **If sign-in still fails,** select the **Having trouble signing in?** link on the sign-in screen and send a report with your logs.

### Sign-in times out behind a proxy

#### Symptom

Sign-in or requests to Antigravity time out on a work network that uses a proxy.

#### Resolution

- **Windows and macOS:** update to the latest version from the [download page](https://antigravity.google/download). The App uses your system proxy settings.
- **Linux:** set the `HTTPS_PROXY` environment variable (and `NO_PROXY` for hosts that should skip the proxy), then start the App from that same terminal so it picks them up.
- If your network still blocks the connection, ask your administrator to allow the hosts listed in [Network allowlists and mTLS endpoints](https://antigravity.google/docs/business/networking#network-allowlists-and-mtls-endpoints).

### ChromeOS display errors

#### Symptom

Launching Antigravity on ChromeOS fails with a `Missing X server` or `$DISPLAY` error.

#### Resolution

- Launch Antigravity with Wayland/X11 auto-detection from the Linux **Terminal**:

  ```bash
  antigravity-app --ozone-platform-hint=auto
  ```

- **Missing shared libraries (`.tar.gz` archive):** If launching an extracted `.tar.gz` build fails with missing Linux shared libraries (such as `libnss3` or `libnspr4`), install the `.deb` package (`sudo apt install ./Antigravity.deb`) so `apt` resolves all required Linux dependencies automatically.

- If display errors persist, right-click **Terminal** in the ChromeOS shelf, select **Shut down Linux**, reopen **Terminal**, and launch Antigravity again.

- For full Chromebook setup steps (including running in Chrome with no local install), see [Installing on ChromeOS](https://antigravity.google/docs/getting-started/#chromeos).

### Errors in chat

#### Model unavailable, retrying

The model is temporarily busy or the connection had a brief problem, so Antigravity retries automatically and shows a countdown. Reaching your plan’s usage limit shows a separate limit message instead. If retries keep failing, select a different model and try again.

#### Agent execution terminated due to error

The turn stopped because of an error that Antigravity couldn’t recover from, such as a dropped connection. Send your message again. If it keeps happening in the same conversation, start a new conversation. When you [send feedback](#get-help), include the **Error ID** if one is shown with the message.

### Get help

If these steps don’t fix the problem, go to **Settings** > **Give Feedback**, or type `/feedback` in the message box. Describe what happened and leave **Attach Antigravity server logs** turned on. The logs help the team find what went wrong.

If the App won’t open far enough to send feedback, visit the [FAQ](https://antigravity.google/docs/faq/).

## Notes

- Images, videos and navigation link lists of the source page are not included.
- Source: https://antigravity.google/docs/troubleshooting (`.md` twin, retrieved 2026-12-26)

## Related

- [README](./README.md)
