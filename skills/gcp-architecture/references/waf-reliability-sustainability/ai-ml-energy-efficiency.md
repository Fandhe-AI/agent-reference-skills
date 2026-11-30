---
source: https://docs.cloud.google.com/architecture/framework/sustainability/ai-ml-energy-efficiency
---

# Optimize AI and ML workloads for energy efficiency

This principle in the sustainability pillar provides recommendations for optimizing AI and ML workloads to reduce their energy usage and carbon footprint.

## Signature / Usage

### Principle overview

- Adopt a holistic approach to designing, deploying, and operating the workloads: select appropriate models and specialized hardware like Tensor Processing Units (TPUs), run workloads in low-carbon regions, optimize to reduce resource usage, and apply operational best practices.
- Architectural and operational practices that optimize cost and performance of AI and ML workloads inherently reduce energy consumption and carbon footprint.

### Architect for energy efficiency by using TPUs

- TPUs are custom-designed accelerators purpose-built for AI and ML workloads, highly effective for large-scale matrix multiplication (the foundation of deep learning), and can perform complex tasks at scale with greater efficiency than general-purpose processors like CPUs or GPUs.
- **Lower energy consumption**: higher computations per watt; significantly reduced power demands of large-scale training and inference.
- **Faster training and inference**: complex AI models can be trained in hours rather than days, reducing total compute time.
- **Reduced cooling needs**: TPUs incorporate advanced liquid cooling, which significantly reduces the energy used for cooling the data center.
- **Optimization of the AI lifecycle**: integrated hardware and software provide an optimized solution from data processing to model serving.

### Follow the 4Ms best practices for resource selection

- **Model**: for specialized use cases, choose purpose-built models that use fewer computational resources than general-purpose large models.
- **Machine**: choose processors and systems optimized for ML training; they improve performance and energy efficiency by 2-5 times compared with general-purpose processors.
- **Mechanization**: deploy compute-intensive workloads in the cloud; they use less energy and cause lower emissions by 1.4 to 2 times compared with on-premises deployments. Cloud data centers are newer, custom-designed, and built for energy efficiency with a high power usage effectiveness (PUE) ratio; on-premises data centers are often older and smaller, so investments in energy-efficient cooling and power distribution systems might not be economical.
- **Map**: select Google Cloud locations that use the cleanest energy; this helps reduce the gross carbon footprint of workloads by 5-10 times.

### Optimize AI models and algorithms for training and inference

- **Select efficient AI models**: choose smaller, more efficient models that meet performance requirements; don't select the largest available model as a default. Example: a distilled version like DistilBERT can deliver similar performance with significantly less computational overhead and faster inference than a larger model like BERT.
- **Use domain-specific, hyper-efficient solutions**: specialized ML solutions (often pre-trained and hyper-optimized) provide better performance with significantly less compute than a large foundation model. Examples: Earth AI (synthesizes large amounts of global geospatial data into timely, accurate, actionable insights) and WeatherNext (faster, more efficient, highly accurate global weather forecasts compared with conventional physics-based methods).
- **Apply appropriate model compression techniques**:
  - Pruning: remove unnecessary parameters from a neural network, that is, parameters that don't contribute significantly to a model's performance; this reduces the size of the model and the computational resources required for inference.
  - Quantization: reduce the precision of model parameters (for example 32-bit floating-point to 8-bit integers), which can significantly decrease memory footprint and power consumption without a noticeable reduction in accuracy.
  - Knowledge distillation: train a smaller *student* model to mimic the behavior of a larger, more complex *teacher* model; the student can achieve a high level of performance with fewer parameters and less energy.
- **Use specialized hardware**: processors and systems optimized for ML training improve performance and energy efficiency by 2-5 times compared with general-purpose processors.
- **Use parameter-efficient fine-tuning**: instead of full fine-tuning, use PEFT methods like low-rank adaptation (LoRA): freeze the original weights and train only a small number of new, lightweight layers, reducing cost and energy consumption.

### Follow best practices for AI and ML operations

- **Optimize model training processes**: early stopping (stop when no further improvement against the validation set); efficient data loading (keep GPUs and TPUs utilized, not waiting for data); optimized hyperparameter tuning (Bayesian optimization or reinforcement learning; avoid exhaustive grid searches).
- **Improve inference efficiency**: batching (group multiple inference requests and use parallel processing on GPUs and TPUs, reducing energy per prediction); advanced caching (multi-layered, including key-value (KV) caching for autoregressive generation and semantic-prompt caching for application responses).
- **Measure and monitor**: track token usage, energy consumption, and carbon footprint ("Usage and cost"); continuously monitor model performance in production and identify issues like data drift, which can indicate the model needs fine-tuning again. When re-training, the original fine-tuned model can be a starting point, saving time, money, and energy. Use Cloud Monitoring for performance metrics and event annotations to correlate model changes with metric improvements.
- **Implement carbon-aware scheduling**: run ML pipeline jobs in regions with the cleanest energy mix, using the Carbon Footprint report to identify the least carbon-intensive regions; schedule resource-intensive tasks as batch jobs when the local grid has a higher percentage of carbon-free energy (CFE).
- **Optimize data pipelines**: ML operations and fine-tuning require a clean, high-quality dataset; before ML jobs, prepare data efficiently with managed data processing services, for example Dataflow (streaming and batch) and Managed Service for Apache Spark (managed Spark and Hadoop pipelines), so fine-tuning doesn't wait for data, maximizing resource utilization and helping reduce wasted energy.
- **Embrace MLOps**: implement ML Operations (MLOps) practices to automate and manage the ML lifecycle, ensuring models are continuously monitored, validated, and redeployed efficiently and preventing unnecessary training or resource allocation.
- **Use managed services**: instead of managing infrastructure, use managed cloud services like Gemini Enterprise Agent Platform, with built-in tools for hyperparameter tuning, model monitoring, and resource management.

## Options / Props

| 4Ms practice | Claimed effect in the source |
|--------------|------------------------------|
| Model | Purpose-built models use fewer computational resources than general-purpose large models |
| Machine | 2-5 times better performance and energy efficiency vs general-purpose processors |
| Mechanization | 1.4 to 2 times lower energy use and emissions in the cloud vs on-premises |
| Map | 5-10 times lower gross carbon footprint by choosing the cleanest-energy locations |

| Compression technique | Description |
|-----------------------|-------------|
| Pruning | Remove unnecessary parameters |
| Quantization | Reduce parameter precision (for example 32-bit floating-point to 8-bit integers) |
| Knowledge distillation | Train a smaller student model to mimic a larger teacher model |

## Notes

- Source inconsistency: the source says cloud data centers "have a high power usage effectiveness (PUE)". The Google data center efficiency page (https://www.google.com/about/datacenters/efficiency/, retrieved 2026-11-30) states that "PUE (power usage effectiveness) is a standard industry ratio that compares the amount of non-computing overhead energy (used for things like cooling and power distribution)" to the energy used by IT equipment, and that "A PUE closer to 1.0 means nearly all the energy is used for computing." A lower PUE is more efficient, so read the source as "a low PUE" (Google reports a 2025 fleet-wide average of 1.09).
- The source refers to the AI and ML perspective of the Well-Architected Framework (https://docs.cloud.google.com/architecture/framework/perspectives/ai-ml) and the Architecture Center's AI/ML reference architectures (https://docs.cloud.google.com/architecture/ai-ml).
- Gemini Enterprise Agent Platform setup belongs to `gcp-agent-platform`; MLOps to `gcp-agent-platform-ml`; Dataflow and Managed Service for Apache Spark to `gcp-data-pipelines`.
- Research papers named by the source for the 4Ms and efficiency metrics: "The carbon footprint of machine learning training will plateau, then shrink" (https://www.techrxiv.org/doi/full/10.36227/techrxiv.19139645.v1) and "The data center as a computer: An introduction to the design of warehouse-scale machines, second edition" (https://research.google/pubs/the-datacenter-as-a-computer-an-introduction-to-the-design-of-warehouse-scale-machines-second-edition/).
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Source: https://docs.cloud.google.com/architecture/framework/sustainability/ai-ml-energy-efficiency (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [sustainability.md](./sustainability.md)
- [low-carbon-regions.md](./low-carbon-regions.md)
- [optimize-resource-usage.md](./optimize-resource-usage.md)
- [continuously-measure-improve.md](./continuously-measure-improve.md)
