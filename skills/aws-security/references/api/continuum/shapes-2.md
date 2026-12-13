---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/continuum/service/2022-07-26/continuum-2022-07-26.json
---

# AWS Continuum data types (continuum) (part 2/2)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `continuum`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/continuum/service/2022-07-26/continuum-2022-07-26.json#L10284-L10298 (shape `ValidationProofCode`, lines 10284-10298 of the model file, verbatim):

```json
    "com.amazonaws.continuum#ValidationProofCode": {
      "type": "structure",
      "members": {
        "proofCode": {
          "target": "com.amazonaws.continuum#ValidationProofMaterials",
          "traits": {
            "smithy.api#documentation": "Proof program files, main file first, in their retained order.",
            "smithy.api#required": {}
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "The executed proof's program. Further members, such as command,\nworkingDirectory and supportingInputs, can be added later as optional details."
      }
    },
```

## Options / Props

### IssueArtifactBody

- Kind: union
- The projected body of an artifact. The active member is selected by the artifact's artifactType, and for a type that carries more than one payload kind by the stored content's own discriminator; `raw` carries content for types with no defined shape yet and for content that did not match its shape.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `validationEvidence` | [ValidationEvidenceBody](shapes-2.md#validationevidencebody) | no |  | Projected VALIDATION_EVIDENCE content. |
| `prevalidationSignals` | [PrevalidationSignalsBody](shapes-2.md#prevalidationsignalsbody) | no |  | Projected EVIDENCE content whose stored envelope declares `artifact_kind: prevalidation_signals` — the severity signals prioritization uses. One artifactType can select different members here: EVIDENCE also carries the prioritization markdown narrative, which is not JSON and so returns through `raw`. The member is therefore chosen by artifactType AND, for a type that carries more than one payload kind, the content's own discriminator. |
| `remediationProposal` | [RemediationProposalBody](shapes-1.md#remediationproposalbody) | no |  | Projected REMEDIATION_PROPOSAL content: a patch the remediation agent produced, with the descriptors needed to apply and verify it. REMEDIATION_PROPOSAL content that does not match this shape is returned through `raw`. |
| `patch` | [PatchBody](shapes-1.md#patchbody) | no |  | Projected PATCH content: the remediation patch for one repository, with the descriptors needed to verify and apply it and the state of its delivery to the customer's own bucket or repository. Every PATCH projects here. The descriptors come from members Control Plane computes or owns when it stores the patch, not from producer metadata, so this member is the whole PATCH contract and `metadata` is omitted for it. |
| `raw` | string | no | length 1..5242880 | The producer's content verbatim, for an artifactType with no defined shape or content that failed to parse against its shape. |

### PerFindingResult

- Kind: structure
- Validation's result for one finding within a multi-finding bundle.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `findingId` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The finding assessed. |
| `exploitable` | [ExploitabilityVerdict](shapes-1.md#exploitabilityverdict) | yes |  | Exploitability verdict for this finding. |
| `confidence` | double | no |  | Confidence in this finding's verdict. Absent when out of range. |
| `flowVerdicts` | list<[FlowVerdict](shapes-1.md#flowverdict)> | no | length 1..50 | Per-flow verdicts recorded for this finding. |
| `reasoningChain` | list<[ReasoningStep](shapes-1.md#reasoningstep)> | no | length 1..50 | Reasoning chain recorded for this finding. |
| `exploitArtifact` | [ValidationExploitArtifact](shapes-2.md#validationexploitartifact) | no |  | Exploit artifact produced for this finding, when there was one. |

### PrevalidationSignalsBody

- Kind: structure
- Projected content for an EVIDENCE artifact carrying prioritization's prevalidation signals.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `producedBy` | string | no | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_.-]{0,127}$` | The agent that produced this signal set. |
| `signals` | list<[PrevalidationSignal](shapes-1.md#prevalidationsignal)> | no | length 1..50 | The signals backing the Issue's proposed severity. |

### ValidationEvidenceBody

- Kind: structure
- Projected content for a VALIDATION_EVIDENCE artifact: the validation agent's durable proof of exploitability.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exploitable` | [ExploitabilityVerdict](shapes-1.md#exploitabilityverdict) | yes |  | Exploitability verdict. Explicit UNCERTAIN replaces the producer's tri-state `exploitable: true \| false \| null`, so an absent verdict is never confused with a negative one. |
| `terminalStatus` | [ValidationTerminalStatus](shapes-2.md#validationterminalstatus) | no |  | How the validation run ended. Absent when the producer reported a status with no mapping yet: the rest of the body still projects, so one unmapped enum never costs a customer the whole artifact. |
| `flowVerdicts` | list<[FlowVerdict](shapes-1.md#flowverdict)> | no | length 1..50 | One verdict per attack flow assessed in the bundle. |
| `attackFlowsConfirmed` | list<string> | no | length 1..50 | Identifiers of attack flows upgraded to Confirmed provenance. |
| `exploitArtifact` | [ValidationExploitArtifact](shapes-2.md#validationexploitartifact) | no |  | Concrete payload and its observed effect, when validation produced one by sending an HTTP request. Only an HTTP proof projects here. A validation agent that proves exploitability by RUNNING code against the repository projects `executedProof`, and one that proves it by reading the source projects `sourceAnalysis`. All three are mutually exclusive: at most one is present. |
| `executedProof` | [ValidationExecutedProof](shapes-2.md#validationexecutedproof) | no |  | Proof the agent produced by executing code against the repository under test, with the output that execution produced. |
| `sourceAnalysis` | [ValidationSourceAnalysis](shapes-2.md#validationsourceanalysis) | no |  | Proof the agent produced by reading the repository's source, with nothing built or run. |
| `perFindingResults` | list<[PerFindingResult](shapes-2.md#perfindingresult)> | no | length 1..50 | Per-finding breakdown for a multi-finding bundle. Absent for a single-finding bundle. |

### ValidationException

- Kind: structure (error, client)

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |
| `fieldList` | list<[ValidationExceptionField](shapes-2.md#validationexceptionfield)> | no |  |  |

### ValidationExceptionField

- Kind: structure

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes |  |  |
| `message` | string | yes |  |  |

### ValidationExecutedProof

- Kind: structure
- Proof of exploitability the validation agent produced by executing code against the repository under test, with the output that execution produced.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | [ValidationProofCode](shapes-2.md#validationproofcode) | yes |  | The code that was run. Not a request payload: it imports the repository's own modules and drives the vulnerable code path directly. |
| `output` | [ValidationProofOutput](shapes-2.md#validationproofoutput) | no |  | What the execution printed, including the agent's own PASS/FAIL assertions. Absent when the run printed nothing retained. |
| `observedEffect` | [ExploitEffect](shapes-1.md#exploiteffect) | no |  | Effect the execution actually produced. `observedEffect` rather than `effect`: this one was witnessed, and the name has to stay distinguishable from `ValidationSourceAnalysis.inferredEffect`, which was not. |

### ValidationExploitArtifact

- Kind: structure
- A concrete exploit payload and the effect validation observed from it.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `payload` | string | yes | length 1..8192 | The exact payload sent. |
| `targetUrl` | string | yes | length 1..1024 | Target the payload was sent to. |
| `httpMethod` | [ArtifactHttpMethod](shapes-1.md#artifacthttpmethod) | yes |  | HTTP method the payload was sent with. |
| `headers` | map<string, string> | no | length 0..50 | Headers sent with the payload. |
| `responseStatus` | integer | no |  | HTTP status observed in the response. |
| `responseSnippet` | string | no | length 1..16384 | Leading portion of the response body, bounded by the producer. |
| `effect` | [ExploitEffect](shapes-1.md#exploiteffect) | yes |  | Effect observed from sending the payload. |

### ValidationProofCode

- Kind: structure
- The executed proof's program. Further members, such as command, workingDirectory and supportingInputs, can be added later as optional details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `proofCode` | list<[ValidationProofMaterial](shapes-2.md#validationproofmaterial)> | yes | length 1..64 | Proof program files, main file first, in their retained order. |

### ValidationProofMaterial

- Kind: structure
- One proof program file. Further members, such as path and purpose, can be added later as optional details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | string | yes | length 1..131072 | The file's non-blank text, exactly as retained. |

### ValidationProofOutput

- Kind: structure
- Retained run output. Further members, such as completion and outputCompleteness, can be added later as optional details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `consoleOutput` | string | yes | length 0..131072 | What the run printed: standard output and standard error merged, as retained. The text may be empty. |

### ValidationSourceAnalysis

- Kind: structure
- Proof of exploitability the validation agent produced by reading the repository's source, with nothing built or run. Further members, such as diagram and references, can be added later as optional details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `summary` | string | yes | length 1..16384 | The non-blank analysis as Markdown: the annotated entry-to-sink walk, its citations, and why the checked guards are absent or bypassed. |
| `inferredEffect` | [ExploitEffect](shapes-1.md#exploiteffect) | no |  | Effect the agent concluded WOULD occur. Deliberately not `effect`: nothing was executed, so this is reasoned from the source and must not be read as an observation. See `ValidationExecutedProof.observedEffect`. |

### ValidationTerminalStatus

- Kind: enum
- How a validation run ended. Producer statuses map onto these; an unmapped status omits `terminalStatus` while the rest of the body still projects.

| Value | Description |
|---|---|
| `COMPLETED` | The run finished and assessed every layer it attempted. |
| `FAILED` | The run did not finish. |
| `NO_SOURCE_AVAILABLE` | The run finished without testing anything, because the environment exposed no source substrate to assess. Distinct from `COMPLETED`: a reader has to be able to tell "assessed and concluded" from "had nothing to assess", and this is the single most common outcome in practice. |
| `PARTIAL` | The run finished but assessed only some of what it set out to. The evidence present is sound; it is not the whole intended assessment. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/continuum/service/2022-07-26/continuum-2022-07-26.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
