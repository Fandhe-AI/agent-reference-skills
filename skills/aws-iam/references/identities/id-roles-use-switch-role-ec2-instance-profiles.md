---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.html
---

# Use instance profiles

## Signature / Usage

Use an instance profile to pass an IAM role to an EC2 instance. For more information, see [IAM roles for Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/iam-roles-for-amazon-ec2.html) in the *Amazon EC2 User Guide*.

### Managing instance profiles (console)

If you use the AWS Management Console to create a role for Amazon EC2, the console automatically creates an instance profile and gives it the same name as the role. When you then use the Amazon EC2 console to launch an instance with an IAM role, you can select a role to associate with the instance. In the console, the list that's displayed is actually a list of instance profile names. The console does not create an instance profile for a role that is not associated with Amazon EC2.

You can use the AWS Management Console to delete IAM roles and instance profiles for Amazon EC2 if the role and the instance profile have the same name. To learn more about deleting instance profiles, see [Delete roles or instance profiles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_manage_delete.html).

> [!NOTE]
> To update permissions for an instance, replace its instance profile. We do not recommend removing a role from an instance profile, because there is a delay of up to one hour before this change takes effect.

### Managing instance profiles (AWS CLI or AWS API)

If you manage your roles from the AWS CLI or the AWS API, you create roles and instance profiles as separate actions. Because roles and instance profiles can have different names, you must know the names of your instance profiles as well as the names of roles they contain. That way you can choose the correct instance profile when you launch an EC2 instance. 

You can attach tags to your IAM resources, including instance profiles, to identify, organize, and control access to them. You can tag instance profiles only when you use the AWS CLI or AWS API. 

> [!NOTE]
> An instance profile can contain only one IAM role, although a role can be included in multiple instance profiles. This limit of one role per instance profile cannot be increased. You can remove the existing role and then add a different role to an instance profile. You must then wait for the change to appear across all of AWS because of [eventual consistency](https://en.wikipedia.org/wiki/Eventual_consistency). To force the change, you must [disassociate the instance profile](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DisassociateIamInstanceProfile.html) and then [associate the instance profile](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_AssociateIamInstanceProfile.html), or you can stop your instance and then restart it.

#### Managing instance profiles (AWS CLI)

You can use the following AWS CLI commands to work with instance profiles in an AWS account. 
- Create an instance profile: [`aws iam create-instance-profile`](https://docs.aws.amazon.com/cli/latest/reference/iam/create-instance-profile.html)
- Tag an instance profile: [`aws iam tag-instance-profile`](https://docs.aws.amazon.com/cli/latest/reference/iam/tag-instance-profile.html)
- List tags for an instance profile: [`aws iam list-instance-profile-tags`](https://docs.aws.amazon.com/cli/latest/reference/iam/list-instance-profile-tags.html)
- Untag an instance profile: [`aws iam untag-instance-profile`](https://docs.aws.amazon.com/cli/latest/reference/iam/untag-instance-profile.html)
- Add a role to an instance profile: [`aws iam add-role-to-instance-profile`](https://docs.aws.amazon.com/cli/latest/reference/iam/add-role-to-instance-profile.html) 
- List instance profiles: [`aws iam list-instance-profiles`](https://docs.aws.amazon.com/cli/latest/reference/iam/list-instance-profiles.html), [`aws iam list-instance-profiles-for-role`](https://docs.aws.amazon.com/cli/latest/reference/iam/list-instance-profiles-for-role.html) 
- Get information about an instance profile: [`aws iam get-instance-profile`](https://docs.aws.amazon.com/cli/latest/reference/iam/get-instance-profile.html) 
- Remove a role from an instance profile: [`aws iam remove-role-from-instance-profile`](https://docs.aws.amazon.com/cli/latest/reference/iam/remove-role-from-instance-profile.html)
- Delete an instance profile: [`aws iam delete-instance-profile`](https://docs.aws.amazon.com/cli/latest/reference/iam/delete-instance-profile.html) 

You can also attach a role to an already running EC2 instance by using the following commands. For more information, see [IAM Roles for Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/iam-roles-for-amazon-ec2.html#attach-iam-role).
- Attach an instance profile with a role to a stopped or running EC2 instance: [`aws ec2 associate-iam-instance-profile`](https://docs.aws.amazon.com/cli/latest/reference/ec2/associate-iam-instance-profile.html) 
- Get information about an instance profile attached to an EC2 instance: [`aws ec2 describe-iam-instance-profile-associations`](https://docs.aws.amazon.com/cli/latest/reference/ec2/describe-iam-instance-profile-associations.html) 
- Detach an instance profile with a role from a stopped or running EC2 instance: [`aws ec2 disassociate-iam-instance-profile`](https://docs.aws.amazon.com/cli/latest/reference/ec2/disassociate-iam-instance-profile.html) 

#### Managing instance profiles (AWS API)

You can call the following AWS API operations to work with instance profiles in an AWS account.
- Create an instance profile: [`CreateInstanceProfile`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateInstanceProfile.html) 
- Tag an instance profile: [`TagInstanceProfile`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_TagInstanceProfile.html) 
- List tags on an instance profile: [`ListInstanceProfileTags`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListInstanceProfileTags.html) 
- Untag an instance profile: [`UntagInstanceProfile`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UntagInstanceProfile.html) 
- Add a role to an instance profile: [`AddRoleToInstanceProfile`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_AddRoleToInstanceProfile.html) 
- List instance profiles: [`ListInstanceProfiles`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListInstanceProfiles.html), [`ListInstanceProfilesForRole`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListInstanceProfilesForRole.html) 
- Get information about an instance profile: [`GetInstanceProfile`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetInstanceProfile.html) 
- Remove a role from an instance profile: [`RemoveRoleFromInstanceProfile`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_RemoveRoleFromInstanceProfile.html) 
- Delete an instance profile: [`DeleteInstanceProfile`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteInstanceProfile.html) 

You can also attach a role to an already running EC2 instance by calling the following operations. For more information, see [IAM Roles for Amazon EC2](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/iam-roles-for-amazon-ec2.html#attach-iam-role).
- Attach an instance profile with a role to a stopped or running EC2 instance: [`AssociateIamInstanceProfile`](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_AssociateIamInstanceProfile.html) 
- Get information about an instance profile attached to an EC2 instance: [`DescribeIamInstanceProfileAssociations`](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeIamInstanceProfileAssociations.html) 
- Detach an instance profile with a role from a stopped or running EC2 instance: [`DisassociateIamInstanceProfile`](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DisassociateIamInstanceProfile.html) 

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "abcdTrustPolicy",
            "Effect": "Allow",
            "Action": "sts:AssumeRole",
            "Principal": {"Service": "ec2.amazonaws.com"}
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2_instance-profiles.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Corrected from the official docs: the source says "API_TagInstanceProfile.html"; in the links for `ListInstanceProfileTags` and `UntagInstanceProfile`, the IAM API Reference (https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListInstanceProfileTags.html and https://docs.aws.amazon.com/IAM/latest/APIReference/API_UntagInstanceProfile.html, retrieved 2026-12-03) has a page for each operation, so the links point to those pages.
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed; the page covers instance profiles that pass an IAM role to an EC2 instance, and the borrowed fence is the trust policy of the instance profile role (EC2 as the service principal) from the related EC2 role page.

## Related

- [identities](./README.md)
- [Use an IAM role to grant permissions to applications running on Amazon EC2 instances](./id-roles-use-switch-role-ec2.md)
- [Switch to an IAM role (AWS CLI)](./id-roles-use-switch-role-cli.md)
