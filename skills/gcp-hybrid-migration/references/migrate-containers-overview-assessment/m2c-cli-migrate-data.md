---
source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/migrate-data
---

# Migrate data

An optional step that copies files from the local machine to a persistent volume claim (PVC) in the target cluster. When an analysis indicates that data migration is needed, the Migrate to Containers CLI might create a data configuration file, `dataConfig.yaml`, in the analysis output directory; you can also create it manually with your target volume or claim information.

## Signature / Usage

### Data configuration file

```yaml
volumes:
- deploymentPvcName: my-pvc1
  existingPvc:
    name: my-pvc1
  folders:
  - /bin
  - /opt
- deploymentPvcName: my-pvc2
  newPvc:
   spec:
    accessModes:
    - ReadWriteOnce
    resources:
      requests:
        storage: 10G
  folders:
  - /bin
  - /opt
```

### Use an existing PVC

The source's example writes the key `subpath`, while its text writes `subPath`; which spelling `m2c migrate-data` reads is not confirmed (see Notes).

```yaml
volumes:
- deploymentPvcName: my-pvc
  existingPvc:
    name: my-pvc
    subpath: /subpath
  folders:
  - /bin
  - /opt
```

### Create new data volumes on your migrated VMs

Leave out `existingPvc` and specify the storage in `newPvc`, as the example shows (the source also says you "can pass an empty `existingPvc` field", but that you must define only one of the two; see Notes):

```yaml
volumes:
- deploymentPvcName: my-pvc
  newPvc:
    spec:
      accessModes:
      - ReadWriteOnce
      resources:
        requests:
          storage: 10G
  folders:
  - /bin
  - /opt
```

### Execute the data migration

`ANALYSIS_OUTPUT_PATH` is the path of the analysis output that contains `dataConfig.yaml`; `NAMESPACE` is the target Kubernetes cluster namespace of the deployed network.

```bash
./m2c migrate-data  -i ANALYSIS_OUTPUT_PATH -n NAMESPACE
```

## Options / Props

### dataConfig.yaml fields

| Field | Description |
|---|---|
| `deploymentPvcName` | The PVC name used by Migrate to Containers in your deployed workload to access this volume |
| `existingPvc.name` | Name of an existing PVC; define it to migrate data volumes to an existing PVC |
| `existingPvc.subpath` | Optional; migrates data to a subpath of the PVC (the example writes `subpath`, the prose writes `subPath`) |
| `newPvc` | Define it to migrate to a new PVC, using the standard Kubernetes PVC spec syntax |
| `folders` | Folders to migrate from the VM to the PVC; they are copied to the PVC in the same path |

## Notes

- Define only one of `existingPvc` or `newPvc` per volume.
- If you already executed the migration and change `deploymentPvcName` in the data configuration file, make the same change in the other migration artifacts or execute the migration again to update the generated artifacts.
- The existing PVC has to be in the same namespace as the target namespace on the deployment cluster.
- The source says that if you don't want to worry about the specifics of the backing storage, "use an empty string for the storage class, as shown in the preceding yaml"; the shown YAML contains no storage class field (left as written).
- The source also shows a multi-PVC example with multiple folder paths, identical in structure to the first block above.
- Source inconsistency: the existing-PVC example writes `subpath: /subpath`, while the text says "`subPath` to migrate data to the subpath of the PVC, as shown"; the example is left verbatim. YAML keys are case-sensitive, and which spelling `m2c` reads is not confirmed.
- Source inconsistency: the source says "you must only define one of the two parameters, `existingPvc` or `newPvc`, per volume" and also "you can pass an empty `existingPvc` field and specify the storage you would like to be created in the `newPvc` field"; its new-PVC example has no `existingPvc` key, and the text follows the example (https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/migrate-data).
- Source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/migrate-data (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [m2c-cli-generate-artifacts-and-cleanup.md](./m2c-cli-generate-artifacts-and-cleanup.md)
- [deploy-linux-application-container.md](./deploy-linux-application-container.md)
