---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/upgrade
---

# Upgrade a Workbench instance environment

Workbench instances are Deep Learning VM Images instances with JupyterLab enabled. You can upgrade the environment automatically (on a schedule you set at creation) or manually. Upgrades replace the boot disk image and preserve the data disk.

## Signature / Usage

Manual upgrade from the command line. Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/upgrade (gcloud 593.0.0 help):

```bash
gcloud workbench instances upgrade example-instance \
  --location=us-central1-a
```

Console: **Instances** page, click the instance name, **Upgrade** on the **Instance details** page, confirm your data is backed up, then **Upgrade**. To roll back, use **Rollback** under **Upgrade history**; the instance is rolled back to the previous version.

## Options / Props

### Components after an upgrade

| Component | Upgrade result |
|---|---|
| Machine learning frameworks | Upgraded |
| Machine learning data | Preserved |
| Preinstalled dependencies | Upgraded |
| User-installed libraries | By default, must be reinstalled |
| Local files in the `/home/jupyter` directory | Preserved |
| Local files in any other `/home/` directory | Not preserved |
| Preinstalled operating system packages | Upgraded |
| User-installed operating system packages | Not preserved |
| GPU drivers | Upgraded |
| Notebooks | Preserved |
| User configurations | Preserved |

## Notes

- Upgrade methods: automatic, by enabling **Environment auto-upgrade** when you create the instance with a **Weekly** or **Monthly** schedule, **Weekday** and **Hour** (only a running instance is upgraded; a stopped instance isn't upgraded even if auto upgrade is enabled); or manual, for an existing instance that meets the requirements (the instance must be running).
- Requirements: the Notebooks API must be enabled in the instance's Google Cloud project; upgradable instances are dual-disk, with one boot disk and one data disk; for container-based instances Workbench upgrades the OS, and the image version depends on the image pulled by your Dockerfile (consider the `latest` tag).
- The auto upgrade schedule is stored in the `notebook-upgrade-schedule` metadata entry in unix-cron format, Greenwich Mean Time (GMT). To check whether an instance can be upgraded, Workbench uses the API method `checkUpgradability`, which checks for a newer version of the image on the instance's boot disk.
- Backward compatibility isn't guaranteed: make a copy of your data before upgrading, and check the release notes first. Upgrades can affect user operations that are running.
- An upgrade replaces the boot disk (the data disk is kept); try upgrade and rollback in a disposable project first. If upgrading isn't an option, migrate your data to a new instance.
- pip libraries installed with the `--user` flag go to `/home/jupyter/` and are preserved. In a kernel created from a custom container, pip or Conda libraries persist only while the kernel runs; add installations to your Dockerfile for persistent libraries, or use `--user` to persist them until instance restart.
- Workbench only upgrades an instance if there is a newer environment version for the VM image it is based on; the version is shown in the **Version** column.
- To check for a newer version in the Console, open **VM details > View in Compute Engine**; the message "This instance needs to be upgraded" appears if one is available.
- The source page has no code; the command above is from the gcloud help.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/notebooks/workbench/instances/upgrade (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/workbench/instances/upgrade (gcloud 593.0.0 help)

## Related

- [migrate.md](./migrate.md)
- [image-versioning.md](./image-versioning.md)
- [create.md](./create.md)
