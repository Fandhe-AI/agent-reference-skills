---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-deploy-cluster.html
---

# Deploying a cluster

## Signature / Usage

Creating a new DAX cluster requires configurations beyond those needed for DynamoDB. These configurations are particularly for networking because DAX is based on [Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/what-is-amazon-vpc.html). This gives you complete control over your virtual networking environment, including resource placement, connectivity, and security. This section presents the best practices for the settings needed during cluster creation.

For information about choosing cluster nodes, see [Sizing your DAX cluster](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-cluster-sizing.html).

### Configure networks

DAX uses a [subnet group](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.concepts.cluster.html#DAX.concepts.cluster.security) to determine which Availability Zones it can run nodes in and which IP addresses to use from the subnets. To minimize latency between your application and DAX, the subnets and Availability Zones for your application servers and the DAX cluster should be the same.

We recommend that you spread the DAX nodes across multiple Availability Zones. The default option of Automatic allocation does this for you.

For best practices about setting up your VPC, see [Get started with Amazon VPC](https://docs.aws.amazon.com/vpc/latest/userguide/vpc-getting-started.html) in the *Amazon VPC User Guide*.

### Configure security

This section discusses the security measures that you should implement for your applications that use DAX. This section also briefly discusses the support that DAX includes for data encryption.

**IAM**  
DAX and DynamoDB have separate [access control](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.access-control.html) mechanisms. DAX requires an IAM role to access your DynamoDB tables. This role should follow the principle of least privilege and grant access only to specific tables and DynamoDB operations, such as [GetItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_GetItem.html) and [PutItem](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_PutItem.html). For more information about the access control mechanisms provided by DAX, see [DAX access control](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.access-control.html).

**Encryption**  
You configure encryption at rest and encryption in transit while creating a DAX cluster. These are enabled by default. We recommend that you keep the default encryption settings unless business requirements prevent it. For more information, see [DAX encryption at rest](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAXEncryptionAtRest.html) and [DAX encryption in transit](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAXEncryptionInTransit.html).

### Parameter group

DAX applies a set of configurations on every node in a cluster called a [parameter group](https://docs.aws.amazon.com/amazondynamodb/latest/APIReference/API_dax_ParameterGroup.html). You can change this configuration after creating the cluster.

The DAX parameter group holds TTL settings for item cache and query cache. By default, the TTL duration is 5 minutes. You can override the TTL duration to any integer value greater than or equal to 1 millisecond.

You can modify a parameter group attached to a running DAX cluster. Parameter changes apply only to items written after the modification. Existing cached items retain the TTL and settings from when they were originally written.

### Maintenance window

To allow for occasional software upgrades and patches to your nodes, a weekly [maintenance window](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.concepts.cluster.html#DAX.concepts.maintenance-window) is configured for the DAX cluster. During this window, DAX performs rolling updates to the nodes. Clusters with more than one node don't lose availability of the cluster during these updates, but have reduced cluster capacity until the node returns. If your organization has a predictable time of low usage, consider setting the maintenance window manually to this time.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.create-cluster.cli.html

```
aws dax create-subnet-group \
    --subnet-group-name my-subnet-group \
    --subnet-ids {{subnet-11111111}} {{subnet-22222222}} {{subnet-33333333}} {{subnet-44444444}}
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-deploy-cluster.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/dax-deploy-cluster.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Corrected from the official docs: the source says "You can't modify parameter groups when a running DAX instance is using them. You can change the parameter group values during the downtime of a DAX cluster."; https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.cluster-management.html (retrieved 2026-12-02) shows "You can modify a parameter group attached to a running DAX cluster. Parameter changes apply only to items written after the modification. Existing cached items retain the TTL and settings from when they were originally written."
- Omitted: the "Topics" link list (the category README lists the pages) of the source page.
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.create-cluster.cli.html (retrieved 2026-12-02): the page covers the network configuration of a DAX cluster, and the donor snippet creates the subnet group that the cluster uses.

## Related

- [dax-cluster-sizing](./dax-cluster-sizing.md)
- [dax-cluster-operations](./dax-cluster-operations.md)
- [pres-guide-monitor-dax](./pres-guide-monitor-dax.md)
- [best-practices](./README.md)
