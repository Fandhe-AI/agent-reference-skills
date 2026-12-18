---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_devicefarm.html
---

# AWS Device Farm IAM actions, resources and condition keys (`devicefarm`)

## Signature / Usage

Use `devicefarm:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `devicefarm` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/devicefarm/latest/developerguide/vpc-eni-access-control.html (lines 13-39 of its Markdown twin https://docs.aws.amazon.com/devicefarm/latest/developerguide/vpc-eni-access-control.md, retrieved 2026-12-17, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement": [{
      "Effect": "Allow",
      "Action": [
        "devicefarm:*",
        "ec2:DescribeVpcs",
        "ec2:DescribeSubnets",
        "ec2:DescribeSecurityGroups",
        "ec2:CreateNetworkInterface"
      ],
      "Resource": [
        "*"
      ]
    },
    {
      "Effect": "Allow",
      "Action": "iam:CreateServiceLinkedRole",
      "Resource": "arn:aws:iam::*:role/aws-service-role/devicefarm.amazonaws.com/AWSServiceRoleForDeviceFarm",
      "Condition": {
        "StringLike": {
          "iam:AWSServiceName": "devicefarm.amazonaws.com"
        }
      }
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `devicefarm:CreateDevicePool` | Grants permission to create a device pool within a project | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:CreateInstanceProfile` | Grants permission to create a device instance profile | Write | not listed | not listed |
| `devicefarm:CreateNetworkProfile` | Grants permission to create a network profile within a project | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:CreateProject` | Grants permission to create a project for mobile testing | Write | not listed | not listed |
| `devicefarm:CreateRemoteAccessSession` | Grants permission to start a remote access session to a device instance | Write | device\*, deviceinstance, project\*, upload | `aws:ResourceTag/${TagKey}` |
| `devicefarm:CreateTestGridProject` | Grants permission to create a project for desktop testing | Write | not listed | not listed |
| `devicefarm:CreateTestGridUrl` | Grants permission to generate a new pre-signed url used to access our test grid service | Write | testgrid-project\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:CreateUpload` | Grants permission to upload a new file or app within a project | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:CreateVPCEConfiguration` | Grants permission to create an Amazon Virtual Private Cloud (VPC) endpoint configuration | Write | not listed | not listed |
| `devicefarm:DeleteDevicePool` | Grants permission to delete a user-generated device pool | Write | devicepool\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:DeleteInstanceProfile` | Grants permission to delete a user-generated instance profile | Write | instanceprofile\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:DeleteNetworkProfile` | Grants permission to delete a user-generated network profile | Write | networkprofile\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:DeleteProject` | Grants permission to delete a mobile testing project | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:DeleteRemoteAccessSession` | Grants permission to delete a completed remote access session and its results | Write | session\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:DeleteRun` | Grants permission to delete a run | Write | run\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:DeleteTestGridProject` | Grants permission to delete a desktop testing project | Write | testgrid-project\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:DeleteUpload` | Grants permission to delete a user-uploaded file | Write | upload\* | not listed |
| `devicefarm:DeleteVPCEConfiguration` | Grants permission to delete an Amazon Virtual Private Cloud (VPC) endpoint configuration | Write | vpceconfiguration\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:GetAccountSettings` | Grants permission to retrieve the number of unmetered iOS and/or unmetered Android devices purchased by the account | Read | not listed | not listed |
| `devicefarm:GetDevice` | Grants permission to retrieve the information of a unique device type | Read | device\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:GetDeviceInstance` | Grants permission to retireve the information of a device instance | Read | deviceinstance\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:GetDevicePool` | Grants permission to retireve the information of a device pool | Read | devicepool\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:GetDevicePoolCompatibility` | Grants permission to retrieve information about the compatibility of a test and/or app with a device pool | Read | devicepool\*, upload | `aws:ResourceTag/${TagKey}` |
| `devicefarm:GetInstanceProfile` | Grants permission to retireve the information of an instance profile | Read | instanceprofile\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:GetJob` | Grants permission to retireve the information of a job | Read | job\* | not listed |
| `devicefarm:GetNetworkProfile` | Grants permission to retireve the information of a network profile | Read | networkprofile\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:GetOfferingStatus` | Grants permission to retrieve the current status and future status of all offerings purchased by an AWS account | Read | not listed | not listed |
| `devicefarm:GetProject` | Grants permission to retrieve information about a mobile testing project | Read | project\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:GetRemoteAccessSession` | Grants permission to retireve the link to a currently running remote access session | Read | session\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:GetRun` | Grants permission to retireve the information of a run | Read | run\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:GetSuite` | Grants permission to retireve the information of a testing suite | Read | suite\* | not listed |
| `devicefarm:GetTest` | Grants permission to retireve the information of a test case | Read | test\* | not listed |
| `devicefarm:GetTestGridProject` | Grants permission to retrieve information about a desktop testing project | Read | testgrid-project\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:GetTestGridSession` | Grants permission to retireve the information of a test grid session | Read | testgrid-project, testgrid-session | `aws:ResourceTag/${TagKey}` |
| `devicefarm:GetUpload` | Grants permission to retireve the information of an uploaded file | Read | upload\* | not listed |
| `devicefarm:GetVPCEConfiguration` | Grants permission to retireve the information of an Amazon Virtual Private Cloud (VPC) endpoint configuration | Read | vpceconfiguration\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:InstallToRemoteAccessSession` | Grants permission to install an application to a device in a remote access session | Write | session\*, upload\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:ListArtifacts` | Grants permission to list the artifacts in a project | List | job, run, suite, test | `aws:ResourceTag/${TagKey}` |
| `devicefarm:ListDeviceInstances` | Grants permission to list the information of device instances | List | not listed | not listed |
| `devicefarm:ListDevicePools` | Grants permission to list the information of device pools | List | project\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:ListDevices` | Grants permission to list the information of unique device types | List | not listed | not listed |
| `devicefarm:ListInstanceProfiles` | Grants permission to list the information of device instance profiles | List | not listed | not listed |
| `devicefarm:ListJobs` | Grants permission to list the information of jobs within a run | List | run\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:ListNetworkProfiles` | Grants permission to list the information of network profiles within a project | List | project\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:ListOfferingPromotions` | Grants permission to list the offering promotions | List | not listed | not listed |
| `devicefarm:ListOfferingTransactions` | Grants permission to list all of the historical purchases, renewals, and system renewal transactions for an AWS account | List | not listed | not listed |
| `devicefarm:ListOfferings` | Grants permission to list the products or offerings that the user can manage through the API | List | not listed | not listed |
| `devicefarm:ListProjects` | Grants permission to list the information of mobile testing projects for an AWS account | List | not listed | not listed |
| `devicefarm:ListRemoteAccessSessions` | Grants permission to list the information of currently running remote access sessions | List | project\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:ListRuns` | Grants permission to list the information of runs within a project | List | project\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:ListSamples` | Grants permission to list the information of samples within a project | List | job\* | not listed |
| `devicefarm:ListSuites` | Grants permission to list the information of testing suites within a job | List | job\* | not listed |
| `devicefarm:ListTagsForResource` | Grants permission to list the tags of a resource | List | device, deviceinstance, devicepool, instanceprofile, networkprofile, project, run, session, testgrid-project, testgrid-session, vpceconfiguration | `aws:ResourceTag/${TagKey}` |
| `devicefarm:ListTestGridProjects` | Grants permission to list the information of desktop testing projects for an AWS account | List | not listed | not listed |
| `devicefarm:ListTestGridSessionActions` | Grants permission to list the session actions performed during a test grid session | List | testgrid-session\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:ListTestGridSessionArtifacts` | Grants permission to list the artifacts generated by a test grid session | List | testgrid-session\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:ListTestGridSessions` | Grants permission to list the sessions within a test grid project | List | testgrid-project\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:ListTests` | Grants permission to list the information of tests within a testing suite | List | suite\* | not listed |
| `devicefarm:ListUniqueProblems` | Grants permission to list the information of unique problems within a run | List | run\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:ListUploads` | Grants permission to list the information of uploads within a project | List | project\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:ListVPCEConfigurations` | Grants permission to list the information of Amazon Virtual Private Cloud (VPC) endpoint configurations | List | not listed | not listed |
| `devicefarm:PurchaseOffering` | Grants permission to purchase offerings for an AWS account | Write | not listed | not listed |
| `devicefarm:RenewOffering` | Grants permission to set the quantity of devices to renew for an offering | Write | not listed | not listed |
| `devicefarm:ScheduleRun` | Grants permission to schedule a run | Write | devicepool, project\*, upload | `aws:ResourceTag/${TagKey}` |
|  | \*\*SCENARIO: \*\*Device Pool as filter |  | project\*, devicepool\*, upload | not listed |
|  | \*\*SCENARIO: \*\*Device Selection Configuration as filter |  | project\*, upload | not listed |
| `devicefarm:StopJob` | Grants permission to terminate a running job | Write | job\* | not listed |
| `devicefarm:StopRemoteAccessSession` | Grants permission to terminate a running remote access session | Write | session\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:StopRun` | Grants permission to terminate a running test run | Write | run\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:TagResource` | Grants permission to add tags to a resource | Tagging, Write | device, deviceinstance, devicepool, instanceprofile, networkprofile, project, run, session, testgrid-project, testgrid-session, vpceconfiguration | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `devicefarm:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | device, deviceinstance, devicepool, instanceprofile, networkprofile, project, run, session, testgrid-project, testgrid-session, vpceconfiguration | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `devicefarm:UpdateDeviceInstance` | Grants permission to modify an existing device instance | Write | deviceinstance\*, instanceprofile | `aws:ResourceTag/${TagKey}` |
| `devicefarm:UpdateDevicePool` | Grants permission to modify an existing device pool | Write | devicepool\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:UpdateInstanceProfile` | Grants permission to modify an existing instance profile | Write | instanceprofile\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:UpdateNetworkProfile` | Grants permission to modify an existing network profile | Write | networkprofile\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:UpdateProject` | Grants permission to modify an existing mobile testing project | Write | project\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:UpdateTestGridProject` | Grants permission to modify an existing desktop testing project | Write | testgrid-project\* | `aws:ResourceTag/${TagKey}` |
| `devicefarm:UpdateUpload` | Grants permission to modify an existing upload | Write | upload\* | not listed |
| `devicefarm:UpdateVPCEConfiguration` | Grants permission to modify an existing Amazon Virtual Private Cloud (VPC) endpoint configuration | Write | vpceconfiguration\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `artifact` | `arn:${Partition}:devicefarm:${Region}:${Account}:artifact:${ResourceId}` | not listed |
| `device` | `arn:${Partition}:devicefarm:${Region}::device:${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `deviceinstance` | `arn:${Partition}:devicefarm:${Region}::deviceinstance:${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `devicepool` | `arn:${Partition}:devicefarm:${Region}:${Account}:devicepool:${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `instanceprofile` | `arn:${Partition}:devicefarm:${Region}:${Account}:instanceprofile:${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `job` | `arn:${Partition}:devicefarm:${Region}:${Account}:job:${ResourceId}` | not listed |
| `networkprofile` | `arn:${Partition}:devicefarm:${Region}:${Account}:networkprofile:${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `project` | `arn:${Partition}:devicefarm:${Region}:${Account}:project:${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `run` | `arn:${Partition}:devicefarm:${Region}:${Account}:run:${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `sample` | `arn:${Partition}:devicefarm:${Region}:${Account}:sample:${ResourceId}` | not listed |
| `session` | `arn:${Partition}:devicefarm:${Region}:${Account}:session:${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `suite` | `arn:${Partition}:devicefarm:${Region}:${Account}:suite:${ResourceId}` | not listed |
| `test` | `arn:${Partition}:devicefarm:${Region}:${Account}:test:${ResourceId}` | not listed |
| `testgrid-project` | `arn:${Partition}:devicefarm:${Region}:${Account}:testgrid-project:${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `testgrid-session` | `arn:${Partition}:devicefarm:${Region}:${Account}:testgrid-session:${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `upload` | `arn:${Partition}:devicefarm:${Region}:${Account}:upload:${ResourceId}` | not listed |
| `vpceconfiguration` | `arn:${Partition}:devicefarm:${Region}:${Account}:vpceconfiguration:${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters actions based on the allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters actions based on tag-value assoicated with the resource | String |
| `aws:TagKeys` | Filters actions based on the presence of mandatory tags in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateDevicePool` | not listed | `devicefarm:CreateDevicePool` |
| `CreateInstanceProfile` | not listed | `devicefarm:CreateInstanceProfile` |
| `CreateNetworkProfile` | not listed | `devicefarm:CreateNetworkProfile` |
| `CreateProject` | not listed | `devicefarm:CreateProject`, `iam:PassRole` |
| `CreateRemoteAccessSession` | not listed | `devicefarm:CreateRemoteAccessSession` |
| `CreateTestGridProject` | not listed | `devicefarm:CreateTestGridProject` |
| `CreateTestGridUrl` | not listed | `devicefarm:CreateTestGridUrl` |
| `CreateUpload` | not listed | `devicefarm:CreateUpload` |
| `CreateVPCEConfiguration` | not listed | `devicefarm:CreateVPCEConfiguration` |
| `DeleteDevicePool` | not listed | `devicefarm:DeleteDevicePool` |
| `DeleteInstanceProfile` | not listed | `devicefarm:DeleteInstanceProfile` |
| `DeleteNetworkProfile` | not listed | `devicefarm:DeleteNetworkProfile` |
| `DeleteProject` | not listed | `devicefarm:DeleteProject` |
| `DeleteRemoteAccessSession` | not listed | `devicefarm:DeleteRemoteAccessSession` |
| `DeleteRun` | not listed | `devicefarm:DeleteRun` |
| `DeleteTestGridProject` | not listed | `devicefarm:DeleteTestGridProject` |
| `DeleteUpload` | not listed | `devicefarm:DeleteUpload` |
| `DeleteVPCEConfiguration` | not listed | `devicefarm:DeleteVPCEConfiguration` |
| `GetAccountSettings` | not listed | `devicefarm:GetAccountSettings` |
| `GetDevice` | not listed | `devicefarm:GetDevice` |
| `GetDeviceInstance` | not listed | `devicefarm:GetDeviceInstance` |
| `GetDevicePool` | not listed | `devicefarm:GetDevicePool` |
| `GetDevicePoolCompatibility` | not listed | `devicefarm:GetDevicePoolCompatibility` |
| `GetInstanceProfile` | not listed | `devicefarm:GetInstanceProfile` |
| `GetJob` | not listed | `devicefarm:GetJob` |
| `GetNetworkProfile` | not listed | `devicefarm:GetNetworkProfile` |
| `GetOfferingStatus` | not listed | `devicefarm:GetOfferingStatus` |
| `GetProject` | not listed | `devicefarm:GetProject` |
| `GetRemoteAccessSession` | not listed | `devicefarm:GetRemoteAccessSession` |
| `GetRun` | not listed | `devicefarm:GetRun` |
| `GetSuite` | not listed | `devicefarm:GetSuite` |
| `GetTest` | not listed | `devicefarm:GetTest` |
| `GetTestGridProject` | not listed | `devicefarm:GetTestGridProject` |
| `GetTestGridSession` | not listed | `devicefarm:GetTestGridSession` |
| `GetUpload` | not listed | `devicefarm:GetUpload` |
| `GetVPCEConfiguration` | not listed | `devicefarm:GetVPCEConfiguration` |
| `InstallToRemoteAccessSession` | not listed | `devicefarm:InstallToRemoteAccessSession` |
| `ListArtifacts` | not listed | `devicefarm:ListArtifacts` |
| `ListDeviceInstances` | not listed | `devicefarm:ListDeviceInstances` |
| `ListDevicePools` | not listed | `devicefarm:ListDevicePools` |
| `ListDevices` | not listed | `devicefarm:ListDevices` |
| `ListInstanceProfiles` | not listed | `devicefarm:ListInstanceProfiles` |
| `ListJobs` | not listed | `devicefarm:ListJobs` |
| `ListNetworkProfiles` | not listed | `devicefarm:ListNetworkProfiles` |
| `ListOfferingPromotions` | not listed | `devicefarm:ListOfferingPromotions` |
| `ListOfferingTransactions` | not listed | `devicefarm:ListOfferingTransactions` |
| `ListOfferings` | not listed | `devicefarm:ListOfferings` |
| `ListProjects` | not listed | `devicefarm:ListProjects` |
| `ListRemoteAccessSessions` | not listed | `devicefarm:ListRemoteAccessSessions` |
| `ListRuns` | not listed | `devicefarm:ListRuns` |
| `ListSamples` | not listed | `devicefarm:ListSamples` |
| `ListSuites` | not listed | `devicefarm:ListSuites` |
| `ListTagsForResource` | not listed | `devicefarm:ListTagsForResource` |
| `ListTestGridProjects` | not listed | `devicefarm:ListTestGridProjects` |
| `ListTestGridSessionActions` | not listed | `devicefarm:ListTestGridSessionActions` |
| `ListTestGridSessionArtifacts` | not listed | `devicefarm:ListTestGridSessionArtifacts` |
| `ListTestGridSessions` | not listed | `devicefarm:ListTestGridSessions` |
| `ListTests` | not listed | `devicefarm:ListTests` |
| `ListUniqueProblems` | not listed | `devicefarm:ListUniqueProblems` |
| `ListUploads` | not listed | `devicefarm:ListUploads` |
| `ListVPCEConfigurations` | not listed | `devicefarm:ListVPCEConfigurations` |
| `PurchaseOffering` | not listed | `devicefarm:PurchaseOffering` |
| `RenewOffering` | not listed | `devicefarm:RenewOffering` |
| `ScheduleRun` | not listed | `devicefarm:ScheduleRun`, `iam:PassRole` |
| `StopJob` | not listed | `devicefarm:StopJob` |
| `StopRemoteAccessSession` | not listed | `devicefarm:StopRemoteAccessSession` |
| `StopRun` | not listed | `devicefarm:StopRun` |
| `TagResource` | not listed | `devicefarm:TagResource` |
| `UntagResource` | not listed | `devicefarm:UntagResource` |
| `UpdateDeviceInstance` | not listed | `devicefarm:UpdateDeviceInstance` |
| `UpdateDevicePool` | not listed | `devicefarm:UpdateDevicePool` |
| `UpdateInstanceProfile` | not listed | `devicefarm:UpdateInstanceProfile` |
| `UpdateNetworkProfile` | not listed | `devicefarm:UpdateNetworkProfile` |
| `UpdateProject` | not listed | `devicefarm:UpdateProject`, `iam:PassRole` |
| `UpdateTestGridProject` | not listed | `devicefarm:UpdateTestGridProject` |
| `UpdateUpload` | not listed | `devicefarm:UpdateUpload` |
| `UpdateVPCEConfiguration` | not listed | `devicefarm:UpdateVPCEConfiguration` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_devicefarm.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- A row with an empty Action cell continues the action above it: SCENARIO rows of the Service Authorization Reference (no Access level of their own).
- Source: https://docs.aws.amazon.com/devicefarm/latest/developerguide/vpc-eni-access-control.html (retrieved 2026-12-17 as the Markdown twin https://docs.aws.amazon.com/devicefarm/latest/developerguide/vpc-eni-access-control.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
