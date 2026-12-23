---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster
---

# Create a training cluster (API)

Define the complete cluster (network, login and GPU / CPU node pools, Slurm orchestrator) in a JSON file and deploy it with REST calls to the `modelDevelopmentClusters` resource (`v1`). Creation is an asynchronous long-running operation. Access to training clusters is by invitation (contact your sales representative). The parameters are described in [training-clusters-create-cluster-parameters.md](./training-clusters-create-cluster-parameters.md).

## Signature / Usage

### Define the cluster: GPU with Filestore only

Standard configuration: a Filestore instance serves as the `/home` directory. Change values such as `machineType` or `nodeCount` as needed.

```text
 {
  "display_name": "DISPLAY_NAME",
  "network": {
    "network": "projects/PROJECT_ID/global/networks/NETWORK",
    "subnetwork": "projects/PROJECT_ID/regions/REGION/subnetworks/SUBNETWORK"
  },
  "node_pools": [
    {
      "id": "login",
      "machine_spec": {
        "machine_type": "n2-standard-8"
      },
      "scaling_spec": {
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
      },
      "enable_public_ips": false,
      "zone": "ZONE",
      "boot_disk": {
        "boot_disk_type": "pd-standard",
        "boot_disk_size_gb": 200
      },
      "labels": { "example-key": "example-value" }
    },
    {
      "id": "a4",
      "machine_spec": {
        "machine_type": "a4-highgpu-8g",
        "accelerator_type": "NVIDIA_B200",
        "accelerator_count": 8,
        "reservation_affinity": {
          "reservationAffinityType": "RESERVATION_AFFINITY_TYPE",
          "key": "compute.googleapis.com/reservation-name",
          "values": [
            "projects/PROJECT_ID/zones/ZONE/reservations/RESERVATION_NAME"
          ]
        }
      },
      "provisioning_model": "RESERVATION",
      "scaling_spec": {
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
      },
      "enable_public_ips": false,
      "zone": "ZONE",
      "boot_disk": {
        "boot_disk_type": "hyperdisk-balanced",
        "boot_disk_size_gb": 200
      },
      "labels": { "example-key": "example-value" }
    }
  ],
  "orchestrator_spec": {
    "slurm_spec": {
      "home_directory_storage": "projects/PROJECT_ID/locations/ZONE/instances/FILESTORE",
      "partitions": [
        {
          "id": "a4",
          "node_pool_ids": [
            "a4"
          ]
        }
      ],
      "login_node_pool_id": "login"
    }
  }
}
```

### Advanced Slurm configuration

Sets `slurm.conf` parameters by name at cluster, partition (`partitions[].config`) and node pool (`node_sets`) scope, and runs prolog and epilog scripts.

```text
{
  "display_name": "DISPLAY_NAME",
  "network": {
    "network": "projects/PROJECT_ID/global/networks/NETWORK",
    "subnetwork": "projects/PROJECT_ID/regions/REGION/subnetworks/SUBNETWORK"
  },
  "node_pools": [
    {
      "id": "cpu",
      "machine_spec": {
        "machine_type": "n2-standard-8"
      },
      "scaling_spec": {
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
      },
      "zone": "ZONE",
      "enable_public_ips": false,
      "boot_disk": {
        "boot_disk_type": "pd-standard",
        "boot_disk_size_gb": 120
      }
    },
    {
      "id": "login",
      "machine_spec": {
        "machine_type": "n2-standard-8"
      },
      "scaling_spec": {
        "min_node_count": MIN_NODE_COUNT,
        "max_node_count": MAX_NODE_COUNT
      },
      "zone": "ZONE",
      "enable_public_ips": false,
      "boot_disk": {
        "boot_disk_type": "pd-standard",
        "boot_disk_size_gb": 120
      }
    }
  ],
  "orchestrator_spec": {
    "slurm_spec": {
      "home_directory_storage": "projects/PROJECT_ID/locations/ZONE/instances/FILESTORE",
      "config": {
        "PriorityType": "priority/multifactor",
        "PriorityWeightAge": "1000",
        "PriorityWeightFairshare": "10000",
        "PreemptType": "preempt/partition_prio",
        "PreemptMode": "SUSPEND,GANG",
        "SchedulerParameters": "bf_continue,bf_window=1440,bf_resolution=600",
        "AccountingStorageEnforce": "limits,qos"
      },
      "prolog_bash_scripts": [
        "#!/bin/bash\necho 'Prolog script running'"
      ],
      "epilog_bash_scripts": [
        "#!/bin/bash\necho 'Epilog script running'"
      ],
      "partitions": [
        {
          "id": "cpu",
          "node_pool_ids": [
            "cpu"
          ],
          "config": {
            "MaxTime": "4-00:00:00",
            "DefMemPerCPU": "4096",
            "PriorityTier": "20"
          }
        }
      ],
      "node_sets": [
        {
          "node_pool_id": "cpu",
          "config": {
            "Weight": "10",
            "Features": "cpu,spot"
          }
        }
      ],
      "login_node_pool_id": "login"
    }
  }
}
```

### Use your own QoS in a partition

A partition's `AllowQos`, `DenyQos` and `QOS` must name QoS that already exist in the Slurm accounting database (a new cluster has only `normal`); otherwise the Slurm controller doesn't start and `sinfo` fails. Create the cluster without them (or only `normal`), connect to a login node, create the QoS, then add them with a cluster update (for example `"AllowQos": "high,normal"` and `"QOS": "gpulimits"`).

```bash
sudo sacctmgr add qos high Priority=100
sudo sacctmgr add qos gpulimits MaxJobsPerUser=4 MaxTRESPerUser=gres/gpu=8
```

### Authenticate, deploy and validate

```bash
alias gcurl='curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"'
```

```bash
gcurl -X POST -d @cpu-cluster.json https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters?model_development_cluster_id=CLUSTER_ID
```

The response contains an operation ID; track it with:

```bash
gcurl https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/operations/OPERATION_ID
```

## Notes

- The templates use unquoted number placeholders (`MIN_NODE_COUNT`, `MAX_NODE_COUNT`), so they are shown as `text`; they are valid JSON once you replace the placeholders with integers. `MIN_NODE_COUNT` must be the same as `MAX_NODE_COUNT`. Keep `enable_public_ips` set to `false` (the default) for both login and compute node pools so that cluster nodes aren't exposed directly to the public internet; connect to login nodes with Identity-Aware Proxy (IAP) SSH tunneling (`--tunnel-through-iap`) and configure Cloud NAT for outbound internet access.
- The source also shows templates for GPU with Filestore and Managed Lustre (for I/O-intensive jobs), GPU with startup script (a `startup_script` that runs on all nodes of the pool at startup; its `provisioning_model` is the placeholder `PROVISIONING_MODEL`) and a CPU-only cluster, a sample create response (operation metadata type `CreateModelDevelopmentClusterOperationMetadata`, `progressMessage` "Create Model Development Cluster request received, provisioning..."), and Console steps; these are omitted here.
- Advanced Slurm example: the cluster-scoped map sets multifactor priority, partition-priority preemption and `SchedulerParameters` (a bare term such as `bf_continue` turns a flag on; terms are comma-separated); the partition map bounds job runtime and default memory for the `cpu` partition only; the `node_sets` entry labels that pool's nodes so jobs can select them with `--constraint`. All three maps can be changed on a running cluster without restarting nodes or disrupting queued jobs; see https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/manage-cluster#update-slurm-config-maps.
- Warning: the service validates each `slurm.conf` parameter on its own, not whether the resulting `slurm.conf` is valid as a whole. Settings such as `"PreemptType": "preempt/none"` with `"PreemptMode": "SUSPEND,GANG"`, or a partition `AllowQos` naming a QoS the cluster doesn't define, can stop the Slurm controller while the create or update operation still reports success; `sinfo` and `scontrol` then fail. If Slurm commands fail after a create or update, reach out to your training clusters contact.
- The source uses `v1` for the create request and the operation lookup. The public aiplatform `v1` and `v1beta1` Discovery documents (revision 20261218, retrieved 2026-12-24) have no `modelDevelopmentClusters` resource, so the request path and the `model_development_cluster_id` query parameter are copied as written. The source writes the JSON file name as `@cpu-cluster.json` in its text and `cpu-cluster.json` in the command.
- Permissive: leaving `runtime_spec.service_account` unset attaches the Compute Engine default service account, which might grant overly broad project-wide permissions such as `roles/editor` to any user or job on the nodes; the source says to create a dedicated user-managed service account with only the minimum required roles (see [training-clusters-get-started.md](./training-clusters-get-started.md)).
- Costly: training clusters are persistent and incur costs while active; delete a cluster to stop incurring costs. GPU counts and reservations are a commitment, so try the flow in a disposable project first.
- Next steps named in the source: run a `CustomJob` on the cluster (distributed training), orchestrate with Agent Platform Pipelines, view, manage and delete clusters.
- Reservations, machine types and GPUs in general are covered by the `gcp-compute` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [training-clusters-create-cluster-parameters.md](./training-clusters-create-cluster-parameters.md)
- [training-clusters-overview.md](./training-clusters-overview.md)
- [training-clusters-get-started.md](./training-clusters-get-started.md)
