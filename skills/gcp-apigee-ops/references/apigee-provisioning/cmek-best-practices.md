---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/cmek-best-practices
---

# Best practices for Apigee CMEK

Practices for preventing accidental deletion of customer-managed encryption keys, rotating keys, responding to a key compromise, and backing up and recreating an Apigee organization with `apigeecli` and Terraform. Apigee currently supports a restricted set of customer-managed encryption key functionality.

## Signature / Usage

### Export an organization with apigeecli

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
# Sample command
mkdir apigee_backup
cd apigee_backup

# gcloud auth application-default login
export ORG_FROM=REPLACE
apigeecli organizations export -o "${ORG_FROM}" --default-token
```

### Import into the new organization

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
# Sample command
# gcloud auth application-default login
export ORG_TO=REPLACE
apigeecli organizations import -o "${ORG_TO}" -f . --default-token
```

### After import

1. Create a new instance and set up networks. Configure Northbound traffic (client to Apigee through a load balancer; set up Private Service Connect or the VPC and the environment group host names). Configure Southbound traffic (Apigee to target services; reserve and activate new NAT IP addresses and reconfigure firewalls / allowlisting on your target endpoints).
2. Back up and restore other configuration: use `gcloud projects get-iam-policy` and `gcloud projects set-iam-policy` for IAM rules, and the Apigee management API for other configuration.
3. Deploy proxies with `apigeecli`, the Apigee community script, or the Apigee management API.
4. Switch the traffic: prepare automated integration tests for the new instance, and configure a load balancer to shift traffic gradually while monitoring performance.

## Options / Props

### Impact of key disablement, revoke or destroy

| Action | Impact |
|---|---|
| The entire key | Customer-facing APIs stop functioning immediately. Internal systems fail within minutes, impacting proxy deployment, runtime traffic, analytics and API security. The instance becomes completely unstartable in a few weeks due to disk remount issues. |
| A key version (primary or previous) | Customer-facing APIs using that key version stop functioning immediately. Some internal systems and runtime traffic are impacted. The instance may become unstartable if the version was used for disk encryption. |

### Compromise response

| Scenario | Action |
|---|---|
| High risk (sensitive data, high chance of exploit) | Immediately disable the key and revoke access; disable first, then recreate the `apigee` instance and org. |
| Low risk (minimizing downtime matters more) | Recreate the `apigee` instance and org first, then disable/delete the CMEK. |
| Runtime CMEK compromise | Create new instances with a new CMEK, then delete the original instances and the old runtime CMEK after traffic is migrated. |
| All CMEK compromise | Create a new `apigee` organization with a new CMEK, replicate your configuration, shift traffic, then shut down the old organization and disable/delete your original CMEK. |

### Resources exported and imported by apigeecli

| Resource |
|---|
| API portal docs and categories |
| API proxies |
| API security configuration and security profiles |
| Shared flows |
| API products |
| Developers |
| Developer apps including credentials |
| AppGroups and Apps including credentials |
| Environment details, environment groups, data collectors configuration |
| Environment-level keystores and alias certificates, target servers, references |
| Key value maps (KVM) and entries at the org, environment and proxy level |
| Keystores and alias certificates except private keys |

### apigeecli limitations

| Limitation |
|---|
| Keystores require saving the private key at creation and including it in the local backup files. |
| OAuth tokens cannot be backed up and restored; newly created Apigee instances require re-login by your customers. |
| Access controls such as org policy and IAM rules are not migrated; use the Google Cloud API. |
| Analytics reports exports are not supported and analytics metrics are not copied over. |
| `import` does not create the instance, envGroup, EnvAttachments, endpoint attachment, or deploy proxies. |
| `import` does not create portal sites; create them manually through the UI. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Important: `apigeecli` is community-contributed and is **not officially supported** by Google Cloud Support. Direct issues to the GitHub community (https://github.com/apigee/apigeecli?tab=readme-ov-file#support).
- Risk prevention: limit the `roles/cloudkms.admin` role and key destroy/update permissions to trusted admins; regularly audit permissions; do not set up automations that delete or disable keys automatically.
- The default scheduled destruction period is 30 days; consider extending it at key creation or enforcing a longer duration through organization policies. Disable key versions before scheduling destruction. Rotate keys regularly.
- Key rotation: the original key version stays tied to a resource from creation. An instance always uses the primary CMEK key version active at its creation; a proxy bundle keeps its version, but data added after rotation uses the new primary version. Apigee does not support automatic re-encryption of existing data; most data (analytics, runtime disk data, older proxy revisions) stays on the old key version.
- Re-enabling a key restores customer-facing APIs; internal systems recover within minutes, but there might be data loss for API security and analytics. After a long disablement the system recovers to serve traffic but data may be inconsistent between regions; contact Google Cloud Customer Care.
- Before deleting a key review key usage tracking (informational, can be delayed, does not cover use outside CMEK); disable it first, then schedule destruction; an organization policy can enforce disable-first and a minimum destruction duration. Key destruction is irreversible; try deletion flows in a disposable project first.
- Sensitive: the export includes developer app credentials. The source says to store backups in a secure location, such as an encrypted repository, and to test restores periodically. Create the new org with the same type (pay-as-you-go or subscription) and network routing as the original.
- Prerequisites for `apigeecli`: install it from its installation guide; authenticate with `gcloud` and an access token from `gcloud auth print-access-token`; make sure your network allows access to Apigee APIs. The `apigeecli` flags (such as `--default-token`) are not gcloud flags and were not verified; the source links the `apigeecli organizations export` and `import` reference pages for the flags. The complete command list comes from `apigeecli tree`.
- Recreating an instance with zero downtime and Terraform are described on other pages (see [terraform-overview.md](./terraform-overview.md)). Terraform on Google Cloud is covered by `gcp-iac`; Cloud KMS by `gcp-security`.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/cmek-best-practices (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [cmek-concepts.md](./cmek-concepts.md)
- [terraform-overview.md](./terraform-overview.md)
