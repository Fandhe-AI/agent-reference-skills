---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudhsm-v2/service/2017-04-28/cloudhsm-v2-2017-04-28.json
---

# AWS CloudHSM V2 data types (cloudhsm-v2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cloudhsm-v2`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudhsm-v2/service/2017-04-28/cloudhsm-v2-2017-04-28.json#L137-L147 (shape `BackupPolicy`, lines 137-147 of the model file, verbatim):

```json
    "com.amazonaws.cloudhsmv2#BackupPolicy": {
      "type": "enum",
      "members": {
        "DEFAULT": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "DEFAULT"
          }
        }
      }
    },
```

## Options / Props

### Backup

- Kind: structure
- Contains information about a backup of an CloudHSM cluster. All backup objects contain the `BackupId`, `BackupState`, `ClusterId`, and `CreateTimestamp` parameters. Backups that were copied into a destination region additionally contain the `CopyTimestamp`, `SourceBackup`, `SourceCluster`, and `SourceRegion` parameters. A backup that is pending deletion will include the `DeleteTimestamp` parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupId` | string | yes | pattern `^backup-[2-7a-zA-Z]{11,16}$` | The identifier (ID) of the backup. |
| `BackupArn` | string | no | pattern `^(arn:aws(-(us-gov))?:cloudhsm:([a-z]{2}(-(gov\|isob\|iso))?-(east\|west\|north\|south\|central){1,2}-[0-9]{1}):[0-9]{12}:backup/)?backup-[2-7a-zA-Z]{11,16}$` | The Amazon Resource Name (ARN) of the backup. |
| `BackupState` | [BackupState](shapes-1.md#backupstate) | no |  | The state of the backup. |
| `ClusterId` | string | no | pattern `^cluster-[2-7a-zA-Z]{11,16}$` | The identifier (ID) of the cluster that was backed up. |
| `CreateTimestamp` | timestamp | no |  | The date and time when the backup was created. |
| `CopyTimestamp` | timestamp | no |  | The date and time when the backup was copied from a source backup. |
| `NeverExpires` | boolean | no |  | Specifies whether the service should exempt a backup from the retention policy for the cluster. `True` exempts a backup from the retention policy. `False` means the service applies the backup retention policy defined at the cluster. |
| `SourceRegion` | string | no | pattern `^[a-z]{2}(-(gov))?-(east\|west\|north\|south\|central){1,2}-\d$` | The AWS Region that contains the source backup from which the new backup was copied. |
| `SourceBackup` | string | no | pattern `^backup-[2-7a-zA-Z]{11,16}$` | The identifier (ID) of the source backup from which the new backup was copied. |
| `SourceCluster` | string | no | pattern `^cluster-[2-7a-zA-Z]{11,16}$` | The identifier (ID) of the cluster containing the source backup from which the new backup was copied. |
| `DeleteTimestamp` | timestamp | no |  | The date and time when the backup will be permanently deleted. |
| `TagList` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | The list of tags for the backup. |
| `HsmType` | string | no | length 0..32; pattern `^((p\|)hsm[0-9][a-z.]*\.[a-zA-Z]+)$` | The HSM type used to create the backup. |
| `Mode` | [ClusterMode](shapes-1.md#clustermode) | no |  | The mode of the cluster that was backed up. |

### BackupPolicy

- Kind: enum

| Value | Description |
|---|---|
| `DEFAULT` |  |

### BackupRetentionPolicy

- Kind: structure
- A policy that defines the number of days to retain backups.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [BackupRetentionType](shapes-1.md#backupretentiontype) | no |  | The type of backup retention policy. For the `DAYS` type, the value is the number of days to retain backups. |
| `Value` | string | no | length 1..3; pattern `^[0-9]+$` | Use a value between 7 - 379. |

### BackupRetentionType

- Kind: enum

| Value | Description |
|---|---|
| `DAYS` |  |

### BackupState

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_IN_PROGRESS` |  |
| `READY` |  |
| `DELETED` |  |
| `PENDING_DELETION` |  |

### Certificates

- Kind: structure
- Contains one or more certificates or a certificate signing request (CSR).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClusterCsr` | string | no | length 0..20000; pattern `^[a-zA-Z0-9+-/=\s]*$` | The cluster's certificate signing request (CSR). The CSR exists only when the cluster's state is `UNINITIALIZED`. |
| `HsmCertificate` | string | no | length 0..20000; pattern `^[a-zA-Z0-9+-/=\s]*$` | The HSM certificate issued (signed) by the HSM hardware. |
| `AwsHardwareCertificate` | string | no | length 0..20000; pattern `^[a-zA-Z0-9+-/=\s]*$` | The HSM hardware certificate issued (signed) by CloudHSM. |
| `ManufacturerHardwareCertificate` | string | no | length 0..20000; pattern `^[a-zA-Z0-9+-/=\s]*$` | The HSM hardware certificate issued (signed) by the hardware manufacturer. |
| `ClusterCertificate` | string | no | length 0..20000; pattern `^[a-zA-Z0-9+-/=\s]*$` | The cluster certificate issued (signed) by the issuing certificate authority (CA) of the cluster's owner. |

### CloudHsmAccessDeniedException

- Kind: structure (error, client)
- The request was rejected because the requester does not have permission to perform the requested operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CloudHsmInternalFailureException

- Kind: structure (error, server)
- The request was rejected because of an CloudHSM internal failure. The request can be retried.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CloudHsmInvalidRequestException

- Kind: structure (error, client)
- The request was rejected because it is not a valid request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CloudHsmResourceLimitExceededException

- Kind: structure (error, client)
- The request was rejected because it exceeds an CloudHSM limit.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CloudHsmResourceNotFoundException

- Kind: structure (error, client)
- The request was rejected because it refers to a resource that cannot be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CloudHsmServiceException

- Kind: structure (error, client)
- The request was rejected because an error occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### CloudHsmTagException

- Kind: structure (error, client)
- The request was rejected because of a tagging failure. Verify the tag conditions in all applicable policies, and then retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Cluster

- Kind: structure
- Contains information about an CloudHSM cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `BackupPolicy` | [BackupPolicy](shapes-1.md#backuppolicy) | no |  | The cluster's backup policy. |
| `BackupRetentionPolicy` | [BackupRetentionPolicy](shapes-1.md#backupretentionpolicy) | no |  | A policy that defines how the service retains backups. |
| `ClusterId` | string | no | pattern `^cluster-[2-7a-zA-Z]{11,16}$` | The cluster's identifier (ID). |
| `CreateTimestamp` | timestamp | no |  | The date and time when the cluster was created. |
| `Hsms` | list<[Hsm](shapes-1.md#hsm)> | no |  | Contains information about the HSMs in the cluster. |
| `HsmType` | string | no | length 0..32; pattern `^((p\|)hsm[0-9][a-z.]*\.[a-zA-Z]+)$` | The type of HSM that the cluster contains. |
| `HsmTypeRollbackExpiration` | timestamp | no |  | The timestamp until when the cluster can be rolled back to its original HSM type. |
| `PreCoPassword` | string | no | length 7..32 | The default password for the cluster's Pre-Crypto Officer (PRECO) user. |
| `SecurityGroup` | string | no | pattern `^sg-[0-9a-fA-F]{8,17}$` | The identifier (ID) of the cluster's security group. |
| `SourceBackupId` | string | no | pattern `^backup-[2-7a-zA-Z]{11,16}$` | The identifier (ID) of the backup used to create the cluster. This value exists only when the cluster was created from a backup. |
| `State` | [ClusterState](shapes-1.md#clusterstate) | no |  | The cluster's state. |
| `StateMessage` | string | no | length 0..300; pattern `.*` | A description of the cluster's state. |
| `SubnetMapping` | map<string, string> | no |  | A map from availability zone to the cluster’s subnet in that availability zone. |
| `VpcId` | string | no | pattern `^vpc-[0-9a-fA-F]$` | The identifier (ID) of the virtual private cloud (VPC) that contains the cluster. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | The cluster's NetworkType can be IPv4 (the default) or DUALSTACK. The IPv4 NetworkType restricts communication between your application and the hardware security modules (HSMs) to the IPv4 protocol only. The DUALSTACK NetworkType enables communication over both IPv4 and IPv6 protocols. To use DUALSTACK, configure your virtual private cloud (VPC) and subnets to support both IPv4 and IPv6. This configuration involves adding IPv6 Classless Inter-Domain Routing (CIDR) blocks to the existing IPv4 CIDR blocks in your subnets. The NetworkType you choose affects the network addressing options for your cluster. DUALSTACK provides more flexibility by supporting both IPv4 and IPv6 communication. |
| `Certificates` | [Certificates](shapes-1.md#certificates) | no |  | Contains one or more certificates or a certificate signing request (CSR). |
| `TagList` | list<[Tag](shapes-1.md#tag)> | no | length 1..50 | The list of tags for the cluster. |
| `Mode` | [ClusterMode](shapes-1.md#clustermode) | no |  | The mode of the cluster. |

### ClusterMode

- Kind: enum

| Value | Description |
|---|---|
| `FIPS` |  |
| `NON_FIPS` |  |

### ClusterState

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_IN_PROGRESS` |  |
| `UNINITIALIZED` |  |
| `INITIALIZE_IN_PROGRESS` |  |
| `INITIALIZED` |  |
| `ACTIVE` |  |
| `UPDATE_IN_PROGRESS` |  |
| `MODIFY_IN_PROGRESS` |  |
| `ROLLBACK_IN_PROGRESS` |  |
| `PENDING_ROLLBACK` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETED` |  |
| `DEGRADED` |  |

### DestinationBackup

- Kind: structure
- Contains information about the backup that will be copied and created by the CopyBackupToRegion operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreateTimestamp` | timestamp | no |  | The date and time when both the source backup was created. |
| `SourceRegion` | string | no | pattern `^[a-z]{2}(-(gov))?-(east\|west\|north\|south\|central){1,2}-\d$` | The AWS region that contains the source backup from which the new backup was copied. |
| `SourceBackup` | string | no | pattern `^backup-[2-7a-zA-Z]{11,16}$` | The identifier (ID) of the source backup from which the new backup was copied. |
| `SourceCluster` | string | no | pattern `^cluster-[2-7a-zA-Z]{11,16}$` | The identifier (ID) of the cluster containing the source backup from which the new backup was copied. |

### Hsm

- Kind: structure
- Contains information about a hardware security module (HSM) in an CloudHSM cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AvailabilityZone` | string | no | pattern `^[a-z]{2}(-(gov))?-(east\|west\|north\|south\|central){1,2}-\d[a-z]$` | The Availability Zone that contains the HSM. |
| `ClusterId` | string | no | pattern `^cluster-[2-7a-zA-Z]{11,16}$` | The identifier (ID) of the cluster that contains the HSM. |
| `SubnetId` | string | no | pattern `^subnet-[0-9a-fA-F]{8,17}$` | The subnet that contains the HSM's elastic network interface (ENI). |
| `EniId` | string | no | pattern `^eni-[0-9a-fA-F]{8,17}$` | The identifier (ID) of the HSM's elastic network interface (ENI). |
| `EniIp` | string | no | pattern `^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$` | The IP address of the HSM's elastic network interface (ENI). |
| `EniIpV6` | string | no | length 0..100 | The IPv6 address (if any) of the HSM's elastic network interface (ENI). |
| `HsmId` | string | yes | pattern `^hsm-[2-7a-zA-Z]{11,16}$` | The HSM's identifier (ID). |
| `HsmType` | string | no | length 0..32; pattern `^((p\|)hsm[0-9][a-z.]*\.[a-zA-Z]+)$` | The type of HSM. |
| `State` | [HsmState](shapes-1.md#hsmstate) | no |  | The HSM's state. |
| `StateMessage` | string | no |  | A description of the HSM's state. |

### HsmState

- Kind: enum

| Value | Description |
|---|---|
| `CREATE_IN_PROGRESS` |  |
| `ACTIVE` |  |
| `DEGRADED` |  |
| `DELETE_IN_PROGRESS` |  |
| `DELETED` |  |

### NetworkType

- Kind: enum

| Value | Description |
|---|---|
| `IPV4` |  |
| `DUALSTACK` |  |

### Tag

- Kind: structure
- Contains a tag. A tag is a key-value pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The key of the tag. |
| `Value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The value of the tag. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudhsm-v2/service/2017-04-28/cloudhsm-v2-2017-04-28.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
