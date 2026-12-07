---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.Burstable.html
---

# DAX T3/T2 burstable instances

## Signature / Usage

DAX allows you to choose between fixed performance instances (such as R4, R5, and R7) and burstable performance instances (such as T2 and T3). Burstable performance instances provide a baseline level of CPU performance with the ability to burst above the baseline when needed.

Baseline performance and the ability to burst above it are governed by CPU credits. Burstable performance instances accumulate CPU credits continuously, at a rate determined by the instance size, when the workload is below the baseline threshold. These credits might then be consumed when the workload increases. A CPU credit provides the performance of a full CPU core for one minute.

Many workloads don’t need consistently high levels of CPU, but benefit significantly from having full access to very fast CPUs when they need them. Burstable performance instances are engineered specifically for these use cases. If you need consistently high CPU performance for your database, we recommend you use fixed performance instances.

### DAX T2 instance family

DAX T2 instances are burstable general-purpose performance instances that provide a baseline level of CPU performance with the ability to burst above the baseline. T2 instances are a good choice for test and development workloads which need price predictability. DAX T2 instances are configured for standard mode, which means that if the instance is running low on accrued credits, CPU utilization is gradually lowered to the baseline level. For more information on standard mode, refer to [Standard mode for burstable performance instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances-standard-mode.html) in the Amazon EC2 User Guide.

### DAX T3 instance family

DAX T3 instances are the next generation burstable general-purpose instance type, providing a baseline level of CPU performance with the ability to burst CPU usage at any time for as long as required. T3 instances offer a balance of compute, memory, and network resources and are ideal for workloads with moderate CPU usage that experience temporary spikes in use. DAX T3 instances are configured for unlimited mode, which means they can burst beyond the baseline over a 24-hour window for an additional charge. For more information on unlimited mode, refer to [Unlimited mode for burstable performance instances](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances-unlimited-mode.html) in the Amazon EC2 User Guide.

DAX T3 instances can sustain high CPU performance for as long as a workload requires it. For most general-purpose workloads, T3 instances will provide ample performance without any additional charges. The hourly T3 instance price automatically covers all interim spikes in usage when the average CPU utilization of a T3 instance is at or less than the baseline over a 24-hour window.

Adapted (not in the official docs): the `dax.t3.small` figures below are corrected to 2 vCPUs (see Notes).

For example, a `dax.t3.small` instance (2 vCPUs) receives credits continuously at a rate of 24 CPU credits per hour. This capability provides baseline performance equivalent to 20% of each vCPU (2 vCPU × 20% × 60 minutes = 24 minutes). If the instance does not use the credits it receives, they are stored in its CPU credit balance up to a maximum of 576 CPU credits. When the `t3.small` instance needs to burst to more than 20% of a core, it draws from its CPU credit balance to handle this surge automatically.

While DAX T2 instances are restricted to baseline performance after the CPU credit balance is drawn down to zero, DAX T3 instances can burst above the baseline even when their CPU credit balance is zero. For the vast majority of workloads, where the average CPU utilization is at or below the baseline performance, the basic hourly price for `t3.small` covers all CPU bursts. If the instance happens to run at an average 25% CPU utilization (5% above baseline) over a period of 24 hours after its CPU credit balance is drawn to zero, it will be charged an additional 23.04 cents (9.6 cents/vCPU-hour × 2 vCPU × 5% × 24 hours). See [Amazon DynamoDB Pricing](https://aws.amazon.com/dynamodb/pricing/on-demand/) for pricing details.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.create-cluster.cli.html

```
aws dax create-cluster \
    --cluster-name mydaxcluster \
    --node-type dax.r4.large \
    --replication-factor 3 \
    --iam-role-arn {{roleARN}} \
    --subnet-group my-subnet-group \
    --sse-specification Enabled=true \
    --region us-west-2
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.Burstable.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.Burstable.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted from the official docs: the body above corrects the source figures (12 minutes, 11.52 cents). The source text treats the node as 1 vCPU; its `dax.t3.small` figures treat the node as 1 vCPU. A `t3.small` has 2 vCPUs (https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/burstable-performance-instances-unlimited-mode.html), and the 24 CPU credits per hour is the node total, i.e. a 20% baseline on each of the 2 vCPUs (2 vCPU × 20% × 60 minutes = 24 credits). The surcharge example therefore is 9.6 cents/vCPU-hour × 2 vCPU × 5% × 24 hours = 23.04 cents, not 11.52 cents. "20% of a CPU core" means 20% of each vCPU.
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.create-cluster.cli.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; relevant because the `--node-type` argument of the borrowed `create-cluster` command is where the fixed performance or burstable node type that this page compares is chosen.

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-concepts-cluster](./dax-concepts-cluster.md)
- [dax-create-cluster-cli](./dax-create-cluster-cli.md)
- [dax-sizing-guide](./dax-sizing-guide.md)
