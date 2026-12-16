---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_signer.html
---

# AWS Signer IAM actions, resources and condition keys (`signer`)

## Signature / Usage

Use `signer:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `signer` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/signer/latest/developerguide/authen-inlinepolicies.html (lines 39-54 of its Markdown twin https://docs.aws.amazon.com/signer/latest/developerguide/authen-inlinepolicies.md, retrieved 2026-12-17, verbatim: a policy example from the service's own documentation):

```json
{
   "Version":"2012-10-17",
   "Statement":[
      {
         "Effect":"Allow",
         "Action":[
            "signer:GetSigningProfile",
            "signer:ListSigningProfiles",
            "signer:StartSigningJob",
            "signer:DescribeSigningJob",
            "signer:ListSigningJobs"
         ],
         "Resource":"*"
      }
   ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `signer:AddProfilePermission` | Grants permission to add cross-account permissions to a Signing Profile | Permissions management, Write | signing-profile\* | `aws:ResourceTag/${TagKey}` |
| `signer:CancelSigningProfile` | Grants permission to change the state of a Signing Profile to CANCELED | Write | signing-profile\* | `aws:ResourceTag/${TagKey}`, `signer:ProfileVersion` |
| `signer:DescribeSigningJob` | Grants permission to return information about a specific Signing Job | Read | signing-job\* | not listed |
| `signer:GetRevocationStatus` | Grants permission to query revocation info of signing resources | Read | signing-job\*, signing-profile\* | `aws:ResourceTag/${TagKey}` |
| `signer:GetSigningPlatform` | Grants permission to return information about a specific Signing Platform | Read | not listed | not listed |
| `signer:GetSigningProfile` | Grants permission to return information about a specific Signing Profile | Read | signing-profile\* | `aws:ResourceTag/${TagKey}`, `signer:ProfileVersion` |
| `signer:ListProfilePermissions` | Grants permission to list the cross-account permissions associated with a Signing Profile | Read | signing-profile\* | `aws:ResourceTag/${TagKey}` |
| `signer:ListSigningJobs` | Grants permission to list all Signing Jobs in your account | List | not listed | not listed |
| `signer:ListSigningPlatforms` | Grants permission to list all available Signing Platforms | List | not listed | not listed |
| `signer:ListSigningProfiles` | Grants permission to list all Signing Profiles in your account | List | not listed | not listed |
| `signer:ListTagsForResource` | Grants permission to list the tags associated with a Signing Profile | Read | signing-profile\* | `aws:ResourceTag/${TagKey}` |
| `signer:PutSigningProfile` | Grants permission to create a new Signing Profile | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `signer:RemoveProfilePermission` | Grants permission to remove cross-account permissions from a Signing Profile | Permissions management, Write | signing-profile\* | `aws:ResourceTag/${TagKey}` |
| `signer:RevokeSignature` | Grants permission to change the state of a Signing Job to REVOKED | Write | signing-job\* | `signer:ProfileVersion` |
| `signer:RevokeSigningProfile` | Grants permission to change the state of a Signing Profile to REVOKED | Write | signing-profile\* | `aws:ResourceTag/${TagKey}`, `signer:ProfileVersion` |
| `signer:SignPayload` | Grants permission to initiate a Signing Job on the provided payload | Write | signing-profile\* | `aws:ResourceTag/${TagKey}`, `signer:ProfileVersion` |
| `signer:StartSigningJob` | Grants permission to initiate a Signing Job on the provided code | Write | signing-profile\* | `aws:ResourceTag/${TagKey}`, `signer:ProfileVersion` |
| `signer:TagResource` | Grants permission to add one or more tags to a Signing Profile | Tagging, Write | signing-profile\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `signer:UntagResource` | Grants permission to remove one or more tags from a Signing Profile | Tagging, Write | signing-profile\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `signing-job` | `arn:${Partition}:signer:${Region}:${Account}:/signing-jobs/${JobId}` | not listed |
| `signing-profile` | `arn:${Partition}:signer:${Region}:${Account}:/signing-profiles/${ProfileName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by allowed set of values for each of the tags | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag-value associated with the resource | String |
| `aws:TagKeys` | Filters access by presence of mandatory tags in the request | ArrayOfString |
| `signer:ProfileVersion` | Filters access by version of the Signing Profile | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddProfilePermission` | `signer` | `signer:AddProfilePermission` |
| `CancelSigningProfile` | `signer` | `signer:CancelSigningProfile` |
| `DescribeSigningJob` | `signer` | `signer:DescribeSigningJob` |
| `GetRevocationStatus` | `signer` | `signer:GetRevocationStatus` |
| `GetSigningPlatform` | `signer` | `signer:GetSigningPlatform` |
| `GetSigningProfile` | `signer` | `signer:GetSigningProfile` |
| `ListProfilePermissions` | `signer` | `signer:ListProfilePermissions` |
| `ListSigningJobs` | `signer` | `signer:ListSigningJobs` |
| `ListSigningPlatforms` | `signer` | `signer:ListSigningPlatforms` |
| `ListSigningProfiles` | `signer` | `signer:ListSigningProfiles` |
| `ListTagsForResource` | `signer` | `signer:ListTagsForResource` |
| `PutSigningProfile` | `signer` | `signer:PutSigningProfile`, `signer:TagResource` |
| `RemoveProfilePermission` | `signer` | `signer:RemoveProfilePermission` |
| `RevokeSignature` | `signer` | `signer:RevokeSignature` |
| `RevokeSigningProfile` | `signer` | `signer:RevokeSigningProfile` |
| `SignPayload` | `signer` | `signer:SignPayload` |
| `StartSigningJob` | `signer` | `signer:StartSigningJob` |
| `TagResource` | `signer` | `signer:TagResource` |
| `UntagResource` | `signer` | `signer:UntagResource` |
| `GetRevocationStatus` | `signer-data` | `signer:GetRevocationStatus` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_signer.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/signer/latest/developerguide/authen-inlinepolicies.html (retrieved 2026-12-17 as the Markdown twin https://docs.aws.amazon.com/signer/latest/developerguide/authen-inlinepolicies.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
