---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/overview
---

# Managed Training Clusters overview

Managed Training Clusters on Gemini Enterprise Agent Platform is a Google Cloud service for the largest and most complex AI/ML training workloads. It provides an open-source Slurm user experience, automated cluster setup, preconfigured training recipes (Llama and Gemma pre-training, SFT, RL), and hardware resiliency (failure detection, node restart / reimage / replacement, resume from checkpoints). Access is by invitation: contact your sales representative.

## Signature / Usage

Clusters are created, retrieved, listed, updated and deleted through the Gemini Enterprise Agent Platform training clusters API; the console view adds Cloud Monitoring dashboards. After creation, validate a cluster by logging in to nodes, running basic Slurm commands (`sinfo`, `sbatch`) and GPU workloads (`nvidia-smi`). Monitor prebuilt LLM jobs from the login node with output files and Slurm commands such as `squeue`.

### Create a cluster (REST)

The `gcurl` alias used by the create-cluster page:

```bash
alias gcurl='curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"'
```

```bash
gcurl -X POST -d @cpu-cluster.json https://REGION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/REGION/modelDevelopmentClusters?model_development_cluster_id=CLUSTER_ID
```

## Notes

- Key features: open-source Slurm UX and cluster transparency (optimized GPU scheduling, automated fault tolerance, simplified parallel job launch); automated cluster setup (Google Cloud console with reference architectures or step-by-step configuration, or API calls with JSON files); preconfigured recipes for Llama and Gemma (pre-training, SFT (Supervised Fine-Tuning), Reinforcement Learning (RL)); hardware resiliency (correctness checks, speed checks, ECC errors, NVIDIA DCGM checks, disk space capacity; restarting, reimaging or replacing faulty nodes and resuming from checkpoints); runs on Compute Engine infrastructure with GPUs and CPUs and a managed Slurm orchestrator for login and worker nodes; MLOps integration with Model Registry (registration, tracking, versioning), Agent Platform Inference (deployment with autoscaling) and Vertex AI TensorBoard.
- The Slurm Job API lets you manage Slurm jobs directly through the Agent Platform API. An API for prebuilt LLM jobs uses optimized recipes for models like Llama and Gemma, supporting pre-training and continuous pre-training from checkpoints.
- Terminology (core): a node is a single Compute Engine VM in a cluster with CPU, memory and accelerators (for example A3 or A4 GPUs); the login node is the main entry point to access the cluster, submit jobs and manage files; a partition is, in Slurm, a logical grouping of nodes, often used to separate different hardware configurations; a recipe is a reusable package with everything needed to run a specific large-scale training workload; a Slurm cluster is Compute Engine instances managed by Slurm (a login node and multiple worker nodes); a worker node executes tasks.
- Terminology (architecture and storage): a consumer VPC network privately accesses a service hosted in another (producer) VPC; MTU is the largest packet size a device can transmit (jumbo frames can improve performance for certain workloads); private services access is a private connection between your VPC and networks owned by Google or third parties, using internal IP addresses; VPC Network Peering is the required method to connect the cluster's VPC to the Filestore instance that provides the shared `/home` directory; for best performance create the cluster, Filestore and Managed Lustre instances in the same zone; Cloud Storage FUSE mounts Cloud Storage buckets as a file system; a Managed Lustre performance tier defines throughput (MBps per TiB) and affects minimum and maximum capacity.
- The source also defines checkpoint, SFT, Vertex AI Inference, Vertex AI Model Registry and Vertex AI TensorBoard; these definitions are omitted here.
- Previously named Vertex AI Training Clusters (former name per the Agent Platform name-changes table). The source also writes "Gemini platform training clusters API".
- The source page has no code block of its own; both snippets are taken from the create-cluster page.
- Compute Engine VMs, GPUs and reservations are covered by the `gcp-compute` skill; Filestore and Managed Lustre by `gcp-storage`; VPC Network Peering and Private Service Connect by `gcp-networking`.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/overview (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- The `gcurl` request above uses `v1`, as the create-cluster page does now.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/training-clusters/create-cluster (retrieved 2026-12-24)

## Related

- [training-clusters-get-started.md](./training-clusters-get-started.md)
- [training-clusters-create-cluster.md](./training-clusters-create-cluster.md)
