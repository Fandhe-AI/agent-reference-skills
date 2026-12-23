---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_credentialbroker.html
---

# AWS IAM CredentialBroker IAM actions, resources and condition keys (`credentialbroker`)

## Signature / Usage

Use `credentialbroker:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `credentialbroker` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker-permissions.html (lines 30-40 of its Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker-permissions.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "CredentialBrokerClientCredentials",
            "Effect": "Allow",
            "Action": "credentialbroker:GetOAuthToken",
            "Resource": "arn:aws:credentialbroker:us-east-1:111122223333:credentialproviderpool/pool-abc123/credentialprovider/provider-def456"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `credentialbroker:Authorize` | Grants permission to start the browser authorization step of an interactive consent flow | Write | not listed | not listed |
| `credentialbroker:Callback` | Grants permission to receive the authorization server callback for an interactive consent flow | Write | not listed | not listed |
| `credentialbroker:CompleteOAuthSessionBinding` | Grants permission to complete the session binding for a consent session | Write | credentialprovider\* | `aws:ResourceTag/${TagKey}` |
| `credentialbroker:CreateCredentialProvider` | Grants permission to create a credential provider under a parent credential provider pool | Write | credentialprovider\*, credentialproviderpool\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `credentialbroker:CreateCredentialProviderPool` | Grants permission to create a credential provider pool | Write | credentialproviderpool\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `credentialbroker:DeleteCredentialProvider` | Grants permission to delete a credential provider | Write | credentialprovider\*, credentialproviderpool\* | `aws:ResourceTag/${TagKey}` |
| `credentialbroker:DeleteCredentialProviderPool` | Grants permission to delete a credential provider pool | Write | credentialproviderpool\* | `aws:ResourceTag/${TagKey}` |
| `credentialbroker:GetApiKey` | Grants permission to retrieve the API key held by an API key credential provider | Read | credentialprovider\* | `aws:ResourceTag/${TagKey}` |
| `credentialbroker:GetCredentialProvider` | Grants permission to get details of a credential provider | Read | credentialprovider\*, credentialproviderpool\* | `aws:ResourceTag/${TagKey}` |
| `credentialbroker:GetCredentialProviderPool` | Grants permission to get details of a credential provider pool | Read | credentialproviderpool\* | `aws:ResourceTag/${TagKey}` |
| `credentialbroker:GetOAuthToken` | Grants permission to retrieve an OAuth access token from a credential provider | Write | credentialprovider\* | `aws:ResourceTag/${TagKey}` |
| `credentialbroker:ListCredentialProviderPools` | Grants permission to list credential provider pools | List | not listed | not listed |
| `credentialbroker:ListCredentialProviders` | Grants permission to list the credential providers in a credential provider pool | List | credentialproviderpool\* | `aws:ResourceTag/${TagKey}` |
| `credentialbroker:ListTagsForResource` | Grants permission to list the tags attached to a credential provider pool or a credential provider | Read | credentialprovider, credentialproviderpool | `aws:ResourceTag/${TagKey}` |
| `credentialbroker:StartOAuthSession` | Grants permission to start a consent session for a credential provider | Write | credentialprovider\* | `aws:ResourceTag/${TagKey}` |
| `credentialbroker:TagResource` | Grants permission to add or replace tags on a credential provider pool or a credential provider | Tagging, Write | credentialprovider, credentialproviderpool | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `credentialbroker:UntagResource` | Grants permission to remove tags from a credential provider pool or a credential provider | Tagging, Write | credentialprovider, credentialproviderpool | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `credentialbroker:UpdateCredentialProvider` | Grants permission to update a credential provider | Write | credentialprovider\*, credentialproviderpool\* | `aws:ResourceTag/${TagKey}` |
| `credentialbroker:UpdateCredentialProviderPool` | Grants permission to update a credential provider pool | Write | credentialproviderpool\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `credentialprovider` | `arn:${Partition}:credentialbroker:${Region}:${Account}:credentialproviderpool/${CredentialProviderPoolId}/credentialprovider/${CredentialProviderId}` | `aws:ResourceTag/${TagKey}` |
| `credentialproviderpool` | `arn:${Partition}:credentialbroker:${Region}:${Account}:credentialproviderpool/${CredentialProviderPoolId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag's key and value in a request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys in a request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CompleteOAuthSessionBinding` | `credentialbroker` | `credentialbroker:CompleteOAuthSessionBinding` |
| `GetApiKey` | `credentialbroker` | `credentialbroker:GetApiKey` |
| `GetOAuthToken` | `credentialbroker` | `credentialbroker:GetOAuthToken` |
| `StartOAuthSession` | `credentialbroker` | `credentialbroker:StartOAuthSession` |
| `CreateCredentialProvider` | `credentialbroker-control` | `credentialbroker:CreateCredentialProvider`, `credentialbroker:TagResource` |
| `CreateCredentialProviderPool` | `credentialbroker-control` | `credentialbroker:CreateCredentialProviderPool`, `credentialbroker:TagResource` |
| `DeleteCredentialProvider` | `credentialbroker-control` | `credentialbroker:DeleteCredentialProvider` |
| `DeleteCredentialProviderPool` | `credentialbroker-control` | `credentialbroker:DeleteCredentialProviderPool` |
| `GetCredentialProvider` | `credentialbroker-control` | `credentialbroker:GetCredentialProvider` |
| `GetCredentialProviderPool` | `credentialbroker-control` | `credentialbroker:GetCredentialProviderPool` |
| `ListCredentialProviderPools` | `credentialbroker-control` | `credentialbroker:ListCredentialProviderPools` |
| `ListCredentialProviders` | `credentialbroker-control` | `credentialbroker:ListCredentialProviders` |
| `ListTagsForResource` | `credentialbroker-control` | `credentialbroker:ListTagsForResource` |
| `TagResource` | `credentialbroker-control` | `credentialbroker:TagResource` |
| `UntagResource` | `credentialbroker-control` | `credentialbroker:UntagResource` |
| `UpdateCredentialProvider` | `credentialbroker-control` | `credentialbroker:UpdateCredentialProvider` |
| `UpdateCredentialProviderPool` | `credentialbroker-control` | `credentialbroker:UpdateCredentialProviderPool` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_credentialbroker.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker-permissions.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/credential-broker-permissions.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
