---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAXEncryptionAtRest.html
---

# DAX encryption at rest

## Signature / Usage

Amazon DynamoDB Accelerator (DAX) encryption at rest provides an additional layer of data protection by helping secure your data from unauthorized access to the underlying storage. Organizational policies, industry or government regulations, and compliance requirements might require the use of encryption at rest to protect your data. You can use encryption to increase the data security of your applications that are deployed in the cloud.

With encryption at rest, the data persisted by DAX on disk is encrypted using 256-bit Advanced Encryption Standard, also known as AES-256 encryption. DAX writes data to disk as part of propagating changes from the primary node to read replicas.

DAX encryption at rest automatically integrates with AWS Key Management Service (AWS KMS) for managing the single service default key that is used to encrypt your clusters. If a service default key doesn't exist when you create your encrypted DAX cluster, AWS KMS automatically creates a new AWS managed key for you. This key is used with encrypted clusters that are created in the future. AWS KMS combines secure, highly available hardware and software to provide a key management system scaled for the cloud.

After your data is encrypted, DAX handles the decryption of your data transparently with minimal impact on performance. You don't need to modify your applications to use encryption.

> [!NOTE]
> DAX does not call AWS KMS for every single DAX operation. DAX only uses the key at the cluster launch. Even if access is revoked, DAX can still access the data until the cluster is shut down. Customer-specified AWS KMS keys are not supported.

DAX encryption at rest is available for the following cluster node types.

| Family | Node type |
| --- | --- |
| Memory-optimized (R4, R5, and R7) | dax.r4.large<br />dax.r4.xlarge<br />dax.r4.2xlarge<br />dax.r4.4xlarge<br />dax.r4.8xlarge<br />dax.r4.16xlarge<br />dax.r5.large<br />dax.r5.xlarge<br />dax.r5.2xlarge<br />dax.r5.4xlarge<br />dax.r5.8xlarge<br />dax.r5.12xlarge<br />dax.r5.16xlarge<br />dax.r5.24xlarge<br />dax.r7i.large<br />dax.r7i.xlarge<br />dax.r7i.2xlarge<br />dax.r7i.4xlarge<br />dax.r7i.8xlarge<br />dax.r7i.12xlarge<br />dax.r7i.16xlarge<br />dax.r7i.24xlarge |
| General purpose (T2) | dax.t2.small<br />dax.t2.medium |
| General purpose (T3) | dax.t3.small<br />dax.t3.medium |

> [!IMPORTANT]
> DAX encryption at rest is not supported for `dax.r3.*` node types.

You cannot enable or disable encryption at rest after a cluster has been created. You must re-create the cluster to enable encryption at rest if it was not enabled at creation.

DAX encryption at rest is offered at no additional cost (AWS KMS encryption key usage charges apply). For information about pricing, see [Amazon DynamoDB pricing](https://aws.amazon.com/dynamodb/pricing).

### Enabling encryption at rest using the AWS Management Console

Follow these steps to enable DAX encryption at rest on a table using the console.

**To enable DAX encryption at rest**

1. Sign in to the AWS Management Console and open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/).

1. In the navigation pane on the left side of the console, under **DAX**, choose **Clusters**.

1. Choose **Create cluster**.

1. For **Cluster name**, enter a short name for your cluster. Choose the **node type** for all of the nodes in the cluster, and for the cluster size, use **3** nodes.

1. In **Encryption**, make sure that **Enable encryption** is selected.  

1. After choosing the IAM role, subnet group, security groups, and cluster settings, choose **Launch cluster**.

To confirm that the cluster is encrypted, check the cluster details under the **Clusters** pane. Encryption should be **ENABLED**.

### DAX encryption in transit

Amazon DynamoDB Accelerator (DAX) supports encryption in transit of data between your application and your DAX cluster, enabling you to use DAX in applications with stringent encryption requirements.

Regardless of whether or not you choose encryption in transit, traffic between your application and your DAX cluster remains in your Amazon VPC. This traffic is routed to Elastic Network Interfaces with private IPs in your VPC that are attached to the nodes of your cluster. With your VPC as the trust boundary, you have significant control over the security of your data through the use of standard tools like security groups, subnet segmentation with Network ACLs, and VPC flow tracing. DAX encryption in transit adds to this baseline level of confidentiality, ensuring that all requests and responses between the application and the cluster are encrypted by transport level security (TLS), and connections to the cluster can be authenticated by verification of a cluster x509 certificate. Data written to disk by DAX can also be encrypted if you choose [encryption at rest](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAXEncryptionAtRest.html) when creating your DAX cluster.

Using encryption in transit with DAX is easy. Simply select this option when creating a new cluster, and use a recent version of any of the [DAX clients](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.client.html) in your application. Clusters that use encryption in transit do not support unencrypted traffic, so there is no chance to misconfigure your application and bypass encryption. The DAX client will use the cluster's x509 certificate to authenticate the identity of the cluster when it establishes connections, ensuring that your DAX requests go where intended. All methods of creating DAX clusters support encryption in transit: the AWS Management Console, AWS CLI, all SDKs, and CloudFormation.

Encryption in transit cannot be enabled on an existing DAX cluster. To use encryption in transit in an existing DAX application, create a new cluster with encryption in transit enabled, shift your application's traffic to it, then delete the old cluster.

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

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAXEncryptionAtRest.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAXEncryptionAtRest.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAXEncryptionInTransit.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAXEncryptionInTransit.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "DAX encryption in transit" (decision 2026-12-02).
- Omitted: the images of the source page (diagrams and screenshots; the alt text is not reproduced).
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DAX.create-cluster.cli.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; relevant because `--sse-specification Enabled=true` of the borrowed `create-cluster` command turns on encryption at rest for the new cluster.

## Related

- [in-memory-acceleration-with-dax](./README.md)
- [dax-create-cluster-cli](./dax-create-cluster-cli.md)
- [dax-create-cluster-console](./dax-create-cluster-console.md)
- [dax-concepts-cluster](./dax-concepts-cluster.md)
