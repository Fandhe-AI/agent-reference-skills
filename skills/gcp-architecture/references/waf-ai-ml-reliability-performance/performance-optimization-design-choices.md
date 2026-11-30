---
source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/performance-optimization
---

# AI and ML perspective: Performance optimization, matching design choices to requirements

Fourth core principle of the AI and ML perspective performance optimization document: assess whether design choices support business requirements or are wasteful. Identify performance bottlenecks and how they link to performance metrics; even on very powerful GPUs, training can bottleneck on data I/O in the storage layer or on model limitations.

## Signature / Usage

### Focus on holistic performance of the ML flow

- As model and cluster size grow, failure rate and infrastructure costs might increase, so "the cost of failure might increase quadratically". Conventional resource-efficiency metrics like model FLOPs utilization (MFU) alone are insufficient.
- A training job lifecycle cycles through: **Cluster creation** (worker nodes provisioned), **Initialization**, **Training execution** (forward or backward propagation), **Interruption** (model checkpointing or worker-node preemptions); after each interruption the flow repeats. Training execution is only a fraction of the lifecycle, so overall efficiency can be low if interruptions are frequent or resuming takes long, even at 100% efficiency during execution.

#### Adopt and track goodput metrics

Goodput focuses on the overall progress of a job rather than whether it appears busy, covering availability and utilization of clusters and compute resources.

- *Scheduling goodput*: the fraction of time when all resources required for training or serving are available.
- *Runtime goodput*: the proportion of useful training steps completed in a given period.
- *Program goodput*: the peak hardware performance or MFU a job can extract from the accelerator, depending on efficient use of compute during training.

#### Optimize scheduling goodput

Workloads differ: batch inference might accommodate some interruptions and delays; streaming inference requires stateless infrastructure; training requires longer term infrastructure commitments.

- *Obtainability modes*: **On-demand VMs** (request fails if sufficient quantity, such as GPUs, isn't available); **Spot VMs** (unused capacity at a discounted price, may be preempted at any time; recommended for stateless workloads that can fail gracefully on preemption); **Reservations** (reserve capacity as a pool of VMs; ideal for workloads needing capacity assurance, maximizing scheduling goodput); **Dynamic Workload Scheduler** (queues requests for GPU-powered VMs in a dedicated pool, avoiding on-demand stock-outs, Spot statelessness constraint and preemption risk, and reservation cost and availability implications).
- *Plan for maintenance events*: GKE maintenance windows and exclusions control when automatic cluster maintenance occurs; Compute Engine live migration keeps an instance running during host events, and a host maintenance policy controls instance response; for large training clusters in AI Hypercomputer see "Manage host events across compute instances".

#### Optimize runtime goodput

Training is interrupted by checkpointing and preemption; larger models make checkpoint interruptions longer, and restarts on every node take time because artifacts must be reloaded. Techniques in the table below.

#### Optimize program goodput

Needs an optimized distribution strategy, efficient compute-communication overlap, optimized memory access, and efficient pipelines. Strategies in the table below.

### Focus on workload-specific requirements

#### Identify workload-specific requirements

Assess the areas in the "Workload-specific requirements" table below: task and quality requirements, serving context, and team skills and economics.

#### Choose an appropriate model

- "If an API or an open model can deliver the required performance and quality, use that API or model."
- ML APIs for modality-specific tasks (OCR, labeling, content moderation): Cloud Natural Language API, Cloud Vision API, Speech-to-Text API, Text-to-Speech API, Cloud Translation API.
- Generative AI: Google models such as Gemini, Imagen, and Veo; explore Model Garden (curated foundation and task-specific Google models plus open models like Gemma and third-party models, runnable in Agent Platform or deployable on runtimes like GKE).
- If an ML API or a generative model can do the task, consider complexity: for complex tasks large models like Gemini might outperform smaller models.

#### Improve quality through better prompting

The Agent Platform prompt optimizer improves prompts at scale without manual rewriting: **Zero-shot optimization** (low-latency, improves a single prompt or system instruction in real time) and **Data-driven optimization** (improves prompts by evaluating responses to sample prompts against evaluation metrics).

#### Improve performance for ML and generative AI endpoints

- Cache results with Memorystore.
- Generative AI APIs: context caching (lower latency for requests with repeated content); Provisioned Throughput (reserve throughput capacity for Gemini endpoints).
- Self-hosted models: optimized vLLM containers in Model Garden; GPU-based inference on GKE (serve an LLM with Ray, serve Gemma open models with vLLM, serve scalable LLMs with TorchServe); Cloud TPU-based inference (Cloud TPU Trillium on GKE with vLLM, vLLM TPU).

#### Use low-code solutions and tuning

- AutoML: low-code way to improve inference results with minimal technical effort; creates models optimized on architecture, performance, and training stage (through checkpointing).
- Tuning: higher quality, more stable generation, and lower latency with shorter prompts and without a lot of data; "start tuning by using the default values for hyperparameters".

#### Optimize self-managed training

Retraining or fully managing fine-tuning requires advanced skills and additional time.

- Use deep learning images or containers (latest dependencies and Google Cloud-specific libraries); run training with Ray on Gemini Enterprise Agent Platform or self-manage Ray on GKE with KubeRay (Ray operator); provision a compute cluster with the open-source Cluster Toolkit using YAML blueprints, managed with schedulers like Slurm and GKE; train standard architectures with GPU-optimized recipes.
- Implement distributed training (model and data parallelism: larger training datasets and models, shorter training time); run checkpointing at appropriate intervals.

#### Optimize self-managed serving

- **Quantization**: reduce model size by representing parameters in lower precision, lowering memory use and latency; post-training quantization (PTQ) might change model quality (for example reduce accuracy). PTQ is repeatable, supported by PyTorch and TensorFlow, orchestratable in Agent Platform Pipelines; Qwix helps stabilize performance.
- **Tensor parallelism**: improve inference throughput by distributing computation across multiple GPUs.
- **Memory optimization**: increase throughput; optimize attention caching, batch sizes, and input sizes.
- Inference-optimized frameworks: MaxText, MaxDiffusion, or vLLM for generative models; prebuilt container images on Agent Platform (optimized TensorFlow runtime for more efficient, lower-cost inference than open-source TensorFlow prebuilt containers); NVIDIA Triton inference server for Agent Platform; LLM-optimized GKE configurations through GKE Inference Quickstart.

### Optimize resource consumption based on performance goals

Resource optimization helps to accelerate training, iterate efficiently, improve model quality, and increase serving capacity.

- **Processor types**: deep learning models perform well on GPUs and Cloud TPU (large memory and parallel matrix computation); compute-optimized VMs are ideal for HPC workloads.
- **GPUs**: see the recommendations table below.
- **Cloud TPU**: higher efficiency than GPUs for deep learning training and serving; compatible with TensorFlow, PyTorch, and JAX. Techniques from the Cloud TPU performance guide: maximize the batch size for each Cloud TPU memory unit; ensure Cloud TPU resources aren't idle (for example parallel data reads); optimize the XLA compiler (adjust tensor dimensions as required and avoid padding; XLA optimizes graph execution with fusion and broadcasting).
- **Train on Cloud TPU, serve on GPUs**: combines Cloud TPU's efficient training with GPU versatility and wider availability for inference; can reduce overall costs and accelerate development, particularly for large models. Check Cloud TPU and GPU location availability.
- **Storage layer**: activities are loading and processing data, checkpointing, reloading binaries after preemptions, and loading models for inference at scale; requirements depend on model size, training dataset volume, checkpointing frequency, and scaling patterns. For data in Cloud Storage reduce load latency with file caching in Cloud Storage FUSE (mount a bucket on compute nodes with Local SSD); the PyTorch connector to Cloud Storage gives high-performance reads and writes, beneficial for large datasets and checkpointing large models; Compute Engine Persistent Disk types and Hyperdisk ML (provision throughput and IOPS; to optimize disk performance start by resizing disks, then consider changing the machine type); load test storage with Flexible I/O tester (FIO).
- **Network layer**: see the network table below.

## Options / Props

### Workload-specific requirements

| Area | Description |
|---|---|
| Task and quality requirements | Define the core task of the workload and the performance baseline. Answer questions like the following: - Does the task involve regression, classification, or generation? - What is the minimum acceptable quality: for example, accuracy, precision, or recall? |
| Serving context | Analyze the operational environment where you plan to deploy the model. The serving context often has a significant impact on design decisions. Consider the following factors: - **Latency**: Does the system need real-time, synchronous predictions, or is an asynchronous, batch process acceptable? - **Connectivity**: Do you need to run the model offline or on an edge device? - **Volume**: What are the expected average and peak levels for prediction load? The load levels influence your decisions regarding scaling strategies and infrastructure. |
| Team skills and economics | Assess the business value of buying the solution against the cost and complexity of building and maintaining it. Determine whether your team has the specialized skills that are required for custom model development or whether a managed service might provide faster time to value. |

### Runtime goodput techniques

| Technique | Description |
|---|---|
| Implement automatic checkpointing. | Frequent checkpointing lets you track the progress of training at a granular level. However, the training process is interrupted for each checkpoint, which reduces runtime goodput. To minimize interruptions, you can set up automatic checkpointing, where the host's SIGTERM signal triggers the creation of a checkpoint. This approach limits checkpointing interruptions to when the host needs maintenance. Remember that some hardware failures might not trigger SIGTERM signals; therefore, you must find a suitable balance between automatic checkpointing and SIGTERM events. You can set up automatic checkpointing by using the following techniques: - Use the built-in automatic checkpointing in the MaxText framework. - Configure host maintenance notifications for GPUs and Cloud TPU. - Use Orbax for ML using JAX. - Implement multi-tier checkpointing in GKE. |
| Use appropriate container-loading strategies. | In a GKE cluster, before nodes can resume training jobs, it might take some time to complete loading the required artifacts like data or model checkpoints. To reduce the time that's required to reload data and resume training, use the following techniques: - Preload data or container images by using secondary boot disks. - Pull container images by using Image streaming. - Use larger persistent disks or provision ephemeral storage by using Local SSD. - Build and decompress images by using Zstandard. - Preload container images by using DaemonSets. |
| Use the compilation cache. | If training requires a compilation-based stack, check whether you can use a compilation cache. When you use a compilation cache, the computation graph isn't recompiled after each training interruption. The resulting reductions in time and cost are particularly beneficial when you use Cloud TPU. JAX lets you store the compilation cache in a Cloud Storage bucket and then use the cached data in the case of interruptions. |

### Program goodput strategies

| Strategy | Description |
|---|---|
| Use framework-level customization options. | Frameworks or compilers like Accelerated Linear Algebra (XLA) provide many key components of program goodput. To further optimize performance, you can customize fundamental components of the computation graph. For example, Pallas supports custom kernels for Cloud TPU and GPUs. |
| Offload memory to the host DRAM. | For large-scale training, which requires significantly high memory from accelerators, you can offload some memory usage to the host DRAM. For example, JAX and XLA let you offload model activations from the forward pass to the host memory instead of using the accelerator's memory. With this strategy, you can improve training performance by increasing the model capacity or the batch size. |
| Leverage quantization during training. | You can improve training efficiency and program goodput by leveraging model quantization during training. This strategy reduces the precision of the gradients or weights during certain steps of the training; therefore, program goodput improves. However, this strategy might require additional engineering effort during model development. For more information, see the following resources: - Quantization-aware training on TensorFlow - Quantization-aware training on PyTorch - Qwix: a quantization library for JAX |
| Implement parallelism. | To increase the utilization of the available compute resources, you can use parallelism strategies at the model level during training and when loading data. For information about model parallelism, see the following: - Pipeline parallelism on PyTorch - Pipeline parallelism on GPUs with JAX - Pipeline parallelism in DeepSpeed To achieve data parallelism, you can use tools like the following: - FSDP on PyTorch - Distributed training on TensorFlow or Keras - Distributed data loading with JAX |

### Obtainability modes by product

| Product | On-demand VMs | Spot VMs | Reservations | Dynamic Workload Scheduler |
|---|---|---|---|---|
| Compute Engine | Create and start a Compute Engine instance | About Spot VMs | About reservations | Create a MIG with GPU VMs |
| GKE | Add and manage node pools | About Spot VMs in GKE | Consuming reserved zonal resources | GPU, Cloud TPU, and H4D consumption with flex-start provisioning |
| Batch | Create and run a job | Batch job with Spot VMs | Ensure resource availability using VM reservations | Use GPUs and flex-start VMs |
| Agent Platform Managed Training | Create a serverless training job | Use Spot VMs for training jobs | Use reservations for training jobs | Schedule training jobs based on resource availability |
| Agent Platform | Get batch inferences and online inferences from custom-trained models. | Use Spot VMs for inference | Use reservations for online inference | Use flex-start VMs for inference |

### GPU recommendations

| Recommendation | Description |
|---|---|
| **Select appropriate memory specifications.** | When you choose GPU machine types, select memory specifications based on the following factors: - **Model capacity**: The total memory size (memory footprint) of the model's trainable parameters and gradients. - **Workload type**: Training requires more memory than serving. - **Training batch size**: For larger batches, more activations are stored and the memory requirement is higher. - **Data type**: Workloads that process high-quality images or that use high-precision arithmetics need machine types with larger memory specifications. |
| **Assess core and memory bandwidth requirements.** | In addition to memory size, consider other requirements like the number of Tensor cores and memory bandwidth. These factors influence the speed of data access and computations on the chip. |
| **Choose appropriate GPU machine types.** | Training and serving might need different GPU machine types. - Training jobs need one or more GPUs, or even multiple nodes, with significantly large memory and bandwidth. - Inference workloads require relatively less memory and fewer high-performance GPUs. We recommend that you use large machine types for training and smaller, cost-effective machine types for inference. To detect resource utilization issues, use monitoring tools like the NVIDIA DCGM agent and adjust resources appropriately. |
| **Leverage GPU sharing on GKE.** | Dedicating a full GPU to a single container might be an inefficient approach in some cases. To help you overcome this inefficiency, GKE supports the following GPU-sharing strategies: - Multi-instance GPU: Allocate a single GPU to multiple containers on a node. - GPU time-sharing: Allocate GPU time across multiple containers. Each container gets a time slice. - NVIDIA multi-process service (MPS): Run multi-process workloads concurrently on a single GPU by using a binary-compatible CUDA implementation. To maximize resource utilization, we recommend that you use an appropriate combination of these strategies. For example, when you virtualize a large H100 GPU by using the GPU time-sharing *and* multi-instance GPU strategies, the serving platform can scale up and down based on traffic. GPU resources are repurposed in real time based on the load on the model containers. |
| **Optimize routing and load balancing.** | When you deploy multiple models on a cluster, you can use GKE Inference Gateway for optimized routing and load balancing. Inference Gateway extends the routing mechanisms of the Kubernetes Gateway API by using the following capabilities: - Request body routing logic and endpoint selection. These features enable optimization strategies like using the same base model for multiple LoRA adapters. - Generative AI-specific security extensions like Model Armor. |
| **Share resources for Agent Platform endpoints.** | You can configure multiple Agent Platform endpoints to use a common pool of resources. For more information about this feature and its limitations, see Share resources across deployments. |

### Network recommendations

| Recommendation | Suggested techniques for implementation |
|---|---|
| Optimize VPC networks. | - Configure a large maximum transmission unit (MTU) size. - Use Premium Tier networking. - For improved connectivity on VMs with NVIDIA ConnectX machine types (A3 Ultra and later), configure the VPC network with the Remote Direct Memory Access (RDMA) network profile. |
| Place VMs closer to each other. | - Define compact placement policies in Compute Engine. - Use Topology Aware Scheduling in GKE. |
| Configure VMs to support higher network speeds. | - Use Google Virtual NICs (gVNICs). - Configure per VM Tier_1 networking. For information about testing Tier_1 networking performance, see Benchmark higher network bandwidth for VM instances. - For multi-GPU training, optimize GPU-to-GPU network performance by using NVIDIA-specific connectivity configurations. - Install NVIDIA GPUDirect and configure the NVIDIA collective communication library (NCCL). For more information, see Install the GPUDirect binary and configure NCCL. To test the performance of NCCL operations, you can use standard NCCL tests. |

## Notes

- Source inconsistency: the source says "With Google Cloud Hyperdisk ML, you can provision the required throughput and IOPS based on training needs"; the Compute Engine documentation (https://docs.cloud.google.com/compute/docs/disks/hyperdisk-performance, retrieved 2026-11-30) states that "you can provision throughput for Hyperdisk ML volumes, but not IOPS" and that "The IOPS-to-throughput rate for Hyperdisk ML is 16 IOPS per MiB/s of provisioned throughput". Provision only the throughput of a Hyperdisk ML volume; its IOPS follow from that throughput and cannot be set independently. The "Hyperdisk ML (provision throughput and IOPS ...)" wording in the storage-layer row above restates the source. Hyperdisk is covered by gcp-compute.
- Product how-to belongs to `gcp-compute`, `gcp-gke`, `gcp-networking`, `gcp-storage`, `gcp-agent-platform`, and `gcp-agent-platform-ml`.
- Source: https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml/performance-optimization (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [performance-optimization-objectives-evaluation.md](./performance-optimization-objectives-evaluation.md)
- [performance-optimization-experiments-infrastructure.md](./performance-optimization-experiments-infrastructure.md)
- [performance-optimization-lineage-explainability.md](./performance-optimization-lineage-explainability.md)
