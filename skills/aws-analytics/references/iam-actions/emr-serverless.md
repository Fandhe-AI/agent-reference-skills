---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr-serverless.html
---

# Amazon EMR Serverless IAM actions, resources and condition keys (`emr-serverless`)

## Signature / Usage

Use `emr-serverless:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `emr-serverless` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/emr/latest/EMR-Serverless-UserGuide/security-iam-TBAC.html (lines 25-44 of its Markdown twin https://docs.aws.amazon.com/emr/latest/EMR-Serverless-UserGuide/security-iam-TBAC.md, retrieved 2026-12-17, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "emr-serverless:GetApplication"
      ],
      "Resource": [
        "*"
      ],
      "Condition": {
        "StringEquals": {
          "aws:ResourceTag/department": "dev"
        }
      },
      "Sid": "AllowEMRSERVERLESSGetapplication"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `emr-serverless:CancelJobRun` | Grants permission to cancel a job run | Write | jobRun\* | `aws:ResourceTag/${TagKey}` |
| `emr-serverless:CreateApplication` | Grants permission to create an Application | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `emr-serverless:DeleteApplication` | Grants permission to delete an application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `emr-serverless:GetApplication` | Grants permission to get application | Read | application\* | `aws:ResourceTag/${TagKey}` |
| `emr-serverless:GetDashboardForJobRun` | Grants permission to get job run dashboard | Read | jobRun\* | `aws:ResourceTag/${TagKey}` |
| `emr-serverless:GetJobRun` | Grants permission to get a job run | Read | jobRun\* | `aws:ResourceTag/${TagKey}` |
| `emr-serverless:GetResourceDashboard` | Grants permission to get the resource dashboard | Read | session\* | `aws:ResourceTag/${TagKey}` |
| `emr-serverless:GetSession` | Grants permission to get details about a session | Read | session\* | `aws:ResourceTag/${TagKey}` |
| `emr-serverless:GetSessionEndpoint` | Grants permission to get the endpoint URL and authentication token for connecting to a session | Read | session\* | `aws:ResourceTag/${TagKey}` |
| `emr-serverless:ListApplications` | Grants permission to list applications | List | not listed | not listed |
| `emr-serverless:ListJobRunAttempts` | Grants permission to list job run attempts associated with a job run | List | jobRun\* | `aws:ResourceTag/${TagKey}` |
| `emr-serverless:ListJobRuns` | Grants permission to list job runs associated with an application | List | application\* | `aws:ResourceTag/${TagKey}` |
| `emr-serverless:ListSessions` | Grants permission to list sessions associated with an application | List | application\* | `aws:ResourceTag/${TagKey}` |
| `emr-serverless:ListTagsForResource` | Grants permission to list tags for the specified resource | Read | application, jobRun, session | `aws:ResourceTag/${TagKey}` |
| `emr-serverless:StartApplication` | Grants permission to Start an application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `emr-serverless:StartJobRun` | Grants permission to start a job run | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `emr-serverless:StartSession` | Grants permission to start a session in an application | Write | application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `emr-serverless:StopApplication` | Grants permission to Stop an application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `emr-serverless:TagResource` | Grants permission to tag the specified resource | Tagging, Write | application, jobRun, session | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `emr-serverless:TerminateSession` | Grants permission to terminate a session | Write | session\* | `aws:ResourceTag/${TagKey}` |
| `emr-serverless:UntagResource` | Grants permission to untag the specified resource | Tagging, Write | application, jobRun, session | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `emr-serverless:UpdateApplication` | Grants permission to Update an application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `emr-serverless:AccessInteractiveEndpoints` | Grants permission to execute interactive workloads on an application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `emr-serverless:AccessLivyEndpoints` | Grants permission to execute interactive workloads on Livy Endpoint enabled on an EMR Serverless Application | Write | application\* | `aws:ResourceTag/${TagKey}` |
| `emr-serverless:AccessSystemProfileLogs` | Grants permission to access system profile logs | Write | jobRun\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `application` | `arn:${Partition}:emr-serverless:${Region}:${Account}:/applications/${ApplicationId}` | `aws:ResourceTag/${TagKey}` |
| `jobRun` | `arn:${Partition}:emr-serverless:${Region}:${Account}:/applications/${ApplicationId}/jobruns/${JobRunId}` | `aws:ResourceTag/${TagKey}` |
| `session` | `arn:${Partition}:emr-serverless:${Region}:${Account}:/applications/${ApplicationId}/sessions/${SessionId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CancelJobRun` | not listed | `emr-serverless:CancelJobRun` |
| `CreateApplication` | not listed | `emr-serverless:CreateApplication`, `emr-serverless:TagResource` |
| `DeleteApplication` | not listed | `emr-serverless:DeleteApplication` |
| `GetApplication` | not listed | `emr-serverless:GetApplication` |
| `GetDashboardForJobRun` | not listed | `emr-serverless:AccessSystemProfileLogs`, `emr-serverless:GetDashboardForJobRun`, `glue:GetDatabases`, `glue:SearchTables` |
| `GetJobRun` | not listed | `emr-serverless:GetJobRun` |
| `GetResourceDashboard` | not listed | `emr-serverless:AccessSystemProfileLogs`, `emr-serverless:GetResourceDashboard`, `glue:GetDatabases`, `glue:SearchTables` |
| `GetSession` | not listed | `emr-serverless:GetSession` |
| `GetSessionEndpoint` | not listed | `emr-serverless:GetSessionEndpoint` |
| `ListApplications` | not listed | `emr-serverless:ListApplications` |
| `ListJobRunAttempts` | not listed | `emr-serverless:ListJobRunAttempts` |
| `ListJobRuns` | not listed | `emr-serverless:ListJobRuns` |
| `ListSessions` | not listed | `emr-serverless:ListSessions` |
| `ListTagsForResource` | not listed | `emr-serverless:ListTagsForResource` |
| `StartApplication` | not listed | `emr-serverless:StartApplication` |
| `StartJobRun` | not listed | `emr-serverless:StartJobRun`, `emr-serverless:TagResource`, `iam:PassRole` |
| `StartSession` | not listed | `emr-serverless:StartSession`, `emr-serverless:TagResource`, `iam:PassRole` |
| `StopApplication` | not listed | `emr-serverless:StopApplication` |
| `TagResource` | not listed | `emr-serverless:TagResource` |
| `TerminateSession` | not listed | `emr-serverless:TerminateSession` |
| `UntagResource` | not listed | `emr-serverless:UntagResource` |
| `UpdateApplication` | not listed | `emr-serverless:UpdateApplication` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_emr-serverless.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/emr/latest/EMR-Serverless-UserGuide/security-iam-TBAC.html (retrieved 2026-12-17 as the Markdown twin https://docs.aws.amazon.com/emr/latest/EMR-Serverless-UserGuide/security-iam-TBAC.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
