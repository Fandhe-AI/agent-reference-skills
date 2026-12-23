---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_controltower.html
---

# AWS Control Tower IAM actions, resources and condition keys (`controltower`)

## Signature / Usage

Use `controltower:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `controltower` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/controltower/latest/controlreference/tagging.html (lines 24-38 of its Markdown twin https://docs.aws.amazon.com/controltower/latest/controlreference/tagging.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
	"Version":"2012-10-17",
	"Statement": [
		{
			"Sid": "VisualEditor0",
			"Effect": "Allow",
			"Action": [
				"controltower:TagResource",
				"controltower:ListTagsForResource",
				"controltower:UntagResource"
			],
			"Resource": "*"
		}
	]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `controltower:CreateLandingZone` | Grants permission to create a landing zone | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `controltower:DeleteLandingZone` | Grants permission to delete AWS Control Tower landing zone | Write | LandingZone\* | `aws:ResourceTag/${TagKey}` |
| `controltower:DisableBaseline` | Grants permission to disable a Baseline on a target | Write | EnabledBaseline\* | `aws:ResourceTag/${TagKey}` |
| `controltower:DisableControl` | Grants permission to remove a control from an organizational unit | Write | EnabledControl\* | `aws:ResourceTag/${TagKey}` |
| `controltower:EnableBaseline` | Grants permission to enable a Baseline on a target | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `controltower:EnableControl` | Grants permission to activate a control for an organizational unit | Write | EnabledControl | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `controltower:GetBaseline` | Grants permission to get Baseline details | Read | Baseline\* | not listed |
| `controltower:GetBaselineOperation` | Grants permission to get the current status of a particular Baseline operation | Read | not listed | not listed |
| `controltower:GetControlOperation` | Grants permission to get the current status of a particular EnabledControl or DisableControl operation | Read | not listed | not listed |
| `controltower:GetEnabledBaseline` | Grants permission to get an enabled Baseline | Read | EnabledBaseline\* | `aws:ResourceTag/${TagKey}` |
| `controltower:GetEnabledControl` | Grants permission to get an enabled control from an organizational unit | Read | EnabledControl\* | `aws:ResourceTag/${TagKey}` |
| `controltower:GetLandingZone` | Grants permission to get the current status of the landing zone setup | Read | LandingZone\* | `aws:ResourceTag/${TagKey}` |
| `controltower:GetLandingZoneDriftStatus` | Grants permission to get the current landing zone drift status | Read | not listed | not listed |
| `controltower:GetLandingZoneOperation` | Grants permission to get the current status of a particular landing zone operation | Read | not listed | not listed |
| `controltower:ListBaselines` | Grants permission to list Baselines | List | not listed | not listed |
| `controltower:ListControlOperations` | Grants permission to list all control operations | List | not listed | not listed |
| `controltower:ListDriftDetails` | Grants permission to list occurrences of drift in AWS Control Tower | Read | not listed | not listed |
| `controltower:ListEnabledBaselines` | Grants permission to list enabled Baselines | List | not listed | not listed |
| `controltower:ListEnabledControls` | Grants permission to list all enabled controls in a specified organizational unit | List | not listed | not listed |
| `controltower:ListExternalConfigRuleCompliance` | Grants permission to list the compliance of external AWS Config rules | Read | not listed | not listed |
| `controltower:ListLandingZoneOperations` | Grants permission to list all landing zone operations | List | not listed | not listed |
| `controltower:ListLandingZones` | Grants permission to list all landing zones | List | not listed | not listed |
| `controltower:ListTagsForResource` | Grants permission to list the tags for a resource | Read | EnabledBaseline, EnabledControl, LandingZone | `aws:ResourceTag/${TagKey}` |
| `controltower:ResetEnabledBaseline` | Grants permission to reset an enabled Baseline | Write | EnabledBaseline\* | `aws:ResourceTag/${TagKey}` |
| `controltower:ResetEnabledControl` | Grants permission to reset an enabled control for an organizational unit | Write | EnabledControl\* | `aws:ResourceTag/${TagKey}` |
| `controltower:ResetLandingZone` | Grants permission to reset a landing zone | Write | LandingZone\* | `aws:ResourceTag/${TagKey}` |
| `controltower:TagResource` | Grants permission to add tags to a resource | Tagging, Write | EnabledBaseline, EnabledControl, LandingZone | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `controltower:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | EnabledBaseline, EnabledControl, LandingZone | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `controltower:UpdateEnabledBaseline` | Grants permission to update an enabled Baseline | Write | EnabledBaseline\* | `aws:ResourceTag/${TagKey}` |
| `controltower:UpdateEnabledControl` | Grants permission to update an enabled control for an organizational unit | Write | EnabledControl\* | `aws:ResourceTag/${TagKey}` |
| `controltower:UpdateLandingZone` | Grants permission to update a landing zone | Write | LandingZone\* | `aws:ResourceTag/${TagKey}` |
| `controltower:CreateManagedAccount` | Grants permission to create an account managed by AWS Control Tower | Write | not listed | not listed |
| `controltower:DeregisterManagedAccount` | Grants permission to deregister an account created through the account factory from AWS Control Tower | Write | not listed | not listed |
| `controltower:DeregisterOrganizationalUnit` | Grants permission to deregister an organizational unit from AWS Control Tower management | Write | not listed | not listed |
| `controltower:DescribeAccountFactoryConfig` | Grants permission to describe the current account factory configuration | Read | not listed | not listed |
| `controltower:DescribeCoreService` | Grants permission to describe resources managed by core accounts in AWS Control Tower | Read | not listed | not listed |
| `controltower:DescribeGuardrail` | Grants permission to describe a guardrail | Read | not listed | not listed |
| `controltower:DescribeGuardrailForTarget` | Grants permission to describe a guardrail for a organizational unit | Read | not listed | not listed |
| `controltower:DescribeLandingZoneConfiguration` | Grants permission to describe the current Landing Zone configuration | Read | not listed | not listed |
| `controltower:DescribeManagedAccount` | Grants permission to describe an account created through account factory | Read | not listed | not listed |
| `controltower:DescribeManagedOrganizationalUnit` | Grants permission to describe an AWS Organizations organizational unit managed by AWS Control Tower | Read | not listed | not listed |
| `controltower:DescribeRegisterOrganizationalUnitOperation` | Grants permission to describe a Register Organizational Unit Operation | Read | not listed | not listed |
| `controltower:DescribeSingleSignOn` | Grants permission to describe the current AWS Control Tower IAM Identity Center configuration | Read | not listed | not listed |
| `controltower:DisableGuardrail` | Grants permission to disable a guardrail from an organizational unit | Write | not listed | not listed |
| `controltower:EnableGuardrail` | Grants permission to enable a guardrail to an organizational unit | Write | not listed | not listed |
| `controltower:GetAccountInfo` | Grants permission to describe an account email and validate that it exists | Read | not listed | not listed |
| `controltower:GetAvailableUpdates` | Grants permission to list available updates for the current AWS Control Tower deployment | Read | not listed | not listed |
| `controltower:GetGuardrailComplianceStatus` | Grants permission to get the current compliance status of a guardrail | Read | not listed | not listed |
| `controltower:GetHomeRegion` | Grants permission to get the home region of the AWS Control Tower setup | Read | not listed | not listed |
| `controltower:GetLandingZoneStatus` | Grants permission to get the current status of the landing zone setup | Read | not listed | not listed |
| `controltower:ListDirectoryGroups` | Grants permission to list the current directory groups available through IAM Identity Center | List | not listed | not listed |
| `controltower:ListEnabledGuardrails` | Grants permission to list currently enabled guardrails | List | not listed | not listed |
| `controltower:ListExtendGovernancePrecheckDetails` | Grants permission to list Precheck details for an Organizational Unit | List | not listed | not listed |
| `controltower:ListGuardrailViolations` | Grants permission to list existing guardrail violations | List | not listed | not listed |
| `controltower:ListGuardrails` | Grants permission to list all available guardrails | List | not listed | not listed |
| `controltower:ListGuardrailsForTarget` | Grants permission to list guardrails and their current state for a organizational unit | List | not listed | not listed |
| `controltower:ListManagedAccounts` | Grants permission to list accounts managed through AWS Control Tower | List | not listed | not listed |
| `controltower:ListManagedAccountsForGuardrail` | Grants permission to list managed accounts with a specified guardrail applied | List | not listed | not listed |
| `controltower:ListManagedAccountsForParent` | Grants permission to list managed accounts under an organizational unit | List | not listed | not listed |
| `controltower:ListManagedOrganizationalUnits` | Grants permission to list organizational units managed by AWS Control Tower | List | not listed | not listed |
| `controltower:ListManagedOrganizationalUnitsForGuardrail` | Grants permission to list managed organizational units that have a specified guardrail applied | List | not listed | not listed |
| `controltower:ManageOrganizationalUnit` | Grants permission to set up an organizational unit to be managed by AWS Control Tower | Write | not listed | not listed |
| `controltower:PerformPreLaunchChecks` | Grants permission to perform validations in an account | Read | not listed | not listed |
| `controltower:SetupLandingZone` | Grants permission to set up or update AWS Control Tower landing zone | Write | not listed | not listed |
| `controltower:UpdateAccountFactoryConfig` | Grants permission to update the account factory configuration | Write | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Baseline` | `arn:${Partition}:controltower:${Region}::baseline/${BaselineId}` | not listed |
| `EnabledBaseline` | `arn:${Partition}:controltower:${Region}:${Account}:enabledbaseline/${EnabledBaselineId}` | `aws:ResourceTag/${TagKey}` |
| `EnabledControl` | `arn:${Partition}:controltower:${Region}:${Account}:enabledcontrol/${EnabledControlId}` | `aws:ResourceTag/${TagKey}` |
| `LandingZone` | `arn:${Partition}:controltower:${Region}:${Account}:landingzone/${LandingZoneId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateLandingZone` | not listed | `controltower:CreateLandingZone`, `controltower:PerformPreLaunchChecks`, `controltower:SetupLandingZone`, `controltower:TagResource` |
| `DeleteLandingZone` | not listed | `controltower:DeleteLandingZone` |
| `DisableBaseline` | not listed | `controltower:DeregisterOrganizationalUnit`, `controltower:DisableBaseline` |
| `DisableControl` | not listed | `controltower:DisableControl`, `controltower:DisableGuardrail` |
| `EnableBaseline` | not listed | `controltower:EnableBaseline`, `controltower:ManageOrganizationalUnit`, `controltower:TagResource` |
| `EnableControl` | not listed | `controltower:EnableControl`, `controltower:EnableGuardrail`, `controltower:TagResource` |
| `GetBaseline` | not listed | `controltower:GetBaseline` |
| `GetBaselineOperation` | not listed | `controltower:DescribeRegisterOrganizationalUnitOperation`, `controltower:GetBaselineOperation` |
| `GetControlOperation` | not listed | `controltower:GetControlOperation` |
| `GetEnabledBaseline` | not listed | `controltower:DescribeManagedAccount`, `controltower:DescribeManagedOrganizationalUnit`, `controltower:GetEnabledBaseline` |
| `GetEnabledControl` | not listed | `controltower:DescribeGuardrailForTarget`, `controltower:GetEnabledControl` |
| `GetLandingZone` | not listed | `controltower:DescribeLandingZoneConfiguration`, `controltower:GetAvailableUpdates`, `controltower:GetLandingZone`, `controltower:GetLandingZoneDriftStatus`, `controltower:GetLandingZoneStatus` |
| `GetLandingZoneOperation` | not listed | `controltower:GetLandingZoneOperation`, `controltower:GetLandingZoneStatus` |
| `ListBaselines` | not listed | `controltower:ListBaselines` |
| `ListControlOperations` | not listed | `controltower:ListControlOperations` |
| `ListEnabledBaselines` | not listed | `controltower:ListEnabledBaselines`, `controltower:ListManagedAccounts`, `controltower:ListManagedOrganizationalUnits` |
| `ListEnabledControls` | not listed | `controltower:ListEnabledControls`, `controltower:ListGuardrailsForTarget` |
| `ListLandingZoneOperations` | not listed | `controltower:GetLandingZoneStatus`, `controltower:ListLandingZoneOperations` |
| `ListLandingZones` | not listed | `controltower:GetHomeRegion`, `controltower:ListLandingZones` |
| `ListTagsForResource` | not listed | `controltower:ListTagsForResource` |
| `ResetEnabledBaseline` | not listed | `controltower:ManageOrganizationalUnit`, `controltower:ResetEnabledBaseline` |
| `ResetEnabledControl` | not listed | `controltower:ResetEnabledControl` |
| `ResetLandingZone` | not listed | `controltower:ResetLandingZone`, `controltower:SetupLandingZone` |
| `TagResource` | not listed | `controltower:TagResource` |
| `UntagResource` | not listed | `controltower:UntagResource` |
| `UpdateEnabledBaseline` | not listed | `controltower:ManageOrganizationalUnit`, `controltower:UpdateEnabledBaseline` |
| `UpdateEnabledControl` | not listed | `controltower:UpdateEnabledControl` |
| `UpdateLandingZone` | not listed | `controltower:SetupLandingZone`, `controltower:UpdateLandingZone` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_controltower.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/controltower/latest/controlreference/tagging.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/controltower/latest/controlreference/tagging.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
