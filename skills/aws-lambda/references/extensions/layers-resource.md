---
source: https://docs.aws.amazon.com/lambda/latest/dg/layers-resource.html
---

# Creating and managing a layer

## Signature / Usage

A Lambda layer is the parent of its layer versions. A layer has a name, an Amazon Resource Name (ARN), a description, a state, and tags. Each layer version that you publish with the same layer name belongs to the layer. You apply tags to the layer. When a policy has a tag condition, Lambda checks the tags on the layer for actions on the layer and on each of its layer versions. A policy without a tag condition applies to the layer or layer version ARNs that the policy names.

Create a layer before you publish layer versions. To add tags and use tag-based policies, you must create the layer first.

> [!NOTE]
> Before Lambda supported creating a layer, you published layer versions without a layer. Those layer versions continue to work without any changes. They don't belong to a layer until you create a layer with the same layer name. For more information about creating a layer for existing layer versions, see [Create a layer for existing layer versions](https://docs.aws.amazon.com/lambda/latest/dg/layers-resource.html#layers-resource-existing).

This topic explains how a layer relates to its layer versions and describes layer properties, states, and tags. It also shows you how to create a layer (including for existing layer versions), update it, manage its tags, and delete it.

### How a layer relates to its layer versions

A layer and its layer versions are separate resources. Layer versions contain the layer content, and Event Functions use a specific layer version. Layers are Regional resources.

A layer and its layer versions have different ARNs:
- Layer ARN – `arn:aws:lambda:{{region}}:{{account-id}}:layer:{{layer-name}}`. The layer ARN doesn't include a version number. You use the layer ARN to manage the layer and the layer tags.
- Layer version ARN – `arn:aws:lambda:{{region}}:{{account-id}}:layer:{{layer-name}}:{{version-number}}`. You use the layer version ARN to add a layer version to an Event Function.

Operations on a layer accept either the layer name or the layer ARN to identify the layer.

### Create a layer

To set up a layer, complete the following workflow:

1. Create the layer, optionally with a description and tags, as described in this section.

1. Wait until the layer state is `Active`. For more information about layer states, see [Layer states](https://docs.aws.amazon.com/lambda/latest/dg/layers-resource.html#layers-resource-states).

1. Publish layer versions with the same layer name.

1. Control who can manage and use the layer and its layer versions, if needed. For more information about layer permissions, see [Controlling access to Lambda layers](https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html).

Lambda creates a layer asynchronously. The create request returns before the layer is ready.

To create and manage a layer, your IAM identity needs permission for the layer actions. To add tags when you create a layer, you need permission for both `lambda:CreateLayer` and `lambda:TagResource`. For a list of the IAM actions for layers, see [IAM actions for layers](https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html#layers-permissions-actions).

**To create a layer (AWS CLI)**

1. To create the layer, run the `create-layer` command. The following example creates a layer named `my-layer` with a description and a tag.

   ```bash
   aws lambda create-layer \
     --layer-name {{my-layer}} \
     --description "{{Shared utilities for my functions}}" \
     --tags {{team=platform}}
   ```

   The output includes the `LayerArn` and `State` properties. The output doesn't include tags. A new layer starts in the `Pending` state.

1. To wait until the layer is ready, run the `wait layer-active` command.

   ```bash
   aws lambda wait layer-active --layer-name {{my-layer}}
   ```

1. To verify the layer, run the `get-layer` command. You can specify the layer name or the layer ARN. Check that the value of `State` is `Active`.

   ```bash
   aws lambda get-layer --layer-name {{my-layer}}
   ```

1. To publish the first layer version, run the `publish-layer-version` command with the same layer name.

   ```
   aws lambda publish-layer-version --layer-name {{my-layer}} --zip-file fileb://layer.zip --compatible-runtimes {{python3.14}}
   ```

To list the layers in your account in the current Region with their states, run the `list-layers` command.

```bash
aws lambda list-layers
```

You should see output similar to the following:

```json
{
    "Layers": [
        {
            "LayerName": "my-existing-layer",
            "LayerArn": "arn:aws:lambda:us-east-1:123456789012:layer:my-existing-layer",
            "LatestMatchingVersion": {
                "LayerVersionArn": "arn:aws:lambda:us-east-1:123456789012:layer:my-existing-layer:3",
                "Version": 3,
                "Description": "My layer",
                "CreatedDate": "2025-04-15T00:37:46.592+0000",
                "CompatibleRuntimes": [
                    "python3.14"
                ]
            }
        },
        {
            "LayerName": "my-layer",
            "LayerArn": "arn:aws:lambda:us-east-1:123456789012:layer:my-layer",
            "Description": "Shared utilities for my functions",
            "State": "Active",
            "LatestMatchingVersion": {
                "LayerVersionArn": "arn:aws:lambda:us-east-1:123456789012:layer:my-layer:1",
                "Version": 1,
                "Description": "First release",
                "CreatedDate": "2025-06-02T09:12:45.208+0000",
                "CompatibleRuntimes": [
                    "python3.14"
                ]
            }
        },
        {
            "LayerName": "my-new-layer",
            "LayerArn": "arn:aws:lambda:us-east-1:123456789012:layer:my-new-layer",
            "Description": "Logging helpers",
            "State": "Active"
        }
    ]
}
```

In this example, `my-existing-layer` has layer versions but no layer, so it has no `State` or layer `Description`. `my-layer` has a layer and layer versions. Its `LatestMatchingVersion` has its own `Description`, which you set when you publish the layer version. `my-new-layer` has no layer versions yet, so it has no `LatestMatchingVersion`. A layer that Lambda is deleting looks like `my-new-layer`, with a `State` of `Deleting`.

To list only the layers in specific states, use the `--states` option. The value `None` matches layer names that have layer versions but no layer. The following example lists those layer names.

```bash
aws lambda list-layers --states None
```

### Create a layer for existing layer versions

If you published layer versions before you created a layer, create a layer for those layer versions. Run the `create-layer` command with the layer name of the existing layer versions. Lambda creates the layer, and the existing layer versions become layer versions of the new layer. The version numbers and ARNs of the layer versions don't change.

```bash
aws lambda create-layer \
  --layer-name {{my-existing-layer}} \
  --tags {{project=my-project}}
```

> [!IMPORTANT]
> After you create the layer, Lambda evaluates tag conditions in your IAM policies and SCPs against the tags on the layer, including for requests on the existing layer versions. Before you create a layer for existing layer versions, make sure that the tags that you add satisfy those policies. Otherwise, requests on the layer versions that your policies previously allowed might be denied.

Until you create a layer for existing layer versions, the `GetLayer`, [UpdateLayer](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateLayer.html), `DeleteLayer`, `TagResource`, `UntagResource`, and `ListTags` operations return a `ResourceNotFoundException` error for the layer name of those layer versions. In the [ListLayers](https://docs.aws.amazon.com/lambda/latest/api/API_ListLayers.html) output, an entry for layer versions that don't have a layer doesn't have a `State` or `Description` property.

If a layer already exists with the same name, `create-layer` fails with a `ResourceConflictException` error.

> [!WARNING]
> A principal that can call `CreateLayer` on the name of existing layer versions that don't have a layer can create the layer for those layer versions. That principal chooses the tags on the layer, which can give the principal tag-based access to the existing layer versions. If the principal can also call `DeleteLayer`, the principal can delete all of those layer versions.  
> Grant `lambda:CreateLayer` and `lambda:DeleteLayer` only to principals that you trust with every layer that matches the `Resource` element, and limit the `Resource` element to the layer names that the principals need. To find layer names that have layer versions but no layer, run `aws lambda list-layers --states None`.

### Layer properties

A layer has the following properties:

`LayerName`  
The name of the layer. The name is required, and you can't change it after you create the layer. Lambda uses the name as part of the layer ARN. The name can contain 1–140 letters, numbers, hyphens (`-`), and underscores (`_`).

`Description`  
(Optional) A description of the layer, up to 256 characters. Each layer version has its own description, which you set when you publish the layer version.

`Tags`  
(Optional) Tags for the layer. For more information about layer tags, see [Layer tags](https://docs.aws.amazon.com/lambda/latest/dg/layers-resource.html#layers-resource-tags).

Lambda also returns the following read-only properties:
- `LayerArn` – The ARN of the layer.
- `State`, `StateReason`, and `StateReasonCode` – The state of the layer and the reason for that state.
- `LastUpdateStatus`, `LastUpdateStatusReason`, and `LastUpdateStatusReasonCode` – The status of the most recent update to the layer and the reason for that status.
- `LastModified` – The time when the layer was last modified.

### Layer states

The `State` property shows whether the layer is ready. A layer has one of the following states:

`Pending`  
Lambda is creating the layer. Wait until the layer is `Active` before you publish a layer version or make other changes to the layer. While the layer is `Pending`, requests to publish a layer version fail with a `ResourceConflictException` error.

`Active`  
The layer is ready.

`Failed`  
Lambda couldn't create the layer. The `StateReason` property describes the problem. The `StateReasonCode` value is `InternalError`. To recover, delete the layer with the [DeleteLayer](https://docs.aws.amazon.com/lambda/latest/api/API_DeleteLayer.html) operation, and then create the layer again. When you delete a layer in the `Failed` state, Lambda deletes only the layer and doesn't delete any layer versions.

`Deleting`  
Lambda is deleting the layer and all of its layer versions. For more information about deleting a layer, see [Delete a layer](https://docs.aws.amazon.com/lambda/latest/dg/layers-resource.html#layers-resource-delete).

The `LastUpdateStatus` property shows the progress of the most recent update to the layer. The property has one of the following values: `InProgress`, `Successful`, or `Failed`. If an update fails, the `LastUpdateStatusReason` property describes the problem, and the `LastUpdateStatusReasonCode` value is `InternalError`.

If you use automation or call the Lambda API directly, check the state of a new layer before you publish the first layer version. The AWS CLI and AWS SDKs include waiters that poll the [GetLayer](https://docs.aws.amazon.com/lambda/latest/api/API_GetLayer.html) operation for you. To wait until a new layer is `Active`, run the following command.

```bash
aws lambda wait layer-active --layer-name {{my-layer}}
```

To wait until an update to a layer is complete, run the following command.

```bash
aws lambda wait layer-updated --layer-name {{my-layer}}
```

Both waiters stop with an error if the layer state or update status becomes `Failed`.

### Layer tags

You can add tags to a layer to organize your layers and control access. You can add tags when you create the layer. To add, change, or remove tags later, use the Lambda tagging operations [TagResource](https://docs.aws.amazon.com/lambda/latest/api/API_TagResource.html), [UntagResource](https://docs.aws.amazon.com/lambda/latest/api/API_UntagResource.html), and [ListTags](https://docs.aws.amazon.com/lambda/latest/api/API_ListTags.html) with the layer ARN.

A layer can have up to 50 tags.

You apply tags to the layer. You can't tag a layer version, and the [PublishLayerVersion](https://docs.aws.amazon.com/lambda/latest/api/API_PublishLayerVersion.html) operation doesn't accept tags. When a policy has a tag condition, Lambda checks the tags on the layer for actions on the layer and on each of its layer versions. For more information about tag-based access control for layers, see [Using tags to control access to layers](https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html#layers-permissions-tags).

> [!IMPORTANT]
> For tag-based policies to work as you intend, create the layer first, with the tags that your policies require. Layer versions that don't have a layer have no tags for a tag condition to match. Statements that allow an action only when a tag matches don't allow that action on those layer versions, and statements that deny an action when a tag is missing deny that action.

For general information about tags in Lambda, see [Using tags on Lambda Event Functions](https://docs.aws.amazon.com/lambda/latest/dg/configuration-tags.html).

### Update a layer

After you create a layer, you can update the layer description. You can't change the layer name. To use a different name, create a new layer. You can update a layer only when the layer state is `Active`.

**To update a layer (AWS CLI)**

1. To update the description, run the `update-layer` command. In the output, the value of `LastUpdateStatus` is `InProgress`.

   ```bash
   aws lambda update-layer \
     --layer-name {{my-layer}} \
     --description "{{Shared utilities and logging helpers for my functions}}"
   ```

1. To wait until the update is complete, run the `wait layer-updated` command.

   ```bash
   aws lambda wait layer-updated --layer-name {{my-layer}}
   ```

### Manage layer tags

To add, view, and remove tags on an existing layer, use the Lambda tagging commands with the layer ARN, not a layer version ARN.

**To manage layer tags (AWS CLI)**

1. To add or change tags, run the `tag-resource` command.

   ```bash
   aws lambda tag-resource \
     --resource {{arn:aws:lambda:us-east-1:123456789012:layer:my-layer}} \
     --tags {{project=my-project}}
   ```

   This command doesn't produce any output.

1. To view the tags on the layer, run the `list-tags` command.

   ```bash
   aws lambda list-tags \
     --resource {{arn:aws:lambda:us-east-1:123456789012:layer:my-layer}}
   ```

1. To remove tags, run the `untag-resource` command with the keys of the tags to remove.

   ```bash
   aws lambda untag-resource \
     --resource {{arn:aws:lambda:us-east-1:123456789012:layer:my-layer}} \
     --tag-keys {{project}}
   ```

   This command doesn't produce any output.

Before you change or remove a tag, check whether your IAM policies or service control policies (SCPs) use the tag. Changing a tag can change who can use or manage the layer and its layer versions.

### Delete a layer

To delete a layer and all of its layer versions, use the `DeleteLayer` API operation. Lambda deletes the layer, every layer version of the layer, and the resource-based policy of each layer version. If the layer is in the `Failed` state, Lambda deletes only the layer and keeps the layer versions.

> [!WARNING]
> You can't undo `DeleteLayer`. Before you delete a layer, make sure that you no longer need any of the layer versions. To delete only one layer version, use [DeleteLayerVersion](https://docs.aws.amazon.com/lambda/latest/api/API_DeleteLayerVersion.html) instead. For more information about deleting a layer version, see [Deleting a layer version](https://docs.aws.amazon.com/lambda/latest/dg/creating-deleting-layers.html#layers-delete).

After you delete a layer, you can't configure new Event Functions to use any of the deleted layer versions. Event Functions that already use one of those layer versions continue to run with that layer content.

**To delete a layer (AWS CLI)**

1. Run the `delete-layer` command. You can specify the layer name or the layer ARN.

   ```bash
   aws lambda delete-layer --layer-name {{my-layer}}
   ```

   Lambda deletes the layer asynchronously. While Lambda deletes the layer, the layer state is `Deleting`. During this time, requests to publish a layer version or to tag the layer fail with a `ResourceConflictException` error.

1. To verify that Lambda deleted the layer, run the `get-layer` command. After the deletion completes, the command returns a `ResourceNotFoundException` error.

   ```bash
   aws lambda get-layer --layer-name {{my-layer}}
   ```

If a delete is in progress, you can run `delete-layer` again. You can't delete a layer that's in the `Pending` state.

After Lambda deletes the layer, you can create a layer with the same name. For a few minutes after `get-layer` returns a `ResourceNotFoundException` error, a request to create a layer with that name can still fail with a `ResourceConflictException` error. If that happens, wait a few minutes and try the request again. Lambda doesn't reuse version numbers. The first layer version that you publish after you create the layer again gets the next version number.

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/layers-resource.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/layers-resource.md; retrieved 2026-12-23; guide Document history latest entry 2026-12-17)
- Mechanical change (MD051): the in-page fragment links (`#layers-resource-existing`, `#layers-resource-states`, `#layers-resource-tags`, `#layers-resource-delete`) were made absolute URLs of this page (https://docs.aws.amazon.com/lambda/latest/dg/layers-resource.html#<fragment>); the wording is unchanged.
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.
- Safety: `aws lambda delete-layer` deletes the layer and all of its layer versions and can't be undone; run it only against a layer whose layer versions you no longer need.

## Related

- [extensions](./README.md)
- [layers-permissions](./layers-permissions.md)
- [creating-deleting-layers](./creating-deleting-layers.md)
- [adding-layers](./adding-layers.md)
- [layers-cfn](./layers-cfn.md)
