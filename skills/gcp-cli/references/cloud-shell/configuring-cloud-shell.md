---
source: https://docs.cloud.google.com/shell/docs/configuring-cloud-shell
---

# Configure Cloud Shell

Cloud Shell lets you set persistent environment variables, define gcloud CLI preferences, run a customization script to initialize tools across your sessions, and adjust usage statistics collection.

## Signature / Usage

### Configuration files in your home directory

Cloud Shell provisions 5 GB of free persistent disk storage mounted as your `$HOME` directory. All files you store in your home directory, including installed software, scripts and user configuration files like `.bashrc` and `.vimrc`, persist between sessions. Since your `.bashrc` persists, it is a good way to customize Cloud Shell behavior. To have installations persist, install packages into your home directory.

### Pre-configured environment variables

When Cloud Shell is started, the active project in Cloud Shell is propagated to your `gcloud` configuration for immediate use. `GOOGLE_CLOUD_PROJECT`, the environment variable used by Application Default Credentials library support to define project ID, is also set to point to the active project. The `CLOUD_SHELL` environment variable is set to `true`; applications can check it to determine if they are running in Cloud Shell.

### gcloud CLI preferences

Your gcloud CLI preferences are stored in a temporary `tmp` folder, set for your current tab only, and do not persist across sessions. To persist them:

- To keep your configuration customizable per tab but customize the default configuration itself, add `gcloud` configuration commands (such as `gcloud config set compute/region us-central1`) to the end of your `$HOME/.bashrc` file. Every new tab inherits your project and customized default configuration but can be customized further.
- To always use the same gcloud CLI configuration, add the following to the end of your `.bashrc` file, and then run `gcloud config configurations create CONFIG_NAME` to create the configuration you'd like to use:

```bash
export CLOUDSDK_CONFIG=$HOME/.config/gcloud
```

To set the project you'd like to work on:

Adapted (not in the official docs): the placeholder `[PROJECT_NAME]` is renamed `[PROJECT_ID]` because `gcloud config set project` takes the project ID.

```bash
gcloud config set project [PROJECT_ID]
```

Your command prompt updates to the format `[USERNAME]@cloudshell:~ ([PROJECT_ID])$`. To select your preferred region:

```bash
gcloud config set compute/region us-east1
```

For a full list of properties, see the gcloud CLI properties guide.

### Environment customization script

Cloud Shell automatically runs the script `$HOME/.customize_environment` when your instance boots up. Unlike `.profile` or `.bashrc`, this script runs once when Cloud Shell boots (rather than once for each shell login). It runs as root and you can install any packages that you want to exist in each session using Debian package management commands. For example, to have erlang installed:

```sh
#!/bin/sh
apt-get update
apt-get -y install erlang
```

Execution logs of your `.customize_environment` script can be found at `/var/log/customize_environment`. The script runs as a background process and on successful execution, will touch `/google/devshell/customize_environment_done`. Because package installation runs in parallel with your logging in, the installed packages may become available a few moments after you reach the login prompt.

### Open Cloud Shell with a specified user account

The `authuser` parameter lets you specify a user account to use with Cloud Shell. You must be logged in with the specified user account; if not, Cloud Shell opens with the default logged in account.

### tmux support

Cloud Shell uses `tmux`, which improves persistence across browser tab sessions: if you refresh the Google Cloud console in a tab or connect to your Cloud Shell from a different machine, the session state is not lost. Cloud Shell supports the default `tmux` key bindings; for example, pressing **Ctrl+b** and then **%** splits the current session window into left and right panes.

### Startup failures

Syntax errors or explicit exit commands in your configured files can cause Cloud Shell to terminate at startup. When a session closes before the initial prompt, the error dialog offers a restart in Safe mode (see [how-cloud-shell-works.md](./how-cloud-shell-works.md)). Once logged in as root in Safe mode:

1. Move your `.bashrc` to a temporary backup, replace it with the default one, and restore its ownership.

   If `.bashrc.bak` already exists, the commands below change nothing and print a message: rename that backup to an unused name, then run them again. If there is no `.bashrc`, the default one is still restored.

   Adapted (not in the official docs): the official `mv -n`, `cp`, and `chown` commands are wrapped in checks, so the current `.bashrc` is not overwritten unless it was backed up first.

   ```sh
   if [ -e "/home/${SUDO_USER:?}/.bashrc.bak" ]; then
     echo ".bashrc.bak already exists; rename it and run this again"
   elif [ ! -e "/home/${SUDO_USER:?}/.bashrc" ] || mv -n "/home/${SUDO_USER:?}/.bashrc" "/home/${SUDO_USER:?}/.bashrc.bak"; then
     cp /etc/skel/.bashrc "/home/${SUDO_USER:?}/.bashrc" &&
       chown "$SUDO_USER:$SUDO_USER" "/home/${SUDO_USER:?}/.bashrc"
   fi
   ```

2. Move your other personal dotfiles, if they exist, to temporary backups.

   A file whose `.bak` already exists is not moved, so it can still break startup. The commands below print a message for it: rename that backup to an unused name, then run them again before you go to step 3.

   Adapted (not in the official docs): the three official `mv` commands are written as a loop that skips missing files and does not overwrite an existing backup.

   ```sh
   for f in .bash_profile .tmux.conf .customize_environment; do
     [ -e "/home/${SUDO_USER:?}/$f" ] || continue
     if [ -e "/home/${SUDO_USER:?}/$f.bak" ]; then
       echo "$f was not moved: $f.bak already exists"
     else
       mv "/home/${SUDO_USER:?}/$f" "/home/${SUDO_USER:?}/$f.bak"
     fi
   done
   ```

3. Click **More**, click **Default Mode**, and then click **Restart**. If Cloud Shell starts normally, one of the dotfiles is likely the cause and should be investigated.

### Usage statistics

Cloud Shell collects anonymized usage statistics on commands run inside the terminal, only on commands that come pre-installed. These metrics can't be tied back to your account and don't include personally identifiable information such as arguments. To change preferences, select **Terminal Usage Statistics** in the **Settings** menu; a change takes effect on the next session (close your tab and open another).

This is separate from gcloud usage statistics, which is enabled by default in Cloud Shell. To disable gcloud CLI metrics collection, run:

```bash
gcloud config set disable_usage_reporting true
```

## Notes

- Corrected from the official docs: the page writes `gcloud config set project [PROJECT_NAME]` (and the prompt as `([PROJECT_NAME])$`), but the `core/project` property takes a project ID, not a display name; this page uses `[PROJECT_ID]`.
- The `authuser` example URL in the fetched source is truncated (it shows only a stray backtick and `shell.cloud.google.com`), so no example URL is reproduced here.
- If you want a specific package included with Cloud Shell by default, the page asks you to submit your suggestion as feedback.
- Distance line: gcloud properties and named configurations in general are in the `config-auth` category of this skill.
- Adapted from the official docs: the startup-failure commands do not touch a dotfile whose `.bak` backup already exists (they print a message instead), and restore the default `.bashrc` even if the file is missing. They also stop with an error if `SUDO_USER` is not set (it names your account while you are signed in as root in Safe mode). The official commands use `mv -n` for `.bashrc` and plain `mv` for the other dotfiles.
- Source: https://docs.cloud.google.com/shell/docs/configuring-cloud-shell (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [how-cloud-shell-works.md](./how-cloud-shell-works.md)
- [resetting-cloud-shell.md](./resetting-cloud-shell.md)
- [quotas-limits.md](./quotas-limits.md)
- [open-in-cloud-shell.md](./open-in-cloud-shell.md)
