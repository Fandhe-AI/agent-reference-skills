---
source:
  - https://docs.slack.dev/tools/slack-cli/guides/installing-the-slack-cli-for-mac-and-linux
  - https://docs.slack.dev/tools/slack-cli/guides/installing-the-slack-cli-for-windows
  - https://docs.slack.dev/tools/slack-cli/guides/uninstalling-the-slack-cli
---

# Install and uninstall the Slack CLI

Manual installation on macOS, Linux and Windows, plus removal.

## Signature / Usage

Manual steps:

1. Install [Git](https://git-scm.com/book/en/v2/Getting-Started-Installing-Git), which the CLI depends on.
2. Download the archive for your platform (macOS arm64/amd64 and Linux amd64/arm64 `.tar.gz`, Windows 64-bit `.zip`) from the links in the [macOS/Linux guide](https://docs.slack.dev/tools/slack-cli/guides/installing-the-slack-cli-for-mac-and-linux) or [Windows guide](https://docs.slack.dev/tools/slack-cli/guides/installing-the-slack-cli-for-windows).
3. Put the binary on your `PATH` (move it, or symlink it).
4. Verify.

```sh
ln -s "$HOME/.slack/bin/slack" "$HOME/.local/bin/slack"
slack version
```

If `slack` is not found, add `~/.local/bin` to the path in your shell profile (`~/.zshrc` shown):

```sh
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc
source ~/.zshrc
```

If the folder holding `slack` is not on the Windows path, open the Environment Variables editor from the Run window (`Win`+`R`):

```pwsh
rundll32.exe sysdm.cpl,EditEnvironmentVariables
```

Windows installation requires PowerShell rather than another shell. The installer script can also be saved first, inspected, then run with flags:

```pwsh
irm https://downloads.slack-edge.com/slack-cli/install-windows.ps1 -outfile 'install-windows.ps1'
.\install-windows.ps1 -Version 2.1.0 -Alias slackcli -SkipGit $true
```

## Options / Props

| Windows installer flag | Effect |
| --- | --- |
| `-Alias` | Install under another binary name, such as `slackcli.exe` |
| `-Version` | Install a specific CLI version |
| `-SkipGit $true` | Do not try to install Git when it is missing |
| `-?` | List all flags |

## Notes

- Runtimes (Node.js, Python, Deno) are not installed by these steps but are needed to run an app.
- If another `slack` binary exists, use a different name; the automated installers do not overwrite it. One-line automated installers are in the guides linked above.
- The Windows installer needs the PowerShell session language mode `FullLanguage`.
- Uninstalling removes the CLI only, not dependencies such as Deno.
- macOS and Linux: delete the `~/.slack` directory (this also erases saved authorizations and configuration) and the command alias (the source names `/usr/local/bin/slack`, while the install guide links into `~/.local/bin`).
- Windows: the binary is in `$HOME\AppData\Local\slack-cli` or `$HOME\.slack-cli`, general configuration in `$HOME\.slack`. Also remove the `bin` folder from the session and user `Path`.

> **Warning**: these commands recursively delete the CLI folder and `$HOME\.slack`, which holds saved authorizations and configuration.

```pwsh
rd -r $HOME\AppData\Local\slack-cli
rd -r $HOME\.slack
```

## Related

- [Authorization](./authorization.md)
- [Maintenance commands](./maintenance.md)
