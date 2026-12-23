---
source: https://docs.aws.amazon.com/lambda/latest/dg/configuration-tags.html
---

# Using tags on Lambda Event Functions

## Signature / Usage

You can tag functions to organize and manage your resources. Tags are free-form key-value pairs associated with your resources that are supported across AWS services. For more information about use cases for tags, see [Common tagging strategies](https://docs.aws.amazon.com/tag-editor/latest/userguide/best-practices-and-strats.html#tag-strategies) in the *Tagging AWS Resources and Tag Editor Guide*.

Tags apply at the function level, not to versions or aliases. Tags are not part of the version-specific configuration that AWS Lambda creates a snapshot of when you publish a version. You can use the Lambda API to view and update tags. You can also view and update tags while managing a specific function in the Lambda console.

You can also use tags to control access to your functions with attribute-based access control (ABAC). For more information, see [Using attribute-based access control in Lambda](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control.html).

You can also tag layers. For more information about tagging layers, see [Layer tags](https://docs.aws.amazon.com/lambda/latest/dg/layers-resource.html#layers-resource-tags).

### Permissions required for working with tags

To allow an AWS Identity and Access Management (IAM) identity (user, group, or role) to read or set tags on a resource, grant it the corresponding permissions:
- **lambda:ListTags**–When a resource has tags, grant this permission to anyone who needs to call `ListTags` on it. For tagged Event Functions, this permission is also necessary for `GetFunction`.
- **lambda:TagResource**–Grant this permission to anyone who needs to call `TagResource` or perform a tag on create.

Optionally, consider granting the **lambda:UntagResource** permission as well to allow `UntagResource` calls to the resource.

For more information, see [Identity-based IAM policies for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/access-control-identity-based.html).

### Using tags with the Lambda console

You can use the Lambda console to create functions that have tags, add tags to existing functions, and filter functions by tags that you add.

**To add tags when you create a function**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose **Create Event Function**.

1. Choose **Author from scratch** or **Container image**.

1. Under **Basic information**, set up your function. For more information about configuring functions, see [Configuring AWS Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/lambda-functions.html).

1. Expand **Advanced settings**, and then select **Enable tags**.

1. Choose **Add new tag**, and then enter a **Key** and an optional **Value**. To add more tags, repeat this step.

1. Choose **Create Event Function**.

**To add tags to an existing function**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the name of a function.

1. Choose **Configuration**, and then choose **Tags**.

1. Under **Tags**, choose **Manage tags**.

1. Choose **Add new tag**, and then enter a **Key** and an optional **Value**. To add more tags, repeat this step.

1. Choose **Save**.

**To filter functions with tags**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose the search box to see a list of function properties and tag keys.

1. Choose a tag key to see a list of values that are in use in the current AWS Region.

1. Select **Use: "tag-name"** to see all functions tagged with this key, or choose an **Operator** to further filter by value.

1. Select your tag value to filter by a combination of tag key and value.

The search bar also supports searching for tag keys. Enter `tag` to see only a list of tag keys, or enter the name of a key to find it in the list.

### Using tags with the AWS CLI

You can add and remove tags on existing Lambda resources, including functions, with the Lambda API. You can also add tags when creating a function, to keep a resource tagged through its entire lifecycle.

#### Updating tags with the Lambda tag APIs

You can add and remove tags for supported Lambda resources through the [TagResource](https://docs.aws.amazon.com/lambda/latest/api/API_TagResource.html) and [UntagResource](https://docs.aws.amazon.com/lambda/latest/api/API_UntagResource.html) API operations.

You can call these operations using the AWS CLI. To add tags to an existing resource, use the `tag-resource` command. This example adds two tags, one with the key {{Department}} and one with the key {{CostCenter}}.

```
aws lambda tag-resource \
--resource arn:aws:lambda:{{us-east-2:123456789012:resource-type:my-resource}} \
--tags {{Department}}={{Marketing}},{{CostCenter}}={{1234ABCD}}
```

To remove tags, use the `untag-resource` command. This example removes the tag with the key {{Department}}.

```
aws lambda untag-resource --resource {{arn:aws:lambda:us-east-1:123456789012:resource-type:resource-identifier}} \
--tag-keys {{Department}}
```

#### Adding tags when creating a function

To create a new Lambda function with tags, use the [CreateFunction](https://docs.aws.amazon.com/lambda/latest/api/API_CreateFunction.html) API operation. Specify the `Tags` parameter. You can call this operation with the `create-function` CLI command and the --tags option.

Before using the tags parameter with `CreateFunction`, ensure that your role has permission to tag resources alongside the usual permissions needed for this operation. For more information about permissions for tagging, see [Permissions required for working with tags](https://docs.aws.amazon.com/lambda/latest/dg/configuration-tags.html#fxn-tags-required-permissions). This example adds two tags, one with the key {{Department}} and one with the key {{CostCenter}}.

Adapted (not in the official docs): added the missing line continuation after the function name, added `--zip-file` to specify the deployment package, and changed the handler from `index.js` to `index.handler` (file name `index`, exported function `handler`).

```bash
aws lambda create-function --function-name {{my-function}} \
  --zip-file fileb://{{function.zip}} \
  --handler index.handler --runtime nodejs24.x \
  --role arn:aws:iam::{{123456789012}}:role/{{lambda-role}} \
  --tags Department=Marketing,CostCenter=1234ABCD
```

#### Viewing tags on a function

To view the tags that are applied to a specific Lambda resource, use the `ListTags` API operation. For more information, see [ListTags](https://docs.aws.amazon.com/lambda/latest/api/API_ListTags.html).

You can call this operation with the `list-tags` AWS CLI command by providing an ARN (Amazon Resource Name).

```
aws lambda list-tags --resource {{arn:aws:lambda:us-east-1:123456789012:resource-type:resource-identifier}}
```

You can view the tags that are applied to a specific resource with the [GetFunction](https://docs.aws.amazon.com/lambda/latest/api/API_GetFunction.html) API operation. Comparable functionality is not available for other resource types.

You can call this operation with the `get-function` CLI command:

```bash
aws lambda get-function --function-name {{my-function}}
```

#### Filtering resources by tag

You can use the AWS Resource Groups Tagging API [GetResources](https://docs.aws.amazon.com/resourcegroupstagging/latest/APIReference/API_GetResources.html) API operation to filter your resources by tags. The `GetResources` operation receives up to 10 filters, with each filter containing a tag key and up to 10 tag values. You provide `GetResources` with a `ResourceType` to filter by specific resource types.

You can call this operation using the `get-resources` AWS CLI command. For examples of using `get-resources`, see [get-resources](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/resourcegroupstaggingapi/get-resources.html#examples) in the *AWS CLI Command Reference*.

## Notes

- Adapted from the official docs: the `create-function` example lacked a line continuation after the function name, a deployment package (`--zip-file`), and used `index.js` as the handler; these were corrected (the handler is `<file>.<exported function>`, here `index.handler`).
- Source: https://docs.aws.amazon.com/lambda/latest/dg/configuration-tags.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/configuration-tags.md; retrieved 2026-12-23; guide Document history latest entry 2026-12-17)
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.
- Mechanical change (MD051): the in-page fragment links (`#fxn-tags-required-permissions`) were made absolute URLs of this page (https://docs.aws.amazon.com/lambda/latest/dg/configuration-tags.html#<fragment>); the wording is unchanged.

## Related

- [configuring-event-functions](./README.md)
- [configuration-versions](./configuration-versions.md)
