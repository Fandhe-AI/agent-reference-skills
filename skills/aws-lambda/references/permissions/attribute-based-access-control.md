---
source: https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control.html
---

# Using attribute-based access control in Lambda

## Signature / Usage

With [attribute-based access control (ABAC)](https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_attribute-based-access-control.html), you can use tags to control access to your Lambda resources. You can attach tags to certain Lambda resources, attach them to certain API requests, or attach them to the AWS Identity and Access Management (IAM) principal making the request. For more information about how AWS grants attribute-based access, see [Controlling access to AWS resources using tags](https://docs.aws.amazon.com/IAM/latest/UserGuide/access_tags.html) in the *IAM User Guide*.

You can use ABAC to [grant least privilege](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html#grant-least-privilege) without specifying an Amazon Resource Name (ARN) or ARN pattern in the IAM policy. Instead, you can specify a tag in the [condition element](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition.html) of an IAM policy to control access. Scaling is easier with ABAC because you don't have to update your IAM policies when you create new resources. Instead, add tags to the new resources to control access.

In Lambda, tags work on the following resources:
- Functions–For more information on tagging functions see, [Using tags on Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/configuration-tags.html).
- Code signing configurations–For more information on tagging code signing configurations, see [Using tags on code signing configurations](https://docs.aws.amazon.com/lambda/latest/dg/tags-csc.html).
- Event source mappings–For more information on tagging event source mappings, see [Using tags on event source mappings](https://docs.aws.amazon.com/lambda/latest/dg/tags-esm.html).
- Layers–You apply tags to the layer. You can't tag a layer version. When a policy has a tag condition, Lambda checks the tags on the layer for actions on the layer and on each of its layer versions. For tag-based policies to work as you intend, create the layer first. For more information about tagging layers and using tags to control access to layers and layer versions, see [Using tags to control access to layers](https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html#layers-permissions-tags).

You can use the following condition keys to write IAM policy rules based on tags:
- [aws:ResourceTag/tag-key](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-resourcetag): Control access based on the tags that are attached to a Lambda resource.
- [aws:RequestTag/tag-key](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-requesttag): Require tags to be present in a request, such as when creating a new function.
- [aws:PrincipalTag/tag-key](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-principaltag): Control what the IAM principal (the person making the request) is allowed to do based on the tags that are attached to their IAM [user](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags_users.html) or [role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags_roles.html).
- [aws:TagKeys](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-tagkeys): Control whether specific tag keys can be used in a request.

 You can only specify conditions for actions that support them. For a list of conditions supported by each Lambda action, see [Actions, resources, and condition keys for AWS Lambda](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awslambda.html) in the Service Authorization Reference. For **aws:ResourceTag/tag-key** support, refer to "Resource types defined by AWS Lambda." For **aws:RequestTag/tag-key** and **aws:TagKeys** support, refer to "Actions defined by AWS Lambda."

**Topics**
- [Secure your functions by tag](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.html)

Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.html

```json
{
    "Version":"2012-10-17",
    "Statement": [
      {
        "Effect": "Allow",
        "Action": [
          "lambda:InvokeFunction",
          "lambda:GetFunction"
        ],
        "Resource": "arn:aws:lambda:*:*:function:*",
        "Condition": {
          "StringEquals": {
            "aws:ResourceTag/{{project}}": "${aws:PrincipalTag/{{project}}}"
          }
        }
      }
    ]
  }
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control.md; retrieved 2026-12-23; guide Document history latest entry 2026-12-17)
- Snippet taken from https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control-example.html (retrieved 2026-12-02): an IAM policy that uses the `aws:ResourceTag` condition key, the mechanism of attribute-based access control.
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.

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
- [permissions-layer-cross-account](./permissions-layer-cross-account.md)
- [attribute-based-access-control-example](./attribute-based-access-control-example.md)
- [lambda-api-permissions-ref](./lambda-api-permissions-ref.md)
