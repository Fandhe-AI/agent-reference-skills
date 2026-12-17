---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appconfigdata/service/2021-11-11/appconfigdata-2021-11-11.json
---

# AWS AppConfig Data operations (appconfigdata)

## Signature / Usage

Operations of `appconfigdata` (sdkId `AppConfigData`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `GetLatestConfiguration`, built from the `smithy.api#http` trait; no values or body.

```http
GET /configuration HTTP/1.1
```

## Options / Props

### `GetLatestConfiguration`

- Retrieves the latest deployed configuration. This API may return empty configuration data if the client already has the latest version. For more information about this API action and to view example CLI commands that show how to use it with the StartConfigurationSession API action, see [Retrieving the configuration](http://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-retrieving-the-configuration) in the AppConfig User Guide.<br>Important:<br>Note the following important information.<br>- Each configuration token is only valid for one call to `GetLatestConfiguration`. The `GetLatestConfiguration` response includes a `NextPollConfigurationToken` that should always replace the token used for the just-completed call in preparation for the next one.<br>- `GetLatestConfiguration` is a priced call. For more information, see [Pricing](https://aws.amazon.com/systems-manager/pricing/).
- HTTP: `GET /configuration` (success 200)
- CLI: `aws appconfigdata get-latest-configuration`
- boto3: `get_latest_configuration` (client `appconfigdata`)
- IAM actions: `appconfig:GetLatestConfiguration`
- Read-only

Request (`GetLatestConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigurationToken` | string | query `configuration_token` | yes | pattern `^\S{1,8192}$` | Token describing the current state of the configuration session. To obtain a token, first call the StartConfigurationSession API. Note that every call to `GetLatestConfiguration` will return a new `ConfigurationToken` (`NextPollConfigurationToken` in the response) and must be provided to subsequent `GetLatestConfiguration` API calls.<br>Important:<br>This token should only be used once. To support long poll use cases, the token is valid for up to 24 hours. If a `GetLatestConfiguration` call uses an expired token, the system returns `BadRequestException`. |

Response (`GetLatestConfigurationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextPollConfigurationToken` | string | header `Next-Poll-Configuration-Token` | pattern `^\S{1,8192}$` | The latest token describing the current state of the configuration session. This must be provided to the next call to `GetLatestConfiguration.`<br>Important:<br>This token should only be used once. To support long poll use cases, the token is valid for up to 24 hours. If a `GetLatestConfiguration` call uses an expired token, the system returns `BadRequestException`. |
| `NextPollIntervalInSeconds` | integer | header `Next-Poll-Interval-In-Seconds` | model default `0` | The amount of time the client should wait before polling for configuration updates again. Use `RequiredMinimumPollIntervalInSeconds` to set the desired poll interval. |
| `ContentType` | string | header `Content-Type` |  | A standard MIME type describing the format of the configuration content. |
| `Configuration` | blob | payload | sensitive | The data of the configuration. This may be empty if the client already has the latest version of configuration. |
| `VersionLabel` | string | header `Version-Label` |  | The user-defined label for the AppConfig hosted configuration version. This attribute doesn't apply if the configuration is not from an AppConfig hosted configuration version. If the client already has the latest version of the configuration data, this value is empty. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

### `StartConfigurationSession`

- Starts a configuration session used to retrieve a deployed configuration. For more information about this API action and to view example CLI commands that show how to use it with the GetLatestConfiguration API action, see [Retrieving the configuration](http://docs.aws.amazon.com/appconfig/latest/userguide/appconfig-retrieving-the-configuration) in the AppConfig User Guide.
- HTTP: `POST /configurationsessions` (success 201)
- CLI: `aws appconfigdata start-configuration-session`
- boto3: `start_configuration_session` (client `appconfigdata`)
- IAM actions: `appconfig:StartConfigurationSession`

Request (`StartConfigurationSessionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ApplicationIdentifier` | string | body | yes | length 1..128 | The application ID or the application name. |
| `EnvironmentIdentifier` | string | body | yes | length 1..128 | The environment ID or the environment name. |
| `ConfigurationProfileIdentifier` | string | body | yes | length 1..128 | The configuration profile ID or the configuration profile name. |
| `RequiredMinimumPollIntervalInSeconds` | integer | body | no | range 15..86400 | Sets a constraint on a session. If you specify a value of, for example, 60 seconds, then the client that established the session can't call GetLatestConfiguration more frequently than every 60 seconds. |

Response (`StartConfigurationSessionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `InitialConfigurationToken` | string | body | pattern `^\S{1,8192}$` | Token encapsulating state about the configuration session. Provide this token to the `GetLatestConfiguration` API to retrieve configuration data.<br>Important:<br>This token should only be used once in your first call to `GetLatestConfiguration`. You must use the new token in the `GetLatestConfiguration` response (`NextPollConfigurationToken`) in each subsequent call to `GetLatestConfiguration`.<br>The `InitialConfigurationToken` and `NextPollConfigurationToken` should only be used once. To support long poll use cases, the tokens are valid for up to 24 hours. If a `GetLatestConfiguration` call uses an expired token, the system returns `BadRequestException`. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/appconfigdata/service/2021-11-11/appconfigdata-2021-11-11.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appconfig.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/appconfigdata/2021-11-11/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/appconfigdata/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
