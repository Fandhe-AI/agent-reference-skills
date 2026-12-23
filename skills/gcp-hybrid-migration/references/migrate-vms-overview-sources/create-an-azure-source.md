---
source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/create-an-azure-source
---

# Migrate from an Azure source (5.0)

Migrate to Virtual Machines migrates your Azure VMs from an Azure account to Compute Engine instances. Set up Azure by registering an app, creating a custom role, assigning it to the app, then create the Azure source in Google Cloud (documentation version 5.0).

## Signature / Usage

### Prerequisites

- Enable the VM Migration API (`vmmigration.googleapis.com`) on your host project.
- Review the supported operating systems for Azure sources (supported-os-versions).

### Register your app

In the Azure portal go to App Registration and click New registration. Click Add a certificate or secret, then + New client secret, enter a description and expiry date, and click Add. Copy the client secret value; you need it when you set up the source.

### Create a custom role

Copy the Subscription ID from the Azure Subscriptions page, save the following JSON template replacing `SUBSCRIPTION_ID`, then in Access control (IAM) click + Add, Start from JSON, select the file, Review + Create, Create.

```json
  {
  "properties": {
        "roleName": "Minimum M2VM permissions role",
        "description": "This role contains the bare minimum of Azure IAM permissions to support M2VM flow",
        "assignableScopes": [
              "/subscriptions/SUBSCRIPTION_ID"
        ],
  "permissions": [
              {
              "actions": [
                    "Microsoft.Resources/subscriptions/resourceGroups/write",
                    "Microsoft.Resources/subscriptions/resourceGroups/read",
                    "Microsoft.Resources/subscriptions/resourceGroups/delete",
                    "Microsoft.Compute/virtualMachines/read",
                    "Microsoft.Compute/virtualMachines/write",
                    "Microsoft.Compute/virtualMachines/deallocate/action",
                    "Microsoft.Compute/disks/read",
                    "Microsoft.Compute/snapshots/delete",
                    "Microsoft.Compute/snapshots/write",
                    "Microsoft.Compute/snapshots/beginGetAccess/action",
                    "Microsoft.Compute/snapshots/read",
                    "Microsoft.Compute/snapshots/endGetAccess/action"
              ],
              "notActions": [],
              "dataActions": [],
              "notDataActions": []
              }
        ]
  }
  }
```

### Assign the custom role to the app

In Access control (IAM) click + Add, Add role assignment, search for the custom role by typing `m2vm`, select it, Next, + Select members, search for the registered app name, Select, then Review + Assign.

### Create an Azure source

In the Google Cloud console go to Migrate to Virtual Machines, select the Sources tab, from Add source select + Add Azure source, fill in the Create Azure source panel and click Create. Wait (up to 15 minutes but usually less) until the Source status is Active, then check your inventory for instances. Permission details: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/reference/roles-reference#permissions_to_configure_azure_as_a_source.

## Options / Props

### Azure source parameters

| Parameter | Description |
|---|---|
| Name (mandatory) | A string that identifies the source. Must conform to Compute Engine naming conventions. Cannot be updated after creating the source. |
| Google Cloud region (mandatory) | The region in Google Cloud that you want to migrate your instances to. Cannot be updated after creating the source. |
| Azure location (mandatory) | The region in Azure (for example, `centralus`) from which you want to migrate VMs. The inventory only includes VMs from this Azure location. Cannot be updated after creating the source. |
| Subscription ID (mandatory) | Part of the user credentials. Cannot be updated after creating the source. |
| Client ID (mandatory) | Part of the user credentials. |
| Tenant ID (mandatory) | Part of the user credentials. Cannot be updated after creating the source. |
| Client Secret (mandatory) | The value saved when you created the client secret. Cannot be retrieved from the Azure portal or Google Cloud console once set; can be updated with a new secret if you update the credentials. |
| Customer managed encryption key | Optional CMEK to protect your data in Google Cloud; used for all resources created under this source. |
| Optional: User tags for migration resource | Custom tag for the snapshots of your VM disks created by the service, to identify resources created by Migrate to Virtual Machines in your Azure environment. All snapshots are created under one resource group when the source is created (the name is on the Source Details page). |

### Limits

| Item | Limit |
|---|---|
| Cloud sources (AWS and Azure combined) per host project | 15 at a time (for example 10 AWS and 5 Azure, or 7 AWS and 8 Azure). To add another you must delete an existing source or use a different project. |
| Unsupported disks | Ephemeral OS disks and non-managed disks (migration attempt fails with an error). |

## Notes

- Applies to Migrate to Virtual Machines documentation version 5.0; Azure source.
- Caution (source): you cannot edit the GCP region or Azure location fields after creating your source. If you must edit them, wait 24 hours before revoking the credentials you replaced so as not to interrupt an ongoing replication cycle. If the Azure location contains a typo the source does not become active and you have to create a new source; choose the region from the drop-down or copy it from your Azure console JSON View.
- Credentials: the client secret is a credential; keep it out of source control. The source says only that you must copy the value because you cannot retrieve it later.
- Windows Server Datacenter: Azure Edition, including Windows Server 2022 and Windows Server 2025, isn't a supported operating system for migration.
- Temporary disks data is not guaranteed to be migrated with the VM and will not persist after a clone VM or cut-over VM is created.
- As part of source creation, your project is automatically added as a target project.
- Differences: you can create and edit an Azure source from the UI; there is no utilization report for an Azure source; the usage is almost identical to AWS as a source (see create-an-aws-source in the `aws-migration-ec2-eks-discovery` category).
- The source also shows the Azure portal and Console click-paths (summarized above). Try the migration in a disposable project first.
- Next step: migrating individual VMs (https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/migrating-vms).
- Source: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/migrate/create-an-azure-source (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-a-vmware-source.md](./create-a-vmware-source.md)
- [supported-os-versions.md](./supported-os-versions.md)
- [enable-services.md](./enable-services.md)
