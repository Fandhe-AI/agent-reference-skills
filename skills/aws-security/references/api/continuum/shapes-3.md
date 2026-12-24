---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/continuum/service/2022-07-26/continuum-2022-07-26.json
---

# AWS Continuum data types (continuum) (part 3/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `continuum`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/continuum/service/2022-07-26/continuum-2022-07-26.json#L20054-L20067 (shape `TargetDomainDnsRecordType`, lines 20054-20067 of the model file, verbatim):

```json
    "com.amazonaws.continuum#TargetDomainDnsRecordType": {
      "type": "enum",
      "members": {
        "TXT": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "TXT"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>The type of DNS record used to verify ownership of a target domain.</p>"
      }
    },
```

## Options / Props

### Condition

- Kind: structure
- A single condition: a signal, an operator, and a value. The service checks that the operator and value are valid for the signal when the policy is created or updated.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `signal` | [Signal](shapes-3.md#signal) | yes |  | The package attribute that the condition tests. |
| `operator` | [Operator](shapes-2.md#operator) | yes |  | How the signal is compared with the value. |
| `value` | [ConditionValue](shapes-2.md#conditionvalue) | no |  | The value to compare the signal with. Omit it for the PRESENT operator, which takes no value. |

### DecisionEvidence

- Kind: union
- One item of evidence recorded for a decision. Exactly one member is set.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `mandatoryBaseline` | [MandatoryBaselineEvidence](shapes-2.md#mandatorybaselineevidence) | no |  | The service-managed malicious-package baseline matched the package. |
| `policyRuleMatch` | [PolicyRuleMatchEvidence](shapes-3.md#policyrulematchevidence) | no |  | A rule in one of your policies matched the package. |
| `policyException` | [PolicyExceptionEvidence](shapes-3.md#policyexceptionevidence) | no |  | A policy exception suppressed one or more matching rules. |

### DenyWhen

- Kind: structure
- The conditions of a rule. All of them must be true for the rule to match.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `allOf` | list<[Condition](shapes-3.md#condition)> | yes | length 1..20 | The conditions, from 1 to 20. All of them must be true for the rule to match. |

### ManagedPolicySummary

- Kind: structure
- Metadata for a read-only policy managed by an AWS service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the service-managed policy. |
| `policyType` | [SupplyChainPolicyType](shapes-3.md#supplychainpolicytype) | yes |  | Identifies this entry as a service-managed policy. |
| `arn` | string | yes | length 1..1011; pattern `^arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-managed-policy/[a-z0-9]{1,64}$` | The ARN of the service-managed policy. |
| `managedBy` | string | yes | length 1..128; pattern `^[a-z0-9-]+(\.[a-z0-9-]+)*\.amazonaws\.com$` | The AWS service that manages the policy, as a service principal. |
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_.-]*$` | The display name of the policy. |

### PentestThreat

- Kind: structure
- A threat identified by a pentest threat model run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `threatId` | string | no |  | The unique identifier of the threat. |
| `pentestThreatModelRunId` | string | no |  | The unique identifier of the pentest threat model run that produced the threat. |
| `title` | string | no |  | A short title summarizing the threat. |
| `statement` | string | no | sensitive | The natural-language threat statement. |
| `severity` | [PentestThreatSeverity](shapes-2.md#pentestthreatseverity) | no |  | The severity of the threat. |
| `status` | [PentestThreatStatus](shapes-2.md#pentestthreatstatus) | no |  | The status of the threat. |
| `threatSource` | string | no | sensitive | The actor or origin of the threat. |
| `prerequisites` | string | no | sensitive | The conditions required for the threat to be exploitable. |
| `threatAction` | string | no | sensitive | What the threat source can do. |
| `threatImpact` | string | no | sensitive | The direct consequence of the threat action. |
| `impactedAssets` | list<string> | no | sensitive | The specific assets affected by the threat. |
| `anchor` | [PentestThreatAnchorShape](shapes-2.md#pentestthreatanchorshape) | no |  | The data flow diagram element this threat is anchored to. |
| `evidence` | list<[PentestThreatEvidenceShape](shapes-2.md#pentestthreatevidenceshape)> | no |  | The source code files supporting the threat. |
| `stride` | list<[StrideCategory](shapes-3.md#stridecategory)> | no |  | The STRIDE categories applicable to this threat. |
| `recommendation` | string | no | sensitive | The recommended mitigation guidance for this threat. |
| `createdBy` | [PentestThreatActor](shapes-2.md#pentestthreatactor) | no |  | Whether a customer or the service created the threat. |
| `createdAt` | timestamp | no |  | The date and time the threat was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the threat was last updated, in UTC format. |

### PentestThreatSummary

- Kind: structure
- Summary information about a threat.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `threatId` | string | no |  | The unique identifier of the threat. |
| `pentestThreatModelRunId` | string | no |  | The unique identifier of the pentest threat model run that produced the threat. |
| `title` | string | no |  | A short title summarizing the threat. |
| `statement` | string | no | sensitive | The natural-language threat statement. |
| `severity` | [PentestThreatSeverity](shapes-2.md#pentestthreatseverity) | no |  | The severity of the threat. |
| `status` | [PentestThreatStatus](shapes-2.md#pentestthreatstatus) | no |  | The status of the threat. |
| `stride` | list<[StrideCategory](shapes-3.md#stridecategory)> | no |  | The STRIDE categories applicable to this threat. |
| `createdBy` | [PentestThreatActor](shapes-2.md#pentestthreatactor) | no |  | Whether a customer or the service created the threat. |
| `createdAt` | timestamp | no |  | The date and time the threat was created, in UTC format. |
| `updatedAt` | timestamp | no |  | The date and time the threat was last updated, in UTC format. |

### PolicyEnforcementMode

- Kind: enum
- The enforcement mode of a rule in a customer-managed policy.

| Value | Description |
|---|---|
| `AUDIT` | Record the match and allow the package. |
| `ENFORCE` | Deny the package. |

### PolicyExceptionEvidence

- Kind: structure
- Evidence that a policy exception applied to the decision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `exceptionArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-policy-exception/[a-z0-9]{1,64}$` | The ARN of the policy exception. |
| `policyArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:(supply-chain-policy\|supply-chain-managed-policy)/[a-z0-9]{1,64}$` | The ARN of the policy that the exception applies to. |
| `ruleIds` | list<string> | yes | length 1..100 | The IDs of the rules that the exception suppressed. |

### PolicyExceptionSummary

- Kind: structure
- Metadata returned by ListSupplyChainPolicyExceptions. Use GetSupplyChainPolicyException to retrieve package scope and justification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the policy exception. |
| `arn` | string | yes | length 1..1011; pattern `^arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-policy-exception/[a-z0-9]{1,64}$` | The ARN of the policy exception. |
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_.-]*$` | The display name of the policy exception. |
| `policyArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:(supply-chain-policy\|supply-chain-managed-policy)/[a-z0-9]{1,64}$` | The ARN of the policy that the exception applies to. |
| `ruleIds` | list<string> | yes | length 1..100 | The IDs of the rules that the exception suppresses. |
| `status` | [ExceptionStatus](shapes-2.md#exceptionstatus) | yes |  | Computed from expiresAt at read time. |
| `expiresAt` | timestamp | yes |  | The time the policy exception expires. |
| `createdAt` | timestamp | yes |  | The time the policy exception was created. |
| `updatedAt` | timestamp | yes |  | The time the policy exception was last updated. |

### PolicyListEntry

- Kind: union
- One customer-owned or service-managed policy returned by the list operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policy` | [PolicySummary](shapes-3.md#policysummary) | no |  | A customer-managed policy. |
| `managedPolicy` | [ManagedPolicySummary](shapes-3.md#managedpolicysummary) | no |  | A service-managed policy. |

### PolicyRuleMatchEvidence

- Kind: structure
- Evidence that a rule in one of your policies matched the package.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-policy/[a-z0-9]{1,64}$` | The ARN of the policy. |
| `ruleId` | string | yes | length 1..128 | The ID of the rule that matched. |
| `enforcementMode` | [EnforcementMode](shapes-2.md#enforcementmode) | yes |  | The enforcement mode of the rule. |

### PolicySummary

- Kind: structure
- Metadata returned by ListSupplyChainPolicies. Use GetSupplyChainPolicy to retrieve rules and description.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 1..64; pattern `^[a-z0-9]+$` | The ID of the policy. |
| `policyType` | [SupplyChainPolicyType](shapes-3.md#supplychainpolicytype) | yes |  | Identifies this entry as a customer-managed policy. |
| `arn` | string | yes | length 1..1011; pattern `^arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:supply-chain-policy/[a-z0-9]{1,64}$` | The ARN of the policy. |
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_.-]*$` | The display name of the policy. |
| `createdAt` | timestamp | yes |  | The time the policy was created. |
| `updatedAt` | timestamp | yes |  | The time the policy was last updated. |

### Rule

- Kind: structure
- A single deny rule. The rule matches a package when all of its conditions are true. When several rules match, the strongest enforcement mode wins.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleId` | string | yes | length 1..128 | The identifier of the rule, unique within the policy. Policy exceptions and decision evidence refer to rules by this ID. |
| `enforcementMode` | [PolicyEnforcementMode](shapes-3.md#policyenforcementmode) | yes |  | What happens when the rule matches. ENFORCE denies the package. AUDIT records the match and allows the package. |
| `denyWhen` | [DenyWhen](shapes-3.md#denywhen) | yes |  | The conditions that must all be true for the rule to match. |

### Signal

- Kind: enum
- The package attribute that a condition tests. MALICIOUS is used only by service-managed policies and is rejected in customer-managed policies.

| Value | Description |
|---|---|
| `PACKAGE_IDENTITY` | The ecosystem, name, and version of the package. |
| `INSPECTOR_SEVERITY` | The Amazon Inspector severity of the package's known vulnerabilities. |
| `KEV` | Whether the package has a vulnerability in the CISA Known Exploited Vulnerabilities catalog. |
| `MALICIOUS` | Whether Amazon Inspector identifies the package as malicious. Reserved for service-managed policies. |

### StrideCategory

- Kind: enum
- STRIDE threat classification category.

| Value | Description |
|---|---|
| `SPOOFING` |  |
| `TAMPERING` |  |
| `REPUDIATION` |  |
| `INFORMATION_DISCLOSURE` |  |
| `DENIAL_OF_SERVICE` |  |
| `ELEVATION_OF_PRIVILEGE` |  |

### SupplyChainPolicy

- Kind: structure
- A deny-only policy owned by one account in one Region. A policy holds up to five rules, and each rule is evaluated on its own. A package is denied when an ENFORCE rule matches it and no active policy exception suppresses that rule.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_.-]*$` | The display name of the policy. |
| `description` | string | no | length ..1024 | A description of the policy. |
| `rules` | list<[Rule](shapes-3.md#rule)> | yes | length 1..5 | The deny rules of the policy, from 1 to 5. |

### SupplyChainPolicyException

- Kind: structure
- Temporarily suppresses specific rules of exactly one referenced customer or service-managed policy. An exception never produces an allow decision.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[a-zA-Z0-9][a-zA-Z0-9_.-]*$` | Customer-chosen display name. |
| `policyArn` | string | yes | length 1..1011; pattern `^arn:aws[a-z-]*:continuum:[a-z0-9-]+:[0-9]{12}:(supply-chain-policy\|supply-chain-managed-policy)/[a-z0-9]{1,64}$` | The ARN of the policy that the exception applies to, either a customer-managed or a service-managed policy in the same account and Region. |
| `ruleIds` | list<string> | yes | length 1..100 | The IDs of the rules in that policy to suppress. |
| `package` | [PackageIdentity](shapes-2.md#packageidentity) | yes |  | The package that the exception applies to. Rules are suppressed only for packages that match this identity. |
| `justification` | string | yes | length 1..2048 | Why the exception is needed. |
| `expiresAt` | timestamp | yes |  | Must be in the future and no later than 365 days after the exception was originally created. |

### SupplyChainPolicyType

- Kind: enum
- Ownership class used to filter ListSupplyChainPolicies.

| Value | Description |
|---|---|
| `CUSTOMER_MANAGED` | Policies that you create and manage. |
| `SERVICE_MANAGED` | Policies that an AWS service creates and manages. |

### TargetDomain

- Kind: structure
- Represents an target domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetDomainId` | string | yes |  | Unique identifier of the target domain. |
| `domainName` | string | yes |  | Name of the registered target domain. |
| `createdAt` | timestamp | no |  | Timestamp when the target domain was registered. |
| `verifiedAt` | timestamp | no |  | Timestamp when the target domain was last successfully verified. |
| `verificationStatus` | [TargetDomainStatus](shapes-3.md#targetdomainstatus) | no |  | Current verification status of the registered target domain. |
| `verificationStatusReason` | string | no |  | Reason for the current target domain verification status. |
| `verificationDetails` | [TargetDomainVerificationDetails](shapes-3.md#targetdomainverificationdetails) | no |  | Verification details to verify registered target domain. |

### TargetDomainDnsRecordType

- Kind: enum
- The type of DNS record used to verify ownership of a target domain.

| Value | Description |
|---|---|
| `TXT` |  |

### TargetDomainDnsVerification

- Kind: structure
- Represents dns txt verification details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `token` | string | no |  | Token used to verify domain ownership. |
| `dnsRecordName` | string | no |  | Record name to be added in DNS for target domain. |
| `dnsRecordType` | [TargetDomainDnsRecordType](shapes-3.md#targetdomaindnsrecordtype) | no |  | Type of record to be added in DNS for target domain. |

### TargetDomainHttpVerification

- Kind: structure
- Represents http route verification details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `token` | string | no |  | Token used to verify domain ownership. |
| `routePath` | string | no |  | Route path where verification token should be placed. |

### TargetDomainStatus

- Kind: enum
- The verification status of a target domain.

| Value | Description |
|---|---|
| `PENDING` |  |
| `VERIFIED` |  |
| `FAILED` |  |
| `UNREACHABLE` |  |

### TargetDomainSummary

- Kind: structure
- Summary information for a target domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `targetDomainId` | string | yes |  | Unique identifier of the target domain. |
| `domainName` | string | yes |  | Name of the registered target domain. |
| `verificationStatus` | [TargetDomainStatus](shapes-3.md#targetdomainstatus) | no |  | Current verification status of the registered target domain. |

### TargetDomainVerificationDetails

- Kind: structure
- Verification details to verify registered target domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `method` | [DomainVerificationMethod](shapes-2.md#domainverificationmethod) | no |  | Type of domain ownership verification method. |
| `dnsTxt` | [TargetDomainDnsVerification](shapes-3.md#targetdomaindnsverification) | no |  | Represents dns txt verification details. |
| `httpRoute` | [TargetDomainHttpVerification](shapes-3.md#targetdomainhttpverification) | no |  | Represents http route verification details. |

### ValidationProofResultChange

- Kind: enum

| Value | Description |
|---|---|
| `CREATED` |  |
| `MODIFIED` |  |
| `DELETED` |  |
| `UNCHANGED` |  |

### ValidationProofResultMaterial

- Kind: structure
- One predeclared result path, read by the runtime around the existing gate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `path` | string | yes | length 1..1024 | Canonical workspace-relative path or sandbox /tmp/... path. |
| `change` | [ValidationProofResultChange](shapes-3.md#validationproofresultchange) | yes |  | Computed by comparing runtime reads, never selected by the agent. |
| `before` | string | no | length 0..131072 | Present iff the result existed before the gate. Empty text is a real zero-byte file. MODIFIED and DELETED require it. UNCHANGED has both contents present and equal, or both absent. |
| `after` | string | no | length 0..131072 | Present iff the result existed after the gate. Empty text is a real zero-byte file. CREATED and MODIFIED require it. UNCHANGED has both contents present and equal, or both absent. |

### ValidationProofSetting

- Kind: structure
- Agent-declared boundary, prerequisites and substitutions, not verified inventory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `testBoundary` | string | yes | length 1..4096; pattern `^[\s\S]*\S[\s\S]*$` | What was exercised for real. Plain text, including literal technical expressions. |
| `conditions` | list<string> | yes | length 0..32 | Preconditions the agent declared. Empty means none declared. |
| `substitutions` | list<string> | yes | length 0..32 | Mocks or substitutes the agent declared. Empty means none declared. |

### ValidationSourceReference

- Kind: structure
- Source lines retained by the runtime, apart from secret redaction.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nodeId` | string | yes | length 1..64; pattern `^[A-Za-z][A-Za-z0-9_]*$` | The diagram node supported by these lines. |
| `path` | string | yes | length 1..1024 | File relative to the validation workspace root. |
| `startLine` | integer | yes | range 1.. | First line, one-based and inclusive. |
| `endLine` | integer | no | range 1.. | Last line, inclusive. Absent means one line. |
| `excerpt` | string | yes | length 1..16384 | Exact source text read by the runtime, apart from secret redaction. |

### VulnerabilityAnalysisState

- Kind: enum
- CycloneDX vulnerability impact analysis state.

| Value | Description |
|---|---|
| `RESOLVED` | The vulnerability has been remediated. |
| `RESOLVED_WITH_PEDIGREE` | The vulnerability has been remediated, with evidence of the change in the component's pedigree. |
| `EXPLOITABLE` | The vulnerability may be directly or indirectly exploitable. |
| `IN_TRIAGE` | The vulnerability is being investigated. |
| `FALSE_POSITIVE` | The vulnerability was falsely identified or isn't specific to the component. |
| `NOT_AFFECTED` | The component isn't affected by the vulnerability. |

### VulnerabilitySeverity

- Kind: enum
- CycloneDX vulnerability severity.

| Value | Description |
|---|---|
| `CRITICAL` | Critical severity. |
| `HIGH` | High severity. |
| `MEDIUM` | Medium severity. |
| `LOW` | Low severity. |
| `INFO` | Informational, with no direct security impact. |
| `NONE` | No severity is assigned. |
| `UNKNOWN` | The severity isn't known. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/continuum/service/2022-07-26/continuum-2022-07-26.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
