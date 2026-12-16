---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elasticbeanstalk.html
---

# AWS Elastic Beanstalk IAM actions, resources and condition keys (`elasticbeanstalk`)

## Signature / Usage

Use `elasticbeanstalk:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `elasticbeanstalk` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.example.resource.html (lines 279-293 of its Markdown twin https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.example.resource.md, retrieved 2026-12-16, verbatim: a policy example from the service's own documentation):

```json
{
   "Version":"2012-10-17",
   "Statement":[
      {
         "Sid":"AllNonResourceCalls",
         "Action":[
            "elasticbeanstalk:CheckDNSAvailability"
         ],
         "Effect":"Allow",
         "Resource":[
            "*"
         ]
      }
   ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `elasticbeanstalk:AbortEnvironmentUpdate` | Grants permission to cancel in-progress environment configuration update or application version deployment | Write | environment\* | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:AddTags` | Grants permission to add tags to an Elastic Beanstalk resource and to update tag values | Tagging, Write | application, applicationversion, configurationtemplate, environment, platform | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:ApplyEnvironmentManagedAction` | Grants permission to apply a scheduled managed action immediately | Write | environment\* | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:AssociateEnvironmentOperationsRole` | Grants permission to associate an operations role with an environment | Write | environment\* | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:CheckDNSAvailability` | Grants permission to check CNAME availability | Read | not listed | not listed |
| `elasticbeanstalk:ComposeEnvironments` | Grants permission to create or update a group of environments, each running a separate component of a single application | Write | application\*, applicationversion\* | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:CreateApplication` | Grants permission to create a new application | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `elasticbeanstalk:CreateApplicationVersion` | Grants permission to create an application version for an application | Write | application\*, applicationversion\* | `aws:ResourceTag/${TagKey}`, `aws:RequestTag/${TagKey}`, `aws:TagKeys`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:CreateConfigurationTemplate` | Grants permission to create a configuration template | Write | configurationtemplate\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticbeanstalk:FromApplication`, `elasticbeanstalk:FromApplicationVersion`, `elasticbeanstalk:FromConfigurationTemplate`, `elasticbeanstalk:FromEnvironment`, `elasticbeanstalk:FromPlatform`, `elasticbeanstalk:FromSolutionStack`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:CreateEnvironment` | Grants permission to launch an environment for an application | Write | environment\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticbeanstalk:FromApplicationVersion`, `elasticbeanstalk:FromConfigurationTemplate`, `elasticbeanstalk:FromPlatform`, `elasticbeanstalk:FromSolutionStack`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:CreatePlatformVersion` | Grants permission to create a new version of a custom platform | Write | platform\* | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `elasticbeanstalk:CreateStorageLocation` | Grants permission to create the Amazon S3 storage location for the account | Write | not listed | not listed |
| `elasticbeanstalk:DeleteApplication` | Grants permission to delete an application along with all associated versions and configurations | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `elasticbeanstalk:DeleteApplicationVersion` | Grants permission to delete an application version from an application | Write | applicationversion\* | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:DeleteConfigurationTemplate` | Grants permission to delete a configuration template | Write | configurationtemplate\* | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:DeleteEnvironmentConfiguration` | Grants permission to delete the draft configuration associated with the running environment | Write | environment\* | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:DeletePlatformVersion` | Grants permission to delete a version of a custom platform | Write | platform\* | not listed |
| `elasticbeanstalk:DescribeAccountAttributes` | Grants permission to retrieve a list of account attributes, including resource quotas | Read | not listed | not listed |
| `elasticbeanstalk:DescribeApplicationVersions` | Grants permission to retrieve a list of application versions stored in an AWS Elastic Beanstalk storage bucket | List | applicationversion | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:DescribeApplications` | Grants permission to retrieve the descriptions of existing applications | List | application | `aws:ResourceTag/${TagKey}` |
| `elasticbeanstalk:DescribeConfigurationOptions` | Grants permission to retrieve descriptions of environment configuration options | Read | configurationtemplate, environment, solutionstack | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:DescribeConfigurationSettings` | Grants permission to retrieve a description of the settings for a configuration set | Read | configurationtemplate, environment | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:DescribeEnvironmentHealth` | Grants permission to retrieve information about the overall health of an environment | Read | environment | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:DescribeEnvironmentManagedActionHistory` | Grants permission to retrieve a list of an environment's completed and failed managed actions | Read | environment | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:DescribeEnvironmentManagedActions` | Grants permission to retrieve a list of an environment's upcoming and in-progress managed actions | Read | environment | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:DescribeEnvironmentResources` | Grants permission to retrieve a list of AWS resources for an environment | Read | environment | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:DescribeEnvironments` | Grants permission to retrieve descriptions for existing environments | List | environment | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:DescribeEvents` | Grants permission to retrieve a list of event descriptions matching a set of criteria | Read | application, applicationversion, configurationtemplate, environment | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:DescribeInstancesHealth` | Grants permission to retrieve more detailed information about the health of environment instances | Read | environment | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:DescribePlatformVersion` | Grants permission to retrieve a description of a managed platform version | Read | platform | not listed |
| `elasticbeanstalk:DisassociateEnvironmentOperationsRole` | Grants permission to disassociate an operations role with an environment | Write | environment\* | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:ListAvailableSolutionStacks` | Grants permission to retrieve a list of the available solution stack names | List | solutionstack | not listed |
| `elasticbeanstalk:ListPlatformBranches` | Grants permission to retrieve a list of the available platform branches | List | not listed | not listed |
| `elasticbeanstalk:ListPlatformVersions` | Grants permission to retrieve a list of the available platforms | List | platform | not listed |
| `elasticbeanstalk:ListTagsForResource` | Grants permission to retrieve a list of tags of an Elastic Beanstalk resource | Read | application, applicationversion, configurationtemplate, environment, platform | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:PutInstanceStatistics` | Grants permission to submit instance statistics for enhanced health | Write | application\*, environment\* | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:RebuildEnvironment` | Grants permission to delete and recreate all of the AWS resources for an environment and to force a restart | Write | environment\* | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:RemoveTags` | Grants permission to remove tags from an Elastic Beanstalk resource | Tagging, Write | application, applicationversion, configurationtemplate, environment, platform | `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:RequestEnvironmentInfo` | Grants permission to initiate a request to compile information of the deployed environment | Read | environment\* | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:RestartAppServer` | Grants permission to request an environment to restart the application container server running on each Amazon EC2 instance | Write | environment\* | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:RetrieveEnvironmentInfo` | Grants permission to retrieve the compiled information from a RequestEnvironmentInfo request | Read | environment\* | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:SwapEnvironmentCNAMEs` | Grants permission to swap the CNAMEs of two environments | Write | environment\* | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:FromEnvironment`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:TerminateEnvironment` | Grants permission to terminate an environment | Write | environment\* | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:UpdateApplication` | Grants permission to update an application with specified properties | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `elasticbeanstalk:UpdateApplicationResourceLifecycle` | Grants permission to update the application version lifecycle policy associated with the application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `elasticbeanstalk:UpdateApplicationVersion` | Grants permission to update an application version with specified properties | Write | applicationversion\* | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:UpdateConfigurationTemplate` | Grants permission to update a configuration template with specified properties or configuration option values | Write | configurationtemplate\* | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:FromApplication`, `elasticbeanstalk:FromApplicationVersion`, `elasticbeanstalk:FromConfigurationTemplate`, `elasticbeanstalk:FromEnvironment`, `elasticbeanstalk:FromPlatform`, `elasticbeanstalk:FromSolutionStack`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:UpdateEnvironment` | Grants permission to update an environment | Write | environment\* | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:FromApplicationVersion`, `elasticbeanstalk:FromConfigurationTemplate`, `elasticbeanstalk:FromPlatform`, `elasticbeanstalk:FromSolutionStack`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:UpdateTagsForResource` | Doesn't grant permission to update tags. To grant permission to add tags to an Elastic Beanstalk resource, remove tags, and to update tag values, specify elasticbeanstalk:AddTags and elasticbeanstalk:RemoveTags | Tagging, Write | application, applicationversion, configurationtemplate, environment, platform | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `elasticbeanstalk:InApplication` |
| `elasticbeanstalk:ValidateConfigurationSettings` | Grants permission to check the validity of a set of configuration settings for a configuration template or an environment | Read | configurationtemplate, environment | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `application` | `arn:${Partition}:elasticbeanstalk:${Region}:${Account}:application/${ApplicationName}` | `aws:ResourceTag/${TagKey}` |
| `applicationversion` | `arn:${Partition}:elasticbeanstalk:${Region}:${Account}:applicationversion/${ApplicationName}/${VersionLabel}` | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `configurationtemplate` | `arn:${Partition}:elasticbeanstalk:${Region}:${Account}:configurationtemplate/${ApplicationName}/${TemplateName}` | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `environment` | `arn:${Partition}:elasticbeanstalk:${Region}:${Account}:environment/${ApplicationName}/${EnvironmentName}` | `aws:ResourceTag/${TagKey}`, `elasticbeanstalk:InApplication` |
| `platform` | `arn:${Partition}:elasticbeanstalk:${Region}::platform/${PlatformNameWithVersion}` | not listed |
| `solutionstack` | `arn:${Partition}:elasticbeanstalk:${Region}::solutionstack/${SolutionStackName}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters actions based on the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters actions based on the presence of tag keys in the request | ArrayOfString |
| `elasticbeanstalk:FromApplication` | Filters access by an application as a dependency or a constraint on an input parameter | ARN |
| `elasticbeanstalk:FromApplicationVersion` | Filters access by an application version as a dependency or a constraint on an input parameter | ARN |
| `elasticbeanstalk:FromConfigurationTemplate` | Filters access by a configuration template as a dependency or a constraint on an input parameter | ARN |
| `elasticbeanstalk:FromEnvironment` | Filters access by an environment as a dependency or a constraint on an input parameter | ARN |
| `elasticbeanstalk:FromPlatform` | Filters access by a platform as a dependency or a constraint on an input parameter | ARN |
| `elasticbeanstalk:FromSolutionStack` | Filters access by a solution stack as a dependency or a constraint on an input parameter | ARN |
| `elasticbeanstalk:InApplication` | Filters access by the application that contains the resource that the action operates on | ARN |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `DescribeEnvironments` | not listed | `elasticbeanstalk:DescribeEnvironments` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_elasticbeanstalk.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.example.resource.html (retrieved 2026-12-16 as the Markdown twin https://docs.aws.amazon.com/elasticbeanstalk/latest/dg/AWSHowTo.iam.example.resource.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 1 entry for this prefix (the rows of "API operations and the actions they authorize"). For 46 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
