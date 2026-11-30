---
source: https://docs.cloud.google.com/vmware-engine/docs/concepts-third-party-solutions
---

# Oracle workloads on VMware Engine (third-party solution support)

Google Cloud VMware Engine runs VMware vSphere, vCenter, vSAN and NSX on Google-provided hardware. Oracle supports Oracle products on VMware virtualized environments, and Google Cloud support extends that to VMware Engine customers. You remain fully responsible for Oracle licensing and technical support compliance.

## Signature / Usage

The source has no commands. The block below shows the private cloud that hosts such workloads.

```bash
gcloud vmware private-clouds describe my-private-cloud \
    --location=us-west2-a --project=my-project
```

## Options / Props

| Topic | What the source says |
|---|---|
| Oracle support | My Oracle Support note 249212.1: Oracle customers with an active support contract and supported versions of Oracle products receive Oracle assistance when running them on VMware virtualized environments. |
| Compatibility matrix | The Oracle support portal compatibility matrix lists Oracle products certified by operating system support; Oracle also certifies its own operating systems for the VMware ESXi hypervisor used in VMware Engine. |
| Guest OS | vSphere is fully compatible with Oracle Linux, SUSE Linux, Red Hat Linux, Windows Server and other operating systems certified for Oracle products (VMware Compatibility Guide for Guest OS). |
| VMware | VMware supports Oracle database technical issues on vSphere (VMware Oracle Support Policy). |
| Google | Google is committed to working with VMware and Oracle to support Oracle workloads running in VMware Engine. |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/concepts-third-party-solutions (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/vmware/private-clouds/describe (gcloud 593.0.0 help).
- Licensing and Oracle technical support compliance are the customer's responsibility.
- Distance: Oracle Database@Google Cloud and Bare Metal Solution are in `gcp-compute`.
- The source links to "get VMware Engine support": https://docs.cloud.google.com/vmware-engine/docs/getting-support

## Related

- [best-practices-security.md](./best-practices-security.md)
