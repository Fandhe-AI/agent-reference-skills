---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/import-export
---

# Import and export migrations with a CSV file (5.0)

The Migrate to Virtual Machines (documentation version 5.0) import and export feature lets you create, export and revise migrating VMs using a CSV file. The CSV represents the desired end state: the import creates migrations and groups, changes group memberships and updates target details to match it.

## Signature / Usage

### Target projects referenced by the CSV

Target details in the CSV are validated by type and resource naming restrictions only; validate that the resources exist in your target project yourself. List the target projects registered for the host project:

Adapted (not in the official docs): the `$ ` shell-prompt prefix of the gcloud help example is removed.

```bash
gcloud migration vms target-projects list
```

### Export a pre-filled CSV file

Console: open the Migrate to Virtual Machines page. To export source VMs select the Sources tab, select VMs from the inventory and click Export. To export existing migrations select the Groups tab, select groups and click Export.

### Import your CSV file

Console: Groups tab, Import, browse for a CSV file, Upload (skip errors with Skip errors and continue), review the import plan, Start import, then Go to groups. If the import fails you can retry the same CSV; completed actions are skipped.

### Export a template file

Console: Groups tab, Import, Export template downloads `Template.csv` (a header row and a sample row).

## Options / Props

### CSV validation rules

| Rule | Detail |
|---|---|
| Identification | Migrations and source VMs are identified by source name, source region, and either the source VM display name or the source VM ID. |
| Duplicates | The same migration or source VM cannot appear in more than one row. |
| Row limit | No more than 100 migrations or source VMs per file. |
| File size | CSV file of 100kB or less. |
| New VMs | If no migration exists for the source VM, the source VM's existence is validated and a new migration is created. |
| Missing columns | Columns missing from the CSV are ignored and migrations are not updated in those fields; empty values update the migration and remove data. |
| Multiple values | Columns can contain multiple values per VM (for example network tags or labels), separated by line breaks. |
| Unknown headers | Unknown header columns are ignored. |
| Header row | A header row is expected; the template's header row is required for a successful import. |

### Mandatory fields

| Field |
|---|
| Source name |
| Region |
| Source VM Display name or Source VM ID |

### Import plan message types

| Message |
|---|
| Create migrations |
| Create a group |
| Remove migrations from a group |
| Add migrations to a group |
| Update the target details for migrations |

## Notes

- Applies to Migrate to Virtual Machines documentation version 5.0. The same prerequisites as migrating single VMs or groups of VMs apply (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrating-vms and https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrating-vm-groups).
- You cannot delete your groups or your migrating VMs using import and export. You cannot upload a CSV while another import is in progress. The failure of any one import step stops the entire sequence. An invalid header row or too many rows blocks the import; line-level warnings can be skipped with Skip errors and continue.
- Metadata values can be very long and contain line breaks; export and import support only simple one-line values. If a migration contains unsupported metadata values, the exported CSV is redacted, and re-importing the same CSV ignores redacted metadata columns.
- Optional fields are the target details described in "Configuring the target for a migrated VM" (https://docs.cloud.google.com/migrate/compute-engine/docs/5.0/how-to/migrating-vms#configure-target).
- The import creates migrations and changes target details; try it in a disposable project first.
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/migration/vms/target-projects/list (gcloud 593.0.0 help)
- Adapted from the official docs: the gcloud 593.0.0 help example is `$ gcloud migration vms target-projects list`; the `$ ` shell-prompt prefix is removed so the command can be pasted as it is.
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/import-export (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [migration-strategy.md](./migration-strategy.md)
- [architecture-lifecycle.md](./architecture-lifecycle.md)
- [target-project.md](./target-project.md)
