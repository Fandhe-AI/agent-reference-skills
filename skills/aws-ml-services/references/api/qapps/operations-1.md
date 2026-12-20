---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/qapps/service/2023-11-27/qapps-2023-11-27.json
---

# QApps operations (qapps) (part 1/2)

## Signature / Usage

Operations of `qapps` (sdkId `QApps`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AssociateLibraryItemReview`

- Associates a rating or review for a library item with the user submitting the request. This increments the rating count for the specified library item.
- HTTP: `POST /catalog.associateItemRating`
- CLI: `aws qapps associate-library-item-review`
- boto3: `associate_library_item_review` (client `qapps`)
- IAM actions: `qapps:AssociateLibraryItemReview`

Request (`AssociateLibraryItemReviewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier for the Amazon Q Business application environment instance. |
| `libraryItemId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the library item to associate the review with. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `AssociateLibraryItemReview`, lines 211-217 of the model file, verbatim): Increase the rating counter by 1 for the related app for this user

```json
          {
            "title": "Increase the rating counter by 1 for the related app for this user",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "libraryItemId": "cb9ecf72-8563-450d-9db9-994f98297316"
            }
          }
```

### `AssociateQAppWithUser`

- This operation creates a link between the user's identity calling the operation and a specific Q App. This is useful to mark the Q App as a favorite for the user if the user doesn't own the Amazon Q App so they can still run it and see it in their inventory of Q Apps.
- HTTP: `POST /apps.install`
- CLI: `aws qapps associate-q-app-with-user`
- boto3: `associate_q_app_with_user` (client `qapps`)
- IAM actions: `qapps:AssociateQAppWithUser`

Request (`AssociateQAppWithUserInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `appId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The ID of the Amazon Q App to associate with the user. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `AssociateQAppWithUser`, lines 282-288 of the model file, verbatim): Links an Amazon Q App to the invoker's list of apps

```json
          {
            "title": "Links an Amazon Q App to the invoker's list of apps",
            "input": {
              "appId": "393e77fb-0a30-4f47-ad30-75d71aeaed8a",
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f"
            }
          }
```

### `BatchCreateCategory`

- Creates Categories for the Amazon Q Business application environment instance. Web experience users use Categories to tag and filter library items. For more information, see [Custom labels for Amazon Q Apps](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/qapps-custom-labels.html).
- HTTP: `POST /catalog.createCategories`
- CLI: `aws qapps batch-create-category`
- boto3: `batch_create_category` (client `qapps`)
- IAM actions: `qapps:BatchCreateCategory`

Request (`BatchCreateCategoryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `categories` | list<[BatchCreateCategoryInputCategory](shapes-1.md#batchcreatecategoryinputcategory)> | body | yes | length ..10 | The list of category objects to be created |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `BatchCreateCategory`, lines 427-442 of the model file, verbatim): Creates the categories for the library

```json
          {
            "title": "Creates the categories for the library",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "categories": [
                {
                  "id": "549abfe0-f5c4-45a2-bb9b-c05987a49c6d",
                  "title": "HR"
                },
                {
                  "id": "18cbebaa-196a-4aa5-a840-88d548e07f8f",
                  "title": "Marketing"
                }
              ]
            }
          }
```

### `BatchDeleteCategory`

- Deletes Categories for the Amazon Q Business application environment instance. Web experience users use Categories to tag and filter library items. For more information, see [Custom labels for Amazon Q Apps](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/qapps-custom-labels.html).
- HTTP: `POST /catalog.deleteCategories`
- CLI: `aws qapps batch-delete-category`
- boto3: `batch_delete_category` (client `qapps`)
- IAM actions: `qapps:BatchDeleteCategory`

Request (`BatchDeleteCategoryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `categories` | list<string> | body | yes | length ..10 | The list of IDs of the categories to be deleted. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `BatchDeleteCategory`, lines 555-563 of the model file, verbatim): Deletes the categories in the library

```json
          {
            "title": "Deletes the categories in the library",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "categories": [
                "9c871ed4-1c41-4065-aefe-321cd4b61cf8"
              ]
            }
          }
```

### `BatchUpdateCategory`

- Updates Categories for the Amazon Q Business application environment instance. Web experience users use Categories to tag and filter library items. For more information, see [Custom labels for Amazon Q Apps](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/qapps-custom-labels.html).
- HTTP: `POST /catalog.updateCategories`
- CLI: `aws qapps batch-update-category`
- boto3: `batch_update_category` (client `qapps`)
- IAM actions: `qapps:BatchUpdateCategory`

Request (`BatchUpdateCategoryInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `categories` | list<[CategoryInput](shapes-1.md#categoryinput)> | body | yes | length ..10 | The list of categories to be updated with their new values. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `BatchUpdateCategory`, lines 628-643 of the model file, verbatim): Updates the categories in the library

```json
          {
            "title": "Updates the categories in the library",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "categories": [
                {
                  "id": "549abfe0-f5c4-45a2-bb9b-c05987a49c6d",
                  "title": "HR Management"
                },
                {
                  "id": "18cbebaa-196a-4aa5-a840-88d548e07f8f",
                  "title": "Sales"
                }
              ]
            }
          }
```

### `CreateLibraryItem`

- Creates a new library item for an Amazon Q App, allowing it to be discovered and used by other allowed users.
- HTTP: `POST /catalog.createItem`
- CLI: `aws qapps create-library-item`
- boto3: `create_library_item` (client `qapps`)
- IAM actions: `qapps:CreateLibraryItem`

Request (`CreateLibraryItemInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `appId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Amazon Q App to publish to the library. |
| `appVersion` | integer | body | yes | range 0..2147483647 | The version of the Amazon Q App to publish to the library. |
| `categories` | list<string> | body | yes | length ..3 | The categories to associate with the library item for easier discovery. |

Response (`CreateLibraryItemOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `libraryItemId` | string | body | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the new library item. |
| `status` | string | body |  | The status of the new library item, such as "Published". |
| `createdAt` | timestamp | body |  | The date and time the library item was created. |
| `createdBy` | string | body |  | The user who created the library item. |
| `updatedAt` | timestamp | body |  | The date and time the library item was last updated. |
| `updatedBy` | string | body |  | The user who last updated the library item. |
| `ratingCount` | integer | body |  | The number of ratings the library item has received from users. |
| `isVerified` | boolean | body |  | Indicates whether the library item has been verified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateLibraryItem`, lines 1138-1158 of the model file, verbatim): Create a Library Item

```json
          {
            "title": "Create a Library Item",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "appId": "7a11f34b-42d4-4bc8-b668-ae4a788dae1e",
              "appVersion": 6,
              "categories": [
                "9c871ed4-1c41-4065-aefe-321cd4b61cf8"
              ]
            },
            "output": {
              "libraryItemId": "cb9ecf72-8563-450d-9db9-994f98297316",
              "status": "PUBLISHED",
              "createdAt": "2024-05-21T23:17:27.350Z",
              "createdBy": "a841e300-40c1-7062-fa34-5b46dadbbaac",
              "updatedAt": "2024-05-21T23:17:27.350Z",
              "updatedBy": "a841e300-40c1-7062-fa34-5b46dadbbaac",
              "isVerified": false,
              "ratingCount": 0
            }
          }
```

### `CreatePresignedUrl`

- Creates a presigned URL for an S3 POST operation to upload a file. You can use this URL to set a default file for a `FileUploadCard` in a Q App definition or to provide a file for a single Q App run. The `scope` parameter determines how the file will be used, either at the app definition level or the app session level.<br>Note:<br>The IAM permissions are derived from the `qapps:ImportDocument` action. For more information on the IAM policy for Amazon Q Apps, see [IAM permissions for using Amazon Q Apps](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/deploy-q-apps-iam-permissions.html).
- HTTP: `POST /apps.createPresignedUrl`
- CLI: `aws qapps create-presigned-url`
- boto3: `create_presigned_url` (client `qapps`)
- IAM actions: `qapps:ImportDocument`

Request (`CreatePresignedUrlInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `cardId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the card the file is associated with. |
| `appId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App the file is associated with. |
| `fileContentsSha256` | string | body | yes | pattern `^[A-Za-z0-9+/]{43}=$\|^[A-Za-z0-9+/]{42}==$\|^[A-Za-z0-9+/]{44}$` | The Base64-encoded SHA-256 digest of the contents of the file to be uploaded. |
| `fileName` | string | body | yes | length ..100 | The name of the file to be uploaded. |
| `scope` | [DocumentScope](shapes-1.md#documentscope) | body | yes |  | Whether the file is associated with a Q App definition or a specific Q App session. |
| `sessionId` | string | body | no | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App session the file is associated with, if applicable. |

Response (`CreatePresignedUrlOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `fileId` | string | body |  | The unique identifier assigned to the file to be uploaded. |
| `presignedUrl` | string | body |  | The URL for a presigned S3 POST operation used to upload a file. |
| `presignedUrlFields` | map<string, string> | body |  | The form fields to include in the presigned S3 POST operation used to upload a file. |
| `presignedUrlExpiration` | timestamp | body |  | The date and time that the presigned URL will expire in ISO 8601 format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CreatePresignedUrl`, lines 1292-1314 of the model file, verbatim): Upload a file to a specific session

```json
          {
            "title": "Upload a file to a specific session",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "fileContentsSha256": "wXY7GD8m4fmHhdtuQyBdXzNQpdCseVwBcOBIlzfm+kg=",
              "fileName": "myFile.txt",
              "cardId": "82f69028-22a9-4bea-8727-0eabf58e9fed",
              "appId": "4263767c-d889-4cb2-a8f6-8b649bc66af0",
              "scope": "SESSION",
              "sessionId": "4f0e5b87-9d38-41cd-9eb4-ebce2f2917cc"
            },
            "output": {
              "fileId": "412aa1b4-341c-45af-936d-da52f8a1a3b4",
              "presignedUrl": "https://qapps-uploaded-files-us-east-1-c819fab7cf78c9205158297913deb9e0.s3.us-east-1.amazonaws.com/",
              "presignedUrlFields": {
                "x-amz-server-side-encryption": "aws:kms",
                "x-amz-server-side-encryption-aws-kms-key-id": "0a6a474b-f2ca-46ea-9e72-deea9077d92f",
                "x-amz-server-side-encryption-context": "eyJBUFBMSUNBVElPTl9JRCI6IjAxMjM0NTY3ODkwMSJ9",
                "x-amz-checksum-sha256": "wXY7GD8m4fmHhdtuQyBdXzNQpdCseVwBcOBIlzfm+kg="
              },
              "presignedUrlExpiration": "2024-09-14T00:11:54.232Z"
            }
          },
```

Example from the model (`smithy.api#examples` of `CreatePresignedUrl`, lines 1315-1336 of the model file, verbatim): Upload a file into a application

```json
          {
            "title": "Upload a file into a application",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "fileContentsSha256": "wXY7GD8m4fmHhdtuQyBdXzNQpdCseVwBcOBIlzfm+kg=",
              "fileName": "anApplicationFile.txt",
              "appId": "4263767c-d889-4cb2-a8f6-8b649bc66af0",
              "cardId": "7a11f34b-42d4-4bc8-b668-ae4a788dae1e",
              "scope": "APPLICATION"
            },
            "output": {
              "fileId": "412aa1b4-341c-45af-936d-da52f8a1a3b4",
              "presignedUrl": "https://qapps-uploaded-files-us-east-1-c819fab7cf78c9205158297913deb9e0.s3.us-east-1.amazonaws.com/",
              "presignedUrlFields": {
                "x-amz-server-side-encryption": "aws:kms",
                "x-amz-server-side-encryption-aws-kms-key-id": "0a6a474b-f2ca-46ea-9e72-deea9077d92f",
                "x-amz-server-side-encryption-context": "eyJBUFBMSUNBVElPTl9JRCI6IjAxMjM0NTY3ODkwMSJ9",
                "x-amz-checksum-sha256": "wXY7GD8m4fmHhdtuQyBdXzNQpdCseVwBcOBIlzfm+kg="
              },
              "presignedUrlExpiration": "2024-09-14T00:11:54.232Z"
            }
          }
```

### `CreateQApp`

- Creates a new Amazon Q App based on the provided definition. The Q App definition specifies the cards and flow of the Q App. This operation also calculates the dependencies between the cards by inspecting the references in the prompts.
- HTTP: `POST /apps.create`
- CLI: `aws qapps create-q-app`
- boto3: `create_q_app` (client `qapps`)
- IAM actions: `qapps:CreateQApp`

Request (`CreateQAppInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `title` | string | body | yes | length ..100; pattern `^[^{}\\"<>]+$` | The title of the new Q App. |
| `description` | string | body | no | length ..500 | The description of the new Q App. |
| `appDefinition` | [AppDefinitionInput](shapes-1.md#appdefinitioninput) | body | yes |  | The definition of the new Q App, specifying the cards and flow. |
| `tags` | map<string, string> | body | no |  | Optional tags to associate with the new Q App. |

Response (`CreateQAppOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appId` | string | body | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the new Q App. |
| `appArn` | string | body |  | The Amazon Resource Name (ARN) of the new Q App. |
| `title` | string | body | length ..100; pattern `^[^{}\\"<>]+$` | The title of the new Q App. |
| `description` | string | body | length ..500 | The description of the new Q App. |
| `initialPrompt` | string | body | length ..10000 | The initial prompt displayed when the Q App is started. |
| `appVersion` | integer | body | range 0..2147483647 | The version of the new Q App. |
| `status` | [AppStatus](shapes-1.md#appstatus) | body |  | The status of the new Q App, such as "Created". |
| `createdAt` | timestamp | body |  | The date and time the Q App was created. |
| `createdBy` | string | body |  | The user who created the Q App. |
| `updatedAt` | timestamp | body |  | The date and time the Q App was last updated. |
| `updatedBy` | string | body |  | The user who last updated the Q App. |
| `requiredCapabilities` | list<[AppRequiredCapability](shapes-1.md#apprequiredcapability)> | body |  | The capabilities required to run the Q App, such as file upload or third-party integrations. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`ContentTooLargeException`](shapes-1.md#contenttoolargeexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateQApp`, lines 1475-1516 of the model file, verbatim): A basic application with 1 text input card and 1 output card

```json
          {
            "title": "A basic application with 1 text input card and 1 output card",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "title": "Color Palette Generator",
              "appDefinition": {
                "cards": [
                  {
                    "textInput": {
                      "type": "text-input",
                      "title": "Color Base",
                      "id": "4cf94d96-8819-45c2-98cc-58c56b35c72f"
                    }
                  },
                  {
                    "qQuery": {
                      "type": "q-query",
                      "title": "Recommended Palette",
                      "id": "18870b94-1e63-40e0-8c12-669c90ac5acc",
                      "prompt": "Recommend me a list of colors that go well with @4cf94d96-8819-45c2-98cc-58c56b35c72f"
                    }
                  }
                ],
                "initialPrompt": "Create an app that recommend a list of colors based on input."
              }
            },
            "output": {
              "appId": "7212ff04-de7b-4831-bd80-45d6975ba1b0",
              "appArn": "arn:aws:qapps:us-west-2:123456789012:app/7212ff04-de7b-4831-bd80-45d6975ba1b0",
              "title": "Color Palette Generator",
              "initialPrompt": "Create an app that recommend a list of colors based on input.",
              "appVersion": 1,
              "status": "DRAFT",
              "createdAt": "2024-05-14T00:11:54.232Z",
              "createdBy": "a841e300-40c1-7062-fa34-5b46dadbbaac",
              "updatedAt": "2024-05-14T00:13:26.168Z",
              "updatedBy": "a841e300-40c1-7062-fa34-5b46dadbbaac",
              "requiredCapabilities": [
                "CreatorMode"
              ]
            }
          }
```

### `DeleteLibraryItem`

- Deletes a library item for an Amazon Q App, removing it from the library so it can no longer be discovered or used by other users.
- HTTP: `POST /catalog.deleteItem`
- CLI: `aws qapps delete-library-item`
- boto3: `delete_library_item` (client `qapps`)
- IAM actions: `qapps:DeleteLibraryItem`
- Idempotent

Request (`DeleteLibraryItemInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `libraryItemId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the library item to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteLibraryItem`, lines 1708-1714 of the model file, verbatim): Delete a library item

```json
          {
            "title": "Delete a library item",
            "input": {
              "instanceId": "3642ba81-344c-42fd-a480-9119a5a5f26b",
              "libraryItemId": "72088fd4-78b6-43da-bfb8-8621323c3cfb"
            }
          }
```

### `DeleteQApp`

- Deletes an Amazon Q App owned by the user. If the Q App was previously published to the library, it is also removed from the library.
- HTTP: `POST /apps.delete`
- CLI: `aws qapps delete-q-app`
- boto3: `delete_q_app` (client `qapps`)
- IAM actions: `qapps:DeleteQApp`
- Idempotent

Request (`DeleteQAppInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `appId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App to delete. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteQApp`, lines 1777-1783 of the model file, verbatim): Delete an Amazon Q App

```json
          {
            "title": "Delete an Amazon Q App",
            "input": {
              "appId": "393e77fb-0a30-4f47-ad30-75d71aeaed8a",
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f"
            }
          }
```

### `DescribeQAppPermissions`

- Describes read permissions for a Amazon Q App in Amazon Q Business application environment instance.
- HTTP: `GET /apps.describeQAppPermissions`
- CLI: `aws qapps describe-q-app-permissions`
- boto3: `describe_q_app_permissions` (client `qapps`)
- IAM actions: `qapps:DescribeQAppPermissions`
- Read-only

Request (`DescribeQAppPermissionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `appId` | string | query `appId` | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Amazon Q App for which to retrieve permissions. |

Response (`DescribeQAppPermissionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | body |  | The Amazon Resource Name (ARN) of the Amazon Q App for which permissions are returned. |
| `appId` | string | body |  | The unique identifier of the Amazon Q App for which permissions are returned. |
| `permissions` | list<[PermissionOutput](shapes-1.md#permissionoutput)> | body |  | The list of permissions granted for the Amazon Q App. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DescribeQAppPermissions`, lines 1852-1878 of the model file, verbatim): Describe permissions for the app

```json
          {
            "title": "Describe permissions for the app",
            "input": {
              "instanceId": "01793661-ad73-4c7d-8eaa-1c95a10151c2",
              "appId": "fe0acf86-49e5-4def-a0c2-40ce0cafee14"
            },
            "output": {
              "resourceArn": "arn:aws:qapps:us-west-2:111111111111:application/01793661-ad73-4c7d-8eaa-1c95a10151c2/qapp/fe0acf86-49e5-4def-a0c2-40ce0cafee14",
              "appId": "fe0acf86-49e5-4def-a0c2-40ce0cafee14",
              "permissions": [
                {
                  "action": "write",
                  "principal": {
                    "userId": "f8f15330-b091-708b-d46e-adb0d914b699",
                    "email": "user1@example.com"
                  }
                },
                {
                  "action": "read",
                  "principal": {
                    "userId": "c81133d0-10d1-70eb-aaa3-d427ea6fc0f3",
                    "email": "user2@example.com"
                  }
                }
              ]
            }
          }
```

### `DisassociateLibraryItemReview`

- Removes a rating or review previously submitted by the user for a library item.
- HTTP: `POST /catalog.disassociateItemRating`
- CLI: `aws qapps disassociate-library-item-review`
- boto3: `disassociate_library_item_review` (client `qapps`)
- IAM actions: `qapps:DisassociateLibraryItemReview`

Request (`DisassociateLibraryItemReviewInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `libraryItemId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the library item to remove the review from. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DisassociateLibraryItemReview`, lines 1982-1988 of the model file, verbatim): Decrease the rating counter by 1 for the related app for this user

```json
          {
            "title": "Decrease the rating counter by 1 for the related app for this user",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "libraryItemId": "cb9ecf72-8563-450d-9db9-994f98297316"
            }
          }
```

### `DisassociateQAppFromUser`

- Disassociates a Q App from a user removing the user's access to run the Q App.
- HTTP: `POST /apps.uninstall`
- CLI: `aws qapps disassociate-q-app-from-user`
- boto3: `disassociate_q_app_from_user` (client `qapps`)
- IAM actions: `qapps:DisassociateQAppFromUser`

Request (`DisassociateQAppFromUserInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `appId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App to disassociate from the user. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DisassociateQAppFromUser`, lines 2050-2056 of the model file, verbatim): Unlinks an Amazon Q App from the invoker's list of apps

```json
          {
            "title": "Unlinks an Amazon Q App from the invoker's list of apps",
            "input": {
              "appId": "393e77fb-0a30-4f47-ad30-75d71aeaed8a",
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f"
            }
          }
```

### `ExportQAppSessionData`

- Exports the collected data of a Q App data collection session.
- HTTP: `POST /runtime.exportQAppSessionData`
- CLI: `aws qapps export-q-app-session-data`
- boto3: `export_q_app_session_data` (client `qapps`)
- IAM actions: `qapps:ExportQAppSessionData`

Request (`ExportQAppSessionDataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `sessionId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App data collection session. |

Response (`ExportQAppSessionDataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `csvFileLink` | string | body |  | The link where the exported Q App session data can be downloaded from. |
| `expiresAt` | timestamp | body |  | The date and time when the link for the exported Q App session data expires. |
| `sessionArn` | string | body |  | The Amazon Resource Name (ARN) of the Q App data collection session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetLibraryItem`

- Retrieves details about a library item for an Amazon Q App, including its metadata, categories, ratings, and usage statistics.
- HTTP: `GET /catalog.getItem`
- CLI: `aws qapps get-library-item`
- boto3: `get_library_item` (client `qapps`)
- IAM actions: `qapps:GetLibraryItem`
- Read-only

Request (`GetLibraryItemInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `libraryItemId` | string | query `libraryItemId` | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the library item to retrieve. |
| `appId` | string | query `appId` | no | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Amazon Q App associated with the library item. |

Response (`GetLibraryItemOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `libraryItemId` | string | body | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the library item. |
| `appId` | string | body | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App associated with the library item. |
| `appVersion` | integer | body | range 0..2147483647 | The version of the Q App associated with the library item. |
| `categories` | list<[Category](shapes-1.md#category)> | body | length ..3 | The categories associated with the library item for discovery. |
| `status` | string | body |  | The status of the library item, such as "Published". |
| `createdAt` | timestamp | body |  | The date and time the library item was created. |
| `createdBy` | string | body |  | The user who created the library item. |
| `updatedAt` | timestamp | body |  | The date and time the library item was last updated. |
| `updatedBy` | string | body |  | The user who last updated the library item. |
| `ratingCount` | integer | body |  | The number of ratings the library item has received from users. |
| `isRatedByUser` | boolean | body |  | Whether the current user has rated the library item. |
| `userCount` | integer | body |  | The number of users who have associated the Q App with their account. |
| `isVerified` | boolean | body |  | Indicates whether the library item has been verified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetLibraryItem`, lines 2559-2593 of the model file, verbatim): Retrieve a library item

```json
          {
            "title": "Retrieve a library item",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "libraryItemId": "18cbebaa-196a-4aa5-a840-88d548e07f8f"
            },
            "output": {
              "libraryItemId": "18cbebaa-196a-4aa5-a840-88d548e07f8f",
              "appId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "appVersion": 1,
              "categories": [
                {
                  "id": "9c871ed4-1c41-4065-aefe-321cd4b61cf8",
                  "title": "HR"
                },
                {
                  "id": "fdc4b483-c4e2-44c9-b4b2-6c850bbdb579",
                  "title": "General"
                },
                {
                  "id": "c1c4e374-118c-446f-81fb-cba6225d88da",
                  "title": "IT"
                }
              ],
              "status": "PUBLISHED",
              "ratingCount": 0,
              "isVerified": false,
              "isRatedByUser": false,
              "createdBy": "a841e300-40c1-7062-fa34-5b46dadbbaac",
              "createdAt": "2024-05-08T16:09:56.080Z",
              "updatedBy": "a841e300-40c1-7062-fa34-5b46dadbbaac",
              "updatedAt": "2024-05-08T16:09:56.080Z",
              "userCount": 1
            }
          }
```

### `GetQApp`

- Retrieves the full details of an Q App, including its definition specifying the cards and flow.
- HTTP: `GET /apps.get`
- CLI: `aws qapps get-q-app`
- boto3: `get_q_app` (client `qapps`)
- IAM actions: `qapps:GetQApp`
- Read-only

Request (`GetQAppInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `appId` | string | query `appId` | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App to retrieve. |
| `appVersion` | integer | query `appVersion` | no | range 0..2147483647 | The version of the Q App. |

Response (`GetQAppOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appId` | string | body | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App. |
| `appArn` | string | body |  | The Amazon Resource Name (ARN) of the Q App. |
| `title` | string | body | length ..100; pattern `^[^{}\\"<>]+$` | The title of the Q App. |
| `description` | string | body | length ..500 | The description of the Q App. |
| `initialPrompt` | string | body | length ..10000 | The initial prompt displayed when the Q App is started. |
| `appVersion` | integer | body | range 0..2147483647 | The version of the Q App. |
| `status` | [AppStatus](shapes-1.md#appstatus) | body |  | The status of the Q App. |
| `createdAt` | timestamp | body |  | The date and time the Q App was created. |
| `createdBy` | string | body |  | The user who created the Q App. |
| `updatedAt` | timestamp | body |  | The date and time the Q App was last updated. |
| `updatedBy` | string | body |  | The user who last updated the Q App. |
| `requiredCapabilities` | list<[AppRequiredCapability](shapes-1.md#apprequiredcapability)> | body |  | The capabilities required to run the Q App, such as file upload or third-party integrations. |
| `appDefinition` | [AppDefinition](shapes-1.md#appdefinition) | body |  | The full definition of the Q App, specifying the cards and flow. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetQApp`, lines 2758-2800 of the model file, verbatim): A basic application with 1 text input card and 1 output card

```json
          {
            "title": "A basic application with 1 text input card and 1 output card",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "appId": "3d110749-efc3-427c-87e8-15e966e5c168"
            },
            "output": {
              "appId": "7212ff04-de7b-4831-bd80-45d6975ba1b0",
              "appArn": "arn:aws:qapps:us-west-2:123456789012:app/7212ff04-de7b-4831-bd80-45d6975ba1b0",
              "title": "Color Palette Generator",
              "appVersion": 1,
              "status": "DRAFT",
              "appDefinition": {
                "appDefinitionVersion": "1",
                "cards": [
                  {
                    "textInput": {
                      "title": "Color Base",
                      "id": "4cf94d96-8819-45c2-98cc-58c56b35c72f",
                      "type": "text-input",
                      "dependencies": []
                    }
                  },
                  {
                    "qQuery": {
                      "title": "Recommended Palette",
                      "id": "18870b94-1e63-40e0-8c12-669c90ac5acc",
                      "type": "q-query",
                      "prompt": "Recommend me a list of colors that go well with @91e4513d-6981-454a-9329-329c9302eef4 ",
                      "outputSource": "llm",
                      "dependencies": [
                        "91e4513d-6981-454a-9329-329c9302eef4"
                      ]
                    }
                  }
                ]
              },
              "createdAt": "2024-05-14T00:11:54.232Z",
              "createdBy": "a841e300-40c1-7062-fa34-5b46dadbbaac",
              "updatedAt": "2024-05-14T00:13:26.168Z",
              "updatedBy": "a841e300-40c1-7062-fa34-5b46dadbbaac"
            }
          }
```

### `GetQAppSession`

- Retrieves the current state and results for an active session of an Amazon Q App.
- HTTP: `GET /runtime.getQAppSession`
- CLI: `aws qapps get-q-app-session`
- boto3: `get_q_app_session` (client `qapps`)
- IAM actions: `qapps:GetQAppSession`
- Read-only

Request (`GetQAppSessionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `sessionId` | string | query `sessionId` | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App session to retrieve. |

Response (`GetQAppSessionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | body |  | The unique identifier of the Q App session. |
| `sessionArn` | string | body |  | The Amazon Resource Name (ARN) of the Q App session. |
| `sessionName` | string | body | length ..100 | The name of the Q App session. |
| `appVersion` | integer | body | range 0..2147483647 | The version of the Q App used for the session. |
| `latestPublishedAppVersion` | integer | body | range 0..2147483647 | The latest published version of the Q App used for the session. |
| `status` | [ExecutionStatus](shapes-1.md#executionstatus) | body |  | The current status of the Q App session. |
| `cardStatus` | map<string, [CardStatus](shapes-1.md#cardstatus)> | body |  | The current status for each card in the Q App session. |
| `userIsHost` | boolean | body |  | Indicates whether the current user is the owner of the Q App data collection session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetQAppSession`, lines 2970-3001 of the model file, verbatim): Retrieves an existing session for an Amazon Q App

```json
          {
            "title": "Retrieves an existing session for an Amazon Q App",
            "input": {
              "instanceId": "288ae830-1df2-4871-b6c0-4314d74dadef",
              "sessionId": "1fca878e-64c5-4dc4-b1d9-c93effed4e82"
            },
            "output": {
              "sessionId": "1fca878e-64c5-4dc4-b1d9-c93effed4e82",
              "sessionArn": "arn:aws:qapps:us-west-2:0123456789012:application/a929ecd6-5765-4ec7-bd3e-2ca90098b18e/qapp/65e7dce7-226a-47f9-b689-22850becef89/session/1fca878e-64c5-4dc4-b1d9-c93effed4e82",
              "status": "COMPLETED",
              "cardStatus": {
                "6fb5b404-3b7b-48a4-8a8b-56406922a606": {
                  "currentState": "COMPLETED",
                  "currentValue": "",
                  "submissions": [
                    {
                      "value": {
                        "d52030f9-6c4b-47a9-a946-377f632c77cc": "red",
                        "18cee4cb-253e-4f87-9154-849fbb98e482": "user1"
                      },
                      "submissionId": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
                      "timestamp": "2023-06-15T14:30:45Z"
                    }
                  ]
                },
                "1e6caeac-b481-45ff-a082-8b9a4a0b72e8": {
                  "currentState": "COMPLETED",
                  "currentValue": "Based on the responses, the most popular color is red, with 1 vote from the user \"user1\"."
                }
              }
            }
          }
```

### `GetQAppSessionMetadata`

- Retrieves the current configuration of a Q App session.
- HTTP: `GET /runtime.getQAppSessionMetadata`
- CLI: `aws qapps get-q-app-session-metadata`
- boto3: `get_q_app_session_metadata` (client `qapps`)
- IAM actions: `qapps:GetQAppSessionMetadata`
- Read-only

Request (`GetQAppSessionMetadataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `sessionId` | string | query `sessionId` | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App session. |

Response (`GetQAppSessionMetadataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | body | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App session. |
| `sessionArn` | string | body |  | The Amazon Resource Name (ARN) of the Q App session. |
| `sessionName` | string | body | length ..100 | The name of the Q App session. |
| `sharingConfiguration` | [SessionSharingConfiguration](shapes-1.md#sessionsharingconfiguration) | body |  | The sharing configuration of the Q App data collection session. |
| `sessionOwner` | boolean | body |  | Indicates whether the current user is the owner of the Q App session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetQAppSessionMetadata`, lines 3068-3085 of the model file, verbatim): Retrieves an existing session metadata for an Amazon Q App

```json
          {
            "title": "Retrieves an existing session metadata for an Amazon Q App",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "sessionId": "56ae47c3-10bc-4c2c-8b27-9b9fe23b3edb"
            },
            "output": {
              "sessionId": "56ae47c3-10bc-4c2c-8b27-9b9fe23b3edb",
              "sessionArn": "arn:aws:qapps:us-west-2:0123456789012:application/cbea8329-41c0-4566-a112-19250921a220/qapp/387ccac9-4717-489f-841f-729b7d7de355/session/56ae47c3-10bc-4c2c-8b27-9b9fe23b3edb",
              "sessionName": "Trip itinerary collection session",
              "sharingConfiguration": {
                "enabled": true,
                "acceptResponses": true,
                "revealCards": false
              },
              "sessionOwner": true
            }
          }
```

### `ImportDocument`

- Uploads a file that can then be used either as a default in a `FileUploadCard` from Q App definition or as a file that is used inside a single Q App run. The purpose of the document is determined by a scope parameter that indicates whether it is at the app definition level or at the app session level.
- HTTP: `POST /apps.importDocument`
- CLI: `aws qapps import-document`
- boto3: `import_document` (client `qapps`)
- IAM actions: `qapps:ImportDocument`

Request (`ImportDocumentInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `cardId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the card the file is associated with. |
| `appId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App the file is associated with. |
| `fileContentsBase64` | string | body | yes |  | The base64-encoded contents of the file to upload. |
| `fileName` | string | body | yes | length ..100 | The name of the file being uploaded. |
| `scope` | [DocumentScope](shapes-1.md#documentscope) | body | yes |  | Whether the file is associated with a Q App definition or a specific Q App session. |
| `sessionId` | string | body | no | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App session the file is associated with, if applicable. |

Response (`ImportDocumentOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `fileId` | string | body |  | The unique identifier assigned to the uploaded file. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ContentTooLargeException`](shapes-1.md#contenttoolargeexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ImportDocument`, lines 3256-3270 of the model file, verbatim): Upload a file to a specific session

```json
          {
            "title": "Upload a file to a specific session",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "fileContentsBase64": "data:text/plain;base64,SomeFileEncodedInBase64",
              "fileName": "myFile.txt",
              "cardId": "82f69028-22a9-4bea-8727-0eabf58e9fed",
              "appId": "4263767c-d889-4cb2-a8f6-8b649bc66af0",
              "scope": "SESSION",
              "sessionId": "4f0e5b87-9d38-41cd-9eb4-ebce2f2917cc"
            },
            "output": {
              "fileId": "412aa1b4-341c-45af-936d-da52f8a1a3b4"
            }
          },
```

Example from the model (`smithy.api#examples` of `ImportDocument`, lines 3271-3284 of the model file, verbatim): Upload a file into a application

```json
          {
            "title": "Upload a file into a application",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "fileContentsBase64": "data:text/plain;base64,SomeFileEncodedInBase64",
              "fileName": "anApplicationFile.txt",
              "appId": "4263767c-d889-4cb2-a8f6-8b649bc66af0",
              "cardId": "7a11f34b-42d4-4bc8-b668-ae4a788dae1e",
              "scope": "APPLICATION"
            },
            "output": {
              "fileId": "bc1a0cc9-076a-4e82-9a6c-f4d2d8a22489"
            }
          }
```

### `ListCategories`

- Lists the categories of a Amazon Q Business application environment instance. For more information, see [Custom labels for Amazon Q Apps](https://docs.aws.amazon.com/amazonq/latest/qbusiness-ug/qapps-custom-labels.html).
- HTTP: `GET /catalog.listCategories`
- CLI: `aws qapps list-categories`
- boto3: `list_categories` (client `qapps`)
- IAM actions: `qapps:ListCategories`
- Read-only

Request (`ListCategoriesInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |

Response (`ListCategoriesOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `categories` | list<[Category](shapes-1.md#category)> | body | length ..10 | The categories of a Amazon Q Business application environment instance. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListCategories`, lines 3563-3584 of the model file, verbatim): List categories available for the library items in this instance

```json
          {
            "title": "List categories available for the library items in this instance",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f"
            },
            "output": {
              "categories": [
                {
                  "id": "549abfe0-f5c4-45a2-bb9b-c05987a49c6d",
                  "title": "HR",
                  "color": "#FF6600",
                  "appCount": 10
                },
                {
                  "id": "18cbebaa-196a-4aa5-a840-88d548e07f8f",
                  "title": "Marketing",
                  "color": "#FFFF00",
                  "appCount": 11
                }
              ]
            }
          }
```

### `ListLibraryItems`

- Lists the library items for Amazon Q Apps that are published and available for users in your Amazon Web Services account.
- HTTP: `GET /catalog.list`
- CLI: `aws qapps list-library-items`
- boto3: `list_library_items` (client `qapps`)
- IAM actions: `qapps:ListLibraryItems`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `libraryItems`, pageSize `limit`
- Read-only

Request (`ListLibraryItemsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `limit` | integer | query `limit` | no | range 1..100 | The maximum number of library items to return in the response. |
| `nextToken` | string | query `nextToken` | no | length ..300 | The token to request the next page of results. |
| `categoryId` | string | query `categoryId` | no | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | Optional category to filter the library items by. |

Response (`ListLibraryItemsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `libraryItems` | list<[LibraryItemMember](shapes-1.md#libraryitemmember)> | body |  | The list of library items meeting the request criteria. |
| `nextToken` | string | body |  | The token to use to request the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListQAppSessionData`

- Lists the collected data of a Q App data collection session.
- HTTP: `GET /runtime.listQAppSessionData`
- CLI: `aws qapps list-q-app-session-data`
- boto3: `list_q_app_session_data` (client `qapps`)
- IAM actions: `qapps:ListQAppSessionData`
- Read-only

Request (`ListQAppSessionDataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `sessionId` | string | query `sessionId` | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App data collection session. |

Response (`ListQAppSessionDataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | body | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App data collection session. |
| `sessionArn` | string | body |  | The Amazon Resource Name (ARN) of the Q App data collection session. |
| `sessionData` | list<[QAppSessionData](shapes-1.md#qappsessiondata)> | body |  | The collected responses of a Q App session. |
| `nextToken` | string | body |  | The pagination token that indicates the next set of results to retrieve. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListQApps`

- Lists the Amazon Q Apps owned by or associated with the user either because they created it or because they used it from the library in the past. The user identity is extracted from the credentials used to invoke this operation..
- HTTP: `GET /apps.list`
- CLI: `aws qapps list-q-apps`
- boto3: `list_q_apps` (client `qapps`)
- IAM actions: `qapps:ListQApps`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `apps`, pageSize `limit`
- Read-only

Request (`ListQAppsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `limit` | integer | query `limit` | no | range 1..100 | The maximum number of Q Apps to return in the response. |
| `nextToken` | string | query `nextToken` | no | length ..300 | The token to request the next page of results. |

Response (`ListQAppsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `apps` | list<[UserAppItem](shapes-1.md#userappitem)> | body |  | The list of Amazon Q Apps meeting the request criteria. |
| `nextToken` | string | body |  | The token to use to request the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListTagsForResource`

- Lists the tags associated with an Amazon Q Apps resource.
- HTTP: `GET /tags/{resourceARN}`
- CLI: `aws qapps list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `qapps`)
- IAM actions: not listed in the Service Authorization Reference
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceARN` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource whose tags should be listed. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body |  | The list of tags that are assigned to the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 4102-4112 of the model file, verbatim): A call to list tags for a resource

```json
          {
            "title": "A call to list tags for a resource",
            "input": {
              "resourceARN": "arn:aws:qapps:us-west-2:123456789012:application/3642ba81-344c-42fd-a480-9119a5a5f26b/qapp/7212ff04-de7b-4831-bd80-45d6975ba1b0"
            },
            "output": {
              "tags": {
                "department": "HR"
              }
            }
          }
```

### `PredictQApp`

- Generates an Amazon Q App definition based on either a conversation or a problem statement provided as input.The resulting app definition can be used to call `CreateQApp`. This API doesn't create Amazon Q Apps directly.
- HTTP: `POST /apps.predictQApp`
- CLI: `aws qapps predict-q-app`
- boto3: `predict_q_app` (client `qapps`)
- IAM actions: `qapps:PredictQApp`

Request (`PredictQAppInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `options` | [PredictQAppInputOptions](shapes-1.md#predictqappinputoptions) | body | no |  | The input to generate the Q App definition from, either a conversation or problem statement. |

Response (`PredictQAppOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `app` | [PredictAppDefinition](shapes-1.md#predictappdefinition) | body |  | The generated Q App definition. |
| `problemStatement` | string | body |  | The problem statement extracted from the input conversation, if provided. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartQAppSession`

- Starts a new session for an Amazon Q App, allowing inputs to be provided and the app to be run.<br>Note:<br>Each Q App session will be condensed into a single conversation in the web experience.
- HTTP: `POST /runtime.startQAppSession`
- CLI: `aws qapps start-q-app-session`
- boto3: `start_q_app_session` (client `qapps`)
- IAM actions: `qapps:StartQAppSession`

Request (`StartQAppSessionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `appId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App to start a session for. |
| `appVersion` | integer | body | yes | range 0..2147483647 | The version of the Q App to use for the session. |
| `initialValues` | list<[CardValue](shapes-1.md#cardvalue)> | body | no | length ..20 | Optional initial input values to provide for the Q App session. |
| `sessionId` | string | body | no |  | The unique identifier of the a Q App session. |
| `tags` | map<string, string> | body | no |  | Optional tags to associate with the new Q App session. |

Response (`StartQAppSessionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | body |  | The unique identifier of the new or retrieved Q App session. |
| `sessionArn` | string | body |  | The Amazon Resource Name (ARN) of the new Q App session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `StartQAppSession`, lines 5956-5973 of the model file, verbatim): Start a session for an Amazon Q App using version 1, passing in initial values for one card

```json
          {
            "title": "Start a session for an Amazon Q App using version 1, passing in initial values for one card",
            "input": {
              "instanceId": "4cc5e4c2-d2a2-4188-a114-9ca125b4aedc",
              "appId": "65e7dce7-226a-47f9-b689-22850becef89",
              "appVersion": 1,
              "initialValues": [
                {
                  "cardId": "6fb5b404-3b7b-48a4-8a8b-56406922a606",
                  "value": "What is the circumference of Earth?"
                }
              ]
            },
            "output": {
              "sessionId": "1fca878e-64c5-4dc4-b1d9-c93effed4e82",
              "sessionArn": "arn:aws:qapps:us-west-2:0123456789012:application/a929ecd6-5765-4ec7-bd3e-2ca90098b18e/qapp/65e7dce7-226a-47f9-b689-22850becef89/session/1fca878e-64c5-4dc4-b1d9-c93effed4e82"
            }
          }
```

### `StopQAppSession`

- Stops an active session for an Amazon Q App.This deletes all data related to the session and makes it invalid for future uses. The results of the session will be persisted as part of the conversation.
- HTTP: `POST /runtime.deleteMiniAppRun`
- CLI: `aws qapps stop-q-app-session`
- boto3: `stop_q_app_session` (client `qapps`)
- IAM actions: `qapps:StopQAppSession`

Request (`StopQAppSessionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `sessionId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App session to stop. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Associates tags with an Amazon Q Apps resource.
- HTTP: `POST /tags/{resourceARN}`
- CLI: `aws qapps tag-resource`
- boto3: `tag_resource` (client `qapps`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceARN` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource to tag. |
| `tags` | map<string, string> | body | yes |  | The tags to associate with the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 6255-6263 of the model file, verbatim): A call to tag a resource

```json
          {
            "title": "A call to tag a resource",
            "input": {
              "resourceARN": "arn:aws:qapps:us-west-2:123456789012:application/3642ba81-344c-42fd-a480-9119a5a5f26b/qapp/7212ff04-de7b-4831-bd80-45d6975ba1b0",
              "tags": {
                "department": "HR"
              }
            }
          }
```

### `UntagResource`

- Disassociates tags from an Amazon Q Apps resource.
- HTTP: `DELETE /tags/{resourceARN}`
- CLI: `aws qapps untag-resource`
- boto3: `untag_resource` (client `qapps`)
- IAM actions: not listed in the Service Authorization Reference
- Idempotent

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceARN` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource to disassociate the tag from. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..200 | The keys of the tags to disassociate from the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 6515-6523 of the model file, verbatim): A call to untag a resource

```json
          {
            "title": "A call to untag a resource",
            "input": {
              "resourceARN": "arn:aws:qapps:us-west-2:123456789012:application/3642ba81-344c-42fd-a480-9119a5a5f26b/qapp/7212ff04-de7b-4831-bd80-45d6975ba1b0",
              "tagKeys": [
                "department"
              ]
            }
          }
```

### `UpdateLibraryItem`

- Updates the library item for an Amazon Q App.
- HTTP: `POST /catalog.updateItem`
- CLI: `aws qapps update-library-item`
- boto3: `update_library_item` (client `qapps`)
- IAM actions: `qapps:UpdateLibraryItem`

Request (`UpdateLibraryItemInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `libraryItemId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the library item to update. |
| `status` | [LibraryItemStatus](shapes-1.md#libraryitemstatus) | body | no |  | The new status to set for the library item, such as "Published" or "Hidden". |
| `categories` | list<string> | body | no | length ..3 | The new categories to associate with the library item. |

Response (`UpdateLibraryItemOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `libraryItemId` | string | body | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the updated library item. |
| `appId` | string | body | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App associated with the library item. |
| `appVersion` | integer | body | range 0..2147483647 | The version of the Q App associated with the library item. |
| `categories` | list<[Category](shapes-1.md#category)> | body | length ..3 | The categories associated with the updated library item. |
| `status` | string | body |  | The new status of the updated library item. |
| `createdAt` | timestamp | body |  | The date and time the library item was originally created. |
| `createdBy` | string | body |  | The user who originally created the library item. |
| `updatedAt` | timestamp | body |  | The date and time the library item was last updated. |
| `updatedBy` | string | body |  | The user who last updated the library item. |
| `ratingCount` | integer | body |  | The number of ratings the library item has received. |
| `isRatedByUser` | boolean | body |  | Whether the current user has rated the library item. |
| `userCount` | integer | body |  | The number of users who have the associated Q App. |
| `isVerified` | boolean | body |  | Indicates whether the library item has been verified. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateLibraryItem`, lines 6597-6630 of the model file, verbatim): Sets the status of a library item to DISABLED

```json
          {
            "title": "Sets the status of a library item to DISABLED",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "libraryItemId": "cb9ecf72-8563-450d-9db9-994f98297316",
              "status": "DISABLED"
            },
            "output": {
              "libraryItemId": "cb9ecf72-8563-450d-9db9-994f98297316",
              "appId": "7a11f34b-42d4-4bc8-b668-ae4a788dae1e",
              "appVersion": 6,
              "categories": [
                {
                  "id": "9c871ed4-1c41-4065-aefe-321cd4b61cf8",
                  "title": "HR"
                },
                {
                  "id": "fdc4b483-c4e2-44c9-b4b2-6c850bbdb579",
                  "title": "General"
                },
                {
                  "id": "c1c4e374-118c-446f-81fb-cba6225d88da",
                  "title": "IT"
                }
              ],
              "status": "DISABLED",
              "isVerified": false,
              "createdAt": "2024-05-21T23:17:27.350Z",
              "createdBy": "a841e300-40c1-7062-fa34-5b46dadbbaac",
              "updatedAt": "2024-05-28T19:43:48.577Z",
              "updatedBy": "a841e300-40c1-7062-fa34-5b46dadbbaac",
              "ratingCount": 24
            }
          }
```

### `UpdateLibraryItemMetadata`

- Updates the verification status of a library item for an Amazon Q App.
- HTTP: `POST /catalog.updateItemMetadata`
- CLI: `aws qapps update-library-item-metadata`
- boto3: `update_library_item_metadata` (client `qapps`)
- IAM actions: `qapps:UpdateLibraryItemMetadata`
- Idempotent

Request (`UpdateLibraryItemMetadataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `libraryItemId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the updated library item. |
| `isVerified` | boolean | body | no |  | The verification status of the library item |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateLibraryItemMetadata`, lines 6707-6714 of the model file, verbatim): Update a library item to be verified

```json
          {
            "title": "Update a library item to be verified",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "libraryItemId": "cb9ecf72-8563-450d-9db9-994f98297316",
              "isVerified": true
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/qapps/service/2023-11-27/qapps-2023-11-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_qapps.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation (or that every action it maps is documented for another API; see the line below).
- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" entry of these operations lists actions whose own entries in the actions table link to an operation of another API (the reference lists same-named operations of several APIs under one entry); only those actions are left out. `ListTagsForResource`: the entry lists `qapps:ListTagsForResource`; the actions table links `qapps:ListTagsForResource` to https://docs.aws.amazon.com/amazonq/latest/api-reference/API_ListTagsForResource.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation | `TagResource`: the entry lists `qapps:TagResource`; the actions table links `qapps:TagResource` to https://docs.aws.amazon.com/amazonq/latest/api-reference/API_TagResource.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation | `UntagResource`: the entry lists `qapps:UntagResource`; the actions table links `qapps:UntagResource` to https://docs.aws.amazon.com/amazonq/latest/api-reference/API_UntagResource.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `PredictQApp`: `qapps:PredictQApp` (linked to https://docs.aws.amazon.com/amazonq/latest/api-reference/API_qapps_PredictQApp.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/qapps/2023-11-27/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 3 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/qapps/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
