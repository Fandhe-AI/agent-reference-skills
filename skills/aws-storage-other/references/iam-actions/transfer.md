---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_transfer.html
---

# AWS Transfer Family IAM actions, resources and condition keys (`transfer`)

## Signature / Usage

Use `transfer:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `transfer` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/transfer/latest/userguide/security_iam_tag-based-policy-examples.html (lines 29-50 of its Markdown twin https://docs.aws.amazon.com/transfer/latest/userguide/security_iam_tag-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Deny",
            "Action": [
                "transfer:TagResource",
                "transfer:UntagResource",
                "transfer:StartServer",
                "transfer:StopServer",
                "transfer:DescribeServer",
                "transfer:DescribeUser"
            ],
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "aws:ResourceTag/stage": "prod"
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
| `transfer:CreateAccess` | Grants permission to add an access associated with a server | Write | server\* | `aws:ResourceTag/${TagKey}` |
| `transfer:CreateAgreement` | Grants permission to add an agreement associated with a server | Write | server\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transfer:CreateConnector` | Grants permission to create a connector | Write | profile | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `transfer:RequestConnectorProtocol`, `transfer:RequestSecurityPolicyName` |
| `transfer:CreateProfile` | Grants permission to create a profile | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transfer:CreateServer` | Grants permission to create a server | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `transfer:RequestSecurityPolicyName`, `transfer:RequestServerDomain`, `transfer:RequestServerEndpointType`, `transfer:RequestServerProtocols` |
| `transfer:CreateUser` | Grants permission to add a user associated with a server | Write | server\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transfer:CreateWebApp` | Grants permission to create a webapp | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transfer:CreateWorkflow` | Grants permission to create a workflow | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transfer:DeleteAccess` | Grants permission to delete access | Write | server\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DeleteAgreement` | Grants permission to delete agreement | Write | agreement\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DeleteCertificate` | Grants permission to delete certificate | Write | certificate\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DeleteConnector` | Grants permission to delete connector | Write | connector\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DeleteHostKey` | Grants permission to delete a host key associated with a server | Write | host-key\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DeleteProfile` | Grants permission to delete profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DeleteServer` | Grants permission to delete a server | Write | server\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DeleteSshPublicKey` | Grants permission to delete an SSH public key from a user | Write | user\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DeleteUser` | Grants permission to delete a user associated with a server | Write | user\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DeleteWebApp` | Grants permission to delete webapp | Write | webapp\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DeleteWebAppCustomization` | Grants permission to delete webapp customization | Write | webapp\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DeleteWorkflow` | Grants permission to delete a workflow | Write | workflow\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DescribeAccess` | Grants permission to describe an access assigned to a server | Read | server\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DescribeAgreement` | Grants permission to describe an agreement assigned to a server | Read | agreement\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DescribeCertificate` | Grants permission to describe a certificate | Read | certificate\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DescribeConnector` | Grants permission to describe a connector | Read | connector\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DescribeExecution` | Grants permission to describe an execution associated with a workflow | Read | workflow\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DescribeHostKey` | Grants permission to describe a host key associated with a server | Read | host-key\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DescribeProfile` | Grants permission to describe a profile | Read | profile\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DescribeSecurityPolicy` | Grants permission to describe a security policy | Read | not listed | not listed |
| `transfer:DescribeServer` | Grants permission to describe a server | Read | server\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DescribeUser` | Grants permission to describe a user associated with a server | Read | user\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DescribeWebApp` | Grants permission to describe a webapp | Read | webapp\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DescribeWebAppCustomization` | Grants permission to describe a webapp customization | Read | webapp\* | `aws:ResourceTag/${TagKey}` |
| `transfer:DescribeWorkflow` | Grants permission to describe a workflow | Read | workflow\* | `aws:ResourceTag/${TagKey}` |
| `transfer:ImportCertificate` | Grants permission to add a certificate | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transfer:ImportHostKey` | Grants permission to add a host key to a server | Write | server\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transfer:ImportSshPublicKey` | Grants permission to add an SSH public key to a user | Write | user\* | `aws:ResourceTag/${TagKey}` |
| `transfer:ListAccesses` | Grants permission to list accesses | Read | server\* | `aws:ResourceTag/${TagKey}` |
| `transfer:ListAgreements` | Grants permission to list agreements | Read | server\* | `aws:ResourceTag/${TagKey}` |
| `transfer:ListCertificates` | Grants permission to list certificates | Read | not listed | not listed |
| `transfer:ListConnectors` | Grants permission to list connectors | Read | not listed | not listed |
| `transfer:ListExecutions` | Grants permission to list executions associated with a workflow | Read | workflow\* | `aws:ResourceTag/${TagKey}` |
| `transfer:ListFileTransferResults` | Grants permission to list file transfer statuses for connectors | Read | connector\* | `aws:ResourceTag/${TagKey}` |
| `transfer:ListHostKeys` | Grants permission to list host keys associated with a server | Read | server\* | `aws:ResourceTag/${TagKey}` |
| `transfer:ListProfiles` | Grants permission to list profiles | Read | not listed | not listed |
| `transfer:ListSecurityPolicies` | Grants permission to list security policies | List | not listed | not listed |
| `transfer:ListServers` | Grants permission to list servers | List | not listed | not listed |
| `transfer:ListTagsForResource` | Grants permission to list tags for an AWS Transfer Family resource | Read | agreement, certificate, connector, host-key, profile, server, user, workflow | `aws:ResourceTag/${TagKey}` |
| `transfer:ListUsers` | Grants permission to list users associated with a server | List | server\* | `aws:ResourceTag/${TagKey}` |
| `transfer:ListWebApps` | Grants permission to list webapps | List | not listed | not listed |
| `transfer:ListWorkflows` | Grants permission to list workflows | List | not listed | not listed |
| `transfer:SendWorkflowStepState` | Grants permission to send a callback for asynchronous custom steps | Write | workflow\* | `aws:ResourceTag/${TagKey}` |
| `transfer:StartDirectoryListing` | Grants permission to initiate a list operation on a remote server using a connector | Write | connector\* | `aws:ResourceTag/${TagKey}` |
| `transfer:StartFileTransfer` | Grants permission to initiate a connector file transfer | Write | connector\* | `aws:ResourceTag/${TagKey}` |
| `transfer:StartRemoteDelete` | Grants permission to initiate a connector delete operation on remote server | Write | connector\* | `aws:ResourceTag/${TagKey}` |
| `transfer:StartRemoteMove` | Grants permission to initiate a connector move operation on remote server | Write | connector\* | `aws:ResourceTag/${TagKey}` |
| `transfer:StartServer` | Grants permission to start a server | Write | server\* | `aws:ResourceTag/${TagKey}` |
| `transfer:StopServer` | Grants permission to stop a server | Write | server\* | `aws:ResourceTag/${TagKey}` |
| `transfer:TagResource` | Grants permission to tag an AWS Transfer Family resource | Tagging, Write | agreement, certificate, connector, host-key, profile, server, user, webapp, workflow | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transfer:TestConnection` | Grants permission to test a connector's connection to remote server | Write | connector\* | `aws:ResourceTag/${TagKey}` |
| `transfer:TestIdentityProvider` | Grants permission to test a server's custom identity provider | Read | user\* | `aws:ResourceTag/${TagKey}` |
| `transfer:UntagResource` | Grants permission to untag an AWS Transfer Family resource | Tagging, Write | agreement, certificate, connector, host-key, profile, server, user, webapp, workflow | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `transfer:UpdateAccess` | Grants permission to update access | Write | not listed | not listed |
| `transfer:UpdateAgreement` | Grants permission to update an agreement | Write | agreement\* | `aws:ResourceTag/${TagKey}` |
| `transfer:UpdateCertificate` | Grants permission to update a certificate | Write | certificate\* | `aws:ResourceTag/${TagKey}` |
| `transfer:UpdateConnector` | Grants permission to update a connector | Write | connector\*, profile | `aws:ResourceTag/${TagKey}`, `transfer:RequestSecurityPolicyName` |
| `transfer:UpdateHostKey` | Grants permission to update a host key | Write | host-key\* | `aws:ResourceTag/${TagKey}` |
| `transfer:UpdateProfile` | Grants permission to update a profile | Write | profile\* | `aws:ResourceTag/${TagKey}` |
| `transfer:UpdateServer` | Grants permission to update the configuration of a server | Write | server\* | `aws:ResourceTag/${TagKey}`, `transfer:RequestSecurityPolicyName`, `transfer:RequestServerEndpointType`, `transfer:RequestServerProtocols` |
| `transfer:UpdateUser` | Grants permission to update the configuration of a user | Write | user\* | `aws:ResourceTag/${TagKey}` |
| `transfer:UpdateWebApp` | Grants permission to update the configuration of a webapp | Write | webapp\* | `aws:ResourceTag/${TagKey}` |
| `transfer:UpdateWebAppCustomization` | Grants permission to update the configuration of a webapp cutomization | Write | webapp\* | `aws:ResourceTag/${TagKey}` |
| `transfer:ExportHostKey` | Grants permission to expose the private key material of a host key by storing it in AWS Secrets Manager in the caller's account | Write | host-key\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `agreement` | `arn:${Partition}:transfer:${Region}:${Account}:agreement/${ServerId}/${AgreementId}` | `aws:ResourceTag/${TagKey}` |
| `certificate` | `arn:${Partition}:transfer:${Region}:${Account}:certificate/${CertificateId}` | `aws:ResourceTag/${TagKey}` |
| `connector` | `arn:${Partition}:transfer:${Region}:${Account}:connector/${ConnectorId}` | `aws:ResourceTag/${TagKey}` |
| `host-key` | `arn:${Partition}:transfer:${Region}:${Account}:host-key/${ServerId}/${HostKeyId}` | `aws:ResourceTag/${TagKey}` |
| `profile` | `arn:${Partition}:transfer:${Region}:${Account}:profile/${ProfileId}` | `aws:ResourceTag/${TagKey}` |
| `server` | `arn:${Partition}:transfer:${Region}:${Account}:server/${ServerId}` | `aws:ResourceTag/${TagKey}` |
| `user` | `arn:${Partition}:transfer:${Region}:${Account}:user/${ServerId}/${UserName}` | `aws:ResourceTag/${TagKey}` |
| `webapp` | `arn:${Partition}:transfer:${Region}:${Account}:webapp/${WebAppId}` | `aws:ResourceTag/${TagKey}` |
| `workflow` | `arn:${Partition}:transfer:${Region}:${Account}:workflow/${WorkflowId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `transfer:RequestConnectorProtocol` | Filters access by the connector protocol that is passed in the request | String |
| `transfer:RequestSecurityPolicyName` | Filters access by the security policy name that is passed in the request | String |
| `transfer:RequestServerDomain` | Filters access by the storage domain that is passed in the request | String |
| `transfer:RequestServerEndpointType` | Filters access by the endpoint type that is passed in the request | String |
| `transfer:RequestServerProtocols` | Filters access by the server protocols that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateAccess` | not listed | `transfer:CreateAccess`, `iam:PassRole` |
| `CreateAgreement` | not listed | `transfer:CreateAgreement`, `transfer:TagResource`, `iam:PassRole` |
| `CreateConnector` | not listed | `transfer:CreateConnector`, `transfer:TagResource`, `iam:PassRole` |
| `CreateProfile` | not listed | `transfer:CreateProfile`, `transfer:TagResource` |
| `CreateServer` | not listed | `transfer:CreateServer`, `transfer:TagResource`, `iam:PassRole` |
| `CreateUser` | not listed | `transfer:CreateUser`, `transfer:TagResource`, `iam:PassRole` |
| `CreateWebApp` | not listed | `transfer:CreateWebApp`, `transfer:TagResource`, `iam:PassRole` |
| `CreateWorkflow` | not listed | `transfer:CreateWorkflow`, `transfer:TagResource` |
| `DeleteAccess` | not listed | `transfer:DeleteAccess` |
| `DeleteAgreement` | not listed | `transfer:DeleteAgreement` |
| `DeleteCertificate` | not listed | `transfer:DeleteCertificate` |
| `DeleteConnector` | not listed | `transfer:DeleteConnector` |
| `DeleteHostKey` | not listed | `transfer:DeleteHostKey` |
| `DeleteProfile` | not listed | `transfer:DeleteProfile` |
| `DeleteServer` | not listed | `transfer:DeleteServer` |
| `DeleteSshPublicKey` | not listed | `transfer:DeleteSshPublicKey` |
| `DeleteUser` | not listed | `transfer:DeleteUser` |
| `DeleteWebApp` | not listed | `transfer:DeleteWebApp` |
| `DeleteWebAppCustomization` | not listed | `transfer:DeleteWebAppCustomization` |
| `DeleteWorkflow` | not listed | `transfer:DeleteWorkflow` |
| `DescribeAccess` | not listed | `transfer:DescribeAccess` |
| `DescribeAgreement` | not listed | `transfer:DescribeAgreement` |
| `DescribeCertificate` | not listed | `transfer:DescribeCertificate` |
| `DescribeConnector` | not listed | `transfer:DescribeConnector` |
| `DescribeExecution` | not listed | `transfer:DescribeExecution` |
| `DescribeHostKey` | not listed | `transfer:DescribeHostKey` |
| `DescribeProfile` | not listed | `transfer:DescribeProfile` |
| `DescribeSecurityPolicy` | not listed | `transfer:DescribeSecurityPolicy` |
| `DescribeServer` | not listed | `transfer:DescribeServer` |
| `DescribeUser` | not listed | `transfer:DescribeUser` |
| `DescribeWebApp` | not listed | `transfer:DescribeWebApp` |
| `DescribeWebAppCustomization` | not listed | `transfer:DescribeWebAppCustomization` |
| `DescribeWorkflow` | not listed | `transfer:DescribeWorkflow` |
| `ImportCertificate` | not listed | `transfer:ImportCertificate`, `transfer:TagResource` |
| `ImportHostKey` | not listed | `transfer:ImportHostKey`, `transfer:TagResource` |
| `ImportSshPublicKey` | not listed | `transfer:ImportSshPublicKey` |
| `ListAccesses` | not listed | `transfer:ListAccesses` |
| `ListAgreements` | not listed | `transfer:ListAgreements` |
| `ListCertificates` | not listed | `transfer:ListCertificates` |
| `ListConnectors` | not listed | `transfer:ListConnectors` |
| `ListExecutions` | not listed | `transfer:ListExecutions` |
| `ListFileTransferResults` | not listed | `transfer:ListFileTransferResults` |
| `ListHostKeys` | not listed | `transfer:ListHostKeys` |
| `ListProfiles` | not listed | `transfer:ListProfiles` |
| `ListSecurityPolicies` | not listed | `transfer:ListSecurityPolicies` |
| `ListServers` | not listed | `transfer:ListServers` |
| `ListTagsForResource` | not listed | `transfer:ListTagsForResource` |
| `ListUsers` | not listed | `transfer:ListUsers` |
| `ListWebApps` | not listed | `transfer:ListWebApps` |
| `ListWorkflows` | not listed | `transfer:ListWorkflows` |
| `SendWorkflowStepState` | not listed | `transfer:SendWorkflowStepState` |
| `StartDirectoryListing` | not listed | `transfer:StartDirectoryListing` |
| `StartFileTransfer` | not listed | `transfer:StartFileTransfer` |
| `StartRemoteDelete` | not listed | `transfer:StartRemoteDelete` |
| `StartRemoteMove` | not listed | `transfer:StartRemoteMove` |
| `StartServer` | not listed | `transfer:StartServer` |
| `StopServer` | not listed | `transfer:StopServer` |
| `TagResource` | not listed | `transfer:TagResource` |
| `TestConnection` | not listed | `transfer:TestConnection` |
| `TestIdentityProvider` | not listed | `transfer:TestIdentityProvider` |
| `UntagResource` | not listed | `transfer:UntagResource` |
| `UpdateAccess` | not listed | `transfer:UpdateAccess`, `iam:PassRole` |
| `UpdateAgreement` | not listed | `transfer:UpdateAgreement`, `iam:PassRole` |
| `UpdateCertificate` | not listed | `transfer:UpdateCertificate` |
| `UpdateConnector` | not listed | `transfer:UpdateConnector`, `iam:PassRole` |
| `UpdateHostKey` | not listed | `transfer:ExportHostKey`, `transfer:UpdateHostKey` |
| `UpdateProfile` | not listed | `transfer:UpdateProfile` |
| `UpdateServer` | not listed | `transfer:UpdateServer`, `iam:PassRole` |
| `UpdateUser` | not listed | `transfer:UpdateUser`, `iam:PassRole` |
| `UpdateWebApp` | not listed | `transfer:UpdateWebApp`, `iam:PassRole` |
| `UpdateWebAppCustomization` | not listed | `transfer:UpdateWebAppCustomization` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_transfer.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/transfer/latest/userguide/security_iam_tag-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/transfer/latest/userguide/security_iam_tag-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
