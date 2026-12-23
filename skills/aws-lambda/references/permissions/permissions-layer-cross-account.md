---
source: https://docs.aws.amazon.com/lambda/latest/dg/permissions-layer-cross-account.html
---

# Granting Lambda layer access to other accounts

## Signature / Usage

To share a layer version with another AWS account, add a cross-account permissions statement to the [resource-based policy](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html) of the layer version. Run the `add-layer-version-permission` command and specify the account ID as the `principal`. For the command syntax, see [add-layer-version-permission](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/lambda/add-layer-version-permission.html) in the *AWS CLI Command Reference*. In each statement, you can grant permission to a single account, all accounts, or an organization in [AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_introduction.html).

The following example grants account 111122223333 access to version 2 of the `bash-runtime` layer.

```
aws lambda add-layer-version-permission \
  --layer-name bash-runtime \
  --version-number 2 \
  --statement-id xaccount \
  --action lambda:GetLayerVersion \
  --principal 111122223333 \
  --output text
```

You should see output similar to the following:

```
{"Sid":"xaccount","Effect":"Allow","Principal":{"AWS":"arn:aws:iam::111122223333:root"},"Action":"lambda:GetLayerVersion","Resource":"arn:aws:lambda:us-east-1:123456789012:layer:bash-runtime:2"}
```

Permissions apply only to a single layer version. Repeat the process each time that you create a new layer version.

To grant permission to all accounts in an [AWS Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_introduction.html) organization, use the `organization-id` option. The following example grants all accounts in organization `o-t194hfs8cz` permission to use version 3 of `my-layer`.

```
aws lambda add-layer-version-permission \
  --layer-name my-layer \
  --version-number 3 \
  --statement-id engineering-org \
  --principal '*' \
  --action lambda:GetLayerVersion \
  --organization-id o-t194hfs8cz \
  --output text
```

You should see the following output:

```
{"Sid":"engineering-org","Effect":"Allow","Principal":"*","Action":"lambda:GetLayerVersion","Resource":"arn:aws:lambda:us-east-2:123456789012:layer:my-layer:3","Condition":{"StringEquals":{"aws:PrincipalOrgID":"o-t194hfs8cz"}}}"
```

To grant permission to multiple accounts or organizations, you must add multiple statements.

For more information about publisher and consumer permissions for layers, see [Controlling access to Lambda layers](https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/permissions-layer-cross-account.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/permissions-layer-cross-account.md; retrieved 2026-12-23; guide Document history latest entry 2026-12-17)
- The example uses `"Principal": "*"` (restricted by an organization condition) as in the source; it is intentionally broad / public and must be narrowed to the principals you intend for real use.

## Related

- [permissions](./README.md)
- [lambda-intro-execution-role](./lambda-intro-execution-role.md)
- [permissions-executionrole-update](./permissions-executionrole-update.md)
- [permissions-managed-policies](./permissions-managed-policies.md)
- [permissions-source-function-arn](./permissions-source-function-arn.md)
- [permissions-user-function](./permissions-user-function.md)
- [permissions-user-layer](./permissions-user-layer.md)
- [access-control-resource-based](./access-control-resource-based.md)
- [permissions-function-services](./permissions-function-services.md)
- [permissions-function-organization](./permissions-function-organization.md)
- [permissions-function-cross-account](./permissions-function-cross-account.md)
- [attribute-based-access-control](./attribute-based-access-control.md)
- [attribute-based-access-control-example](./attribute-based-access-control-example.md)
- [lambda-api-permissions-ref](./lambda-api-permissions-ref.md)
