---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-reservations
---

# Use Compute Engine reservations with serverless training

Compute Engine reservations give a high level of assurance that serverless training jobs (Vertex AI Serverless Training, now Gemini Enterprise Agent Platform Serverless Training) get the VM resources they need. A reservation's sharing policy must allow Agent Platform to consume it, and the `CustomJob` selects it through `machineSpec.reservationAffinity`.

## Signature / Usage

### Allow consumption while creating a reservation

For a single-project or shared reservation of GPU VMs: in the Google Cloud console select **Share reservation** in the **Google Cloud services** section; with the Google Cloud CLI include `--reservation-sharing-policy` set to `ALLOW_ALL`; with the REST API set `serviceShareType` to `ALLOW_ALL` in the request body. To allow consumption of an existing reservation see "Modify a reservation of GPU VMs" (https://docs.cloud.google.com/compute/docs/instances/reservations-modify#modify-sharing-policy) or "Modify a reservation of TPUs" (https://docs.cloud.google.com/tpu/docs/share-reservation#share-with-vertex).

### Create a CustomJob that consumes a reservation (REST)

HTTP method and URL:

```text
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs
```

Request body as written in the source. It is not valid JSON (see Notes): before sending it, keep the `key` and `values` only for `SPECIFIC_RESERVATION`, keep only one branch of the union field `task` (`containerSpec` or `pythonPackageSpec`), remove the `//` comments and the comma after the `reservationAffinity` object, and quote the string placeholders and the label keys.

```text
{
  "displayName": "JOB_NAME",
  "jobSpec": {
    "workerPoolSpecs": [
      {
        "machineSpec": {
          "machineType": "MACHINE_TYPE",
          "acceleratorType": "ACCELERATOR_TYPE",
          "acceleratorCount": ACCELERATOR_COUNT,
          "reservationAffinity": {
            "reservationAffinityType": "RESERVATION_AFFINITY_TYPE",
            // Use the following key and values only if
            // the reservationAffinityType is SPECIFIC_RESERVATION.
            "key": "compute.googleapis.com/reservation-name",
            "values": [
              "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME"
            ]
          },
        },
        "replicaCount": REPLICA_COUNT,
        "diskSpec": {
          "bootDiskType": DISK_TYPE,
          "bootDiskSizeGb": DISK_SIZE
        },

        // Union field task can be only one of the following:
        "containerSpec": {
          "imageUri": CUSTOM_CONTAINER_IMAGE_URI,
          "command": [
            CUSTOM_CONTAINER_COMMAND
          ],
          "args": [
            CUSTOM_CONTAINER_ARGS
          ]
        },
        "pythonPackageSpec": {
          "executorImageUri": EXECUTOR_IMAGE_URI,
          "packageUris": [
            PYTHON_PACKAGE_URIS
          ],
          "pythonModule": PYTHON_MODULE,
          "args": [
            PYTHON_PACKAGE_ARGS
          ]
        }
        // End of list of possible types for union field task.
      }
      // Specify one workerPoolSpec for single replica training, or multiple workerPoolSpecs
      // for distributed training.
    ],
    "scheduling": {
      "timeout": TIMEOUT
    }
  },
  "labels": {
    LABEL_NAME_1": LABEL_VALUE_1,
    LABEL_NAME_2": LABEL_VALUE_2
  }
}
```

Save the request body in a file named `request.json` and run:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/customJobs"
```

## Options / Props

### Behavior by scenario

| Scenario | `ANY_RESERVATION` | `SPECIFIC_RESERVATION` |
|----------|-------------------|------------------------|
| Reservation exists, matches machine properties, has capacity | Accepted, routed to the reservation's zone, consumes the reservation | Accepted, consumes the specified reservation |
| Matches but is full | Accepted and routed to the zone of the matching reservation; Agent Platform attempts to provision on-demand capacity | Accepted; if capacity doesn't become available in the targeted reservation it does not fall back to on-demand capacity (the source sentence is incomplete) |
| Exists but isn't shared with Agent Platform or the consumer project | Fails at submission with `INVALID_ARGUMENT` (unless another accessible automatically consumed reservation exists in the region) | Fails at submission with `INVALID_ARGUMENT` |
| No accessible reservation in the job's region | Fails at submission with `INVALID_ARGUMENT`; no fallback to on-demand capacity | Fails at submission with `INVALID_ARGUMENT` |

## Notes

- Request placeholders:
  - `LOCATION`: Region where the container or Python package runs
  - `PROJECT_ID`: Project where the reservation was created; to consume a shared reservation from another project, share it with that project
  - `JOB_NAME`: Required. Display name of the `CustomJob`
  - `MACHINE_TYPE`: Machine type; "Its default setting is `n1-standard-2`" (as written in the source)
  - `ACCELERATOR_TYPE`, `ACCELERATOR_COUNT`: Accelerator type and number to attach
  - `RESERVATION_AFFINITY_TYPE`: `ANY_RESERVATION`, `SPECIFIC_RESERVATION` or `NO_RESERVATION`
  - `ZONE`, `RESERVATION_NAME`: Zone and name of the reservation
  - `DISK_TYPE`: Optional boot disk type, `pd-standard` (default, as written in the source) or `pd-ssd`
  - `DISK_SIZE`: Optional boot disk size in GB; default 100
  - `REPLICA_COUNT`: Number of worker replicas; in most cases `1` for the first worker pool
  - `CUSTOM_CONTAINER_IMAGE_URI`: Container image in Artifact Registry or Docker Hub run on each replica
  - `CUSTOM_CONTAINER_COMMAND`, `CUSTOM_CONTAINER_ARGS`: Optional entrypoint override and arguments
  - `EXECUTOR_IMAGE_URI`, `PYTHON_PACKAGE_URIS`, `PYTHON_MODULE`, `PYTHON_PACKAGE_ARGS`: For a Python package in a prebuilt container: executor image, comma-separated Cloud Storage URIs (maximum number of package URIs is 100), module name, optional arguments
  - `TIMEOUT`: Optional. Maximum running time of the job
  - `LABEL_NAME`, `LABEL_VALUE`: Labels for the custom job
- Reservation affinity types:
  - `ANY_RESERVATION`: VMs can automatically consume any reservation with matching properties; `key` and `values` must be omitted or empty
  - `SPECIFIC_RESERVATION`: VMs consume only the reservation targeted by name; `key` is `compute.googleapis.com/reservation-name` and `values` holds a single existing reservation in a zone of the job's region
  - `NO_RESERVATION`: VMs can't consume any reservation; same effect as omitting the specification
- Validation before queuing:
  - `ANY_RESERVATION`: At least one automatically consumed reservation exists in the job's region and is shared with Agent Platform (and with your project if it is in a different host project); `key` and `values` omitted or empty
  - `SPECIFIC_RESERVATION`: `key` is `compute.googleapis.com/reservation-name`; `values` names one existing reservation in a zone within the job's region; the reservation is configured for specific targeting (not automatic consumption) and shared with Agent Platform (and with your project if in a different host project)
- Limitations and requirements:
  - Resources: Reservations of CPUs, GPU VMs, or TPUs (Preview)
  - Local SSD: Reservations of VMs with manually attached Local SSD disks can't be consumed
  - Supported uses: Serverless training, inference, and Agent Platform Workbench (Preview)
  - Matching: The reservation's VM properties must match the workload exactly (for example `a2-ultragpu-8g` only with `a2-ultragpu-8g`)
  - Shared reservations: GPU VM or TPU shared reservations must be consumed from the owner project or a consumer project they are shared with
  - Deployments: Increase VM count by at least 1 extra VM per concurrent deployment
  - Flex Start / persistent resource: Flex Start for Dynamic Workload Scheduler and training on a persistent resource are supported except when using Compute Engine reservations with Agent Platform training
- Billing:
  - Compute Engine: Compute Engine pricing for the resources, including any committed use discounts
  - Agent Platform: Serverless training management fees in addition to infrastructure usage
- The REST request body is kept as the source writes it, in a `text` fence, because it is not valid JSON: it has `//` comments (`// Use the following key and values only if`, `// Union field task can be only one of the following:`), a comma after the `reservationAffinity` object (`},` before the end of `machineSpec`), unquoted string placeholders (`"bootDiskType": DISK_TYPE,`, `"imageUri": CUSTOM_CONTAINER_IMAGE_URI,`, `"timeout": TIMEOUT`), label keys with only a closing quote (`LABEL_NAME_1": LABEL_VALUE_1,`) and both branches of the union field `task`. In the `aiplatform` v1 Discovery document `acceleratorCount` and `bootDiskSizeGb` are integers and `replicaCount` is an int64 string.
- A failed validation check makes the API reject the request immediately with `INVALID_ARGUMENT`. Upfront validation does not verify machine type compatibility or available reservation capacity at submission.
- Source inconsistency: this page gives `pd-standard` as the default boot disk type; the compute configuration page says the default is `pd-ssd` (`hyperdisk-balanced` for some machine types), and the Discovery document agrees with `pd-ssd`.
- With `ANY_RESERVATION` the regional scheduler may select a zone outside your reservation and the job may fail with "Resources are insufficient". For deterministic use, recreate the Compute Engine reservation with `--require-specific-reservation` (and if applicable `--reservation-sharing-policy=ALLOW_ALL`) and set the pipeline's `reservationAffinityType` to `SPECIFIC_RESERVATION`. With `ANY_RESERVATION` an exhausted reservation makes Agent Platform provision on-demand resources only in the same zone; a stockout error is possible, so spread reservations across zones (for example three 10-GPU reservations instead of one 30-GPU reservation).
- You're charged for the reserved resources at the same on-demand rate as running VMs, including any applicable discounts, until the reservation is deleted; a VM consuming a reservation doesn't incur separate charges, and you're charged only for the resources outside of the reservation, such as disks or IP addresses.
- The source also shows a PowerShell request, a sample response (output, not valid JSON), and Console steps; they were omitted. Verification of consumption: https://docs.cloud.google.com/compute/docs/instances/reservations-consume#verify-consumption. Reservation creation and management belong to Compute Engine (`gcp-compute`); reservations for online and batch inference are in the pages https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations and https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/predictions/use-reservations-batch.
- The REST reference is at https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest; the `ReservationAffinity` fields `reservationAffinityType`, `key`, `values` match the `aiplatform.v1` Discovery document.
- A reservation is a commitment (see the billing line above): try it in a disposable project first.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/use-reservations (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [configure-compute.md](./configure-compute.md)
- [distributed-training.md](./distributed-training.md)
