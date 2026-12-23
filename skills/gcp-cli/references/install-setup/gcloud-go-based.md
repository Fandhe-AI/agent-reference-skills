---
source: https://docs.cloud.google.com/sdk/docs/gcloud-go-based-instructions
---

# Google Cloud CLI (Go-based) Preview

An opt-in, Go-based engine for faster startup. **Preview**: subject to the "Pre-GA Offerings Terms"; available "as is" and might have limited support. It is not part of the recommended install.

## Signature / Usage

Core commands, including `help` and `version`, run natively in Go. Commands that are not yet migrated are routed to the standard Google Cloud CLI runtime, so a fully configured environment for the standard CLI is still required.

### Install the gcloud-go component

Make sure your gcloud installation is up to date first.

Debian and Ubuntu (apt). If you have not added the gcloud CLI package source yet, import the public key and add the distribution URI (see [install-sdk.md](./install-sdk.md) for prerequisites and older distributions):

```bash
curl https://packages.cloud.google.com/apt/doc/apt-key.gpg | sudo gpg --dearmor -o /usr/share/keyrings/cloud.google.gpg
echo "deb [signed-by=/usr/share/keyrings/cloud.google.gpg] https://packages.cloud.google.com/apt cloud-sdk main" | sudo tee -a /etc/apt/sources.list.d/google-cloud-sdk.list
```

Update and install `google-cloud-cli` and `google-cloud-cli-go`:

```bash
sudo apt-get update
sudo apt-get install google-cloud-cli google-cloud-cli-go
```

Archive or interactive installer installs, and Windows (PowerShell or Command Prompt):

```bash
gcloud components install gcloud-go
```

macOS (requires gcloud CLI 596.0.0 or later on 64-bit Intel or Apple silicon; archive, interactive installer, or Homebrew installations):

```bash
gcloud components update
gcloud components install gcloud-go
```

### Enable the Go-based engine

Set `CLOUDSDK_USE_GOCLOUD`. Linux and macOS, current session (add the line to `~/.bashrc` or `~/.zshrc` to persist it):

```bash
export CLOUDSDK_USE_GOCLOUD=1
```

Windows PowerShell, current session:

```powershell
$env:CLOUDSDK_USE_GOCLOUD = "1"
```

To persist it across new shells (including Command Prompt), set a user environment variable and open a new terminal:

```powershell
[Environment]::SetEnvironmentVariable("CLOUDSDK_USE_GOCLOUD", "1", "User")
```

Windows Command Prompt, current session:

```bat
set CLOUDSDK_USE_GOCLOUD=1
```

To persist it across new shells:

```bat
setx CLOUDSDK_USE_GOCLOUD 1
```

### Verify the opt-in

```bash
gcloud config list --help
```

If you are opted in on version 596.0.0 or later, the output includes "You are currently using the Google Cloud CLI (Go-based) Preview." (earlier versions print "You are currently using the gcloud CLI's Go implementation."). If that line does not appear, the standard Python engine ran directly.

### Revert to the standard Python engine

Linux and macOS:

```bash
unset CLOUDSDK_USE_GOCLOUD
```

Windows PowerShell:

```powershell
Remove-Item Env:CLOUDSDK_USE_GOCLOUD -ErrorAction SilentlyContinue
```

Windows Command Prompt:

```bat
set CLOUDSDK_USE_GOCLOUD=
```

To remove it permanently, delete the lines that set `CLOUDSDK_USE_GOCLOUD` from shell startup files or the PowerShell profile, from Windows user or system environment variables, and from automation or CI/CD scripts that invoke `gcloud`.

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `CLOUDSDK_USE_GOCLOUD` | environment variable | Set to `1` to use the Go-based engine; unset it to go back to the standard Python engine |
| `gcloud-go` | gcloud component | Go-based engine for archive, interactive installer, Homebrew, and Windows installations |
| `google-cloud-cli-go` | apt package | Go-based engine for Debian and Ubuntu |

## Notes

- Report a bug with `gcloud feedback`, or file feedback in the public issue tracker.
- The release notes list the Preview for Linux and Windows in 595.0.0; the Preview page says macOS needs 596.0.0 or later.
- Source: https://docs.cloud.google.com/sdk/docs/gcloud-go-based-instructions (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sdk/docs/release-notes (595.0.0 entry, retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [install-sdk.md](./install-sdk.md)
- [components.md](./components.md)
