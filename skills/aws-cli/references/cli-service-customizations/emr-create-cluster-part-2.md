---
source: https://docs.aws.amazon.com/cli/latest/reference/emr/create-cluster.html
---

# create-cluster (part 2 of 3)

## Signature / Usage

The synopsis and the first options of `create-cluster` are in part 1; this part continues the options.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--kerberos-attributes` | structure | no | Specifies required cluster attributes for Kerberos when Kerberos authentication is enabled in the specified `--security-configuration` . Takes the following arguments: |
| `--step-concurrency-level` | integer | no | This command specifies the step concurrency level of the cluster.Default is 1 which is non-concurrent. |
| `--step-execution-role-arn` | string | no | The IAM role ARN that will be used to execute steps on the cluster. This parameter applies only to steps included in the `Steps` parameter of this RunJobFlow request. It does not apply to steps added later to the cluster. |
| `--managed-scaling-policy` | structure | no | Managed scaling policy for an Amazon EMR cluster. The policy specifies the limits for resources that can be added or terminated from a cluster. You can specify the ComputeLimits which include the MaximumCapacityUnits, MaximumCoreCapacityUnits, MinimumCapacityUnits, MaximumOnDemandCapacityUnits and UnitType. For an InstanceFleet cluster, the UnitType must be InstanceFleetUnits. For InstanceGroup clusters, the UnitType can be either VCPU or Instances. |
| `--placement-group-configs` | list | no | Placement group configuration for an Amazon EMR cluster. The configuration specifies the EC2 placement group strategy associated with each EMR Instance Role. |
| `--auto-termination-policy` | structure | no | Auto termination policy for an Amazon EMR cluster. The configuration specifies the termination idle timeoutthreshold for an cluster. |
| `--monitoring-configuration` | structure | no | Monitoring configuration for an Amazon EMR cluster. The configuration specifies CloudWatch logging settings and S3 logging settings for the cluster. You can configure the CloudWatchLogConfiguration which includes the Enabled flag (required), LogGroupName, LogStreamNamePrefix, EncryptionKeyArn, and LogTypes. The LogTypes parameter is a map of log type categories (e.g., “STEP_LOGS”, “SPARK_DRIVER”, “SPARK_EXECUTOR”) to a list of file names (e.g., “STDOUT”, “STDERR”).You can also configure the S3LoggingConfiguration which includes the LogTypeUploadPolicy parameter. The LogTypeUploadPolicy is a map of log type categories (e.g., “system-logs”, “application-logs”, “persistent-ui-logs”) to upload policies (e.g., “emr-managed”, “on-customer-s3only”, “disabled”). |
| `--extended-support` \| `--no-extended-support` | boolean | no | Reserved. |
| `--session-enabled` \| `--no-session-enabled` | boolean | no | Indicates whether Spark Connect sessions are enabled on the cluster. When set, you can start Spark Connect sessions on this cluster using the `start-session` command. This setting is immutable after cluster creation. Requires EMR release emr-spark-8.0.0 or later. |

### `--kerberos-attributes`

> - `Realm` - Specifies the name of the Kerberos realm to which all nodes in a cluster belong. For example, `Realm=EC2.INTERNAL` .
> - `KdcAdminPassword` - Specifies the password used within the cluster for the kadmin service, which maintains Kerberos principals, password policies, and keytabs for the cluster.
> - `CrossRealmTrustPrincipalPassword` - Required when establishing a cross-realm trust with a KDC in a different realm. This is the cross-realm principal password, which must be identical across realms.
> - `ADDomainJoinUser` - Required when establishing trust with an Active Directory domain. This is the User logon name of an AD account with sufficient privileges to join resources to the domain.
> - `ADDomainJoinPassword` - The AD password for `ADDomainJoinUser` .

> Realm -> (string)

> > The name of Kerberos realm.

> KdcAdminPassword -> (string)

> > The password of Kerberos administrator.

> CrossRealmTrustPrincipalPassword -> (string)

> > The password to establish cross-realm trusts.

> ADDomainJoinUser -> (string)

> > The name of the user with privileges to join instances to Active Directory.

> ADDomainJoinPassword -> (string)

> > The password of the user with privileges to join instances to Active Directory.

Shorthand Syntax:

```
Realm=string,KdcAdminPassword=string,CrossRealmTrustPrincipalPassword=string,ADDomainJoinUser=string,ADDomainJoinPassword=string
```

JSON Syntax:

```json
{
  "Realm": "string",
  "KdcAdminPassword": "string",
  "CrossRealmTrustPrincipalPassword": "string",
  "ADDomainJoinUser": "string",
  "ADDomainJoinPassword": "string"
}
```

### `--managed-scaling-policy`

> ComputeLimits -> (structure)

> > The EC2 unit limits for a managed scaling policy. The managed scaling activity of a cluster is not allowed to go above or below these limits. The limits apply to CORE and TASK groups and exclude the capacity of the MASTER group.

> > MinimumCapacityUnits -> (integer) [required]

> > > The lower boundary of EC2 units. It is measured through VCPU cores or instances for instance groups and measured through units for instance fleets. Managed scaling activities are not allowed beyond this boundary.

> > MaximumCapacityUnits -> (integer) [required]

> > > The upper boundary of EC2 units. It is measured through VCPU cores or instances for instance groups and measured through units for instance fleets. Managed scaling activities are not allowed beyond this boundary.

> > MaximumOnDemandCapacityUnits -> (integer)

> > > The upper boundary of on-demand EC2 units. It is measured through VCPU cores or instances for instance groups and measured through units for instance fleets. The on-demand units are not allowed to scale beyond this boundary. This value must be lower than MaximumCapacityUnits.

> > UnitType -> (string) [required]

> > > The unit type used for specifying a managed scaling policy.

> > > Possible values:

> > > - `VCPU`
> > > - `Instances`
> > > - `InstanceFleetUnits`

> > MaximumCoreCapacityUnits -> (integer)

> > > The upper boundary of EC2 units for core node type in a cluster. It is measured through VCPU cores or instances for instance groups and measured through units for instance fleets. The core units are not allowed to scale beyond this boundary. The parameter is used to split capacity allocation between core and task nodes.

> ScalingStrategy -> (string)

> > Determines whether a custom scaling utilization performance index can be set. Possible values include ADVANCED or DEFAULT.

> > Possible values:

> > - `DEFAULT`
> > - `ADVANCED`

> UtilizationPerformanceIndex -> (integer)

> > An integer value that represents an advanced scaling strategy. Setting a higher value optimizes for performance. Setting a lower value optimizes for resource conservation. Setting the value to 50 balances performance and resource conservation. Possible values are 1, 25, 50, 75, and 100.

Shorthand Syntax:

```
ComputeLimits={MinimumCapacityUnits=integer,MaximumCapacityUnits=integer,MaximumOnDemandCapacityUnits=integer,UnitType=string,MaximumCoreCapacityUnits=integer},ScalingStrategy=string,UtilizationPerformanceIndex=integer
```

JSON Syntax:

```json
{
  "ComputeLimits": {
    "MinimumCapacityUnits": integer,
    "MaximumCapacityUnits": integer,
    "MaximumOnDemandCapacityUnits": integer,
    "UnitType": "VCPU"|"Instances"|"InstanceFleetUnits",
    "MaximumCoreCapacityUnits": integer
  },
  "ScalingStrategy": "DEFAULT"|"ADVANCED",
  "UtilizationPerformanceIndex": integer
}
```

### `--placement-group-configs`

> Currently, we support placement group only for `MASTER` role with `SPREAD` strategy by default. You can opt-in by passing `--placement-group-configs InstanceRole=MASTER` during cluster creation.

> (structure)

> > InstanceRole -> (string) [required]

> > > Role of the instance in the cluster.

> > > Possible values:

> > > - `MASTER`
> > > - `CORE`
> > > - `TASK`

> > PlacementStrategy -> (string)

> > > EC2 Placement Group strategy associated with instance role.

> > > Possible values:

> > > - `SPREAD`
> > > - `PARTITION`
> > > - `CLUSTER`
> > > - `NONE`

Shorthand Syntax:

```
InstanceRole=string,PlacementStrategy=string ...
```

JSON Syntax:

```json
[
  {
    "InstanceRole": "MASTER"|"CORE"|"TASK",
    "PlacementStrategy": "SPREAD"|"PARTITION"|"CLUSTER"|"NONE"
  }
  ...
]
```

### `--auto-termination-policy`

> > IdleTimeout -> (long)

> > > Specifies the amount of idle time in seconds after which the cluster automatically terminates. You can specify a minimum of 60 seconds and a maximum of 604800 seconds (seven days).

Shorthand Syntax:

```
IdleTimeout=long
```

JSON Syntax:

```json
{
  "IdleTimeout": long
}
```

### `--monitoring-configuration`

> CloudWatchLogConfiguration -> (structure)

> > CloudWatch log configuration settings and metadata that specify settings like log files to monitor and where to send them.

> > Enabled -> (boolean) [required]

> > > Specifies if CloudWatch logging is enabled.

> > LogGroupName -> (string)

> > > The name of the CloudWatch log group where logs are published.

> > LogStreamNamePrefix -> (string)

> > > The prefix of the log stream name.

> > EncryptionKeyArn -> (string)

> > > The ARN of the encryption key used to encrypt the logs.

> > LogTypes -> (map)

> > > A map of log types to file names for publishing logs to the standard output or standard error streams for CloudWatch. Valid log types include STEP_LOGS, SPARK_DRIVER, and SPARK_EXECUTOR. Valid file names for each type include STDOUT and STDERR.

> > > key -> (string)

> > > > Log type category

> > > value -> (list)

> > > > File names (STDOUT or STDERR) for the log type

> > > > (string)

> S3LoggingConfiguration -> (structure)

> > S3 logging configuration settings that specify S3 upload behavior for different log types.

> > LogTypeUploadPolicy -> (map)

> > > A map of log types to their upload policies. Valid log types include system-logs, application-logs, and persistent-ui-logs. Valid upload policies include emr-managed, on-customer-s3only, and disabled.

> > > key -> (string)

> > > > Log type category

> > > value -> (string)

> > > > Upload policy for the log type

JSON Syntax:

```json
{
  "CloudWatchLogConfiguration": {
    "Enabled": true|false,
    "LogGroupName": "string",
    "LogStreamNamePrefix": "string",
    "EncryptionKeyArn": "string",
    "LogTypes": {"string": ["string", ...]
      ...}
  },
  "S3LoggingConfiguration": {
    "LogTypeUploadPolicy": {"string": "string"
      ...}
  }
}
```

## Notes

- Part 2 of 3 of https://docs.aws.amazon.com/cli/latest/reference/emr/create-cluster.html
- Source: https://docs.aws.amazon.com/cli/latest/reference/emr/create-cluster.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/emr/create-cluster.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- This command page is split into three parts at option and example boundaries; the content keeps the source order.
- The Global Options section is omitted because it is the same on every command page.
- The command's own options are in the Options / Props table (one row per option, first paragraph of the description); the remaining paragraphs, lists and code of an option are kept verbatim under a `###` heading named after the option.
- `--kerberos-attributes` takes password values; the examples in part 3 use placeholder passwords, so supply your own secrets instead of copying them.

## Related

- [cli-service-customizations](./README.md)
- [emr-create-cluster-part-1](./emr-create-cluster-part-1.md)
- [emr-create-cluster-part-3](./emr-create-cluster-part-3.md)
