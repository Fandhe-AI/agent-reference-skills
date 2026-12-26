---
source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json
---

# Amazon SageMaker Service data types (sagemaker) (part 5/12)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `sagemaker`.

Snippet taken from https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json#L51433-L51443 (shape `InferenceExperimentType`, lines 51433-51443 of the model file, verbatim):

```json
    "com.amazonaws.sagemaker#InferenceExperimentType": {
      "type": "enum",
      "members": {
        "SHADOW_MODE": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "ShadowMode"
          }
        }
      }
    },
```

## Options / Props

### AcceleratorPartitionConfig

- Kind: structure
- Configuration for allocating accelerator partitions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [MIGProfileType](shapes-5.md#migprofiletype) | yes |  | The Multi-Instance GPU (MIG) profile type that defines the partition configuration. The profile specifies the compute and memory allocation for each partition instance. The available profile types depend on the instance type specified in the compute quota configuration. |
| `Count` | integer | yes | range 0..10000000 | The number of accelerator partitions to allocate with the specified partition type. If you don't specify a value for vCPU and MemoryInGiB, SageMaker AI automatically allocates ratio-based values for those parameters based on the accelerator partition count you provide. |

### AppImageConfigDetails

- Kind: structure
- The configuration for running a SageMaker AI image as a KernelGateway app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AppImageConfigArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:app-image-config/` | The ARN of the AppImageConfig. |
| `AppImageConfigName` | string | no | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the AppImageConfig. Must be unique to your account. |
| `CreationTime` | timestamp | no |  | When the AppImageConfig was created. |
| `LastModifiedTime` | timestamp | no |  | When the AppImageConfig was last modified. |
| `KernelGatewayImageConfig` | [KernelGatewayImageConfig](shapes-5.md#kernelgatewayimageconfig) | no |  | The configuration for the file system and kernels in the SageMaker AI image. |
| `JupyterLabAppImageConfig` | [JupyterLabAppImageConfig](shapes-5.md#jupyterlabappimageconfig) | no |  | The configuration for the file system and the runtime, such as the environment variables and entry point. |
| `CodeEditorAppImageConfig` | [CodeEditorAppImageConfig](shapes-4.md#codeeditorappimageconfig) | no |  | The configuration for the file system and the runtime, such as the environment variables and entry point. |

### AppLifecycleManagement

- Kind: structure
- Settings that are used to configure and manage the lifecycle of Amazon SageMaker Studio applications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `IdleSettings` | [IdleSettings](shapes-5.md#idlesettings) | no |  | Settings related to idle shutdown of Studio applications. |

### ComputeQuotaResourceConfig

- Kind: structure
- Configuration of the resources used for the compute allocation definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceType` | [ClusterInstanceType](shapes-2.md#clusterinstancetype) | yes |  | The instance type of the instance group for the cluster. |
| `Count` | integer | no | range 0..10000000 | The number of instances to add to the instance group of a SageMaker HyperPod cluster. |
| `Accelerators` | integer | no | range 0..10000000 | The number of accelerators to allocate. If you don't specify a value for vCPU and MemoryInGiB, SageMaker AI automatically allocates ratio-based values for those parameters based on the number of accelerators you provide. For example, if you allocate 16 out of 32 total accelerators, SageMaker AI uses the ratio of 0.5 and allocates values to vCPU and MemoryInGiB. |
| `VCpu` | float | no | range 0..10000000 | The number of vCPU to allocate. If you specify a value only for vCPU, SageMaker AI automatically allocates ratio-based values for MemoryInGiB based on this vCPU parameter. For example, if you allocate 20 out of 40 total vCPU, SageMaker AI uses the ratio of 0.5 and allocates values to MemoryInGiB. Accelerators are set to 0. |
| `MemoryInGiB` | float | no | range 0..10000000 | The amount of memory in GiB to allocate. If you specify a value only for this parameter, SageMaker AI automatically allocates a ratio-based value for vCPU based on this memory that you provide. For example, if you allocate 200 out of 400 total memory in GiB, SageMaker AI uses the ratio of 0.5 and allocates values to vCPU. Accelerators are set to 0. |
| `AcceleratorPartition` | [AcceleratorPartitionConfig](shapes-5.md#acceleratorpartitionconfig) | no |  | The accelerator partition configuration for fractional GPU allocation. |

### DataProcessing

- Kind: structure
- The data structure used to specify the data to be used for inference in a batch transform job and to associate the data that is relevant to the prediction results in the output. The input filter provided allows you to exclude input data that is not needed for inference in a batch transform job. The output filter provided allows you to include input data relevant to interpreting the predictions in the output from the job. For more information, see [Associate Prediction Results with their Corresponding Input Records](https://docs.aws.amazon.com/sagemaker/latest/dg/batch-transform-data-processing.html).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InputFilter` | string | no | length 0..63 | A [JSONPath](https://docs.aws.amazon.com/sagemaker/latest/dg/batch-transform-data-processing.html#data-processing-operators) expression used to select a portion of the input data to pass to the algorithm. Use the `InputFilter` parameter to exclude fields, such as an ID column, from the input. If you want SageMaker to pass the entire input dataset to the algorithm, accept the default value `$`.<br>Examples: `"$"`, `"$[1:]"`, `"$.features"` |
| `OutputFilter` | string | no | length 0..63 | A [JSONPath](https://docs.aws.amazon.com/sagemaker/latest/dg/batch-transform-data-processing.html#data-processing-operators) expression used to select a portion of the joined dataset to save in the output file for a batch transform job. If you want SageMaker to store the entire input dataset in the output file, leave the default value, `$`. If you specify indexes that aren't within the dimension size of the joined dataset, you get an error.<br>Examples: `"$"`, `"$[0,5:]"`, `"$['id','SageMakerOutput']"` |
| `JoinSource` | [JoinSource](shapes-5.md#joinsource) | no |  | Specifies the source of the data to join with the transformed data. The valid values are `None` and `Input`. The default value is `None`, which specifies not to join the input with the transformed data. If you want the batch transform job to join the original input data with the transformed data, set `JoinSource` to `Input`. You can specify `OutputFilter` as an additional filter to select a portion of the joined dataset and store it in the output file.<br>For JSON or JSONLines objects, such as a JSON array, SageMaker adds the transformed data to the input JSON object in an attribute called `SageMakerOutput`. The joined result for JSON must be a key-value pair object. If the input is not a key-value pair object, SageMaker creates a new JSON file. In the new JSON file, and the input data is stored under the `SageMakerInput` key and the results are stored in `SageMakerOutput`.<br>For CSV data, SageMaker takes each row as a JSON array and joins the transformed data with the input by appending each transformed row to the end of the input. The joined data has the original input data followed by the transformed data and the output is a CSV file.<br>For information on how joining in applied, see [Workflow for Associating Inferences with Input Records](https://docs.aws.amazon.com/sagemaker/latest/dg/batch-transform-data-processing.html#batch-transform-data-processing-workflow). |

### EndpointPerformance

- Kind: structure
- The performance results from running an Inference Recommender job on an existing endpoint.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Metrics` | [InferenceMetrics](shapes-5.md#inferencemetrics) | yes |  | The metrics for an existing endpoint. |
| `EndpointInfo` | [EndpointInfo](shapes-3.md#endpointinfo) | yes |  |  |

### IdleSettings

- Kind: structure
- Settings related to idle shutdown of Studio applications.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LifecycleManagement` | [LifecycleManagement](shapes-5.md#lifecyclemanagement) | no |  | Indicates whether idle shutdown is activated for the application type. |
| `IdleTimeoutInMinutes` | integer | no | range 60..525600 | The time that SageMaker waits after the application becomes idle before shutting it down. |
| `MinIdleTimeoutInMinutes` | integer | no | range 60..525600 | The minimum value in minutes that custom idle shutdown can be set to by the user. |
| `MaxIdleTimeoutInMinutes` | integer | no | range 60..525600 | The maximum value in minutes that custom idle shutdown can be set to by the user. |

### InferenceComponentSortKey

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `Status` |  |

### InferenceComponentStartupParameters

- Kind: structure
- Settings that take effect while the model container starts up.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelDataDownloadTimeoutInSeconds` | integer | no | range 60..3600 | The timeout value, in seconds, to download and extract the model that you want to host from Amazon S3 to the individual inference instance associated with this inference component. |
| `ContainerStartupHealthCheckTimeoutInSeconds` | integer | no | range 60..3600 | The timeout value, in seconds, for your inference container to pass health check by Amazon S3 Hosting. For more information about health check, see [How Your Container Should Respond to Health Check (Ping) Requests](https://docs.aws.amazon.com/sagemaker/latest/dg/your-algorithms-inference-code.html#your-algorithms-inference-algo-ping-requests). |

### InferenceComponentStatus

- Kind: enum

| Value | Description |
|---|---|
| `InService` |  |
| `Creating` |  |
| `Updating` |  |
| `Failed` |  |
| `Deleting` |  |

### InferenceComponentSummary

- Kind: structure
- A summary of the properties of an inference component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CreationTime` | timestamp | yes |  | The time when the inference component was created. |
| `InferenceComponentArn` | string | yes | length 20..2048 | The Amazon Resource Name (ARN) of the inference component. |
| `InferenceComponentName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9]([\-a-zA-Z0-9]*[a-zA-Z0-9])?$` | The name of the inference component. |
| `EndpointArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:endpoint/` | The Amazon Resource Name (ARN) of the endpoint that hosts the inference component. |
| `EndpointName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the endpoint that hosts the inference component. |
| `VariantName` | string | yes | length 0..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the production variant that hosts the inference component. |
| `InferenceComponentStatus` | [InferenceComponentStatus](shapes-5.md#inferencecomponentstatus) | no |  | The status of the inference component. |
| `LastModifiedTime` | timestamp | yes |  | The time when the inference component was last updated. |

### InferenceExecutionConfig

- Kind: structure
- Specifies details about how containers in a multi-container endpoint are run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Mode` | [InferenceExecutionMode](shapes-5.md#inferenceexecutionmode) | yes |  | How containers in a multi-container are run. The following values are valid.<br>- `SERIAL` - Containers run as a serial pipeline.<br>- `DIRECT` - Only the individual container that you specify is run. |

### InferenceExecutionMode

- Kind: enum

| Value | Description |
|---|---|
| `Serial` |  |
| `Direct` |  |

### InferenceExperimentDataStorageConfig

- Kind: structure
- The Amazon S3 location and configuration for storing inference request and response data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Destination` | string | yes | length 0..512; pattern `^(https\|s3)://([^/])/?(.*)$` | The Amazon S3 bucket where the inference request and response data is stored. |
| `KmsKey` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services Key Management Service key that Amazon SageMaker uses to encrypt captured data at rest using Amazon S3 server-side encryption. |
| `ContentType` | [CaptureContentTypeHeader](shapes-2.md#capturecontenttypeheader) | no |  |  |

### InferenceExperimentSchedule

- Kind: structure
- The start and end times of an inference experiment.<br>The maximum duration that you can set for an inference experiment is 30 days.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `StartTime` | timestamp | no |  | The timestamp at which the inference experiment started or will start. |
| `EndTime` | timestamp | no |  | The timestamp at which the inference experiment ended or will end. |

### InferenceExperimentStatus

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Created` |  |
| `Updating` |  |
| `Running` |  |
| `Starting` |  |
| `Stopping` |  |
| `Completed` |  |
| `Cancelled` |  |

### InferenceExperimentStopDesiredState

- Kind: enum

| Value | Description |
|---|---|
| `Completed` |  |
| `Cancelled` |  |

### InferenceExperimentSummary

- Kind: structure
- Lists a summary of properties of an inference experiment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name of the inference experiment. |
| `Type` | [InferenceExperimentType](shapes-5.md#inferenceexperimenttype) | yes |  | The type of the inference experiment. |
| `Schedule` | [InferenceExperimentSchedule](shapes-5.md#inferenceexperimentschedule) | no |  | The duration for which the inference experiment ran or will run.<br>The maximum duration that you can set for an inference experiment is 30 days. |
| `Status` | [InferenceExperimentStatus](shapes-5.md#inferenceexperimentstatus) | yes |  | The status of the inference experiment. |
| `StatusReason` | string | no | length 0..1024; pattern `.*` | The error message for the inference experiment status result. |
| `Description` | string | no | length 0..1024; pattern `.*` | The description of the inference experiment. |
| `CreationTime` | timestamp | yes |  | The timestamp at which the inference experiment was created. |
| `CompletionTime` | timestamp | no |  | The timestamp at which the inference experiment was completed. |
| `LastModifiedTime` | timestamp | yes |  | The timestamp when you last modified the inference experiment. |
| `RoleArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:iam::\d{12}:role/?[a-zA-Z_0-9+=,.@\-_/]+$` | The ARN of the IAM role that Amazon SageMaker can assume to access model artifacts and container images, and manage Amazon SageMaker Inference endpoints for model deployment. |

### InferenceExperimentType

- Kind: enum

| Value | Description |
|---|---|
| `ShadowMode` |  |

### InferenceHubAccessConfig

- Kind: structure
- Configuration information specifying which hub contents have accessible deployment options.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HubContentArn` | string | yes | length 0..255; pattern `.*` | The ARN of the hub content for which deployment access is allowed. |

### InferenceMetrics

- Kind: structure
- The metrics for an existing endpoint compared in an Inference Recommender job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxInvocations` | integer | yes |  | The expected maximum number of requests per minute for the instance. |
| `ModelLatency` | integer | yes |  | The expected model latency at maximum invocations per minute for the instance. |

### InferenceRouterRoutingPreference

- Kind: enum
- How an inference router chooses among the destinations of a routing target.

| Value | Description |
|---|---|
| `LocalRegionFirst` | Use destinations in the inference router's own Region first. When the request leaves the Region, the router spreads it across healthy destinations in other Regions. |
| `InstancePoolOrder` | Prefer destinations by instance type first and by Region second. Supported only for asynchronous routing targets. |

### InferenceRouterStatus

- Kind: enum
- The status of an inference router.

| Value | Description |
|---|---|
| `InService` | The inference router's latest change has been applied, and the router is ready. |
| `Creating` | The inference router is being created. |
| `Updating` | An update to the inference router is being applied. |
| `Failed` | The inference router's latest change couldn't be applied. For the reason, see `StatusReason`. |
| `Deleting` | The inference router is being deleted. |

### InferenceRouterSummary

- Kind: structure
- A summary of an inference router.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InferenceRouterName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the inference router. |
| `InferenceRouterArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z-]*:sagemaker:[a-z0-9-]+:[0-9]{12}:inference-router/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the inference router. |
| `CreationTime` | timestamp | yes |  | The date and time that the inference router was created. |
| `LastModifiedTime` | timestamp | yes |  | The date and time that the inference router was last updated. |

### InfraCheckConfig

- Kind: structure
- Configuration information for the infrastructure health check of a training job. A SageMaker-provided health check tests the health of instance hardware and cluster network connectivity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EnableInfraCheck` | boolean | no |  | Enables an infrastructure health check. |

### InputConfig

- Kind: structure
- Contains information about the location of input model artifacts, the name and shape of the expected data inputs, and the framework in which the model was trained.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The S3 path where the model artifacts, which result from model training, are stored. This path must point to a single gzip compressed tar archive (.tar.gz suffix). |
| `DataInputConfig` | string | no | length 1..16384; pattern `^[\S\s]+$` | Specifies the name and shape of the expected data inputs for your trained model with a JSON dictionary form. The data inputs are `Framework` specific.<br>- `TensorFlow`: You must specify the name and shape (NHWC format) of the expected data inputs using a dictionary format for your trained model. The dictionary formats required for the console and CLI are different.<br>- Examples for one input:<br>- If using the console, `{"input":[1,1024,1024,3]}`<br>- If using the CLI, `{\"input\":[1,1024,1024,3]}`<br>- Examples for two inputs:<br>- If using the console, `{"data1": [1,28,28,1], "data2":[1,28,28,1]}`<br>- If using the CLI, `{\"data1\": [1,28,28,1], \"data2\":[1,28,28,1]}`<br>- `KERAS`: You must specify the name and shape (NCHW format) of expected data inputs using a dictionary format for your trained model. Note that while Keras model artifacts should be uploaded in NHWC (channel-last) format, `DataInputConfig` should be specified in NCHW (channel-first) format. The dictionary formats required for the console and CLI are different.<br>- Examples for one input:<br>- If using the console, `{"input_1":[1,3,224,224]}`<br>- If using the CLI, `{\"input_1\":[1,3,224,224]}`<br>- Examples for two inputs:<br>- If using the console, `{"input_1": [1,3,224,224], "input_2":[1,3,224,224]}`<br>- If using the CLI, `{\"input_1\": [1,3,224,224], \"input_2\":[1,3,224,224]}`<br>- `MXNET/ONNX/DARKNET`: You must specify the name and shape (NCHW format) of the expected data inputs in order using a dictionary format for your trained model. The dictionary formats required for the console and CLI are different.<br>- Examples for one input:<br>- If using the console, `{"data":[1,3,1024,1024]}`<br>- If using the CLI, `{\"data\":[1,3,1024,1024]}`<br>- Examples for two inputs:<br>- If using the console, `{"var1": [1,1,28,28], "var2":[1,1,28,28]}`<br>- If using the CLI, `{\"var1\": [1,1,28,28], \"var2\":[1,1,28,28]}`<br>- `PyTorch`: You can either specify the name and shape (NCHW format) of expected data inputs in order using a dictionary format for your trained model or you can specify the shape only using a list format. The dictionary formats required for the console and CLI are different. The list formats for the console and CLI are the same.<br>- Examples for one input in dictionary format:<br>- If using the console, `{"input0":[1,3,224,224]}`<br>- If using the CLI, `{\"input0\":[1,3,224,224]}`<br>- Example for one input in list format: `[[1,3,224,224]]`<br>- Examples for two inputs in dictionary format:<br>- If using the console, `{"input0":[1,3,224,224], "input1":[1,3,224,224]}`<br>- If using the CLI, `{\"input0\":[1,3,224,224], \"input1\":[1,3,224,224]}`<br>- Example for two inputs in list format: `[[1,3,224,224], [1,3,224,224]]`<br>- `XGBOOST`: input data name and shape are not needed.<br>`DataInputConfig` supports the following parameters for `CoreML` `TargetDevice` (ML Model format):<br>- `shape`: Input shape, for example `{"input_1": {"shape": [1,224,224,3]}}`. In addition to static input shapes, CoreML converter supports Flexible input shapes:<br>- Range Dimension. You can use the Range Dimension feature if you know the input shape will be within some specific interval in that dimension, for example: `{"input_1": {"shape": ["1..10", 224, 224, 3]}}`<br>- Enumerated shapes. Sometimes, the models are trained to work only on a select set of inputs. You can enumerate all supported input shapes, for example: `{"input_1": {"shape": [[1, 224, 224, 3], [1, 160, 160, 3]]}}`<br>- `default_shape`: Default input shape. You can set a default shape during conversion for both Range Dimension and Enumerated Shapes. For example `{"input_1": {"shape": ["1..10", 224, 224, 3], "default_shape": [1, 224, 224, 3]}}`<br>- `type`: Input type. Allowed values: `Image` and `Tensor`. By default, the converter generates an ML Model with inputs of type Tensor (MultiArray). User can set input type to be Image. Image input type requires additional input parameters such as `bias` and `scale`.<br>- `bias`: If the input type is an Image, you need to provide the bias vector.<br>- `scale`: If the input type is an Image, you need to provide a scale factor.<br>CoreML `ClassifierConfig` parameters can be specified using [OutputConfig](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_OutputConfig.html) `CompilerOptions`. CoreML converter supports Tensorflow and PyTorch models. CoreML conversion examples:<br>- Tensor type input:<br>- `"DataInputConfig": {"input_1": {"shape": [[1,224,224,3], [1,160,160,3]], "default_shape": [1,224,224,3]}}`<br>- Tensor type input without input name (PyTorch):<br>- `"DataInputConfig": [{"shape": [[1,3,224,224], [1,3,160,160]], "default_shape": [1,3,224,224]}]`<br>- Image type input:<br>- `"DataInputConfig": {"input_1": {"shape": [[1,224,224,3], [1,160,160,3]], "default_shape": [1,224,224,3], "type": "Image", "bias": [-1,-1,-1], "scale": 0.007843137255}}`<br>- `"CompilerOptions": {"class_labels": "imagenet_labels_1000.txt"}`<br>- Image type input without input name (PyTorch):<br>- `"DataInputConfig": [{"shape": [[1,3,224,224], [1,3,160,160]], "default_shape": [1,3,224,224], "type": "Image", "bias": [-1,-1,-1], "scale": 0.007843137255}]`<br>- `"CompilerOptions": {"class_labels": "imagenet_labels_1000.txt"}`<br>Depending on the model format, `DataInputConfig` requires the following parameters for `ml_eia2` [OutputConfig:TargetDevice](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_OutputConfig.html#sagemaker-Type-OutputConfig-TargetDevice).<br>- For TensorFlow models saved in the SavedModel format, specify the input names from `signature_def_key` and the input model shapes for `DataInputConfig`. Specify the `signature_def_key` in [`OutputConfig:CompilerOptions`](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_OutputConfig.html#sagemaker-Type-OutputConfig-CompilerOptions) if the model does not use TensorFlow's default signature def key. For example:<br>- `"DataInputConfig": {"inputs": [1, 224, 224, 3]}`<br>- `"CompilerOptions": {"signature_def_key": "serving_custom"}`<br>- For TensorFlow models saved as a frozen graph, specify the input tensor names and shapes in `DataInputConfig` and the output tensor names for `output_names` in [`OutputConfig:CompilerOptions`](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_OutputConfig.html#sagemaker-Type-OutputConfig-CompilerOptions). For example:<br>- `"DataInputConfig": {"input_tensor:0": [1, 224, 224, 3]}`<br>- `"CompilerOptions": {"output_names": ["output_tensor:0"]}` |
| `Framework` | [Framework](shapes-4.md#framework) | yes |  | Identifies the framework in which the model was trained. For example: TENSORFLOW. |
| `FrameworkVersion` | string | no | length 3..10; pattern `^[0-9]\.[A-Za-z0-9.]+$` | Specifies the framework version to use. This API field is only supported for the MXNet, PyTorch, TensorFlow and TensorFlow Lite frameworks.<br>For information about framework versions supported for cloud targets and edge devices, see [Cloud Supported Instance Types and Frameworks](https://docs.aws.amazon.com/sagemaker/latest/dg/neo-supported-cloud.html) and [Edge Supported Frameworks](https://docs.aws.amazon.com/sagemaker/latest/dg/neo-supported-devices-edge-frameworks.html). |

### InputMode

- Kind: enum

| Value | Description |
|---|---|
| `Pipe` |  |
| `File` |  |

### InstanceGroupHealthCheckConfiguration

- Kind: structure
- The configuration of deep health checks for an instance group.<br>Note:<br>Overlapping deep health check configurations will be merged into a single operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceGroupName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9])*$` | The name of the instance group. |
| `InstanceIds` | list<string> | no | length 1..500 | A list of Amazon Elastic Compute Cloud (EC2) instance IDs on which to perform deep health checks.<br>Note:<br>Leave this field blank to perform deep health checks on the entire instance group. |
| `DeepHealthChecks` | list<[DeepHealthCheckType](shapes-3.md#deephealthchecktype)> | yes | length 1..3 | A list of deep health checks to be performed. |

### InstanceGroupMetadata

- Kind: structure
- Metadata information about an instance group in a HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FailureMessage` | string | no |  | An error message describing why the instance group level operation (such as creating, scaling, or deleting) failed. |
| `AvailabilityZoneId` | string | no |  | The ID of the Availability Zone where the instance group is located. |
| `CapacityReservation` | [CapacityReservation](shapes-2.md#capacityreservation) | no |  | Information about the Capacity Reservation used by the instance group. |
| `SubnetId` | string | no |  | The ID of the subnet where the instance group is located. |
| `SecurityGroupIds` | list<string> | no | length 0..5 | A list of security group IDs associated with the instance group. |
| `AmiOverride` | string | no |  | If you use a custom Amazon Machine Image (AMI) for the instance group, this field shows the ID of the custom AMI. |

### InstanceGroupScalingMetadata

- Kind: structure
- Metadata information about scaling operations for an instance group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceCount` | integer | no | range 0..10000000 | The current number of instances in the group. |
| `TargetCount` | integer | no | range 0.. | The desired number of instances for the group after scaling. |
| `MinCount` | integer | no | range 0..10000000 | Minimum instance count of the instance group. |
| `FailureMessage` | string | no |  | An error message describing why the scaling operation failed, if applicable. |

### InstanceGroupStatus

- Kind: enum

| Value | Description |
|---|---|
| `InService` |  |
| `Creating` |  |
| `Updating` |  |
| `Failed` |  |
| `Degraded` |  |
| `SystemUpdating` |  |
| `Deleting` |  |

### InstanceMetadata

- Kind: structure
- Metadata information about an instance in a HyperPod cluster.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerEni` | string | no |  | The ID of the customer-managed Elastic Network Interface (ENI) associated with the instance. |
| `AdditionalEnis` | [AdditionalEnis](shapes-1.md#additionalenis) | no |  | Information about additional Elastic Network Interfaces (ENIs) associated with the instance. |
| `InstanceRequirementsEniConfigurations` | list<[InstanceRequirementsEniConfiguration](shapes-5.md#instancerequirementseniconfiguration)> | no |  | The ENI configurations for the instance types in the instance requirements, grouped by network interface category (for example, ENI-only or EFA with ENIs). At most one configuration per category. |
| `CapacityReservation` | [CapacityReservation](shapes-2.md#capacityreservation) | no |  | Information about the Capacity Reservation used by the instance. |
| `FailureMessage` | string | no |  | An error message describing why the instance creation or update failed, if applicable. |
| `LcsExecutionState` | string | no |  | The execution state of the Lifecycle Script (LCS) for the instance. |
| `NodeLogicalId` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-]*[a-zA-Z0-9]$` | The unique logical identifier of the node within the cluster. The ID used here is the same object as in the `BatchAddClusterNodes` API. |

### InstanceMetadataServiceConfiguration

- Kind: structure
- Information on the IMDS configuration of the notebook instance

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinimumInstanceMetadataServiceVersion` | string | yes | length 0..1; pattern `^(1\|2)$` | Indicates the minimum IMDS version that the notebook instance supports. When passed as part of `CreateNotebookInstance`, if no value is selected, then it defaults to IMDSv1. This means that both IMDSv1 and IMDSv2 are supported. If passed as part of `UpdateNotebookInstance`, there is no default. |

### InstanceRequirementsEniConfiguration

- Kind: structure
- The customer ENI and additional ENIs associated with a network interface category.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerEni` | string | no |  | The ID of the customer-managed Elastic Network Interface (ENI) associated with the instance type category. |
| `AdditionalEnis` | [AdditionalEnis](shapes-1.md#additionalenis) | no |  | Information about additional Elastic Network Interfaces (ENIs) associated with the instance type category. |

### InstanceType

- Kind: enum

| Value | Description |
|---|---|
| `ml.t2.medium` |  |
| `ml.t2.large` |  |
| `ml.t2.xlarge` |  |
| `ml.t2.2xlarge` |  |
| `ml.t3.medium` |  |
| `ml.t3.large` |  |
| `ml.t3.xlarge` |  |
| `ml.t3.2xlarge` |  |
| `ml.m4.xlarge` |  |
| `ml.m4.2xlarge` |  |
| `ml.m4.4xlarge` |  |
| `ml.m4.10xlarge` |  |
| `ml.m4.16xlarge` |  |
| `ml.m5.xlarge` |  |
| `ml.m5.2xlarge` |  |
| `ml.m5.4xlarge` |  |
| `ml.m5.12xlarge` |  |
| `ml.m5.24xlarge` |  |
| `ml.m5d.large` |  |
| `ml.m5d.xlarge` |  |
| `ml.m5d.2xlarge` |  |
| `ml.m5d.4xlarge` |  |
| `ml.m5d.8xlarge` |  |
| `ml.m5d.12xlarge` |  |
| `ml.m5d.16xlarge` |  |
| `ml.m5d.24xlarge` |  |
| `ml.c4.xlarge` |  |
| `ml.c4.2xlarge` |  |
| `ml.c4.4xlarge` |  |
| `ml.c4.8xlarge` |  |
| `ml.c5.xlarge` |  |
| `ml.c5.2xlarge` |  |
| `ml.c5.4xlarge` |  |
| `ml.c5.9xlarge` |  |
| `ml.c5.18xlarge` |  |
| `ml.c5d.xlarge` |  |
| `ml.c5d.2xlarge` |  |
| `ml.c5d.4xlarge` |  |
| `ml.c5d.9xlarge` |  |
| `ml.c5d.18xlarge` |  |
| `ml.p2.xlarge` |  |
| `ml.p2.8xlarge` |  |
| `ml.p2.16xlarge` |  |
| `ml.p3.2xlarge` |  |
| `ml.p3.8xlarge` |  |
| `ml.p3.16xlarge` |  |
| `ml.p3dn.24xlarge` |  |
| `ml.g4dn.xlarge` |  |
| `ml.g4dn.2xlarge` |  |
| `ml.g4dn.4xlarge` |  |
| `ml.g4dn.8xlarge` |  |
| `ml.g4dn.12xlarge` |  |
| `ml.g4dn.16xlarge` |  |
| `ml.r5.large` |  |
| `ml.r5.xlarge` |  |
| `ml.r5.2xlarge` |  |
| `ml.r5.4xlarge` |  |
| `ml.r5.8xlarge` |  |
| `ml.r5.12xlarge` |  |
| `ml.r5.16xlarge` |  |
| `ml.r5.24xlarge` |  |
| `ml.g5.xlarge` |  |
| `ml.g5.2xlarge` |  |
| `ml.g5.4xlarge` |  |
| `ml.g5.8xlarge` |  |
| `ml.g5.16xlarge` |  |
| `ml.g5.12xlarge` |  |
| `ml.g5.24xlarge` |  |
| `ml.g5.48xlarge` |  |
| `ml.inf1.xlarge` |  |
| `ml.inf1.2xlarge` |  |
| `ml.inf1.6xlarge` |  |
| `ml.inf1.24xlarge` |  |
| `ml.trn1.2xlarge` |  |
| `ml.trn1.32xlarge` |  |
| `ml.trn1n.32xlarge` |  |
| `ml.inf2.xlarge` |  |
| `ml.inf2.8xlarge` |  |
| `ml.inf2.24xlarge` |  |
| `ml.inf2.48xlarge` |  |
| `ml.p4d.24xlarge` |  |
| `ml.p4de.24xlarge` |  |
| `ml.p5.48xlarge` |  |
| `ml.p6-b200.48xlarge` |  |
| `ml.m6i.large` |  |
| `ml.m6i.xlarge` |  |
| `ml.m6i.2xlarge` |  |
| `ml.m6i.4xlarge` |  |
| `ml.m6i.8xlarge` |  |
| `ml.m6i.12xlarge` |  |
| `ml.m6i.16xlarge` |  |
| `ml.m6i.24xlarge` |  |
| `ml.m6i.32xlarge` |  |
| `ml.m7i.large` |  |
| `ml.m7i.xlarge` |  |
| `ml.m7i.2xlarge` |  |
| `ml.m7i.4xlarge` |  |
| `ml.m7i.8xlarge` |  |
| `ml.m7i.12xlarge` |  |
| `ml.m7i.16xlarge` |  |
| `ml.m7i.24xlarge` |  |
| `ml.m7i.48xlarge` |  |
| `ml.c6i.large` |  |
| `ml.c6i.xlarge` |  |
| `ml.c6i.2xlarge` |  |
| `ml.c6i.4xlarge` |  |
| `ml.c6i.8xlarge` |  |
| `ml.c6i.12xlarge` |  |
| `ml.c6i.16xlarge` |  |
| `ml.c6i.24xlarge` |  |
| `ml.c6i.32xlarge` |  |
| `ml.c7i.large` |  |
| `ml.c7i.xlarge` |  |
| `ml.c7i.2xlarge` |  |
| `ml.c7i.4xlarge` |  |
| `ml.c7i.8xlarge` |  |
| `ml.c7i.12xlarge` |  |
| `ml.c7i.16xlarge` |  |
| `ml.c7i.24xlarge` |  |
| `ml.c7i.48xlarge` |  |
| `ml.r6i.large` |  |
| `ml.r6i.xlarge` |  |
| `ml.r6i.2xlarge` |  |
| `ml.r6i.4xlarge` |  |
| `ml.r6i.8xlarge` |  |
| `ml.r6i.12xlarge` |  |
| `ml.r6i.16xlarge` |  |
| `ml.r6i.24xlarge` |  |
| `ml.r6i.32xlarge` |  |
| `ml.r7i.large` |  |
| `ml.r7i.xlarge` |  |
| `ml.r7i.2xlarge` |  |
| `ml.r7i.4xlarge` |  |
| `ml.r7i.8xlarge` |  |
| `ml.r7i.12xlarge` |  |
| `ml.r7i.16xlarge` |  |
| `ml.r7i.24xlarge` |  |
| `ml.r7i.48xlarge` |  |
| `ml.m6id.large` |  |
| `ml.m6id.xlarge` |  |
| `ml.m6id.2xlarge` |  |
| `ml.m6id.4xlarge` |  |
| `ml.m6id.8xlarge` |  |
| `ml.m6id.12xlarge` |  |
| `ml.m6id.16xlarge` |  |
| `ml.m6id.24xlarge` |  |
| `ml.m6id.32xlarge` |  |
| `ml.c6id.large` |  |
| `ml.c6id.xlarge` |  |
| `ml.c6id.2xlarge` |  |
| `ml.c6id.4xlarge` |  |
| `ml.c6id.8xlarge` |  |
| `ml.c6id.12xlarge` |  |
| `ml.c6id.16xlarge` |  |
| `ml.c6id.24xlarge` |  |
| `ml.c6id.32xlarge` |  |
| `ml.r6id.large` |  |
| `ml.r6id.xlarge` |  |
| `ml.r6id.2xlarge` |  |
| `ml.r6id.4xlarge` |  |
| `ml.r6id.8xlarge` |  |
| `ml.r6id.12xlarge` |  |
| `ml.r6id.16xlarge` |  |
| `ml.r6id.24xlarge` |  |
| `ml.r6id.32xlarge` |  |
| `ml.g6.xlarge` |  |
| `ml.g6.2xlarge` |  |
| `ml.g6.4xlarge` |  |
| `ml.g6.8xlarge` |  |
| `ml.g6.12xlarge` |  |
| `ml.g6.16xlarge` |  |
| `ml.g6.24xlarge` |  |
| `ml.g6.48xlarge` |  |
| `ml.g7e.2xlarge` |  |
| `ml.g7e.4xlarge` |  |
| `ml.g7e.8xlarge` |  |
| `ml.g7e.12xlarge` |  |
| `ml.g7e.24xlarge` |  |
| `ml.g7e.48xlarge` |  |
| `ml.p5.4xlarge` |  |
| `ml.p5en.48xlarge` |  |
| `ml.g6e.xlarge` |  |
| `ml.g6e.2xlarge` |  |
| `ml.g6e.4xlarge` |  |
| `ml.g6e.8xlarge` |  |
| `ml.g6e.12xlarge` |  |
| `ml.g6e.16xlarge` |  |
| `ml.g6e.24xlarge` |  |
| `ml.g6e.48xlarge` |  |

### IntegerParameterRange

- Kind: structure
- For a hyperparameter of the integer type, specifies the range that a hyperparameter tuning job searches.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..256; pattern `.*` | The name of the hyperparameter to search. |
| `MinValue` | string | yes | length 0..256; pattern `.*` | The minimum value of the hyperparameter to search. |
| `MaxValue` | string | yes | length 0..256; pattern `.*` | The maximum value of the hyperparameter to search. |
| `ScalingType` | [HyperParameterScalingType](shapes-4.md#hyperparameterscalingtype) | no |  | The scale that hyperparameter tuning uses to search the hyperparameter range. For information about choosing a hyperparameter scale, see [Hyperparameter Scaling](https://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning-define-ranges.html#scaling-type). One of the following values:<br>Auto<br>SageMaker hyperparameter tuning chooses the best scale for the hyperparameter.<br>Linear<br>Hyperparameter tuning searches the values in the hyperparameter range by using a linear scale.<br>Logarithmic<br>Hyperparameter tuning searches the values in the hyperparameter range by using a logarithmic scale.<br>Logarithmic scaling works only for ranges that have only values greater than 0. |

### IntegerParameterRangeSpecification

- Kind: structure
- Defines the possible values for an integer hyperparameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MinValue` | string | yes | length 0..256; pattern `.*` | The minimum integer value allowed. |
| `MaxValue` | string | yes | length 0..256; pattern `.*` | The maximum integer value allowed. |

### IsTrackingServerActive

- Kind: enum

| Value | Description |
|---|---|
| `Active` |  |
| `Inactive` |  |

### IterationContext

- Kind: structure
- The context for an iteration of a ForEach step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParentStepName` | string | no | length 0..256 | The name of the ForEach step that generated this iteration. |
| `Index` | integer | no |  | The index of the iteration within the ForEach step. |
| `Item` | string | no | length 0..12800 | The input item that is being processed in this iteration. |

### JobCategory

- Kind: enum

| Value | Description |
|---|---|
| `AgentRFT` |  |
| `SyntheticDataGeneration` |  |
| `DataQualityEvaluation` |  |
| `AgentRFTEvaluation` |  |
| `GenAIEvaluation` |  |
| `GapAnalysis` |  |
| `DataTransformation` |  |

### JobConfigSchemaVersionSummary

- Kind: structure
- Provides summary information about a job configuration schema version.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobConfigSchemaVersion` | string | yes | length 5..16; pattern `^\d+\.\d+\.\d+$` | The version of the job configuration schema. |

### JobSecondaryStatus

- Kind: enum

| Value | Description |
|---|---|
| `Starting` |  |
| `Downloading` |  |
| `Training` |  |
| `Uploading` |  |
| `Stopping` |  |
| `Stopped` |  |
| `MaxRuntimeExceeded` |  |
| `Interrupted` |  |
| `Failed` |  |
| `Completed` |  |
| `Restarting` |  |
| `Pending` |  |
| `Generating` |  |
| `PartialGeneration` |  |
| `Evaluating` |  |
| `Validating` |  |
| `Preparing` |  |
| `Executing` |  |
| `Publishing` |  |
| `Finalizing` |  |
| `Transforming` |  |
| `Deleting` |  |
| `DeleteFailed` |  |

### JobSecondaryStatusTransition

- Kind: structure
- Represents a secondary status transition for a job. Jobs progress through multiple secondary statuses during execution. Each transition records the status, start time, optional end time, and an optional message with additional details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [JobSecondaryStatus](shapes-5.md#jobsecondarystatus) | yes |  | The secondary status of the job at this transition point. |
| `StartTime` | timestamp | yes |  | The date and time that the status transition started. |
| `EndTime` | timestamp | no |  | The date and time that the status transition ended. |
| `StatusMessage` | string | no |  | A detailed message about the status transition. |

### JobStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Stopping` |  |
| `Stopped` |  |
| `Deleting` |  |
| `DeleteFailed` |  |

### JobStepMetadata

- Kind: structure
- Metadata for a SageMaker job step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 0..1024 | The Amazon Resource Name (ARN) of the SageMaker job that was run by this step execution. |

### JobSummary

- Kind: structure
- Provides summary information about a job, returned by the `ListJobs` operation. Use `DescribeJob` to get full details for a specific job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `JobArn` | string | yes | length 0..256; pattern `^arn:(aws[a-z\-]*):sagemaker:[a-z0-9\-]+:[0-9]{12}:job/[a-zA-Z0-9]+/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The Amazon Resource Name (ARN) of the job. |
| `JobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the job. |
| `JobCategory` | [JobCategory](shapes-5.md#jobcategory) | yes |  | The category of the job. |
| `JobStatus` | [JobStatus](shapes-5.md#jobstatus) | yes |  | The current status of the job. |
| `JobSecondaryStatus` | [JobSecondaryStatus](shapes-5.md#jobsecondarystatus) | yes |  | The secondary status of the job, providing more granular information about the job's progress. Secondary statuses may change between releases. |
| `CreationTime` | timestamp | yes |  | The date and time that the job was created. |
| `LastModifiedTime` | timestamp | yes |  | The date and time that the job was last modified. |
| `EndTime` | timestamp | no |  | The date and time that the job ended. |

### JobType

- Kind: enum

| Value | Description |
|---|---|
| `TRAINING` |  |
| `INFERENCE` |  |
| `NOTEBOOK_KERNEL` |  |

### JoinSource

- Kind: enum

| Value | Description |
|---|---|
| `Input` |  |
| `None` |  |

### JupyterLabAppImageConfig

- Kind: structure
- The configuration for the file system and kernels in a SageMaker AI image running as a JupyterLab app. The `FileSystemConfig` object is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FileSystemConfig` | [FileSystemConfig](shapes-4.md#filesystemconfig) | no |  |  |
| `ContainerConfig` | [ContainerConfig](shapes-3.md#containerconfig) | no |  |  |

### KendraSettings

- Kind: structure
- The Amazon SageMaker Canvas application setting where you configure document querying.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [FeatureStatus](shapes-4.md#featurestatus) | no |  | Describes whether the document querying feature is enabled or disabled in the Canvas application. |

### KernelGatewayImageConfig

- Kind: structure
- The configuration for the file system and kernels in a SageMaker AI image running as a KernelGateway app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KernelSpecs` | list<[KernelSpec](shapes-5.md#kernelspec)> | yes | length 1..5 | The specification of the Jupyter kernels in the image. |
| `FileSystemConfig` | [FileSystemConfig](shapes-4.md#filesystemconfig) | no |  | The Amazon Elastic File System storage configuration for a SageMaker AI image. |

### KernelSpec

- Kind: structure
- The specification of a Jupyter kernel.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 0..1024 | The name of the Jupyter kernel in the image. This value is case sensitive. |
| `DisplayName` | string | no | length 0..1024 | The display name of the kernel. |

### LabelCounters

- Kind: structure
- Provides a breakdown of the number of objects labeled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TotalLabeled` | integer | no | range 0.. | The total number of objects labeled. |
| `HumanLabeled` | integer | no | range 0.. | The total number of objects labeled by a human worker. |
| `MachineLabeled` | integer | no | range 0.. | The total number of objects labeled by automated data labeling. |
| `FailedNonRetryableError` | integer | no | range 0.. | The total number of objects that could not be labeled due to an error. |
| `Unlabeled` | integer | no | range 0.. | The total number of objects not yet labeled. |

### LabelCountersForWorkteam

- Kind: structure
- Provides counts for human-labeled tasks in the labeling job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HumanLabeled` | integer | no | range 0.. | The total number of data objects labeled by a human worker. |
| `PendingHuman` | integer | no | range 0.. | The total number of data objects that need to be labeled by a human worker. |
| `Total` | integer | no | range 0.. | The total number of tasks in the labeling job. |

### LabelingJobDataAttributes

- Kind: structure
- Attributes of the data specified by the customer. Use these to describe the data to be labeled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ContentClassifiers` | list<[ContentClassifier](shapes-3.md#contentclassifier)> | no | length 0..256 | Declares that your content is free of personally identifiable information or adult content. SageMaker may restrict the Amazon Mechanical Turk workers that can view your task based on this information. |

### LabelingJobDataSource

- Kind: structure
- Provides information about the location of input data.<br>You must specify at least one of the following: `S3DataSource` or `SnsDataSource`.<br>Use `SnsDataSource` to specify an SNS input topic for a streaming labeling job. If you do not specify and SNS input topic ARN, Ground Truth will create a one-time labeling job.<br>Use `S3DataSource` to specify an input manifest file for both streaming and one-time labeling jobs. Adding an `S3DataSource` is optional if you use `SnsDataSource` to create a streaming labeling job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3DataSource` | [LabelingJobS3DataSource](shapes-5.md#labelingjobs3datasource) | no |  | The Amazon S3 location of the input data objects. |
| `SnsDataSource` | [LabelingJobSnsDataSource](shapes-5.md#labelingjobsnsdatasource) | no |  | An Amazon SNS data source used for streaming labeling jobs. To learn more, see [Send Data to a Streaming Labeling Job](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-streaming-labeling-job.html#sms-streaming-how-it-works-send-data). |

### LabelingJobForWorkteamSummary

- Kind: structure
- Provides summary information for a work team.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelingJobName` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the labeling job that the work team is assigned to. |
| `JobReferenceCode` | string | yes | length 1..; pattern `^.+$` | A unique identifier for a labeling job. You can use this to refer to a specific labeling job. |
| `WorkRequesterAccountId` | string | yes | length 12..12; pattern `^\d+$` | The Amazon Web Services account ID of the account used to start the labeling job. |
| `CreationTime` | timestamp | yes |  | The date and time that the labeling job was created. |
| `LabelCounters` | [LabelCountersForWorkteam](shapes-5.md#labelcountersforworkteam) | no |  | Provides information about the progress of a labeling job. |
| `NumberOfHumanWorkersPerDataObject` | integer | no | range 1..9 | The configured number of workers per data object. |

### LabelingJobInputConfig

- Kind: structure
- Input configuration information for a labeling job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DataSource` | [LabelingJobDataSource](shapes-5.md#labelingjobdatasource) | yes |  | The location of the input data. |
| `DataAttributes` | [LabelingJobDataAttributes](shapes-5.md#labelingjobdataattributes) | no |  | Attributes of the data specified by the customer. |

### LabelingJobOutput

- Kind: structure
- Specifies the location of the output produced by the labeling job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OutputDatasetS3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 bucket location of the manifest file for labeled data. |
| `FinalActiveLearningModelArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:model/` | The Amazon Resource Name (ARN) for the most recent SageMaker model trained as part of automated data labeling. |

### LabelingJobOutputConfig

- Kind: structure
- Output configuration information for a labeling job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `S3OutputPath` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 location to write output data. |
| `KmsKeyId` | string | no | length 0..2048; pattern `^[a-zA-Z0-9:/_-]*$` | The Amazon Web Services Key Management Service ID of the key used to encrypt the output data, if any.<br>If you provide your own KMS key ID, you must add the required permissions to your KMS key described in [Encrypt Output Data and Storage Volume with Amazon Web Services KMS](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-security-permission.html#sms-security-kms-permissions).<br>If you don't provide a KMS key ID, Amazon SageMaker uses the default Amazon Web Services KMS key for Amazon S3 for your role's account to encrypt your output data.<br>If you use a bucket policy with an `s3:PutObject` permission that only allows objects with server-side encryption, set the condition key of `s3:x-amz-server-side-encryption` to `"aws:kms"`. For more information, see [KMS-Managed Encryption Keys](https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingKMSEncryption.html) in the Amazon Simple Storage Service Developer Guide. |
| `SnsTopicArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sns:[a-z0-9\-]*:[0-9]{12}:[a-zA-Z0-9_.-]+$` | An Amazon Simple Notification Service (Amazon SNS) output topic ARN. Provide a `SnsTopicArn` if you want to do real time chaining to another streaming job and receive an Amazon SNS notifications each time a data object is submitted by a worker.<br>If you provide an `SnsTopicArn` in `OutputConfig`, when workers complete labeling tasks, Ground Truth will send labeling task output data to the SNS output topic you specify here.<br>To learn more, see [Receive Output Data from a Streaming Labeling Job](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-streaming-labeling-job.html#sms-streaming-how-it-works-output-data). |

### LabelingJobS3DataSource

- Kind: structure
- The Amazon S3 location of the input data objects.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ManifestS3Uri` | string | yes | length 0..1024; pattern `^(https\|s3)://([^/]+)/?(.*)$` | The Amazon S3 location of the manifest file that describes the input data objects.<br>The input manifest file referenced in `ManifestS3Uri` must contain one of the following keys: `source-ref` or `source`. The value of the keys are interpreted as follows:<br>- `source-ref`: The source of the object is the Amazon S3 object specified in the value. Use this value when the object is a binary object, such as an image.<br>- `source`: The source of the object is the value. Use this value when the object is a text value.<br>If you are a new user of Ground Truth, it is recommended you review [Use an Input Manifest File](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-input-data-input-manifest.html) in the Amazon SageMaker Developer Guide to learn how to create an input manifest file. |

### LabelingJobSnsDataSource

- Kind: structure
- An Amazon SNS data source used for streaming labeling jobs.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnsTopicArn` | string | yes | length 0..2048; pattern `^arn:aws[a-z\-]*:sns:[a-z0-9\-]*:[0-9]{12}:[a-zA-Z0-9_.-]+$` | The Amazon SNS input topic Amazon Resource Name (ARN). Specify the ARN of the input topic you will use to send new data objects to a streaming labeling job. |

### LabelingJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `Initializing` |  |
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Stopping` |  |
| `Stopped` |  |

### LabelingJobStoppingConditions

- Kind: structure
- A set of conditions for stopping a labeling job. If any of the conditions are met, the job is automatically stopped. You can use these conditions to control the cost of data labeling.<br>Note:<br>Labeling jobs fail after 30 days with an appropriate client error message.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MaxHumanLabeledObjectCount` | integer | no | range 1.. | The maximum number of objects that can be labeled by human workers. |
| `MaxPercentageOfInputDatasetLabeled` | integer | no | range 1..100 | The maximum number of input data objects that should be labeled. |

### LabelingJobSummary

- Kind: structure
- Provides summary information about a labeling job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LabelingJobName` | string | yes | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the labeling job. |
| `LabelingJobArn` | string | yes | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:labeling-job/` | The Amazon Resource Name (ARN) assigned to the labeling job when it was created. |
| `CreationTime` | timestamp | yes |  | The date and time that the job was created (timestamp). |
| `LastModifiedTime` | timestamp | yes |  | The date and time that the job was last modified (timestamp). |
| `LabelingJobStatus` | [LabelingJobStatus](shapes-5.md#labelingjobstatus) | yes |  | The current status of the labeling job. |
| `LabelCounters` | [LabelCounters](shapes-5.md#labelcounters) | yes |  | Counts showing the progress of the labeling job. |
| `WorkteamArn` | string | yes | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:workteam/` | The Amazon Resource Name (ARN) of the work team assigned to the job. |
| `PreHumanTaskLambdaArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:lambda:[a-z0-9\-]*:[0-9]{12}:function:` | The Amazon Resource Name (ARN) of a Lambda function. The function is run before each data object is sent to a worker. |
| `AnnotationConsolidationLambdaArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:lambda:[a-z0-9\-]*:[0-9]{12}:function:` | The Amazon Resource Name (ARN) of the Lambda function used to consolidate the annotations from individual workers into a label for a data object. For more information, see [Annotation Consolidation](https://docs.aws.amazon.com/sagemaker/latest/dg/sms-annotation-consolidation.html). |
| `FailureReason` | string | no | length 0..1024 | If the `LabelingJobStatus` field is `Failed`, this field contains a description of the error. |
| `LabelingJobOutput` | [LabelingJobOutput](shapes-5.md#labelingjoboutput) | no |  | The location of the output produced by the labeling job. |
| `InputConfig` | [LabelingJobInputConfig](shapes-5.md#labelingjobinputconfig) | no |  | Input configuration for the labeling job. |

### LastUpdateStatus

- Kind: structure
- A value that indicates whether the update was successful.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [LastUpdateStatusValue](shapes-5.md#lastupdatestatusvalue) | yes |  | A value that indicates whether the update was made successful. |
| `FailureReason` | string | no | length 0..1024 | If the update wasn't successful, indicates the reason why it failed. |

### LastUpdateStatusValue

- Kind: enum

| Value | Description |
|---|---|
| `Successful` |  |
| `Failed` |  |
| `InProgress` |  |

### LeaderboardCandidateConfig

- Kind: structure
- The configuration that identifies a leaderboard candidate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerModelConfig` | [LeaderboardCustomerModelConfig](shapes-5.md#leaderboardcustomermodelconfig) | no |  | The configuration of a candidate that is one of your models. |

### LeaderboardCandidateDimension

- Kind: structure
- A key-value pair that, together with the other fields of the customer model configuration, defines a leaderboard candidate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..64; pattern `^[A-Z][A-Z0-9_]*$` | The dimension key. |
| `Value` | string | yes | length 1..2048; pattern `^[^\|\s]+$` | The dimension value. The required format depends on the key. |

### LeaderboardCandidateEvaluationResult

- Kind: structure
- The metrics for one evaluation criterion from a candidate's most recent evaluation run, as returned by `ListCandidates`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CriterionName` | string | no | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-]{0,63}$` | The name of the evaluation criterion. |
| `Metrics` | map<string, double> | no | length 1..100 | The metric values for the criterion, as a map of metric name to value. |
| `SourceId` | string | no | length 1..256; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-]{0,255}$` | The identifier of the source run that produced the result, such as an MLflow run ID. |
| `RecordedAt` | timestamp | no |  | When the evaluation result was produced. |

### LeaderboardCandidateFilters

- Kind: structure
- Filters for `ListCandidates`. If you specify more than one filter, a candidate must match all of them.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DatasetArn` | string | no | length 8..2048; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:([0-9]{12}\|aws):hub-content/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}/DataSet/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}(/[0-9]{1,4}\.[0-9]{1,4}\.[0-9]{1,4})?\|s3://[a-z0-9][a-z0-9.\-]{1,61}[a-z0-9](/[^\s\p{Cc}\p{Cf}]*)?)$` | Returns only the candidates with this dataset. You can specify:<br>- The ARN of a SageMaker hub content document of type `DataSet`.<br>- The S3 URI of the dataset. |
| `EvalCriteriaArn` | string | no | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:([0-9]{12}\|aws):hub-content/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}/JsonDoc/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}(/[0-9]{1,4}\.[0-9]{1,4}\.[0-9]{1,4})?$` | Returns only the candidates with this evaluation criteria ARN, the ARN of a SageMaker hub content document of type `JsonDoc`. |

### LeaderboardCandidateProducer

- Kind: enum
- The source that produced an evaluation result.

| Value | Description |
|---|---|
| `MLFLOW` | The result was produced by MLflow. |
| `EXTERNAL` | The result was produced by a source other than MLflow. |

### LeaderboardCandidateSummary

- Kind: structure
- A candidate in a `ListCandidates` response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CandidateId` | string | no | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9\-]{0,63}$` | The ID of the candidate. |
| `DisplayName` | string | no | length 0..256; pattern `^[\p{L}\p{M}\p{Z}\p{S}\p{N}\p{P}]*$` | The display name of the candidate. |
| `Labels` | map<string, string> | no | length 0..50 | The labels of the candidate. |
| `CandidateConfig` | [LeaderboardCandidateConfig](shapes-5.md#leaderboardcandidateconfig) | no |  | The configuration that identifies the candidate. |
| `EvaluationResults` | list<[LeaderboardCandidateEvaluationResult](shapes-5.md#leaderboardcandidateevaluationresult)> | no | length 1..100 | For each evaluation criterion, the metrics from the candidate's most recent evaluation run. |

### LeaderboardCustomerModelConfig

- Kind: structure
- The configuration of a candidate that is one of your models. The values of `ModelRef`, `DatasetArn`, `EvalCriteriaArn`, `PromptTemplateArn`, and `Dimensions` together identify the candidate. If any of these values differ, the configurations are different candidates.<br>`Dimensions` supports the following keys. If you specify another key, `AddCandidate` returns a `ValidationException` error.<br>- `RAG_KNOWLEDGE_BASE_ARN` - The ARN of the Amazon Bedrock knowledge base used for retrieval, in the format `arn:partition:bedrock:region:account-id:knowledge-base/knowledge-base-id`. The partition is `aws`, `aws-cn`, or `aws-us-gov`, the account ID is 12 digits, and the knowledge base ID is 10 letters or digits. You can add a revision suffix, a colon followed by 12 lowercase hexadecimal characters.<br>- `RAG_NUMBER_OF_RESULTS` - The number of passages retrieved from the knowledge base, from 1 to 100, with no leading zeros. Required when you specify `RAG_KNOWLEDGE_BASE_ARN`. Specify the value even if it's the default.<br>- `RAG_PROMPT_TEMPLATE_ARN` - The versioned ARN of the Amazon Bedrock prompt used as the retrieval-augmented generation (RAG) prompt template, in the format `arn:partition:bedrock:region:account-id:prompt/prompt-id:version`. The prompt ID is 10 letters or digits, and the version number (1 to 5 digits) is required. This key is optional. If you don't specify it, the default RAG prompt template is used. Requires `RAG_KNOWLEDGE_BASE_ARN`.<br>- `RAG_KNOWLEDGE_BASE_LAST_MODIFIED_TIME` - When the knowledge base's settings or synced content last changed, as an RFC 3339 timestamp in UTC that ends in `Z`, such as `2026-11-20T18:30:00Z`. A fractional second can have 1 to 9 digits, without trailing zeros. Optional. Requires `RAG_KNOWLEDGE_BASE_ARN`.<br>- `PROMPT_TEMPLATE_ARN` - The ARN of the candidate's prompt template, from 20 to 2048 characters. This is the same as `PromptTemplateArn`. If you specify both, they must have the same value.<br>You must specify `RAG_KNOWLEDGE_BASE_ARN` and `RAG_NUMBER_OF_RESULTS` together. Each key can appear only once. Dimension values can't contain whitespace, control characters, format characters, or the `|` character.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ModelRef` | string | yes | length 1..2048; pattern `^\S{1,2048}$` | A reference to the model that was evaluated, such as the ARN of a SageMaker model package or a model identifier. |
| `DatasetArn` | string | no | length 8..2048; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:([0-9]{12}\|aws):hub-content/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}/DataSet/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}(/[0-9]{1,4}\.[0-9]{1,4}\.[0-9]{1,4})?\|s3://[a-z0-9][a-z0-9.\-]{1,61}[a-z0-9](/[^\s\p{Cc}\p{Cf}]*)?)$` | The dataset that the candidate was evaluated on. Optional. Specify the ARN of a SageMaker hub content `DataSet`, or the Amazon S3 URI of the dataset. |
| `EvalCriteriaArn` | string | yes | length 20..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:([0-9]{12}\|aws):hub-content/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}/JsonDoc/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}(/[0-9]{1,4}\.[0-9]{1,4}\.[0-9]{1,4})?$` | The ARN of the evaluation criteria that the candidate was evaluated with. Specify the ARN of a SageMaker hub content document of type `JsonDoc`, optionally with its version, for example `arn:aws:sagemaker:aa-example-3:111122223333:hub-content/my-hub/JsonDoc/my-criteria/1.0.0`. For content in a public hub, the account is `aws`. |
| `PromptTemplateArn` | string | no | length 20..2048; pattern `^(arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]+:([0-9]{12}\|aws):hub-content/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}/[a-zA-Z]+/[a-zA-Z0-9](-*[a-zA-Z0-9]){0,63}(/[0-9]{1,4}\.[0-9]{1,4}\.[0-9]{1,4})?\|arn:aws[a-z\-]*:bedrock:[a-z0-9\-]+:[0-9]{12}:prompt/[^\s\p{Cc}\p{Cf}]+)$` | The Amazon Resource Name (ARN) of the prompt template that you use with the model. Optional. Specify the ARN of a SageMaker hub content document or of an Amazon Bedrock prompt, such as a prompt version ARN. |
| `Dimensions` | list<[LeaderboardCandidateDimension](shapes-5.md#leaderboardcandidatedimension)> | no | length 0..50 | Additional key-value pairs that define the candidate, such as the retrieval-augmented generation (RAG) knowledge base, RAG prompt template, and RAG number of results. Dimensions are part of the candidate's identity: two candidates that differ only in their dimensions are distinct candidates. Each key can appear at most once. |

### LeaderboardEvaluationResult

- Kind: structure
- The result of evaluating a candidate against one evaluation criterion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CriterionName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-]{0,63}$` | The name of the evaluation criterion. |
| `Metrics` | map<string, double> | yes | length 1..100 | The metric values for the criterion, as a map of metric name to value. |
| `Producer` | [LeaderboardCandidateProducer](shapes-5.md#leaderboardcandidateproducer) | no |  | The source that produced the evaluation result. |
| `SourceId` | string | no | length 1..256; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-]{0,255}$` | The ID that the producer's system, such as MLflow, assigns to the evaluation run that produced the result. The ID must begin with a letter or number and can contain only letters, numbers, hyphens (-), and underscores (\_). |
| `SourceUrl` | string | no | length 1..2048; pattern `^https://([^/]+)/?(.*)$` | A URL where you can view the evaluation run that produced the result. The URL must begin with `https://`. |
| `References` | map<string, string> | no | length 0..20 | Key-value pairs that link the result to related resources. Keys can contain only Unicode letters, numbers, spaces, and the following characters: `_ . : / = + - @`. Values can't contain control characters or format characters. |
| `RecordedAt` | timestamp | yes |  | When the evaluation result was produced. `ListCandidates` uses this value to find the candidate's most recent evaluation run. |
| `IngestedAt` | timestamp | no |  | When SageMaker added the result to the leaderboard. SageMaker sets this value. If you specify it in `AddCandidate`, SageMaker ignores it. |

### LeaderboardRequiredMetric

- Kind: structure
- The metrics that candidates are expected to report for one evaluation criterion.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CriterionName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-]{0,63}$` | The name of the evaluation criterion. |
| `MetricNames` | list<string> | yes | length 1..100 | The names of the metrics for the criterion. |

### LeaderboardSortBy

- Kind: enum
- The field to sort leaderboard candidates by.

| Value | Description |
|---|---|
| `CREATION_TIME` | Sort by when the candidate was added to the leaderboard. |
| `METRIC` | Sort by the value of the metric in `SortMetric` from each candidate's most recent evaluation run. |

### LeaderboardSortMetric

- Kind: structure
- The metric to sort candidates by in `ListCandidates`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CriterionName` | string | yes | length 1..64; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-]{0,63}$` | The name of the evaluation criterion that reports the metric. |
| `MetricName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9][a-zA-Z0-9_\-/:.]{0,255}$` | The name of the metric. |

### LeaderboardSortOrder

- Kind: enum
- The order to sort leaderboard candidates in.

| Value | Description |
|---|---|
| `ASCENDING` | Ascending order. |
| `DESCENDING` | Descending order. |

### LeaderboardSummary

- Kind: structure
- A leaderboard in a `ListLeaderboards` response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 20..2048; pattern `^arn:(aws\|aws-cn\|aws-us-gov):sagemaker:[a-z0-9-]+:[0-9]{12}:leaderboard/[a-zA-Z0-9/_-]+$` | The Amazon Resource Name (ARN) of the leaderboard. |
| `Name` | string | no | length 1..63; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,62}$` | The name of the leaderboard. |
| `CreationTime` | timestamp | no |  | The time when the leaderboard was created. |
| `LastModifiedTime` | timestamp | no |  | The time when the leaderboard was last modified. |

### LeaderboardType

- Kind: enum
- The type of a leaderboard.

| Value | Description |
|---|---|
| `CUSTOMER_MODEL` | A leaderboard that ranks your own models. Each candidate has a `CustomerModelConfig`. |

### LifecycleManagement

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### LineageGroupSummary

- Kind: structure
- Lists a summary of the properties of a lineage group. A lineage group provides a group of shareable lineage entity resources.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LineageGroupArn` | string | no | length 0..256; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:lineage-group/` | The Amazon Resource Name (ARN) of the lineage group resource. |
| `LineageGroupName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The name or Amazon Resource Name (ARN) of the lineage group. |
| `DisplayName` | string | no | length 1..120; pattern `^[a-zA-Z0-9](-*[a-zA-Z0-9]){0,119}$` | The display name of the lineage group summary. |
| `CreationTime` | timestamp | no |  | The creation time of the lineage group summary. |
| `LastModifiedTime` | timestamp | no |  | The last modified time of the lineage group summary. |

### LineageMetadata

- Kind: structure
- The metadata that tracks relationships between ML artifacts, actions, and contexts.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ActionArns` | map<string, string> | no | length 0..5 | The Amazon Resource Name (ARN) of the lineage action. |
| `ArtifactArns` | map<string, string> | no | length 0..5 | The Amazon Resource Name (ARN) of the lineage artifact. |
| `ContextArns` | map<string, string> | no | length 0..5 | The Amazon Resource Name (ARN) of the lineage context. |
| `Associations` | list<[AssociationInfo](shapes-1.md#associationinfo)> | no | length 0..10 | The lineage associations. |

### LineageType

- Kind: enum

| Value | Description |
|---|---|
| `TrialComponent` |  |
| `Artifact` |  |
| `Context` |  |
| `Action` |  |

### ListAIBenchmarkJobsSortBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `Status` |  |

### ListAIRecommendationJobsSortBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `Status` |  |

### ListAIWorkloadConfigsSortBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |

### ListCompilationJobsSortBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `Status` |  |

### ListDeviceFleetsSortBy

- Kind: enum

| Value | Description |
|---|---|
| `NAME` |  |
| `CREATION_TIME` |  |
| `LAST_MODIFIED_TIME` |  |

### ListEdgeDeploymentPlansSortBy

- Kind: enum

| Value | Description |
|---|---|
| `NAME` |  |
| `DEVICE_FLEET_NAME` |  |
| `CREATION_TIME` |  |
| `LAST_MODIFIED_TIME` |  |

### ListEdgePackagingJobsSortBy

- Kind: enum

| Value | Description |
|---|---|
| `NAME` |  |
| `MODEL_NAME` |  |
| `CREATION_TIME` |  |
| `LAST_MODIFIED_TIME` |  |
| `STATUS` |  |

### ListInferenceRecommendationsJobsSortBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `Status` |  |

### ListLabelingJobsForWorkteamSortByOptions

- Kind: enum

| Value | Description |
|---|---|
| `CreationTime` |  |

### ListOptimizationJobsSortBy

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreationTime` |  |
| `Status` |  |

### ListWorkforcesSortByOptions

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreateDate` |  |

### ListWorkteamsSortByOptions

- Kind: enum

| Value | Description |
|---|---|
| `Name` |  |
| `CreateDate` |  |

### LoraConfig

- Kind: structure
- The Low-Rank Adaptation (LoRA) configuration for a training session, including the rank and alpha parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Rank` | integer | yes | range 1..256 | The rank of the Low-Rank Adaptation (LoRA) adapter matrices. |
| `Alpha` | integer | yes | range 1.. | The Low-Rank Adaptation (LoRA) scaling factor. |

### MIGProfileType

- Kind: enum

| Value | Description |
|---|---|
| `mig-1g.5gb` |  |
| `mig-1g.10gb` |  |
| `mig-1g.18gb` |  |
| `mig-1g.20gb` |  |
| `mig-1g.23gb` |  |
| `mig-1g.35gb` |  |
| `mig-1g.45gb` |  |
| `mig-1g.47gb` |  |
| `mig-2g.10gb` |  |
| `mig-2g.20gb` |  |
| `mig-2g.35gb` |  |
| `mig-2g.45gb` |  |
| `mig-2g.47gb` |  |
| `mig-3g.20gb` |  |
| `mig-3g.40gb` |  |
| `mig-3g.71gb` |  |
| `mig-3g.90gb` |  |
| `mig-3g.93gb` |  |
| `mig-4g.20gb` |  |
| `mig-4g.40gb` |  |
| `mig-4g.71gb` |  |
| `mig-4g.90gb` |  |
| `mig-4g.93gb` |  |
| `mig-7g.40gb` |  |
| `mig-7g.80gb` |  |
| `mig-7g.141gb` |  |
| `mig-7g.180gb` |  |
| `mig-7g.186gb` |  |

### MLflowConfiguration

- Kind: structure
- The MLflow configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MlflowResourceArn` | string | no | length 0..2048; pattern `^arn:aws[a-z\-]*:sagemaker:[a-z0-9\-]*:[0-9]{12}:mlflow-[a-zA-Z-]*/` | The Amazon Resource Name (ARN) of MLflow configuration resource. |
| `MlflowExperimentName` | string | no | length 1..256; pattern `.*` | The name of the MLflow configuration. |

### MaintenanceStatus

- Kind: enum

| Value | Description |
|---|---|
| `MaintenanceInProgress` |  |
| `MaintenanceComplete` |  |
| `MaintenanceFailed` |  |

### ManagedConfiguration

- Kind: structure
- The managed configuration of a model package group.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ManagedStorageType` | [ManagedStorageType](shapes-5.md#managedstoragetype) | no |  | The storage type of the model package. |

### ManagedInstanceScalingScaleInStrategy

- Kind: enum

| Value | Description |
|---|---|
| `IDLE_RELEASE` |  |
| `CONSOLIDATION` |  |

### ManagedInstanceScalingStatus

- Kind: enum

| Value | Description |
|---|---|
| `ENABLED` |  |
| `DISABLED` |  |

### ManagedStorageType

- Kind: enum

| Value | Description |
|---|---|
| `Restricted` |  |

### MetadataProperties

- Kind: structure
- Metadata properties of the tracking entity, trial, or trial component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CommitId` | string | no | length 0..1024; pattern `.*` | The commit ID. |
| `Repository` | string | no | length 0..1024; pattern `.*` | The repository. |
| `GeneratedBy` | string | no | length 0..1024; pattern `.*` | The entity this entity was generated by. |
| `ProjectId` | string | no | length 0..1024; pattern `.*` | The project ID. |

### MetricData

- Kind: structure
- The name, value, and date and time of a metric that was emitted to Amazon CloudWatch.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MetricName` | string | no | length 1..255; pattern `^.+$` | The name of the metric. |
| `Value` | float | no |  | The value of the metric. |
| `Timestamp` | timestamp | no |  | The date and time that the algorithm emitted the metric. |

### MetricDefinition

- Kind: structure
- Specifies a metric that the training algorithm writes to `stderr` or `stdout`. You can view these logs to understand how your training job performs and check for any errors encountered during training. SageMaker hyperparameter tuning captures all defined metrics. Specify one of the defined metrics to use as an objective metric using the [TuningObjective](https://docs.aws.amazon.com/sagemaker/latest/APIReference/API_HyperParameterTrainingJobDefinition.html#sagemaker-Type-HyperParameterTrainingJobDefinition-TuningObjective) parameter in the `HyperParameterTrainingJobDefinition` API to evaluate job performance during hyperparameter tuning.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^.+$` | The name of the metric. |
| `Regex` | string | yes | length 1..500; pattern `^.+$` | A regular expression that searches the output of a training job and gets the value of the metric. For more information about using regular expressions to define metrics, see [Defining metrics and environment variables](https://docs.aws.amazon.com/sagemaker/latest/dg/automatic-model-tuning-define-metrics-variables.html). |

### MetricPublishFrequencyInSeconds

- Kind: intEnum

| Value | Description |
|---|---|
| `10` | Metrics publishing at 10 seconds frequency |
| `30` | Metrics publishing at 30 seconds frequency |
| `60` | Metrics publishing at 60 seconds frequency |
| `120` | Metrics publishing at 120 seconds frequency |
| `180` | Metrics publishing at 180 seconds frequency |
| `240` | Metrics publishing at 240 seconds frequency |
| `300` | Metrics publishing at 300 seconds frequency |

### MetricSetSource

- Kind: enum

| Value | Description |
|---|---|
| `Train` |  |
| `Validation` |  |
| `Test` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/2db75858fb106a3570a7f936172e785c7b2f12c1/models/sagemaker/service/2017-07-24/sagemaker-2017-07-24.json (api-models-aws commit `2db75858fb106a3570a7f936172e785c7b2f12c1`, 2026-12-23).

## Related

- [README](README.md)
