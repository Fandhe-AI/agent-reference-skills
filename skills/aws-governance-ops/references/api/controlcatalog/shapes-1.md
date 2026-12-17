---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/controlcatalog/service/2018-05-10/controlcatalog-2018-05-10.json
---

# AWS Control Catalog data types (controlcatalog)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `controlcatalog`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/controlcatalog/service/2018-05-10/controlcatalog-2018-05-10.json#L4-L16 (shape `AccessDeniedException`, lines 4-16 of the model file, verbatim):

```json
    "com.amazonaws.controlcatalog#AccessDeniedException": {
      "type": "structure",
      "members": {
        "Message": {
          "target": "smithy.api#String"
        }
      },
      "traits": {
        "smithy.api#documentation": "<p>You do not have sufficient access to perform this action.</p>",
        "smithy.api#error": "client",
        "smithy.api#httpError": 403
      }
    },
```

## Options / Props

### AccessDeniedException

- Kind: structure (error, client, HTTP 403)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### AssociatedDomainSummary

- Kind: structure
- A summary of the domain that a common control or an objective belongs to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 33..2048; pattern `^arn:(aws(?:[-a-z]*)?):controlcatalog:::domain/[0-9a-z]+$` | The Amazon Resource Name (ARN) of the related domain. |
| `Name` | string | no |  | The name of the related domain. |

### AssociatedObjectiveSummary

- Kind: structure
- A summary of the objective that a common control supports.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 36..2048; pattern `^arn:(aws(?:[-a-z]*)?):controlcatalog:::objective/[0-9a-z]+$` | The Amazon Resource Name (ARN) of the related objective. |
| `Name` | string | no |  | The name of the related objective. |

### CommonControlFilter

- Kind: structure
- An optional filter that narrows the results to a specific objective.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Objectives` | list<[ObjectiveResourceFilter](shapes-1.md#objectiveresourcefilter)> | no |  | The objective that's used as filter criteria.<br>You can use this parameter to specify one objective ARN at a time. Passing multiple ARNs in the `CommonControlFilter` isn’t supported. |

### CommonControlMappingDetails

- Kind: structure
- A structure that contains details about a common control mapping. In particular, it returns the Amazon Resource Name (ARN) of the common control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CommonControlArn` | string | yes | length 41..2048; pattern `^arn:(aws(?:[-a-z]*)?):controlcatalog:::common-control/[0-9a-z]+$` | The Amazon Resource Name (ARN) that identifies the common control in the mapping. |

### CommonControlSummary

- Kind: structure
- A summary of metadata for a common control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 41..2048; pattern `^arn:(aws(?:[-a-z]*)?):controlcatalog:::common-control/[0-9a-z]+$` | The Amazon Resource Name (ARN) that identifies the common control. |
| `Name` | string | yes |  | The name of the common control. |
| `Description` | string | yes |  | The description of the common control. |
| `Domain` | [AssociatedDomainSummary](shapes-1.md#associateddomainsummary) | yes |  | The domain that the common control belongs to. |
| `Objective` | [AssociatedObjectiveSummary](shapes-1.md#associatedobjectivesummary) | yes |  | The objective that the common control belongs to. |
| `CreateTime` | timestamp | yes |  | The time when the common control was created. |
| `LastUpdateTime` | timestamp | yes |  | The time when the common control was most recently updated. |

### ControlBehavior

- Kind: enum

| Value | Description |
|---|---|
| `PREVENTIVE` |  |
| `PROACTIVE` |  |
| `DETECTIVE` |  |

### ControlFilter

- Kind: structure
- A structure that defines filtering criteria for the ListControls operation. You can use this filter to narrow down the list of controls based on their implementation details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Implementations` | [ImplementationFilter](shapes-1.md#implementationfilter) | no |  | A filter that narrows the results to controls with specific implementation types or identifiers. This field allows you to find controls that are implemented by specific Amazon Web Services services or with specific service identifiers. |
| `GovernedProviders` | list<string> | no | length 1..1 | A filter that narrows the results to controls that govern a specific provider's resources. |

### ControlMapping

- Kind: structure
- A structure that contains information about a control mapping, including the control ARN, mapping type, and mapping details.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ControlArn` | string | yes | length 34..2048; pattern `^arn:(aws(?:[-a-z]*)?):(controlcatalog\|controltower):[a-zA-Z0-9-]*::control/[0-9a-zA-Z_\-]+$` | The Amazon Resource Name (ARN) that identifies the control in the mapping. |
| `MappingType` | [MappingType](shapes-1.md#mappingtype) | yes |  | The type of mapping relationship between the control and other entities. |
| `Mapping` | [Mapping](shapes-1.md#mapping) | yes |  | The details of the mapping relationship, for example, containing framework, common control, or related control information. |

### ControlMappingFilter

- Kind: structure
- A structure that defines filtering criteria for the ListControlMappings operation. You can use this filter to narrow down the list of control mappings based on control ARNs, common control ARNs, or mapping types.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ControlArns` | list<string> | no | length 1..1 | A list of control ARNs to filter the mappings. When specified, only mappings associated with these controls are returned. |
| `CommonControlArns` | list<string> | no | length 1..1 | A list of common control ARNs to filter the mappings. When specified, only mappings associated with these common controls are returned. |
| `MappingTypes` | list<[MappingType](shapes-1.md#mappingtype)> | no | length 1..1 | A list of mapping types to filter the mappings. When specified, only mappings of these types are returned. |

### ControlParameter

- Kind: structure
- Five types of control parameters are supported.<br>- AllowedRegions: List of Amazon Web Services Regions exempted from the control. Each string is expected to be an Amazon Web Services Region code. This parameter is mandatory for the OU Region deny control, CT.MULTISERVICE.PV.1.<br>Example: `["us-east-1","us-west-2"]`<br>- ExemptedActions: List of Amazon Web Services IAM actions exempted from the control. Each string is expected to be an IAM action.<br>Example: `["logs:DescribeLogGroups","logs:StartQuery","logs:GetQueryResults"]`<br>- ExemptedPrincipalArns: List of Amazon Web Services IAM principal ARNs exempted from the control. Each string is expected to be an IAM principal that follows the format `arn:partition:service::account:resource`<br>Example: `["arn:aws:iam::*:role/ReadOnly","arn:aws:sts::*:assumed-role/ReadOnly/*"]`<br>- ExemptedResourceArns: List of resource ARNs exempted from the control. Each string is expected to be a resource ARN.<br>Example: `["arn:aws:s3:::my-bucket-name"]`<br>- ExemptAssumeRoot: A parameter that lets you choose whether to exempt requests made with `AssumeRoot` from this control, for this OU. For member accounts, the `AssumeRoot` property is included in requests initiated by IAM centralized root access. This parameter applies only to the `AWS-GR_RESTRICT_ROOT_USER` control. If you add the parameter when enabling the control, the `AssumeRoot` exemption is allowed. If you omit the parameter, the `AssumeRoot` exception is not permitted. The parameter does not accept `False` as a value.<br>Example: Enabling the control and allowing `AssumeRoot`<br>`{ "controlIdentifier": "arn:aws:controlcatalog:::control/5kvme4m5d2b4d7if2fs5yg2ui", "parameters": [ { "key": "ExemptAssumeRoot", "value": true } ], "targetIdentifier": "arn:aws:organizations::8633900XXXXX:ou/o-6jmn81636m/ou-qsah-jtiihcla" }`

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes |  | The parameter name. This name is the parameter `key` when you call [`EnableControl`](https://docs.aws.amazon.com/controltower/latest/APIReference/API_EnableControl.html) or [`UpdateEnabledControl`](https://docs.aws.amazon.com/controltower/latest/APIReference/API_UpdateEnabledControl.html). |
| `Requirement` | [ControlParameterRequirement](shapes-1.md#controlparameterrequirement) | no |  | Indicates whether the parameter is required or optional when you enable the control. |

### ControlParameterRequirement

- Kind: enum

| Value | Description |
|---|---|
| `REQUIRED` |  |
| `OPTIONAL` |  |

### ControlRelationType

- Kind: enum

| Value | Description |
|---|---|
| `COMPLEMENTARY` |  |
| `ALTERNATIVE` |  |
| `MUTUALLY_EXCLUSIVE` |  |

### ControlScope

- Kind: enum

| Value | Description |
|---|---|
| `GLOBAL` |  |
| `REGIONAL` |  |

### ControlSeverity

- Kind: enum

| Value | Description |
|---|---|
| `LOW` |  |
| `MEDIUM` |  |
| `HIGH` |  |
| `CRITICAL` |  |

### ControlSummary

- Kind: structure
- Overview of information about a control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 34..2048; pattern `^arn:(aws(?:[-a-z]*)?):(controlcatalog\|controltower):[a-zA-Z0-9-]*::control/[0-9a-zA-Z_\-]+$` | The Amazon Resource Name (ARN) of the control. |
| `Aliases` | list<string> | no |  | A list of alternative identifiers for the control. These are human-readable designators, such as `SH.S3.1`. Several aliases can refer to the same control across different Amazon Web Services services or compliance frameworks. |
| `Name` | string | yes |  | The display name of the control. |
| `Description` | string | yes |  | A description of the control, as it may appear in the console. Describes the functionality of the control. |
| `Behavior` | [ControlBehavior](shapes-1.md#controlbehavior) | no |  | An enumerated type, with the following possible values: |
| `Severity` | [ControlSeverity](shapes-1.md#controlseverity) | no |  | An enumerated type, with the following possible values: |
| `ParameterRequirementSummary` | [ParameterRequirementSummary](shapes-1.md#parameterrequirementsummary) | no |  | A summary that indicates whether the control requires parameters, accepts optional parameters, or does not support parameters. Use this field to determine whether you need to supply parameter values when you enable the control. |
| `Implementation` | [ImplementationSummary](shapes-1.md#implementationsummary) | no |  | An object of type `ImplementationSummary` that describes how the control is implemented. |
| `CreateTime` | timestamp | no |  | A timestamp that notes the time when the control was released (start of its life) as a governance capability in Amazon Web Services. |
| `GovernedResources` | list<string> | no |  | A list of resource types that are governed by this control. This information helps you understand which controls can govern certain types of resources, and conversely, which resources are affected when the control is implemented. For Amazon Web Services controls, the resources are represented as CloudFormation resource types. For non-Amazon Web Services controls, the resources are represented in a provider-specific format. If `GovernedResources` cannot be represented by available resource types, it’s returned as an empty list. |
| `GovernedProviders` | list<string> | no |  | A list of providers whose resources are governed by this control. For example, a value of `AWS` indicates that the control governs Amazon Web Services resources. |

### DomainResourceFilter

- Kind: structure
- The domain resource that's being used as a filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 33..2048; pattern `^arn:(aws(?:[-a-z]*)?):controlcatalog:::domain/[0-9a-z]+$` | The Amazon Resource Name (ARN) of the domain. |

### DomainSummary

- Kind: structure
- A summary of metadata for a domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 33..2048; pattern `^arn:(aws(?:[-a-z]*)?):controlcatalog:::domain/[0-9a-z]+$` | The Amazon Resource Name (ARN) that identifies the domain. |
| `Name` | string | yes |  | The name of the domain. |
| `Description` | string | yes |  | The description of the domain. |
| `CreateTime` | timestamp | yes |  | The time when the domain was created. |
| `LastUpdateTime` | timestamp | yes |  | The time when the domain was most recently updated. |

### FrameworkMappingDetails

- Kind: structure
- A structure that contains details about a framework mapping, including the framework name and specific item within the framework that the control maps to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 3..250 | The name of the compliance framework that the control maps to. |
| `Item` | string | yes | length 3..250 | The specific item or requirement within the framework that the control maps to. |

### ImplementationDetails

- Kind: structure
- An object that describes the implementation type for a control.<br>Our `ImplementationDetails` `Type` format has three required segments:<br>- `SERVICE-PROVIDER::SERVICE-NAME::RESOURCE-NAME`<br>For example, `AWS::Config::ConfigRule` or `AWS::SecurityHub::SecurityControl` resources have the format with three required segments.<br>Our `ImplementationDetails` `Type` format has an optional fourth segment, which is present for applicable implementation types. The format is as follows:<br>- `SERVICE-PROVIDER::SERVICE-NAME::RESOURCE-NAME::RESOURCE-TYPE-DESCRIPTION`<br>For example, `AWS::Organizations::Policy::SERVICE_CONTROL_POLICY` or `AWS::CloudFormation::Type::HOOK` have the format with four segments.<br>Although the format is similar, the values for the `Type` field do not match any Amazon Web Services CloudFormation values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | yes | length 7..2048; pattern `^[A-Za-z0-9]+(::[A-Za-z0-9_]+){2,3}$` | A string that describes a control's implementation type. |
| `Identifier` | string | no | length 1..256; pattern `^[a-zA-Z0-9_\.-]+$` | A service-specific identifier for the control, assigned by the service that implemented the control. For example, this identifier could be an Amazon Web Services Config Rule ID or a Security Hub Control ID. |

### ImplementationFilter

- Kind: structure
- A structure that defines filtering criteria for control implementations. You can use this filter to find controls that are implemented by specific Amazon Web Services services or with specific service identifiers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Types` | list<string> | no | length 1..1 | A list of implementation types that can serve as filters. For example, you can filter for controls implemented as Amazon Web Services Config Rules by specifying AWS::Config::ConfigRule as a type. |
| `Identifiers` | list<string> | no | length 1..1 | A list of service-specific identifiers that can serve as filters. For example, you can filter for controls with specific Amazon Web Services Config Rule IDs or Security Hub Control IDs. |

### ImplementationSummary

- Kind: structure
- A summary of how the control is implemented, including the Amazon Web Services service that enforces the control and its service-specific identifier. For example, the value of this field could indicate that the control is implemented as an Amazon Web Services Config Rule or an Amazon Web Services Security Hub control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | yes | length 7..2048; pattern `^[A-Za-z0-9]+(::[A-Za-z0-9_]+){2,3}$` | A string that represents the Amazon Web Services service that implements this control. For example, a value of `AWS::Config::ConfigRule` indicates that the control is implemented by Amazon Web Services Config, and `AWS::SecurityHub::SecurityControl` indicates implementation by Amazon Web Services Security Hub. |
| `Identifier` | string | no | length 1..256; pattern `^[a-zA-Z0-9_\.-]+$` | The identifier originally assigned by the Amazon Web Services service that implements the control. For example, `CODEPIPELINE_DEPLOYMENT_COUNT_CHECK`. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal service error occurred during the processing of your request. Try again later.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### Mapping

- Kind: union
- A structure that contains the details of a mapping relationship, which can be either to a framework or to a common control.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Framework` | [FrameworkMappingDetails](shapes-1.md#frameworkmappingdetails) | no |  | The framework mapping details when the mapping type relates to a compliance framework. |
| `CommonControl` | [CommonControlMappingDetails](shapes-1.md#commoncontrolmappingdetails) | no |  | The common control mapping details when the mapping type relates to a common control. |
| `RelatedControl` | [RelatedControlMappingDetails](shapes-1.md#relatedcontrolmappingdetails) | no |  | Returns information about controls that are related to the specified control. |

### MappingType

- Kind: enum

| Value | Description |
|---|---|
| `FRAMEWORK` |  |
| `COMMON_CONTROL` |  |
| `RELATED_CONTROL` |  |

### ObjectiveFilter

- Kind: structure
- An optional filter that narrows the list of objectives to a specific domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Domains` | list<[DomainResourceFilter](shapes-1.md#domainresourcefilter)> | no |  | The domain that's used as filter criteria.<br>You can use this parameter to specify one domain ARN at a time. Passing multiple ARNs in the `ObjectiveFilter` isn’t supported. |

### ObjectiveResourceFilter

- Kind: structure
- The objective resource that's being used as a filter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 36..2048; pattern `^arn:(aws(?:[-a-z]*)?):controlcatalog:::objective/[0-9a-z]+$` | The Amazon Resource Name (ARN) of the objective. |

### ObjectiveSummary

- Kind: structure
- A summary of metadata for an objective.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | yes | length 36..2048; pattern `^arn:(aws(?:[-a-z]*)?):controlcatalog:::objective/[0-9a-z]+$` | The Amazon Resource Name (ARN) that identifies the objective. |
| `Name` | string | yes |  | The name of the objective. |
| `Description` | string | yes |  | The description of the objective. |
| `Domain` | [AssociatedDomainSummary](shapes-1.md#associateddomainsummary) | yes |  | The domain that the objective belongs to. |
| `CreateTime` | timestamp | yes |  | The time when the objective was created. |
| `LastUpdateTime` | timestamp | yes |  | The time when the objective was most recently updated. |

### ParameterRequirementSummary

- Kind: enum

| Value | Description |
|---|---|
| `REQUIRED` |  |
| `OPTIONAL` |  |
| `NONE` |  |

### RegionConfiguration

- Kind: structure
- Returns information about the control, including the scope of the control, if enabled, and the Regions in which the control is available for deployment. For more information about scope, see [Global services](https://docs.aws.amazon.com/whitepapers/latest/aws-fault-isolation-boundaries/global-services.html).<br>If you are applying controls through an Amazon Web Services Control Tower landing zone environment, remember that the values returned in the `RegionConfiguration` API operation are not related to the governed Regions in your landing zone. For example, if you are governing Regions `A`,`B`,and `C` while the control is available in Regions `A`, `B`, C`,` and `D`, you'd see a response with `DeployableRegions` of `A`, `B`, `C`, and `D` for a control with `REGIONAL` scope, even though you may not intend to deploy the control in Region `D`, because you do not govern it through your landing zone.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [ControlScope](shapes-1.md#controlscope) | yes |  | The coverage of the control, if deployed. Scope is an enumerated type, with value `Regional`, or `Global`. A control with Global scope is effective in all Amazon Web Services Regions, regardless of the Region from which it is enabled, or to which it is deployed. A control implemented by an SCP is usually Global in scope. A control with Regional scope has operations that are restricted specifically to the Region from which it is enabled and to which it is deployed. Controls implemented by Config rules and CloudFormation hooks usually are Regional in scope. Security Hub controls usually are Regional in scope. |
| `DeployableRegions` | list<string> | no |  | Regions in which the control is available to be deployed. |

### RelatedControlMappingDetails

- Kind: structure
- A structure that describes a control's relationship status with other controls.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ControlArn` | string | no | length 34..2048; pattern `^arn:(aws(?:[-a-z]*)?):(controlcatalog\|controltower):[a-zA-Z0-9-]*::control/[0-9a-zA-Z_\-]+$` | The unique identifier of a control. |
| `RelationType` | [ControlRelationType](shapes-1.md#controlrelationtype) | yes |  | Returns an enumerated value that represents the relationship between two or more controls. |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource does not exist.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

### ValidationException

- Kind: structure (error, client, HTTP 400)
- The request has invalid or missing parameters.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/controlcatalog/service/2018-05-10/controlcatalog-2018-05-10.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
