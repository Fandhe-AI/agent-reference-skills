---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_identity-sync.html
---

# AWS Identity Sync IAM actions, resources and condition keys (`identity-sync`)

## Signature / Usage

Use `identity-sync:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `identity-sync` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/singlesignon/latest/userguide/using-service-linked-roles.html (lines 63-220 of its Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/using-service-linked-roles.md, retrieved 2026-12-24, verbatim: the permissions policy of a service-linked role from the service's own documentation):

```json
{
   "Version":"2012-10-17",
   "Statement":[
      {
         "Sid":"IAMRoleProvisioningActions",
         "Effect":"Allow",
         "Action":[
            "iam:AttachRolePolicy",
            "iam:CreateRole",
            "iam:DeleteRolePermissionsBoundary",
            "iam:PutRolePermissionsBoundary",
            "iam:PutRolePolicy",
            "iam:UpdateRole",
            "iam:UpdateRoleDescription",
            "iam:UpdateAssumeRolePolicy"
         ],
         "Resource":[
            "arn:aws:iam::*:role/aws-reserved/sso.amazonaws.com/*"
         ],
         "Condition":{
            "StringNotEquals":{
               "aws:PrincipalOrgMasterAccountId":"${aws:PrincipalAccount}"
            }
         }
      },
      {
         "Sid":"IAMRoleReadActions",
         "Effect":"Allow",
         "Action":[
            "iam:GetRole",
            "iam:ListRoles"
         ],
         "Resource":[
            "*"
         ]
      },
      {
         "Sid":"IAMRoleCleanupActions",
         "Effect":"Allow",
         "Action":[
            "iam:DeleteRole",
            "iam:DeleteRolePolicy",
            "iam:DetachRolePolicy",
            "iam:ListRolePolicies",
            "iam:ListAttachedRolePolicies"
         ],
         "Resource":[
            "arn:aws:iam::*:role/aws-reserved/sso.amazonaws.com/*"
         ]
      },
      {
         "Sid":"IAMSLRCleanupActions",
         "Effect":"Allow",
         "Action":[
            "iam:DeleteServiceLinkedRole",
            "iam:GetServiceLinkedRoleDeletionStatus",
            "iam:DeleteRole",
            "iam:GetRole"
         ],
         "Resource":[
            "arn:aws:iam::*:role/aws-service-role/sso.amazonaws.com/AWSServiceRoleForSSO"
         ]
      },
      {
        "Sid": "IAMSAMLProviderCreationAction",
        "Effect": "Allow",
        "Action": [
          "iam:CreateSAMLProvider"
      ],
      "Resource": [
         "arn:aws:iam::*:saml-provider/AWSSSO_*"
       ],
      "Condition": {
         "StringNotEquals": {
            "aws:PrincipalOrgMasterAccountId": "${aws:PrincipalAccount}"
          }
        }
      },
      {
        "Sid": "IAMSAMLProviderUpdateAction",
        "Effect": "Allow",
        "Action": [
          "iam:UpdateSAMLProvider"
        ],
        "Resource": [
           "arn:aws:iam::*:saml-provider/AWSSSO_*"
        ]
      }, 
      {
         "Sid":"IAMSAMLProviderCleanupActions",
         "Effect":"Allow",
         "Action":[
            "iam:DeleteSAMLProvider",
            "iam:GetSAMLProvider"
         ],
         "Resource":[
            "arn:aws:iam::*:saml-provider/AWSSSO_*"
         ]
      },
      {
         "Effect":"Allow",
         "Action":[
            "organizations:DescribeAccount",
            "organizations:DescribeOrganization",
            "organizations:ListAccounts",
            "organizations:ListAWSServiceAccessForOrganization",
            "organizations:ListDelegatedAdministrators"
         ],
         "Resource":[
            "*"
         ]
      },
      {
         "Sid":"AllowUnauthAppForDirectory",
         "Effect":"Allow",
         "Action":[
            "ds:UnauthorizeApplication"
         ],
         "Resource":[
            "*"
         ]
      },
      {
         "Sid":"AllowDescribeForDirectory",
         "Effect":"Allow",
         "Action":[
            "ds:DescribeDirectories",
            "ds:DescribeTrusts"
         ],
         "Resource":[
            "*"
         ]
      },
      {
         "Sid":"AllowDescribeAndListOperationsOnIdentitySource",
         "Effect":"Allow",
         "Action":[
            "identitystore:DescribeUser",
            "identitystore:DescribeGroup",
            "identitystore:ListGroups",
            "identitystore:ListUsers"
         ],
         "Resource":[
            "*"
         ]
      },
      {
         "Sid":"AllowDeleteSyncProfile",
         "Effect":"Allow",
         "Action":[
            "identity-sync:DeleteSyncProfile"
         ],
         "Resource":[
            "arn:aws:identity-sync:*:*:profile/*"
         ]
      }
   ]    
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `identity-sync:CreateSyncFilter` | Grants permission to create a sync filter on the sync profile | Write | SyncProfileResource\* | not listed |
| `identity-sync:CreateSyncProfile` | Grants permission to create a sync profile for the identity source | Write | not listed | not listed |
| `identity-sync:CreateSyncTarget` | Grants permission to create a sync target for the identity source | Write | SyncProfileResource\* | not listed |
| `identity-sync:DeleteSyncFilter` | Grants permission to delete a sync filter from the sync profile | Write | SyncProfileResource\* | not listed |
| `identity-sync:DeleteSyncProfile` | Grants permission to delete a sync profile from the source | Write | SyncProfileResource\* | not listed |
| `identity-sync:DeleteSyncTarget` | Grants permission to delete a sync target from the source | Write | SyncProfileResource\*, SyncTargetResource\* | not listed |
| `identity-sync:GetSyncProfile` | Grants permission to retrieve a sync profile by using a sync profile name | Read | SyncProfileResource\* | not listed |
| `identity-sync:GetSyncTarget` | Grants permission to retrieve a sync target from the sync profile | Read | SyncProfileResource\*, SyncTargetResource\* | not listed |
| `identity-sync:ListSyncFilters` | Grants permission to list the sync filters from the sync profile | List | SyncProfileResource\* | not listed |
| `identity-sync:StartSync` | Grants permission to start a sync process or to resume a sync process that was previously paused | Write | SyncProfileResource\* | not listed |
| `identity-sync:StopSync` | Grants permission to stop any planned sync process in the sync schedule from starting | Write | SyncProfileResource\* | not listed |
| `identity-sync:UpdateSyncTarget` | Grants permission to update a sync target on the sync profile | Write | SyncProfileResource\*, SyncTargetResource\* | not listed |
| `identity-sync:AllowVendedLogDeliveryForResource` | Grants permission to configure vended log delivery for a Sync Profile | Permissions management, Write | SyncProfileResource\* | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `SyncProfileResource` | `arn:${Partition}:identity-sync:${Region}:${Account}:profile/${SyncProfileName}` | not listed |
| `SyncTargetResource` | `arn:${Partition}:identity-sync:${Region}:${Account}:target/${SyncProfileName}/${SyncTargetName}` | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_identity-sync.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/singlesignon/latest/userguide/using-service-linked-roles.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/singlesignon/latest/userguide/using-service-linked-roles.md). The policy example in Signature / Usage (the permissions policy of a service-linked role) is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
