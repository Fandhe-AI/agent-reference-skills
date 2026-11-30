---
source: https://docs.cloud.google.com/vmware-engine/docs/update-center
---

# Update a private cloud with the Update center

When new software becomes available from VMware, VMware Engine tests it and makes it available through the Update center. Version updates and maintenance patches are schedulable updates; security patches are non-schedulable: Google runs them as soon as they are available and you can't schedule them.

## Signature / Usage

### Describe an upgrade

```bash
gcloud vmware private-clouds upgrades describe my-upgrade \
    --location=us-west2-a --project=my-project \
    --private-cloud=my-private-cloud
```

### Change the update schedule (Console)

In the Google Cloud console go to **Update center**, click **More actions** in the row of the private cloud, then **Review schedule**; edit the **Start date** and the **Update window**, review **Estimated end date and time**, then click **Schedule update**.

## Options / Props

### Update types

| Type | Description | Schedulable |
|---|---|---|
| Version updates | Introduce new features and upgrade the VMware stack version | Yes |
| Maintenance patches | Fix a specific issue in a VMware component | Yes |
| Security patches | Fix a security issue in a VMware component | No |

### Required permissions

| Role or permission | Purpose |
|---|---|
| `roles/vmwareengine.viewer` (VMware Engine Viewer) | View updates and announcements |
| `roles/vmwareengine.vmwareengineAdmin` (VMware Engine Admin) | View and schedule updates |
| `vmwareengine.upgrades.list`, `vmwareengine.upgrades.get`, `vmwareengine.announcements.get`, `vmwareengine.announcements.list` | Custom role: view updates and announcements |
| `vmwareengine.upgrades.update` | Custom role: schedule updates (in addition to the above) |

### Notifications

| Notification | Description |
|---|---|
| Update Announcement | Sent to all users about a maintenance or security patch that will be available within seven days, or within 30 days for version updates |
| Scheduling Available | The default update schedule of your private cloud; you can change the schedule for version updates and maintenance patches up to 15 days before the default start date, and not beyond 15 days from the default start date |
| Update Start | The start of an update for your private cloud |

Start date and time are shown in UTC. Notifications appear in the Google Cloud console, vCenter UI and NSX UI; email goes to addresses in the **Technical** category of Essential Contacts, or to users with project owner IAM roles if none are specified.

### Update window rules

| Rule | Value |
|---|---|
| Minimum weekly window | 40 hours per week across multiple days |
| Minimum per selected day | 8 hours |
| Start date | Within 15 days of the default start date, on a day included in the update window |
| Outside the window | The update pauses until the next window |

### Update states

| State | Meaning |
|---|---|
| Scheduled by default | Default schedule that you can review and edit until 7 days before the default start date |
| Scheduled by user | The default schedule was changed by a user |
| In progress | The update is ongoing |
| Paused | Waiting for the next window, or an issue was found and the update resumes after it is fixed |
| Canceled | Canceled by the system |
| Failed | The update failed |
| Completed | The update completed and the private cloud is operational |

### Preparation before an update

| Check | Detail |
|---|---|
| Storage capacity | Keep cluster storage utilization below 80% to maintain the SLA; above 80%, upgrades might take longer or fail; above 70%, add a node to avoid potential downtime |
| vSAN policies | Change VMs with a vSAN storage policy of Failures to Tolerate (FTT) 0 to FTT 1 |
| VM CD mounts | Remove CDs not compatible with vMotion |
| VMware tools | Complete installs or upgrades before the upgrade begins |
| SCSI bus sharing | Remove it if you don't want the VMs powered off |
| Inaccessible objects | Remove unused and inaccessible VMs and inaccessible external datastores from the vCenter inventory |
| DRS rules | Rules pinning a VM to a host prevent maintenance mode; disable before and enable after |
| Add-ons and third-party solutions | Verify compatibility with post-upgrade versions (backup, monitoring, DR orchestration) |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/update-center (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/upgrades/describe (gcloud 593.0.0 help)
- Source inconsistency: the page says you can change the default schedule up to 15 days before the default start date, while the state table says a default schedule can be reviewed and edited until 7 days before the default start date.
- The role labels "VMware Engine Viewer" and "VMware Engine Admin" are as the source writes them; the IAM roles and permissions reference (https://docs.cloud.google.com/iam/docs/roles-permissions/vmwareengine, retrieved 2026-11-14) titles `roles/vmwareengine.viewer` "Vmwareengine Viewer" and `roles/vmwareengine.vmwareengineAdmin` "VMware Engine Service Admin". `roles/vmwareengine.admin` ("Vmwareengine Admin") is a separate role.
- Components update and version information show **-** for security updates.
- The source also shows the Console steps for viewing update status (**View details**).
- Maintenance concepts and the `upgrades list` command are in `vmware-engine-overview-concepts` (`maintenance-updates.md`). Distance: Essential Contacts and IAM are in `gcp-foundation`.
- Not verified: `vmwareengine.upgrades.list`, `.get`, `.update` and `vmwareengine.announcements.list`, `.get` are not in the IAM roles and permissions reference (https://docs.cloud.google.com/iam/docs/roles-permissions/vmwareengine, retrieved 2026-11-14). Check `gcloud iam roles describe` on a predefined VMware Engine role before building a custom role from them.

## Related

- [known-issues.md](./known-issues.md)
- [migrate-ve1-hardware.md](./migrate-ve1-hardware.md)
