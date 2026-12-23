---
source: https://docs.cloud.google.com/sql/docs/sqlserver/cmad
---

# Customer-managed Active Directory (CMAD)

Cloud SQL for SQL Server can join an instance to your own Microsoft Active Directory domain for Windows Authentication with AD identities, including on-premises domains. The administrator credentials are stored in a Secret Manager secret.

## Signature / Usage

The principal that sends a CMAD request needs `secretmanager.secrets.get` on the secret that stores the administrator credentials. Grant the Secret Manager Viewer role on that secret (or a custom role that includes the permission):

```bash
gcloud secrets add-iam-policy-binding SECRET_NAME \
  --project=SECRET_PROJECT_ID \
  --member="PRINCIPAL" \
  --role="roles/secretmanager.viewer"
```

`PRINCIPAL` is `user:USER_EMAIL`, `serviceAccount:SERVICE_ACCOUNT_EMAIL` or `group:GROUP_EMAIL`. The permission grants read access to secret metadata only; it doesn't allow reading the administrator credentials.

## Options / Props

### Caller permission (`secretmanager.secrets.get`)

| Required for | Not required for |
|--------------|------------------|
| Creating an instance or read replica with CMAD; cloning (including PITR); restoring a backup to a new instance; enabling CMAD on an existing instance (restart); changing the AD mode, domain, organizational unit, DNS servers or credential secret (restart) | Updates that don't change AD settings; disabling AD (for example `gcloud sql instances patch INSTANCE_NAME --clear-active-directory`); instances that don't use CMAD |

This applies to the Cloud SQL Admin API, gcloud CLI, console and Terraform. Without the permission the request fails with `notAuthorized`; if VPC Service Controls blocks access to the secret, it fails with a VPC Service Controls error.

### Prerequisites

- Connectivity from the instance to all relevant domains: TCP and UDP ports `53`, `88`, `135`, `389`, `445`, `464`, `3268`, `3269` and `49152` through `65535` to all domain controllers.
- An organizational unit (OU) with delegated permissions for the administrator account: create and delete computer and user objects on the OU, and Write All Properties and Reset password on user objects in the OU.
- The administrator credentials in a Secret Manager secret (JSON format given by the source).
- A list of DNS server IP addresses (static addresses recommended).
- A per-product, per-project service account, granted `secretmanager.secrets.getIamPolicy` and `secretmanager.secrets.setIamPolicy` on the secret.

### Limitations and unsupported features

- Private Service Connect instances aren't supported; use private services access.
- Domain local groups, NTLM authentication, read pools (including autoscaling), instance names longer than 63 characters, and logins by IP address from trusted domains aren't supported.
- Trusted domains need a two-way trust; one-way and external trusts aren't supported.
- Use short domain names for logins (`ad\user`) and FQDNs to reach the instance; NetBIOS names aren't supported, nor are short names if DNS suffixes are omitted.
- Users created through SQL Server (including AD users) can't be granted `SQLAgentUserRole` or use SQL Server Agent.
- AD logins can't be managed from the console. The latest secret version is always used; it must be active.
- Customer-managed domains with fewer than eight characters are unsupported.

## Notes

- Deleting the secret after creation means later clones or read replicas aren't joined to the domain; deleting the original instance leaves orphaned objects in the AD.
- The metric `cloudsql.googleapis.com/database/active_directory/domain_reachable` reports whether the AD is reachable from the instance.
- For the Managed Microsoft AD integration, see `ad.md`.
- The other commands on the source page (service agent and custom role setup) are not copied here; see the source.
- Source: https://docs.cloud.google.com/sql/docs/sqlserver/cmad (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sql/docs/release-notes (retrieved 2026-12-24; CC BY 4.0; the December 16, 2026 breaking change entry)

## Related

- [ad.md](./ad.md)
- [configure-ad.md](./configure-ad.md)
- [features.md](./features.md)
