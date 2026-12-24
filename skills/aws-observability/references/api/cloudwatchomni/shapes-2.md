---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudwatchomni/service/2025-01-01/cloudwatchomni-2025-01-01.json
---

# CloudWatch Omni data types (cloudwatchomni) (part 2/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cloudwatchomni`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudwatchomni/service/2025-01-01/cloudwatchomni-2025-01-01.json#L17371-L17381 (shape `ProfileMetadata`, lines 17371-17381 of the model file, verbatim):

```json
    "com.amazonaws.cloudwatchomni#ProfileMetadata": {
      "type": "structure",
      "members": {
        "attributes": {
          "target": "com.amazonaws.cloudwatchomni#ProfileMetadataAttributeMap"
        }
      },
      "traits": {
        "smithy.api#documentation": "One exact Profile query selector on a context graph node."
      }
    },
```

## Options / Props

### AccessGrant

- Kind: structure
- Full AccessGrant structure returned by API operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `grantId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the access grant. |
| `grantArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The Amazon Resource Name (ARN) of the access grant. |
| `name` | string | no | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | A name that identifies the access grant. |
| `accountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The AWS account ID that owns the grant. |
| `domainId` | string | yes | pattern `^d-[0-9a-z]{1,25}$` | The ID of the domain the grant belongs to. |
| `principal` | [AccessGrantPrincipal](shapes-1.md#accessgrantprincipal) | yes |  | The principal receiving the grant. |
| `permission` | [AccessGrantPermission](shapes-1.md#accessgrantpermission) | yes |  | The permission granted. |
| `grantType` | [AccessGrantType](shapes-1.md#accessgranttype) | yes |  | Who manages the grant. |
| `createdBy` | string | yes |  | The principal that created the grant. |
| `createdAt` | timestamp | yes |  | The timestamp when the grant was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the grant was last updated. |
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The space this grant applies to. Domain-scoped grants are returned by ListDomainAccessGrantsForOrganization instead. |
| `scopedActions` | list<[ScopedActions](shapes-2.md#scopedactions)> | no | length ..20 | Groups of actions allowed by the grant, each with the resource scopes and conditions that limit those actions. |

### Alert

- Kind: structure
- Full alert entity, returned by both CreateAlert and GetAlert. A create and a read of the same alert describe it identically except for {@code state}, which only the read paths populate. UpdateAlert returns an empty response.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the alert. |
| `alertId` | string | no | length 32..32; pattern `^[0-9a-f]{32}$` | The stable alert identifier (see {@link AlertId}), minted on create and immutable across updates. Use it (not {@code name}) to address the alert on GetAlert/UpdateAlert/DeleteAlert; it is also the ARN's resource id. |
| `description` | string | no |  | An optional description of the alert. |
| `accountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The AWS account ID that owns the alert. |
| `spaceId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the space the alert belongs to. |
| `profileId` | string | no | length 1..64; pattern `^[a-zA-Z0-9_-]+$` | The ID of the access profile associated with the alert. |
| `rule` | [Rule](shapes-2.md#rule) | yes |  | The rule that defines how the alert is evaluated. |
| `notificationStatus` | [NotificationStatus](shapes-1.md#notificationstatus) | no |  | Whether notifications are enabled. |
| `state` | [AlertStateInfo](shapes-1.md#alertstateinfo) | no |  | Live evaluation state (read-only, system-managed). Populated by GetAlert. ListAlerts reports state on `AlertSummary` instead, where it stays required. Absent on CreateAlert: a newly created alert has never been evaluated, so any state reported there would be a default rather than an observation. Call GetAlert for live state. Not @required for that reason — GetAlert always populates it. `contributorSummary` is nested inside this member, so it too is absent on CreateAlert. |
| `notificationRules` | list<[NotificationRule](shapes-1.md#notificationrule)> | no | length 0..5 | The notification rules for the alert. |
| `createdAt` | timestamp | yes |  | The timestamp when the alert was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the alert was last updated. |
| `alertArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The Amazon Resource Name (ARN) of the alert. |

### AlertCondition

- Kind: structure
- The condition that determines when the alert fires. On UpdateAlert a supplied condition is replaced whole, not merged: an omitted {@code warningThreshold} or {@code criticalThreshold} removes that tier, and an omitted {@code thresholdField} clears it. A condition must keep at least one tier. {@code thresholdMode} and {@code comparator} are optional at the Smithy level (so a single-tier condition is expressible) but are required whenever a threshold is present; enforced by the service-side validator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `thresholdMode` | [ThresholdMode](shapes-2.md#thresholdmode) | no |  | How the threshold is applied to query results. |
| `thresholdField` | string | no | length ..256 | The field the threshold is evaluated against. |
| `comparator` | [Comparator](shapes-1.md#comparator) | no |  | The comparison operator applied to the threshold. |
| `warningThreshold` | double | no |  | The value at which the alert enters the WARNING state. |
| `criticalThreshold` | double | no |  | The value at which the alert enters the CRITICAL state. |

### AlertRuleQuery

- Kind: structure
- Query expression and the language it's written in.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `language` | [QueryLanguage](shapes-2.md#querylanguage) | yes |  | The query language of the expression. |
| `expression` | string | yes | length 1..10000 | The query expression to evaluate. |

### Anomaly

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. An anomaly detected for a monitored service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `anomalyId` | string | yes | length 64..64; pattern `^[0-9a-f]{64}$` | The unique identifier of the anomaly episode. |
| `service` | string | yes | length 1..1024 | The monitored service the anomaly was detected on. |
| `signalType` | [AnomalySignalType](shapes-1.md#anomalysignaltype) | yes |  | The kind of telemetry signal the anomaly was detected in. |
| `anomalyType` | string | no |  | The analyzer-specific classification of what kind of anomaly this is. |
| `severity` | [Severity](shapes-2.md#severity) | no |  | The severity of the anomaly as most recently evaluated. |
| `description` | string | no | sensitive | A human-readable description of the detected behavior. Sensitive customer content. |
| `lastSeenAt` | timestamp | no |  | Timestamp of the most recent occurrence in this episode, serialized as epoch seconds. |
| `firstSeenAt` | timestamp | no |  | Timestamp of the first occurrence in this episode, serialized as epoch seconds. |
| `details` | map<string, string> | no | sensitive | Arbitrary key-value details. Nested values are flattened to strings. Sensitive customer content. |
| `title` | string | no | sensitive | Short human-readable label assigned by the analyzer. Sensitive customer content. |
| `occurrenceCount` | integer | no |  | Total occurrences merged into this anomaly episode. |
| `sourceAccountId` | string | no |  | Account that produced the signal (may differ from owner for centralized monitoring). |
| `sourceRegion` | string | no |  | Region where the source signal was produced. |
| `nodeId` | string | no |  | Topology graph node ID resolved at write time. Absent when the topology resolver could not match the service to a graph node. |
| `nodeType` | [NodeType](shapes-1.md#nodetype) | no |  | Whether the node is a service, a resource, or a remote service. |
| `cloudProvider` | string | no |  | Cloud provider from the topology node identity (e.g. "aws", "azure"). |
| `evidenceSamples` | list<[Evidence](shapes-2.md#evidence)> | no | length 0..100 | Up to 100 timestamped per-occurrence samples. |

### CaseCriterion

- Kind: union
- A condition a case must meet to pass.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `evaluator` | [EvaluatorCriterion](shapes-2.md#evaluatorcriterion) | no |  | A condition on the case's result for one of the run's evaluators. |

### CaseEvaluatorResult

- Kind: structure
- One evaluator's result for a case: a score or label, or an error.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `evaluatorId` | string | yes | length 1..256; pattern `^[A-Za-z0-9._:/-]+$` | The ID of the evaluator that produced this result. Must be one of the run's evaluators. |
| `score` | double | no |  | The numeric score, a finite number from -1e9 to 1e9. The service keeps up to 12 decimal places. |
| `label` | string | no | length 1..256; pattern `^[^\p{C}]+$`; sensitive | The categorical label the evaluator assigned to the case. |
| `explanation` | string | no | length ..262144; sensitive | The evaluator's explanation of the result. Truncated above 4 KB, in which case explanationTruncated is true. |
| `explanationTruncated` | boolean | no |  | Whether explanation was truncated. |
| `error` | [ScoringError](shapes-2.md#scoringerror) | no |  | The error, when the evaluator produced no result for the case. Cannot be set together with score or label. |

### CaseTurn

- Kind: structure
- One turn of a case: an input sent to the target and the target's response. Turns are ordered by their position in the list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `traceId` | string | no | pattern `^[0-9a-fA-F]{32}$` | The trace ID of the turn. Required on every turn of a COMPLETED case. A case that didn't complete may end in turns without a trace ID, such as turns that weren't run; every turn before them must have one. |
| `input` | string | no | length ..262144; sensitive | The input sent to the target for the turn. Truncated above 16 KB (UTF-8) in the case record, and then listed in truncated. |
| `output` | string | no | length ..262144; sensitive | The target's response to the turn. Truncated above 16 KB (UTF-8) in the case record. |
| `truncated` | list<[TruncatedField](shapes-2.md#truncatedfield)> | no | length ..2 | The fields that were truncated. List the fields shortened before sending; the service adds the fields it truncates. |

### ControlSource

- Kind: union
- What a run is compared against. Specify exactly one.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `target` | [TargetConfig](shapes-2.md#targetconfig) | no |  | A version of the experiment's target to run alongside the run as a live control. Hosted runs only. Must be the same kind as the experiment's target (TARGET_MISMATCH); not supported on reported runs (CONTROL_TARGET_UNSUPPORTED). |
| `runId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The ID of an earlier run of this experiment. The run must be COMPLETED, must not be a CONTROL run, and must match this run: the same dataset at the same dataset version (a run with no version matches only a run with no version), and the same set of evaluator IDs, in any order. Fails with CONTROL_RUN_INVALID otherwise, naming what differs: the dataset version expected and found, or the evaluators the control is missing or has in extra. |
| `latestPassed` | [LatestPassedFilter](shapes-1.md#latestpassedfilter) | no |  | Uses the newest earlier run of this experiment with verdict PASSED that matches this run: the same dataset at the same dataset version (a run with no version matches only a run with no version), and the same set of evaluator IDs, in any order. Resolved when the run starts, with the endpointArn filter when given. Fails with CONTROL_RUN_NOT_FOUND if there is none. |

### Edge

- Kind: structure
- A directed edge in the context graph connecting two nodes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `edgeId` | string | no | length 1..256 | The unique identifier of the edge within the context graph. |
| `from` | string | no | length 1..256 | The node identifier the edge originates from. |
| `to` | string | no | length 1..256 | The node identifier the edge points to. |
| `edgeType` | [EdgeType](shapes-1.md#edgetype) | no |  | The kind of relationship the edge represents. |
| `operations` | list<string> | no | length 0..50 | The operations observed on this edge. |
| `edgeProperties` | [EdgeProperties](shapes-1.md#edgeproperties) | no |  | Attributes promoted out of the flat attribute map onto typed members. Which members are present depends on what produced the edge. |
| `telemetryAttributes` | map<string, string> | no | length 0..100 | The edge's OpenTelemetry (OTel) attributes, as emitted by telemetry. A key promoted onto an `edgeProperties` member is removed here, so no value appears twice. |
| `signalTypes` | list<[Signal](shapes-2.md#signal)> | no | length 0..6 | The kinds of telemetry signal observed on this edge. |
| `sources` | list<[Source](shapes-2.md#source)> | no | length 0..20 | The discovery sources that contributed this edge. |
| `metadata` | [Metadata](shapes-2.md#metadata) | no |  | Descriptive metadata about the edge. Present only when the request sets includeMetadata. |
| `firstObservedAt` | timestamp | no |  | When this edge was first observed (UTC), at minute granularity. For an edge that merged across sources, this is the earliest value any source reported. |
| `lastObservedAt` | timestamp | no |  | When this edge was most recently observed (UTC), at minute granularity. For an edge that merged across sources, this is the latest value any source reported. |

### EdgeFilters

- Kind: structure
- Criteria for filtering edges in a context graph query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `edgeId` | string | no | length 1..256 | Match only the edge with this identifier. |
| `from` | string | no | length 1..256 | Match only edges originating from this node identifier. |
| `to` | string | no | length 1..256 | Match only edges pointing to this node identifier. |
| `edgeType` | [EdgeType](shapes-1.md#edgetype) | no |  | Match only edges of this relationship kind. |
| `operations` | list<string> | no | length 0..50 | Match edges carrying any of these operations. |
| `telemetryAttributes` | list<[KeyFilter](shapes-1.md#keyfilter)> | no | length 1..5 | Match edges by their OpenTelemetry (OTel) telemetry attributes. Not yet enforced: currently accepted but ignored (does not filter), matching nodeFilters.telemetryAttributes. |
| `sources` | list<[Source](shapes-2.md#source)> | no | length 0..20 | Match edges contributed by any of these discovery sources. |

### EvaluatorCriterion

- Kind: structure
- A condition that a case meets when its score for the evaluator is at least minScore, at most maxScore, or its label is one of passLabels.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `evaluatorId` | string | yes | length 1..256; pattern `^[A-Za-z0-9._:/-]+$` | The ID of the evaluator to check. Must be one of the run's evaluators. |
| `threshold` | [RuleThreshold](shapes-2.md#rulethreshold) | yes |  | The minimum score, the maximum score or the passing labels for the evaluator. |

### Evidence

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. A single per-occurrence evidence sample retained for an anomaly episode. Sensitive customer content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `startedAt` | timestamp | no |  | Start of the window these figures cover. |
| `endedAt` | timestamp | no |  | End of the window these figures cover. |
| `measurement` | [EvidenceMeasurement](shapes-1.md#evidencemeasurement) | no |  | What was measured in this window and how it compared to expectation. |
| `detector` | string | no | length 1..64 | The rule that raised this occurrence. May differ between occurrences in the same episode. |
| `source` | string | no | length 1..64 | What the figures were computed from. |
| `sampledFraction` | double | no | range 0..1 | The trace sampling rate: the share of the service's calls that its raw spans kept, measured over the last hour against a view that counts every call. When `source` is "raw", this is the lowest share measured against any of the service's views. When `source` names a view, it is the share measured against that view. Absent when the view it is measured against (for raw evidence, every view of the service) counted too few calls in the last hour. Present only on trace evidence. |
| `topContributors` | list<[TopContributor](shapes-2.md#topcontributor)> | no | length 0..10; sensitive | What accounted for the anomalous excess, by dimension. |
| `omittedContributors` | integer | no | range 0.. | Contributors with excess beyond those listed in topContributors. |
| `telemetrySamples` | list<[TelemetrySample](shapes-2.md#telemetrysample)> | no | length 0..5; sensitive | Telemetry recorded in this window. May be absent on older occurrences even when the signal type produces samples, because the total retained per anomaly is bounded and the most recent occurrences are kept. |
| `signalDetails` | [EvidenceDetails](shapes-2.md#evidencedetails) | no |  | Fields specific to the signal type. |

### EvidenceDetails

- Kind: union
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. Fields specific to the signal type an evidence window was recorded for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `log` | [LogEvidenceDetails](shapes-1.md#logevidencedetails) | no | sensitive |  |
| `metric` | [MetricEvidenceDetails](shapes-1.md#metricevidencedetails) | no | sensitive |  |
| `trace` | [TraceEvidenceDetails](shapes-2.md#traceevidencedetails) | no | sensitive |  |

### ExperimentCaseResult

- Kind: structure
- The result of running and scoring one dataset case in a run, as reported with PutExperimentRunResults.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `caseId` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_.:/-]+$` | The ID of the dataset case. Each case can appear at most once in a request. |
| `sessionId` | string | no | length 1..256; pattern `^[^\p{C}]+$` | The ID of the session in which the target ran the case. |
| `executionStatus` | [CaseExecutionStatus](shapes-1.md#caseexecutionstatus) | yes |  | The outcome of running the case against the target, before scoring. |
| `statusReason` | [CaseStatusReason](shapes-1.md#casestatusreason) | no |  | The reason for the execution status. Required when executionStatus is TARGET_ERROR or TIMED_OUT, optional for NOT_RUN, and absent for COMPLETED. |
| `turns` | list<[CaseTurn](shapes-2.md#caseturn)> | no | length ..50 | The turns of the case, up to 50, in the order they ran. |
| `evaluators` | list<[CaseEvaluatorResult](shapes-2.md#caseevaluatorresult)> | no | length ..20 | The evaluator results for the case, up to 20. Each entry refers to one of the run's evaluators. |

### ExperimentEvaluator

- Kind: structure
- An evaluator that a run is scored with.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `evaluatorId` | string | yes | length 1..256; pattern `^[A-Za-z0-9._:/-]+$` | The ID of the evaluator, unique among the run's evaluators. The run's rule and case results refer to the evaluator by this ID. |
| `ratingScale` | [RatingScale](shapes-2.md#ratingscale) | no |  | The kind of result the evaluator produces. Must be NUMERIC when the run's rule has an evaluatorAverage gate on this evaluator. When set, a case criterion's threshold must match it: minScore or maxScore for NUMERIC, passLabels for CATEGORICAL. |
| `scoreDirection` | [ScoreDirection](shapes-2.md#scoredirection) | no |  | Whether a higher or a lower score is better for the evaluator. The default is HIGHER_IS_BETTER. A case criterion and an evaluatorAverage gate on this evaluator must follow it: minScore and min for HIGHER_IS_BETTER, maxScore and max for LOWER_IS_BETTER. When the run is compared with a control, a score that moves the other way counts as a regression. Not valid when ratingScale is CATEGORICAL. |

### ExperimentProducer

- Kind: structure
- The tool or system that runs a reported run's cases and reports their results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kind` | [ProducerKind](shapes-2.md#producerkind) | yes |  | The kind of producer. |
| `name` | string | yes | length 1..128; pattern `^[^\p{C}]+$` | The name of the producer, from 1 to 128 characters. |
| `version` | string | no | length 1..64; pattern `^[^\p{C}]+$` | The version of the producer, from 1 to 64 characters. |
| `externalId` | string | no | length 1..256; pattern `^[^\p{C}]+$` | The ID of the job in the producing system, such as a CI run ID. |

### ExperimentRule

- Kind: structure
- The pass criteria for a run, set on StartExperimentRun or on the PutExperimentRunResults call that creates the run. A case passes when every case criterion holds; the run passes when every gate holds.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `source` | [RuleSource](shapes-2.md#rulesource) | yes |  | The origin of the rule. Informational only; it does not change how the rule is applied. |
| `name` | string | no | length 1..256; pattern `^[^\p{C}]+$` | The name of the rule, from 1 to 256 characters. |
| `caseCriteria` | list<[CaseCriterion](shapes-2.md#casecriterion)> | no | length ..20 | The conditions each case must meet to pass, up to 20. May be empty when the rule gates only on run-level metrics. |
| `gates` | list<[RunGate](shapes-2.md#rungate)> | yes | length 1..20 | The run-level checks the run must meet to pass, from 1 to 20. |
| `contentHash` | string | no | pattern `^sha256:[0-9a-f]{64}$` | A SHA-256 hash of the rule's caseCriteria and gates, in the form sha256:\<64 hex digits>. Output only; ignored on input. Member order and explicit default values do not affect the hash; list order does. |

### ExperimentTarget

- Kind: structure
- The target that an experiment tests. Each run specifies the version of the target it tests.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..256; pattern `^[^\p{C}]+$` | A display name for the target. |
| `serviceName` | string | yes | length 1..256; pattern `^[^\p{C}'\\]+$` | The service.name of the target's spans. Copied, with environment, into every case and run record. Control characters, apostrophes and backslashes are not allowed, because this value and environment are matched against span attributes and interpolated into telemetry query filters. |
| `environment` | string | yes | length 1..256; pattern `^[^\p{C}'\\]+$` | The environment the target runs in, for example beta or prod. Copied, with serviceName, into every case and run record. |
| `definition` | [TargetDefinition](shapes-2.md#targetdefinition) | yes |  | The kind of target and its identity. Cannot be changed after the experiment is created. |

### Integration

- Kind: structure
- A connection between CloudWatch and an external system — such as a source of telemetry or configuration data, a messaging destination, or a model provider.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `integrationId` | string | yes |  | The unique identifier of the integration. |
| `integrationArn` | string | no |  | The Amazon Resource Name (ARN) of the integration. |
| `integrationType` | [IntegrationType](shapes-1.md#integrationtype) | yes |  |  |
| `name` | string | yes |  | The customer-provided name of the integration. |
| `status` | [IntegrationStatus](shapes-1.md#integrationstatus) | yes |  |  |
| `authType` | [AuthType](shapes-1.md#authtype) | no |  |  |
| `credentialArn` | string | no |  | The Amazon Resource Name (ARN) of the secret that stores the integration's credentials. |
| `roleArn` | string | no |  | The Amazon Resource Name (ARN) of the IAM role that CloudWatch assumes to access the external system. |
| `integrationAttributes` | map<string, string> | no |  | Provider-specific key/value attributes that configure the integration. |
| `authorizationUrl` | string | no |  | The URL the customer visits to authorize the integration. Present while an OAuth authorization is pending. |
| `errorMessage` | string | no |  | A human-readable description of why the integration is in an ERROR or FAILED state. Present only when the integration has failed. |
| `createdAt` | timestamp | no |  | The time at which the integration was created. |
| `updatedAt` | timestamp | no |  | The time at which the integration was last updated. |
| `scope` | [Scope](shapes-2.md#scope) | no |  | Whether this integration is account-scoped (ACCOUNT, customer-created) or organization-scoped (ORGANIZATION, created by an org-enablement rule). Absent on legacy records is treated as ACCOUNT. |

### Metadata

- Kind: structure
- Descriptive information about a context graph node or edge, as opposed to its identity and structure. Returned only when the request sets includeMetadata.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metrics` | list<[MetricMetadata](shapes-1.md#metricmetadata)> | no | length 0..50 | The metrics observed on the element. |
| `semantics` | [NodeSemantics](shapes-1.md#nodesemantics) | no |  | Semantic description of the node. Absent on an edge, because semantics describe a service rather than a relationship. |
| `logs` | list<[LogMetadata](shapes-1.md#logmetadata)> | no | length 0..10 | LOGS query selectors: a list of blocks to OR together, each block an AND of exact store column to raw value. Present on node metadata only — edges carry trace selectors. Returned when the request sets includeMetadata. |
| `traces` | list<[TraceMetadata](shapes-2.md#tracemetadata)> | no | length 0..10 | TRACES query selectors, same block shape as the logs selectors. Present on both node and edge metadata. Returned when the request sets includeMetadata. |
| `profiles` | list<[ProfileMetadata](shapes-2.md#profilemetadata)> | no | length 0..10 | Profile query selectors. Attributes within one block are ANDed, and blocks are ORed. Present on nodes only. Label names and values match the Profile query API exactly. Returned when the request sets includeMetadata. |

### Node

- Kind: structure
- A node in the context graph representing a service, resource, or remote service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeId` | string | no | length 1..256 | The unique identifier of the node within the context graph. |
| `nodeType` | [NodeType](shapes-1.md#nodetype) | no |  | Whether the node is a service, a resource, or a remote service. |
| `name` | string | no | length 1..512 | The primary display name of the node. |
| `alternateNames` | list<string> | no | length 0..50 | Other names this node was observed under. A node that merged across sources reports one resolved name, and the names it was merged away from appear here. |
| `tags` | map<string, string> | no | length 0..50 | The tags observed on the underlying resource. |
| `nodeProperties` | [NodeProperties](shapes-1.md#nodeproperties) | no |  | Identity attributes promoted out of the flat attribute map onto typed members. |
| `telemetryAttributes` | map<string, string> | no | length 0..100 | The node's OpenTelemetry (OTel) attributes, as emitted by telemetry — the raw values, as opposed to the normalized `nodeProperties`. A key promoted onto a `nodeProperties` member is removed here, so no value appears twice. |
| `operationDetails` | map<string, list<map<string, string>>> | no | length 0..50 | The operations observed on this node, keyed by operation name. Each value lists the dimension sets that identify the metric series for that operation. |
| `signalTypes` | list<[Signal](shapes-2.md#signal)> | no | length 0..6 | The kinds of telemetry signal observed on this node. |
| `sources` | list<[Source](shapes-2.md#source)> | no | length 0..20 | The discovery sources that contributed this node. |
| `metadata` | [Metadata](shapes-2.md#metadata) | no |  | Descriptive metadata about the node. Present only when the request sets includeMetadata. |
| `firstObservedAt` | timestamp | no |  | When this node was first observed (UTC), at minute granularity. For a node that merged across sources, this is the earliest value any source reported. |
| `lastObservedAt` | timestamp | no |  | When this node was most recently observed (UTC), at minute granularity. For a node that merged across sources, this is the latest value any source reported. |
| `edges` | list<[Edge](shapes-2.md#edge)> | no | length 0..5000 | Outbound edges originating from this node. Each edge carries its `from`. |

### NodeFilters

- Kind: structure
- Criteria for selecting nodes in a context graph query.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeId` | string | no | length 1..256 | Match only the node with this identifier. |
| `nodeType` | [NodeType](shapes-1.md#nodetype) | no |  | Match only nodes of this type. |
| `name` | string | no | length 1..512 | Match only nodes with this name. |
| `tags` | list<[KeyFilter](shapes-1.md#keyfilter)> | no | length 1..5 | Match nodes by the tags on the underlying resource. |
| `telemetryAttributes` | list<[KeyFilter](shapes-1.md#keyfilter)> | no | length 1..5 | Match nodes by their OpenTelemetry (OTel) telemetry attributes. |
| `region` | list<string> | no | length 0..50 | Match nodes in any of these regions. |
| `cloudProvider` | list<string> | no | length 0..50 | Match nodes on any of these cloud providers. |
| `sourceAccountId` | list<string> | no | length 0..50 | Match nodes discovered from telemetry produced by any of these accounts. |
| `namespace` | list<string> | no | length 0..50 | Match nodes in any of these logical service groupings. |
| `category` | list<[NodeCategory](shapes-1.md#nodecategory)> | no | length 0..4 | Match nodes of any of these categories. |
| `stage` | list<string> | no | length 0..50 | Match nodes observed in any of these deployment environments. |
| `sources` | list<[Source](shapes-2.md#source)> | no | length 0..20 | Match nodes contributed by any of these discovery sources. |

### Observation

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. An issue that Observations raises from correlated anomalies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `observationId` | string | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The unique identifier of the observation. |
| `accountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The account the observation belongs to. |
| `title` | string | yes | sensitive | A short human-readable headline for the observation. |
| `summary` | string | yes | sensitive | A human-readable summary of what was found. |
| `severity` | [ObservationSeverity](shapes-1.md#observationseverity) | yes |  | The severity assigned to the observation. |
| `status` | [ObservationStatus](shapes-1.md#observationstatus) | yes |  | The current status of the observation. |
| `reasoning` | string | yes | sensitive | The explanation of how the correlated anomalies led to this observation. It is either plain text, or a JSON array written as a string, where each element is an object with a statement and the anomalyIds that statement is based on, in the order of the explanation. It is the array form only if it parses as a JSON array of objects, each with a statement; any other value is plain text. The value can be empty. |
| `anomalies` | list<string> | yes | length 0..100; sensitive | The identifiers of the anomalies this observation correlates. At most 100 are listed: when it correlates more, the 100 most recent. |
| `affectedNodes` | list<[ObservationNode](shapes-1.md#observationnode)> | no | length 0..100; sensitive | The nodes this observation affects. |
| `relatedChanges` | list<[RelatedChange](shapes-2.md#relatedchange)> | no | length 0..50; sensitive | The changes that the observation cites as related, oldest first. A change tied to more than one node appears once for each node, with the same changeId. At most 50 are listed: when the observation cites more, the 50 oldest. Absent when it cites none. |
| `createdAt` | timestamp | yes |  | When the observation was created. |
| `updatedAt` | timestamp | yes |  | When the observation was last modified. |

### OmniSlo

- Kind: structure
- A service level objective: a reliability target for a service, measured over a time window, for example 99.9 percent of checkout requests succeed over a rolling 30 days.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_.@~()-]+$` | The display name of the SLO. |
| `sloId` | string | yes | length 32..32; pattern `^[0-9a-f]{32}$` | The stable identifier of the SLO, used to address it in every operation. |
| `description` | string | no | length 0..1024; pattern `^[\p{L}\p{N} _.,:/=+\-@%~()]*$` | An optional description of the SLO. |
| `accountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | The AWS account ID that owns the SLO. |
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the space that owns the SLO. |
| `serviceAttributes` | [SloServiceAttributes](shapes-2.md#sloserviceattributes) | no |  | The service the SLO is about. Absent when the SLO has none. Descriptive only: never used for authorization. |
| `sli` | [Sli](shapes-2.md#sli) | yes |  | What the SLO measures. |
| `objective` | [SloObjective](shapes-2.md#sloobjective) | yes |  | The reliability target, the warning threshold and the window the target is measured over. |
| `revision` | integer | yes |  | Increments when the SLI changes, including its period length. Marks the point at which the window totals restarted. |
| `state` | [SloStateInfo](shapes-2.md#slostateinfo) | no |  | The current state of the SLO. Read-only and system-managed. Absent when the SLO has not been evaluated yet. |
| `updatedAt` | timestamp | yes |  | The timestamp when the SLO was last updated. |
| `sloArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The Amazon Resource Name (ARN) of the SLO. |

### OmniSloSummary

- Kind: structure
- A summary of an SLO, returned by ListOmniSlos. It omits the definition; use GetOmniSlo for it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_.@~()-]+$` | The display name of the SLO. |
| `sloId` | string | yes | length 32..32; pattern `^[0-9a-f]{32}$` | The stable identifier of the SLO. |
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of the space that owns the SLO. |
| `serviceAttributes` | [SloServiceAttributes](shapes-2.md#sloserviceattributes) | no |  | The service the SLO is about. Absent when the SLO has none. |
| `objective` | [SloObjective](shapes-2.md#sloobjective) | no |  | The target, warning ratio and time window of the SLO, so a list page can show them without a GetOmniSlo per item. |
| `state` | [SloStateInfo](shapes-2.md#slostateinfo) | no |  | The current state of the SLO. Absent when the SLO has not been evaluated yet. |
| `updatedAt` | timestamp | yes |  | The timestamp when the SLO was last updated. |
| `sloArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The Amazon Resource Name (ARN) of the SLO. |

### ProducerKind

- Kind: enum
- The kind of producer that reported a run. Reported runs only.

| Value | Description |
|---|---|
| `SDK` | The run's results are reported through an SDK. |
| `CUSTOM` | The run's results are reported by a custom producer, such as the caller's own tool or script. |

### ProfileMetadata

- Kind: structure
- One exact Profile query selector on a context graph node.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attributes` | map<string, string> | no | length 0..10 |  |

### ProvisioningRole

- Kind: structure
- The provisioning role in an organization member account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..2048; pattern `^arn:.+$` | The ARN of the provisioning role in the target account. |

### QueryLanguage

- Kind: enum
- Query language for an alert rule expression.

| Value | Description |
|---|---|
| `SQL` | SQL query language. |
| `PROMQL` | PromQL query language. |

### QueryStatistics

- Kind: structure
- Statistics about a telemetry query execution.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bytesScanned` | double | no |  | The number of bytes scanned by the query. |
| `percentComplete` | integer | no |  | The percentage of the query that has completed. |
| `recordsScanned` | long | no |  | The total number of records scanned. |
| `recordsMatched` | long | no |  | The number of records that matched the query criteria. |
| `partialResults` | [PartialResults](shapes-1.md#partialresults) | no |  | Information about whether the query returned partial results. |

### QueryStatus

- Kind: enum
- The current status of a telemetry query.

| Value | Description |
|---|---|
| `Running` |  |
| `Failed` |  |
| `Complete` |  |
| `Cancelled` |  |

### RatingScale

- Kind: enum
- The kind of result an evaluator produces.

| Value | Description |
|---|---|
| `NUMERIC` | The evaluator produces a numeric score. |
| `CATEGORICAL` | The evaluator produces a label. |

### RelatedChange

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. A change that an observation cites as related.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `changeId` | string | yes | length 1..64; pattern `^[a-z0-9]{1,64}$` | The identifier of the change. |
| `changedAt` | timestamp | yes |  | When the change happened at its source. |
| `type` | [RelatedChangeType](shapes-2.md#relatedchangetype) | yes |  | The kind of change. |
| `source` | string | yes | length 1..64 | The system that reported the change. |
| `summary` | string | yes | sensitive | One line on what the change did. |
| `node` | [ObservationNode](shapes-1.md#observationnode) | yes |  | The node where the change happened, in the same shape as an affected node. |

### RelatedChangeType

- Kind: enum
- The kind of a related change.

| Value | Description |
|---|---|
| `DEPLOY` |  |
| `CONFIG_CHANGE` |  |

### ReportedRunInfo

- Kind: structure
- The definition of a reported run. Required on the PutExperimentRunResults call that creates the run; optional on later calls, where it must match (RUN_DEFINITION_MISMATCH).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `producer` | [ExperimentProducer](shapes-2.md#experimentproducer) | yes |  | The tool or system that runs the cases and reports their results. |
| `rule` | [ExperimentRule](shapes-2.md#experimentrule) | no |  | The rule to check the run against. Optional; with a rule, the run gets a verdict when it completes. |
| `control` | [ControlSource](shapes-2.md#controlsource) | no |  | An earlier run to compare this run with. Only runId or latestPassed is supported (CONTROL_TARGET_UNSUPPORTED for target). Required by rules that use vsControl bounds or paired metrics. |
| `evaluators` | list<[ExperimentEvaluator](shapes-2.md#experimentevaluator)> | no | length 1..20 | The evaluators the run is scored with, from 1 to 20. Required on the creating call. The rule and every reported case can name only these evaluators. Later calls must repeat it exactly or omit the run block (RUN_DEFINITION_MISMATCH). |
| `target` | [TargetConfig](shapes-2.md#targetconfig) | no |  | The version of the experiment's target that the run tested. Must be the same kind as the experiment's target. |
| `dataset` | [ExperimentRunDataset](shapes-1.md#experimentrundataset) | yes |  | The dataset the run tested. Required on the creating call, with its identity and caseCount. Later calls must repeat it exactly or omit the run block (RUN_DEFINITION_MISMATCH). |
| `metadata` | map<string, string> | no | length ..50 | Key-value facts about what the run tested, beyond the target and dataset versions. |
| `description` | string | no | length 0..1024; pattern `^[^\p{C}]*$`; sensitive | A description of what the run is for, up to 1024 characters with no control characters. Later calls must repeat it exactly or omit the run block (RUN_DEFINITION_MISMATCH). |
| `startedAt` | timestamp | no |  | The time when the producer started the run, if it began before the first PutExperimentRunResults call. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The specified resource does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `resourceType` | string | no |  | The type of the resource that could not be found. Not always present. |
| `resourceId` | string | no |  | The identifier of the resource that could not be found. Not always present. |
| `errorCode` | string | no |  | The error code associated with the failure. |

### ResourceScope

- Kind: structure
- A single resource scope entry within an AccessGrant. Associates a resource type with optional ARN patterns, tag conditions, and row-level filters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceType` | string | yes |  | Resource type name (e.g., "DataSet", "OmniDashboard"). |
| `resourceArns` | list<string> | no | length ..5 | Specific resource ARNs or ARN patterns. When set, actions are limited to these resources. When absent, defaults to "\*". |
| `tags` | map<string, string> | no | length ..3 | Tag-based conditions for dynamic resource scoping. Access applies only to resources carrying all of the specified tag key/value pairs. |
| `signalTypes` | list<[SignalType](shapes-2.md#signaltype)> | no | length 1..3 | Signal types this scope's row filtering applies to. Required when rowScopeGroups is set. |
| `rowScopeGroups` | list<list<[RowScope](shapes-2.md#rowscope)>> | no | length 1..20 | Row-level filters for this scope, as an OR of AND-groups: a row is visible when it matches every filter in any one group. Requires signalTypes. Row filters are additive across a principal's matching grants. A signal type with no matching group is unrestricted, and when rowScopeGroups is omitted all rows are visible for all signal types. |

### RowScope

- Kind: structure
- A single additive row-level filter on an AccessGrant. A row is visible when its value for the given field matches the filter's values. Row filters are additive: the visible rows are the union of all row filters across a principal's matching grants.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `field` | string | yes | length 1..256 | The field (column) the allowlist applies to (e.g., "serviceName", "accountId"). |
| `operator` | [RowScopeOperator](shapes-2.md#rowscopeoperator) | yes |  | Match operator applied to this filter's values. |
| `values` | list<string> | yes | length 1..100 | The values the field is matched against. |

### RowScopeOperator

- Kind: enum
- Match operator for a row-scope filter. Only IN is supported.

| Value | Description |
|---|---|
| `IN` | The field value must be one of the listed values. |

### Rule

- Kind: union
- Top-level rule definition. Exactly one member is set. Rule members are optional at the Smithy level to support PATCH semantics on UpdateAlert. Both rule kinds apply only the sub-blocks supplied; a present block replaces that block whole. CreateAlert requires a complete rule through service-side validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `telemetryRule` | [TelemetryRule](shapes-2.md#telemetryrule) | no |  | The telemetry-based rule definition. |
| `sloRule` | [SloRule](shapes-2.md#slorule) | no |  | An alert on the burn rate or the error budget of a service level objective (SLO) in the same space. On UpdateAlert, omitted members stay unchanged and a supplied block replaces that block whole. An alert cannot switch between telemetryRule and sloRule. |

### RuleSource

- Kind: enum
- The origin of a rule. Informational only; the rule's caseCriteria and gates apply regardless of source.

| Value | Description |
|---|---|
| `FILE` | The rule was read from a rule file in the code repository. |
| `INLINE` | The rule was defined in the request or in the console. |

### RuleThreshold

- Kind: union
- The pass threshold for an evaluator. Specify exactly one of minScore, for a numeric evaluator whose scoreDirection is HIGHER_IS_BETTER, maxScore, for a numeric evaluator whose scoreDirection is LOWER_IS_BETTER, or passLabels, for a categorical evaluator.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `minScore` | double | no |  | The minimum passing score, for a numeric evaluator. A finite number from -1e9 to 1e9. |
| `maxScore` | double | no |  | The maximum passing score, for a numeric evaluator whose scoreDirection is LOWER_IS_BETTER. A finite number from -1e9 to 1e9. |
| `passLabels` | list<string> | no | length 1..16 | The labels that pass, for a categorical evaluator. From 1 to 16 labels, each up to 256 characters. |

### RunGate

- Kind: structure
- A run-level check, made of a metric and the bound it must meet.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metric` | [RunMetric](shapes-2.md#runmetric) | yes |  | The metric the gate measures over the run's cases. |
| `bound` | [GateBound](shapes-1.md#gatebound) | no |  | The bound the metric must meet for the gate to hold. Required for every metric except regressedScores, which takes no bound (RULE_BOUND_INVALID if it has one, FIELD_REQUIRED if another metric has none). |

### RunMetric

- Kind: union
- A metric that a gate measures over the run's cases.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `passRate` | unit | no |  | The share of cases that pass. Higher is better. |
| `notScoredRate` | unit | no |  | The share of cases with no score. Lower is better. When no min or max gate names this metric, a max of 0.05 applies; a vsControl gate on it does not replace that default. |
| `evaluatorAverage` | [EvaluatorRef](shapes-1.md#evaluatorref) | no |  | The average score of a numeric evaluator. Higher is better, so the gate takes min, unless the evaluator's scoreDirection is LOWER_IS_BETTER, when it takes max. |
| `regressedCases` | unit | no |  | The cases that pass on the control and fail on the target, of the cases both runs have, each judged on both sides by the rule's criteria on the evaluators both runs have. Lower is better. Requires a control (RULE_CONTROL_REQUIRED). |
| `fixedCases` | unit | no |  | The cases that fail on the control and pass on the target, of the cases both runs have, each judged on both sides by the rule's criteria on the evaluators both runs have. Higher is better. Requires a control (RULE_CONTROL_REQUIRED). |
| `regressedScores` | unit | no |  | Fails the run when, for any case that both runs scored, on any evaluator that both runs have, the target scored worse than the control: lower, or higher for an evaluator whose scoreDirection is LOWER_IS_BETTER on the target run. Requires a control (RULE_CONTROL_REQUIRED). Takes no bound. |
| `unpairedCaseRate` | unit | no |  | The share of cases that are not judged on both the target and the control. Lower is better. Requires a control (RULE_CONTROL_REQUIRED). Checked only when the rule has a gate on it: comparing with a control adds no gate. |

### RunRole

- Kind: enum
- Whether a run is the run under test or a live control run started for it.

| Value | Description |
|---|---|
| `TARGET` | The run under test. |
| `CONTROL` | A live control run. It keeps the target's full rule but never has a verdict or checks. |

### RunTraceStats

- Kind: structure
- Statistics from the agent's spans for a run's cases, read after the run ended. Informational only; it is never used for the verdict or for access control. Only spans from the service of the experiment's target are read, and for reported runs, only from its environment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [TraceStatsStatus](shapes-2.md#tracestatsstatus) | yes |  | The status of the stats. PENDING from the end of the run until they are computed, usually a minute or two and up to about 15 minutes while the run's spans are still arriving. |
| `statusReason` | [TraceStatsStatusReason](shapes-2.md#tracestatsstatusreason) | no |  | Why the stats are UNAVAILABLE. Absent otherwise. |
| `casesRead` | integer | no | range 0..1000 | The number of cases with a traced turn that were read. All such cases, up to 1,000; beyond that, the 1,000 whose caseId has the smallest SHA-256 hash, or fewer when their turns exceed 10,000 traces. |
| `sampled` | boolean | no |  | Whether the run had more cases with a traced turn than casesRead. |
| `casesWithSpans` | integer | no | range 0..1000 | The number of cases read that had at least one of the agent's spans. Every value in attributes and metrics is computed over these cases. |
| `attributes` | list<[TraceAttributeStats](shapes-2.md#traceattributestats)> | no | length ..20 | The values each span attribute took across the cases with spans, up to 20 attributes. |
| `metrics` | list<[TraceMetricStats](shapes-2.md#tracemetricstats)> | no | length ..20 | Per-case metrics, with their statistics across the cases with spans, up to 20 metrics. |
| `computedAt` | timestamp | no |  | The time when the stats were computed. |

### Scope

- Kind: enum
- Whether an integration is account-scoped (customer-created) or organization-scoped (created by an org-enablement rule on behalf of the destination account). Mirrors the {@code Scope} discriminator used by CloudWatch Centralization / Observability Admin.

| Value | Description |
|---|---|
| `ACCOUNT` |  |
| `ORGANIZATION` |  |

### ScopedActions

- Kind: structure
- A group of actions within an access grant, together with the resource scopes and context conditions that apply to exactly those actions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `actions` | list<string> | yes | length 1..50 | The actions this group applies to. |
| `resources` | list<[ResourceScope](shapes-2.md#resourcescope)> | no | length ..10 | Optional resource scopes constraining these actions to specific resources. |
| `contextConditions` | map<string, list<string>> | no | length ..10 | Optional context conditions for fine-grained access control on these actions. |

### ScoreDirection

- Kind: enum
- Whether a higher or a lower score is better for an evaluator.

| Value | Description |
|---|---|
| `HIGHER_IS_BETTER` | A higher score is a better result. |
| `LOWER_IS_BETTER` | A lower score is a better result. |

### ScoringError

- Kind: structure
- Why an evaluator produced no result for a case.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [ScoringErrorCode](shapes-2.md#scoringerrorcode) | yes |  | The reason the evaluator produced no result. |

### ScoringErrorCode

- Kind: enum
- Why an evaluator produced no result for a case.

| Value | Description |
|---|---|
| `SCORING_THROTTLED` | Scoring was throttled. |
| `SCORING_ERROR` | Scoring failed. |
| `EVALUATOR_ERROR` | The evaluator returned an error. |
| `SPANS_MISSING` | No spans were found for the case. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- A service quota was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### SessionSummary

- Kind: structure
- Summary information about a query session, including its identifier, name, and activity timestamps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | yes |  | The unique ID of the session. |
| `createdAt` | timestamp | no |  | The timestamp when the session was created. |
| `lastActivityAt` | timestamp | no |  | The timestamp of the most recent activity in the session. |
| `sessionName` | string | no | length 1..128; pattern `^([a-zA-Z0-9_-]+\|/aws/[a-zA-Z0-9_-]+(/[a-zA-Z0-9_-]+)?)$` | The human-readable name of the session. Names under `/aws/` are reserved for service integrations. |

### Severity

- Kind: enum
- Severity levels for detected anomalies. These values are lowercase, and observation severities (ObservationSeverity) are uppercase. Anomalies also carry an info level, which observations do not.

| Value | Description |
|---|---|
| `info` |  |
| `low` |  |
| `medium` |  |
| `high` |  |
| `critical` |  |

### Signal

- Kind: enum
- Signal enum for context graph queries.

| Value | Description |
|---|---|
| `LOGS` |  |
| `METRICS` |  |
| `TRACES` |  |
| `CONFIG` |  |
| `UNKNOWN` |  |
| `PROFILES` | The element has observed profiling data. Recently ingested profiles may not be queryable yet. |

### SignalType

- Kind: enum
- Telemetry signal type that row-scoped access control applies to.

| Value | Description |
|---|---|
| `LOGS` | Log signal type. |
| `TRACES` | Trace signal type. |

### Sli

- Kind: union
- What an SLO measures. Exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `events` | [SliEvents](shapes-2.md#slievents) | no |  | Request-based: the share of events that were good, out of all events. |
| `periods` | [SliPeriods](shapes-2.md#sliperiods) | no |  | Time-slice: the share of periods that were good. |

### SliEvents

- Kind: structure
- A request-based SLI. Provide total and exactly one of bad or good. When good is provided, bad is derived as total minus good. Each query must aggregate to a single series and count events over whatever range it is given, because the service chooses the range it substitutes for the interval placeholder.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bad` | [AlertRuleQuery](shapes-2.md#alertrulequery) | no |  | Query counting bad events over the given range. |
| `good` | [AlertRuleQuery](shapes-2.md#alertrulequery) | no |  | Query counting good events over the given range. |
| `total` | [AlertRuleQuery](shapes-2.md#alertrulequery) | yes |  | Query counting all events over the given range. |

### SliPeriodCondition

- Kind: structure
- The comparison that judges one period of a time-slice SLI.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `comparator` | [Comparator](shapes-1.md#comparator) | yes |  | The comparison applied to the period's value. |
| `threshold` | double | yes |  | The value the period's result is compared against. |

### SliPeriods

- Kind: structure
- A time-slice SLI. The query produces one value per period, and each period is judged good or bad against a threshold. Provide exactly one of good or bad. A period whose query returns no data is held for up to an hour in case its data arrives late. If it is still empty after that, it counts as good and is added to the total. Periods that are never evaluated, because evaluation stopped for longer than the catch-up limit, count as neither good nor bad.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `periodMinutes` | integer | no |  | The length of each period in minutes, aligned to the clock: 1 or 5. Defaults to 1. The error budget is counted in periods. |
| `query` | [AlertRuleQuery](shapes-2.md#alertrulequery) | yes |  | Query for the per-period value, such as a p99 latency or a success ratio, evaluated once per period over that period's data only. |
| `good` | [SliPeriodCondition](shapes-2.md#sliperiodcondition) | no |  | A period is good when its value meets this condition. |
| `bad` | [SliPeriodCondition](shapes-2.md#sliperiodcondition) | no |  | A period is bad when its value meets this condition. |

### SloAlertCondition

- Kind: union
- The condition of an SLO alert. Exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `burnRate` | [SloBurnRateCondition](shapes-2.md#sloburnratecondition) | no |  | Fire on how fast the error budget is being spent. |
| `errorBudget` | [SloErrorBudgetCondition](shapes-2.md#sloerrorbudgetcondition) | no |  | Fire on how much of the error budget has been spent. |

### SloBudgetUnit

- Kind: enum
- The unit an error budget is counted in.

| Value | Description |
|---|---|
| `EVENTS` | Counted in events, for request-based SLIs. |
| `PERIODS` | Counted in periods, for time-slice SLIs. |

### SloBurnRateCondition

- Kind: structure
- A burn-rate condition. With a single window, the burn rate over windowMinutes is compared with the thresholds. With a short window as well, the lower of the two burn rates is compared, so the alert fires only when both windows breach. At least one threshold is required; each is breached at or above its value. CRITICAL takes precedence over WARNING.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `windowMinutes` | integer | yes | range 5..10080 | The burn-rate window in multiples of 5 minutes, from 5 through 10080 (7 days). |
| `shortWindowMinutes` | integer | no | range 5..10080 | The short window of a pair, in multiples of 5 minutes from 5 through 10080 and shorter than windowMinutes. Omit for a single window. Recommended pairs are 60/5, 360/30, 1440/60 and 4320/360. |
| `warningThreshold` | double | no |  | The alert is WARNING when the burn rate reaches or exceeds this multiple of the sustainable rate. Greater than 0. |
| `criticalThreshold` | double | no |  | The alert is CRITICAL when the burn rate reaches or exceeds this multiple of the sustainable rate. Greater than 0, and greater than warningThreshold when both are set. |

### SloCalendarUnit

- Kind: enum
- The calendar unit of an SLO window.

| Value | Description |
|---|---|
| `WEEK` | A calendar week. |
| `MONTH` | A calendar month. |

### SloCalendarWindow

- Kind: structure
- A calendar window that restarts at each week or month boundary.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `unit` | [SloCalendarUnit](shapes-2.md#slocalendarunit) | yes |  | The calendar unit of the window. |
| `weekStartDay` | [SloWeekDay](shapes-2.md#sloweekday) | no |  | The day a week starts on. Allowed only when the unit is WEEK. Defaults to MONDAY. |
| `timeZone` | string | no |  | The IANA time zone that defines the period boundaries, such as Europe/London. Defaults to UTC. |

### SloErrorBudget

- Kind: structure
- The error budget of an SLO over its window so far.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `unit` | [SloBudgetUnit](shapes-2.md#slobudgetunit) | yes |  | Whether the budget is counted in events or in periods. |
| `total` | double | no |  | The budget allowed in the window so far. |
| `consumed` | double | no |  | The budget spent in the window so far. |

### SloErrorBudgetCondition

- Kind: structure
- An error-budget condition on the share of the error budget consumed over the SLO's window, from 0 to 1. At least one threshold is required; each is breached at or above its value. A criticalThreshold of 1 fires when the SLO itself misses its target.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `warningThreshold` | double | no |  | The alert is WARNING when the consumed ratio reaches or exceeds this value. Greater than 0 and at most 1. |
| `criticalThreshold` | double | no |  | The alert is CRITICAL when the consumed ratio reaches or exceeds this value. Greater than 0 and at most 1, and greater than warningThreshold when both are set. |

### SloFilterCriteria

- Kind: structure
- Filters for ListOmniSlos. All members are optional, and each omitted member is unconstrained. At most one of names, namePrefix and ids may be provided. The remaining members combine with AND.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `namePrefix` | string | no | length 1..256; pattern `^[a-zA-Z0-9_.@~()-]+$` | SLOs whose name starts with this prefix. Mutually exclusive with names and ids. |
| `names` | list<string> | no | length 1..50 | SLOs whose name exactly matches any entry. Mutually exclusive with namePrefix and ids. |
| `ids` | list<string> | no | length 1..50 | SLOs whose sloId exactly matches any entry. Mutually exclusive with names and namePrefix. |
| `stateValue` | list<[SloState](shapes-2.md#slostate)> | no | length 1..4 | SLOs currently in any of these states. |

### SloObjective

- Kind: structure
- The reliability target of an SLO.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `target` | double | yes |  | The target attainment as a percentage, greater than 0 and less than 100, with at most three decimal places. For example, 99.9. |
| `warningBudgetConsumedRatio` | double | no |  | The share of the error budget consumed at which the SLO enters the WARNING state, greater than 0 and less than 1. There is no default: when absent, the SLO is never WARNING. |
| `timeWindow` | [SloTimeWindow](shapes-2.md#slotimewindow) | yes |  | The window the target is measured over. Together with the target it defines the error budget. |

### SloReport

- Kind: structure
- The current measurements of one SLO. The figures are absent when the SLO is in the NODATA state, when nothing was counted in its window, or when its figures are not fresh; the state and measuredAt are always present.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sloId` | string | yes | length 32..32; pattern `^[0-9a-f]{32}$` | The identifier of the SLO, as requested. |
| `state` | [SloReportState](shapes-2.md#sloreportstate) | yes |  | The current state of the SLO. |
| `measuredAt` | timestamp | yes |  | The time the report was computed. The same for every report in a response. The figures reflect readings published shortly before this time; a reading too old to use leaves the figures absent rather than reporting a stale value. |
| `attainment` | double | no | range 0..100 | The percentage of good events or good periods over the SLO's own window, from 0 to 100. |
| `errorBudgetConsumedRatio` | double | no |  | The share of the error budget consumed over the window: 0 means untouched, 1 means used up, and above 1 means overspent. |
| `burnRate` | [SloReportBurnRate](shapes-2.md#sloreportburnrate) | no |  | The burn rate over the requested window. |

### SloReportBurnRate

- Kind: structure
- The rate at which an SLO is spending its error budget over a recent window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `windowMinutes` | integer | yes |  | The window actually used, in minutes: the requested window, shortened to the time the SLO's current SLI took effect when it reaches back before it. |
| `value` | double | no |  | The rate of budget spend over the window. 1 means on pace to use exactly the budget over the SLO's window. Absent when there was no traffic in it. |
| `estimatedExhaustionTime` | timestamp | no |  | When the error budget runs out if this burn rate continues. A projection, not a guarantee. Absent when the budget is used up or the rate does not exhaust it before the window ends. |

### SloReportBurnRateInput

- Kind: structure
- The burn-rate window a BatchGetOmniSloReport request asks for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `windowMinutes` | integer | no | range 10..10080; model default `60` | The window in minutes: 10 to 10080 (7 days), a multiple of 5. Defaults to 60. |

### SloReportError

- Kind: structure
- An SLO a BatchGetOmniSloReport request could not report on.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sloId` | string | yes | length 32..32; pattern `^[0-9a-f]{32}$` | The identifier of the SLO, as requested. |
| `errorCode` | [SloReportErrorCode](shapes-2.md#sloreporterrorcode) | yes |  | Why the SLO could not be reported on. |
| `message` | string | yes |  | A description of the error. |

### SloReportErrorCode

- Kind: enum
- Why BatchGetOmniSloReport could not report on an SLO.

| Value | Description |
|---|---|
| `NOT_FOUND` | The SLO does not exist in the space: it never existed, was deleted, or belongs to another space. |

### SloReportState

- Kind: structure
- The current state of an SLO, without the measurement at its last change.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | [SloState](shapes-2.md#slostate) | yes |  | The current state of the SLO. |
| `noDataReason` | string | no |  | Why the SLO cannot be measured. Set only when the state is NODATA. |
| `transitionedAt` | timestamp | no |  | When the state last changed. Absent when the SLO has not been evaluated yet. |

### SloRollingWindow

- Kind: structure
- A rolling window covering the most recent days.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `days` | integer | yes |  | The length of the window in days: 1, 7, 28 or 30. |

### SloRule

- Kind: structure
- An alert built on a service level objective (SLO). The service evaluates the SLO's published burn rates and error budget on the alert's behalf and GetAlert returns the rule as written. CreateAlert requires sloId, condition and evaluation. UpdateAlert applies each supplied member independently and preserves omitted members.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sloId` | string | no | length 32..32; pattern `^[0-9a-f]{32}$` | The SLO the alert is built on. It must be in the same space as the alert, and the caller must be allowed to read it. Required on create; omit on update to keep the current SLO. |
| `condition` | [SloAlertCondition](shapes-2.md#sloalertcondition) | no |  | What makes the alert fire. Exactly one member is set. Required on create; omit on update to keep the current condition. When supplied on update, the condition block is replaced whole. |
| `evaluation` | [AlertEvaluation](shapes-1.md#alertevaluation) | no |  | The evaluation cadence and durations. Required on create; omit on update to keep the current evaluation settings. When supplied on update, the evaluation block is replaced whole. |
| `noData` | [NoData](shapes-1.md#nodata) | no |  | How the alert behaves when no fresh SLO measurement is available. Omit on create to use NODATA. Omit on update to keep the current behavior. When supplied on update, the noData block is replaced whole. |

### SloServiceAttributes

- Kind: structure
- The service an SLO is about, as OpenTelemetry resource attributes. Only serviceName is required; set the other members to tell apart services that share a name.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `serviceName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_:/.@-]+$` | The name of the service, the OpenTelemetry service.name attribute. |
| `serviceNamespace` | string | no | length 1..256; pattern `^[a-zA-Z0-9_:/.@-]+$` | The namespace of the service, the OpenTelemetry service.namespace attribute. |
| `cloudProvider` | string | no | length 1..256; pattern `^[a-zA-Z0-9_:/.@-]+$` | The cloud provider the service runs on, the OpenTelemetry cloud.provider attribute, such as aws. |
| `cloudAccountId` | string | no | length 1..256; pattern `^[a-zA-Z0-9_:/.@-]+$` | The cloud account the service runs in, the OpenTelemetry cloud.account.id attribute. |
| `cloudRegion` | string | no | length 1..256; pattern `^[a-zA-Z0-9_:/.@-]+$` | The cloud region the service runs in, the OpenTelemetry cloud.region attribute, such as us-east-1. |
| `deploymentEnvironmentName` | string | no | length 1..256; pattern `^[a-zA-Z0-9_:/.@-]+$` | The deployment environment of the service, the OpenTelemetry deployment.environment.name attribute, such as prod. |

### SloSortField

- Kind: enum
- The field ListOmniSlos sorts by.

| Value | Description |
|---|---|
| `NAME` | Sort by SLO name. |
| `STATE` | Sort by state. Descending order is CRITICAL, WARNING, NODATA, OK. |

### SloSortOrder

- Kind: enum
- The order ListOmniSlos sorts in.

| Value | Description |
|---|---|
| `ASC` | Ascending order. |
| `DESC` | Descending order. |

### SloState

- Kind: enum
- The state of an SLO.

| Value | Description |
|---|---|
| `OK` | The target is met and the error budget consumed is below the warning ratio. |
| `WARNING` | The target is met, but the error budget consumed has reached the warning ratio. |
| `CRITICAL` | The error budget is exhausted, so the target is missed. |
| `NODATA` | The SLO cannot be measured. The reason is reported separately. |

### SloStateInfo

- Kind: structure
- The current state of an SLO, with the measurement taken when the state last changed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | [SloState](shapes-2.md#slostate) | yes |  | The current state of the SLO. |
| `noDataReason` | string | no |  | Why the SLO cannot be measured. Set only when the state is NODATA. |
| `transitionedAt` | timestamp | no |  | When the state last changed. |
| `stateTransitionMeasurement` | [SloStateTransitionMeasurement](shapes-2.md#slostatetransitionmeasurement) | no |  | The measurement at the time the state last changed. Not a live figure. |

### SloStateTransitionMeasurement

- Kind: structure
- The attainment and error budget of an SLO at the time its state last changed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attainment` | double | no |  | The percentage of good events or good periods over the window, from 0 to 100. |
| `errorBudgetConsumedRatio` | double | no |  | The share of the error budget consumed. Greater than 1 when the state is CRITICAL. |
| `errorBudget` | [SloErrorBudget](shapes-2.md#sloerrorbudget) | no |  | The error budget allowed and consumed over the window so far. |

### SloTimeWindow

- Kind: union
- The window an SLO's objective is measured over. Exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rolling` | [SloRollingWindow](shapes-2.md#slorollingwindow) | no |  | A window covering the most recent days, moving with every evaluation. |
| `calendar` | [SloCalendarWindow](shapes-2.md#slocalendarwindow) | no |  | A calendar week or month. The totals restart at each boundary. |

### SloWeekDay

- Kind: enum
- A day of the week.

| Value | Description |
|---|---|
| `MONDAY` | Weeks start on Monday. |
| `TUESDAY` | Weeks start on Tuesday. |
| `WEDNESDAY` | Weeks start on Wednesday. |
| `THURSDAY` | Weeks start on Thursday. |
| `FRIDAY` | Weeks start on Friday. |
| `SATURDAY` | Weeks start on Saturday. |
| `SUNDAY` | Weeks start on Sunday. |

### Source

- Kind: enum
- Data source enum for context graph queries.

| Value | Description |
|---|---|
| `VPC_FLOW_LOG` |  |
| `CLOUDTRAIL` |  |
| `IAM_POLICY` |  |
| `CODE_SEMANTICS` |  |
| `TELEMETRY` |  |
| `AZURE_VNET_FLOW_LOG` |  |
| `ELB_ACCESS_LOG` |  |
| `CLOUDFRONT_ACCESS_LOG` |  |
| `S3_ACCESS_LOG` |  |
| `WAF_ACCESS_LOG` |  |
| `AWS_INTEGRATION` |  |
| `CONFIG` |  |

### Space

- Kind: structure
- Detailed information about a space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space. |
| `name` | string | yes |  | A name that identifies the space. |
| `spaceArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The Amazon Resource Name (ARN) of the space. |
| `domainArn` | string | no | length 1..2048; pattern `^arn:.+$` | The Amazon Resource Name (ARN) of the domain the space belongs to. Absent when the space is not associated with a domain, so callers must tolerate its absence. |
| `region` | string | yes |  | The region where this space was created. |
| `identityCenterConfiguration` | [SpaceIdentityCenterConfiguration](shapes-2.md#spaceidentitycenterconfiguration) | no |  | Identity Center settings for this space. Absent for IAM-only spaces. |
| `ownerAccountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | AWS account ID that owns this space. |
| `dataAccessRoleArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The ARN of the IAM role used for data access. |
| `createdAt` | timestamp | yes |  | The timestamp when the space was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the space was last updated. |
| `agentCoreEvaluationRoleArn` | string | no | length 1..2048; pattern `^arn:.+$` | The ARN of the IAM role used by AgentCore online evaluation. Absent when the space was created without one. |
| `status` | [SpaceStatus](shapes-2.md#spacestatus) | yes |  | The status of the space. |
| `statusReason` | string | no |  | Reason for the current space status. |
| `encryptionConfiguration` | [EncryptionConfiguration](shapes-1.md#encryptionconfiguration) | no |  | How the space's data at rest is encrypted. Always populated: a space with no customer managed key reports `encryptionStrategy` AWS_OWNED and no `kmsKeyArn`. |

### SpaceCredentialRequestContext

- Kind: structure
- Identifies what the credentials are for: either an existing space, or a target account in a domain. Specify spaceId, or both domainId and targetAccountId.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | no | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The ID of an existing space to return credentials for. |
| `domainId` | string | no | pattern `^d-[0-9a-z]{1,25}$` | The ID of the domain, when returning credentials for a target account that does not yet have a space. |
| `targetAccountId` | string | no | length 12..12; pattern `^[0-9]{12}$` | The ID of the target member account. Required when domainId is set. |

### SpaceDataAccessRole

- Kind: structure
- The space data access role in an organization member account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 1..2048; pattern `^arn:.+$` | The ARN of the space data access role in the target account. |

### SpaceDataAccessRoleConfiguration

- Kind: structure
- Settings for the space data access role created by CreateProvisioningRolesForOrganization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `includePolicies` | list<[SpaceDataAccessRoleManagedPolicy](shapes-2.md#spacedataaccessrolemanagedpolicy)> | no | length ..3 | Optional AWS managed policies to attach to the space data access role. Omit or leave empty for none. |

### SpaceDataAccessRoleManagedPolicy

- Kind: enum
- An optional AWS managed policy to attach to the space data access role.

| Value | Description |
|---|---|
| `MODEL_INFERENCE` | Attaches CloudWatchOmniModelInferencePolicy. |
| `DEVOPS_AGENT` | Attaches AIDevOpsAgentFullAccess. |
| `AWS_INTEGRATION` | Attaches CloudWatchOmniAWSIntegrationPolicy. |

### SpaceIdentityCenterConfiguration

- Kind: structure
- Identity Center settings for a space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `region` | string | yes | length 1..64 | The Region where this space sends Identity Center requests. |

### SpaceStatus

- Kind: enum
- Status of a space.

| Value | Description |
|---|---|
| `ACTIVE` | The space is active. |
| `SUSPENDED` | The space is suspended. |
| `MOVING` | The space is being moved. |

### SpaceSummary

- Kind: structure
- Summary of a space. Call GetSpace for the full space.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `spaceId` | string | yes | pattern `^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$` | The unique ID of the space. |
| `name` | string | yes |  | A name that identifies the space. |
| `spaceArn` | string | yes | length 1..2048; pattern `^arn:.+$` | The Amazon Resource Name (ARN) of the space. |
| `domainArn` | string | no | length 1..2048; pattern `^arn:.+$` | The Amazon Resource Name (ARN) of the domain the space belongs to. Absent when the space is not associated with a domain, so callers must tolerate its absence. |
| `region` | string | yes |  | The region where this space was created. |
| `ownerAccountId` | string | yes | length 12..12; pattern `^[0-9]{12}$` | AWS account ID that owns this space. |
| `status` | [SpaceStatus](shapes-2.md#spacestatus) | yes |  | The status of the space. |
| `statusReason` | string | no |  | Reason for the current space status. |
| `createdAt` | timestamp | yes |  | The timestamp when the space was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the space was last updated. |

### TargetConfig

- Kind: union
- The version of the experiment's target that a run tests. The member must match the experiment's target definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentCoreRuntime` | [AgentCoreRuntimeTarget](shapes-1.md#agentcoreruntimetarget) | no |  | An endpoint of the experiment's AgentCore Runtime. |
| `httpsEndpoint` | [HttpsEndpointTarget](shapes-1.md#httpsendpointtarget) | no |  | A URL of the experiment's HTTPS service. |
| `custom` | [CustomTarget](shapes-1.md#customtarget) | no |  | A label for what was tried, for a custom target. |

### TargetDefinition

- Kind: union
- The kind of target, with its identity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `agentCoreRuntime` | [AgentCoreRuntimeDefinition](shapes-1.md#agentcoreruntimedefinition) | no |  | An AgentCore Runtime, identified by its ARN. |
| `httpsEndpoint` | [HttpsEndpointDefinition](shapes-1.md#httpsendpointdefinition) | no |  | A service reached over HTTPS, identified by its base URL. |
| `custom` | unit | no |  | Any other target, such as a prompt, a model, or a script. Reported runs only. |

### TelemetryRule

- Kind: structure
- Telemetry-based rule: what to query, how to evaluate the result, what condition makes it fire, and what to do on missing data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `query` | [AlertRuleQuery](shapes-2.md#alertrulequery) | no |  | The query expression to evaluate. |
| `condition` | [AlertCondition](shapes-2.md#alertcondition) | no |  | The condition that determines when the alert fires. |
| `evaluation` | [AlertEvaluation](shapes-1.md#alertevaluation) | no |  | The evaluation cadence and durations. |
| `noData` | [NoData](shapes-1.md#nodata) | no |  | How the alert behaves when a query produces no data. |

### TelemetrySample

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. One sample from a telemetry stream attached to an anomaly. For a log anomaly this is a real log line of the matched pattern. The structure is reused for other anomaly sample types; when a sample type records its own time it populates `recordedAt`, and when it does not (log lines today) the member is absent.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `recordedAt` | timestamp | no |  | Time the sample was recorded. Absent for log samples — the service does not store a per-line time, so the member is omitted. Present when a sample type records one. |
| `message` | string | yes | length 1..1500; sensitive | The sample text, as it was recorded. |

### TelemetryType

- Kind: enum
- The type of telemetry data.

| Value | Description |
|---|---|
| `LOGS` | Log telemetry data. |
| `TRACES` | Trace telemetry data. |

### ThresholdMode

- Kind: enum
- How a threshold is applied to query results.

| Value | Description |
|---|---|
| `COUNT_OF_RESULTS` | The threshold is compared against the number of result rows. |
| `FIELD_VALUE` | The threshold is compared against a field value per contributor. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was throttled due to exceeding the allowed request rate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `retryAfterSeconds` | integer | no |  | The number of seconds to wait before retrying the request. Not always present. |

### TopContributor

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. One contributor to the anomalous excess in an evidence window, and the share of that excess it accounts for.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dimension` | string | no | length 1..64 | The dimension this contributor is a value of. |
| `name` | string | no | length 1..256; sensitive | The contributor's name. |
| `share` | double | no | range 0..1 | Share attributed to this contributor, from 0.0 to 1.0. The basis differs by dimension: a tool share is a share of the anomalous excess, while an error-class or status-code share is a share of the total. The total is not on the response, so the bases cannot be reconciled — compare shares within a dimension, and do not sum across dimensions. |

### TraceAttributeName

- Kind: enum
- A span attribute that trace stats report.

| Value | Description |
|---|---|
| `MODEL` | The model of each model call. |
| `TOOL_NAME` | The names of the tools the agent called. |
| `SYSTEM_INSTRUCTIONS` | The system instructions, as SHA-256 hashes of their text rather than the text itself. Present only when the instrumentation records them. |

### TraceAttributeStats

- Kind: structure
- The values one span attribute took across the cases with spans.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [TraceAttributeName](shapes-2.md#traceattributename) | yes |  | The span attribute these values are for. |
| `version` | integer | yes | range 1.. | The version of the attribute's definition. Two runs' stats are comparable only at equal versions. |
| `distinct` | integer | yes | range 0.. | The number of distinct values across the cases. |
| `valuesHash` | string | yes | pattern `^sha256:[0-9a-f]{64}$` | A SHA-256 hash of the sorted distinct values, one per line, in the form sha256:\<64 hex digits>. Equal sets of values have equal hashes, even when values is truncated. |
| `values` | list<[TraceAttributeValue](shapes-2.md#traceattributevalue)> | yes | length ..10 | The most common values, up to 10, ordered by number of cases (most first) and then by value. |

### TraceAttributeValue

- Kind: structure
- One value of a span attribute and the number of cases it appeared in.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | yes | length 1..256 | The value, as the spans carry it. |
| `cases` | integer | yes | range 1.. | The number of cases with spans that had this value. |

### TraceEvidenceDetails

- Kind: structure
- This data type is part of Observations, which is in preview release for Amazon CloudWatch Omni and is subject to change. Fields specific to a trace anomaly's evidence window.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `errorCount` | integer | no | range 0.. | Failed calls in this window — the exact numerator behind an error-rate measurement. Kept rather than derived because reconstructing it from a rounded rate loses precision at high call volumes. |
| `alarmedTools` | list<string> | no | length 0..5; sensitive | Tools that also crossed their own threshold in this window. See topContributors for what accounted for the excess. |
| `alarmedToolsOmitted` | integer | no | range 0.. | Tools that also alarmed beyond those listed in alarmedTools. |

### TraceMetadata

- Kind: structure
- One TRACES query selector block on a node/edge (see LogMetadata).

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attributes` | map<string, string> | no | length 0..10 |  |

### TraceMetricName

- Kind: enum
- A per-case metric that trace stats report.

| Value | Description |
|---|---|
| `MODEL_CALLS` | The number of model calls per case, with each call counted once. |
| `TOOL_CALLS` | The number of tool calls per case. |
| `INPUT_TOKENS` | The number of input tokens per case. |
| `OUTPUT_TOKENS` | The number of output tokens per case. |
| `TURN_LATENCY_MS` | The mean latency of a case's turns, in milliseconds. |
| `FAILED` | 1 for a case with a failed span, otherwise 0. The mean is the share of cases that failed. |

### TraceMetricStats

- Kind: structure
- A per-case metric, with its statistics across the cases with spans.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | [TraceMetricName](shapes-2.md#tracemetricname) | yes |  | The metric these statistics are for. |
| `version` | integer | yes | range 1.. | The version of the metric's definition. Two runs' stats are comparable only at equal versions. |
| `count` | integer | yes | range 0.. | The number of cases with spans that had a value. The statistics are computed over these cases. |
| `mean` | double | no |  | The mean across the cases. Absent when count is 0. |
| `p50` | double | no |  | The median across the cases. Absent when count is 0. |
| `p90` | double | no |  | The 90th percentile across the cases. Absent when count is 0. |

### TraceStatsStatus

- Kind: enum
- The status of a run's trace stats.

| Value | Description |
|---|---|
| `PENDING` | The run ended and the stats are being computed. |
| `AVAILABLE` | The stats are computed. |
| `UNAVAILABLE` | No stats could be computed. See statusReason. |

### TraceStatsStatusReason

- Kind: enum
- The reason a run's trace stats are UNAVAILABLE.

| Value | Description |
|---|---|
| `NO_TRACES` | No case of the run has a traced turn. |
| `SPANS_NOT_FOUND` | No spans of the agent were found for the cases read. |
| `ACCESS_DENIED` | The execution role was denied a telemetry query. |
| `SCAN_LIMIT` | Reading the spans would scan more than the run's scan budget. |
| `QUERY_FAILED` | Telemetry queries kept failing or returned partial results. |
| `INTERNAL_ERROR` | The stats could not be computed because of an internal error. |

### TruncatedField

- Kind: enum
- A turn field that was truncated.

| Value | Description |
|---|---|
| `input` | The turn input. |
| `output` | The target's output. |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- A parameter is specified incorrectly.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `errorCode` | string | no |  | The error code associated with the validation failure. |

### Verdict

- Kind: enum
- The outcome of checking a run against its rule. Runs with a rule only.

| Value | Description |
|---|---|
| `PASSED` | Every gate of the rule held. |
| `FAILED` | At least one gate of the rule did not hold. |
| `DID_NOT_FINISH` | No pass or fail was decided because the run did not finish. See verdictReasonCode. |

### VerdictCheck

- Kind: structure
- The result of checking one of the rule's gates when the run ended.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `metric` | [RunMetric](shapes-2.md#runmetric) | yes |  | The gate's metric. |
| `bound` | [GateBound](shapes-1.md#gatebound) | no |  | The gate's bound. Absent for regressedScores, which takes none. |
| `observed` | double | no |  | The metric's value for this run. |
| `controlObserved` | double | no |  | The control's value of the metric. Present for vsControl checks. |
| `delta` | double | no |  | The change from the control, in the bound's mode, signed so that positive is better. Absent when the change is not finite, such as in RATIO mode against a control value of 0. |
| `passed` | boolean | yes |  | Whether the gate held. |
| `decisive` | boolean | yes |  | Whether this check decided a FAILED verdict. |
| `observedByEvaluator` | list<[EvaluatorCount](shapes-1.md#evaluatorcount)> | no | length ..20 | The regressed scores for each evaluator: one entry for each evaluator both runs have on which the target scored at least one case worse than the control. Present only on a regressedScores check, where it's empty when nothing regressed. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudwatchomni/service/2025-01-01/cloudwatchomni-2025-01-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
