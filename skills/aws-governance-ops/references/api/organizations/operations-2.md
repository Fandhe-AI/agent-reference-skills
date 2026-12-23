---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/organizations/service/2016-11-28/organizations-2016-11-28.json
---

# AWS Organizations operations (organizations) (part 2/2)

## Signature / Usage

Operations of `organizations` (sdkId `Organizations`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `ListCreateAccountStatus`

- Lists the account creation requests that match the specified status that is currently being tracked for the organization.<br>Note:<br>When calling List\* operations, always check the `NextToken` response parameter value, even if you receive an empty result set. These operations can occasionally return an empty set of results even when more results are available. Continue making requests until `NextToken` returns null. A null `NextToken` value indicates that you have retrieved all available results.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListCreateAccountStatus`
- CLI: `aws organizations list-create-account-status`
- boto3: `list_create_account_status` (client `organizations`)
- IAM actions: `organizations:ListCreateAccountStatus`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListCreateAccountStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `States` | list<[CreateAccountState](shapes-1.md#createaccountstate)> | no |  | A list of one or more states that you want included in the response. If this parameter isn't present, all requests are included in the response. |
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |

Response (`ListCreateAccountStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CreateAccountStatuses` | list<[CreateAccountStatus](shapes-1.md#createaccountstatus)> |  | A list of objects with details about the requests. Certain elements, such as the accountId number, are present in the output only after the account has been successfully created. |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

Example from the model (`smithy.api#examples` of `ListCreateAccountStatus`, lines 6938-6956 of the model file, verbatim): To get a list of all account creation requests made in the organization

```json
          {
            "title": "To get a list of all account creation requests made in the organization",
            "documentation": "The following example shows a user requesting a list of only the in-progress account creation requests made for the current organization:",
            "input": {
              "States": [
                "IN_PROGRESS"
              ]
            },
            "output": {
              "CreateAccountStatuses": [
                {
                  "State": "IN_PROGRESS",
                  "Id": "car-exampleaccountcreationrequestid2",
                  "RequestedTimestamp": "2017-01-15T13:45:23.01Z",
                  "AccountName": "Production Account"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListCreateAccountStatus`, lines 6957-6977 of the model file, verbatim): To get a list of completed account creation requests made in the organization

```json
          {
            "title": "To get a list of completed account creation requests made in the organization",
            "documentation": "The following example shows a user requesting a list of only the completed account creation requests made for the current organization:",
            "input": {
              "States": [
                "SUCCEEDED"
              ]
            },
            "output": {
              "CreateAccountStatuses": [
                {
                  "Id": "car-exampleaccountcreationrequestid1",
                  "AccountId": "444444444444",
                  "AccountName": "Developer Test Account",
                  "RequestedTimestamp": "2017-01-15T13:45:23.01Z",
                  "State": "SUCCEEDED",
                  "CompletedTimestamp": "2017-01-15T13:45:23.6Z"
                }
              ]
            }
          }
```

### `ListDelegatedAdministrators`

- Lists the Amazon Web Services accounts that are designated as delegated administrators in this organization.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListDelegatedAdministrators`
- CLI: `aws organizations list-delegated-administrators`
- boto3: `list_delegated_administrators` (client `organizations`)
- IAM actions: `organizations:ListDelegatedAdministrators`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DelegatedAdministrators`, pageSize `MaxResults`

Request (`ListDelegatedAdministratorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ServicePrincipal` | string | no | length 1..128; pattern `^[\w+=,.@-]*$` | Specifies a service principal name. If specified, then the operation lists the delegated administrators only for the specified service.<br>If you don't specify a service principal, the operation lists all delegated administrators for all services in your organization. |
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |

Response (`ListDelegatedAdministratorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DelegatedAdministrators` | list<[DelegatedAdministrator](shapes-1.md#delegatedadministrator)> |  | The list of delegated administrators in your organization. |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

### `ListDelegatedServicesForAccount`

- List the Amazon Web Services services for which the specified account is a delegated administrator.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListDelegatedServicesForAccount`
- CLI: `aws organizations list-delegated-services-for-account`
- boto3: `list_delegated_services_for_account` (client `organizations`)
- IAM actions: `organizations:ListDelegatedServicesForAccount`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DelegatedServices`, pageSize `MaxResults`

Request (`ListDelegatedServicesForAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 0..12; pattern `^\d{12}$` | The account ID number of a delegated administrator account in the organization. |
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |

Response (`ListDelegatedServicesForAccountResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DelegatedServices` | list<[DelegatedService](shapes-1.md#delegatedservice)> |  | The services for which the account is a delegated administrator. |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountNotFoundException`](shapes-1.md#accountnotfoundexception), [`AccountNotRegisteredException`](shapes-1.md#accountnotregisteredexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

### `ListEffectivePolicyValidationErrors`

- Lists all the validation errors on an [effective policy](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_effective.html) for a specified account and policy type.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListEffectivePolicyValidationErrors`
- CLI: `aws organizations list-effective-policy-validation-errors`
- boto3: `list_effective_policy_validation_errors` (client `organizations`)
- IAM actions: `organizations:ListEffectivePolicyValidationErrors`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `EffectivePolicyValidationErrors`, pageSize `MaxResults`

Request (`ListEffectivePolicyValidationErrorsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 0..12; pattern `^\d{12}$` | The ID of the account that you want details about. Specifying an organization root or organizational unit (OU) as the target is not supported. |
| `PolicyType` | [EffectivePolicyType](shapes-1.md#effectivepolicytype) | yes |  | The type of policy that you want information about. You can specify one of the following values:<br>- [DECLARATIVE_POLICY_EC2](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_declarative.html)<br>- [BACKUP_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_backup.html)<br>- [TAG_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html)<br>- [CHATBOT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_chatbot.html)<br>- [AISERVICES_OPT_OUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html)<br>- [SECURITYHUB_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub.html)<br>- [UPGRADE_ROLLOUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_upgrade_rollout.html)<br>- [INSPECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_inspector.html)<br>- [BEDROCK_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_bedrock.html)<br>- [S3_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_s3.html)<br>- [NETWORK_SECURITY_DIRECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_network_security_director.html)<br>- [GUARDDUTY_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_guardduty.html)<br>- [SECURITYHUB_CSPM_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub_cspm.html) |
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |

Response (`ListEffectivePolicyValidationErrorsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AccountId` | string | length 0..12; pattern `^\d{12}$` | The ID of the specified account. |
| `PolicyType` | [EffectivePolicyType](shapes-1.md#effectivepolicytype) |  | The specified policy type. One of the following values:<br>- [DECLARATIVE_POLICY_EC2](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_declarative.html)<br>- [BACKUP_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_backup.html)<br>- [TAG_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html)<br>- [CHATBOT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_chatbot.html)<br>- [AISERVICES_OPT_OUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html)<br>- [SECURITYHUB_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub.html)<br>- [UPGRADE_ROLLOUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_upgrade_rollout.html)<br>- [INSPECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_inspector.html)<br>- [BEDROCK_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_bedrock.html)<br>- [S3_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_s3.html)<br>- [NETWORK_SECURITY_DIRECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_network_security_director.html)<br>- [GUARDDUTY_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_guardduty.html)<br>- [SECURITYHUB_CSPM_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub_cspm.html) |
| `Path` | string | pattern `^(o-[a-z0-9]{10,32}\/r-[0-9a-z]{4,32}(\/ou\-[0-9a-z]{4,32}-[a-z0-9]{8,32})*(\/\d{12})*)\/$` | The path in the organization where the specified account exists. |
| `EvaluationTimestamp` | timestamp |  | The time when the latest effective policy was generated for the specified account. |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |
| `EffectivePolicyValidationErrors` | list<[EffectivePolicyValidationError](shapes-1.md#effectivepolicyvalidationerror)> |  | The `EffectivePolicyValidationError` object contains details about the validation errors that occurred when generating or enforcing an effective policy, such as which policies contributed to the error and location of the error. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountNotFoundException`](shapes-1.md#accountnotfoundexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`EffectivePolicyNotFoundException`](shapes-1.md#effectivepolicynotfoundexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

### `ListHandshakesForAccount`

- Lists the recent handshakes that you have received.<br>You can view `CANCELED`, `ACCEPTED`, `DECLINED`, or `EXPIRED` handshakes in API responses for 30 days before they are deleted.<br>You can call this operation from any account in a organization.<br>Note:<br>When calling List\* operations, always check the `NextToken` response parameter value, even if you receive an empty result set. These operations can occasionally return an empty set of results even when more results are available. Continue making requests until `NextToken` returns null. A null `NextToken` value indicates that you have retrieved all available results.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListHandshakesForAccount`
- CLI: `aws organizations list-handshakes-for-account`
- boto3: `list_handshakes_for_account` (client `organizations`)
- IAM actions: `organizations:ListHandshakesForAccount`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListHandshakesForAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [HandshakeFilter](shapes-1.md#handshakefilter) | no |  | A `HandshakeFilter` object. Contains the filer used to select the handshakes for an operation. |
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |

Response (`ListHandshakesForAccountResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Handshakes` | list<[Handshake](shapes-1.md#handshake)> |  | An array of `Handshake`objects. Contains details for a handshake. |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListHandshakesForAccount`, lines 7366-7415 of the model file, verbatim): To retrieve a list of the handshakes sent to an account

```json
          {
            "title": "To retrieve a list of the handshakes sent to an account",
            "documentation": "The following example shows you how to get a list of handshakes that are associated with the account of the credentials used to call the operation:",
            "output": {
              "Handshakes": [
                {
                  "Action": "INVITE",
                  "Arn": "arn:aws:organizations::111111111111:handshake/o-exampleorgid/invite/h-examplehandshakeid111",
                  "ExpirationTimestamp": "2017-01-28T14:35:23.3Z",
                  "Id": "h-examplehandshakeid111",
                  "Parties": [
                    {
                      "Id": "o-exampleorgid",
                      "Type": "ORGANIZATION"
                    },
                    {
                      "Id": "juan@example.com",
                      "Type": "EMAIL"
                    }
                  ],
                  "RequestedTimestamp": "2017-01-13T14:35:23.3Z",
                  "Resources": [
                    {
                      "Resources": [
                        {
                          "Type": "MASTER_EMAIL",
                          "Value": "bill@amazon.com"
                        },
                        {
                          "Type": "MASTER_NAME",
                          "Value": "Org Master Account"
                        },
                        {
                          "Type": "ORGANIZATION_FEATURE_SET",
                          "Value": "FULL"
                        }
                      ],
                      "Type": "ORGANIZATION",
                      "Value": "o-exampleorgid"
                    },
                    {
                      "Type": "EMAIL",
                      "Value": "juan@example.com"
                    }
                  ],
                  "State": "OPEN"
                }
              ]
            }
          }
```

### `ListHandshakesForOrganization`

- Lists the recent handshakes that you have sent.<br>You can view `CANCELED`, `ACCEPTED`, `DECLINED`, or `EXPIRED` handshakes in API responses for 30 days before they are deleted.<br>You can only call this operation from the management account or a member account that is a delegated administrator.<br>Note:<br>When calling List\* operations, always check the `NextToken` response parameter value, even if you receive an empty result set. These operations can occasionally return an empty set of results even when more results are available. Continue making requests until `NextToken` returns null. A null `NextToken` value indicates that you have retrieved all available results.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListHandshakesForOrganization`
- CLI: `aws organizations list-handshakes-for-organization`
- boto3: `list_handshakes_for_organization` (client `organizations`)
- IAM actions: `organizations:ListHandshakesForOrganization`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListHandshakesForOrganizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [HandshakeFilter](shapes-1.md#handshakefilter) | no |  | A `HandshakeFilter` object. Contains the filer used to select the handshakes for an operation. |
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |

Response (`ListHandshakesForOrganizationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Handshakes` | list<[Handshake](shapes-1.md#handshake)> |  | An array of `Handshake`objects. Contains details for a handshake. |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListHandshakesForOrganization`, lines 7501-7592 of the model file, verbatim): To retrieve a list of the handshakes associated with an organization

```json
          {
            "title": "To retrieve a list of the handshakes associated with an organization",
            "documentation": "The following example shows you how to get a list of handshakes associated with the current organization:",
            "output": {
              "Handshakes": [
                {
                  "Action": "INVITE",
                  "Arn": "arn:aws:organizations::111111111111:handshake/o-exampleorgid/invite/h-examplehandshakeid111",
                  "ExpirationTimestamp": "2017-01-28T14:35:23.3Z",
                  "Id": "h-examplehandshakeid111",
                  "Parties": [
                    {
                      "Id": "o-exampleorgid",
                      "Type": "ORGANIZATION"
                    },
                    {
                      "Id": "juan@example.com",
                      "Type": "EMAIL"
                    }
                  ],
                  "RequestedTimestamp": "2017-01-13T14:35:23.3Z",
                  "Resources": [
                    {
                      "Resources": [
                        {
                          "Type": "MASTER_EMAIL",
                          "Value": "bill@amazon.com"
                        },
                        {
                          "Type": "MASTER_NAME",
                          "Value": "Org Master Account"
                        },
                        {
                          "Type": "ORGANIZATION_FEATURE_SET",
                          "Value": "FULL"
                        }
                      ],
                      "Type": "ORGANIZATION",
                      "Value": "o-exampleorgid"
                    },
                    {
                      "Type": "EMAIL",
                      "Value": "juan@example.com"
                    }
                  ],
                  "State": "OPEN"
                },
                {
                  "Action": "INVITE",
                  "State": "ACCEPTED",
                  "Arn": "arn:aws:organizations::111111111111:handshake/o-exampleorgid/invite/h-examplehandshakeid111",
                  "ExpirationTimestamp": "2017-01-28T14:35:23.3Z",
                  "Id": "h-examplehandshakeid222",
                  "Parties": [
                    {
                      "Id": "o-exampleorgid",
                      "Type": "ORGANIZATION"
                    },
                    {
                      "Id": "anika@example.com",
                      "Type": "EMAIL"
                    }
                  ],
                  "RequestedTimestamp": "2017-01-13T14:35:23.3Z",
                  "Resources": [
                    {
                      "Resources": [
                        {
                          "Type": "MASTER_EMAIL",
                          "Value": "bill@example.com"
                        },
                        {
                          "Type": "MASTER_NAME",
                          "Value": "Master Account"
                        }
                      ],
                      "Type": "ORGANIZATION",
                      "Value": "o-exampleorgid"
                    },
                    {
                      "Type": "EMAIL",
                      "Value": "anika@example.com"
                    },
                    {
                      "Type": "NOTES",
                      "Value": "This is an invitation to Anika's account to join Bill's organization."
                    }
                  ]
                }
              ]
            }
          }
```

### `ListInboundResponsibilityTransfers`

- Lists transfers that allow you to manage the specified responsibilities for another organization. This operation returns both transfer invitations and transfers.<br>Note:<br>When calling List\* operations, always check the `NextToken` response parameter value, even if you receive an empty result set. These operations can occasionally return an empty set of results even when more results are available. Continue making requests until `NextToken` returns null. A null `NextToken` value indicates that you have retrieved all available results.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListInboundResponsibilityTransfers`
- CLI: `aws organizations list-inbound-responsibility-transfers`
- boto3: `list_inbound_responsibility_transfers` (client `organizations`)
- IAM actions: `organizations:ListInboundResponsibilityTransfers`

Request (`ListInboundResponsibilityTransfersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ResponsibilityTransferType](shapes-1.md#responsibilitytransfertype) | yes |  | The type of responsibility. Currently, only `BILLING` is supported. |
| `Id` | string | no | pattern `^rt-[0-9a-z]{8,32}$` | ID for the transfer. |
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |

Response (`ListInboundResponsibilityTransfersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResponsibilityTransfers` | list<[ResponsibilityTransfer](shapes-1.md#responsibilitytransfer)> |  | A `ResponsibilityTransfers` object. Contains details for a transfer. |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResponsibilityTransferNotFoundException`](shapes-1.md#responsibilitytransfernotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

### `ListOrganizationalUnitsForParent`

- Lists the organizational units (OUs) in a parent organizational unit or root.<br>Note:<br>When calling List\* operations, always check the `NextToken` response parameter value, even if you receive an empty result set. These operations can occasionally return an empty set of results even when more results are available. Continue making requests until `NextToken` returns null. A null `NextToken` value indicates that you have retrieved all available results.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListOrganizationalUnitsForParent`
- CLI: `aws organizations list-organizational-units-for-parent`
- boto3: `list_organizational_units_for_parent` (client `organizations`)
- IAM actions: `organizations:ListOrganizationalUnitsForParent`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListOrganizationalUnitsForParentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ParentId` | string | yes | length 0..100; pattern `^(r-[0-9a-z]{4,32})\|(ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | ID for the root or OU whose child OUs you want to list.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a parent ID string requires one of the following:<br>- Root - A string that begins with "r-" followed by from 4 to 32 lowercase letters or digits.<br>- Organizational unit (OU) - A string that begins with "ou-" followed by from 4 to 32 lowercase letters or digits (the ID of the root that the OU is in). This string is followed by a second "-" dash and from 8 to 32 additional lowercase letters or digits. |
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |

Response (`ListOrganizationalUnitsForParentResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationalUnits` | list<[OrganizationalUnit](shapes-1.md#organizationalunit)> |  | A list of the OUs in the specified root or parent OU. |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ParentNotFoundException`](shapes-1.md#parentnotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListOrganizationalUnitsForParent`, lines 7769-7789 of the model file, verbatim): To retrieve a list of all of the child OUs in a parent root or OU

```json
          {
            "title": "To retrieve a list of all of the child OUs in a parent root or OU",
            "documentation": "The following example shows how to get a list of OUs in a specified root:/n/n",
            "input": {
              "ParentId": "r-examplerootid111"
            },
            "output": {
              "OrganizationalUnits": [
                {
                  "Id": "ou-examplerootid111-exampleouid111",
                  "Arn": "arn:aws:organizations::111111111111:ou/o-exampleorgid/ou-examlerootid111-exampleouid111",
                  "Name": "Development"
                },
                {
                  "Id": "ou-examplerootid111-exampleouid222",
                  "Arn": "arn:aws:organizations::111111111111:ou/o-exampleorgid/ou-examlerootid111-exampleouid222",
                  "Name": "Production"
                }
              ]
            }
          }
```

### `ListOutboundResponsibilityTransfers`

- Lists transfers that allow an account outside your organization to manage the specified responsibilities for your organization. This operation returns both transfer invitations and transfers.<br>Note:<br>When calling List\* operations, always check the `NextToken` response parameter value, even if you receive an empty result set. These operations can occasionally return an empty set of results even when more results are available. Continue making requests until `NextToken` returns null. A null `NextToken` value indicates that you have retrieved all available results.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListOutboundResponsibilityTransfers`
- CLI: `aws organizations list-outbound-responsibility-transfers`
- boto3: `list_outbound_responsibility_transfers` (client `organizations`)
- IAM actions: `organizations:ListOutboundResponsibilityTransfers`

Request (`ListOutboundResponsibilityTransfersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ResponsibilityTransferType](shapes-1.md#responsibilitytransfertype) | yes |  | The type of responsibility. Currently, only `BILLING` is supported. |
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |

Response (`ListOutboundResponsibilityTransfersResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResponsibilityTransfers` | list<[ResponsibilityTransfer](shapes-1.md#responsibilitytransfer)> |  | An array of `ResponsibilityTransfer` objects. Contains details for a transfer. |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

### `ListParents`

- Lists the root or organizational units (OUs) that serve as the immediate parent of the specified child OU or account. This operation, along with ListChildren enables you to traverse the tree structure that makes up this root.<br>Note:<br>When calling List\* operations, always check the `NextToken` response parameter value, even if you receive an empty result set. These operations can occasionally return an empty set of results even when more results are available. Continue making requests until `NextToken` returns null. A null `NextToken` value indicates that you have retrieved all available results.<br>You can only call this operation from the management account or a member account that is a delegated administrator.<br>Note:<br>In the current release, a child can have only a single parent.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListParents`
- CLI: `aws organizations list-parents`
- boto3: `list_parents` (client `organizations`)
- IAM actions: `organizations:ListParents`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListParentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ChildId` | string | yes | length 0..100; pattern `^(\d{12})\|(ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | ID for the OU or account whose parent containers you want to list. Don't specify a root.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a child ID string requires one of the following:<br>- Account - A string that consists of exactly 12 digits.<br>- Organizational unit (OU) - A string that begins with "ou-" followed by from 4 to 32 lowercase letters or digits (the ID of the root that contains the OU). This string is followed by a second "-" dash and from 8 to 32 additional lowercase letters or digits. |
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |

Response (`ListParentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Parents` | list<[Parent](shapes-1.md#parent)> |  | A list of parents for the specified child account or OU. |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ChildNotFoundException`](shapes-1.md#childnotfoundexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListParents`, lines 7958-7972 of the model file, verbatim): To retrieve a list of all of the parents of a child OU or account

```json
          {
            "title": "To retrieve a list of all of the parents of a child OU or account",
            "documentation": "The following example shows how to list the root or OUs that contain account 444444444444:/n/n",
            "input": {
              "ChildId": "444444444444"
            },
            "output": {
              "Parents": [
                {
                  "Id": "ou-examplerootid111-exampleouid111",
                  "Type": "ORGANIZATIONAL_UNIT"
                }
              ]
            }
          }
```

### `ListPolicies`

- Retrieves the list of all policies in an organization of a specified type.<br>Note:<br>When calling List\* operations, always check the `NextToken` response parameter value, even if you receive an empty result set. These operations can occasionally return an empty set of results even when more results are available. Continue making requests until `NextToken` returns null. A null `NextToken` value indicates that you have retrieved all available results.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListPolicies`
- CLI: `aws organizations list-policies`
- boto3: `list_policies` (client `organizations`)
- IAM actions: `organizations:ListPolicies`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListPoliciesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Filter` | [PolicyType](shapes-1.md#policytype) | yes |  | Specifies the type of policy that you want to include in the response. You must specify one of the following values:<br>- [SERVICE_CONTROL_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scp.html)<br>- [RESOURCE_CONTROL_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html)<br>- [DECLARATIVE_POLICY_EC2](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_declarative.html)<br>- [BACKUP_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_backup.html)<br>- [TAG_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html)<br>- [CHATBOT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_chatbot.html)<br>- [AISERVICES_OPT_OUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html)<br>- [SECURITYHUB_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub.html)<br>- [UPGRADE_ROLLOUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_upgrade_rollout.html)<br>- [INSPECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_inspector.html)<br>- [BEDROCK_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_bedrock.html)<br>- [S3_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_s3.html)<br>- [NETWORK_SECURITY_DIRECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_network_security_director.html)<br>- [GUARDDUTY_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_guardduty.html)<br>- [SECURITYHUB_CSPM_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub_cspm.html) |
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |

Response (`ListPoliciesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policies` | list<[PolicySummary](shapes-1.md#policysummary)> |  | A list of policies that match the filter criteria in the request. The output list doesn't include the policy contents. To see the content for a policy, see DescribePolicy. |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

Example from the model (`smithy.api#examples` of `ListPolicies`, lines 8059-8093 of the model file, verbatim): To retrieve a list policies in the organization

```json
          {
            "title": "To retrieve a list policies in the organization",
            "documentation": "The following example shows how to get a list of service control policies (SCPs):/n/n",
            "input": {
              "Filter": "SERVICE_CONTROL_POLICY"
            },
            "output": {
              "Policies": [
                {
                  "Type": "SERVICE_CONTROL_POLICY",
                  "Name": "AllowAllS3Actions",
                  "AwsManaged": false,
                  "Id": "p-examplepolicyid111",
                  "Arn": "arn:aws:organizations::111111111111:policy/o-exampleorgid/service_control_policy/p-examplepolicyid111",
                  "Description": "Enables account admins to delegate permissions for any S3 actions to users and roles in their accounts."
                },
                {
                  "Type": "SERVICE_CONTROL_POLICY",
                  "Name": "AllowAllEC2Actions",
                  "AwsManaged": false,
                  "Id": "p-examplepolicyid222",
                  "Arn": "arn:aws:organizations::111111111111:policy/o-exampleorgid/service_control_policy/p-examplepolicyid222",
                  "Description": "Enables account admins to delegate permissions for any EC2 actions to users and roles in their accounts."
                },
                {
                  "Type": "SERVICE_CONTROL_POLICY",
                  "AwsManaged": true,
                  "Description": "Allows access to every operation",
                  "Id": "p-FullAWSAccess",
                  "Arn": "arn:aws:organizations::aws:policy/service_control_policy/p-FullAWSAccess",
                  "Name": "FullAWSAccess"
                }
              ]
            }
          }
```

### `ListPoliciesForTarget`

- Lists the policies that are directly attached to the specified target root, organizational unit (OU), or account. You must specify the policy type that you want included in the returned list.<br>Note:<br>When calling List\* operations, always check the `NextToken` response parameter value, even if you receive an empty result set. These operations can occasionally return an empty set of results even when more results are available. Continue making requests until `NextToken` returns null. A null `NextToken` value indicates that you have retrieved all available results.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListPoliciesForTarget`
- CLI: `aws organizations list-policies-for-target`
- boto3: `list_policies_for_target` (client `organizations`)
- IAM actions: `organizations:ListPoliciesForTarget`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListPoliciesForTargetRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TargetId` | string | yes | length 0..100; pattern `^(r-[0-9a-z]{4,32})\|(\d{12})\|(ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | ID for the root, organizational unit, or account whose policies you want to list.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a target ID string requires one of the following:<br>- Root - A string that begins with "r-" followed by from 4 to 32 lowercase letters or digits.<br>- Account - A string that consists of exactly 12 digits.<br>- Organizational unit (OU) - A string that begins with "ou-" followed by from 4 to 32 lowercase letters or digits (the ID of the root that the OU is in). This string is followed by a second "-" dash and from 8 to 32 additional lowercase letters or digits. |
| `Filter` | [PolicyType](shapes-1.md#policytype) | yes |  | The type of policy that you want to include in the returned list. You must specify one of the following values:<br>- [SERVICE_CONTROL_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scp.html)<br>- [RESOURCE_CONTROL_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_rcps.html)<br>- [DECLARATIVE_POLICY_EC2](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_declarative.html)<br>- [BACKUP_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_backup.html)<br>- [TAG_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_tag-policies.html)<br>- [CHATBOT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_chatbot.html)<br>- [AISERVICES_OPT_OUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_ai-opt-out.html)<br>- [SECURITYHUB_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub.html)<br>- [UPGRADE_ROLLOUT_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_upgrade_rollout.html)<br>- [INSPECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_inspector.html)<br>- [BEDROCK_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_bedrock.html)<br>- [S3_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_s3.html)<br>- [NETWORK_SECURITY_DIRECTOR_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_network_security_director.html)<br>- [GUARDDUTY_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_guardduty.html)<br>- [SECURITYHUB_CSPM_POLICY](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_security_hub_cspm.html) |
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |

Response (`ListPoliciesForTargetResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policies` | list<[PolicySummary](shapes-1.md#policysummary)> |  | The list of policies that match the criteria in the request. |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TargetNotFoundException`](shapes-1.md#targetnotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

Example from the model (`smithy.api#examples` of `ListPoliciesForTarget`, lines 8136-8155 of the model file, verbatim): To retrieve a list policies attached to a root, OU, or account

```json
          {
            "title": "To retrieve a list policies attached to a root, OU, or account",
            "documentation": "The following example shows how to get a list of all service control policies (SCPs) of the type specified by the Filter parameter, that are directly attached to an account. The returned list does not include policies that apply to the account because of inheritance from its location in an OU hierarchy:/n/n",
            "input": {
              "Filter": "SERVICE_CONTROL_POLICY",
              "TargetId": "444444444444"
            },
            "output": {
              "Policies": [
                {
                  "Type": "SERVICE_CONTROL_POLICY",
                  "Name": "AllowAllEC2Actions",
                  "AwsManaged": false,
                  "Id": "p-examplepolicyid222",
                  "Arn": "arn:aws:organizations::111111111111:policy/o-exampleorgid/service_control_policy/p-examplepolicyid222",
                  "Description": "Enables account admins to delegate permissions for any EC2 actions to users and roles in their accounts."
                }
              ]
            }
          }
```

### `ListRoots`

- Lists the roots that are defined in the current organization.<br>Note:<br>When calling List\* operations, always check the `NextToken` response parameter value, even if you receive an empty result set. These operations can occasionally return an empty set of results even when more results are available. Continue making requests until `NextToken` returns null. A null `NextToken` value indicates that you have retrieved all available results.<br>You can only call this operation from the management account or a member account that is a delegated administrator.<br>Note:<br>Policy types can be enabled and disabled in roots. This is distinct from whether they're available in the organization. When you enable all features, you make policy types available for use in that organization. Individual policy types can then be enabled and disabled in a root. To see the availability of a policy type in an organization, use DescribeOrganization.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListRoots`
- CLI: `aws organizations list-roots`
- boto3: `list_roots` (client `organizations`)
- IAM actions: `organizations:ListRoots`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListRootsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |

Response (`ListRootsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Roots` | list<[Root](shapes-1.md#root)> |  | A list of roots that are defined in an organization. |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `ListRoots`, lines 8293-8311 of the model file, verbatim): To retrieve a list of roots in the organization

```json
          {
            "title": "To retrieve a list of roots in the organization",
            "documentation": "The following example shows how to get the list of the roots in the current organization:/n/n",
            "output": {
              "Roots": [
                {
                  "Name": "Root",
                  "Arn": "arn:aws:organizations::111111111111:root/o-exampleorgid/r-examplerootid111",
                  "Id": "r-examplerootid111",
                  "PolicyTypes": [
                    {
                      "Status": "ENABLED",
                      "Type": "SERVICE_CONTROL_POLICY"
                    }
                  ]
                }
              ]
            }
          }
```

### `ListTagsForResource`

- Lists tags that are attached to the specified resource.<br>You can attach tags to the following resources in Organizations.<br>- Amazon Web Services account<br>- Organization root<br>- Organizational unit (OU)<br>- Policy (any type)<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListTagsForResource`
- CLI: `aws organizations list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `organizations`)
- IAM actions: `organizations:ListTagsForResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Tags`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | length 0..130; pattern `^(r-[0-9a-z]{4,32})\|(\d{12})\|(ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})\|(^p-[0-9a-zA-Z_]{8,128})\|(^rp-[0-9a-zA-Z_]{4,128})\|(^rt-[0-9a-zA-Z_]{8,32})$` | The ID of the resource with the tags to list.<br>You can specify any of the following taggable resources.<br>- Amazon Web Services account – specify the account ID number.<br>- Organizational unit – specify the OU ID that begins with `ou-` and looks similar to: `ou-1a2b-34uvwxyz`<br>- Root – specify the root ID that begins with `r-` and looks similar to: `r-1a2b`<br>- Policy – specify the policy ID that begins with `p-` andlooks similar to: `p-12abcdefg3` |
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> |  | The tags that are assigned to the resource. |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TargetNotFoundException`](shapes-1.md#targetnotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListTargetsForPolicy`

- Lists all the roots, organizational units (OUs), and accounts that the specified policy is attached to.<br>Note:<br>When calling List\* operations, always check the `NextToken` response parameter value, even if you receive an empty result set. These operations can occasionally return an empty set of results even when more results are available. Continue making requests until `NextToken` returns null. A null `NextToken` value indicates that you have retrieved all available results.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ListTargetsForPolicy`
- CLI: `aws organizations list-targets-for-policy`
- boto3: `list_targets_for_policy` (client `organizations`)
- IAM actions: `organizations:ListTargetsForPolicy`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListTargetsForPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | yes | length 0..130; pattern `^p-[0-9a-zA-Z_]{8,128}$` | ID for the policy whose attachments you want to know.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a policy ID string requires "p-" followed by from 8 to 128 lowercase or uppercase letters, digits, or the underscore character (\_). |
| `NextToken` | string | no | length 0..100000; pattern `^[\s\S]*$` | The parameter for receiving additional results if you receive a `NextToken` response in a previous request. A `NextToken` response indicates that more output is available. Set this parameter to the value of the previous call's `NextToken` response to indicate where the output should continue from. |
| `MaxResults` | integer | no | range 1..20 | The maximum number of items to return in the response. If more results exist than the specified `MaxResults` value, a token is included in the response so that you can retrieve the remaining results. |

Response (`ListTargetsForPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Targets` | list<[PolicyTargetSummary](shapes-1.md#policytargetsummary)> |  | A list of structures, each of which contains details about one of the entities to which the specified policy is attached. |
| `NextToken` | string | length 0..100000; pattern `^[\s\S]*$` | If present, indicates that more output is available than is included in the current response. Use this value in the `NextToken` request parameter in a subsequent call to the operation to get the next part of the output. You should repeat this until the `NextToken` response element comes back as `null`. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`PolicyNotFoundException`](shapes-1.md#policynotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

Example from the model (`smithy.api#examples` of `ListTargetsForPolicy`, lines 8472-8500 of the model file, verbatim): To retrieve a list of roots, OUs, and accounts to which a policy is attached

```json
          {
            "title": "To retrieve a list of roots, OUs, and accounts to which a policy is attached",
            "documentation": "The following example shows how to get the list of roots, OUs, and accounts to which the specified policy is attached:/n/n",
            "input": {
              "PolicyId": "p-FullAWSAccess"
            },
            "output": {
              "Targets": [
                {
                  "Arn": "arn:aws:organizations::111111111111:root/o-exampleorgid/r-examplerootid111",
                  "Name": "Root",
                  "TargetId": "r-examplerootid111",
                  "Type": "ROOT"
                },
                {
                  "Arn": "arn:aws:organizations::111111111111:account/o-exampleorgid/333333333333;",
                  "Name": "Developer Test Account",
                  "TargetId": "333333333333",
                  "Type": "ACCOUNT"
                },
                {
                  "Arn": "arn:aws:organizations::111111111111:ou/o-exampleorgid/ou-examplerootid111-exampleouid111",
                  "Name": "Accounting",
                  "TargetId": "ou-examplerootid111-exampleouid111",
                  "Type": "ORGANIZATIONAL_UNIT"
                }
              ]
            }
          }
```

### `MoveAccount`

- Moves an account from its current source parent root or organizational unit (OU) to the specified destination parent root or OU.<br>You can only call this operation from the management account.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.MoveAccount`
- CLI: `aws organizations move-account`
- boto3: `move_account` (client `organizations`)
- IAM actions: `organizations:MoveAccount`

Request (`MoveAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 0..12; pattern `^\d{12}$` | ID for the account that you want to move.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for an account ID string requires exactly 12 digits. |
| `SourceParentId` | string | yes | length 0..100; pattern `^(r-[0-9a-z]{4,32})\|(ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | ID for the root or organizational unit that you want to move the account from.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a parent ID string requires one of the following:<br>- Root - A string that begins with "r-" followed by from 4 to 32 lowercase letters or digits.<br>- Organizational unit (OU) - A string that begins with "ou-" followed by from 4 to 32 lowercase letters or digits (the ID of the root that the OU is in). This string is followed by a second "-" dash and from 8 to 32 additional lowercase letters or digits. |
| `DestinationParentId` | string | yes | length 0..100; pattern `^(r-[0-9a-z]{4,32})\|(ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})$` | ID for the root or organizational unit that you want to move the account to.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a parent ID string requires one of the following:<br>- Root - A string that begins with "r-" followed by from 4 to 32 lowercase letters or digits.<br>- Organizational unit (OU) - A string that begins with "ou-" followed by from 4 to 32 lowercase letters or digits (the ID of the root that the OU is in). This string is followed by a second "-" dash and from 8 to 32 additional lowercase letters or digits. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountNotFoundException`](shapes-1.md#accountnotfoundexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`DestinationParentNotFoundException`](shapes-1.md#destinationparentnotfoundexception), [`DuplicateAccountException`](shapes-1.md#duplicateaccountexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`SourceParentNotFoundException`](shapes-1.md#sourceparentnotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `MoveAccount`, lines 8634-8642 of the model file, verbatim): To move an OU or account to another OU or the root

```json
          {
            "title": "To move an OU or account to another OU or the root",
            "documentation": "The following example shows how to move a member account from the root to an OU:/n/n",
            "input": {
              "AccountId": "333333333333",
              "SourceParentId": "r-examplerootid111",
              "DestinationParentId": "ou-examplerootid111-exampleouid111"
            }
          }
```

### `PutResourcePolicy`

- Creates or updates a resource policy.<br>You can only call this operation from the management account..
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.PutResourcePolicy`
- CLI: `aws organizations put-resource-policy`
- boto3: `put_resource_policy` (client `organizations`)
- IAM actions: `organizations:PutResourcePolicy`, `organizations:TagResource`

Request (`PutResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Content` | string | yes | length 1..40000; pattern `^[\s\S]*$` | If provided, the new content for the resource policy. The text must be correctly formatted JSON that complies with the syntax for the resource policy's type. For more information, see [SCP syntax](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_syntax.html) in the Organizations User Guide. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | A list of tags that you want to attach to the newly created resource policy. For each tag in the list, you must specify both a tag key and a value. You can set the value to an empty string, but you can't set it to `null`. For more information about tagging, see [Tagging Organizations resources](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_tagging.html) in the Organizations User Guide.<br>Note:<br>Calls with tags apply to the initial creation of the resource policy, otherwise an exception is thrown. If any one of the tags is not valid or if you exceed the allowed number of tags for the resource policy, then the entire request fails and the resource policy is not created. |

Response (`PutResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResourcePolicy` | [ResourcePolicy](shapes-1.md#resourcepolicy) |  | A structure that contains details about the resource policy. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

### `RegisterDelegatedAdministrator`

- Enables the specified member account to administer the Organizations features of the specified Amazon Web Services service. It grants read-only access to Organizations service data. The account still requires IAM permissions to access and administer the Amazon Web Services service.<br>You can run this action only for Amazon Web Services services that support this feature. For a current list of services that support it, see the column Supports Delegated Administrator in the table at [Amazon Web Services Services that you can use with Organizations](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services_list.html) in the Organizations User Guide.<br>You can only call this operation from the management account.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.RegisterDelegatedAdministrator`
- CLI: `aws organizations register-delegated-administrator`
- boto3: `register_delegated_administrator` (client `organizations`)
- IAM actions: `organizations:RegisterDelegatedAdministrator`

Request (`RegisterDelegatedAdministratorRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 0..12; pattern `^\d{12}$` | The account ID number of the member account in the organization to register as a delegated administrator. |
| `ServicePrincipal` | string | yes | length 1..128; pattern `^[\w+=,.@-]*$` | The service principal of the Amazon Web Services service for which you want to make the member account a delegated administrator. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountAlreadyRegisteredException`](shapes-1.md#accountalreadyregisteredexception), [`AccountNotFoundException`](shapes-1.md#accountnotfoundexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

### `RemoveAccountFromOrganization`

- Removes the specified account from the organization.<br>The removed account becomes a standalone account that isn't a member of any organization. It's no longer subject to any policies and is responsible for its own bill payments. The organization's management account is no longer charged for any expenses accrued by the member account after it's removed from the organization.<br>You can only call this operation from the management account. Member accounts can remove themselves with LeaveOrganization instead.<br>When an account is removed from an organization, Organizations logs a membership event in CloudTrail. The event is an `AccountDepartedOrganization` event with `departureMethod:REMOVED` and `departureTime`. This event is available only in the management account's event history.<br>Important:<br>- You can remove an account from your organization only if the account is configured with the information required to operate as a standalone account. When you create an account in an organization using the Organizations console, API, or CLI commands, the information required of standalone accounts is not automatically collected. For more information, see [Considerations before removing an account from an organization](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_account-before-remove.html) in the Organizations User Guide.<br>- The account that you want to leave must not be a delegated administrator account for any Amazon Web Services service enabled for your organization. If the account is a delegated administrator, you must first change the delegated administrator account to another account that is remaining in the organization.<br>- After the account leaves the organization, all tags that were attached to the account object in the organization are deleted. Amazon Web Services accounts outside of an organization do not support tags.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.RemoveAccountFromOrganization`
- CLI: `aws organizations remove-account-from-organization`
- boto3: `remove_account_from_organization` (client `organizations`)
- IAM actions: `organizations:RemoveAccountFromOrganization`

Request (`RemoveAccountFromOrganizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccountId` | string | yes | length 0..12; pattern `^\d{12}$` | ID for the member account that you want to remove from the organization.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for an account ID string requires exactly 12 digits. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AccountNotFoundException`](shapes-1.md#accountnotfoundexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`MasterCannotLeaveOrganizationException`](shapes-1.md#mastercannotleaveorganizationexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `RemoveAccountFromOrganization`, lines 9574-9580 of the model file, verbatim): To remove an account from an organization as the master account

```json
          {
            "title": "To remove an account from an organization as the master account",
            "documentation": "The following example shows you how to remove an account from an organization:",
            "input": {
              "AccountId": "333333333333"
            }
          }
```

### `ResendOneTimePasscode`

- Sends a new one-time passcode for a resource that requires one. We send the passcode to the primary email address of the account. The new passcode replaces the previous one, which no longer works. The new passcode is valid for 15 minutes.<br>You can request up to three new passcodes for each resource. If you request one too soon after the previous one was sent, the operation fails with `OneTimePasscodeResendCooldownException`, which tells you when you can request the next passcode.<br>Only the account that receives the one-time passcode can call this operation.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.ResendOneTimePasscode`
- CLI: `aws organizations resend-one-time-passcode`
- boto3: `resend_one_time_passcode` (client `organizations`)
- IAM actions: `organizations:ResendOneTimePasscode`

Request (`ResendOneTimePasscodeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | length 0..34; pattern `^(h-[0-9a-z]{8,32})$` | The ID of the resource that you want a new one-time passcode for, such as a handshake that requires one.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for handshake ID string requires "h-" followed by from 8 to 32 lowercase letters or digits. |

Response (`ResendOneTimePasscodeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PasscodesRemaining` | integer |  | The number of new passcodes that you can still request for this resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`HandshakeNotFoundException`](shapes-1.md#handshakenotfoundexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OneTimePasscodeResendCooldownException`](shapes-1.md#onetimepasscoderesendcooldownexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

Example from the model (`smithy.api#examples` of `ResendOneTimePasscode`, lines 9639-9648 of the model file, verbatim): To request a new one-time passcode

```json
          {
            "title": "To request a new one-time passcode",
            "documentation": "The following example calls ResendOneTimePasscode to request a new one-time passcode for an invitation that an account owned by Arnav Desai received to join an organization. The response shows that Arnav can request two more passcodes for this invitation.",
            "input": {
              "ResourceId": "h-examplehandshakeid111"
            },
            "output": {
              "PasscodesRemaining": 2
            }
          }
```

### `TagResource`

- Adds one or more tags to the specified resource.<br>Currently, you can attach tags to the following resources in Organizations.<br>- Amazon Web Services account<br>- Organization root<br>- Organizational unit (OU)<br>- Policy (any type)<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.TagResource`
- CLI: `aws organizations tag-resource`
- boto3: `tag_resource` (client `organizations`)
- IAM actions: `organizations:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | length 0..130; pattern `^(r-[0-9a-z]{4,32})\|(\d{12})\|(ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})\|(^p-[0-9a-zA-Z_]{8,128})\|(^rp-[0-9a-zA-Z_]{4,128})\|(^rt-[0-9a-zA-Z_]{8,32})$` | The ID of the resource to add a tag to.<br>You can specify any of the following taggable resources.<br>- Amazon Web Services account – specify the account ID number.<br>- Organizational unit – specify the OU ID that begins with `ou-` and looks similar to: `ou-1a2b-34uvwxyz`<br>- Root – specify the root ID that begins with `r-` and looks similar to: `r-1a2b`<br>- Policy – specify the policy ID that begins with `p-` andlooks similar to: `p-12abcdefg3` |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes |  | A list of tags to add to the specified resource.<br>For each tag in the list, you must specify both a tag key and a value. The value can be an empty string, but you can't set it to `null`.<br>Note:<br>If any one of the tags is not valid or if you exceed the maximum allowed number of tags for a resource, then the entire request fails. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TargetNotFoundException`](shapes-1.md#targetnotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `TerminateResponsibilityTransfer`

- Ends a transfer. A transfer is an arrangement between two management accounts where one account designates the other with specified responsibilities for their organization.<br>When a transfer ends, Organizations publishes a `ResponsibilityTransferTerminated` service event to CloudTrail. Each affected account receives this event, including upstream participants such as distributors in a chained transfer. For an example log entry, see [Example log entries: TerminateResponsibilityTransfer](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_cloudtrail-integration.html#Log-entries-terminate-responsibility-transfer) in the Organizations User Guide.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.TerminateResponsibilityTransfer`
- CLI: `aws organizations terminate-responsibility-transfer`
- boto3: `terminate_responsibility_transfer` (client `organizations`)
- IAM actions: `organizations:TerminateResponsibilityTransfer`

Request (`TerminateResponsibilityTransferRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | pattern `^rt-[0-9a-z]{8,32}$` | ID for the transfer. |
| `EndTimestamp` | timestamp | no |  | Timestamp when the responsibility transfer is to end. |

Response (`TerminateResponsibilityTransferResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResponsibilityTransfer` | [ResponsibilityTransfer](shapes-1.md#responsibilitytransfer) |  | A `ResponsibilityTransfer` object. Contains details for a transfer. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`InvalidResponsibilityTransferTransitionException`](shapes-1.md#invalidresponsibilitytransfertransitionexception), [`ResponsibilityTransferAlreadyInStatusException`](shapes-1.md#responsibilitytransferalreadyinstatusexception), [`ResponsibilityTransferNotFoundException`](shapes-1.md#responsibilitytransfernotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

### `UntagResource`

- Removes any tags with the specified keys from the specified resource.<br>You can attach tags to the following resources in Organizations.<br>- Amazon Web Services account<br>- Organization root<br>- Organizational unit (OU)<br>- Policy (any type)<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.UntagResource`
- CLI: `aws organizations untag-resource`
- boto3: `untag_resource` (client `organizations`)
- IAM actions: `organizations:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | length 0..130; pattern `^(r-[0-9a-z]{4,32})\|(\d{12})\|(ou-[0-9a-z]{4,32}-[a-z0-9]{8,32})\|(^p-[0-9a-zA-Z_]{8,128})\|(^rp-[0-9a-zA-Z_]{4,128})\|(^rt-[0-9a-zA-Z_]{8,32})$` | The ID of the resource to remove a tag from.<br>You can specify any of the following taggable resources.<br>- Amazon Web Services account – specify the account ID number.<br>- Organizational unit – specify the OU ID that begins with `ou-` and looks similar to: `ou-1a2b-34uvwxyz`<br>- Root – specify the root ID that begins with `r-` and looks similar to: `r-1a2b`<br>- Policy – specify the policy ID that begins with `p-` andlooks similar to: `p-12abcdefg3` |
| `TagKeys` | list<string> | yes |  | The list of keys for tags to remove from the specified resource. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ServiceException`](shapes-1.md#serviceexception), [`TargetNotFoundException`](shapes-1.md#targetnotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UpdateOrganizationalUnit`

- Renames the specified organizational unit (OU). The ID and ARN don't change. The child OUs and accounts remain in place, and any attached policies of the OU remain attached.<br>You can only call this operation from the management account.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.UpdateOrganizationalUnit`
- CLI: `aws organizations update-organizational-unit`
- boto3: `update_organizational_unit` (client `organizations`)
- IAM actions: `organizations:UpdateOrganizationalUnit`

Request (`UpdateOrganizationalUnitRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OrganizationalUnitId` | string | yes | length 0..68; pattern `^ou-[0-9a-z]{4,32}-[a-z0-9]{8,32}$` | ID for the OU that you want to rename. You can get the ID from the ListOrganizationalUnitsForParent operation.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for an organizational unit ID string requires "ou-" followed by from 4 to 32 lowercase letters or digits (the ID of the root that contains the OU). This string is followed by a second "-" dash and from 8 to 32 additional lowercase letters or digits. |
| `Name` | string | no | length 1..128; pattern `^[\s\S]*$` | The new name that you want to assign to the OU.<br>The [regex pattern](http://wikipedia.org/wiki/regex) that is used to validate this parameter is a string of any of the characters in the ASCII character range. |

Response (`UpdateOrganizationalUnitResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OrganizationalUnit` | [OrganizationalUnit](shapes-1.md#organizationalunit) |  | A structure that contains the details about the specified OU, including its new name. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`DuplicateOrganizationalUnitException`](shapes-1.md#duplicateorganizationalunitexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`OrganizationalUnitNotFoundException`](shapes-1.md#organizationalunitnotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

Example from the model (`smithy.api#examples` of `UpdateOrganizationalUnit`, lines 10457-10471 of the model file, verbatim): To rename an organizational unit

```json
          {
            "title": "To rename an organizational unit",
            "documentation": "The following example shows how to rename an OU. The output confirms the new name:/n/n",
            "input": {
              "OrganizationalUnitId": "ou-examplerootid111-exampleouid111",
              "Name": "AccountingOU"
            },
            "output": {
              "OrganizationalUnit": {
                "Id": "ou-examplerootid111-exampleouid111",
                "Name": "AccountingOU",
                "Arn": "arn:aws:organizations::111111111111:ou/o-exampleorgid/ou-examplerootid111-exampleouid111"
              }
            }
          }
```

### `UpdatePolicy`

- Updates an existing policy with a new name, description, or content. If you don't supply any parameter, that value remains unchanged. You can't change a policy's type.<br>You can only call this operation from the management account or a member account that is a delegated administrator.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.UpdatePolicy`
- CLI: `aws organizations update-policy`
- boto3: `update_policy` (client `organizations`)
- IAM actions: `organizations:UpdatePolicy`

Request (`UpdatePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PolicyId` | string | yes | length 0..130; pattern `^p-[0-9a-zA-Z_]{8,128}$` | ID for the policy that you want to update.<br>The [regex pattern](http://wikipedia.org/wiki/regex) for a policy ID string requires "p-" followed by from 8 to 128 lowercase or uppercase letters, digits, or the underscore character (\_). |
| `Name` | string | no | length 1..128; pattern `^[\s\S]*$` | If provided, the new name for the policy.<br>The [regex pattern](http://wikipedia.org/wiki/regex) that is used to validate this parameter is a string of any of the characters in the ASCII character range. |
| `Description` | string | no | length 0..512; pattern `^[\s\S]*$` | If provided, the new description for the policy. |
| `Content` | string | no | length 1..; pattern `^[\s\S]*$` | If provided, the new content for the policy. The text must be correctly formatted JSON that complies with the syntax for the policy's type. For more information, see [SCP syntax](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_policies_scps_syntax.html) in the Organizations User Guide.<br>The maximum size of a policy document depends on the policy's type. For more information, see [Maximum and minimum values](https://docs.aws.amazon.com/organizations/latest/userguide/orgs_reference_limits.html#min-max-values) in the Organizations User Guide. |

Response (`UpdatePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policy` | [Policy](shapes-1.md#policy) |  | A structure that contains details about the updated policy, showing the requested changes. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConcurrentModificationException`](shapes-1.md#concurrentmodificationexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`DuplicatePolicyException`](shapes-1.md#duplicatepolicyexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`PolicyChangesInProgressException`](shapes-1.md#policychangesinprogressexception), [`PolicyNotFoundException`](shapes-1.md#policynotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

Example from the model (`smithy.api#examples` of `UpdatePolicy`, lines 10559-10579 of the model file, verbatim): To update the content of a policy

```json
          {
            "title": "To update the content of a policy",
            "documentation": "The following example shows how to replace the JSON text of the SCP from the preceding example with a new JSON policy text string that allows S3 actions instead of EC2 actions:/n/n",
            "input": {
              "PolicyId": "p-examplepolicyid111",
              "Content": "{ \\\"Version\\\": \\\"2012-10-17\\\", \\\"Statement\\\": {\\\"Effect\\\": \\\"Allow\\\", \\\"Action\\\": \\\"s3:*\\\", \\\"Resource\\\": \\\"*\\\" } }"
            },
            "output": {
              "Policy": {
                "Content": "{ \\\"Version\\\": \\\"2012-10-17\\\", \\\"Statement\\\": { \\\"Effect\\\": \\\"Allow\\\", \\\"Action\\\": \\\"s3:*\\\", \\\"Resource\\\": \\\"*\\\" } }",
                "PolicySummary": {
                  "Id": "p-examplepolicyid111",
                  "AwsManaged": false,
                  "Arn": "arn:aws:organizations::111111111111:policy/o-exampleorgid/service_control_policy/p-examplepolicyid111",
                  "Description": "This description replaces the original.",
                  "Name": "Renamed-Policy",
                  "Type": "SERVICE_CONTROL_POLICY"
                }
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `UpdatePolicy`, lines 10580-10601 of the model file, verbatim): To update the details of a policy

```json
          {
            "title": "To update the details of a policy",
            "documentation": "The following example shows how to rename a policy and give it a new description and new content. The output confirms the new name and description text:/n/n",
            "input": {
              "PolicyId": "p-examplepolicyid111",
              "Name": "Renamed-Policy",
              "Description": "This description replaces the original."
            },
            "output": {
              "Policy": {
                "Content": "{ \"Version\": \"2012-10-17\", \"Statement\": { \"Effect\": \"Allow\", \"Action\": \"ec2:*\", \"Resource\": \"*\" } }",
                "PolicySummary": {
                  "Id": "p-examplepolicyid111",
                  "AwsManaged": false,
                  "Arn": "arn:aws:organizations::111111111111:policy/o-exampleorgid/service_control_policy/p-examplepolicyid111",
                  "Description": "This description replaces the original.",
                  "Name": "Renamed-Policy",
                  "Type": "SERVICE_CONTROL_POLICY"
                }
              }
            }
          }
```

### `UpdateResponsibilityTransfer`

- Updates a transfer. A transfer is the arrangement between two management accounts where one account designates the other with specified responsibilities for their organization.<br>You can update the name assigned to a transfer.
- HTTP: `POST /` with `X-Amz-Target: AWSOrganizationsV20161128.UpdateResponsibilityTransfer`
- CLI: `aws organizations update-responsibility-transfer`
- boto3: `update_responsibility_transfer` (client `organizations`)
- IAM actions: `organizations:UpdateResponsibilityTransfer`

Request (`UpdateResponsibilityTransferRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | pattern `^rt-[0-9a-z]{8,32}$` | ID for the transfer. |
| `Name` | string | yes | length 1..128; pattern `^[ -~]+$`; sensitive | New name you want to assign to the transfer. |

Response (`UpdateResponsibilityTransferResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ResponsibilityTransfer` | [ResponsibilityTransfer](shapes-1.md#responsibilitytransfer) |  |  |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`AWSOrganizationsNotInUseException`](shapes-1.md#awsorganizationsnotinuseexception), [`ConstraintViolationException`](shapes-1.md#constraintviolationexception), [`InvalidInputException`](shapes-1.md#invalidinputexception), [`ResponsibilityTransferNotFoundException`](shapes-1.md#responsibilitytransfernotfoundexception), [`ServiceException`](shapes-1.md#serviceexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`UnsupportedAPIEndpointException`](shapes-1.md#unsupportedapiendpointexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/organizations/service/2016-11-28/organizations-2016-11-28.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_organizations.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/organizations/2016-11-28/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/organizations/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
