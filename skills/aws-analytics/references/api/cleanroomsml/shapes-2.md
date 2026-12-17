---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cleanroomsml/service/2023-09-06/cleanroomsml-2023-09-06.json
---

# AWS Clean Rooms ML data types (cleanroomsml) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cleanroomsml`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cleanroomsml/service/2023-09-06/cleanroomsml-2023-09-06.json#L7614-L7624 (shape `InputChannelDataSource`, lines 7614-7624 of the model file, verbatim):

```json
    "com.amazonaws.cleanroomsml#InputChannelDataSource": {
      "type": "union",
      "members": {
        "protectedQueryInputParameters": {
          "target": "com.amazonaws.cleanroomsml#ProtectedQueryInputParameters"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>Provides the data source that is used to define an input channel.</p>"
      }
    },
```

## Options / Props

### AudienceGenerationJobDataSource

- Kind: structure
- Defines the Amazon S3 bucket where the seed audience for the generating audience is stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataSource` | [S3ConfigMap](shapes-1.md#s3configmap) | no |  | Defines the Amazon S3 bucket where the seed audience for the generating audience is stored. A valid data source is a JSON line file in the following format:<br>`{"user_id": "111111"}`<br>`{"user_id": "222222"}`<br>`...` |
| `roleArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:iam::[0-9]{12}:role/.+$` | The ARN of the IAM role that can read the Amazon S3 bucket where the seed audience is stored. |
| `sqlParameters` | [ProtectedQuerySQLParameters](shapes-1.md#protectedquerysqlparameters) | no | sensitive | The protected SQL query parameters. |
| `sqlComputeConfiguration` | [ComputeConfiguration](shapes-2.md#computeconfiguration) | no |  |  |

### ComputeConfiguration

- Kind: union
- Provides configuration information for the instances that will perform the compute work.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `worker` | [WorkerComputeConfiguration](shapes-2.md#workercomputeconfiguration) | no |  | The worker instances that will perform the compute work. |

### InputChannel

- Kind: structure
- Provides information about the data source that is used to create an ML input channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataSource` | [InputChannelDataSource](shapes-2.md#inputchanneldatasource) | yes |  | The data source that is used to create the ML input channel. |
| `roleArn` | string | yes | length 20..2048; pattern `^arn:aws[-a-z]*:iam::[0-9]{12}:role/.+$` | The Amazon Resource Name (ARN) of the role used to run the query specified in the `dataSource` field of the input channel.<br>Passing a role across AWS accounts is not allowed. If you pass a role that isn't in your account, you get an `AccessDeniedException` error. |

### InputChannelDataSource

- Kind: union
- Provides the data source that is used to define an input channel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `protectedQueryInputParameters` | [ProtectedQueryInputParameters](shapes-2.md#protectedqueryinputparameters) | no |  |  |

### ProtectedQueryInputParameters

- Kind: structure
- Provides information necessary to perform the protected query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sqlParameters` | [ProtectedQuerySQLParameters](shapes-1.md#protectedquerysqlparameters) | yes | sensitive |  |
| `computeConfiguration` | [ComputeConfiguration](shapes-2.md#computeconfiguration) | no |  | Provides configuration information for the workers that will perform the protected query. |
| `resultFormat` | [ResultFormat](shapes-1.md#resultformat) | no | model default `"CSV"` | The format in which the query results should be returned. If not specified, defaults to `CSV`. |

### WorkerComputeConfiguration

- Kind: structure
- Configuration information about the compute workers that perform the transform job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [WorkerComputeType](shapes-2.md#workercomputetype) | no | model default `"CR.1X"` | The instance type of the compute workers that are used. |
| `number` | integer | no | range 2..1024; model default `16` | The number of compute workers that are used. |
| `properties` | [WorkerComputeConfigurationProperties](shapes-2.md#workercomputeconfigurationproperties) | no |  |  |

### WorkerComputeConfigurationProperties

- Kind: union
- The configuration properties for the worker compute environment. These properties allow you to customize the compute settings for your Clean Rooms workloads.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spark` | map<string, string> | no | length 0..50 | The Spark configuration properties for SQL workloads. This map contains key-value pairs that configure Apache Spark settings to optimize performance for your data processing jobs. You can specify up to 50 Spark properties, with each key being 1-200 characters and each value being 0-500 characters. These properties allow you to adjust compute capacity for large datasets and complex workloads. |

### WorkerComputeType

- Kind: enum

| Value | Description |
|---|---|
| `CR.1X` |  |
| `CR.4X` |  |
| `CR.8X` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cleanroomsml/service/2023-09-06/cleanroomsml-2023-09-06.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
