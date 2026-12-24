---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock/service/2023-04-20/bedrock-2023-04-20.json
---

# Amazon Bedrock data types (bedrock) (part 1/3)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `bedrock`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock/service/2023-04-20/bedrock-2023-04-20.json#L1822-L1828 (shape `AutomatedReasoningCheckNoTranslationsFinding`, lines 1822-1828 of the model file, verbatim):

```json
    "com.amazonaws.bedrock#AutomatedReasoningCheckNoTranslationsFinding": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Indicates that no relevant logical information could be extracted from the input for validation.</p>"
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- The request is denied because of missing access permissions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### AdvancedPromptOptimizationInputConfig

- Kind: structure
- Contains the input data configuration for an advanced prompt optimization job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][-.a-z0-9]{1,61}[a-z0-9](?:/[-!_*'().a-z0-9A-Z]+(?:/[-!_*'().a-z0-9A-Z]+)*)?/?$` | The S3 URI of the JSONL input file containing prompt templates and evaluation samples. |

### AdvancedPromptOptimizationJobStatus

- Kind: enum
- The status of an advanced prompt optimization job.

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `PartiallyCompleted` |  |
| `Stopping` |  |
| `Stopped` |  |
| `Deleting` |  |

### AdvancedPromptOptimizationJobSummary

- Kind: structure
- Contains a summary of an advanced prompt optimization job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobArn` | string | yes | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:advanced-prompt-optimization-job/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the job. |
| `jobName` | string | yes | length 1..100; pattern `^[a-zA-Z0-9][a-zA-Z0-9.+-]*$` | The name of the job. |
| `jobStatus` | [AdvancedPromptOptimizationJobStatus](shapes-1.md#advancedpromptoptimizationjobstatus) | yes |  | The status of the job. |
| `creationTime` | timestamp | yes |  | The time at which the job was created. |
| `lastModifiedTime` | timestamp | no |  | The time at which the job was last modified. |

### AdvancedPromptOptimizationOutputConfig

- Kind: structure
- Contains the output data configuration for an advanced prompt optimization job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | yes | length 1..1024; pattern `^s3://[a-z0-9][-.a-z0-9]{1,61}[a-z0-9](?:/[-!_*'().a-z0-9A-Z]+(?:/[-!_*'().a-z0-9A-Z]+)*)?/$` | The S3 URI prefix where the optimization results will be written. |

### AgreementAvailability

- Kind: structure
- Information about the agreement availability

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `status` | [AgreementStatus](shapes-1.md#agreementstatus) | yes |  | Status of the agreement. |
| `errorMessage` | string | no |  | Error message. |

### AgreementStatus

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `PENDING` |  |
| `NOT_AVAILABLE` |  |
| `ERROR` |  |

### ApplicationType

- Kind: enum

| Value | Description |
|---|---|
| `ModelEvaluation` |  |
| `RagEvaluation` |  |

### AttributeType

- Kind: enum

| Value | Description |
|---|---|
| `STRING` |  |
| `NUMBER` |  |
| `BOOLEAN` |  |
| `STRING_LIST` |  |

### AuthorizationStatus

- Kind: enum

| Value | Description |
|---|---|
| `AUTHORIZED` |  |
| `NOT_AUTHORIZED` |  |

### AutomatedReasoningCheckFinding

- Kind: union
- Represents the result of an Automated Reasoning validation check, indicating whether the content is logically valid, invalid, or falls into other categories based on the policy rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `valid` | [AutomatedReasoningCheckValidFinding](shapes-1.md#automatedreasoningcheckvalidfinding) | no |  | Indicates that the claims are true. The claims are implied by the premises and the Automated Reasoning policy. Given the Automated Reasoning policy and premises, it is not possible for these claims to be false. |
| `invalid` | [AutomatedReasoningCheckInvalidFinding](shapes-1.md#automatedreasoningcheckinvalidfinding) | no |  | Indicates that the claims are false. The claims are not implied by the premises and Automated Reasoning policy. Furthermore, there exist different claims that are consistent with the premises and Automated Reasoning policy. |
| `satisfiable` | [AutomatedReasoningCheckSatisfiableFinding](shapes-1.md#automatedreasoningchecksatisfiablefinding) | no |  | Indicates that the claims can be true or false. It depends on what assumptions are made for the claim to be implied from the premises and Automated Reasoning policy rules. In this situation, different assumptions can make input claims false and alternative claims true. |
| `impossible` | [AutomatedReasoningCheckImpossibleFinding](shapes-1.md#automatedreasoningcheckimpossiblefinding) | no |  | Indicates that Automated Reasoning cannot make a statement about the claims. This can happen if the premises are logically incorrect, or if there is a conflict within the Automated Reasoning policy itself. |
| `translationAmbiguous` | [AutomatedReasoningCheckTranslationAmbiguousFinding](shapes-1.md#automatedreasoningchecktranslationambiguousfinding) | no |  | Indicates that an ambiguity was detected in the translation, making it unsound to continue with validity checking. Additional context or follow-up questions might be needed to get translation to succeed. |
| `tooComplex` | [AutomatedReasoningCheckTooComplexFinding](shapes-1.md#automatedreasoningchecktoocomplexfinding) | no |  | Indicates that the input contains too much information for Automated Reasoning to process within its latency limits. |
| `noTranslations` | [AutomatedReasoningCheckNoTranslationsFinding](shapes-1.md#automatedreasoningchecknotranslationsfinding) | no |  | Identifies that some or all of the input prompt wasn't translated into logic. This can happen if the input isn't relevant to the Automated Reasoning policy, or if the policy doesn't have variables to model relevant input. |

### AutomatedReasoningCheckImpossibleFinding

- Kind: structure
- Indicates that no valid claims can be made due to logical contradictions in the premises or rules.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `translation` | [AutomatedReasoningCheckTranslation](shapes-1.md#automatedreasoningchecktranslation) | no |  | The logical translation of the input that this finding evaluates. |
| `contradictingRules` | list<[AutomatedReasoningCheckRule](shapes-1.md#automatedreasoningcheckrule)> | no |  | The automated reasoning policy rules that contradict the claims and/or premises in the input. |
| `logicWarning` | [AutomatedReasoningCheckLogicWarning](shapes-1.md#automatedreasoningchecklogicwarning) | no |  | Indication of a logic issue with the translation without needing to consider the automated reasoning policy rules. |

### AutomatedReasoningCheckInputTextReference

- Kind: structure
- References a portion of the original input text that corresponds to logical elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `text` | string | no | length ..1000; sensitive | The specific text from the original input that this reference points to. |

### AutomatedReasoningCheckInvalidFinding

- Kind: structure
- Indicates that the claims are logically false and contradictory to the established rules or premises.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `translation` | [AutomatedReasoningCheckTranslation](shapes-1.md#automatedreasoningchecktranslation) | no |  | The logical translation of the input that this finding invalidates. |
| `contradictingRules` | list<[AutomatedReasoningCheckRule](shapes-1.md#automatedreasoningcheckrule)> | no |  | The automated reasoning policy rules that contradict the claims in the input. |
| `logicWarning` | [AutomatedReasoningCheckLogicWarning](shapes-1.md#automatedreasoningchecklogicwarning) | no |  | Indication of a logic issue with the translation without needing to consider the automated reasoning policy rules. |

### AutomatedReasoningCheckLogicWarning

- Kind: structure
- Identifies logical issues in the translated statements that exist independent of any policy rules, such as statements that are always true or always false.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [AutomatedReasoningCheckLogicWarningType](shapes-1.md#automatedreasoningchecklogicwarningtype) | no |  | The category of the detected logical issue, such as statements that are always true or always false. |
| `premises` | list<[AutomatedReasoningLogicStatement](shapes-1.md#automatedreasoninglogicstatement)> | no |  | The logical statements that serve as premises under which the claims are validated. |
| `claims` | list<[AutomatedReasoningLogicStatement](shapes-1.md#automatedreasoninglogicstatement)> | no |  | The logical statements that are validated while assuming the policy and premises. |

### AutomatedReasoningCheckLogicWarningType

- Kind: enum

| Value | Description |
|---|---|
| `ALWAYS_TRUE` |  |
| `ALWAYS_FALSE` |  |

### AutomatedReasoningCheckNoTranslationsFinding

- Kind: structure
- Indicates that no relevant logical information could be extracted from the input for validation.

(no members)

### AutomatedReasoningCheckResult

- Kind: enum

| Value | Description |
|---|---|
| `VALID` |  |
| `INVALID` |  |
| `SATISFIABLE` |  |
| `IMPOSSIBLE` |  |
| `TRANSLATION_AMBIGUOUS` |  |
| `TOO_COMPLEX` |  |
| `NO_TRANSLATION` |  |

### AutomatedReasoningCheckRule

- Kind: structure
- References a specific automated reasoning policy rule that was applied during evaluation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no | length 12..12; pattern `^[A-Z][0-9A-Z]{11}$` | The unique identifier of the automated reasoning rule. |
| `policyVersionArn` | string | no | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The ARN of the automated reasoning policy version that contains this rule. |

### AutomatedReasoningCheckSatisfiableFinding

- Kind: structure
- Indicates that the claims could be either true or false depending on additional assumptions not provided in the input.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `translation` | [AutomatedReasoningCheckTranslation](shapes-1.md#automatedreasoningchecktranslation) | no |  | The logical translation of the input that this finding evaluates. |
| `claimsTrueScenario` | [AutomatedReasoningCheckScenario](shapes-1.md#automatedreasoningcheckscenario) | no |  | An example scenario demonstrating how the claims could be logically true. |
| `claimsFalseScenario` | [AutomatedReasoningCheckScenario](shapes-1.md#automatedreasoningcheckscenario) | no |  | An example scenario demonstrating how the claims could be logically false. |
| `logicWarning` | [AutomatedReasoningCheckLogicWarning](shapes-1.md#automatedreasoningchecklogicwarning) | no |  | Indication of a logic issue with the translation without needing to consider the automated reasoning policy rules. |

### AutomatedReasoningCheckScenario

- Kind: structure
- Represents a logical scenario where claims can be evaluated as true or false, containing specific logical assignments.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `statements` | list<[AutomatedReasoningLogicStatement](shapes-1.md#automatedreasoninglogicstatement)> | no |  | List of logical assignments and statements that define this scenario. |

### AutomatedReasoningCheckTooComplexFinding

- Kind: structure
- Indicates that the input exceeds the processing capacity due to the volume or complexity of the logical information.

(no members)

### AutomatedReasoningCheckTranslation

- Kind: structure
- Contains the logical translation of natural language input into formal logical statements, including premises, claims, and confidence scores.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `premises` | list<[AutomatedReasoningLogicStatement](shapes-1.md#automatedreasoninglogicstatement)> | no |  | The logical statements that serve as the foundation or assumptions for the claims. |
| `claims` | list<[AutomatedReasoningLogicStatement](shapes-1.md#automatedreasoninglogicstatement)> | yes |  | The logical statements that are being validated against the premises and policy rules. |
| `untranslatedPremises` | list<[AutomatedReasoningCheckInputTextReference](shapes-1.md#automatedreasoningcheckinputtextreference)> | no |  | References to portions of the original input text that correspond to the premises but could not be fully translated. |
| `untranslatedClaims` | list<[AutomatedReasoningCheckInputTextReference](shapes-1.md#automatedreasoningcheckinputtextreference)> | no |  | References to portions of the original input text that correspond to the claims but could not be fully translated. |
| `confidence` | double | yes | range 0..1 | A confidence score between 0 and 1 indicating how certain the system is about the logical translation. |

### AutomatedReasoningCheckTranslationAmbiguousFinding

- Kind: structure
- Indicates that the input has multiple valid logical interpretations, requiring additional context or clarification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `options` | list<[AutomatedReasoningCheckTranslationOption](shapes-1.md#automatedreasoningchecktranslationoption)> | no | length ..2 | Different logical interpretations that were detected during translation of the input. |
| `differenceScenarios` | list<[AutomatedReasoningCheckScenario](shapes-1.md#automatedreasoningcheckscenario)> | no | length ..2 | Scenarios showing how the different translation options differ in meaning. |

### AutomatedReasoningCheckTranslationOption

- Kind: structure
- Represents one possible logical interpretation of ambiguous input content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `translations` | list<[AutomatedReasoningCheckTranslation](shapes-1.md#automatedreasoningchecktranslation)> | no |  | Different logical interpretations that were detected during translation of the input. |

### AutomatedReasoningCheckValidFinding

- Kind: structure
- Indicates that the claims are definitively true and logically implied by the premises, with no possible alternative interpretations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `translation` | [AutomatedReasoningCheckTranslation](shapes-1.md#automatedreasoningchecktranslation) | no |  | The logical translation of the input that this finding validates. |
| `claimsTrueScenario` | [AutomatedReasoningCheckScenario](shapes-1.md#automatedreasoningcheckscenario) | no |  | An example scenario demonstrating how the claims are logically true. |
| `supportingRules` | list<[AutomatedReasoningCheckRule](shapes-1.md#automatedreasoningcheckrule)> | no |  | The automated reasoning policy rules that support why this result is considered valid. |
| `logicWarning` | [AutomatedReasoningCheckLogicWarning](shapes-1.md#automatedreasoningchecklogicwarning) | no |  | Indication of a logic issue with the translation without needing to consider the automated reasoning policy rules. |

### AutomatedReasoningLogicStatement

- Kind: structure
- Represents a logical statement that can be expressed both in formal logic notation and natural language, providing dual representations for better understanding and validation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `logic` | string | yes | length ..1000; sensitive | The formal logic representation of the statement using mathematical notation and logical operators. |
| `naturalLanguage` | string | no | length ..1000; sensitive | The natural language representation of the logical statement, providing a human-readable interpretation of the formal logic. |

### AutomatedReasoningPolicyAddRuleAnnotation

- Kind: structure
- An annotation for adding a new rule to an Automated Reasoning policy using a formal logical expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `expression` | string | yes | length ..2048; pattern `^[\s\S]+$`; sensitive | The formal logical expression that defines the rule, using mathematical notation and referencing policy variables and types. |

### AutomatedReasoningPolicyAddRuleFromNaturalLanguageAnnotation

- Kind: structure
- An annotation for adding a new rule to the policy by converting a natural language description into a formal logical expression.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `naturalLanguage` | string | yes | length ..1024; pattern `^[\s\S]+$`; sensitive | The natural language description of the rule that should be converted into a formal logical expression. |

### AutomatedReasoningPolicyAddRuleMutation

- Kind: structure
- A mutation operation that adds a new rule to the policy definition during the build process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rule` | [AutomatedReasoningPolicyDefinitionRule](shapes-1.md#automatedreasoningpolicydefinitionrule) | yes |  | The rule definition that specifies the formal logical expression and metadata for the new rule being added to the policy. |

### AutomatedReasoningPolicyAddTypeAnnotation

- Kind: structure
- An annotation for adding a new custom type to an Automated Reasoning policy, defining a set of possible values for variables.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$`; sensitive | The name of the new custom type. This name will be used to reference the type in variable definitions and rules. |
| `description` | string | yes | length ..1024; pattern `^[\s\S]+$`; sensitive | A description of what the custom type represents and how it should be used in the policy. |
| `values` | list<[AutomatedReasoningPolicyDefinitionTypeValue](shapes-1.md#automatedreasoningpolicydefinitiontypevalue)> | yes | length 1..150 | The list of possible values that variables of this type can take, each with its own description and identifier. |

### AutomatedReasoningPolicyAddTypeMutation

- Kind: structure
- A mutation operation that adds a new custom type to the policy definition during the build process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [AutomatedReasoningPolicyDefinitionType](shapes-1.md#automatedreasoningpolicydefinitiontype) | yes |  | The type definition that specifies the name, description, and possible values for the new custom type being added to the policy. |

### AutomatedReasoningPolicyAddTypeValue

- Kind: structure
- Represents a single value that can be added to an existing custom type in the policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | yes | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$` | The identifier or name of the new value to add to the type. |
| `description` | string | no | length ..1024; pattern `^[\s\S]+$`; sensitive | A description of what this new type value represents and when it should be used. |

### AutomatedReasoningPolicyAddVariableAnnotation

- Kind: structure
- An annotation for adding a new variable to an Automated Reasoning policy, which can be used in rule expressions.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$`; sensitive | The name of the new variable. This name will be used to reference the variable in rule expressions. |
| `type` | string | yes | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$`; sensitive | The type of the variable, which can be a built-in type (like string or number) or a custom type defined in the policy. |
| `description` | string | yes | length ..1024; pattern `^[\s\S]+$`; sensitive | A description of what the variable represents and how it should be used in rules. |

### AutomatedReasoningPolicyAddVariableMutation

- Kind: structure
- A mutation operation that adds a new variable to the policy definition during the build process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `variable` | [AutomatedReasoningPolicyDefinitionVariable](shapes-1.md#automatedreasoningpolicydefinitionvariable) | yes |  | The variable definition that specifies the name, type, and description for the new variable being added to the policy. |

### AutomatedReasoningPolicyAnnotatedChunk

- Kind: structure
- Represents a portion of a source document with line number annotations. Chunks help organize document content for easier navigation and reference.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `pageNumber` | integer | no |  | The page number where this chunk begins, if the document is divided into pages. |
| `content` | list<[AutomatedReasoningPolicyAnnotatedContent](shapes-1.md#automatedreasoningpolicyannotatedcontent)> | yes |  | The lines of text contained within this chunk, each annotated with its line number. |

### AutomatedReasoningPolicyAnnotatedContent

- Kind: union
- Represents a content element within an annotated chunk. This union type allows for different types of content elements to be included in document chunks, such as individual lines of text with their line numbers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `line` | [AutomatedReasoningPolicyAnnotatedLine](shapes-1.md#automatedreasoningpolicyannotatedline) | no |  | An annotated line of text from the source document, including both the line number and the text content. |

### AutomatedReasoningPolicyAnnotatedLine

- Kind: structure
- Represents a single line of text from a source document, annotated with its line number for precise referencing.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lineNumber` | integer | no |  | The line number of this text within the source document. |
| `lineText` | string | no | length ..256; sensitive | The actual text content of this line from the source document. |

### AutomatedReasoningPolicyAnnotation

- Kind: union
- Contains the various operations that can be performed on an Automated Reasoning policy, including adding, updating, and deleting rules, variables, and types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `addType` | [AutomatedReasoningPolicyAddTypeAnnotation](shapes-1.md#automatedreasoningpolicyaddtypeannotation) | no |  | An operation to add a new custom type to the policy, defining a set of possible values for policy variables. |
| `updateType` | [AutomatedReasoningPolicyUpdateTypeAnnotation](shapes-1.md#automatedreasoningpolicyupdatetypeannotation) | no |  | An operation to modify an existing custom type in the policy, such as changing its name, description, or allowed values. |
| `deleteType` | [AutomatedReasoningPolicyDeleteTypeAnnotation](shapes-1.md#automatedreasoningpolicydeletetypeannotation) | no |  | An operation to remove a custom type from the policy. The type must not be referenced by any variables or rules. |
| `addVariable` | [AutomatedReasoningPolicyAddVariableAnnotation](shapes-1.md#automatedreasoningpolicyaddvariableannotation) | no |  | An operation to add a new variable to the policy, which can be used in rule expressions to represent dynamic values. |
| `updateVariable` | [AutomatedReasoningPolicyUpdateVariableAnnotation](shapes-1.md#automatedreasoningpolicyupdatevariableannotation) | no |  | An operation to modify an existing variable in the policy, such as changing its name, type, or description. |
| `deleteVariable` | [AutomatedReasoningPolicyDeleteVariableAnnotation](shapes-1.md#automatedreasoningpolicydeletevariableannotation) | no |  | An operation to remove a variable from the policy. The variable must not be referenced by any rules. |
| `addRule` | [AutomatedReasoningPolicyAddRuleAnnotation](shapes-1.md#automatedreasoningpolicyaddruleannotation) | no |  | An operation to add a new logical rule to the policy using formal mathematical expressions. |
| `updateRule` | [AutomatedReasoningPolicyUpdateRuleAnnotation](shapes-1.md#automatedreasoningpolicyupdateruleannotation) | no |  | An operation to modify an existing rule in the policy, such as changing its logical expression or conditions. |
| `deleteRule` | [AutomatedReasoningPolicyDeleteRuleAnnotation](shapes-1.md#automatedreasoningpolicydeleteruleannotation) | no |  | An operation to remove a rule from the policy. |
| `addRuleFromNaturalLanguage` | [AutomatedReasoningPolicyAddRuleFromNaturalLanguageAnnotation](shapes-1.md#automatedreasoningpolicyaddrulefromnaturallanguageannotation) | no |  | An operation to add a new rule by converting natural language descriptions into formal logical expressions. |
| `updateFromRulesFeedback` | [AutomatedReasoningPolicyUpdateFromRuleFeedbackAnnotation](shapes-1.md#automatedreasoningpolicyupdatefromrulefeedbackannotation) | no |  | An operation to update the policy based on feedback about how specific rules performed during testing or validation. |
| `updateFromScenarioFeedback` | [AutomatedReasoningPolicyUpdateFromScenarioFeedbackAnnotation](shapes-1.md#automatedreasoningpolicyupdatefromscenariofeedbackannotation) | no |  | An operation to update the policy based on feedback about how it performed on specific test scenarios. |
| `ingestContent` | [AutomatedReasoningPolicyIngestContentAnnotation](shapes-1.md#automatedreasoningpolicyingestcontentannotation) | no |  | An operation to process and incorporate new content into the policy, extracting additional rules and concepts. |

### AutomatedReasoningPolicyAnnotationStatus

- Kind: enum

| Value | Description |
|---|---|
| `APPLIED` |  |
| `FAILED` |  |

### AutomatedReasoningPolicyAtomicStatement

- Kind: structure
- Represents a single, indivisible statement extracted from a source document. Atomic statements are the fundamental units used to ground policy rules and variables to their source material.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length ..8; pattern `^[a-zA-Z0-9]*$` | A unique identifier for this atomic statement within the fidelity report. |
| `text` | string | yes | length ..1024; sensitive | The actual text content of the atomic statement as extracted from the source document. |
| `location` | [AutomatedReasoningPolicyStatementLocation](shapes-1.md#automatedreasoningpolicystatementlocation) | yes |  | Information about where this statement appears in the source document, including line numbers. |

### AutomatedReasoningPolicyBuildDocumentContentType

- Kind: enum

| Value | Description |
|---|---|
| `pdf` |  |
| `txt` |  |

### AutomatedReasoningPolicyBuildLog

- Kind: structure
- Contains detailed logging information about the policy build process, including steps taken, decisions made, and any issues encountered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entries` | list<[AutomatedReasoningPolicyBuildLogEntry](shapes-1.md#automatedreasoningpolicybuildlogentry)> | yes |  | A list of log entries documenting each step in the policy build process, including timestamps, status, and detailed messages. |

### AutomatedReasoningPolicyBuildLogEntry

- Kind: structure
- Represents a single entry in the policy build log, containing information about a specific step or event in the build process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `annotation` | [AutomatedReasoningPolicyAnnotation](shapes-1.md#automatedreasoningpolicyannotation) | yes |  | The annotation or operation that was being processed when this log entry was created. |
| `status` | [AutomatedReasoningPolicyAnnotationStatus](shapes-1.md#automatedreasoningpolicyannotationstatus) | yes |  | The status of the build step (e.g., SUCCESS, FAILED, IN_PROGRESS). |
| `buildSteps` | list<[AutomatedReasoningPolicyBuildStep](shapes-1.md#automatedreasoningpolicybuildstep)> | yes |  | Detailed information about the specific build steps that were executed, including any sub-operations or transformations. |

### AutomatedReasoningPolicyBuildMessageType

- Kind: enum

| Value | Description |
|---|---|
| `INFO` |  |
| `WARNING` |  |
| `ERROR` |  |

### AutomatedReasoningPolicyBuildResultAssetManifest

- Kind: structure
- A catalog of all artifacts produced by a build workflow, providing a comprehensive list of available assets including their types and identifiers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `entries` | list<[AutomatedReasoningPolicyBuildResultAssetManifestEntry](shapes-1.md#automatedreasoningpolicybuildresultassetmanifestentry)> | yes |  | The list of asset entries in the manifest, each describing an available artifact that can be retrieved. |

### AutomatedReasoningPolicyBuildResultAssetManifestEntry

- Kind: structure
- Represents a single entry in the asset manifest, describing one artifact produced by the build workflow.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `assetType` | [AutomatedReasoningPolicyBuildResultAssetType](shapes-1.md#automatedreasoningpolicybuildresultassettype) | yes |  | The type of asset (e.g., BUILD_LOG, QUALITY_REPORT, POLICY_DEFINITION, GENERATED_TEST_CASES, POLICY_SCENARIOS, FIDELITY_REPORT, ASSET_MANIFEST, SOURCE_DOCUMENT). |
| `assetName` | string | no | length ..256; sensitive | A human-readable name for the asset, if applicable. This helps identify specific documents or reports within the workflow results. |
| `assetId` | string | no | length ..36; pattern `^[0-9a-fA-F\-]+$` | A unique identifier for the asset, if applicable. Use this ID when requesting specific assets through the API. |

### AutomatedReasoningPolicyBuildResultAssetType

- Kind: enum

| Value | Description |
|---|---|
| `BUILD_LOG` |  |
| `QUALITY_REPORT` |  |
| `POLICY_DEFINITION` |  |
| `GENERATED_TEST_CASES` |  |
| `POLICY_SCENARIOS` |  |
| `FIDELITY_REPORT` |  |
| `ASSET_MANIFEST` |  |
| `SOURCE_DOCUMENT` |  |

### AutomatedReasoningPolicyBuildResultAssets

- Kind: union
- Contains the various assets generated during a policy build workflow, including logs, quality reports, test cases, and the final policy definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyDefinition` | [AutomatedReasoningPolicyDefinition](shapes-1.md#automatedreasoningpolicydefinition) | no |  | The complete policy definition generated by the build workflow, containing all rules, variables, and custom types extracted from the source documents. |
| `qualityReport` | [AutomatedReasoningPolicyDefinitionQualityReport](shapes-1.md#automatedreasoningpolicydefinitionqualityreport) | no |  | A comprehensive report analyzing the quality of the generated policy, including metrics about rule coverage, potential conflicts, and unused elements. |
| `buildLog` | [AutomatedReasoningPolicyBuildLog](shapes-1.md#automatedreasoningpolicybuildlog) | no |  | The complete build log containing detailed information about each step in the policy generation process. |
| `generatedTestCases` | [AutomatedReasoningPolicyGeneratedTestCases](shapes-1.md#automatedreasoningpolicygeneratedtestcases) | no |  | A comprehensive test suite generated by the build workflow, providing validation capabilities for automated reasoning policies. |
| `policyScenarios` | [AutomatedReasoningPolicyScenarios](shapes-1.md#automatedreasoningpolicyscenarios) | no |  | An entity encompassing all the policy scenarios generated by the build workflow, which can be used to validate an Automated Reasoning policy. |
| `assetManifest` | [AutomatedReasoningPolicyBuildResultAssetManifest](shapes-1.md#automatedreasoningpolicybuildresultassetmanifest) | no |  | A manifest listing all available artifacts produced by the build workflow. This provides a catalog of all assets that can be retrieved, including their types, names, and identifiers. |
| `document` | [AutomatedReasoningPolicySourceDocument](shapes-1.md#automatedreasoningpolicysourcedocument) | no |  | A source document that was used as input during the build workflow. This allows you to retrieve the original documents that were processed to generate the policy. |
| `fidelityReport` | [AutomatedReasoningPolicyFidelityReport](shapes-1.md#automatedreasoningpolicyfidelityreport) | no |  | A comprehensive fidelity report that measures how accurately the generated policy represents the source documents. The report includes coverage and accuracy scores, along with detailed grounding information for rules and variables. |

### AutomatedReasoningPolicyBuildStep

- Kind: structure
- Represents a single step in the policy build process, containing context about what was being processed and any messages or results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `context` | [AutomatedReasoningPolicyBuildStepContext](shapes-1.md#automatedreasoningpolicybuildstepcontext) | yes |  | Contextual information about what was being processed during this build step, such as the type of operation or the source material being analyzed. |
| `priorElement` | [AutomatedReasoningPolicyDefinitionElement](shapes-1.md#automatedreasoningpolicydefinitionelement) | no |  | Reference to the previous element or step in the build process, helping to trace the sequence of operations. |
| `messages` | list<[AutomatedReasoningPolicyBuildStepMessage](shapes-1.md#automatedreasoningpolicybuildstepmessage)> | yes |  | A list of messages generated during this build step, including informational messages, warnings, and error details. |

### AutomatedReasoningPolicyBuildStepContext

- Kind: union
- Provides context about what type of operation was being performed during a build step.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `planning` | [AutomatedReasoningPolicyPlanning](shapes-1.md#automatedreasoningpolicyplanning) | no |  | Indicates that this build step was part of the planning phase, where the system determines what operations to perform. |
| `mutation` | [AutomatedReasoningPolicyMutation](shapes-1.md#automatedreasoningpolicymutation) | no |  | Indicates that this build step involved modifying the policy structure, such as adding or updating rules, variables, or types. |

### AutomatedReasoningPolicyBuildStepMessage

- Kind: structure
- Represents a message generated during a build step, providing information about what happened or any issues encountered.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | yes |  | The content of the message, describing what occurred during the build step. |
| `messageType` | [AutomatedReasoningPolicyBuildMessageType](shapes-1.md#automatedreasoningpolicybuildmessagetype) | yes |  | The type of message (e.g., INFO, WARNING, ERROR) indicating its severity and purpose. |

### AutomatedReasoningPolicyBuildWorkflowDocument

- Kind: structure
- Represents a source document used in the policy build workflow, containing the content and metadata needed for policy generation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `document` | blob | yes | length 1..5000000; sensitive | The actual content of the source document that will be analyzed to extract policy rules and concepts. |
| `documentContentType` | [AutomatedReasoningPolicyBuildDocumentContentType](shapes-1.md#automatedreasoningpolicybuilddocumentcontenttype) | yes |  | The MIME type of the document content (e.g., text/plain, application/pdf, text/markdown). |
| `documentName` | string | yes | length ..256; sensitive | A descriptive name for the document that helps identify its purpose and content. |
| `documentDescription` | string | no | length ..4000; sensitive | A detailed description of the document's content and how it should be used in the policy generation process. |

### AutomatedReasoningPolicyBuildWorkflowRepairContent

- Kind: structure
- Contains content and instructions for repairing or improving an existing Automated Reasoning policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `annotations` | list<[AutomatedReasoningPolicyAnnotation](shapes-1.md#automatedreasoningpolicyannotation)> | yes | length 0..10 | Specific annotations or modifications to apply during the policy repair process, such as rule corrections or variable updates. |

### AutomatedReasoningPolicyBuildWorkflowSource

- Kind: structure
- Defines the source content for a policy build workflow, which can include documents, repair instructions, or other input materials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyDefinition` | [AutomatedReasoningPolicyDefinition](shapes-1.md#automatedreasoningpolicydefinition) | no |  | An existing policy definition that serves as the starting point for the build workflow, typically used in policy repair or update scenarios. |
| `workflowContent` | [AutomatedReasoningPolicyWorkflowTypeContent](shapes-1.md#automatedreasoningpolicyworkflowtypecontent) | no |  | The actual content to be processed in the build workflow, such as documents to analyze or repair instructions to apply. |

### AutomatedReasoningPolicyBuildWorkflowStatus

- Kind: enum

| Value | Description |
|---|---|
| `SCHEDULED` |  |
| `CANCEL_REQUESTED` |  |
| `PREPROCESSING` |  |
| `BUILDING` |  |
| `TESTING` |  |
| `COMPLETED` |  |
| `FAILED` |  |
| `CANCELLED` |  |

### AutomatedReasoningPolicyBuildWorkflowSummary

- Kind: structure
- Provides a summary of a policy build workflow, including its current status, timing information, and key identifiers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy associated with this build workflow. |
| `buildWorkflowId` | string | yes | length ..36; pattern `^[a-f0-9]{8}-?[a-f0-9]{4}-?4[a-f0-9]{3}-?[89ab][a-f0-9]{3}-?[a-f0-9]{12}$` | The unique identifier of the build workflow. |
| `status` | [AutomatedReasoningPolicyBuildWorkflowStatus](shapes-1.md#automatedreasoningpolicybuildworkflowstatus) | yes |  | The current status of the build workflow (e.g., RUNNING, COMPLETED, FAILED, CANCELLED). |
| `buildWorkflowType` | [AutomatedReasoningPolicyBuildWorkflowType](shapes-1.md#automatedreasoningpolicybuildworkflowtype) | yes |  | The type of build workflow (e.g., DOCUMENT_INGESTION, POLICY_REPAIR). |
| `createdAt` | timestamp | yes |  | The timestamp when the build workflow was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the build workflow was last updated. |

### AutomatedReasoningPolicyBuildWorkflowType

- Kind: enum

| Value | Description |
|---|---|
| `INGEST_CONTENT` |  |
| `REFINE_POLICY` |  |
| `IMPORT_POLICY` |  |
| `GENERATE_FIDELITY_REPORT` |  |
| `GENERATE_POLICY_SCENARIOS` |  |
| `RESOLVE_POLICY_AMBIGUITIES` |  |
| `ITERATIVELY_REFINE_POLICY` |  |

### AutomatedReasoningPolicyDefinition

- Kind: structure
- Contains the formal logic rules, variables, and custom variable types that define an Automated Reasoning policy. The policy definition specifies the constraints used to validate foundation model responses for accuracy and logical consistency.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `version` | string | no | model default `"1"` | The version of the policy definition format. |
| `types` | list<[AutomatedReasoningPolicyDefinitionType](shapes-1.md#automatedreasoningpolicydefinitiontype)> | no | length 0..150 | The custom user-defined vairable types used in the policy. Types are enum-based variable types that provide additional context beyond the predefined variable types. |
| `rules` | list<[AutomatedReasoningPolicyDefinitionRule](shapes-1.md#automatedreasoningpolicydefinitionrule)> | no | length 0..1500 | The formal logic rules extracted from the source document. Rules define the logical constraints that determine whether model responses are valid, invalid, or satisfiable. |
| `variables` | list<[AutomatedReasoningPolicyDefinitionVariable](shapes-1.md#automatedreasoningpolicydefinitionvariable)> | no | length 0..600 | The variables that represent concepts in the policy. Variables can have values assigned when translating natural language into formal logic. Their descriptions are crucial for accurate translation. |

### AutomatedReasoningPolicyDefinitionElement

- Kind: union
- Represents a single element in an Automated Reasoning policy definition, such as a rule, variable, or type definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyDefinitionVariable` | [AutomatedReasoningPolicyDefinitionVariable](shapes-1.md#automatedreasoningpolicydefinitionvariable) | no |  | A variable element within the policy definition that represents a concept used in logical expressions and rules. |
| `policyDefinitionType` | [AutomatedReasoningPolicyDefinitionType](shapes-1.md#automatedreasoningpolicydefinitiontype) | no |  | A custom type element within the policy definition that defines a set of possible values for variables. |
| `policyDefinitionRule` | [AutomatedReasoningPolicyDefinitionRule](shapes-1.md#automatedreasoningpolicydefinitionrule) | no |  | A rule element within the policy definition that contains a formal logical expression used for validation. |

### AutomatedReasoningPolicyDefinitionQualityReport

- Kind: structure
- Provides a comprehensive analysis of the quality and completeness of an Automated Reasoning policy definition, highlighting potential issues and optimization opportunities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `typeCount` | integer | yes |  | The total number of custom types defined in the policy. |
| `variableCount` | integer | yes |  | The total number of variables defined in the policy. |
| `ruleCount` | integer | yes |  | The total number of rules defined in the policy. |
| `unusedTypes` | list<string> | yes | length 0..150 | A list of custom types that are defined but not referenced by any variables or rules, suggesting they may be unnecessary. |
| `unusedTypeValues` | list<[AutomatedReasoningPolicyDefinitionTypeValuePair](shapes-1.md#automatedreasoningpolicydefinitiontypevaluepair)> | yes | length 1..22500 | A list of type values that are defined but never used in any rules, indicating potential cleanup opportunities. |
| `unusedVariables` | list<string> | yes | length 0..600 | A list of variables that are defined but not referenced by any rules, suggesting they may be unnecessary. |
| `conflictingRules` | list<string> | yes | length 0..500 | A list of rules that may conflict with each other, potentially leading to inconsistent policy behavior. |
| `disjointRuleSets` | list<[AutomatedReasoningPolicyDisjointRuleSet](shapes-1.md#automatedreasoningpolicydisjointruleset)> | yes |  | Groups of rules that operate on completely separate sets of variables, indicating the policy may be addressing multiple unrelated concerns. |

### AutomatedReasoningPolicyDefinitionRule

- Kind: structure
- Represents a formal logic rule in an Automated Reasoning policy. For example, rules can be expressed as if-then statements that define logical constraints.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 12..12; pattern `^[A-Z][0-9A-Z]{11}$` | The unique identifier of the rule within the policy. |
| `expression` | string | yes | length ..2048; pattern `^[\s\S]+$`; sensitive | The formal logic expression of the rule. |
| `alternateExpression` | string | no | length ..2048; pattern `^[\s\S]+$`; sensitive | The human-readable form of the rule expression, often in natural language or simplified notation. |

### AutomatedReasoningPolicyDefinitionType

- Kind: structure
- Represents a custom user-defined viarble type in an Automated Reasoning policy. Types are enum-based and provide additional context beyond predefined variable types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$`; sensitive | The name of the custom type. |
| `description` | string | no | length ..1024; pattern `^[\s\S]+$`; sensitive | The description of what the custom type represents. |
| `values` | list<[AutomatedReasoningPolicyDefinitionTypeValue](shapes-1.md#automatedreasoningpolicydefinitiontypevalue)> | yes | length 1..150 | The possible values for this enum-based type, each with its own description. |

### AutomatedReasoningPolicyDefinitionTypeValue

- Kind: structure
- Represents a single value within a custom type definition, including its identifier and description.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | yes | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$` | The actual value or identifier for this type value. |
| `description` | string | no | length ..1024; pattern `^[\s\S]+$`; sensitive | A human-readable description explaining what this type value represents and when it should be used. |

### AutomatedReasoningPolicyDefinitionTypeValuePair

- Kind: structure
- Associates a type name with a specific value name, used for referencing type values in rules and other policy elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `typeName` | string | yes | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$`; sensitive | The name of the custom type that contains the referenced value. |
| `valueName` | string | yes | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$` | The name of the specific value within the type. |

### AutomatedReasoningPolicyDefinitionVariable

- Kind: structure
- Represents a variable in an Automated Reasoning policy. Variables represent concepts that can have values assigned during natural language translation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$`; sensitive | The name of the variable. Use descriptive names that clearly indicate the concept being represented. |
| `type` | string | yes | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$`; sensitive | The data type of the variable. Valid types include bool, int, real, enum, and custom types that you can provide. |
| `description` | string | yes | length ..1024; pattern `^[\s\S]+$`; sensitive | The description of the variable that explains what it represents and how users might refer to it. Clear and comprehensive descriptions are essential for accurate natural language translation. |

### AutomatedReasoningPolicyDeleteRuleAnnotation

- Kind: structure
- An annotation for removing a rule from an Automated Reasoning policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleId` | string | yes | length 12..12; pattern `^[A-Z][0-9A-Z]{11}$` | The unique identifier of the rule to delete from the policy. |

### AutomatedReasoningPolicyDeleteRuleMutation

- Kind: structure
- A mutation operation that removes a rule from the policy definition during the build process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes | length 12..12; pattern `^[A-Z][0-9A-Z]{11}$` | The unique identifier of the rule to delete. |

### AutomatedReasoningPolicyDeleteTypeAnnotation

- Kind: structure
- An annotation for removing a custom type from an Automated Reasoning policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$`; sensitive | The name of the custom type to delete from the policy. The type must not be referenced by any variables or rules. |

### AutomatedReasoningPolicyDeleteTypeMutation

- Kind: structure
- A mutation operation that removes a custom type from the policy definition during the build process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$`; sensitive | The name of the custom type to delete. |

### AutomatedReasoningPolicyDeleteTypeValue

- Kind: structure
- Represents a value to be removed from an existing custom type in the policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | yes | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$` | The identifier or name of the value to remove from the type. |

### AutomatedReasoningPolicyDeleteVariableAnnotation

- Kind: structure
- An annotation for removing a variable from an Automated Reasoning policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$`; sensitive | The name of the variable to delete from the policy. The variable must not be referenced by any rules. |

### AutomatedReasoningPolicyDeleteVariableMutation

- Kind: structure
- A mutation operation that removes a variable from the policy definition during the build process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$`; sensitive | The name of the variable to delete. |

### AutomatedReasoningPolicyDisjointRuleSet

- Kind: structure
- Represents a set of rules that operate on completely separate variables, indicating they address different concerns or domains within the policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `variables` | list<string> | yes | length 0..600 | The set of variables that are used by the rules in this disjoint set. |
| `rules` | list<string> | yes | length 0..500 | The list of rules that form this disjoint set, all operating on the same set of variables. |

### AutomatedReasoningPolicyFidelityReport

- Kind: structure
- A comprehensive analysis report that measures how accurately a generated policy represents the source documents. The report includes coverage and accuracy scores, detailed grounding information linking policy elements to source statements, and annotated document content.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `coverageScore` | double | yes | range 0.0..1.0 | A score from 0.0 to 1.0 indicating how well the policy covers the statements in the source documents. A higher score means more of the source content is represented in the policy. |
| `accuracyScore` | double | yes | range 0.0..1.0 | A score from 0.0 to 1.0 indicating how accurate the policy rules are relative to the source documents. A higher score means the policy rules more faithfully represent the source material. |
| `ruleReports` | map<string, [AutomatedReasoningPolicyRuleReport](shapes-1.md#automatedreasoningpolicyrulereport)> | yes |  | A mapping from rule identifiers to detailed fidelity reports for each rule, showing which source statements ground each rule and how accurate it is. |
| `variableReports` | map<string, [AutomatedReasoningPolicyVariableReport](shapes-1.md#automatedreasoningpolicyvariablereport)> | yes |  | A mapping from variable names to detailed fidelity reports for each variable, showing which source statements ground each variable and how accurate it is. |
| `documentSources` | list<[AutomatedReasoningPolicyReportSourceDocument](shapes-1.md#automatedreasoningpolicyreportsourcedocument)> | yes |  | A list of source documents with their content broken down into atomic statements and annotated with line numbers for precise referencing. |

### AutomatedReasoningPolicyGenerateFidelityReportContent

- Kind: union
- Configuration for generating a fidelity report, which can either analyze new documents or update an existing fidelity report with a new policy definition.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `documents` | list<[AutomatedReasoningPolicyBuildWorkflowDocument](shapes-1.md#automatedreasoningpolicybuildworkflowdocument)> | no | length 0..5 | Source documents to analyze for generating a new fidelity report. The documents will be processed to create atomic statements and grounding information. |

### AutomatedReasoningPolicyGeneratedTestCase

- Kind: structure
- Represents a generated test case, consisting of query content, guard content, and expected results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `queryContent` | string | yes | length ..1024; sensitive | The input query or prompt that generated the content. This provides context for the validation. |
| `guardContent` | string | yes | length ..2048; sensitive | The output content that's validated by the Automated Reasoning policy. This represents the foundation model response that will be checked for accuracy. |
| `expectedAggregatedFindingsResult` | [AutomatedReasoningCheckResult](shapes-1.md#automatedreasoningcheckresult) | yes |  | The expected results of the generated test case. Possible values include:<br>- `VALID` - The claims are true. The claims are implied by the premises and the Automated Reasoning policy. Given the Automated Reasoning policy and premises, it is not possible for these claims to be false. In other words, there are no alternative answers that are true that contradict the claims.<br>- `INVALID` - The claims are false. The claims are not implied by the premises and Automated Reasoning policy. Furthermore, there exists different claims that are consistent with the premises and Automated Reasoning policy.<br>- `SATISFIABLE` - The claims can be true or false. It depends on what assumptions are made for the claim to be implied from the premises and Automated Reasoning policy rules. In this situation, different assumptions can make input claims false and alternative claims true.<br>- `IMPOSSIBLE` - Automated Reasoning can’t make a statement about the claims. This can happen if the premises are logically incorrect, or if there is a conflict within the Automated Reasoning policy itself. |

### AutomatedReasoningPolicyGeneratedTestCases

- Kind: structure
- Contains a comprehensive test suite generated by the build workflow, providing validation capabilities for automated reasoning policies.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `generatedTestCases` | list<[AutomatedReasoningPolicyGeneratedTestCase](shapes-1.md#automatedreasoningpolicygeneratedtestcase)> | yes |  | Represents a collection of generated test cases. |

### AutomatedReasoningPolicyIngestContentAnnotation

- Kind: structure
- An annotation for processing and incorporating new content into an Automated Reasoning policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `content` | string | yes | length ..4096; pattern `^[\s\S]+$`; sensitive | The new content to be analyzed and incorporated into the policy, such as additional documents or rule descriptions. |

### AutomatedReasoningPolicyIterativeRefinementContent

- Kind: structure
- Configuration for an iterative policy refinement workflow, including source documents to process and optional feedback to guide the refinement.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `documents` | list<[AutomatedReasoningPolicyBuildWorkflowDocument](shapes-1.md#automatedreasoningpolicybuildworkflowdocument)> | yes | length 1..5 | Source documents used for iterative policy refinement. These documents provide context for refining the policy definition. |
| `feedback` | string | no | length ..4000; sensitive | Optional feedback to guide the iterative refinement workflow. Provide specific instructions or constraints for policy refinement. |

### AutomatedReasoningPolicyMutation

- Kind: union
- A container for various mutation operations that can be applied to an Automated Reasoning policy, including adding, updating, and deleting policy elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `addType` | [AutomatedReasoningPolicyAddTypeMutation](shapes-1.md#automatedreasoningpolicyaddtypemutation) | no |  | A mutation to add a new custom type to the policy. |
| `updateType` | [AutomatedReasoningPolicyUpdateTypeMutation](shapes-1.md#automatedreasoningpolicyupdatetypemutation) | no |  | A mutation to modify an existing custom type in the policy. |
| `deleteType` | [AutomatedReasoningPolicyDeleteTypeMutation](shapes-1.md#automatedreasoningpolicydeletetypemutation) | no |  | A mutation to remove a custom type from the policy. |
| `addVariable` | [AutomatedReasoningPolicyAddVariableMutation](shapes-1.md#automatedreasoningpolicyaddvariablemutation) | no |  | A mutation to add a new variable to the policy. |
| `updateVariable` | [AutomatedReasoningPolicyUpdateVariableMutation](shapes-1.md#automatedreasoningpolicyupdatevariablemutation) | no |  | A mutation to modify an existing variable in the policy. |
| `deleteVariable` | [AutomatedReasoningPolicyDeleteVariableMutation](shapes-1.md#automatedreasoningpolicydeletevariablemutation) | no |  | A mutation to remove a variable from the policy. |
| `addRule` | [AutomatedReasoningPolicyAddRuleMutation](shapes-1.md#automatedreasoningpolicyaddrulemutation) | no |  | A mutation to add a new rule to the policy. |
| `updateRule` | [AutomatedReasoningPolicyUpdateRuleMutation](shapes-1.md#automatedreasoningpolicyupdaterulemutation) | no |  | A mutation to modify an existing rule in the policy. |
| `deleteRule` | [AutomatedReasoningPolicyDeleteRuleMutation](shapes-1.md#automatedreasoningpolicydeleterulemutation) | no |  | A mutation to remove a rule from the policy. |

### AutomatedReasoningPolicyPlanning

- Kind: structure
- Represents the planning phase of policy build workflow, where the system analyzes source content and determines what operations to perform.

(no members)

### AutomatedReasoningPolicyReportSourceDocument

- Kind: structure
- Represents a source document that was analyzed during fidelity report generation, including the document's metadata and its content broken down into atomic statements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `documentName` | string | yes | length ..256; sensitive | The name of the source document that was analyzed. |
| `documentHash` | string | yes | length 64..64 | A SHA-256 hash of the document content, used for verification and ensuring the document hasn't changed since analysis. |
| `documentId` | string | yes | length ..8; pattern `^[a-zA-Z0-9]*$` | A unique identifier for this document within the fidelity report. |
| `atomicStatements` | list<[AutomatedReasoningPolicyAtomicStatement](shapes-1.md#automatedreasoningpolicyatomicstatement)> | yes |  | The list of atomic statements extracted from this document, representing the fundamental units of meaning used for grounding. |
| `documentContent` | list<[AutomatedReasoningPolicyAnnotatedChunk](shapes-1.md#automatedreasoningpolicyannotatedchunk)> | yes |  | The document's content organized into annotated chunks with line number information for precise referencing. |

### AutomatedReasoningPolicyRuleReport

- Kind: structure
- Provides detailed fidelity analysis for a specific policy rule, including which source document statements support it and how accurate the rule is.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rule` | string | yes | length 12..12; pattern `^[A-Z][0-9A-Z]{11}$` | The identifier of the policy rule being analyzed in this report. |
| `groundingStatements` | list<[AutomatedReasoningPolicyStatementReference](shapes-1.md#automatedreasoningpolicystatementreference)> | no |  | References to statements from the source documents that provide the basis or justification for this rule. |
| `groundingJustifications` | list<string> | no |  | Explanations describing how the source statements support and justify this specific rule. |
| `accuracyScore` | double | no | range 0.0..1.0 | A score from 0.0 to 1.0 indicating how accurately this rule represents the source material. |
| `accuracyJustification` | string | no | length ..1024; sensitive | A textual explanation of the accuracy score, describing why the rule received this particular accuracy rating. |

### AutomatedReasoningPolicyScenario

- Kind: structure
- Represents a test scenario used to validate an Automated Reasoning policy, including the test conditions and expected outcomes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `expression` | string | yes | length ..1024; sensitive | The logical expression or condition that defines this test scenario. |
| `alternateExpression` | string | yes | length ..1024; sensitive | An alternative way to express the same test scenario, used for validation and comparison purposes. |
| `expectedResult` | [AutomatedReasoningCheckResult](shapes-1.md#automatedreasoningcheckresult) | yes |  | The expected outcome when this scenario is evaluated against the policy (e.g., PASS, FAIL, VIOLATION). |
| `ruleIds` | list<string> | yes | length 0..100 | The list of rule identifiers that are expected to be triggered or evaluated by this test scenario. |

### AutomatedReasoningPolicyScenarios

- Kind: structure
- Contains a comprehensive entity encompassing all the scenarios generated by the build workflow, which can be used to validate an Automated Reasoning policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyScenarios` | list<[AutomatedReasoningPolicyScenario](shapes-1.md#automatedreasoningpolicyscenario)> | yes |  | Represents a collection of generated policy scenarios. |

### AutomatedReasoningPolicySourceDocument

- Kind: structure
- Represents a source document that was processed during a build workflow. Contains the document content, metadata, and a hash for verification.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `document` | blob | yes | length 1..5000000; sensitive | The raw content of the source document as a binary blob. |
| `documentContentType` | [AutomatedReasoningPolicyBuildDocumentContentType](shapes-1.md#automatedreasoningpolicybuilddocumentcontenttype) | yes |  | The MIME type of the document (e.g., application/pdf, text/plain). |
| `documentName` | string | yes | length ..256; sensitive | The name of the source document for identification purposes. |
| `documentDescription` | string | no | length ..4000; sensitive | An optional description providing context about the document's content and purpose. |
| `documentHash` | string | yes | length 64..64 | A SHA-256 hash of the document content, used for verification and integrity checking. |

### AutomatedReasoningPolicyStatementLocation

- Kind: structure
- Describes the location of a statement within a source document using line numbers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `lines` | list<integer> | yes |  | The line numbers in the source document where this statement appears. |

### AutomatedReasoningPolicyStatementReference

- Kind: structure
- References a specific atomic statement within a source document, used to link policy elements back to their source material.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `documentId` | string | yes | length ..8; pattern `^[a-zA-Z0-9]*$` | The unique identifier of the document containing the referenced statement. |
| `statementId` | string | yes | length ..8; pattern `^[a-zA-Z0-9]*$` | The unique identifier of the specific atomic statement being referenced. |

### AutomatedReasoningPolicySummary

- Kind: structure
- Contains summary information about an Automated Reasoning policy, including metadata and timestamps.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the policy. |
| `name` | string | yes | length 1..256; pattern `^[0-9a-zA-Z-_ ]+$`; sensitive | The name of the policy. |
| `description` | string | no | length ..1024; pattern `^[\s\S]+$`; sensitive | The description of the policy. |
| `version` | string | yes | length ..12; pattern `^([1-9][0-9]{0,11})$` | The version of the policy. |
| `policyId` | string | yes | length 1..2048; pattern `^[a-z0-9]{12}$` | The unique identifier of the policy. |
| `createdAt` | timestamp | yes |  | The timestamp when the policy was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the policy was last updated. |

### AutomatedReasoningPolicyTestCase

- Kind: structure
- Represents a test for validating an Automated Reasoning policy. tests contain sample inputs and expected outcomes to verify policy behavior.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `testCaseId` | string | yes | length ..12; pattern `^[0-9A-Z]{12}$` | The unique identifier of the test. |
| `guardContent` | string | yes | length ..2048; sensitive | The output content to be validated by the policy, typically representing a foundation model response. |
| `queryContent` | string | no | length ..1024; sensitive | The input query or prompt that generated the content. This provides context for the validation. |
| `expectedAggregatedFindingsResult` | [AutomatedReasoningCheckResult](shapes-1.md#automatedreasoningcheckresult) | no |  | The expected result of the Automated Reasoning check for this test. |
| `createdAt` | timestamp | yes |  | The timestamp when the test was created. |
| `updatedAt` | timestamp | yes |  | The timestamp when the test was last updated. |
| `confidenceThreshold` | double | no | range 0..1 | The minimum confidence level for logic validation. Content meeting this threshold is considered high-confidence and can be validated. |

### AutomatedReasoningPolicyTestResult

- Kind: structure
- Contains the results of testing an Automated Reasoning policy against various scenarios and validation checks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `testCase` | [AutomatedReasoningPolicyTestCase](shapes-1.md#automatedreasoningpolicytestcase) | yes |  | The test case that was executed, including the input content, expected results, and configuration parameters used during validation. |
| `policyArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:automated-reasoning-policy/[a-z0-9]{12}(:([1-9][0-9]{0,11}))?$` | The Amazon Resource Name (ARN) of the Automated Reasoning policy that was tested. |
| `testRunStatus` | [AutomatedReasoningPolicyTestRunStatus](shapes-1.md#automatedreasoningpolicytestrunstatus) | yes |  | The overall status of the test run (e.g., COMPLETED, FAILED, IN_PROGRESS). |
| `testFindings` | list<[AutomatedReasoningCheckFinding](shapes-1.md#automatedreasoningcheckfinding)> | no | length 0..20 | Detailed findings from the test run, including any issues, violations, or unexpected behaviors discovered. |
| `testRunResult` | [AutomatedReasoningPolicyTestRunResult](shapes-1.md#automatedreasoningpolicytestrunresult) | no |  | The overall result of the test run, indicating whether the policy passed or failed validation. |
| `aggregatedTestFindingsResult` | [AutomatedReasoningCheckResult](shapes-1.md#automatedreasoningcheckresult) | no |  | A summary of all test findings, aggregated to provide an overall assessment of policy quality and correctness. |
| `updatedAt` | timestamp | yes |  | The timestamp when the test results were last updated. |

### AutomatedReasoningPolicyTestRunResult

- Kind: enum

| Value | Description |
|---|---|
| `PASSED` |  |
| `FAILED` |  |

### AutomatedReasoningPolicyTestRunStatus

- Kind: enum

| Value | Description |
|---|---|
| `NOT_STARTED` |  |
| `SCHEDULED` |  |
| `IN_PROGRESS` |  |
| `COMPLETED` |  |
| `FAILED` |  |

### AutomatedReasoningPolicyTypeValueAnnotation

- Kind: union
- An annotation for managing values within custom types, including adding, updating, or removing specific type values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `addTypeValue` | [AutomatedReasoningPolicyAddTypeValue](shapes-1.md#automatedreasoningpolicyaddtypevalue) | no |  | An operation to add a new value to an existing custom type. |
| `updateTypeValue` | [AutomatedReasoningPolicyUpdateTypeValue](shapes-1.md#automatedreasoningpolicyupdatetypevalue) | no |  | An operation to modify an existing value within a custom type. |
| `deleteTypeValue` | [AutomatedReasoningPolicyDeleteTypeValue](shapes-1.md#automatedreasoningpolicydeletetypevalue) | no |  | An operation to remove a value from an existing custom type. |

### AutomatedReasoningPolicyUpdateFromRuleFeedbackAnnotation

- Kind: structure
- An annotation for updating the policy based on feedback about how specific rules performed during testing or real-world usage.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleIds` | list<string> | no | length 0..100 | The list of rule identifiers that the feedback applies to. |
| `feedback` | string | yes | length ..1024; pattern `^[\s\S]+$`; sensitive | The feedback information about rule performance, including suggestions for improvements or corrections. |

### AutomatedReasoningPolicyUpdateFromScenarioFeedbackAnnotation

- Kind: structure
- An annotation for updating the policy based on feedback about how it performed on specific test scenarios.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleIds` | list<string> | no | length 0..100 | The list of rule identifiers that were involved in the scenario being evaluated. |
| `scenarioExpression` | string | yes | length ..1024; sensitive | The logical expression that defines the test scenario that generated this feedback. |
| `feedback` | string | no | length ..1024; pattern `^[\s\S]+$`; sensitive | The feedback information about scenario performance, including any issues or improvements identified. |

### AutomatedReasoningPolicyUpdateRuleAnnotation

- Kind: structure
- An annotation for modifying an existing rule in an Automated Reasoning policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ruleId` | string | yes | length 12..12; pattern `^[A-Z][0-9A-Z]{11}$` | The unique identifier of the rule to update. |
| `expression` | string | yes | length ..2048; pattern `^[\s\S]+$`; sensitive | The new formal logical expression for the rule, replacing the previous expression. |

### AutomatedReasoningPolicyUpdateRuleMutation

- Kind: structure
- A mutation operation that modifies an existing rule in the policy definition during the build process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `rule` | [AutomatedReasoningPolicyDefinitionRule](shapes-1.md#automatedreasoningpolicydefinitionrule) | yes |  | The updated rule definition containing the modified formal logical expression and any changed metadata for the existing rule. |

### AutomatedReasoningPolicyUpdateTypeAnnotation

- Kind: structure
- An annotation for modifying an existing custom type in an Automated Reasoning policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$`; sensitive | The current name of the custom type to update. |
| `newName` | string | no | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$`; sensitive | The new name for the custom type, if you want to rename it. If not provided, the name remains unchanged. |
| `description` | string | no | length ..1024; pattern `^[\s\S]+$`; sensitive | The new description for the custom type, replacing the previous description. |
| `values` | list<[AutomatedReasoningPolicyTypeValueAnnotation](shapes-1.md#automatedreasoningpolicytypevalueannotation)> | yes | length 0..50 | The updated list of values for the custom type, which can include additions, modifications, or removals. |

### AutomatedReasoningPolicyUpdateTypeMutation

- Kind: structure
- A mutation operation that modifies an existing custom type in the policy definition during the build process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [AutomatedReasoningPolicyDefinitionType](shapes-1.md#automatedreasoningpolicydefinitiontype) | yes |  | The updated type definition containing the modified name, description, or values for the existing custom type. |

### AutomatedReasoningPolicyUpdateTypeValue

- Kind: structure
- Represents a modification to a value within an existing custom type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | yes | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$` | The current identifier or name of the type value to update. |
| `newValue` | string | no | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$` | The new identifier or name for the type value, if you want to rename it. |
| `description` | string | no | length ..1024; pattern `^[\s\S]+$`; sensitive | The new description for the type value, replacing the previous description. |

### AutomatedReasoningPolicyUpdateVariableAnnotation

- Kind: structure
- An annotation for modifying an existing variable in an Automated Reasoning policy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$`; sensitive | The current name of the variable to update. |
| `newName` | string | no | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$`; sensitive | The new name for the variable, if you want to rename it. If not provided, the name remains unchanged. |
| `description` | string | no | length ..1024; pattern `^[\s\S]+$`; sensitive | The new description for the variable, replacing the previous description. |

### AutomatedReasoningPolicyUpdateVariableMutation

- Kind: structure
- A mutation operation that modifies an existing variable in the policy definition during the build process.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `variable` | [AutomatedReasoningPolicyDefinitionVariable](shapes-1.md#automatedreasoningpolicydefinitionvariable) | yes |  | The updated variable definition containing the modified name, type, or description for the existing variable. |

### AutomatedReasoningPolicyVariableReport

- Kind: structure
- Provides detailed fidelity analysis for a specific policy variable, including which source document statements support it and how accurate the variable definition is.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `policyVariable` | string | yes | length 1..64; pattern `^\p{L}[\p{L}\p{M}0-9_]*( [\p{L}\p{M}0-9_]+)*$`; sensitive | The name of the policy variable being analyzed in this report. |
| `groundingStatements` | list<[AutomatedReasoningPolicyStatementReference](shapes-1.md#automatedreasoningpolicystatementreference)> | no |  | References to statements from the source documents that provide the basis or justification for this variable. |
| `groundingJustifications` | list<string> | no |  | Explanations describing how the source statements support and justify this specific variable definition. |
| `accuracyScore` | double | no | range 0.0..1.0 | A score from 0.0 to 1.0 indicating how accurately this variable represents concepts from the source material. |
| `accuracyJustification` | string | no | length ..1024; sensitive | A textual explanation of the accuracy score, describing why the variable received this particular accuracy rating. |

### AutomatedReasoningPolicyWorkflowTypeContent

- Kind: union
- Defines the content and configuration for different types of policy build workflows.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `documents` | list<[AutomatedReasoningPolicyBuildWorkflowDocument](shapes-1.md#automatedreasoningpolicybuildworkflowdocument)> | no | length 1..1 | The list of documents to be processed in a document ingestion workflow. |
| `policyRepairAssets` | [AutomatedReasoningPolicyBuildWorkflowRepairContent](shapes-1.md#automatedreasoningpolicybuildworkflowrepaircontent) | no |  | The assets and instructions needed for a policy repair workflow, including repair annotations and guidance. |
| `generateFidelityReportContent` | [AutomatedReasoningPolicyGenerateFidelityReportContent](shapes-1.md#automatedreasoningpolicygeneratefidelityreportcontent) | no |  | The content configuration for generating a fidelity report workflow. This can include source documents to analyze or an existing fidelity report to update with a new policy definition. |
| `iterativeRefinementContent` | [AutomatedReasoningPolicyIterativeRefinementContent](shapes-1.md#automatedreasoningpolicyiterativerefinementcontent) | no |  | Content configuration to start an iterative policy refinement workflow that uses generative AI to automatically make changes to the policy based on test results and the optional feedback provided. |

### BatchDeleteAdvancedPromptOptimizationJobError

- Kind: structure
- Contains information about an error that occurred when deleting an advanced prompt optimization job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobIdentifier` | string | yes | length ..1011; pattern `^((arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:advanced-prompt-optimization-job/)?[a-z0-9]{12})$` | The identifier of the job that could not be deleted. |
| `code` | string | yes |  | The error code for the deletion failure. |
| `message` | string | no |  | A message describing the error. |

### BatchDeleteAdvancedPromptOptimizationJobItem

- Kind: structure
- Contains information about a successfully deleted advanced prompt optimization job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobIdentifier` | string | yes | length ..1011; pattern `^((arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:advanced-prompt-optimization-job/)?[a-z0-9]{12})$` | The identifier of the deleted job. |
| `jobStatus` | [AdvancedPromptOptimizationJobStatus](shapes-1.md#advancedpromptoptimizationjobstatus) | yes |  | The status of the deleted job. |

### BatchDeleteEvaluationJobError

- Kind: structure
- A JSON array that provides the status of the evaluation jobs being deleted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobIdentifier` | string | yes | length ..1011; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:evaluation-job/[a-z0-9]{12})$`; sensitive | The ARN of the evaluation job being deleted. |
| `code` | string | yes |  | A HTTP status code of the evaluation job being deleted. |
| `message` | string | no |  | A status message about the evaluation job deletion. |

### BatchDeleteEvaluationJobItem

- Kind: structure
- An evaluation job for deletion, and it’s current status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `jobIdentifier` | string | yes | length ..1011; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:evaluation-job/[a-z0-9]{12})$`; sensitive | The Amazon Resource Name (ARN) of the evaluation job for deletion. |
| `jobStatus` | [EvaluationJobStatus](shapes-1.md#evaluationjobstatus) | yes |  | The status of the evaluation job for deletion. |

### BedrockEvaluatorModel

- Kind: structure
- The evaluator model used in knowledge base evaluation job or in model evaluation job that use a model as judge. This model computes all evaluation related metrics.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelIdentifier` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:((:foundation-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63}))\|([0-9]{12}:inference-profile/(([a-z-]{2,8}.)[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63})))))$\|(^[a-z0-9-]+[.][a-z0-9-]+([.][a-z0-9-]+)*(:[a-z0-9-]+)?$)\|^[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}(/[a-z0-9]{12}\|)$` | The Amazon Resource Name (ARN) of the evaluator model used used in knowledge base evaluation job or in model evaluation job that use a model as judge. |

### ByteContentDoc

- Kind: structure
- Contains the document contained in the wrapper object, along with its attributes/fields.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `identifier` | string | yes | length 1..1024; sensitive | The file name of the document contained in the wrapper object. |
| `contentType` | string | yes | pattern `[a-z]{1,20}/.{1,20}` | The MIME type of the document contained in the wrapper object. |
| `data` | blob | yes | length 1..10485760; sensitive | The byte value of the file to upload, encoded as a Base-64 string. |

### CommitmentDuration

- Kind: enum

| Value | Description |
|---|---|
| `OneMonth` |  |
| `SixMonths` |  |

### ConflictException

- Kind: structure (error, client, HTTP 400)
- Error occurred because of a conflict while performing an operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no | pattern `^[\s\S]*$` |  |

### CustomMetricBedrockEvaluatorModel

- Kind: structure
- Defines the model you want to evaluate custom metrics in an Amazon Bedrock evaluation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelIdentifier` | string | yes | length 1..2048; pattern `^(arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:((:foundation-model/[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63}))\|([0-9]{12}:inference-profile/(([a-z-]{2,8}.)[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([.:]?[a-z0-9-]{1,63})))))$\|(^[a-z0-9-]+[.][a-z0-9-]+([.][a-z0-9-]+)*(:[a-z0-9-]+)?$)\|^[a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}(/[a-z0-9]{12}\|)$` | The Amazon Resource Name (ARN) of the evaluator model for custom metrics. For a list of supported evaluator models, see [Evaluate model performance using another LLM as a judge](https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation-judge.html) and [Evaluate the performance of RAG sources using Amazon Bedrock evaluations](https://docs.aws.amazon.com/bedrock/latest/userguide/evaluation-kb.html). |

### CustomMetricEvaluatorModelConfig

- Kind: structure
- Configuration of the evaluator model you want to use to evaluate custom metrics in an Amazon Bedrock evaluation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `bedrockEvaluatorModels` | list<[CustomMetricBedrockEvaluatorModel](shapes-1.md#custommetricbedrockevaluatormodel)> | yes | length 1..1 | Defines the model you want to evaluate custom metrics in an Amazon Bedrock evaluation job. |

### CustomModelDeploymentStatus

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Active` |  |
| `Failed` |  |

### CustomModelDeploymentSummary

- Kind: structure
- Contains summary information about a custom model deployment, including its ARN, name, status, and associated custom model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customModelDeploymentArn` | string | yes | length ..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:[0-9]{12}:custom-model-deployment/[a-z0-9]{12}$` | The Amazon Resource Name (ARN) of the custom model deployment. |
| `customModelDeploymentName` | string | yes | length 1..63; pattern `^([0-9a-zA-Z][_-]?){1,63}$` | The name of the custom model deployment. |
| `modelArn` | string | yes | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}))$` | The Amazon Resource Name (ARN) of the custom model associated with this deployment. |
| `createdAt` | timestamp | yes |  | The date and time when the custom model deployment was created. |
| `status` | [CustomModelDeploymentStatus](shapes-1.md#custommodeldeploymentstatus) | yes |  | The status of the custom model deployment. Possible values are `CREATING`, `ACTIVE`, and `FAILED`. |
| `lastUpdatedAt` | timestamp | no |  | The date and time when the custom model deployment was last modified. |
| `failureMessage` | string | no | length ..2048 | If the deployment status is `FAILED`, this field contains a message describing the failure reason. |

### CustomModelDeploymentUpdateDetails

- Kind: structure
- Details about an update to a custom model deployment, including the new custom model resource ARN and current update status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `modelArn` | string | yes | length 20..1011; pattern `^arn:aws(-[^:]+)?:bedrock:[a-z0-9-]{1,20}:(([0-9]{12}:custom-model/((imported)\|([a-z0-9-]{1,63}[.]{1}[a-z0-9-]{1,63}))(([:][a-z0-9-]{1,63}){0,2})?/[a-z0-9]{12})\|(:foundation-model/[a-z0-9-]{1,63}[.]{1}([a-z0-9-]{1,63}[.]){0,2}[a-z0-9-]{1,63}([:][a-z0-9-]{1,63}){0,2}))$` | ARN of the new custom model being deployed as part of the update. |
| `updateStatus` | [CustomModelDeploymentUpdateStatus](shapes-1.md#custommodeldeploymentupdatestatus) | yes |  | Current status of the deployment update. |

### CustomModelDeploymentUpdateStatus

- Kind: enum

| Value | Description |
|---|---|
| `Updating` |  |
| `UpdateCompleted` |  |
| `UpdateFailed` |  |

### CustomModelUnits

- Kind: structure
- A `CustomModelUnit` (CMU) is an abstract view of the hardware utilization that Amazon Bedrock needs to host a single copy of your custom model. A model copy represents a single instance of your imported model that is ready to serve inference requests. Amazon Bedrock determines the number of custom model units that a model copy needs when you import the custom model.<br>You can use `CustomModelUnits` to estimate the cost of running your custom model. For more information, see Calculate the cost of running a custom model in the Amazon Bedrock user guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `customModelUnitsPerModelCopy` | integer | no |  | The number of custom model units used to host a model copy. |
| `customModelUnitsVersion` | string | no | pattern `^v\d+.\d+$` | The version of the custom model unit. Use to determine the billing rate for the custom model unit. |

### CustomizationType

- Kind: enum

| Value | Description |
|---|---|
| `FINE_TUNING` |  |
| `CONTINUED_PRE_TRAINING` |  |
| `DISTILLATION` |  |
| `REINFORCEMENT_FINE_TUNING` |  |
| `IMPORTED` |  |

### DataRetentionMode

- Kind: enum
- The data retention mode for the account. Valid values are:<br>- `default` – The standard data handling for the model applies.<br>- `none` – Zero data retention.<br>- `aws_review` – Amazon Web Services may review the request data. The data is not shared with the model provider. A model must support this mode to be invoked under it.<br>- `provider_data_share` – Data may be shared with the model provider.<br>- `inherit` – No data retention mode is set at this scope.

| Value | Description |
|---|---|
| `default` |  |
| `none` |  |
| `aws_review` |  |
| `provider_data_share` |  |
| `inherit` |  |

### DataRetentionStorageConfiguration

- Kind: structure
- You provide the Amazon S3 destination and AWS Key Management Service (AWS KMS) key for retained data.<br>Before saving a customer-managed destination, Amazon Bedrock validates that you can use the bucket and key and that their resource policies permit the required Amazon Bedrock access. If validation fails, Amazon Bedrock rejects the configuration without saving it.<br>You need `s3:PutObject`, `s3:GetObject`, `kms:GenerateDataKey`, and `kms:Decrypt` permissions. The Amazon S3 bucket policy must allow the Amazon Bedrock service principal, `bedrock.amazonaws.com`, to put, get, and delete objects with conditions appropriate to the configuration scope.<br>Use `aws:SourceAccount` for account scope, `aws:SourceOrgID` for organization scope, and both `aws:SourceAccount` and the project's `aws:SourceArn` for project scope. Validation rejects resource policies that allow the service principal to access the destination without the required scope conditions.<br>The key policy must permit `kms:GenerateDataKey` and `kms:Decrypt` for both uses of the key: direct use by Amazon Bedrock with the scope conditions, and use through Amazon S3 with a `kms:ViaService` condition for the bucket's Region and `kms:EncryptionContext:aws:s3:arn` scoped to the bucket.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `kmsKeyArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:kms:[a-zA-Z0-9-]*:[0-9]{12}:key/[a-zA-Z0-9-]{36}$` | The Amazon Resource Name (ARN) of the customer managed AWS Key Management Service (AWS KMS) key you use to encrypt retained data. Specify an enabled symmetric encryption key in the AWS Region where you register the configuration. You cannot specify a key alias. |
| `s3BucketArn` | string | yes | length 1..2048; pattern `^arn:aws(-[^:]+)?:s3:::[a-z0-9][a-z0-9.-]{1,61}[a-z0-9]$` | The Amazon Resource Name (ARN) of the Amazon S3 bucket that receives retained data. The bucket must be in the AWS Region where you register the configuration. |
| `s3BucketOwner` | string | yes | pattern `^[0-9]{12}$` | The AWS account ID of the destination bucket's owner. You must specify the owner, even when the bucket belongs to another account. Amazon Bedrock uses this ID to verify bucket ownership for each delivery request. |

### DataRetentionStorageDestination

- Kind: enum
- Where a scope's retained data is delivered. Clients must tolerate unknown values.

| Value | Description |
|---|---|
| `customer_managed` | Stores retained data in the Amazon S3 bucket you specify and encrypts it with the AWS KMS key you specify. You must provide `storageConfiguration`. |
| `amazon_managed` | Retained data uses Amazon-managed storage. Do not provide `storageConfiguration`. |

### DataRetentionStorageModelProvider

- Kind: enum
- Model provider owning a retention storage configuration. Clients must tolerate unknown values.

| Value | Description |
|---|---|
| `anthropic` | The Anthropic model provider. |
| `openai` | The OpenAI model provider. |

### DataRetentionStorageResourceStatus

- Kind: enum
- Validation state of a configured destination resource. Clients must tolerate unknown values.

| Value | Description |
|---|---|
| `pending` | Validation of the destination resource is pending. |
| `active` | The destination resource has passed validation. |
| `access_denied` | Access to the destination resource was denied. |

### DataRetentionStorageScope

- Kind: enum
- Scope addressed by a retention storage operation. Clients must tolerate unknown values.

| Value | Description |
|---|---|
| `account` | The calling AWS account. |
| `organization` | The calling account's organization. |
| `project` | The named project addressed by the request. |

### DimensionalPriceRate

- Kind: structure
- Dimensional price rate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dimension` | string | no |  | Dimension for the price rate. |
| `price` | string | no |  | Single-dimensional rate information. |
| `description` | string | no |  | Description of the price rate. |
| `unit` | string | no |  | Unit associated with the price. |

### EntitlementAvailability

- Kind: enum

| Value | Description |
|---|---|
| `AVAILABLE` |  |
| `NOT_AVAILABLE` |  |

### EvaluationDataset

- Kind: structure
- Used to specify the name of a built-in prompt dataset and optionally, the Amazon S3 bucket where a custom prompt dataset is saved.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..63; pattern `^[0-9a-zA-Z-_.]+$`; sensitive | Used to specify supported built-in prompt datasets. Valid values are `Builtin.Bold`, `Builtin.BoolQ`, `Builtin.NaturalQuestions`, `Builtin.Gigaword`, `Builtin.RealToxicityPrompts`, `Builtin.TriviaQA`, `Builtin.T-Rex`, `Builtin.WomensEcommerceClothingReviews` and `Builtin.Wikitext2`. |
| `datasetLocation` | [EvaluationDatasetLocation](shapes-1.md#evaluationdatasetlocation) | no |  | For custom prompt datasets, you must specify the location in Amazon S3 where the prompt dataset is saved. |

### EvaluationDatasetLocation

- Kind: union
- The location in Amazon S3 where your prompt dataset is stored.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `s3Uri` | string | no | length 1..1024; pattern `^s3://[a-z0-9][-.a-z0-9]{1,61}[a-z0-9](?:/[-!_*'().a-z0-9A-Z]+(?:/[-!_*'().a-z0-9A-Z]+)*)?/?$` | The S3 URI of the S3 bucket specified in the job. |

### EvaluationJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Completed` |  |
| `Failed` |  |
| `Stopping` |  |
| `Stopped` |  |
| `Deleting` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/bedrock/service/2023-04-20/bedrock-2023-04-20.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).

## Related

- [README](README.md)
