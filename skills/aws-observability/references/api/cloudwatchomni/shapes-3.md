---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudwatchomni/service/2025-01-01/cloudwatchomni-2025-01-01.json
---

# CloudWatch Omni data types (cloudwatchomni) (part 3/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `cloudwatchomni`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudwatchomni/service/2025-01-01/cloudwatchomni-2025-01-01.json#L23844-L23865 (shape `ViewType`, lines 23844-23865 of the model file, verbatim):

```json
    "com.amazonaws.cloudwatchomni#ViewType": {
      "type": "enum",
      "members": {
        "USER": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#documentation": "A view created and owned by the customer.",
            "smithy.api#enumValue": "USER"
          }
        },
        "MANAGED": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#documentation": "A view created and maintained by AWS. Managed views are read-only:\nthey cannot be created, updated, or deleted by customers.",
            "smithy.api#enumValue": "MANAGED"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "The ownership category of a view."
      }
    }
```

## Options / Props

### ExperimentDetails

- Kind: structure
- Detailed information about an experiment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `experimentId` | string | yes | length 30..30; pattern `^exp-[0-9A-Z]{26}$` | The ID of the experiment. |
| `experimentArn` | string | yes | length 1..2048; pattern `^arn:aws[a-z-]*:.*$` | The ARN of the experiment. |
| `name` | string | no | length 1..256; pattern `^[^\p{C}]*$` | The name of the experiment. |
| `description` | string | no | length 0..1024; pattern `^[^\p{C}]*$`; sensitive | The description of the experiment. |
| `target` | [ExperimentTarget](shapes-2.md#experimenttarget) | yes |  | What the experiment tests. |
| `experimentType` | [ExperimentType](shapes-1.md#experimenttype) | yes |  | The type of the experiment. |
| `experimentConfig` | [ExperimentConfig](shapes-1.md#experimentconfig) | yes |  | The configuration for the experiment's type. |
| `runCount` | integer | yes |  | The number of runs of the experiment, including live control runs. |
| `targetRunCount` | integer | yes |  | The number of runs of the experiment, excluding live control runs, which share the number of their target run. |
| `latestRun` | [ExperimentRunSummary](shapes-3.md#experimentrunsummary) | no |  | The most recently started run, including its verdict when it has a rule. |
| `baselineRunId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the run chosen as the experiment's baseline with UpdateExperiment. Always a COMPLETED target run, never a live control run. Absent when no baseline is set; deleting that run clears it. |
| `createdAt` | timestamp | yes |  | The time when the experiment was created. |
| `updatedAt` | timestamp | yes |  | The time when the experiment was last updated. |

### ExperimentRunDetails

- Kind: structure
- Detailed information about a run of an experiment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `experimentId` | string | yes | length 30..30; pattern `^exp-[0-9A-Z]{26}$` | The ID of the experiment the run belongs to. |
| `runId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the run. |
| `source` | [ExperimentRunSource](shapes-1.md#experimentrunsource) | yes |  | Whether the run is reported by the caller's code or hosted by the service. |
| `status` | [ExperimentRunStatus](shapes-1.md#experimentrunstatus) | yes |  | The status of the run. |
| `statusReason` | [ExperimentRunStatusReason](shapes-1.md#experimentrunstatusreason) | no |  | Why the run did not finish. Present when status is DID_NOT_FINISH. |
| `statusDetail` | string | no | length ..1024; sensitive | Additional detail about the status: the StopExperimentRun detail, or for RUNNER_FAILED, the AgentCore error details as one string of up to 1,000 characters. |
| `producer` | [ExperimentProducer](shapes-2.md#experimentproducer) | no |  | The producer that reports the run. Reported runs only. |
| `producerPrincipal` | string | yes | length 1..2048 | The IAM principal that started the run, without the session name. |
| `target` | [TargetConfig](shapes-2.md#targetconfig) | yes |  | The version of the experiment's target that the run tested, as given when the run was started or created. |
| `control` | [ControlSource](shapes-2.md#controlsource) | no |  | What the run is compared against, as given. |
| `controlRunId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the run this run is compared with, resolved when the run starts: either the live control run or the earlier run. |
| `role` | [RunRole](shapes-2.md#runrole) | yes |  | The role of the run: TARGET, or CONTROL for a live control run. |
| `targetRunId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | For a CONTROL run, the ID of the run it is the control for. |
| `dataset` | [ExperimentRunDataset](shapes-1.md#experimentrundataset) | no |  | The dataset the run tested. |
| `evaluators` | list<[ExperimentEvaluator](shapes-2.md#experimentevaluator)> | no | length 1..20 | The evaluators the run is scored with, as given to StartExperimentRun for hosted runs or to the creating PutExperimentRunResults call for reported runs. |
| `rule` | [ExperimentRule](shapes-2.md#experimentrule) | no |  | The rule the run is checked against, as given to StartExperimentRun for hosted runs or to the creating PutExperimentRunResults call for reported runs. Absent when the run has no rule, in which case the run has no verdict. |
| `metadata` | map<string, string> | no | length ..50 | Key-value facts about what the run tested, as given when the run was created. |
| `description` | string | no | length 0..1024; pattern `^[^\p{C}]*$`; sensitive | The description of the run, as given to StartExperimentRun for hosted runs or to the creating PutExperimentRunResults call for reported runs. Absent when none was given. |
| `traceStats` | [RunTraceStats](shapes-2.md#runtracestats) | no |  | Statistics from the agent's spans for the run, read after the run ended. Present once collection has started, which happens for a run that ends while its experiment has collectTraceStats enabled. Absent otherwise, including while the run is open. |
| `batchEvaluation` | [BatchEvaluationProgress](shapes-1.md#batchevaluationprogress) | no |  | The progress of the hosted run's batch evaluation. Hosted runs only. |
| `summary` | [ExperimentCaseSummary](shapes-1.md#experimentcasesummary) | no |  | Case counts and rates for the run. Updated live for reported runs; for hosted runs, filled in when the AgentCore batch evaluation finishes. |
| `metrics` | list<[EvaluatorMetric](shapes-1.md#evaluatormetric)> | no | length ..20 | Statistics for each of the run's evaluators. |
| `caseRecordsWritten` | integer | no |  | The number of case records written, across every attempt and revision. |
| `verdict` | [Verdict](shapes-2.md#verdict) | no |  | The verdict of the run. Present only for runs with a rule, once the run has ended. |
| `verdictReasonCode` | [VerdictReasonCode](shapes-3.md#verdictreasoncode) | no |  | The reason for the run's verdict. |
| `verdictReason` | string | no | length 1..1024 | A readable explanation of verdictReasonCode, such as "pass rate 82% (required 90%)". |
| `checks` | list<[VerdictCheck](shapes-2.md#verdictcheck)> | no | length ..22 | The result of checking each of the rule's gates. |
| `createdAt` | timestamp | yes |  | The time when the run was created. |
| `startedAt` | timestamp | no |  | The time when the run started. For reported runs, the declared run.startedAt, or createdAt if none was declared. For hosted runs, the time when the batch evaluation was created. |
| `completedAt` | timestamp | no |  | The time when the run ended. |
| `updatedAt` | timestamp | yes |  | The time when the run was last updated. |

### ExperimentRunSummary

- Kind: structure
- Summary of a run, as returned by ListExperimentRuns. Call GetExperimentRun for the full run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `runId` | string | yes | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the run. |
| `source` | [ExperimentRunSource](shapes-1.md#experimentrunsource) | yes |  | Whether the run is reported by the caller's code or hosted by the service. |
| `status` | [ExperimentRunStatus](shapes-1.md#experimentrunstatus) | yes |  | The status of the run. |
| `statusReason` | [ExperimentRunStatusReason](shapes-1.md#experimentrunstatusreason) | no |  | Why the run did not finish. Present when status is DID_NOT_FINISH. |
| `producerKind` | [ProducerKind](shapes-2.md#producerkind) | no |  | The kind of producer that reports the run. Reported runs only. |
| `targetVersion` | string | no | length 1..128 | The version of the run's target. |
| `datasetSource` | [DatasetSourceType](shapes-1.md#datasetsourcetype) | no |  | The source of the run's dataset. FILE and OTHER datasets might have only a name, without an ID. |
| `datasetId` | string | no | length 1..256 | The ID of the run's dataset. |
| `datasetName` | string | no | length 1..256 | The name of the run's dataset. |
| `datasetVersion` | string | no | length 1..128 | The version of the run's dataset. |
| `ruleName` | string | no | length 1..256 | The name of the run's rule. |
| `ruleContentHash` | string | no | pattern `^sha256:[0-9a-f]{64}$` | The contentHash of the run's rule. Runs with equal hashes have the same case criteria and gates. |
| `metadata` | map<string, string> | no | length ..50 | Key-value facts about what the run tested. |
| `description` | string | no | length 0..1024; pattern `^[^\p{C}]*$`; sensitive | The description of the run. |
| `traceStats` | [RunTraceStats](shapes-2.md#runtracestats) | no |  | The trace stats of the run. Absent on an experiment's latestRun. |
| `verdict` | [Verdict](shapes-2.md#verdict) | no |  | The verdict of the run. Present only for runs with a rule, once the run has ended. |
| `verdictReasonCode` | [VerdictReasonCode](shapes-3.md#verdictreasoncode) | no |  | The reason for the run's verdict. |
| `verdictReason` | string | no | length 1..1024 | A readable explanation of verdictReasonCode, such as "pass rate 82% (required 90%)". |
| `passRate` | double | no |  | The share of the run's cases that passed, from 0 to 1. Runs with a rule only. |
| `controlPassRate` | double | no |  | The control's pass rate under this run's caseCriteria, set when the run ends. |
| `role` | [RunRole](shapes-2.md#runrole) | yes |  | The role of the run: TARGET, or CONTROL for a live control run. |
| `controlRunId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the run this run is compared with. |
| `casesTotal` | integer | no |  | The total number of cases in the run. |
| `passed` | integer | no |  | The number of cases that passed. |
| `createdAt` | timestamp | yes |  | The time when the run was created. |
| `completedAt` | timestamp | no |  | The time when the run ended. |

### ExperimentSummary

- Kind: structure
- Summary of an experiment, as returned by ListExperiments. Call GetExperiment for the full experiment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `experimentId` | string | yes | length 30..30; pattern `^exp-[0-9A-Z]{26}$` | The ID of the experiment. |
| `experimentArn` | string | yes | length 1..2048; pattern `^arn:aws[a-z-]*:.*$` | The ARN of the experiment. |
| `name` | string | no | length 1..256; pattern `^[^\p{C}]*$` | The name of the experiment. |
| `target` | [ExperimentTarget](shapes-2.md#experimenttarget) | yes |  | What the experiment tests. |
| `experimentType` | [ExperimentType](shapes-1.md#experimenttype) | yes |  | The type of the experiment. |
| `experimentConfig` | [ExperimentConfig](shapes-1.md#experimentconfig) | yes |  | The configuration for the experiment's type. |
| `runCount` | integer | yes |  | The number of runs of the experiment, including live control runs. |
| `targetRunCount` | integer | yes |  | The number of runs of the experiment, excluding live control runs, which share the number of their target run. |
| `latestRun` | [ExperimentRunSummary](shapes-3.md#experimentrunsummary) | no |  | The most recently started run, including its verdict when it has a rule. |
| `baselineRunId` | string | no | length 1..128; pattern `^[a-zA-Z0-9_.-]+$` | The ID of the run chosen as the experiment's baseline with UpdateExperiment. Always a COMPLETED target run, never a live control run. Absent when no baseline is set; deleting that run clears it. |
| `createdAt` | timestamp | yes |  | The time when the experiment was created. |

### VerdictReasonCode

- Kind: enum
- The reason for a run's verdict.

| Value | Description |
|---|---|
| `PASSED` | Every gate of the rule held. |
| `NOT_SCORED_RATE_ABOVE_MAX` | The share of cases with no score was above the gate's maximum. |
| `PASS_RATE_BELOW_MIN` | The share of cases that passed was below the gate's minimum. |
| `AVERAGE_BELOW_MIN` | An evaluator's average score was below the gate's minimum. |
| `AVERAGE_ABOVE_MAX` | The average score of an evaluator whose scoreDirection is LOWER_IS_BETTER was above the gate's maximum. |
| `STOPPED` | The run was stopped before it finished. |
| `RUNNER_FAILED` | The AgentCore batch evaluation for the hosted run failed. |
| `RESULTS_WRITE_DENIED` | Access was denied when writing the run's records. Returned by the API only, because no run record can be written. |
| `INTERNAL_ERROR` | The run ended because of an internal error. |
| `BELOW_CONTROL` | A vsControl check failed. |
| `REGRESSED_CASES_ABOVE_MAX` | The number of regressed cases was above the gate's maximum. |
| `FIXED_CASES_BELOW_MIN` | The number of fixed cases was below the gate's minimum. |
| `UNPAIRED_CASE_RATE_ABOVE_MAX` | The share of unpaired cases was above the gate's maximum. |
| `SCORE_REGRESSED` | A regressedScores check failed: the target scored worse than the control on at least one case and evaluator. |
| `CONTROL_DID_NOT_FINISH` | The control run ended as DID_NOT_FINISH, so there is nothing to compare with. |
| `RESULTS_WRITE_FAILED` | Writing the run's records failed for a reason other than access and could not be retried. Returned by the API only, because no run record can be written. |

### ViewSummary

- Kind: structure
- Summary information about a view. Does not include the view definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes |  | The name of the view. |
| `type` | [ViewType](shapes-3.md#viewtype) | yes |  | The ownership category of the view. |
| `description` | string | no |  | The description of the view. |
| `createdAt` | timestamp | yes |  | The timestamp when the view was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the view was last updated. |

### ViewType

- Kind: enum
- The ownership category of a view.

| Value | Description |
|---|---|
| `USER` | A view created and owned by the customer. |
| `MANAGED` | A view created and maintained by AWS. Managed views are read-only: they cannot be created, updated, or deleted by customers. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/cloudwatchomni/service/2025-01-01/cloudwatchomni-2025-01-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
