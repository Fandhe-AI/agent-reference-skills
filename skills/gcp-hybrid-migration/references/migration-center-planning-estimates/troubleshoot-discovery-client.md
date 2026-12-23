---
source: https://docs.cloud.google.com/migration-center/docs/troubleshooting/troubleshoot-discovery-client
---

# Troubleshoot the Discovery Client

How to resolve issues with the Migration Center discovery client: logs, service account permissions in connected mode, Windows MSI installation errors, and SSH host key mismatch errors.

## Signature / Usage

### Use logs to identify issues

The discovery client writes log files for debugging on the machine where it is installed, in the `C:\ProgramData\Google\mcdc\logs` folder. Log files are limited in size, so the discovery client periodically deletes the content of old logs.

### Troubleshoot permissions and service accounts

If authorization in connected mode fails, you might lack the permissions to create a service account in your organization, or the roles to authorize the discovery client. Ask your organization administrator to create a service account for you and assign the `roles/migrationcenter.discoveryClient` role. Make sure the Cloud Resource Manager API is enabled in the project.

For a newly created Google Cloud organization, service account key creation is disabled by default. In connected mode, uploading a key is the path the installation steps give when organization policies prevent you from creating a service account: your administrator creates one with the `Migration Center discovery client` role and you upload its key in the **Add an access key** step (see [discovery-client-overview-and-setup.md](../migration-center-overview-discovery/discovery-client-overview-and-setup.md)). The discovery client authenticates to Google Cloud with a service account private key stored on the machine ([discovery-client-management-and-security.md](../migration-center-overview-discovery/discovery-client-management-and-security.md)); whether the automatic registration creates such a key, and so is also blocked by this constraint, is not confirmed. If you turn off the constraint, do so only for the project that holds the service account, not for the whole organization. With the `Organization Policy Administrator` role assigned, select that project in the resource selector, go to **IAM > Organization Policies**, click **Disable service account key creation**, **Manage Policy**, in **Applies to** select **Customize**, in **Rules** expand **Edit rule** and set **Enforcement** to **Off**, then **Set Policy**. With the gcloud CLI:

Adapted (not in the official docs): the source has only the Console steps; the command form is from `gcp-foundation` (`gcloud resource-manager org-policies disable-enforce`) with the project as the scope.

```bash
gcloud resource-manager org-policies disable-enforce iam.disableServiceAccountKeyCreation --project=PROJECT_ID
```

After the client is registered, delete the key file from the machine and turn enforcement back on for the project with `gcloud resource-manager org-policies enable-enforce iam.disableServiceAccountKeyCreation --project=PROJECT_ID`. Organizations can also exempt only tagged resources (`gcp-foundation`). Not confirmed: whether an organization that enforces the managed constraint `iam.managed.disableServiceAccountKeyCreation` also needs that one changed.

### Troubleshoot installation issues

If you install or upgrade the discovery client without being logged in as a local administrator, the MSI execution likely fails with this error:

```text
Google Cloud Migration Center discovery client Setup Wizard ended prematurely
because of an error. Your system has not been modified. To install this program
at a later time, run Setup Wizard again. Click the Finish button to exit the
Setup Wizard.
```

Right-click the MSI file and run it as an administrator. If "Run as Administrator" is hidden (specific Windows versions or domain policies), the preferred method is to open PowerShell as an administrator and run `msiexec.exe /i mcdc.msi /L*V "C:\installer.log"` (if PowerShell installation fails, check whether you use relative paths or long paths). `mcdc.msi` in this command is a relative path, so run it from the folder that holds the file; whether giving the full path of `mcdc.msi` instead avoids the failure is not confirmed. The alternative is to edit the registry to show the option in the UI.

### Troubleshoot SSH host key mismatch errors

The discovery client verifies target Linux SSH host keys using trust on first use. It records each target machine's SSH host key on first connection and rejects later connections if the key changes, logging an error similar to the following in `C:\ProgramData\Google\mcdc\logs`:

```text
SSH host key verification failed for HOST:PORT (in "C:\Windows\System32\config\systemprofile\.ssh\known_hosts"; remove the stale entry with ssh-keygen -R if the host key legitimately changed): knownhosts: key mismatch
```

This error occurs when a target VM is rebuilt, reimaged, or reassigned to a different machine, or when an unauthorized machine intercepts the SSH connection. Before removing a stored key, confirm with your infrastructure administrator that the target VM's SSH host key legitimately changed.

Because the Windows GoogleMCDC service runs as the LocalSystem account, its `known_hosts` file is stored under `C:\Windows\System32\config\systemprofile\.ssh\known_hosts` rather than the signed-in user's `%USERPROFILE%\.ssh\known_hosts`.

To remove the stale entry after a legitimate VM rebuild, open PowerShell or Command Prompt on the machine hosting the discovery client using **Run as administrator**, then run:

```text
ssh-keygen -R HOST -f "C:\Windows\System32\config\systemprofile\.ssh\known_hosts"
```

Replace `HOST` with the IP address or hostname of the target machine. For a non-default SSH port, pass `"[HOST]:PORT"` instead of `HOST`. If the error log shows a different `known_hosts` path, pass that path to `-f` instead. Then, in the discovery client application, click **Test connection** for the server, rerun the scan, or wait for the next scheduled collection, which records the new host key automatically.

## Notes

- Adapted from the official docs: the source turns enforcement of "Disable service account key creation" off without saying at which level, and gives no step to turn it back on. Service account keys are credentials; the text scopes the change to the project, and adds `gcloud resource-manager org-policies disable-enforce` / `enable-enforce` (gcloud 593.0.0 help, `gcp-foundation`). `gcp-foundation` also describes exempting resources with the `disableServiceAccountKeyCreation` tag instead of turning enforcement off (https://docs.cloud.google.com/iam/docs/troubleshoot-org-policies).
- Deprecated: "Migration Center discovery client v5 reached end of sale on July 30, 2024, and was shut down on June 30, 2025." (https://docs.cloud.google.com/migration-center/docs/deprecations.md.txt, retrieved 2026-11-30). This page covers the current discovery client.
- IAM in general and organization policies are covered by `gcp-foundation`.
- Source: https://docs.cloud.google.com/migration-center/docs/troubleshooting/troubleshoot-discovery-client (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [target-assets-requirements.md](./target-assets-requirements.md)
- [file-import-errors.md](./file-import-errors.md)
