---
source: https://docs.cloud.google.com/vmware-engine/docs/vmware-ecosystem/howto-vtpm
---

# Virtual Trusted Platform Module (vTPM)

A vTPM is a software-based representation of a physical TPM 2.0 chip that you add to a VM as the "Trusted Platform Module" virtual device. VMware Engine supports vTPMs. A key provider is required because vTPM needs VM encryption.

## Signature / Usage

The source has no commands for vTPM (it is added in vSphere). The block below is the CMEK key update of the key provider used for VM encryption.

```bash
gcloud vmware private-clouds update PC_NAME \
  --location=ZONE \
  --encryption-type=CMEK \
  --kms-key=projects/PROJECT_ID/locations/REGION/keyRings/RING/cryptoKeys/KEY
```

### Re-key an encrypted VM after a KMS key rotation

1. In the vSphere Client, right-click the VM.
2. Select **VM Policies > Re-encrypt**.
3. Confirm the re-encryption request in the dialog that appears.
4. Wait for the task to complete.
5. Verify the re-key by migrating the VM to a host that you rebooted or added to the cluster after the KMS key rotation.

## Options / Props

| Topic | What the source says |
|---|---|
| Key provider | You can use the Default Key Provider, Cloud Key Management Service, or an external KMS to create vTPMs. Google recommends configuring the key provider as the default key provider in vCenter before you create a vTPM. |
| What gets encrypted | Adding a vTPM encrypts the VM home files by default, not the VMDKs; encrypt VMDKs separately (optional, disabled by default). |
| Where data is stored | vTPM data is in the NVRAM file in the VM's home directory. |
| Seed | The vTPM generates an internal seed that guest applications can use; it can't be changed after instantiation. |
| Re-key effect | Re-encrypting a VM with a vTPM re-encrypts VM files (and VMDKs, if enabled) with a new key from the external key provider; it doesn't affect the seed or secrets in the vTPM. |
| Shallow re-key | Replaces only the KEK and doesn't change the VM's DEK; it re-wraps the existing DEK, so no disk data is rewritten. |

### Risks of not re-keying before deleting the old KMS key version

| Issue | Cause |
|---|---|
| Failed vMotions | ESXi hosts can't decrypt VM DEKs during vMotion if you reboot the destination hosts or add them to the cluster after the KMS key rotation but before the VM re-key. |
| Power-on failures | A host that reboots or clears its local key cache can't reacquire keys from the KMS; if the required keys were deleted, the host can't decrypt the DEK and encrypted VMs can't power on. |

## Notes

- Source: https://docs.cloud.google.com/vmware-engine/docs/vmware-ecosystem/howto-vtpm (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/vmware-engine/docs/vmware-ecosystem/howto-vsan-encryption (same category; `gcloud vmware private-clouds update` with `--encryption-type=CMEK`, verified against gcloud 593.0.0 help).
- Replace `PC_NAME`, `ZONE`, `PROJECT_ID`, `REGION`, `RING` and `KEY` with your values. Changing the key provider of a running private cloud: try it in a disposable project first.
- VMware documentation linked by the source: Generate New Encryption Keys; Virtual Machine Re-encryption.

## Related

- [vsan-encryption.md](./vsan-encryption.md)
- [best-practices-security.md](./best-practices-security.md)
