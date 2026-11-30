---
source: https://docs.cloud.google.com/vmware-engine/docs/vmware-platform/howto-identity-sources
---

# Configure authentication using Active Directory (identity sources)

Configure vCenter and NSX in VMware Engine to use your on-premises Active Directory as an LDAP or LDAPS identity source for user authentication. After setup you can give users access to vCenter and NSX Manager and assign roles for managing the private cloud.

## Signature / Usage

### Create an identity source with gcloud

```bash
gcloud vmware private-clouds identity-sources create my-is \
    --private-cloud my-pc --project my-project \
    --location us-west1-a --domain example.com \
    --base-users-dn dc=example,dc=com \
    --base-groups-dn dc=example,dc=com \
    --domain-user user@example.com \
    --domain-password secretPassword123 --protocol LDAP \
    --primary-server ldap://example.com
```

### Add an identity source on vCenter

1. Sign in to the vCenter for your private cloud using a solution user account.
2. Select **Home \> Administration**, then **Single Sign On \> Configuration**.
3. Open the **Identity Sources** tab and click **+Add**; select **Active Directory as an LDAP Server**.
4. Specify the parameters. For an `ldaps://` URL, click **Choose certificate** and upload the Base64-encoded X.509 certificate that contains your root CA and any intermediate CA certificates.
5. Review the settings and click **Finish**.

### Add an identity source on NSX

In NSX Manager go to **System \> Settings \> Users and Roles \> LDAP** and click **Add identity source**; set **Name**, **Domain Name** and **Base DN**, select **Active Directory over LDAP**, and set the LDAP server (for LDAPS provide the Base64-encoded certificate with root and intermediate CAs and click **Check status**). Click **Add**, **Apply**, then **Save**. NSX configuration can be automated with the NSX-T API.

## Options / Props

### Information to gather

| Information | Description |
|---|---|
| Base DN for users | The base distinguished name for users |
| Domain name | The FQDN of the domain, for example `example.com`; don't provide an IP address |
| Domain alias | The domain NetBIOS name; with SSPI authentication, add the NetBIOS name as an alias |
| Base DN for groups | The base distinguished name for groups |
| Primary server URL | `ldap://hostname:port` or `ldaps://hostname:port`; typically 389 (LDAP) / 636 (LDAPS); for multi-domain controller deployments typically 3268 (LDAP) / 3269 (LDAPS). With `ldaps://` provide a Base64-encoded X.509 certificate (PEM or CER) that establishes trust for the full path, including the root CA and any intermediate CAs |
| Secondary server URL | Secondary domain controller LDAP server for failover |
| Choose certificate | Appears after typing `ldaps://`; upload a PEM- or CER-encoded certificate file with the root CA and intermediates. Uploading only the domain controller leaf certificate causes TLS validation to fail with `Can't contact LDAP server`, even when TCP on port 636 or 3269 succeeds |
| Username | A domain user with at least read-only access to the base DN for users and groups |
| Password | Password of that user |

### Required ports

| Port | Source | Destination | Purpose |
|---|---|---|---|
| 53 (UDP) | Private cloud DNS servers | On-premises DNS servers | Forward DNS lookup of on-premises Active Directory domain names from vCenter |
| 389 (TCP/UDP) | Private cloud management network | On-premises Active Directory domain controllers | LDAP for user authentication |
| 636 (TCP) | Private cloud management network | On-premises Active Directory domain controllers | LDAPS for user authentication |
| 3268 (TCP) | Private cloud management network | On-premises Active Directory global catalog servers | LDAP in multi-domain controller deployments |
| 3269 (TCP) | Private cloud management network | On-premises Active Directory global catalog servers | LDAPS in multi-domain controller deployments |
| 8000 (TCP) | Private cloud management network | On-premises network | vMotion of VMs from the private cloud network to the on-premises network |

### DNS name resolution of on-premises Active Directory

| VMware Engine network type | How |
|---|---|
| Legacy VMware Engine Networks | Create DNS forwarding rules in your private cloud |
| Standard VMware Engine Networks | Configure DNS bindings to your VMware Engine network |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-platform/howto-identity-sources (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/identity-sources/create (gcloud 593.0.0 help). `--protocol` accepts `LDAP` or `LDAPS`; `--ssl-certificate-from-file` takes the root CA certificate files in CER format. The help says the command "is an internal implementation detail and may change or disappear without notice". `secretPassword123` is the help's placeholder: pass the real password from a secret store, not in shell history.
- Joining your private cloud vCenter to an Active Directory domain is unsupported and unnecessary. vCenter supports only the **Active Directory over LDAP** identity source type; avoid **Active Directory (Windows Integrated Authentication)**.
- Permissive: the identity source gives your Active Directory users access to vCenter and NSX; do not add AD users or groups to the vCenter Administrator group (forbidden, see `elevate-privilege.md`).
- Prerequisite: establish connectivity from your on-premises network to the private cloud first.
- Distance: Cloud DNS and Cloud VPN / Interconnect are in `gcp-networking`.

## Related

- [elevate-privilege.md](./elevate-privilege.md)
- [access-management.md](./access-management.md)
