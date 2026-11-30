---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/install-cli
---

# Install the Kf CLI

Install the `kf` CLI (v2.11.31 in this documentation) when you already have access to a GKE cluster running a full Kf installation. After installing it and connecting to the cluster, you can run any Kf command (see the Kf command reference at https://docs.cloud.google.com/migrate/kf/docs/2.11/cli).

## Signature / Usage

### Before you begin

Connect to the cluster that runs Kf:

```bash
gcloud container clusters get-credentials CLUSTER_NAME \
    --project=CLUSTER_PROJECT_ID \
    --zone=CLUSTER_LOCATION
```

### Linux

Installs the Kf CLI for your user in `${HOME}/.local/bin` (the source installs it for all users on the system).

Adapted (not in the official docs): the binary is moved into the user's own `${HOME}/.local/bin` (added to `PATH`) instead of `/usr/local/bin` with `sudo mv`.

```bash
gcloud storage cp gs://kf-releases/v2.11.31/kf-linux /tmp/kf
chmod a+x /tmp/kf
mkdir -p "${HOME}/.local/bin"
mv /tmp/kf "${HOME}/.local/bin/kf"
export PATH="${HOME}/.local/bin:${PATH}"
```

### Mac

Adapted (not in the official docs): the binary is moved into the user's own `${HOME}/.local/bin` (added to `PATH`) instead of `/usr/local/bin` with `sudo mv`.

```bash
gcloud storage cp gs://kf-releases/v2.11.31/kf-darwin /tmp/kf
chmod a+x /tmp/kf
mkdir -p "${HOME}/.local/bin"
mv /tmp/kf "${HOME}/.local/bin/kf"
export PATH="${HOME}/.local/bin:${PATH}"
```

### Cloud Shell

Installs `kf` on your Cloud Shell instance if you use `bash`; the instructions may need to be modified for other shells.

```bash
mkdir -p ~/bin
gcloud storage cp gs://kf-releases/v2.11.31/kf-linux ~/bin/kf
chmod a+x ~/bin/kf
echo "export PATH=$HOME/bin:$PATH" >> ~/.bashrc
source ~/.bashrc
```

### Windows

Downloads `kf` to the current directory. Add it to the path to call it from anywhere else.

```bash
gcloud storage cp gs://kf-releases/v2.11.31/kf-windows.exe kf.exe
```

### Upgrade the CLI and validate versions

To upgrade an existing CLI, run the same install commands for your platform, then validate that the CLI and server versions match. The CLI version is listed under `Kf Client`; the Kf server version is listed under `kf["app.kubernetes.io/version"]`:

```text
$ kf debug
...
Version:
  Kf Client: v2.11.31
  Server version:                   v1.31.1-gke.2105000
  kf\["app.kubernetes.io/version"\]: v2.11.31
...
```

## Notes

- The source repeats the four platform blocks under "Upgrade the CLI"; the Windows text there reads "This downloads `kf` to current directory" (otherwise identical commands).
- The `kf debug` output block is shown in the source as an indented (non-fenced) block; it is an output example, so the `...` elisions are the source's.
- Adapted from the official docs: the source installs the CLI with `sudo mv /tmp/kf /usr/local/bin/kf` (for all users); the example moves it without `sudo` into `${HOME}/.local/bin` and puts that directory on `PATH` for the current shell (add the `export PATH=...` line to your shell profile to keep it).
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/install-cli (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [install.md](./install.md)
- [upgrade.md](./upgrade.md)
- [quickstart.md](./quickstart.md)
