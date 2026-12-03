---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_update-service-linked-role.html
---

# Update a service-linked role

## Signature / Usage

The method that you use to edit a service-linked role depends on the service. Some services might allow you to edit the permissions for a service-linked role from the service console, API, or CLI. However, after you create a service-linked role, you cannot change the name of the role because various entities might reference the role. You can edit the description of any role from the IAM console, API, or CLI.

For information about which services support using service-linked roles, see [AWS services that work with IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_aws-services-that-work-with-iam.html) and look for the services that have **Yes** in the **Service-Linked Role** column. To learn whether the service supports editing the service-linked role, choose the **Yes** link to view the service-linked role documentation for that service.

### Editing a service-linked role description (console)

You can use the IAM console to edit the description of a service-linked role.

**To edit the description of a service-linked role (console)**

1. In the navigation pane of the IAM console, choose **Roles**.

1. Choose the name of the role to modify.

1. To the far right of **Role description**, choose **Edit**. 

1. Enter a new description in the box and choose **Save**.

### Editing a service-linked role description (AWS CLI)

You can use IAM commands from the AWS CLI to edit the description of a service-linked role.

**To change the description of a service-linked role (AWS CLI)**

1. (Optional) To view the current description for a role, run the following commands:

   Adapted (not in the official docs): the subcommand is plain text; the source rendered it as a Markdown link.

   ```
   aws iam get-role --role-name {{ROLE-NAME}}
   ```

   Use the role name, not the ARN, to refer to roles with the CLI commands. For example, if a role has the following ARN: `arn:aws:iam::123456789012:role/myrole`, you refer to the role as **myrole**.

1. To update a service-linked role's description, run the following command:

   Adapted (not in the official docs): the subcommand is plain text; the source rendered it as a Markdown link. The description placeholder is quoted so that a description containing spaces is passed as one argument (for example `--description "My role description"`; in PowerShell and cmd.exe also use double quotes).

   ```
   aws iam update-role --role-name {{ROLE-NAME}} --description "{{OPTIONAL-DESCRIPTION}}"
   ```

### Editing a service-linked role description (AWS API)

You can use the AWS API to edit the description of a service-linked role.

**To change the description of a service-linked role (AWS API)**

1. (Optional) To view the current description for a role, call the following operation, and specify the name of the role:

   AWS API: [GetRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_GetRole.html) 

1. To update a role's description, call the following operation, and specify the name (and optional description) of the role: 

   AWS API: [UpdateRole](https://docs.aws.amazon.com/IAM/latest/APIReference/API_UpdateRole.html) 

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_update-service-linked-role.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_update-service-linked-role.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Adapted (not in the official docs): the source says "Yes **in"; changed only the spacing next to the emphasis or list marker (markdownlint MD037 / list syntax); the wording is unchanged.
- Adapted (not in the official docs): the `--description` placeholder in the `update-role` fence is quoted (`"{{OPTIONAL-DESCRIPTION}}"`) so that a description with spaces is passed as one argument.
- Caution: in the source the `aws iam` command in the code block contains a rendered link (`[update-role](https://docs.aws.amazon.com/cli/latest/reference/iam/update-role.html)`) in place of the plain subcommand name; the fences use the plain subcommand names `get-role` / `update-role` (Adapted from the official docs).

## Related

- [identities](./README.md)
