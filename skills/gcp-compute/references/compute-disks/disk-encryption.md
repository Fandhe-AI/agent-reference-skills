---
source: https://docs.cloud.google.com/compute/docs/disks/disk-encryption
---

# About disk encryption

Compute Engine encrypts customer content at rest by default with Google-owned and Google-managed keys. You can add key encryption keys (KEKs) that encrypt those keys: customer-managed encryption keys (CMEK, recommended) or customer-supplied encryption keys (CSEK, deprecated). Hyperdisk Balanced also supports Confidential mode.

## Signature / Usage

Add a CMEK to an existing disk or snapshot that is protected by a Google-owned and managed key, or change its CMEK, without downtime:

```bash
gcloud compute disks update-kms-key DISK_NAME \
--kms-key=projects/KEY_PROJECT_ID/locations/global/keyRings/KEY_RING/cryptoKeys/NEW_KEY_NAME \
--zone=ZONE
```

```bash
gcloud compute snapshots update-kms-key SNAPSHOT_NAME \
--kms-key=projects/KEY_PROJECT_ID/locations/global/keyRings/KEY_RING/cryptoKeys/NEW_KEY_NAME
```

For a regional disk, use `--region=REGION` instead of `--zone=ZONE`.

## Options / Props

### Encryption support by resource

| Resource | Google-owned and managed | CMEK | CSEK |
|----------|--------------------------|------|------|
| Persistent Disk | Yes | Yes | Yes |
| Hyperdisk | Yes | Yes | No |
| Local SSD | Yes | No | No |
| Disk clones, machine images | Yes | Yes | Yes |
| Standard and instant snapshots | Yes | Yes | Yes |

### Add a CMEK to an existing resource

| Item | Detail |
|------|--------|
| Supported resources | Persistent Disk, Hyperdisk, standard snapshots, archive snapshots |
| Not supported | Instant snapshots, images, machine images, Confidential Hyperdisk volumes |
| Hyperdisk that is offline, or attached to a first- or second-generation machine type | Supported |
| Hyperdisk attached (online) to a third- or fourth-generation machine type | Only A3, A4, A4X, A4X Max, C3D, C4N, H3, H4D, M3, M4, M4N, Z3, Z4D, all TPU versions, and all bare metal machine types |
| Cloned disks | Not while clones of the source disk exist; for a clone, delete the source disk and all its other clones first. Don't add a CMEK and clone the same disk concurrently |
| Tools | gcloud CLI, REST (`disks.updateKmsKey`, `snapshots.updateKmsKey`) or Terraform; not the Google Cloud console |
| What changes | The data encryption key (DEK) is re-encrypted with the CMEK; the data itself isn't re-encrypted |
| Undo | Not possible: you can't remove the key or go back to a Google-owned and managed key |

### Confidential mode for Hyperdisk Balanced

- Property set when creating a new Hyperdisk Balanced volume; adds hardware-based encryption without refactoring the application.
- Usable only with Confidential VMs on the N2D machine type, in these regions: `europe-west4`, `us-central1`, `us-east4`, `us-east5`, `us-south1`, `us-west4`.
- Not supported for Hyperdisk Extreme, Throughput, ML or Balanced High Availability.
- Cannot suspend or resume a VM that uses such volumes; cannot use Hyperdisk Storage Pools; cannot create a machine image or custom image from the volume.

## Notes

- CSEK for Compute Engine is deprecated (https://docs.cloud.google.com/compute/docs/deprecations; alternatives at https://docs.cloud.google.com/compute/docs/deprecations/csek-deprecation-in-compute-engine). This page states no dates. The CSEK deprecation notice page says "As of **July 20, 2026**, you can no longer use a CSEK to encrypt" Persistent Disks, images, machine images, standard and archive snapshots, and instant snapshots, and "CSEK will be completely removed from Compute Engine on **July 20, 2027**"; the deprecations table lists June 15, 2026 (deprecated) and June 16, 2027 (shutdown) instead. So the CSEK "Yes" cells in the table above describe resources that were already CSEK-encrypted; as of the retrieval date 2026-11-17 new CSEK encryption is blocked. Do not present CSEK as a current option.
- CMEK: keys in Cloud KMS give control of protection level, location, rotation, usage and access; usually the key need not be specified when working with a CMEK-encrypted disk. Cloud KMS Autokey (Preview) creates key rings and keys on demand and service agents with required IAM roles. Cloud KMS itself is covered by `gcp-security`.
- Rotation: Google-owned keys rotate yearly; Google recommends enabling automatic rotation for CMEKs.
- Autokey and snapshots: Autokey does not create new keys for snapshots; encrypt a snapshot with the same key as its source disk. The console applies the disk's key automatically; with gcloud, Terraform or the API, look up the disk's key resource identifier and use it.
- BitLocker on Windows VMs adds a second, independent OS-level layer; Google cannot access or recover BitLocker keys. Warning from the source: if keys are lost the data is unrecoverable; store recovery keys in a regionally redundant location and never start encryption unless recovery keys are stored in Active Directory.
- Confidential Computing here means Confidential VM on Google Cloud, not Apple Private Cloud Compute (`apple-intelligence`).
- Snippets taken from https://docs.cloud.google.com/compute/docs/disks/customer-managed-encryption (retrieved 2026-12-24).
- Adding a CMEK to an existing disk, standard snapshot, or archive snapshot is generally available as of December 17, 2026 (https://docs.cloud.google.com/compute/docs/release-notes).
- Source (CSEK deprecation notice): https://docs.cloud.google.com/compute/docs/deprecations/csek-deprecation-in-compute-engine (retrieved 2026-11-17)
- Source: https://docs.cloud.google.com/compute/docs/disks/disk-encryption (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [hyperdisks.md](./hyperdisks.md)
- [persistent-disks.md](./persistent-disks.md)
- [local-ssd.md](./local-ssd.md)
