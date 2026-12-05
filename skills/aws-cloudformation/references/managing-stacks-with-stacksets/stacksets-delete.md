---
source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-delete.html
---

# Delete CloudFormation StackSets

## Signature / Usage

To delete a StackSet, you must first delete all stacks in the StackSet. For information about how to delete all stacks, see [Delete stacks from StackSets](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stackinstances-delete.html).

### Delete a StackSet (console)

**To delete a StackSet**

1. Sign in to the AWS Management Console and open the CloudFormation console at [https://console.aws.amazon.com/cloudformation](https://console.aws.amazon.com/cloudformation/).

1. On the navigation bar at the top of the screen, choose the AWS Region you created the StackSet in.

1. On the **StackSets** page, select the StackSet.

1. With the StackSet selected, choose **Delete StackSet** from the **Actions** menu.

1. When you are prompted to confirm that you want to delete the StackSet, choose **Delete StackSet**.

### Delete a StackSet (AWS CLI)

> [!NOTE]
> When acting as a delegated administrator, you must include `--call-as DELEGATED_ADMIN` in the command.

**To delete a StackSet**

1. Confirm the StackSet name, then use the following **delete-stack-set** command. The command does not prompt for confirmation.

   ```
   aws cloudformation delete-stack-set --stack-set-name {{my-stackset}}
   ```

1. Verify that the StackSet was deleted by running the **list-stack-sets** command. The results of the list-stack-sets command should show your stack with a status of `DELETED`.

   ```
   aws cloudformation list-stack-sets
   ```

### Delete service roles (optional)

If you no longer need the IAM service roles that CloudFormation requires to perform StackSet operations, we recommend that you delete the roles.

*For self-managed StackSets*, the roles you created. For more information about these roles, see [Grant self-managed permissions](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-prereqs-self-managed.html).

*For service-managed StackSets*, the roles that were automatically created for StackSets have the suffix `CloudFormationStackSetsOrgAdmin` in the organization management account, and `CloudFormationStackSetsOrgMember` in each target account. For more information, see [Service-linked roles](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-orgs-activate-trusted-access.html#stacksets-orgs-service-linked-roles).

**To delete a service role (console)**

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. From the navigation pane, choose **Roles**, and then fill the check box next to the role that you want to delete.

1. In the **Role actions** menu at the top of the page, choose **Delete role**.

1. In the confirmation dialog box, choose **Yes, Delete**. If you are sure, you can proceed with the deletion even if the service last accessed data is still loading.

**To delete a service role (AWS CLI)**
- Confirm the role name, then use the following **delete-role** command. The command does not prompt for confirmation. Use this only for self-managed roles whose attached policies have already been removed; service-linked roles cannot be deleted this way (see below).

  ```
  aws iam delete-role --role-name {{role name}}
  ```

Adapted (not in the official docs): the roles `AWSServiceRoleForCloudFormationStackSetsOrgAdmin` and `AWSServiceRoleForCloudFormationStackSetsOrgMember` created for service-managed StackSets are service-linked roles. `aws iam delete-role` cannot delete them; use `delete-service-linked-role` instead, after trusted access for StackSets is deactivated and no service-managed StackSets remain.

```
aws iam delete-service-linked-role --role-name {{service-linked-role-name}}
```

For more information about deleting roles, see [Delete roles or instance profiles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_manage_delete.html) in the *IAM User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-delete.html (Markdown twin https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacksets-delete.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source says "Use the following **delete-stack-set** command. When you are prompted to confirm, type **y**, and then press **Enter**."; the AWS CLI command reference for delete-stack-set (https://docs.aws.amazon.com/cli/latest/reference/cloudformation/delete-stack-set.html, retrieved 2026-12-04) documents no confirmation prompt or confirmation option for the command.
- Corrected from the official docs: the source says "Use the following **delete-role** command. When you are prompted to confirm, type **y**, and then press **Enter**."; the AWS CLI command reference for iam delete-role (https://docs.aws.amazon.com/cli/latest/reference/iam/delete-role.html, retrieved 2026-12-04) documents no confirmation prompt, and the IAM API Reference for DeleteRole (https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteRole.html, retrieved 2026-12-04) says "you must delete the items attached to the role manually, or the deletion fails" and that service-linked roles are protected ("Only the service that depends on the service-linked role can modify or delete the role on your behalf").
- `delete-stack-set` removes the StackSet; the source requires that you first delete all stacks in the StackSet (see Related). Confirm `--stack-set-name` before running the command.
- `aws iam delete-role` in the service role cleanup deletes the named role without a confirmation prompt; confirm `--role-name` first. For self-managed roles, detach or delete attached policies first. Service-linked roles (OrgAdmin / OrgMember) require `delete-service-linked-role`.

## Related

- [managing-stacks-with-stacksets](./README.md)
- [Delete stacks from CloudFormation StackSets](./stackinstances-delete.md)
- [Prevent failed StackSets deployments using target account gates](./stacksets-account-gating.md)
