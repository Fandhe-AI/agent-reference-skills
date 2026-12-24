---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/iam-toolbox/service/2018-05-10/iam-toolbox-2018-05-10.json
---

# IAM Toolbox data types (iam-toolbox)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `iam-toolbox`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/iam-toolbox/service/2018-05-10/iam-toolbox-2018-05-10.json#L20-L34 (shape `AttachedTo`, lines 20-34 of the model file, verbatim):

```json
    "com.amazonaws.iamtoolbox#AttachedTo": {
      "type": "structure",
      "members": {
        "arn": {
          "target": "smithy.api#String",
          "traits": {
            "smithy.api#documentation": "<p>The ARN of the entity that the policy is attached to. The ARN format depends on the policy type:</p> <ul> <li> <p>For identity, session, and permissions boundary policies, this is the principal ARN (for example, an IAM role or user ARN).</p> </li> <li> <p>For resource-based policies, this is the resource ARN.</p> </li> <li> <p>For organization control policies (SCPs and RCPs), this is the AWS Organizations ARN of the account, organizational unit, or root.</p> </li> </ul>",
            "smithy.api#pattern": "^arn:[^:]*:[^:]*:[^:]*:[^:]*:.*$"
          }
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>An entity that a policy is attached to, identified by its ARN.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The caller does not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### AttachedTo

- Kind: structure
- An entity that a policy is attached to, identified by its ARN.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | pattern `^arn:[^:]*:[^:]*:[^:]*:[^:]*:.*$` | The ARN of the entity that the policy is attached to. The ARN format depends on the policy type:<br>- For identity, session, and permissions boundary policies, this is the principal ARN (for example, an IAM role or user ARN).<br>- For resource-based policies, this is the resource ARN.<br>- For organization control policies (SCPs and RCPs), this is the AWS Organizations ARN of the account, organizational unit, or root. |

### Check

- Kind: structure
- Represents one authorization requirement considered during an evaluation and its result.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `checkType` | [CheckType](shapes-1.md#checktype) | yes |  | The type of requirement that the check evaluates. Valid values:<br>- `SERVICE_CONTROL_POLICY` - The service control policies (SCPs) attached to one organization target, such as a root, organizational unit, or account, that apply to the principal.<br>- `RESOURCE_CONTROL_POLICY` - The resource control policies (RCPs) attached to one organization target that apply to the resource.<br>- `VPC_ENDPOINT` - The VPC endpoint policy for the endpoint through which the request passes.<br>- `RESOURCE` - The resource owner's resource-based policies, when the owner must allow the request separately, such as a cross-account request or a request to an AWS KMS key.<br>- `PRINCIPAL` - The principal's identity-based policies attached to the IAM user or role.<br>- `PERMISSIONS_BOUNDARY` - The permissions boundary on the IAM user or role.<br>- `SESSION` - The role session that made the request, decided by its session policies. |
| `evaluatedEffect` | [CheckEffect](shapes-1.md#checkeffect) | yes |  | The result of evaluating this requirement. Valid values:<br>- `ALLOW` - A statement that applies to this check allows the request.<br>- `EXPLICIT_DENY` - A deny statement that applies to this check matches.<br>- `IMPLICIT_DENY` - The check required an allow and nothing that applies to it allows the request.<br>- `NO_IMPACT` - No statement in this check matched, and no allow was needed because another path allowed the request. |
| `targetArn` | string | no |  | The ARN that distinguishes this check from other checks of the same type. This value is absent when the check type alone identifies the check. For SCP and RCP checks, this is the AWS Organizations ARN of the root, organizational unit, or account that the evaluated policies are attached to. |
| `relevantPolicyTypes` | list<[PolicyType](shapes-1.md#policytype)> | no |  | The policy types used to satisfy this check, plus the type of every policy with a statement that matched in it. `matchedPolicies` lists matching policies in the top-level `policies` list. |
| `matchedPolicies` | list<[MatchedPolicy](shapes-1.md#matchedpolicy)> | no |  | The policies with statements that matched for this check. For `GetRequestAuthorizationDetails`, each URI corresponds to an entry in the top-level `policies` list. For `TestRequestAuthorizationPolicies`, each URI identifies a replacement or captured policy used for the test. The check's result accounts for every evaluated policy, but this list includes only policies with matching statements. It can be empty even when the result is `ALLOW`. |

### CheckEffect

- Kind: enum
- Whether the check allowed the request, denied it explicitly or implicitly, or did not affect the outcome.

| Value | Description |
|---|---|
| `ALLOW` |  |
| `NO_IMPACT` |  |
| `IMPLICIT_DENY` |  |
| `EXPLICIT_DENY` |  |

### CheckType

- Kind: enum
- The authorization requirement that a check evaluates, such as SCPs at one organization target, principal permissions, or the session.

| Value | Description |
|---|---|
| `SERVICE_CONTROL_POLICY` |  |
| `RESOURCE_CONTROL_POLICY` |  |
| `VPC_ENDPOINT` |  |
| `RESOURCE` |  |
| `PRINCIPAL` |  |
| `PERMISSIONS_BOUNDARY` |  |
| `SESSION` |  |

### EvaluatedEffect

- Kind: enum
- The result of a policy evaluation.

| Value | Description |
|---|---|
| `ALLOW` |  |
| `EXPLICIT_DENY` |  |
| `IMPLICIT_DENY` |  |

### Evaluation

- Kind: structure
- Represents an individual evaluation for a single action and resource pair. This includes the context, the resulting effect, and any policies that matched.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | string | yes |  | The action evaluated for this request (for example, `iam:PassRole`). |
| `resource` | string | yes |  | The resource that the action targeted. This is typically a resource ARN, but can be a wildcard ARN that matches multiple resources, or empty for actions that are not resource-specific. |
| `context` | map<string, document> | no |  | The context keys and values specific to this evaluation. These are applied on top of the request context. |
| `evaluatedEffect` | [EvaluatedEffect](shapes-1.md#evaluatedeffect) | no |  | The result of the evaluation. Valid values:<br>- `ALLOW` - The action was allowed.<br>- `EXPLICIT_DENY` - The action was explicitly denied by a policy.<br>- `IMPLICIT_DENY` - The action was denied because at least one required authorization check had no matching allow statement. |
| `matchedPolicies` | list<[MatchedPolicy](shapes-1.md#matchedpolicy)> | no | deprecated: Use checks, which group matched policies by the requirement they apply to. | `matchedPolicies` is deprecated. Use `checks` instead. This value contains the policies that matched during evaluation of this action and resource. |
| `checks` | list<[Check](shapes-1.md#check)> | no |  | `checks` contains the authorization checks that explain an evaluation result. Each check is one authorization requirement and reports its result and policies from the top-level `policies` list with matching statements. The output lists RCP checks from the organization root to the account, then SCP checks from the organization root to the account. It then lists VPC endpoint, resource, principal, permissions boundary, and session checks. When `checks` is present, an `EXPLICIT_DENY` evaluation includes an `EXPLICIT_DENY` check. When `checks` is present for an `IMPLICIT_DENY` evaluation, it includes an `IMPLICIT_DENY` check and no `EXPLICIT_DENY` check. For more information about how IAM evaluates policies, see [Policy evaluation logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html).<br>`PRINCIPAL`, `PERMISSIONS_BOUNDARY`, and `SESSION` checks appear when they apply to the principal that made the request, even if none of their policies matched. A missing allow produces `IMPLICIT_DENY`, or `NO_IMPACT` when another path already allowed the request.<br>Returned when the caller is in the request principal's account or organization. The absence of `checks` does not mean no authorization checks applied. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An unexpected error occurred while processing the request. Try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### MatchedPolicy

- Kind: structure
- A policy that matched during evaluation, referenced by URI. In a `GetRequestAuthorizationDetails` response, the URI corresponds to a policy in the top-level `policies` list. In a `TestRequestAuthorizationPolicies` response, the URI identifies a replacement or captured policy used for the test.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `uri` | string | yes |  | The URI of the policy. In a `GetRequestAuthorizationDetails` response, this cross-references an entry in the top-level `policies` list. In a `TestRequestAuthorizationPolicies` response, it identifies a replacement or captured policy used for the test. The value depends on the policy type:<br>- For managed policies, this is the policy ARN.<br>- For inline policies, this is an identifier generated by AWS. |
| `matchedStatements` | list<[MatchedStatement](shapes-1.md#matchedstatement)> | no |  | The statements within the policy that matched during the evaluation. |

### MatchedStatement

- Kind: structure
- A statement that matched during evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `sid` | string | no |  | The statement ID (Sid). If the statement has no Sid, one is generated for reference. |
| `evaluatedEffect` | [StatementEffect](shapes-1.md#statementeffect) | no |  | The evaluated effect of this statement. Valid values:<br>- `ALLOW` - The statement allows the action.<br>- `DENY` - The statement denies the action. |

### PolicyInfo

- Kind: structure
- Contains details about a policy evaluated during authorization. Details include the policy type, whether it is inline or managed, a URI that identifies it, the entities it is attached to, and its source, if present.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [PolicyType](shapes-1.md#policytype) | no |  | The type of policy. Valid values:<br>- `IDENTITY_BASED_POLICY` - An identity-based policy attached to an IAM user, group, or role.<br>- `PERMISSIONS_BOUNDARY` - A permissions boundary for an IAM entity.<br>- `RESOURCE_BASED_POLICY` - A resource-based policy attached to a resource. An AWS service can evaluate and report a policy kind it defines, such as a KMS grant, as `RESOURCE_BASED_POLICY`. `policySource` identifies the kind.<br>- `RESOURCE_CONTROL_POLICY` - A resource control policy (RCP) in AWS Organizations.<br>- `SERVICE_CONTROL_POLICY` - A service control policy (SCP) in AWS Organizations.<br>- `SESSION_POLICY` - A session policy passed during role assumption or federation.<br>- `VPC_ENDPOINT_POLICY` - A VPC endpoint policy. |
| `inline` | boolean | no |  | Specifies whether this is an inline policy (`true`) or a managed policy (`false`). |
| `uri` | string | no |  | A URI that identifies the policy. Use this URI to cross-reference the policy with the matching policies in each evaluation. To retrieve the policy document, pass this URI as the `policyUri` parameter of `GetRequestAuthorizationPolicy`, together with the same authorization ID. To test a replacement policy, use this URI in a `policyOverrides` entry for `TestRequestAuthorizationPolicies`. The value depends on the policy type:<br>- For managed policies, this is the policy ARN.<br>- For inline policies, which have no ARN, this is an identifier generated by AWS. |
| `attachedTo` | list<[AttachedTo](shapes-1.md#attachedto)> | no |  | The entities that the policy is attached to. For identity, session, and resource-based policies, this is typically a single entity. For organization control policies (SCPs and RCPs), it can be multiple entities at different levels of the organization hierarchy. |
| `policySource` | map<string, string> | no |  | What the policy was built from, such as a KMS key policy or grant. Absent for other policies.<br>The `type` and `typeName` keys are always present. `type` identifies the policy-source kind. `typeName` is its readable name. Compare `type`, not `typeName`.<br>A policy source can include additional keys that depend on its type. For example, a KMS grant includes a `grantId` key that identifies the grant. A grant has no ARN. Use the grant ID with the KMS key ARN in `attachedTo` to find the grant with the AWS KMS `ListGrants` operation.<br>New types and keys can be added, so clients should ignore types and keys they don't recognize. |

### PolicyOverride

- Kind: structure
- Specifies a policy to replace during the test, including its URI and replacement document.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyUri` | string | yes | length 1..2048 | The URI that identifies the policy to replace. Use the `uri` value from the `policies` list returned by `GetRequestAuthorizationDetails` for the same authorization ID. For a managed policy, the URI is the policy ARN. For an inline policy, the URI is an identifier generated by AWS. |
| `policyDocument` | document | yes |  | The complete replacement policy document as a JSON object. Use the same format returned by `GetRequestAuthorizationPolicy`. The only supported top-level elements are `Version` and `Statement`. |

### PolicyType

- Kind: enum
- The policy type.

| Value | Description |
|---|---|
| `IDENTITY_BASED_POLICY` |  |
| `RESOURCE_BASED_POLICY` |  |
| `PERMISSIONS_BOUNDARY` |  |
| `SESSION_POLICY` |  |
| `SERVICE_CONTROL_POLICY` |  |
| `RESOURCE_CONTROL_POLICY` |  |
| `VPC_ENDPOINT_POLICY` |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested policy or authorization details do not exist in this region or have expired. Verify that the authorization ID from the access denied error message is correct and the call is made in the region where the denial occurred. Ensure that the calling principal belongs to the same account or organization as the original denied request. If you specified a policy URI, verify that it is from the `policies` list that `GetRequestAuthorizationDetails` returns for the same authorization ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

### StatementEffect

- Kind: enum
- The effect of a matched statement.

| Value | Description |
|---|---|
| `ALLOW` |  |
| `DENY` |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request is malformed or is missing one or more required parameters. Check the request parameters and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/iam-toolbox/service/2018-05-10/iam-toolbox-2018-05-10.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: members of the data type `Evaluation`: `matchedPolicies` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Use checks, which group matched policies by the requirement they apply to.", since "2026-11-13").

## Related

- [README](README.md)
