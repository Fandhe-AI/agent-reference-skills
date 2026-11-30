---
source: https://docs.cloud.google.com/migration-center/docs/discover-azure-vms
---

# Discover Azure VMs with the mcdc CLI

The Migration Center discovery client CLI (`mcdc`) runs an inventory discovery on an Azure account, collects information about Azure virtual machine (VM) instances, and sends it to Migration Center for assessment. The CLI authenticates either with your existing Azure credentials (Azure Cloud Shell) or with a registered application and client secret.

## Signature / Usage

### Create a custom role

Save the following JSON template and replace `SUBSCRIPTION_ID` with the Subscription ID copied from the Azure portal **Subscriptions** page. Then, in **Access control (IAM)**, click **+ Add**, click **Start from JSON**, select the file, and click **Review + Create** and **Create**.

```json
  {
  "properties": {
        "roleName": "Minimum permissions role",
        "description": "This role contains the bare minimum of Azure IAM permissions",
        "assignableScopes": [
              "/subscriptions/SUBSCRIPTION_ID"
        ],
  "permissions": [
              {
              "actions": [
                "Microsoft.Compute/virtualMachines/read",
                "Microsoft.Compute/disks/read",
                "Microsoft.Insights/MetricDefinitions/read",
                "Microsoft.Insights/Metrics/Read",
                "Microsoft.Network/networkInterfaces/read"
              ],
              "notActions": [],
              "dataActions": [],
              "notDataActions": []
              }
        ]
  }
  }
```

### Discover with existing Azure credentials (Azure Cloud Shell)

From the directory where you downloaded the `mcdc` CLI, run (Linux form):

Adapted (not in the official docs): the flags are joined with `\` line continuations and the square brackets are removed; `--subscription` and `--resource-group` are optional and can be omitted.

```bash
./mcdc discover azure --tenant TENANT_ID \
  --host-credentials \
  --subscription SUBSCRIPTION_ID \
  --resource-group RESOURCE_GROUP
```

### Discover with a client secret

To discover from any computer with access to your Azure account (Linux form). The client secret is an argument of `mcdc`, so other local users and monitoring tools can read it in the process list while the command runs; the source documents no prompt, environment variable or file for it. From the Azure Cloud Shell, use the existing-credentials form above instead, which needs no client secret:

Run this line on its own and type the value at the prompt; run the next block after the prompt returns (a multi-line paste would feed the next line to `read`):

Adapted (not in the official docs): this line is not in the source; it reads the client secret into `CLIENT_SECRET`, which the next block uses.

```bash
read -rs CLIENT_SECRET
```

Adapted (not in the official docs): the flags are joined with `\` line continuations and the square brackets are removed; `--subscription` and `--resource-group` are optional and can be omitted. The client secret is read into the variable `CLIENT_SECRET` with `read -rs` in the block above (no echo, not saved in the shell history) and passed as `"${CLIENT_SECRET}"`.

```bash
./mcdc discover azure --tenant TENANT_ID \
  --client CLIENT_ID \
  --secret "${CLIENT_SECRET}" \
  --subscription SUBSCRIPTION_ID \
  --resource-group RESOURCE_GROUP
```

The output looks similar to the following:

```text
[+] Collecting Azure VM instances...
Collecting region eu-west-1
Collected 73 Azure VM instances
[✓] Collection completed.
```

### Review the collected data

```bash
./mcdc discover ls
```

The output looks similar to the following:

```text
VM Assets
PLATFORM VM ID                        NAME              COLLECTED DATA   OS                          IP ADDRESSES
4f7bd883-b9cd-42e8-a67d-af3ec82b7f29  abc-rhel9.0-arm   AZUREVM          Red Hat Enterprise Linux    192.0.2.1
b5bcefcc-5565-4e45-a05a-fac055f73f14  def-rhel9.0-arm   AZUREVM          Red Hat Enterprise Linux    192.0.2.2
sfbcesdc-8865-4e4t-a0sf-f8sfyjf75723  ghi-ol9.3         AZUREVM          Linux/UNIX                  192.0.2.3
```

## Options / Props

### Placeholders and flags

| Name | Description |
|------|-------------|
| `TENANT_ID` | The unique identifier for your Azure Active Directory (AAD) tenant. |
| `CLIENT_ID` | The client ID created when registering the `mcdc` CLI as an application. |
| `CLIENT_SECRET` | The client secret created for the registered application. |
| `SUBSCRIPTION_ID` | The subscription ID that you want to discover. Optional; if omitted, all subscriptions in the tenant are collected. |
| `RESOURCE_GROUP` | The Azure resource group that contains the VM instances that you want to discover. Optional. |
| `--host-credentials` | Use the existing Azure credentials of the Azure Cloud Shell, without a client secret. |

### Data collected from Azure VMs

| Category | Details |
|----------|---------|
| Instance | ID, name, type, state |
| Instance type | CPU, memory |
| OS | Type and version |
| Disk | Size |
| Network interfaces | IP and MAC addresses |
| Tags, region | Tags; instance region |
| Performance metrics | CPU utilization, memory utilization, network I/O, disk I/O |

## Notes

- Applies to the Migration Center discovery client CLI (`mcdc`). Review the requirements and download the CLI first (see the Migration Center "review collector CLI requirements" and "download collector CLI" pages). Migration Center doesn't support Azure PowerShell; use Azure CLI to run the `mcdc` CLI commands.
- Client secret setup (source steps): in the Azure portal go to **App Registration**, click **New registration**, then **Add a certificate or secret**, **+ New client secret**, enter a description and expiry date, and click **Add**. Copy the secret value because you need it when you run the commands. The custom role is then assigned under **Access control (IAM)** > **+ Add** > **Add role assignment**, selecting the registered `mcdc` application and **Review + Assign**.
- Permissions granted by the custom role are read-only actions on VMs, disks, metric definitions, metrics and network interfaces. The permission details are described in the Migrate to Virtual Machines roles reference: https://docs.cloud.google.com/migrate/virtual-machines/docs/5.0/reference/roles-reference
- The source shows Linux and Windows forms of each command; only the Linux form is kept here. On Windows, use `mcdc.exe` in place of `./mcdc`. The Console and Azure portal click-paths are summarized, not reproduced.
- Corrected from the official docs: the source writes each `discover azure` command as `./mcdc discover azure --tenant TENANT_ID` followed by the flags on separate lines with blank lines between them, no `\` continuations, and the optional flags in square brackets (`[--subscription SUBSCRIPTION_ID]`, `[--resource-group RESOURCE_GROUP]`).
- Adapted from the official docs: the source writes `--secret CLIENT_SECRET` with the secret typed on the command line, where it lands in the shell history. The example reads it with `read -rs CLIENT_SECRET` (a `bash` builtin) and passes `--secret "${CLIENT_SECRET}"`; the value is still an argument of `mcdc` and can be seen in process listings while it runs. The source documents no prompt or environment variable for it.
- The source's role-assignment step says to enter `m2vm` in the custom role field, while the JSON template above names the role "Minimum permissions role"; select the custom role you created. The source's sample output shows `Collecting region eu-west-1` (reproduced above as the source writes it).
- Source: https://docs.cloud.google.com/migration-center/docs/discover-azure-vms (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [export-collected-data.md](./export-collected-data.md)
- [discover-vmware-vms.md](./discover-vmware-vms.md)
- [troubleshoot-discovery-client-cli.md](./troubleshoot-discovery-client-cli.md)
