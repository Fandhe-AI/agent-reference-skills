---
source: https://ml.googleapis.com/$discovery/rest?version=v1
---

# AI Platform Training & Prediction API message schemas (ml)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/ml/`.

### `GoogleApi__HttpBody`

- Message that represents an arbitrary HTTP body. It should only be used for payload formats that can't be represented as JSON, such as raw binary or an HTML page. This message can be used both in streaming and non-streaming API methods in the request as well as the response. It can be used as a top-level request field, which is convenient if one wants to extract parameters from either the URL or HTTP template into the request fields and also want access to the raw HTTP body. Example: message GetResourceRequest { // A unique request id. string request_id = 1; // The raw HTTP body is bound to this field. google.api.HttpBody http_body = 2; } service ResourceService { rpc GetResource(GetResourceRequest) returns (google.api.HttpBody); rpc UpdateResource(google.api.HttpBody) returns (google.protobuf.Empty); } Example with streaming methods: service CaldavService { rpc GetCalendar(stream google.api.HttpBody) returns (stream google.api.HttpBody); rpc UpdateCalendar(stream google.api.HttpBody) returns (stream google.api.HttpBody); } Use of this type only changes how the request and response bodies are handled, all other features will continue to work unchanged.
- Version: v1

### `GoogleCloudMlV1_AutomatedStoppingConfig_DecayCurveAutomatedStoppingConfig`

- Version: v1

### `GoogleCloudMlV1_AutomatedStoppingConfig_MedianAutomatedStoppingConfig`

- The median automated stopping rule stops a pending trial if the trial's best objective_value is strictly below the median 'performance' of all completed trials reported up to the trial's last measurement. Currently, 'performance' refers to the running average of the objective values reported by the trial in each measurement.
- Version: v1

### `GoogleCloudMlV1_HyperparameterOutput_HyperparameterMetric`

- An observed value of a metric.
- Version: v1

### `GoogleCloudMlV1_Measurement_Metric`

- A message representing a metric in the measurement.
- Version: v1

### `GoogleCloudMlV1_StudyConfigParameterSpec_CategoricalValueSpec`

- Version: v1

### `GoogleCloudMlV1_StudyConfigParameterSpec_DiscreteValueSpec`

- Version: v1

### `GoogleCloudMlV1_StudyConfigParameterSpec_DoubleValueSpec`

- Version: v1

### `GoogleCloudMlV1_StudyConfigParameterSpec_IntegerValueSpec`

- Version: v1

### `GoogleCloudMlV1_StudyConfigParameterSpec_MatchingParentCategoricalValueSpec`

- Represents the spec to match categorical values from parent parameter.
- Version: v1

### `GoogleCloudMlV1_StudyConfigParameterSpec_MatchingParentDiscreteValueSpec`

- Represents the spec to match discrete values from parent parameter.
- Version: v1

### `GoogleCloudMlV1_StudyConfigParameterSpec_MatchingParentIntValueSpec`

- Represents the spec to match integer values from parent parameter.
- Version: v1

### `GoogleCloudMlV1_StudyConfig_MetricSpec`

- Represents a metric to optimize.
- Version: v1

### `GoogleCloudMlV1_StudyConfig_ParameterSpec`

- Represents a single parameter to optimize.
- Version: v1

### `GoogleCloudMlV1_Trial_Parameter`

- A message representing a parameter to be tuned. Contains the name of the parameter and the suggested value to use for this trial.
- Version: v1

### `GoogleCloudMlV1__AcceleratorConfig`

- Represents a hardware accelerator request config. Note that the AcceleratorConfig can be used in both Jobs and Versions. Learn more about accelerators for training and accelerators for online prediction.
- Version: v1

### `GoogleCloudMlV1__AddTrialMeasurementRequest`

- The request message for the AddTrialMeasurement service method.
- Version: v1

### `GoogleCloudMlV1__AutoScaling`

- Options for automatically scaling a model.
- Version: v1

### `GoogleCloudMlV1__AutomatedStoppingConfig`

- Configuration for Automated Early Stopping of Trials. If no implementation_config is set, automated early stopping will not be run.
- Version: v1

### `GoogleCloudMlV1__BuiltInAlgorithmOutput`

- Represents output related to a built-in algorithm Job.
- Version: v1

### `GoogleCloudMlV1__CancelJobRequest`

- Request message for the CancelJob method.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudMlV1__Capability`

- Version: v1

### `GoogleCloudMlV1__CheckTrialEarlyStoppingStateMetatdata`

- This message will be placed in the metadata field of a google.longrunning.Operation associated with a CheckTrialEarlyStoppingState request.
- Version: v1

### `GoogleCloudMlV1__CheckTrialEarlyStoppingStateRequest`

- The request message for the CheckTrialEarlyStoppingState service method.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudMlV1__CheckTrialEarlyStoppingStateResponse`

- The message will be placed in the response field of a completed google.longrunning.Operation associated with a CheckTrialEarlyStoppingState request.
- Version: v1

### `GoogleCloudMlV1__CompleteTrialRequest`

- The request message for the CompleteTrial service method.
- Version: v1

### `GoogleCloudMlV1__Config`

- Version: v1

### `GoogleCloudMlV1__ContainerPort`

- Represents a network port in a single container. This message is a subset of the Kubernetes ContainerPort v1 core specification (https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.18/#containerport-v1-core).
- Version: v1

### `GoogleCloudMlV1__ContainerSpec`

- Specification of a custom container for serving predictions. This message is a subset of the Kubernetes Container v1 core specification (https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.18/#container-v1-core).
- Version: v1

### `GoogleCloudMlV1__DiskConfig`

- Represents the config of disk options.
- Version: v1

### `GoogleCloudMlV1__EncryptionConfig`

- Represents a custom encryption key configuration that can be applied to a resource.
- Version: v1

### `GoogleCloudMlV1__EnvVar`

- Represents an environment variable to be made available in a container. This message is a subset of the Kubernetes EnvVar v1 core specification (https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.18/#envvar-v1-core).
- Version: v1

### `GoogleCloudMlV1__ExplainRequest`

- Request for explanations to be issued against a trained model.
- Version: v1

### `GoogleCloudMlV1__ExplanationConfig`

- Message holding configuration options for explaining model predictions. There are three feature attribution methods supported for TensorFlow models: integrated gradients, sampled Shapley, and XRAI. Learn more about feature attributions.
- Version: v1

### `GoogleCloudMlV1__GetConfigResponse`

- Returns service account information associated with a project.
- Version: v1

### `GoogleCloudMlV1__HyperparameterOutput`

- Represents the result of a single hyperparameter tuning trial from a training job. The TrainingOutput object that is returned on successful completion of a training job with hyperparameter tuning includes a list of HyperparameterOutput objects, one for each successful trial.
- Version: v1

### `GoogleCloudMlV1__HyperparameterSpec`

- Represents a set of hyperparameters to optimize.
- Version: v1

### `GoogleCloudMlV1__IntegratedGradientsAttribution`

- Attributes credit by computing the Aumann-Shapley value taking advantage of the model's fully differentiable structure. Refer to this paper for more details: https://arxiv.org/abs/1703.01365
- Version: v1

### `GoogleCloudMlV1__Job`

- Represents a training or prediction job.
- Version: v1

### `GoogleCloudMlV1__ListJobsResponse`

- Response message for the ListJobs method.
- Version: v1

### `GoogleCloudMlV1__ListLocationsResponse`

- Version: v1

### `GoogleCloudMlV1__ListModelsResponse`

- Response message for the ListModels method.
- Version: v1

### `GoogleCloudMlV1__ListOptimalTrialsRequest`

- The request message for the ListTrials service method.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudMlV1__ListOptimalTrialsResponse`

- The response message for the ListOptimalTrials method.
- Version: v1

### `GoogleCloudMlV1__ListStudiesResponse`

- Version: v1

### `GoogleCloudMlV1__ListTrialsResponse`

- The response message for the ListTrials method.
- Version: v1

### `GoogleCloudMlV1__ListVersionsResponse`

- Response message for the ListVersions method.
- Version: v1

### `GoogleCloudMlV1__Location`

- Version: v1

### `GoogleCloudMlV1__ManualScaling`

- Options for manually scaling a model.
- Version: v1

### `GoogleCloudMlV1__Measurement`

- A message representing a measurement.
- Version: v1

### `GoogleCloudMlV1__MetricSpec`

- MetricSpec contains the specifications to use to calculate the desired nodes count when autoscaling is enabled.
- Version: v1

### `GoogleCloudMlV1__Model`

- Represents a machine learning solution. A model can have multiple versions, each of which is a deployed, trained model ready to receive prediction requests. The model itself is just a container.
- Version: v1

### `GoogleCloudMlV1__OperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1

### `GoogleCloudMlV1__ParameterSpec`

- Represents a single hyperparameter to optimize.
- Version: v1

### `GoogleCloudMlV1__PredictRequest`

- Request for predictions to be issued against a trained model.
- Version: v1

### `GoogleCloudMlV1__PredictionInput`

- Represents input parameters for a prediction job.
- Version: v1

### `GoogleCloudMlV1__PredictionOutput`

- Represents results of a prediction job.
- Version: v1

### `GoogleCloudMlV1__ReplicaConfig`

- Represents the configuration for a replica in a cluster.
- Version: v1

### `GoogleCloudMlV1__RequestLoggingConfig`

- Configuration for logging request-response pairs to a BigQuery table. Online prediction requests to a model version and the responses to these requests are converted to raw strings and saved to the specified BigQuery table. Logging is constrained by BigQuery quotas and limits. If your project exceeds BigQuery quotas or limits, AI Platform Prediction does not log request-response pairs, but it continues to serve predictions. If you are using continuous evaluation, you do not need to specify this configuration manually. Setting up continuous evaluation automatically enables logging of request-response pairs.
- Version: v1

### `GoogleCloudMlV1__RouteMap`

- Specifies HTTP paths served by a custom container. AI Platform Prediction sends requests to these paths on the container; the custom container must run an HTTP server that responds to these requests with appropriate responses. Read Custom container requirements for details on how to create your container image to meet these requirements.
- Version: v1

### `GoogleCloudMlV1__SampledShapleyAttribution`

- An attribution method that approximates Shapley values for features that contribute to the label being predicted. A sampling strategy is used to approximate the value rather than considering all subsets of features.
- Version: v1

### `GoogleCloudMlV1__Scheduling`

- All parameters related to scheduling of training jobs.
- Version: v1

### `GoogleCloudMlV1__SetDefaultVersionRequest`

- Request message for the SetDefaultVersion request.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudMlV1__StopTrialRequest`

- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudMlV1__Study`

- A message representing a Study.
- Version: v1

### `GoogleCloudMlV1__StudyConfig`

- Represents configuration of a study.
- Version: v1

### `GoogleCloudMlV1__SuggestTrialsMetadata`

- Metadata field of a google.longrunning.Operation associated with a SuggestTrialsRequest.
- Version: v1

### `GoogleCloudMlV1__SuggestTrialsRequest`

- The request message for the SuggestTrial service method.
- Version: v1

### `GoogleCloudMlV1__SuggestTrialsResponse`

- This message will be placed in the response field of a completed google.longrunning.Operation associated with a SuggestTrials request.
- Version: v1

### `GoogleCloudMlV1__TrainingInput`

- Represents input parameters for a training job. When using the gcloud command to submit your training job, you can specify the input parameters as command-line arguments and/or in a YAML configuration file referenced from the --config command-line argument. For details, see the guide to submitting a training job.
- Version: v1

### `GoogleCloudMlV1__TrainingOutput`

- Represents results of a training job. Output only.
- Version: v1

### `GoogleCloudMlV1__Trial`

- A message representing a trial.
- Version: v1

### `GoogleCloudMlV1__Version`

- Represents a version of the model. Each version is a trained model deployed in the cloud, ready to handle prediction requests. A model can have multiple versions. You can get information about all of the versions of a given model by calling projects.models.versions.list.
- Version: v1

### `GoogleCloudMlV1__XraiAttribution`

- Attributes credit by computing the XRAI taking advantage of the model's fully differentiable structure. Refer to this paper for more details: https://arxiv.org/abs/1906.02825 Currently only implemented for models with natural image inputs.
- Version: v1

### `GoogleIamV1__AuditConfig`

- Specifies the audit configuration for a service. The configuration determines which permission types are logged, and what identities, if any, are exempted from logging. An AuditConfig must have one or more AuditLogConfigs. If there are AuditConfigs for both `allServices` and a specific service, the union of the two AuditConfigs is used for that service: the log_types specified in each AuditConfig are enabled, and the exempted_members in each AuditLogConfig are exempted. The `Policy` example of this description is shown below with the REST JSON field names. For sampleservice, this policy enables DATA_READ, DATA_WRITE and ADMIN_READ logging. It also exempts `jose@example.com` from DATA_READ logging, and `aliya@example.com` from DATA_WRITE logging.
- Version: v1

Adapted (not in the official docs): the `Policy` example of the Discovery `AuditConfig` description, with the proto field names `audit_configs`, `audit_log_configs`, `log_type` and `exempted_members` written as the REST JSON names `auditConfigs`, `auditLogConfigs`, `logType` and `exemptedMembers` (see Notes).

```json
{
  "auditConfigs": [
    {
      "service": "allServices",
      "auditLogConfigs": [
        {
          "logType": "DATA_READ",
          "exemptedMembers": [
            "user:jose@example.com"
          ]
        },
        {
          "logType": "DATA_WRITE"
        },
        {
          "logType": "ADMIN_READ"
        }
      ]
    },
    {
      "service": "sampleservice.googleapis.com",
      "auditLogConfigs": [
        {
          "logType": "DATA_READ"
        },
        {
          "logType": "DATA_WRITE",
          "exemptedMembers": [
            "user:aliya@example.com"
          ]
        }
      ]
    }
  ]
}
```

### `GoogleIamV1__AuditLogConfig`

- Provides the configuration for logging a type of permissions. Example (two `AuditLogConfig` values, the elements of `auditLogConfigs` in an `AuditConfig`, with REST JSON field names; example corrected, see Notes): `{ "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }` and `{ "logType": "DATA_WRITE" }`. This enables 'DATA_READ' and 'DATA_WRITE' logging, while exempting jose@example.com from DATA_READ logging.
- Version: v1

### `GoogleIamV1__Binding`

- Associates `members`, or principals, with a `role`.
- Version: v1

### `GoogleIamV1__Policy`

- An Identity and Access Management (IAM) policy, which specifies access controls for Google Cloud resources. A `Policy` is a collection of `bindings`. A `binding` binds one or more `members`, or principals, to a single `role`. Principals can be user accounts, service accounts, Google groups, and domains (such as G Suite). A `role` is a named list of permissions; each `role` can be an IAM predefined role or a user-created custom role. For some types of Google Cloud resources, a `binding` can also specify a `condition`, which is a logical expression that allows access to a resource only if the expression evaluates to `true`. A condition can add constraints based on attributes of the request, the resource, or both. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). The JSON and YAML examples of this description are shown below. For a description of IAM and its features, see the IAM documentation (https://cloud.google.com/iam/docs/).
- Version: v1

Adapted (not in the official docs): the JSON example of the Discovery `Policy` description, quoted as a JSON block; only the trailing comma after the `condition.expression` value is removed, so that the block is valid JSON, and the `domain:google.com` member is written as `domain:example.com` (see Notes).

```json
{
  "bindings": [
    {
      "role": "roles/resourcemanager.organizationAdmin",
      "members": [
        "user:mike@example.com",
        "group:admins@example.com",
        "domain:example.com",
        "serviceAccount:my-project-id@appspot.gserviceaccount.com"
      ]
    },
    {
      "role": "roles/resourcemanager.organizationViewer",
      "members": [
        "user:eve@example.com"
      ],
      "condition": {
        "title": "expirable access",
        "description": "Does not grant access after Sep 2020",
        "expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')"
      }
    }
  ],
  "etag": "BwWWja0YfJA=",
  "version": 3
}
```

Adapted (not in the official docs): the YAML example of the description, with line breaks and indentation restored from the source proto and the `domain:google.com` member written as `domain:example.com` (see Notes).

```yaml
bindings:
- members:
  - user:mike@example.com
  - group:admins@example.com
  - domain:example.com
  - serviceAccount:my-project-id@appspot.gserviceaccount.com
  role: roles/resourcemanager.organizationAdmin
- members:
  - user:eve@example.com
  role: roles/resourcemanager.organizationViewer
  condition:
    title: expirable access
    description: Does not grant access after Sep 2020
    expression: request.time < timestamp('2020-10-01T00:00:00.000Z')
etag: BwWWja0YfJA=
version: 3
```

### `GoogleIamV1__SetIamPolicyRequest`

- Request message for `SetIamPolicy` method.
- Version: v1

### `GoogleIamV1__TestIamPermissionsRequest`

- Request message for `TestIamPermissions` method.
- Version: v1

### `GoogleIamV1__TestIamPermissionsResponse`

- Response message for `TestIamPermissions` method.
- Version: v1

### `GoogleLongrunning__ListOperationsResponse`

- The response message for Operations.ListOperations.
- Version: v1

### `GoogleLongrunning__Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1

### `GoogleProtobuf__Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleRpc__Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1

### `GoogleType__Expr`

- Represents a textual expression in the Common Expression Language (CEL) syntax. CEL is a C-like expression language. The syntax and semantics of CEL are documented at https://github.com/google/cel-spec. Example (Comparison): title: "Summary size limit" description: "Determines if a summary is less than 100 chars" expression: "document.summary.size() < 100" Example (Equality): title: "Requestor is owner" description: "Determines if requestor is the document owner" expression: "document.owner == request.auth.claims.email" Example (Logic): title: "Public documents" description: "Determine whether the document should be publicly visible" expression: "document.type != 'private' && document.type != 'internal'" Example (Data Manipulation): title: "Notification string" description: "Create a notification string with a timestamp." expression: "'New message received at ' + string(document.create_time)" The exact variables and functions that may be referenced within an expression are determined by the service that evaluates it. See the service documentation for additional information.
- Version: v1

### Shape of `GoogleApi__HttpBody`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "contentType": "string",
  "data": "string (byte)",
  "extensions": "array<map<string, any>>"
}
```

### Example `GoogleApi__HttpBody` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "contentType": "",
  "data": "",
  "extensions": []
}
```

## Options / Props

### `GoogleApi__HttpBody` fields

| Field | Type | Description |
|---|---|---|
| `contentType` | string | The HTTP Content-Type header value specifying the content type of the body. |
| `data` | string (byte) | The HTTP request/response body as raw binary. |
| `extensions` | `array<map<string, any>>` | Application specific response metadata. Must be set in the first response for streaming APIs. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `GoogleCloudMlV1_AutomatedStoppingConfig_DecayCurveAutomatedStoppingConfig` fields

| Field | Type | Description |
|---|---|---|
| `useElapsedTime` | boolean | If true, measurement.elapsed_time is used as the x-axis of each Trials Decay Curve. Otherwise, Measurement.steps will be used as the x-axis. |

### `GoogleCloudMlV1_AutomatedStoppingConfig_MedianAutomatedStoppingConfig` fields

| Field | Type | Description |
|---|---|---|
| `useElapsedTime` | boolean | If true, the median automated stopping rule applies to measurement.use_elapsed_time, which means the elapsed_time field of the current trial's latest measurement is used to compute the median objective value for each completed trial. |

### `GoogleCloudMlV1_HyperparameterOutput_HyperparameterMetric` fields

| Field | Type | Description |
|---|---|---|
| `objectiveValue` | number (double) | The objective value at this training step. |
| `trainingStep` | string (int64) | The global training step for this metric. |

### `GoogleCloudMlV1_Measurement_Metric` fields

| Field | Type | Description |
|---|---|---|
| `metric` | string | Required. Metric name. |
| `value` | number (double) | Required. The value for this metric. |

### `GoogleCloudMlV1_StudyConfigParameterSpec_CategoricalValueSpec` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string>` | Must be specified if type is `CATEGORICAL`. The list of possible categories. |

### `GoogleCloudMlV1_StudyConfigParameterSpec_DiscreteValueSpec` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<number (double)>` | Must be specified if type is `DISCRETE`. A list of feasible points. The list should be in strictly increasing order. For instance, this parameter might have possible settings of 1.5, 2.5, and 4.0. This list should not contain more than 1,000 values. |

### `GoogleCloudMlV1_StudyConfigParameterSpec_DoubleValueSpec` fields

| Field | Type | Description |
|---|---|---|
| `maxValue` | number (double) | Must be specified if type is `DOUBLE`. Maximum value of the parameter. |
| `minValue` | number (double) | Must be specified if type is `DOUBLE`. Minimum value of the parameter. |

### `GoogleCloudMlV1_StudyConfigParameterSpec_IntegerValueSpec` fields

| Field | Type | Description |
|---|---|---|
| `maxValue` | string (int64) | Must be specified if type is `INTEGER`. Maximum value of the parameter. |
| `minValue` | string (int64) | Must be specified if type is `INTEGER`. Minimum value of the parameter. |

### `GoogleCloudMlV1_StudyConfigParameterSpec_MatchingParentCategoricalValueSpec` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string>` | Matches values of the parent parameter with type 'CATEGORICAL'. All values must exist in `categorical_value_spec` of parent parameter. |

### `GoogleCloudMlV1_StudyConfigParameterSpec_MatchingParentDiscreteValueSpec` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<number (double)>` | Matches values of the parent parameter with type 'DISCRETE'. All values must exist in `discrete_value_spec` of parent parameter. |

### `GoogleCloudMlV1_StudyConfigParameterSpec_MatchingParentIntValueSpec` fields

| Field | Type | Description |
|---|---|---|
| `values` | `array<string (int64)>` | Matches values of the parent parameter with type 'INTEGER'. All values must lie in `integer_value_spec` of parent parameter. |

### `GoogleCloudMlV1_StudyConfig_MetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `goal` | string enum | Required. The optimization goal of the metric. Values: `GOAL_TYPE_UNSPECIFIED`, `MAXIMIZE`, `MINIMIZE`. |
| `metric` | string | Required. The name of the metric. |

### `GoogleCloudMlV1_StudyConfig_ParameterSpec` fields

| Field | Type | Description |
|---|---|---|
| `categoricalValueSpec` | GoogleCloudMlV1_StudyConfigParameterSpec_CategoricalValueSpec | The value spec for a 'CATEGORICAL' parameter. |
| `childParameterSpecs` | `array<GoogleCloudMlV1_StudyConfig_ParameterSpec>` | A child node is active if the parameter's value matches the child node's matching_parent_values. If two items in child_parameter_specs have the same name, they must have disjoint matching_parent_values. |
| `discreteValueSpec` | GoogleCloudMlV1_StudyConfigParameterSpec_DiscreteValueSpec | The value spec for a 'DISCRETE' parameter. |
| `doubleValueSpec` | GoogleCloudMlV1_StudyConfigParameterSpec_DoubleValueSpec | The value spec for a 'DOUBLE' parameter. |
| `integerValueSpec` | GoogleCloudMlV1_StudyConfigParameterSpec_IntegerValueSpec | The value spec for an 'INTEGER' parameter. |
| `parameter` | string | Required. The parameter name must be unique amongst all ParameterSpecs. |
| `parentCategoricalValues` | GoogleCloudMlV1_StudyConfigParameterSpec_MatchingParentCategoricalValueSpec | — |
| `parentDiscreteValues` | GoogleCloudMlV1_StudyConfigParameterSpec_MatchingParentDiscreteValueSpec | — |
| `parentIntValues` | GoogleCloudMlV1_StudyConfigParameterSpec_MatchingParentIntValueSpec | — |
| `scaleType` | string enum | How the parameter should be scaled. Leave unset for categorical parameters. Values: `SCALE_TYPE_UNSPECIFIED`, `UNIT_LINEAR_SCALE`, `UNIT_LOG_SCALE`, `UNIT_REVERSE_LOG_SCALE`. |
| `type` | string enum | Required. The type of the parameter. Values: `PARAMETER_TYPE_UNSPECIFIED`, `DOUBLE`, `INTEGER`, `CATEGORICAL`, `DISCRETE`. |

### `GoogleCloudMlV1_Trial_Parameter` fields

| Field | Type | Description |
|---|---|---|
| `floatValue` | number (double) | Must be set if ParameterType is DOUBLE or DISCRETE. |
| `intValue` | string (int64) | Must be set if ParameterType is INTEGER |
| `parameter` | string | The name of the parameter. |
| `stringValue` | string | Must be set if ParameterTypeis CATEGORICAL |

### `GoogleCloudMlV1__AcceleratorConfig` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | The number of accelerators to attach to each machine running the job. |
| `type` | string enum | The type of accelerator to use. Values: `ACCELERATOR_TYPE_UNSPECIFIED`, `NVIDIA_TESLA_K80`, `NVIDIA_TESLA_P100`, `NVIDIA_TESLA_V100`, `NVIDIA_TESLA_P4`, `NVIDIA_TESLA_T4`, `NVIDIA_TESLA_A100`, `TPU_V2`, `TPU_V3`, `TPU_V2_POD`, `TPU_V3_POD`, `TPU_V4_POD`. |

### `GoogleCloudMlV1__AddTrialMeasurementRequest` fields

| Field | Type | Description |
|---|---|---|
| `measurement` | GoogleCloudMlV1__Measurement | Required. The measurement to be added to a trial. |

### `GoogleCloudMlV1__AutoScaling` fields

| Field | Type | Description |
|---|---|---|
| `maxNodes` | integer (int32) | The maximum number of nodes to scale this model under load. The actual value will depend on resource quota and availability. |
| `metrics` | `array<GoogleCloudMlV1__MetricSpec>` | MetricSpec contains the specifications to use to calculate the desired nodes count. |
| `minNodes` | integer (int32) | Optional. The minimum number of nodes to allocate for this model. These nodes are always up, starting from the time the model is deployed. Therefore, the cost of operating this model will be at least `rate` \* `min_nodes` \* number of hours since last billing cycle, where `rate` is the cost per node-hour as documented in the pricing guide, even if no predictions are performed. There is additional cost for each prediction performed. Unlike manual scaling, if the load gets too heavy for the nodes that are up, the service will automatically add nodes to handle the increased load as well as scale back as traffic drops, always maintaining at least `min_nodes`. You will be charged for the time in which additional nodes are used. If `min_nodes` is not specified and AutoScaling is used with a legacy (MLS1) machine type, `min_nodes` defaults to 0, in which case, when traffic to a model stops (and after a cool-down period), nodes will be shut down and no charges will be incurred until traffic to the model resumes. If `min_nodes` is not specified and AutoScaling is used with a Compute Engine (N1) machine type, `min_nodes` defaults to 1. `min_nodes` must be at least 1 for use with a Compute Engine machine type. You can set `min_nodes` when creating the model version, and you can also update `min_nodes` for an existing version: update_body.json: { 'autoScaling': { 'minNodes': 5 } } HTTP request: PATCH https://ml.googleapis.com/v1/{name=projects/\*/models/\*/versions/\*}?update_mask=autoScaling.minNodes -d @./update_body.json |

### `GoogleCloudMlV1__AutomatedStoppingConfig` fields

| Field | Type | Description |
|---|---|---|
| `decayCurveStoppingConfig` | GoogleCloudMlV1_AutomatedStoppingConfig_DecayCurveAutomatedStoppingConfig | — |
| `medianAutomatedStoppingConfig` | GoogleCloudMlV1_AutomatedStoppingConfig_MedianAutomatedStoppingConfig | — |

### `GoogleCloudMlV1__BuiltInAlgorithmOutput` fields

| Field | Type | Description |
|---|---|---|
| `framework` | string | Framework on which the built-in algorithm was trained. |
| `modelPath` | string | The Cloud Storage path to the `model/` directory where the training job saves the trained model. Only set for successful jobs that don't use hyperparameter tuning. |
| `pythonVersion` | string | Python version on which the built-in algorithm was trained. |
| `runtimeVersion` | string | AI Platform runtime version on which the built-in algorithm was trained. |

### `GoogleCloudMlV1__Capability` fields

| Field | Type | Description |
|---|---|---|
| `availableAccelerators` | `array<string enum>` | Available accelerators for the capability. Values: `ACCELERATOR_TYPE_UNSPECIFIED`, `NVIDIA_TESLA_K80`, `NVIDIA_TESLA_P100`, `NVIDIA_TESLA_V100`, `NVIDIA_TESLA_P4`, `NVIDIA_TESLA_T4`, `NVIDIA_TESLA_A100`, `TPU_V2`, `TPU_V3`, `TPU_V2_POD`, `TPU_V3_POD`, `TPU_V4_POD`. |
| `type` | string enum | — Values: `TYPE_UNSPECIFIED`, `TRAINING`, `BATCH_PREDICTION`, `ONLINE_PREDICTION`. |

### `GoogleCloudMlV1__CheckTrialEarlyStoppingStateMetatdata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time at which the operation was submitted. |
| `study` | string | The name of the study that the trial belongs to. |
| `trial` | string | The trial name. |

### `GoogleCloudMlV1__CheckTrialEarlyStoppingStateResponse` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | The time at which operation processing completed. |
| `shouldStop` | boolean | True if the Trial should stop. |
| `startTime` | string (google-datetime) | The time at which the operation was started. |

### `GoogleCloudMlV1__CompleteTrialRequest` fields

| Field | Type | Description |
|---|---|---|
| `finalMeasurement` | GoogleCloudMlV1__Measurement | Optional. If provided, it will be used as the completed trial's final_measurement; Otherwise, the service will auto-select a previously reported measurement as the final-measurement |
| `infeasibleReason` | string | Optional. A human readable reason why the trial was infeasible. This should only be provided if `trial_infeasible` is true. |
| `trialInfeasible` | boolean | Optional. True if the trial cannot be run with the given Parameter, and final_measurement will be ignored. |

### `GoogleCloudMlV1__Config` fields

| Field | Type | Description |
|---|---|---|
| `tpuServiceAccount` | string | The service account Cloud ML uses to run on TPU node. |

### `GoogleCloudMlV1__ContainerPort` fields

| Field | Type | Description |
|---|---|---|
| `containerPort` | integer (int32) | Number of the port to expose on the container. This must be a valid port number: 0 < PORT_NUMBER < 65536. |

### `GoogleCloudMlV1__ContainerSpec` fields

| Field | Type | Description |
|---|---|---|
| `args` | `array<string>` | Immutable. Specifies arguments for the command that runs when the container starts. This overrides the container's `CMD` (https://docs.docker.com/engine/reference/builder/#cmd). Specify this field as an array of executable and arguments, similar to a Docker `CMD`'s "default parameters" form. If you don't specify this field but do specify the command field, then the command from the `command` field runs without any additional arguments. See the Kubernetes documentation about how the `command` and `args` fields interact with a container's `ENTRYPOINT` and `CMD` (https://kubernetes.io/docs/tasks/inject-data-application/define-command-argument-container/#notes). If you don't specify this field and don't specify the `commmand` field, then the container's `ENTRYPOINT` (https://docs.docker.com/engine/reference/builder/#cmd) and `CMD` determine what runs based on their default behavior. See the Docker documentation about how `CMD` and `ENTRYPOINT` interact (https://docs.docker.com/engine/reference/builder/#understand-how-cmd-and-entrypoint-interact). In this field, you can reference environment variables set by AI Platform Prediction and environment variables set in the env field. You cannot reference environment variables set in the Docker image. In order for environment variables to be expanded, reference them by using the following syntax: $( VARIABLE_NAME) Note that this differs from Bash variable expansion, which does not use parentheses. If a variable cannot be resolved, the reference in the input string is used unchanged. To avoid variable expansion, you can escape this syntax with `$$`; for example: $$(VARIABLE_NAME) This field corresponds to the `args` field of the Kubernetes Containers v1 core API (https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.18/#container-v1-core). |
| `command` | `array<string>` | Immutable. Specifies the command that runs when the container starts. This overrides the container's `ENTRYPOINT` (https://docs.docker.com/engine/reference/builder/#entrypoint). Specify this field as an array of executable and arguments, similar to a Docker `ENTRYPOINT`'s "exec" form, not its "shell" form. If you do not specify this field, then the container's `ENTRYPOINT` runs, in conjunction with the args field or the container's `CMD` (https://docs.docker.com/engine/reference/builder/#cmd), if either exists. If this field is not specified and the container does not have an `ENTRYPOINT`, then refer to the Docker documentation about how `CMD` and `ENTRYPOINT` interact (https://docs.docker.com/engine/reference/builder/#understand-how-cmd-and-entrypoint-interact). If you specify this field, then you can also specify the `args` field to provide additional arguments for this command. However, if you specify this field, then the container's `CMD` is ignored. See the Kubernetes documentation about how the `command` and `args` fields interact with a container's `ENTRYPOINT` and `CMD` (https://kubernetes.io/docs/tasks/inject-data-application/define-command-argument-container/#notes). In this field, you can reference environment variables set by AI Platform Prediction and environment variables set in the env field. You cannot reference environment variables set in the Docker image. In order for environment variables to be expanded, reference them by using the following syntax: $( VARIABLE_NAME) Note that this differs from Bash variable expansion, which does not use parentheses. If a variable cannot be resolved, the reference in the input string is used unchanged. To avoid variable expansion, you can escape this syntax with `$$`; for example: $$(VARIABLE_NAME) This field corresponds to the `command` field of the Kubernetes Containers v1 core API (https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.18/#container-v1-core). |
| `env` | `array<GoogleCloudMlV1__EnvVar>` | Immutable. List of environment variables to set in the container. After the container starts running, code running in the container can read these environment variables. Additionally, the command and args fields can reference these variables. Later entries in this list can also reference earlier entries. For example, the following example sets the variable `VAR_2` to have the value `foo bar`: \[ { "name": "VAR_1", "value": "foo" }, { "name": "VAR_2", "value": "$(VAR_1) bar" } \] If you switch the order of the variables in the example, then the expansion does not occur. This field corresponds to the `env` field of the Kubernetes Containers v1 core API (https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.18/#container-v1-core). |
| `image` | string | URI of the Docker image to be used as the custom container for serving predictions. This URI must identify an image in Artifact Registry and begin with the hostname `{REGION}-docker.pkg.dev`, where `{REGION}` is replaced by the region that matches AI Platform Prediction regional endpoint that you are using. For example, if you are using the `us-central1-ml.googleapis.com` endpoint, then this URI must begin with `us-central1-docker.pkg.dev`. To use a custom container, the AI Platform Google-managed service account must have permission to pull (read) the Docker image at this URI. The AI Platform Google-managed service account has the following format: `service-{PROJECT_NUMBER}@cloud-ml.google.com.iam.gserviceaccount.com` {PROJECT_NUMBER} is replaced by your Google Cloud project number. By default, this service account has necessary permissions to pull an Artifact Registry image in the same Google Cloud project where you are using AI Platform Prediction. In this case, no configuration is necessary. If you want to use an image from a different Google Cloud project, learn how to grant the Artifact Registry Reader (roles/artifactregistry.reader) role for a repository to your projet's AI Platform Google-managed service account. To learn about the requirements for the Docker image itself, read Custom container requirements. |
| `ports` | `array<GoogleCloudMlV1__ContainerPort>` | Immutable. List of ports to expose from the container. AI Platform Prediction sends any prediction requests that it receives to the first port on this list. AI Platform Prediction also sends liveness and health checks to this port. If you do not specify this field, it defaults to following value: \[ { "containerPort": 8080 } \] AI Platform Prediction does not use ports other than the first one listed. This field corresponds to the `ports` field of the Kubernetes Containers v1 core API (https://kubernetes.io/docs/reference/generated/kubernetes-api/v1.18/#container-v1-core). |

### `GoogleCloudMlV1__DiskConfig` fields

| Field | Type | Description |
|---|---|---|
| `bootDiskSizeGb` | integer (int32) | Size in GB of the boot disk (default is 100GB). |
| `bootDiskType` | string | Type of the boot disk (default is "pd-ssd"). Valid values: "pd-ssd" (Persistent Disk Solid State Drive) or "pd-standard" (Persistent Disk Hard Disk Drive). |

### `GoogleCloudMlV1__EncryptionConfig` fields

| Field | Type | Description |
|---|---|---|
| `kmsKeyName` | string | The Cloud KMS resource identifier of the customer-managed encryption key used to protect a resource, such as a training job. It has the following format: `projects/{PROJECT_ID}/locations/{REGION}/keyRings/{KEY_RING_NAME}/cryptoKeys/{KEY_NAME}` |

### `GoogleCloudMlV1__EnvVar` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the environment variable. Must be a valid C identifier (https://github.com/kubernetes/kubernetes/blob/v1.18.8/staging/src/k8s.io/apimachinery/pkg/util/validation/validation.go#L258) and must not begin with the prefix `AIP_`. |
| `value` | string | Value of the environment variable. Defaults to an empty string. In this field, you can reference environment variables set by AI Platform Prediction and environment variables set earlier in the same env field as where this message occurs. You cannot reference environment variables set in the Docker image. In order for environment variables to be expanded, reference them by using the following syntax: $(VARIABLE_NAME) Note that this differs from Bash variable expansion, which does not use parentheses. If a variable cannot be resolved, the reference in the input string is used unchanged. To avoid variable expansion, you can escape this syntax with `$$`; for example: $$(VARIABLE_NAME) |

### `GoogleCloudMlV1__ExplainRequest` fields

| Field | Type | Description |
|---|---|---|
| `httpBody` | GoogleApi__HttpBody | Required. The explanation request body. |

### `GoogleCloudMlV1__ExplanationConfig` fields

| Field | Type | Description |
|---|---|---|
| `integratedGradientsAttribution` | GoogleCloudMlV1__IntegratedGradientsAttribution | Attributes credit by computing the Aumann-Shapley value taking advantage of the model's fully differentiable structure. Refer to this paper for more details: https://arxiv.org/abs/1703.01365 |
| `sampledShapleyAttribution` | GoogleCloudMlV1__SampledShapleyAttribution | An attribution method that approximates Shapley values for features that contribute to the label being predicted. A sampling strategy is used to approximate the value rather than considering all subsets of features. |
| `xraiAttribution` | GoogleCloudMlV1__XraiAttribution | Attributes credit by computing the XRAI taking advantage of the model's fully differentiable structure. Refer to this paper for more details: https://arxiv.org/abs/1906.02825 Currently only implemented for models with natural image inputs. |

### `GoogleCloudMlV1__GetConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `config` | GoogleCloudMlV1__Config | — |
| `serviceAccount` | string | The service account Cloud ML uses to access resources in the project. |
| `serviceAccountProject` | string (int64) | The project number for `service_account`. |

### `GoogleCloudMlV1__HyperparameterOutput` fields

| Field | Type | Description |
|---|---|---|
| `allMetrics` | `array<GoogleCloudMlV1_HyperparameterOutput_HyperparameterMetric>` | All recorded object metrics for this trial. This field is not currently populated. |
| `builtInAlgorithmOutput` | GoogleCloudMlV1__BuiltInAlgorithmOutput | Details related to built-in algorithms jobs. Only set for trials of built-in algorithms jobs that have succeeded. |
| `endTime` | string (google-datetime) | Output only. End time for the trial. |
| `finalMetric` | GoogleCloudMlV1_HyperparameterOutput_HyperparameterMetric | The final objective metric seen for this trial. |
| `hyperparameters` | `map<string, string>` | The hyperparameters given to this trial. |
| `isTrialStoppedEarly` | boolean | True if the trial is stopped early. |
| `startTime` | string (google-datetime) | Output only. Start time for the trial. |
| `state` | string enum | Output only. The detailed state of the trial. Values: `STATE_UNSPECIFIED`, `QUEUED`, `PREPARING`, `RUNNING`, `SUCCEEDED`, `FAILED`, `CANCELLING`, `CANCELLED`. |
| `trialId` | string | The trial id for these results. |
| `webAccessUris` | `map<string, string>` | URIs for accessing interactive shells (https://cloud.google.com/ai-platform/training/docs/monitor-debug-interactive-shell) (one URI for each training node). Only available if this trial is part of a hyperparameter tuning job and the job's training_input.enable_web_access is `true`. The keys are names of each node in the training job; for example, `master-replica-0` for the master node, `worker-replica-0` for the first worker, and `ps-replica-0` for the first parameter server. The values are the URIs for each node's interactive shell. |

### `GoogleCloudMlV1__HyperparameterSpec` fields

| Field | Type | Description |
|---|---|---|
| `algorithm` | string enum | Optional. The search algorithm specified for the hyperparameter tuning job. Uses the default AI Platform hyperparameter tuning algorithm if unspecified. Values: `ALGORITHM_UNSPECIFIED`, `GRID_SEARCH`, `RANDOM_SEARCH`. |
| `enableTrialEarlyStopping` | boolean | Optional. Indicates if the hyperparameter tuning job enables auto trial early stopping. |
| `goal` | string enum | Required. The type of goal to use for tuning. Available types are `MAXIMIZE` and `MINIMIZE`. Defaults to `MAXIMIZE`. Values: `GOAL_TYPE_UNSPECIFIED`, `MAXIMIZE`, `MINIMIZE`. |
| `hyperparameterMetricTag` | string | Optional. The TensorFlow summary tag name to use for optimizing trials. For current versions of TensorFlow, this tag name should exactly match what is shown in TensorBoard, including all scopes. For versions of TensorFlow prior to 0.12, this should be only the tag passed to tf.Summary. By default, "training/hptuning/metric" will be used. |
| `maxFailedTrials` | integer (int32) | Optional. The number of failed trials that need to be seen before failing the hyperparameter tuning job. You can specify this field to override the default failing criteria for AI Platform hyperparameter tuning jobs. Defaults to zero, which means the service decides when a hyperparameter job should fail. |
| `maxParallelTrials` | integer (int32) | Optional. The number of training trials to run concurrently. You can reduce the time it takes to perform hyperparameter tuning by adding trials in parallel. However, each trail only benefits from the information gained in completed trials. That means that a trial does not get access to the results of trials running at the same time, which could reduce the quality of the overall optimization. Each trial will use the same scale tier and machine types. Defaults to one. |
| `maxTrials` | integer (int32) | Optional. How many training trials should be attempted to optimize the specified hyperparameters. Defaults to one. |
| `params` | `array<GoogleCloudMlV1__ParameterSpec>` | Required. The set of parameters to tune. |
| `resumePreviousJobId` | string | Optional. The prior hyperparameter tuning job id that users hope to continue with. The job id will be used to find the corresponding vizier study guid and resume the study. |

### `GoogleCloudMlV1__IntegratedGradientsAttribution` fields

| Field | Type | Description |
|---|---|---|
| `numIntegralSteps` | integer (int32) | Number of steps for approximating the path integral. A good value to start is 50 and gradually increase until the sum to diff property is met within the desired error range. |

### `GoogleCloudMlV1__Job` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. When the job was created. |
| `endTime` | string (google-datetime) | Output only. When the job processing was completed. |
| `errorMessage` | string | Output only. The details of a failure or a cancellation. |
| `etag` | string (byte) | `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a job from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform job updates in order to avoid race conditions: An `etag` is returned in the response to `GetJob`, and systems are expected to put that etag in the request to `UpdateJob` to ensure that their change will be applied to the same version of the job. |
| `jobId` | string | Required. The user-specified id of the job. |
| `jobPosition` | string (int64) | Output only. It's only effect when the job is in QUEUED state. If it's positive, it indicates the job's position in the job scheduler. It's 0 when the job is already scheduled. |
| `labels` | `map<string, string>` | Optional. One or more labels that you can add, to organize your jobs. Each label is a key-value pair, where both the key and the value are arbitrary strings that you supply. For more information, see the documentation on using labels. |
| `predictionInput` | GoogleCloudMlV1__PredictionInput | Input parameters to create a prediction job. |
| `predictionOutput` | GoogleCloudMlV1__PredictionOutput | The current prediction job result. |
| `startTime` | string (google-datetime) | Output only. When the job processing was started. |
| `state` | string enum | Output only. The detailed state of a job. Values: `STATE_UNSPECIFIED`, `QUEUED`, `PREPARING`, `RUNNING`, `SUCCEEDED`, `FAILED`, `CANCELLING`, `CANCELLED`. |
| `trainingInput` | GoogleCloudMlV1__TrainingInput | Input parameters to create a training job. |
| `trainingOutput` | GoogleCloudMlV1__TrainingOutput | The current training job result. |

### `GoogleCloudMlV1__ListJobsResponse` fields

| Field | Type | Description |
|---|---|---|
| `jobs` | `array<GoogleCloudMlV1__Job>` | The list of jobs. |
| `nextPageToken` | string | Optional. Pass this token as the `page_token` field of the request for a subsequent call. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudMlV1__ListLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<GoogleCloudMlV1__Location>` | Locations where at least one type of CMLE capability is available. |
| `nextPageToken` | string | Optional. Pass this token as the `page_token` field of the request for a subsequent call. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudMlV1__ListModelsResponse` fields

| Field | Type | Description |
|---|---|---|
| `models` | `array<GoogleCloudMlV1__Model>` | The list of models. |
| `nextPageToken` | string | Optional. Pass this token as the `page_token` field of the request for a subsequent call. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudMlV1__ListOptimalTrialsResponse` fields

| Field | Type | Description |
|---|---|---|
| `trials` | `array<GoogleCloudMlV1__Trial>` | The pareto-optimal trials for multiple objective study or the optimal trial for single objective study. The definition of pareto-optimal can be checked in wiki page. https://en.wikipedia.org/wiki/Pareto_efficiency |

### `GoogleCloudMlV1__ListStudiesResponse` fields

| Field | Type | Description |
|---|---|---|
| `studies` | `array<GoogleCloudMlV1__Study>` | The studies associated with the project. |

### `GoogleCloudMlV1__ListTrialsResponse` fields

| Field | Type | Description |
|---|---|---|
| `trials` | `array<GoogleCloudMlV1__Trial>` | The trials associated with the study. |

### `GoogleCloudMlV1__ListVersionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Optional. Pass this token as the `page_token` field of the request for a subsequent call. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `versions` | `array<GoogleCloudMlV1__Version>` | The list of versions. |

### `GoogleCloudMlV1__Location` fields

| Field | Type | Description |
|---|---|---|
| `capabilities` | `array<GoogleCloudMlV1__Capability>` | Capabilities available in the location. |
| `name` | string | — |

### `GoogleCloudMlV1__ManualScaling` fields

| Field | Type | Description |
|---|---|---|
| `nodes` | integer (int32) | The number of nodes to allocate for this model. These nodes are always up, starting from the time the model is deployed, so the cost of operating this model will be proportional to `nodes` \* number of hours since last billing cycle plus the cost for each prediction performed. |

### `GoogleCloudMlV1__Measurement` fields

| Field | Type | Description |
|---|---|---|
| `elapsedTime` | string (google-duration) | Output only. Time that the trial has been running at the point of this measurement. |
| `metrics` | `array<GoogleCloudMlV1_Measurement_Metric>` | Provides a list of metrics that act as inputs into the objective function. |
| `stepCount` | string (int64) | The number of steps a machine learning model has been trained for. Must be non-negative. |

### `GoogleCloudMlV1__MetricSpec` fields

| Field | Type | Description |
|---|---|---|
| `name` | string enum | metric name. Values: `METRIC_NAME_UNSPECIFIED`, `CPU_USAGE`, `GPU_DUTY_CYCLE`. |
| `target` | integer (int32) | Target specifies the target value for the given metric; once real metric deviates from the threshold by a certain percentage, the node count changes. |

### `GoogleCloudMlV1__Model` fields

| Field | Type | Description |
|---|---|---|
| `defaultVersion` | GoogleCloudMlV1__Version | Output only. The default version of the model. This version will be used to handle prediction requests that do not specify a version. You can change the default version by calling projects.models.versions.setDefault. |
| `description` | string | Optional. The description specified for the model when it was created. |
| `etag` | string (byte) | `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a model from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform model updates in order to avoid race conditions: An `etag` is returned in the response to `GetModel`, and systems are expected to put that etag in the request to `UpdateModel` to ensure that their change will be applied to the model as intended. |
| `labels` | `map<string, string>` | Optional. One or more labels that you can add, to organize your models. Each label is a key-value pair, where both the key and the value are arbitrary strings that you supply. For more information, see the documentation on using labels. Note that this field is not updatable for mls1\* models. |
| `name` | string | Required. The name specified for the model when it was created. The model name must be unique within the project it is created in. |
| `onlinePredictionConsoleLogging` | boolean | Optional. If true, online prediction nodes send `stderr` and `stdout` streams to Cloud Logging. These can be more verbose than the standard access logs (see `onlinePredictionLogging`) and can incur higher cost. However, they are helpful for debugging. Note that logs may incur a cost, especially if your project receives prediction requests at a high QPS. Estimate your costs before enabling this option. Default is false. |
| `onlinePredictionLogging` | boolean | Optional. If true, online prediction access logs are sent to Cloud Logging. These logs are like standard server access logs, containing information like timestamp and latency for each request. Note that logs may incur a cost, especially if your project receives prediction requests at a high queries per second rate (QPS). Estimate your costs before enabling this option. Default is false. |
| `regions` | `array<string>` | Optional. The list of regions where the model is going to be deployed. Only one region per model is supported. Defaults to 'us-central1' if nothing is set. See the available regions for AI Platform services. Note: \* No matter where a model is deployed, it can always be accessed by users from anywhere, both for online and batch prediction. \* The region for a batch prediction job is set by the region field when submitting the batch prediction job and does not take its value from this field. |

### `GoogleCloudMlV1__OperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | The time the operation was submitted. |
| `endTime` | string (google-datetime) | The time operation processing completed. |
| `isCancellationRequested` | boolean | Indicates whether a request to cancel this operation has been made. |
| `labels` | `map<string, string>` | The user labels, inherited from the model or the model version being operated on. |
| `modelName` | string | Contains the name of the model associated with the operation. |
| `operationType` | string enum | The operation type. Values: `OPERATION_TYPE_UNSPECIFIED`, `CREATE_VERSION`, `DELETE_VERSION`, `DELETE_MODEL`, `UPDATE_MODEL`, `UPDATE_VERSION`, `UPDATE_CONFIG`. |
| `projectNumber` | string (int64) | Contains the project number associated with the operation. |
| `startTime` | string (google-datetime) | The time operation processing started. |
| `version` | GoogleCloudMlV1__Version | Contains the version associated with the operation. |

### `GoogleCloudMlV1__ParameterSpec` fields

| Field | Type | Description |
|---|---|---|
| `categoricalValues` | `array<string>` | Required if type is `CATEGORICAL`. The list of possible categories. |
| `discreteValues` | `array<number (double)>` | Required if type is `DISCRETE`. A list of feasible points. The list should be in strictly increasing order. For instance, this parameter might have possible settings of 1.5, 2.5, and 4.0. This list should not contain more than 1,000 values. |
| `maxValue` | number (double) | Required if type is `DOUBLE` or `INTEGER`. This field should be unset if type is `CATEGORICAL`. This value should be integers if type is `INTEGER`. |
| `minValue` | number (double) | Required if type is `DOUBLE` or `INTEGER`. This field should be unset if type is `CATEGORICAL`. This value should be integers if type is INTEGER. |
| `parameterName` | string | Required. The parameter name must be unique amongst all ParameterConfigs in a HyperparameterSpec message. E.g., "learning_rate". |
| `scaleType` | string enum | Optional. How the parameter should be scaled to the hypercube. Leave unset for categorical parameters. Some kind of scaling is strongly recommended for real or integral parameters (e.g., `UNIT_LINEAR_SCALE`). Values: `NONE`, `UNIT_LINEAR_SCALE`, `UNIT_LOG_SCALE`, `UNIT_REVERSE_LOG_SCALE`. |
| `type` | string enum | Required. The type of the parameter. Values: `PARAMETER_TYPE_UNSPECIFIED`, `DOUBLE`, `INTEGER`, `CATEGORICAL`, `DISCRETE`. |

### `GoogleCloudMlV1__PredictRequest` fields

| Field | Type | Description |
|---|---|---|
| `httpBody` | GoogleApi__HttpBody | Required. The prediction request body. Refer to the request body details section for more information on how to structure your request. |

### `GoogleCloudMlV1__PredictionInput` fields

| Field | Type | Description |
|---|---|---|
| `batchSize` | string (int64) | Optional. Number of records per batch, defaults to 64. The service will buffer batch_size number of records in memory before invoking one Tensorflow prediction call internally. So take the record size and memory available into consideration when setting this parameter. |
| `dataFormat` | string enum | Required. The format of the input data files. Values: `DATA_FORMAT_UNSPECIFIED`, `JSON`, `TEXT` (deprecated, see Notes), `TF_RECORD`, `TF_RECORD_GZIP`, `CSV`. |
| `inputPaths` | `array<string>` | Required. The Cloud Storage location of the input data files. May contain wildcards. |
| `maxWorkerCount` | string (int64) | Optional. The maximum number of workers to be used for parallel processing. Defaults to 10 if not specified. |
| `modelName` | string | Use this field if you want to use the default version for the specified model. The string must use the following format: `"projects/YOUR_PROJECT/models/YOUR_MODEL"` |
| `outputDataFormat` | string enum | Optional. Format of the output data files, defaults to JSON. Values: `DATA_FORMAT_UNSPECIFIED`, `JSON`, `TEXT` (deprecated, see Notes), `TF_RECORD`, `TF_RECORD_GZIP`, `CSV`. |
| `outputPath` | string | Required. The output Google Cloud Storage location. |
| `region` | string | Required. The Google Compute Engine region to run the prediction job in. See the available regions for AI Platform services. |
| `runtimeVersion` | string | Optional. The AI Platform runtime version to use for this batch prediction. If not set, AI Platform will pick the runtime version used during the CreateVersion request for this model version, or choose the latest stable version when model version information is not available such as when the model is specified by uri. |
| `signatureName` | string | Optional. The name of the signature defined in the SavedModel to use for this job. Please refer to SavedModel (https://tensorflow.github.io/serving/serving_basic.html) for information about how to use signatures. Defaults to DEFAULT_SERVING_SIGNATURE_DEF_KEY (https://www.tensorflow.org/api_docs/python/tf/saved_model/signature_constants) , which is "serving_default". |
| `uri` | string | Use this field if you want to specify a Google Cloud Storage path for the model to use. |
| `versionName` | string | Use this field if you want to specify a version of the model to use. The string is formatted the same way as `model_version`, with the addition of the version information: `"projects/YOUR_PROJECT/models/YOUR_MODEL/versions/YOUR_VERSION"` |

### `GoogleCloudMlV1__PredictionOutput` fields

| Field | Type | Description |
|---|---|---|
| `errorCount` | string (int64) | The number of data instances which resulted in errors. |
| `nodeHours` | number (double) | Node hours used by the batch prediction job. |
| `outputPath` | string | The output Google Cloud Storage location provided at the job creation time. |
| `predictionCount` | string (int64) | The number of generated predictions. |

### `GoogleCloudMlV1__ReplicaConfig` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorConfig` | GoogleCloudMlV1__AcceleratorConfig | Represents the type and number of accelerators used by the replica. Learn about restrictions on accelerator configurations for training. |
| `containerArgs` | `array<string>` | Arguments to the entrypoint command. The following rules apply for container_command and container_args: - If you do not supply command or args: The defaults defined in the Docker image are used. - If you supply a command but no args: The default EntryPoint and the default Cmd defined in the Docker image are ignored. Your command is run without any arguments. - If you supply only args: The default Entrypoint defined in the Docker image is run with the args that you supplied. - If you supply a command and args: The default Entrypoint and the default Cmd defined in the Docker image are ignored. Your command is run with your args. It cannot be set if custom container image is not provided. Note that this field and \[TrainingInput.args\] are mutually exclusive, i.e., both cannot be set at the same time. |
| `containerCommand` | `array<string>` | The command with which the replica's custom container is run. If provided, it will override default ENTRYPOINT of the docker image. If not provided, the docker image's ENTRYPOINT is used. It cannot be set if custom container image is not provided. Note that this field and \[TrainingInput.args\] are mutually exclusive, i.e., both cannot be set at the same time. |
| `diskConfig` | GoogleCloudMlV1__DiskConfig | Represents the configuration of disk options. |
| `imageUri` | string | The Docker image to run on the replica. This image must be in Container Registry. Learn more about configuring custom containers. |
| `tpuTfVersion` | string | The AI Platform runtime version that includes a TensorFlow version matching the one used in the custom container. This field is required if the replica is a TPU worker that uses a custom container. Otherwise, do not specify this field. This must be a runtime version that currently supports training with TPUs. Note that the version of TensorFlow included in a runtime version may differ from the numbering of the runtime version itself, because it may have a different patch version (https://www.tensorflow.org/guide/version_compat#semantic_versioning_20). In this field, you must specify the runtime version (TensorFlow minor version). For example, if your custom container runs TensorFlow `1.x.y`, specify `1.x`. |

### `GoogleCloudMlV1__RequestLoggingConfig` fields

| Field | Type | Description |
|---|---|---|
| `bigqueryTableName` | string | Required. Fully qualified BigQuery table name in the following format: " project_id.dataset_name.table_name" The specified table must already exist, and the "Cloud ML Service Agent" for your project must have permission to write to it. The table must have the following schema: Field name Type Mode model STRING REQUIRED model_version STRING REQUIRED time TIMESTAMP REQUIRED raw_data STRING REQUIRED raw_prediction STRING NULLABLE groundtruth STRING NULLABLE |
| `samplingPercentage` | number (double) | Percentage of requests to be logged, expressed as a fraction from 0 to 1. For example, if you want to log 10% of requests, enter `0.1`. The sampling window is the lifetime of the model version. Defaults to 0. |

### `GoogleCloudMlV1__RouteMap` fields

| Field | Type | Description |
|---|---|---|
| `health` | string | HTTP path on the container to send health checkss to. AI Platform Prediction intermittently sends GET requests to this path on the container's IP address and port to check that the container is healthy. Read more about health checks. For example, if you set this field to `/bar`, then AI Platform Prediction intermittently sends a GET request to the `/bar` path on the port of your container specified by the first value of Version.container.ports. If you don't specify this field, it defaults to the following value: /v1/models/ MODEL/versions/VERSION The placeholders in this value are replaced as follows: \* MODEL: The name of the parent Model. This does not include the "projects/PROJECT_ID/models/" prefix that the API returns in output; it is the bare model name, as provided to projects.models.create. \* VERSION: The name of the model version. This does not include the "projects/PROJECT_ID /models/MODEL/versions/" prefix that the API returns in output; it is the bare version name, as provided to projects.models.versions.create. |
| `predict` | string | HTTP path on the container to send prediction requests to. AI Platform Prediction forwards requests sent using projects.predict to this path on the container's IP address and port. AI Platform Prediction then returns the container's response in the API response. For example, if you set this field to `/foo`, then when AI Platform Prediction receives a prediction request, it forwards the request body in a POST request to the `/foo` path on the port of your container specified by the first value of Version.container.ports. If you don't specify this field, it defaults to the following value: /v1/models/MODEL/versions/VERSION:predict The placeholders in this value are replaced as follows: \* MODEL: The name of the parent Model. This does not include the "projects/PROJECT_ID/models/" prefix that the API returns in output; it is the bare model name, as provided to projects.models.create. \* VERSION: The name of the model version. This does not include the "projects/PROJECT_ID/models/MODEL/versions/" prefix that the API returns in output; it is the bare version name, as provided to projects.models.versions.create. |

### `GoogleCloudMlV1__SampledShapleyAttribution` fields

| Field | Type | Description |
|---|---|---|
| `numPaths` | integer (int32) | The number of feature permutations to consider when approximating the Shapley values. |

### `GoogleCloudMlV1__Scheduling` fields

| Field | Type | Description |
|---|---|---|
| `maxRunningTime` | string (google-duration) | Optional. The maximum job running time, expressed in seconds. The field can contain up to nine fractional digits, terminated by `s`. If not specified, this field defaults to `604800s` (seven days). If the training job is still running after this duration, AI Platform Training cancels it. The duration is measured from when the job enters the `RUNNING` state; therefore it does not overlap with the duration limited by Scheduling.max_wait_time. For example, if you want to ensure your job runs for no more than 2 hours, set this field to `7200s` (2 hours \* 60 minutes / hour \* 60 seconds / minute). If you submit your training job using the `gcloud` tool, you can specify this field in a `config.yaml` file (https://cloud.google.com/ai-platform/training/docs/training-jobs#formatting_your_configuration_parameters). For example: trainingInput: scheduling: maxRunningTime: 7200s |
| `maxWaitTime` | string (google-duration) | Optional. The maximum job wait time, expressed in seconds. The field can contain up to nine fractional digits, terminated by `s`. If not specified, there is no limit to the wait time. The minimum for this field is `1800s` (30 minutes). If the training job has not entered the `RUNNING` state after this duration, AI Platform Training cancels it. After the job begins running, it can no longer be cancelled due to the maximum wait time. Therefore the duration limited by this field does not overlap with the duration limited by Scheduling.max_running_time. For example, if the job temporarily stops running and retries due to a VM restart, this cannot lead to a maximum wait time cancellation. However, independently of this constraint, AI Platform Training might stop a job if there are too many retries due to exhausted resources in a region. The following example describes how you might use this field: To cancel your job if it doesn't start running within 1 hour, set this field to `3600s` (1 hour \* 60 minutes / hour \* 60 seconds / minute). If the job is still in the `QUEUED` or `PREPARING` state after an hour of waiting, AI Platform Training cancels the job. If you submit your training job using the `gcloud` tool, you can specify this field in a `config.yaml` file (https://cloud.google.com/ai-platform/training/docs/training-jobs#formatting_your_configuration_parameters). For example: trainingInput: scheduling: maxWaitTime: 3600s |
| `priority` | integer (int32) | Optional. Job scheduling will be based on this priority, which in the range \[0, 1000\]. The bigger the number, the higher the priority. Default to 0 if not set. If there are multiple jobs requesting same type of accelerators, the high priority job will be scheduled prior to ones with low priority. |

### `GoogleCloudMlV1__Study` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Time at which the study was created. |
| `inactiveReason` | string | Output only. A human readable reason why the Study is inactive. This should be empty if a study is ACTIVE or COMPLETED. |
| `name` | string | Output only. The name of a study. |
| `state` | string enum | Output only. The detailed state of a study. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `INACTIVE`, `COMPLETED`. |
| `studyConfig` | GoogleCloudMlV1__StudyConfig | Required. Configuration of the study. |

### `GoogleCloudMlV1__StudyConfig` fields

| Field | Type | Description |
|---|---|---|
| `algorithm` | string enum | The search algorithm specified for the study. Values: `ALGORITHM_UNSPECIFIED`, `GAUSSIAN_PROCESS_BANDIT`, `GRID_SEARCH`, `RANDOM_SEARCH`. |
| `automatedStoppingConfig` | GoogleCloudMlV1__AutomatedStoppingConfig | Configuration for automated stopping of unpromising Trials. |
| `metrics` | `array<GoogleCloudMlV1_StudyConfig_MetricSpec>` | Metric specs for the study. |
| `parameters` | `array<GoogleCloudMlV1_StudyConfig_ParameterSpec>` | Required. The set of parameters to tune. |

### `GoogleCloudMlV1__SuggestTrialsMetadata` fields

| Field | Type | Description |
|---|---|---|
| `clientId` | string | The identifier of the client that is requesting the suggestion. |
| `createTime` | string (google-datetime) | The time operation was submitted. |
| `study` | string | The name of the study that the trial belongs to. |
| `suggestionCount` | integer (int32) | The number of suggestions requested. |

### `GoogleCloudMlV1__SuggestTrialsRequest` fields

| Field | Type | Description |
|---|---|---|
| `clientId` | string | Required. The identifier of the client that is requesting the suggestion. If multiple SuggestTrialsRequests have the same `client_id`, the service will return the identical suggested trial if the trial is pending, and provide a new trial if the last suggested trial was completed. |
| `suggestionCount` | integer (int32) | Required. The number of suggestions requested. |

### `GoogleCloudMlV1__SuggestTrialsResponse` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | The time at which operation processing completed. |
| `startTime` | string (google-datetime) | The time at which the operation was started. |
| `studyState` | string enum | The state of the study. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `INACTIVE`, `COMPLETED`. |
| `trials` | `array<GoogleCloudMlV1__Trial>` | A list of trials. |

### `GoogleCloudMlV1__TrainingInput` fields

| Field | Type | Description |
|---|---|---|
| `args` | `array<string>` | Optional. Command-line arguments passed to the training application when it starts. If your job uses a custom container, then the arguments are passed to the container's `ENTRYPOINT` command. |
| `enableWebAccess` | boolean | Optional. Whether you want AI Platform Training to enable interactive shell access (https://cloud.google.com/ai-platform/training/docs/monitor-debug-interactive-shell) to training containers. If set to `true`, you can access interactive shells at the URIs given by TrainingOutput.web_access_uris or HyperparameterOutput.web_access_uris (within TrainingOutput.trials). |
| `encryptionConfig` | GoogleCloudMlV1__EncryptionConfig | Optional. Options for using customer-managed encryption keys (CMEK) to protect resources created by a training job, instead of using Google's default encryption. If this is set, then all resources created by the training job will be encrypted with the customer-managed encryption key that you specify. Learn how and when to use CMEK with AI Platform Training. |
| `evaluatorConfig` | GoogleCloudMlV1__ReplicaConfig | Optional. The configuration for evaluators. You should only set `evaluatorConfig.acceleratorConfig` if `evaluatorType` is set to a Compute Engine machine type. Learn about restrictions on accelerator configurations for training. Set `evaluatorConfig.imageUri` only if you build a custom image for your evaluator. If `evaluatorConfig.imageUri` has not been set, AI Platform uses the value of `masterConfig.imageUri`. Learn more about configuring custom containers. |
| `evaluatorCount` | string (int64) | Optional. The number of evaluator replicas to use for the training job. Each replica in the cluster will be of the type specified in `evaluator_type`. This value can only be used when `scale_tier` is set to `CUSTOM`. If you set this value, you must also set `evaluator_type`. The default value is zero. |
| `evaluatorType` | string | Optional. Specifies the type of virtual machine to use for your training job's evaluator nodes. The supported values are the same as those described in the entry for `masterType`. This value must be consistent with the category of machine type that `masterType` uses. In other words, both must be Compute Engine machine types or both must be legacy machine types. This value must be present when `scaleTier` is set to `CUSTOM` and `evaluatorCount` is greater than zero. |
| `hyperparameters` | GoogleCloudMlV1__HyperparameterSpec | Optional. The set of Hyperparameters to tune. |
| `jobDir` | string | Optional. A Google Cloud Storage path in which to store training outputs and other data needed for training. This path is passed to your TensorFlow program as the '--job-dir' command-line argument. The benefit of specifying this field is that Cloud ML validates the path for use in training. |
| `masterConfig` | GoogleCloudMlV1__ReplicaConfig | Optional. The configuration for your master worker. You should only set `masterConfig.acceleratorConfig` if `masterType` is set to a Compute Engine machine type. Learn about restrictions on accelerator configurations for training. Set `masterConfig.imageUri` only if you build a custom image. Only one of `masterConfig.imageUri` and `runtimeVersion` should be set. Learn more about configuring custom containers. |
| `masterType` | string | Optional. Specifies the type of virtual machine to use for your training job's master worker. You must specify this field when `scaleTier` is set to `CUSTOM`. You can use certain Compute Engine machine types directly in this field. See the list of compatible Compute Engine machine types. Alternatively, you can use the certain legacy machine types in this field. See the list of legacy machine types. Finally, if you want to use a TPU for training, specify `cloud_tpu` in this field. Learn more about the special configuration options for training with TPUs. |
| `network` | string | Optional. The full name of the Compute Engine network to which the Job is peered. For example, `projects/12345/global/networks/myVPC`. The format of this field is `projects/{project}/global/networks/{network}`, where {project} is a project number (like `12345`) and {network} is network name. Private services access must already be configured for the network. If left unspecified, the Job is not peered with any network. Learn about using VPC Network Peering.. |
| `packageUris` | `array<string>` | Required. The Google Cloud Storage location of the packages with the training program and any additional dependencies. The maximum number of package URIs is 100. |
| `parameterServerConfig` | GoogleCloudMlV1__ReplicaConfig | Optional. The configuration for parameter servers. You should only set `parameterServerConfig.acceleratorConfig` if `parameterServerType` is set to a Compute Engine machine type. Learn about restrictions on accelerator configurations for training. Set `parameterServerConfig.imageUri` only if you build a custom image for your parameter server. If `parameterServerConfig.imageUri` has not been set, AI Platform uses the value of `masterConfig.imageUri`. Learn more about configuring custom containers. |
| `parameterServerCount` | string (int64) | Optional. The number of parameter server replicas to use for the training job. Each replica in the cluster will be of the type specified in `parameter_server_type`. This value can only be used when `scale_tier` is set to `CUSTOM`. If you set this value, you must also set `parameter_server_type`. The default value is zero. |
| `parameterServerType` | string | Optional. Specifies the type of virtual machine to use for your training job's parameter server. The supported values are the same as those described in the entry for `master_type`. This value must be consistent with the category of machine type that `masterType` uses. In other words, both must be Compute Engine machine types or both must be legacy machine types. This value must be present when `scaleTier` is set to `CUSTOM` and `parameter_server_count` is greater than zero. |
| `pythonModule` | string | Required. The Python module name to run after installing the packages. |
| `pythonVersion` | string | Optional. The version of Python used in training. You must either specify this field or specify `masterConfig.imageUri`. The following Python versions are available: \* Python '3.7' is available when `runtime_version` is set to '1.15' or later. \* Python '3.5' is available when `runtime_version` is set to a version from '1.4' to '1.14'. \* Python '2.7' is available when `runtime_version` is set to '1.15' or earlier. Read more about the Python versions available for each runtime version. |
| `region` | string | Required. The region to run the training job in. See the available regions for AI Platform Training. |
| `runtimeVersion` | string | Optional. The AI Platform runtime version to use for training. You must either specify this field or specify `masterConfig.imageUri`. For more information, see the runtime version list and learn how to manage runtime versions. |
| `scaleTier` | string enum | Required. Specifies the machine types, the number of replicas for workers and parameter servers. Values: `BASIC`, `STANDARD_1`, `PREMIUM_1`, `BASIC_GPU`, `BASIC_TPU`, `CUSTOM`. |
| `scheduling` | GoogleCloudMlV1__Scheduling | Optional. Scheduling options for a training job. |
| `serviceAccount` | string | Optional. The email address of a service account to use when running the training appplication. You must have the `iam.serviceAccounts.actAs` permission for the specified service account. In addition, the AI Platform Training Google-managed service account must have the `roles/iam.serviceAccountAdmin` role for the specified service account. Learn more about configuring a service account. If not specified, the AI Platform Training Google-managed service account is used by default. |
| `useChiefInTfConfig` | boolean | Optional. Use `chief` instead of `master` in the `TF_CONFIG` environment variable when training with a custom container. Defaults to `false`. Learn more about this field. This field has no effect for training jobs that don't use a custom container. |
| `workerConfig` | GoogleCloudMlV1__ReplicaConfig | Optional. The configuration for workers. You should only set `workerConfig.acceleratorConfig` if `workerType` is set to a Compute Engine machine type. Learn about restrictions on accelerator configurations for training. Set `workerConfig.imageUri` only if you build a custom image for your worker. If `workerConfig.imageUri` has not been set, AI Platform uses the value of `masterConfig.imageUri`. Learn more about configuring custom containers. |
| `workerCount` | string (int64) | Optional. The number of worker replicas to use for the training job. Each replica in the cluster will be of the type specified in `worker_type`. This value can only be used when `scale_tier` is set to `CUSTOM`. If you set this value, you must also set `worker_type`. The default value is zero. |
| `workerType` | string | Optional. Specifies the type of virtual machine to use for your training job's worker nodes. The supported values are the same as those described in the entry for `masterType`. This value must be consistent with the category of machine type that `masterType` uses. In other words, both must be Compute Engine machine types or both must be legacy machine types. If you use `cloud_tpu` for this value, see special instructions for configuring a custom TPU machine. This value must be present when `scaleTier` is set to `CUSTOM` and `workerCount` is greater than zero. |

### `GoogleCloudMlV1__TrainingOutput` fields

| Field | Type | Description |
|---|---|---|
| `builtInAlgorithmOutput` | GoogleCloudMlV1__BuiltInAlgorithmOutput | Details related to built-in algorithms jobs. Only set for built-in algorithms jobs. |
| `completedTrialCount` | string (int64) | The number of hyperparameter tuning trials that completed successfully. Only set for hyperparameter tuning jobs. |
| `consumedMLUnits` | number (double) | The amount of ML units consumed by the job. |
| `hyperparameterMetricTag` | string | The TensorFlow summary tag name used for optimizing hyperparameter tuning trials. See `HyperparameterSpec.hyperparameterMetricTag` for more information. Only set for hyperparameter tuning jobs. |
| `isBuiltInAlgorithmJob` | boolean | Whether this job is a built-in Algorithm job. |
| `isHyperparameterTuningJob` | boolean | Whether this job is a hyperparameter tuning job. |
| `trials` | `array<GoogleCloudMlV1__HyperparameterOutput>` | Results for individual Hyperparameter trials. Only set for hyperparameter tuning jobs. |
| `webAccessUris` | `map<string, string>` | Output only. URIs for accessing interactive shells (https://cloud.google.com/ai-platform/training/docs/monitor-debug-interactive-shell) (one URI for each training node). Only available if training_input.enable_web_access is `true`. The keys are names of each node in the training job; for example, `master-replica-0` for the master node, `worker-replica-0` for the first worker, and `ps-replica-0` for the first parameter server. The values are the URIs for each node's interactive shell. |

### `GoogleCloudMlV1__Trial` fields

| Field | Type | Description |
|---|---|---|
| `clientId` | string | Output only. The identifier of the client that originally requested this trial. |
| `endTime` | string (google-datetime) | Output only. Time at which the trial's status changed to COMPLETED. |
| `finalMeasurement` | GoogleCloudMlV1__Measurement | The final measurement containing the objective value. |
| `infeasibleReason` | string | Output only. A human readable string describing why the trial is infeasible. This should only be set if trial_infeasible is true. |
| `measurements` | `array<GoogleCloudMlV1__Measurement>` | A list of measurements that are strictly lexicographically ordered by their induced tuples (steps, elapsed_time). These are used for early stopping computations. |
| `name` | string | Output only. Name of the trial assigned by the service. |
| `parameters` | `array<GoogleCloudMlV1_Trial_Parameter>` | The parameters of the trial. |
| `startTime` | string (google-datetime) | Output only. Time at which the trial was started. |
| `state` | string enum | The detailed state of a trial. Values: `STATE_UNSPECIFIED`, `REQUESTED`, `ACTIVE`, `COMPLETED`, `STOPPING`. |
| `trialInfeasible` | boolean | Output only. If true, the parameters in this trial are not attempted again. |

### `GoogleCloudMlV1__Version` fields

| Field | Type | Description |
|---|---|---|
| `acceleratorConfig` | GoogleCloudMlV1__AcceleratorConfig | Optional. Accelerator config for using GPUs for online prediction (beta). Only specify this field if you have specified a Compute Engine (N1) machine type in the `machineType` field. Learn more about using GPUs for online prediction. |
| `autoScaling` | GoogleCloudMlV1__AutoScaling | Automatically scale the number of nodes used to serve the model in response to increases and decreases in traffic. Care should be taken to ramp up traffic according to the model's ability to scale or you will start seeing increases in latency and 429 response codes. |
| `container` | GoogleCloudMlV1__ContainerSpec | Optional. Specifies a custom container to use for serving predictions. If you specify this field, then `machineType` is required. If you specify this field, then `deploymentUri` is optional. If you specify this field, then you must not specify `runtimeVersion`, `packageUris`, `framework`, `pythonVersion`, or `predictionClass`. |
| `createTime` | string (google-datetime) | Output only. The time the version was created. |
| `deploymentUri` | string | The Cloud Storage URI of a directory containing trained model artifacts to be used to create the model version. See the guide to deploying models for more information. The total number of files under this directory must not exceed 1000. During projects.models.versions.create, AI Platform Prediction copies all files from the specified directory to a location managed by the service. From then on, AI Platform Prediction uses these copies of the model artifacts to serve predictions, not the original files in Cloud Storage, so this location is useful only as a historical record. If you specify container, then this field is optional. Otherwise, it is required. Learn how to use this field with a custom container. |
| `description` | string | Optional. The description specified for the version when it was created. |
| `errorMessage` | string | Output only. The details of a failure or a cancellation. |
| `etag` | string (byte) | `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a model from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform model updates in order to avoid race conditions: An `etag` is returned in the response to `GetVersion`, and systems are expected to put that etag in the request to `UpdateVersion` to ensure that their change will be applied to the model as intended. |
| `explanationConfig` | GoogleCloudMlV1__ExplanationConfig | Optional. Configures explainability features on the model's version. Some explanation features require additional metadata to be loaded as part of the model payload. |
| `framework` | string enum | Optional. The machine learning framework AI Platform uses to train this version of the model. Valid values are `TENSORFLOW`, `SCIKIT_LEARN`, `XGBOOST`. If you do not specify a framework, AI Platform will analyze files in the deployment_uri to determine a framework. If you choose `SCIKIT_LEARN` or `XGBOOST`, you must also set the runtime version of the model to 1.4 or greater. Do \*\*not\*\* specify a framework if you're deploying a custom prediction routine or if you're using a custom container. Values: `FRAMEWORK_UNSPECIFIED`, `TENSORFLOW`, `SCIKIT_LEARN`, `XGBOOST`. |
| `isDefault` | boolean | Output only. If true, this version will be used to handle prediction requests that do not specify a version. You can change the default version by calling projects.methods.versions.setDefault. |
| `labels` | `map<string, string>` | Optional. One or more labels that you can add, to organize your model versions. Each label is a key-value pair, where both the key and the value are arbitrary strings that you supply. For more information, see the documentation on using labels. Note that this field is not updatable for mls1\* models. |
| `lastMigrationModelId` | string | Output only. The AI Platform (Unified) `Model` (https://cloud.google.com/ai-platform-unified/docs/reference/rest/v1beta1/projects.locations.models) ID for the last model migration (https://cloud.google.com/ai-platform-unified/docs/start/migrating-to-ai-platform-unified). |
| `lastMigrationTime` | string (google-datetime) | Output only. The last time this version was successfully migrated to AI Platform (Unified) (https://cloud.google.com/ai-platform-unified/docs/start/migrating-to-ai-platform-unified). |
| `lastUseTime` | string (google-datetime) | Output only. The time the version was last used for prediction. |
| `machineType` | string | Optional. The type of machine on which to serve the model. Currently only applies to online prediction service. To learn about valid values for this field, read Choosing a machine type for online prediction. If this field is not specified and you are using a regional endpoint, then the machine type defaults to `n1-standard-2`. If this field is not specified and you are using the global endpoint (`ml.googleapis.com`), then the machine type defaults to `mls1-c1-m2`. |
| `manualScaling` | GoogleCloudMlV1__ManualScaling | Manually select the number of nodes to use for serving the model. You should generally use `auto_scaling` with an appropriate `min_nodes` instead, but this option is available if you want more predictable billing. Beware that latency and error rates will increase if the traffic exceeds that capability of the system to serve it based on the selected number of nodes. |
| `name` | string | Required. The name specified for the version when it was created. The version name must be unique within the model it is created in. |
| `packageUris` | `array<string>` | Optional. Cloud Storage paths (`gs://…`) of packages for custom prediction routines or scikit-learn pipelines with custom code. For a custom prediction routine, one of these packages must contain your Predictor class (see `predictionClass`). Additionally, include any dependencies used by your Predictor or scikit-learn pipeline uses that are not already included in your selected runtime version. If you specify this field, you must also set `runtimeVersion` to 1.4 or greater. |
| `predictionClass` | string | Optional. The fully qualified name (module_name.class_name) of a class that implements the Predictor interface described in this reference field. The module containing this class should be included in a package provided to the `packageUris` field. Specify this field if and only if you are deploying a custom prediction routine (beta). If you specify this field, you must set `runtimeVersion` to 1.4 or greater and you must set `machineType` to a legacy (MLS1) machine type. The following code sample provides the Predictor interface: class Predictor(object): """Interface for constructing custom predictors.""" def predict(self, instances, \*\*kwargs): """Performs custom prediction. Instances are the decoded values from the request. They have already been deserialized from JSON. Args: instances: A list of prediction input instances. \*\*kwargs: A dictionary of keyword args provided as additional fields on the predict request body. Returns: A list of outputs containing the prediction results. This list must be JSON serializable. """ raise NotImplementedError() @classmethod def from_path(cls, model_dir): """Creates an instance of Predictor using the given path. Loading of the predictor should be done in this method. Args: model_dir: The local directory that contains the exported model file along with any additional files uploaded when creating the version resource. Returns: An instance implementing this Predictor class. """ raise NotImplementedError() Learn more about the Predictor interface and custom prediction routines. |
| `pythonVersion` | string | Required. The version of Python used in prediction. The following Python versions are available: \* Python '3.7' is available when `runtime_version` is set to '1.15' or later. \* Python '3.5' is available when `runtime_version` is set to a version from '1.4' to '1.14'. \* Python '2.7' is available when `runtime_version` is set to '1.15' or earlier. Read more about the Python versions available for each runtime version. |
| `requestLoggingConfig` | GoogleCloudMlV1__RequestLoggingConfig | Optional. \*Only\* specify this field in a projects.models.versions.patch request. Specifying it in a projects.models.versions.create request has no effect. Configures the request-response pair logging on predictions from this Version. |
| `routes` | GoogleCloudMlV1__RouteMap | Optional. Specifies paths on a custom container's HTTP server where AI Platform Prediction sends certain requests. If you specify this field, then you must also specify the `container` field. If you specify the `container` field and do not specify this field, it defaults to the following: { "predict": "/v1/models/MODEL/versions/VERSION:predict", "health": "/v1/models/MODEL/versions/VERSION" } See RouteMap for more details about these default values. |
| `runtimeVersion` | string | Required. The AI Platform runtime version to use for this deployment. For more information, see the runtime version list and how to manage runtime versions. |
| `serviceAccount` | string | Optional. Specifies the service account for resource access control. If you specify this field, then you must also specify either the `containerSpec` or the `predictionClass` field. Learn more about using a custom service account. |
| `state` | string enum | Output only. The state of a version. Values: `UNKNOWN`, `READY`, `CREATING`, `FAILED`, `DELETING`, `UPDATING`. |

### `GoogleCloudMlV1__XraiAttribution` fields

| Field | Type | Description |
|---|---|---|
| `numIntegralSteps` | integer (int32) | Number of steps for approximating the path integral. A good value to start is 50 and gradually increase until the sum to diff property is met within the desired error range. |

### `GoogleIamV1__AuditConfig` fields

| Field | Type | Description |
|---|---|---|
| `auditLogConfigs` | `array<GoogleIamV1__AuditLogConfig>` | The configuration for logging of each type of permission. |
| `service` | string | Specifies a service that will be enabled for audit logging. For example, `storage.googleapis.com`, `cloudsql.googleapis.com`. `allServices` is a special value that covers all services. |

### `GoogleIamV1__AuditLogConfig` fields

| Field | Type | Description |
|---|---|---|
| `exemptedMembers` | `array<string>` | Specifies the identities that do not cause logging for this type of permission. Follows the same format of Binding.members. |
| `logType` | string enum | The log type that this config enables. Values: `LOG_TYPE_UNSPECIFIED`, `ADMIN_READ`, `DATA_WRITE`, `DATA_READ`. |

### `GoogleIamV1__Binding` fields

| Field | Type | Description |
|---|---|---|
| `condition` | GoogleType__Expr | The condition that is associated with this binding. If the condition evaluates to `true`, then this binding applies to the current request. If the condition evaluates to `false`, then this binding does not apply to the current request. However, a different role binding might grant the same role to one or more of the principals in this binding. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |
| `members` | `array<string>` | Specifies the principals requesting access for a Google Cloud resource. `members` can have the following values: \* `allUsers`: A special identifier that represents anyone who is on the internet; with or without a Google account. \* `allAuthenticatedUsers`: A special identifier that represents anyone who is authenticated with a Google account or a service account. Does not include identities that come from external identity providers (IdPs) through identity federation. \* `user:{emailid}`: An email address that represents a specific Google account. For example, `alice@example.com` . \* `serviceAccount:{emailid}`: An email address that represents a Google service account. For example, `my-other-app@appspot.gserviceaccount.com`. \* `serviceAccount:{projectid}.svc.id.goog[{namespace}/{kubernetes-sa}]`: An identifier for a Kubernetes service account (https://cloud.google.com/kubernetes-engine/docs/how-to/kubernetes-service-accounts). For example, `my-project.svc.id.goog[my-namespace/my-kubernetes-sa]`. \* `group:{emailid}`: An email address that represents a Google group. For example, `admins@example.com`. \* `domain:{domain}`: The G Suite domain (primary) that represents all the users of that domain. For example, `google.com` or `example.com`. \* `principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workforce identity pool. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/group/{group_id}`: All workforce identities in a group. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All workforce identities with a specific attribute value. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/*`: All identities in a workforce identity pool. \* `principal://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workload identity pool. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/group/{group_id}`: A workload identity pool group. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All identities in a workload identity pool with a certain attribute. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/*`: All identities in a workload identity pool. \* `deleted:user:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a user that has been recently deleted. For example, `alice@example.com?uid=123456789012345678901`. If the user is recovered, this value reverts to `user:{emailid}` and the recovered user retains the role in the binding. \* `deleted:serviceAccount:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a service account that has been recently deleted. For example, `my-other-app@appspot.gserviceaccount.com?uid=123456789012345678901`. If the service account is undeleted, this value reverts to `serviceAccount:{emailid}` and the undeleted service account retains the role in the binding. \* `deleted:group:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a Google group that has been recently deleted. For example, `admins@example.com?uid=123456789012345678901`. If the group is recovered, this value reverts to `group:{emailid}` and the recovered group retains the role in the binding. \* `deleted:principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: Deleted single identity in a workforce identity pool. For example, `deleted:principal://iam.googleapis.com/locations/global/workforcePools/my-pool-id/subject/my-subject-attribute-value`. |
| `role` | string | Role that is assigned to the list of `members`, or principals. For example, `roles/viewer`, `roles/editor`, or `roles/owner`. For an overview of the IAM roles and permissions, see the IAM documentation (https://cloud.google.com/iam/docs/roles-overview). For a list of the available pre-defined roles, see here (https://cloud.google.com/iam/docs/understanding-roles). |

### `GoogleIamV1__Policy` fields

| Field | Type | Description |
|---|---|---|
| `auditConfigs` | `array<GoogleIamV1__AuditConfig>` | Specifies cloud audit logging configuration for this policy. |
| `bindings` | `array<GoogleIamV1__Binding>` | Associates a list of `members`, or principals, with a `role`. Optionally, may specify a `condition` that determines how and when the `bindings` are applied. Each of the `bindings` must contain at least one principal. The `bindings` in a `Policy` can refer to up to 1,500 principals; up to 250 of these principals can be Google groups. Each occurrence of a principal counts towards these limits. For example, if the `bindings` grant 50 different roles to `user:alice@example.com`, and not to any other principal, then you can add another 1,450 principals to the `bindings` in the `Policy`. |
| `etag` | string (byte) | `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a policy from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform policy updates in order to avoid race conditions: An `etag` is returned in the response to `getIamPolicy`, and systems are expected to put that etag in the request to `setIamPolicy` to ensure that their change will be applied to the same version of the policy. \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. |
| `version` | integer (int32) | Specifies the format of the policy. Valid values are `0`, `1`, and `3`. Requests that specify an invalid value are rejected. Any operation that affects conditional role bindings must specify version `3`. This requirement applies to the following operations: \* Getting a policy that includes a conditional role binding \* Adding a conditional role binding to a policy \* Changing a conditional role binding in a policy \* Removing any role binding, with or without a condition, from a policy that includes conditions \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. If a policy does not include any conditions, operations on that policy may specify any valid version or leave the field unset. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `GoogleIamV1__SetIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `policy` | GoogleIamV1__Policy | REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them. |
| `updateMask` | string (google-fieldmask) | OPTIONAL: A FieldMask specifying which fields of the policy to modify. Only the fields in the mask will be modified. If no mask is provided, the following default mask is used: `paths: "bindings, etag"` |

### `GoogleIamV1__TestIamPermissionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `GoogleIamV1__TestIamPermissionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | A subset of `TestIamPermissionsRequest.permissions` that the caller is allowed (request type name corrected; see Notes). |

### `GoogleLongrunning__ListOperationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The standard List next-page token. |
| `operations` | `array<GoogleLongrunning__Operation>` | A list of operations that matches the specified filter in the request. |
| `unreachable` | `array<string>` | Unordered list. Unreachable resources. Populated when the request sets `ListOperationsRequest.return_partial_success` and reads across collections. For example, when attempting to list all resources across all supported locations. |

### `GoogleLongrunning__Operation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | GoogleRpc__Status | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `GoogleRpc__Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `GoogleType__Expr` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description of the expression. This is a longer text which describes the expression, e.g. when hovered over it in a UI. |
| `expression` | string | Textual representation of an expression in Common Expression Language syntax. |
| `location` | string | Optional. String indicating the location of the expression for error reporting, e.g. a file name and a position in the file. |
| `title` | string | Optional. Title for the expression, i.e. a short string describing its purpose. This can be used e.g. in UIs which allow to enter the expression. |

## Notes

- Generated from the Discovery document(s) v1 of `ml` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/ml.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20251213) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/ml.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Adapted from the Discovery document: the JSON and YAML examples of the `Policy` description grant `roles/resourcemanager.organizationAdmin` to `domain:google.com`, a real domain; this page writes that member as `domain:example.com`, a domain reserved for examples (RFC 2606). The examples show the policy format only: do not apply them as they are, and grant each principal only the narrowest role it needs on the target resource.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Adapted from the Discovery document: the `AuditConfig` description embeds an "Example Policy with multiple AuditConfigs" in one line with the proto field names (`audit_configs`, `audit_log_configs`, `log_type`, `exempted_members`); this page shows it as a JSON block of a `Policy` with the REST JSON (camelCase) field names; the values are unchanged.
- Corrected from the Discovery document: the JSON example in the `Policy` description (the `google.iam.v1` text shared by the IAM methods) has a trailing comma after the `condition.expression` value (`"expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')", } }`), which is not valid JSON; the same comma is in the proto comment. This page shows the example as a JSON block without that comma. The Discovery text of the YAML example has lost its line breaks and indentation, so the YAML block is taken from the proto comment (`google/iam/v1/policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- Shut down: the VPC Service Controls page of supported products (https://docs.cloud.google.com/vpc-service-controls/docs/supported-products, retrieved 2026-11-27) says for AI Platform Prediction "This legacy version of AI Platform Prediction is deprecated and will no longer be available on Google Cloud after January 31, 2025. All models, associated metadata, and deployments will be deleted after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform to get new machine learning features that are unavailable in AI Platform." and for AI Platform Training "This legacy version of AI Platform Training is deprecated and will no longer be available on Google Cloud after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform Managed Training to get new machine learning features that are unavailable in AI Platform." The methods and types are still in the Discovery document of `ml` v1 used here; for the current service, use the Agent Platform API (`aiplatform`, the `rest/aiplatform/` and `rest-schemas/aiplatform/` pages of this skill).
- Corrected from the Discovery document: the `AuditLogConfig` description gives the example `{ "audit_log_configs": [ { "log_type": "DATA_READ", "exempted_members": [ "user:jose@example.com" ] }, { "log_type": "DATA_WRITE" } ] }`, which is the `auditLogConfigs` array of the parent `AuditConfig` written with proto field names, not an `AuditLogConfig` value; the `AuditLogConfig` example above shows the two array elements as `AuditLogConfig` values with the REST JSON (camelCase) field names `logType` and `exemptedMembers` (a whole `AuditConfig` with the same values in REST JSON: `{ "service": "allServices", "auditLogConfigs": [ { "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }, { "logType": "DATA_WRITE" } ] }`).
- Corrected from the Discovery document: the `TestIamPermissionsResponse.permissions` description reads "A subset of `TestPermissionsRequest.permissions` that the caller is allowed."; the same text is in the `google.iam.v1` proto, where the request message of `TestIamPermissions` is `TestIamPermissionsRequest` (`google/iam/v1/iam_policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/iam_policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Adapted from the Discovery document: some field descriptions contain links with in-page anchors written for the official reference page (`#HyperparameterSpec.FIELDS.hyperparameter_metric_tag`, `#Version.FIELDS.prediction_class`, `#Version.FIELDS.runtime_version`, `#Version.FIELDS.package_uris`); the link label is written without the link.
- Source: https://ml.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
