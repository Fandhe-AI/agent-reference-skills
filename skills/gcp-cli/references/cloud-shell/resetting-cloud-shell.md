---
source: https://docs.cloud.google.com/shell/docs/resetting-cloud-shell
---

# Disable or reset Cloud Shell

Turn off Cloud Shell access for managed users, or reset your Cloud Shell instance to reprovision a clean home directory and restore default settings.

## Signature / Usage

### Disable Cloud Shell for managed user accounts

To disable Cloud Shell for Google Workspace and Cloud Identity managed user accounts, go to the Google Admin console and navigate to **Apps** > **Additional Google services** > **Google Cloud Platform** > **Cloud Shell Settings** and disable **Cloud Shell Access Settings**.

To disable Cloud Shell for specific users, use access groups: add individual users to the group and turn off the group's Cloud Shell access setting.

### Reset Cloud Shell

Before resetting, review Cloud Shell troubleshooting (https://docs.cloud.google.com/shell/docs/troubleshooting). Safe mode (see Notes) may let you fix a broken dotfile without a reset.

To restore your Cloud Shell home directory to a clean state:

1. Check for personal files in the home directory and note that the next step deletes these files:

```sh
ls -a $HOME
```

To keep any of the listed files, copy them to a destination outside Cloud Shell before the next step, for example by [downloading them](./uploading-and-downloading-files.md) to your local machine.

2. Remove all files from your home directory.

> **Warning:** this permanently deletes all files in your persistent `$HOME` directory, including personal code, git repositories, SSH keys, credentials, and custom configurations.

The official page gives a command for this step that deletes the whole Cloud Shell home directory as root. It is not reproduced here because the deletion is irreversible; back up the files listed in step 1 and follow the official reset page inside Cloud Shell.

3. In the Cloud Shell menu, click **More** and then click **Restart**. If prompted, click **Restart** in the confirmation dialog. This provisions a new VM and restores the home directory to its default state.

## Notes

- Destructive: the official step 2 deletes the whole home directory irreversibly and Cloud Shell can't recover deleted files; the command is intentionally omitted (see the Source page).
- Safe mode is described in [how-cloud-shell-works.md](./how-cloud-shell-works.md).
- Source: https://docs.cloud.google.com/shell/docs/resetting-cloud-shell (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [how-cloud-shell-works.md](./how-cloud-shell-works.md)
- [configuring-cloud-shell.md](./configuring-cloud-shell.md)
- [quotas-limits.md](./quotas-limits.md)
