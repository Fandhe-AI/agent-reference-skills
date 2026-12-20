---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/qapps/service/2023-11-27/qapps-2023-11-27.json
---

# QApps operations (qapps) (part 2/2)

## Signature / Usage

Operations of `qapps` (sdkId `QApps`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `UpdateQApp`

- Updates an existing Amazon Q App, allowing modifications to its title, description, and definition.
- HTTP: `POST /apps.update`
- CLI: `aws qapps update-q-app`
- boto3: `update_q_app` (client `qapps`)
- IAM actions: `qapps:UpdateQApp`

Request (`UpdateQAppInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `appId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App to update. |
| `title` | string | body | no | length ..100; pattern `^[^{}\\"<>]+$` | The new title for the Q App. |
| `description` | string | body | no | length ..500 | The new description for the Q App. |
| `appDefinition` | [AppDefinitionInput](shapes-1.md#appdefinitioninput) | body | no |  | The new definition specifying the cards and flow for the Q App. |

Response (`UpdateQAppOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `appId` | string | body | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the updated Q App. |
| `appArn` | string | body |  | The Amazon Resource Name (ARN) of the updated Q App. |
| `title` | string | body | length ..100; pattern `^[^{}\\"<>]+$` | The new title of the updated Q App. |
| `description` | string | body | length ..500 | The new description of the updated Q App. |
| `initialPrompt` | string | body | length ..10000 | The initial prompt for the updated Q App. |
| `appVersion` | integer | body | range 0..2147483647 | The new version of the updated Q App. |
| `status` | [AppStatus](shapes-1.md#appstatus) | body |  | The status of the updated Q App. |
| `createdAt` | timestamp | body |  | The date and time the Q App was originally created. |
| `createdBy` | string | body |  | The user who originally created the Q App. |
| `updatedAt` | timestamp | body |  | The date and time the Q App was last updated. |
| `updatedBy` | string | body |  | The user who last updated the Q App. |
| `requiredCapabilities` | list<[AppRequiredCapability](shapes-1.md#apprequiredcapability)> | body |  | The capabilities required for the updated Q App. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ContentTooLargeException`](shapes-1.md#contenttoolargeexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateQApp`, lines 6880-6901 of the model file, verbatim): Updating the title of an app

```json
          {
            "title": "Updating the title of an app",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "appId": "7212ff04-de7b-4831-bd80-45d6975ba1b0",
              "title": "This is the new title"
            },
            "output": {
              "appId": "7212ff04-de7b-4831-bd80-45d6975ba1b0",
              "appArn": "arn:aws:qapps:us-west-2:123456789012:app/7212ff04-de7b-4831-bd80-45d6975ba1b0",
              "title": "This is the new title",
              "appVersion": 2,
              "status": "DRAFT",
              "createdAt": "2024-05-14T00:11:54.232Z",
              "createdBy": "a841e300-40c1-7062-fa34-5b46dadbbaac",
              "updatedAt": "2024-05-17T23:15:08.571Z",
              "updatedBy": "a841e300-40c1-7062-fa34-5b46dadbbaac",
              "requiredCapabilities": [
                "CreatorMode"
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdateQApp`, lines 6902-6934 of the model file, verbatim): Updating the app so it has a single q-query card

```json
          {
            "title": "Updating the app so it has a single q-query card",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "appId": "7212ff04-de7b-4831-bd80-45d6975ba1b0",
              "appDefinition": {
                "cards": [
                  {
                    "qQuery": {
                      "type": "q-query",
                      "title": "Trip Ideas",
                      "id": "18870b94-1e63-40e0-8c12-669c90ac5acc",
                      "prompt": "Recommend me an itinerary for a trip"
                    }
                  }
                ]
              }
            },
            "output": {
              "appId": "7212ff04-de7b-4831-bd80-45d6975ba1b0",
              "appArn": "arn:aws:qapps:us-west-2:123456789012:app/7212ff04-de7b-4831-bd80-45d6975ba1b0",
              "title": "Previous Title Stays the Same",
              "appVersion": 99,
              "status": "DRAFT",
              "createdAt": "2024-05-14T00:11:54.232Z",
              "createdBy": "a841e300-40c1-7062-fa34-5b46dadbbaac",
              "updatedAt": "2024-05-17T23:15:08.571Z",
              "updatedBy": "a841e300-40c1-7062-fa34-5b46dadbbaac",
              "requiredCapabilities": [
                "CreatorMode"
              ]
            }
          }
```

### `UpdateQAppPermissions`

- Updates read permissions for a Amazon Q App in Amazon Q Business application environment instance.
- HTTP: `POST /apps.updateQAppPermissions`
- CLI: `aws qapps update-q-app-permissions`
- boto3: `update_q_app_permissions` (client `qapps`)
- IAM actions: `qapps:UpdateQAppPermissions`

Request (`UpdateQAppPermissionsInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `appId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Amazon Q App for which permissions are being updated. |
| `grantPermissions` | list<[PermissionInput](shapes-1.md#permissioninput)> | body | no | length 0..100 | The list of permissions to grant for the Amazon Q App. |
| `revokePermissions` | list<[PermissionInput](shapes-1.md#permissioninput)> | body | no | length 0..100 | The list of permissions to revoke for the Amazon Q App. |

Response (`UpdateQAppPermissionsOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | body |  | The Amazon Resource Name (ARN) of the Amazon Q App for which permissions were updated. |
| `appId` | string | body |  | The unique identifier of the Amazon Q App for which permissions were updated. |
| `permissions` | list<[PermissionOutput](shapes-1.md#permissionoutput)> | body |  | The updated list of permissions for the Amazon Q App. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateQAppPermissions`, lines 7103-7135 of the model file, verbatim): Grant permissions for the app

```json
          {
            "title": "Grant permissions for the app",
            "input": {
              "instanceId": "01793661-ad73-4c7d-8eaa-1c95a10151c2",
              "appId": "fe0acf86-49e5-4def-a0c2-40ce0cafee14",
              "grantPermissions": [
                {
                  "action": "read",
                  "principal": "user2@example.com"
                }
              ]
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
          },
```

Example from the model (`smithy.api#examples` of `UpdateQAppPermissions`, lines 7136-7161 of the model file, verbatim): Revoke permissions for the app

```json
          {
            "title": "Revoke permissions for the app",
            "input": {
              "instanceId": "01793661-ad73-4c7d-8eaa-1c95a10151c2",
              "appId": "fe0acf86-49e5-4def-a0c2-40ce0cafee14",
              "revokePermissions": [
                {
                  "action": "read",
                  "principal": "user2@example.com"
                }
              ]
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
                }
              ]
            }
          }
```

### `UpdateQAppSession`

- Updates the session for a given Q App `sessionId`. This is only valid when at least one card of the session is in the `WAITING` state. Data for each `WAITING` card can be provided as input. If inputs are not provided, the call will be accepted but session will not move forward. Inputs for cards that are not in the `WAITING` status will be ignored.
- HTTP: `POST /runtime.updateQAppSession`
- CLI: `aws qapps update-q-app-session`
- boto3: `update_q_app_session` (client `qapps`)
- IAM actions: `qapps:UpdateQAppSession`

Request (`UpdateQAppSessionInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `sessionId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App session to provide input for. |
| `values` | list<[CardValue](shapes-1.md#cardvalue)> | body | no | length ..20 | The input values to provide for the current state of the Q App session. |

Response (`UpdateQAppSessionOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | body |  | The unique identifier of the updated Q App session. |
| `sessionArn` | string | body |  | The Amazon Resource Name (ARN) of the updated Q App session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateQAppSessionMetadata`

- Updates the configuration metadata of a session for a given Q App `sessionId`.
- HTTP: `POST /runtime.updateQAppSessionMetadata`
- CLI: `aws qapps update-q-app-session-metadata`
- boto3: `update_q_app_session_metadata` (client `qapps`)
- IAM actions: `qapps:UpdateQAppSessionMetadata`

Request (`UpdateQAppSessionMetadataInput`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `instanceId` | string | header `instance-id` | yes |  | The unique identifier of the Amazon Q Business application environment instance. |
| `sessionId` | string | body | yes | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the Q App session to update configuration for. |
| `sessionName` | string | body | no | length ..100 | The new name for the Q App session. |
| `sharingConfiguration` | [SessionSharingConfiguration](shapes-1.md#sessionsharingconfiguration) | body | yes |  | The new sharing configuration for the Q App data collection session. |

Response (`UpdateQAppSessionMetadataOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `sessionId` | string | body | pattern `^[\da-f]{8}-[\da-f]{4}-[45][\da-f]{3}-[89ABab][\da-f]{3}-[\da-f]{12}$` | The unique identifier of the updated Q App session. |
| `sessionArn` | string | body |  | The Amazon Resource Name (ARN) of the updated Q App session. |
| `sessionName` | string | body | length ..100 | The new name of the updated Q App session. |
| `sharingConfiguration` | [SessionSharingConfiguration](shapes-1.md#sessionsharingconfiguration) | body |  | The new sharing configuration of the updated Q App data collection session. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`UnauthorizedException`](shapes-1.md#unauthorizedexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateQAppSessionMetadata`, lines 7340-7362 of the model file, verbatim): Updates an existing session metadata for an Amazon Q App

```json
          {
            "title": "Updates an existing session metadata for an Amazon Q App",
            "input": {
              "instanceId": "0b95c9c4-89cc-4aa8-9aae-aa91cbec699f",
              "sessionId": "56ae47c3-10bc-4c2c-8b27-9b9fe23b3edb",
              "sessionName": "Trip itinerary collection session",
              "sharingConfiguration": {
                "enabled": true,
                "acceptResponses": true,
                "revealCards": false
              }
            },
            "output": {
              "sessionId": "56ae47c3-10bc-4c2c-8b27-9b9fe23b3edb",
              "sessionArn": "arn:aws:qapps:us-west-2:0123456789012:application/cbea8329-41c0-4566-a112-19250921a220/qapp/387ccac9-4717-489f-841f-729b7d7de355/session/56ae47c3-10bc-4c2c-8b27-9b9fe23b3edb",
              "sessionName": "Trip itinerary collection session",
              "sharingConfiguration": {
                "enabled": true,
                "acceptResponses": true,
                "revealCards": false
              }
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/qapps/service/2023-11-27/qapps-2023-11-27.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_qapps.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/qapps/2023-11-27/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/qapps/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
