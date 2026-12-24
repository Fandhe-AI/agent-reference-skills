---
source: https://docs.cloud.google.com/migration-center/docs/add-servers
---

# Discovery client: credentials and servers

In the Migration Center discovery client application, you first define credentials that the client uses to access your assets, then add servers (automatically with an IP range scan, or manually) and vCenter sources to the inventory that it scans. Credentials are saved locally and encrypted, and are never sent to Migration Center, even in connected mode.

## Signature / Usage

### Import IP ranges from CSV

In the **Discovery** tab, on the **IP addresses/ranges** page, click **Add IP addresses > Add ranges via CSV**, agree to the terms and conditions for the scan, download the template and fill in the ranges. The template has the following format:

```text
"StartIpAddress","EndIpAddress"
10.10.10.1,10.10.10.255
10.10.11.1,10.10.11.255
```

### Import IP addresses from CSV

Click **Add IP addresses > Add address list via CSV**, download the template and fill in the addresses. The template has the following format:

```text
ipAddress
10.10.10.10
10.10.10.11
```

## Options / Props

### Limits

| Item | Limit |
|------|-------|
| Servers supported by the discovery client application | Up to 10,000 |
| IP ranges | Up to 100; each range can contain at most 65,536 IPs |
| Credentials | Up to 1000 |
| IP protocol | IPv4 |

### Credential types for servers

| Type | Applies to | Details |
|------|------------|---------|
| Username & Password | Windows and Linux | Enter domain accounts as `DOMAIN\USERNAME`; local accounts as `.\USERNAME`. |
| SSH Key / Certificate | Linux only | Certificate-based SSH authentication: enter the username and password for the certificate and upload a new private key in the PEM format. |
| vCenter credentials | vCenter sources | A name, username and password. |

### Scan statuses

| Status | Meaning |
|--------|---------|
| Success | The discovery client pinged and authenticated to the server correctly. |
| Already listed | The server was already added to your inventory during a previous scan. |
| Authentication failed | The discovery client was able to ping the server, but couldn't authenticate using the credentials provided. For Linux servers, this status can also appear if a previously scanned server's SSH host key changed, such as after a VM rebuild or IP address reuse (see [troubleshoot-discovery-client.md](../migration-center-planning-estimates/troubleshoot-discovery-client.md)). |
| Pending validation | For an IP addresses list, the server status before the discovery client completed the attempts to find a credentials match. |

### Default schedule

| Item | Default |
|------|---------|
| Full collection | Every 24 hours |
| Performance data collection | Every 10 minutes |

## Notes

- Credentials: to add credentials for Windows servers you need an account with administrator rights; for Linux servers an account with user-level access (no sudo or root privileges required). Add them under **Credentials** > **Add credentials** > **Add OS credentials** or **Add vCenter credentials**. The discovery client uses a credential for all assets attached to it unless you specify different credentials for an individual asset.
- IP range scan sends Internet Control Message Protocol (ICMP) requests with the `ping` command; make sure your firewall rules allow ICMP requests from the discovery client. The scan then uses the credentials already added to access discovered servers. Include all IP ranges that share the same credentials in the same list. To verify discovered servers, open the range under the **Discovery** tab > **IP addresses** and review **Scan details**.
- Manual server entry (**Servers** tab > **Add information manually**): enter the credentials, server name, IP address and OS type, then **Test connection** and **Save**. Optional opt-out schedules (**Schedules for opting out of scanning**) pick days and two-hour time slots when collection shouldn't run; the same schedule can be reused, and **Configure schedule** applies one to existing servers. This helps avoid extra load at peak times or skewed performance data.
- Add vCenter (**Discovery** tab > **vCenter** > **Add vCenter**): credentials, vCenter URL (for example `https://172.0.0.1` or `http://172.0.0.1`; with an `http://` URL the vCenter credentials are sent without TLS, so use `https://`), optional inventory path (for example `MyDataCenter/vm`) to reduce scope, optional guest credentials for Linux and Windows machines, a choice to allow HTTPS access using self-signed, less secure certificates, and a choice to turn on performance data collection. Allowing self-signed certificates weakens certificate validation.
- The source also shows the full Console click-paths for each step.
- Source: https://docs.cloud.google.com/migration-center/docs/add-servers (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migration-center/docs/create-and-manage-credentials (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [discover-vmware-vms.md](./discover-vmware-vms.md)
- [export-collected-data.md](./export-collected-data.md)
- [view-assets.md](./view-assets.md)
