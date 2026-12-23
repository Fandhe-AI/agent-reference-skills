---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/billing/service/2023-09-07/billing-2023-09-07.json
---

# AWS Billing operations (billing)

## Signature / Usage

Operations of `billing` (sdkId `Billing`, protocol `awsJson1_0`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AssociateContract`

- Private Pricing contracts let eligible payer accounts manage private pricing agreements with Amazon Web Services. This operation associates a private pricing contract with the caller's Amazon Web Services account. The caller must be a payer (management) account listed on the contract. This operation is idempotent, so retrying a request that already succeeded is safe.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.AssociateContract`
- CLI: `aws billing associate-contract`
- boto3: `associate_contract` (client `billing`)
- IAM actions: `billing:AssociateContract`
- Idempotent

Request (`AssociateContractRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contractArn` | string | yes | length 1..500; pattern `^arn:aws[a-z-]*:billing::[0-9]{12}:contract/[a-zA-Z0-9_\+=\.\@-]{0,70}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) of the contract to associate with your account. |
| `contractDocumentId` | string | yes | length 1..36; sensitive | The contract ID from the contract document. It can be found in the top right corner of your contract's pages. This value confirms that you have access to the contract you are associating. |

Response (`AssociateContractResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `AssociateContract`, lines 1612-1619 of the model file, verbatim): Invoke AssociateContract

```json
          {
            "title": "Invoke AssociateContract",
            "input": {
              "contractArn": "arn:aws:billing::123456789012:contract/1a2b3c4d-5e6f-7a8b-9c0d-111122223333",
              "contractDocumentId": "CC OTH XXXXXXXX XXXX TR"
            },
            "output": {}
          }
```

### `AssociateSourceViews`

- Associates one or more source billing views with an existing billing view. This allows creating aggregate billing views that combine data from multiple sources.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.AssociateSourceViews`
- CLI: `aws billing associate-source-views`
- boto3: `associate_source_views` (client `billing`)
- IAM actions: `billing:AssociateSourceViews`, `billing:UseSourceView`
- Idempotent

Request (`AssociateSourceViewsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[a-zA-Z0-9/:_\+=\.\-@]{0,75}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) of the billing view to associate source views with. |
| `sourceViews` | list<string> | yes | length 1..10 | A list of ARNs of the source billing views to associate. Source views can be of the following types:<br>- `PRIMARY` - The billing view that contains all cost management data associated with an account.<br>- `CUSTOM` - A billing view that a customer creates from one or more source views.<br>- `BILLING_GROUP` - The billing view for an Billing Conductor billing group.<br>- `BILLING_TRANSFER` - The billing view for the billing data that a bill transfer account is financially responsible for.<br>- `BILLING_TRANSFER_SHOWBACK` - The billing view for billing data configured for showback or chargeback purposes. |

Response (`AssociateSourceViewsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[a-zA-Z0-9/:_\+=\.\-@]{0,75}[a-zA-Z0-9]$` | The ARN of the billing view that the source views were associated with. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BillingViewHealthStatusException`](shapes-1.md#billingviewhealthstatusexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `AssociateSourceViews`, lines 1690-1702 of the model file, verbatim): Invoke AssociateSourceViews

```json
          {
            "title": "Invoke AssociateSourceViews",
            "input": {
              "arn": "arn:aws:billing::123456789012:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899",
              "sourceViews": [
                "arn:aws:billing::123456789012:billingview/primary",
                "arn:aws:billing::123456789012:billingview/custom-d3f9c7e4-8b2f-4a6e-9d3b-2f7c8a1e5f6d"
              ]
            },
            "output": {
              "arn": "arn:aws:billing::123456789012:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899"
            }
          }
```

### `CancelContractualInvestmentAttestation`

- Cancels a contractual investment attestation. This operation is idempotent, so retrying is safe. You can cancel an attestation only while it is still pending (its `isCancellable` value is `true`).
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.CancelContractualInvestmentAttestation`
- CLI: `aws billing cancel-contractual-investment-attestation`
- boto3: `cancel_contractual_investment_attestation` (client `billing`)
- IAM actions: `billing:CancelContractualInvestmentAttestation`
- Idempotent

Request (`CancelContractualInvestmentAttestationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `attestationId` | string | yes | length 1..36; pattern `^[a-zA-Z0-9_\-]+$` | The identifier of the investment attestation to cancel. |
| `contractArn` | string | yes | length 1..500; pattern `^arn:aws[a-z-]*:billing::[0-9]{12}:contract/[a-zA-Z0-9_\+=\.\@-]{0,70}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) of the contract that contains the attested investment. |
| `reason` | string | yes | length 1..80 | The reason for the cancellation. This value can be 1 to 80 characters. |

Response (`CancelContractualInvestmentAttestationResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CancelContractualInvestmentAttestation`, lines 2861-2869 of the model file, verbatim): Invoke CancelContractualInvestmentAttestation

```json
          {
            "title": "Invoke CancelContractualInvestmentAttestation",
            "input": {
              "attestationId": "a1b2c3d4-5678-90ab-cdef-111122223333",
              "contractArn": "arn:aws:billing::123456789012:contract/1a2b3c4d-5e6f-7a8b-9c0d-111122223333",
              "reason": "Example cancellation reason"
            },
            "output": {}
          }
```

### `CreateBillingView`

- Creates a billing view with the specified billing view attributes.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.CreateBillingView`
- CLI: `aws billing create-billing-view`
- boto3: `create_billing_view` (client `billing`)
- IAM actions: `billing:CreateBillingView`, `billing:TagResource`, `billing:UseSourceView`
- Idempotent

Request (`CreateBillingViewRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..128; pattern `^[ a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The name of the billing view. |
| `description` | string | no | length 0..1024; pattern `^([ a-zA-Z0-9_\+=\.\-@]+)?$`; sensitive | The description of the billing view. |
| `sourceViews` | list<string> | yes | length 1..10 | A list of billing views used as the data source for the custom billing view. Source views can be of the following types:<br>- `PRIMARY` - The billing view that contains all cost management data associated with an account.<br>- `CUSTOM` - A billing view that a customer creates from one or more source views.<br>- `BILLING_GROUP` - The billing view for an Billing Conductor billing group.<br>- `BILLING_TRANSFER` - The billing view for the billing data that a bill transfer account is financially responsible for.<br>- `BILLING_TRANSFER_SHOWBACK` - The billing view for billing data configured for showback or chargeback purposes. |
| `dataFilterExpression` | [Expression](shapes-1.md#expression) | no |  | See [Expression](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_billing_Expression.html). Billing view only supports `LINKED_ACCOUNT`, `Tags`, and `CostCategories`. |
| `clientToken` | string | no | pattern `^[a-zA-Z0-9-]+$` | A unique, case-sensitive identifier you specify to ensure idempotency of the request. Idempotency ensures that an API request completes no more than one time. If the original request completes successfully, any subsequent retries complete successfully without performing any further actions with an idempotent request. |
| `resourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | no | length 0..200 | A list of key value map specifying tags associated to the billing view being created. |

Response (`CreateBillingViewResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[a-zA-Z0-9/:_\+=\.\-@]{0,75}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view. |
| `createdAt` | timestamp |  | The time when the billing view was created. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BillingViewHealthStatusException`](shapes-1.md#billingviewhealthstatusexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `CreateBillingView`, lines 3256-3277 of the model file, verbatim): Invoke CreateBillingView

```json
          {
            "title": "Invoke CreateBillingView",
            "input": {
              "name": "Example Custom Billing View",
              "sourceViews": [
                "arn:aws:billing::123456789101:billingview/primary"
              ],
              "description": "Custom Billing View Example",
              "dataFilterExpression": {
                "dimensions": {
                  "key": "LINKED_ACCOUNT",
                  "values": [
                    "000000000000"
                  ]
                }
              }
            },
            "output": {
              "arn": "arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899",
              "createdAt": 1719792001
            }
          }
```

### `CreateContractualInvestmentAttestation`

- Creates an attestation that claims an investment award for a completed milestone or outcome within a private pricing contract. Supply a `clientToken` to make the request idempotent so a safe retry does not create a duplicate attestation. This operation starts an asynchronous review and returns an `attestationId` while the attestation is pending.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.CreateContractualInvestmentAttestation`
- CLI: `aws billing create-contractual-investment-attestation`
- boto3: `create_contractual_investment_attestation` (client `billing`)
- IAM actions: `billing:CreateContractualInvestmentAttestation`

Request (`CreateContractualInvestmentAttestationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contractArn` | string | yes | length 1..500; pattern `^arn:aws[a-z-]*:billing::[0-9]{12}:contract/[a-zA-Z0-9_\+=\.\@-]{0,70}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) of the contract that contains the investment being attested. |
| `investmentSummaryId` | string | yes | length 1..36; pattern `^[a-zA-Z0-9_\-]+$` | The identifier of the investment summary being attested. This is the parent to the investmentId. |
| `investmentId` | string | yes | length 1..36; pattern `^[a-zA-Z0-9_\-]+$` | The identifier of the investment (outcome) being attested. |
| `contractDocumentId` | string | yes | length 1..36; sensitive | The contract ID from the contract document, located in the top-right corner of the private pricing contract pages. This value confirms that you have access to the contract. |
| `approverDetails` | [ApproverDetails](shapes-1.md#approverdetails) | yes |  | The details of the executive who authorized the attestation, under the terms of the private pricing contract. The executive receives a click-to-accept email to confirm the attestation. |
| `investmentDisbursedAt` | timestamp | no |  | The date on which the investment is disbursed to the investment accounts. The disbursement date is subject to review timelines. |
| `attestationDetails` | [AttestationDetails](shapes-1.md#attestationdetails) | yes |  | The details of the attestation, including the value being claimed and how the resulting investment is distributed across investment accounts. |
| `additionalRecipients` | list<[AdditionalRecipient](shapes-1.md#additionalrecipient)> | no | length ..10 | The email addresses to copy as viewers on the executive approval request. |
| `clientToken` | string | no | length 1..64; pattern `^[!-~]+$` | A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request that completed successfully using the same client token and parameters, the retry completes without performing any further actions. |

Response (`CreateContractualInvestmentAttestationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `attestationId` | string | length 1..36; pattern `^[a-zA-Z0-9_\-]+$` | The identifier of the submitted attestation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `DeleteBillingView`

- Deletes the specified billing view.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.DeleteBillingView`
- CLI: `aws billing delete-billing-view`
- boto3: `delete_billing_view` (client `billing`)
- IAM actions: `billing:DeleteBillingView`
- Idempotent

Request (`DeleteBillingViewRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[a-zA-Z0-9/:_\+=\.\-@]{0,75}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view. |
| `force` | boolean | no | model default `false` | If set to true, forces deletion of the billing view even if it has derived resources (e.g. other billing views or budgets). Use with caution as this may break dependent resources. |

Response (`DeleteBillingViewResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[a-zA-Z0-9/:_\+=\.\-@]{0,75}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DeleteBillingView`, lines 3896-3904 of the model file, verbatim): Invoke DeleteBillingView

```json
          {
            "title": "Invoke DeleteBillingView",
            "input": {
              "arn": "arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899"
            },
            "output": {
              "arn": "arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899"
            }
          }
```

### `DisassociateContract`

- Removes the association between a private pricing contract and your Amazon Web Services account. The account must have been associated with the contract previously. This operation is idempotent, so retrying is safe.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.DisassociateContract`
- CLI: `aws billing disassociate-contract`
- boto3: `disassociate_contract` (client `billing`)
- IAM actions: `billing:DisassociateContract`
- Idempotent

Request (`DisassociateContractRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contractArn` | string | yes | length 1..500; pattern `^arn:aws[a-z-]*:billing::[0-9]{12}:contract/[a-zA-Z0-9_\+=\.\@-]{0,70}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) of the contract to disassociate from your account. |

Response (`DisassociateContractResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DisassociateContract`, lines 4007-4013 of the model file, verbatim): Invoke DisassociateContract

```json
          {
            "title": "Invoke DisassociateContract",
            "input": {
              "contractArn": "arn:aws:billing::123456789012:contract/1a2b3c4d-5e6f-7a8b-9c0d-111122223333"
            },
            "output": {}
          }
```

### `DisassociateSourceViews`

- Removes the association between one or more source billing views and an existing billing view. This allows modifying the composition of aggregate billing views.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.DisassociateSourceViews`
- CLI: `aws billing disassociate-source-views`
- boto3: `disassociate_source_views` (client `billing`)
- IAM actions: `billing:DisassociateSourceViews`
- Idempotent

Request (`DisassociateSourceViewsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[a-zA-Z0-9/:_\+=\.\-@]{0,75}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) of the billing view to disassociate source views from. |
| `sourceViews` | list<string> | yes | length 1..10 | A list of ARNs of the source billing views to disassociate. |

Response (`DisassociateSourceViewsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[a-zA-Z0-9/:_\+=\.\-@]{0,75}[a-zA-Z0-9]$` | The ARN of the billing view that the source views were disassociated from. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BillingViewHealthStatusException`](shapes-1.md#billingviewhealthstatusexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `DisassociateSourceViews`, lines 4074-4086 of the model file, verbatim): Invoke DisassociateSourceViews

```json
          {
            "title": "Invoke DisassociateSourceViews",
            "input": {
              "arn": "arn:aws:billing::123456789012:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899",
              "sourceViews": [
                "arn:aws:billing::123456789012:billingview/primary",
                "arn:aws:billing::123456789012:billingview/custom-d3f9c7e4-8b2f-4a6e-9d3b-2f7c8a1e5f6d"
              ]
            },
            "output": {
              "arn": "arn:aws:billing::123456789012:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899"
            }
          }
```

### `GetBillingPreferences`

- Retrieves billing preferences for the specified feature. Each feature controls a distinct billing capability: which accounts can share Reserved Instances or credits, whether billing alerts are enabled, the historical record of sharing changes, per-credit options, and which accounts an individual Reserved Instance or Savings Plan is shared with.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.GetBillingPreferences`
- CLI: `aws billing get-billing-preferences`
- boto3: `get_billing_preferences` (client `billing`)
- IAM actions: `billing:GetBillingPreferences`, `aws-portal:ViewBilling`

Request (`GetBillingPreferencesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | Pagination token from a previous response. Pass the value returned in `nextToken` to retrieve the next page of results. |
| `maxResults` | integer | no | range 1..50 | The maximum number of records to return per page. Range: 1 to 50. Default: 50. |
| `features` | list<[BillingFeature](shapes-1.md#billingfeature)> | yes | length 1..1 | The feature to retrieve. Specify exactly one value. Valid values: `BILLING_ALERTS`, `RI_SHARING`, `RI_SHARING_HISTORY`, `CREDIT_SHARING`, `CREDIT_SHARING_HISTORY`, `CREDIT_LEVEL_SHARING`, `CREDIT_PREFERENCE_OPTIONS`, `BENEFIT_LEVEL_SHARING`. |
| `filters` | list<[BillingFeatureFilter](shapes-1.md#billingfeaturefilter)> | no | length 1..1 | Filters to narrow results. Specify exactly one filter when supplied. The supported filter name is `PREFERENCE_KEY`, which accepts 1 to 10 values to match preference keys.<br>For `BENEFIT_LEVEL_SHARING`, this filter is required. Specify exactly one value that identifies the Reserved Instance (RI) or Savings Plan (SP), in the form `benefit/{ri\|sp}/{benefitId}`. |

Response (`GetBillingPreferencesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `billingPreferences` | list<[BillingPreferenceSummary](shapes-1.md#billingpreferencesummary)> |  | The list of preference entries matching the request. |
| `nextToken` | string | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | Pagination token. Present when more pages are available; `null` when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetBillingView`

- Returns the metadata associated to the specified billing view ARN.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.GetBillingView`
- CLI: `aws billing get-billing-view`
- boto3: `get_billing_view` (client `billing`)
- IAM actions: `billing:GetBillingView`
- Read-only

Request (`GetBillingViewRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[a-zA-Z0-9/:_\+=\.\-@]{0,75}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view. |

Response (`GetBillingViewResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `billingView` | [BillingViewElement](shapes-1.md#billingviewelement) |  | The billing view element associated with the specified ARN. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetBillingView`, lines 4330-4352 of the model file, verbatim): Invoke GetBillingView

```json
          {
            "title": "Invoke GetBillingView",
            "input": {
              "arn": "arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899"
            },
            "output": {
              "billingView": {
                "arn": "arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899",
                "name": "Example Custom Billing View",
                "description": "Custom Billing View Example -- updated description",
                "dataFilterExpression": {
                  "dimensions": {
                    "key": "LINKED_ACCOUNT",
                    "values": [
                      "000000000000"
                    ]
                  }
                },
                "ownerAccountId": "123456789101",
                "billingViewType": "CUSTOM"
              }
            }
          }
```

### `GetContractInformation`

- Returns information about a specific private pricing contract, including its term (duration), eligible payer accounts, investment accounts, and legal entities. This operation is read-only.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.GetContractInformation`
- CLI: `aws billing get-contract-information`
- boto3: `get_contract_information` (client `billing`)
- IAM actions: `billing:GetContractInformation`
- Read-only

Request (`GetContractInformationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contractArn` | string | yes | length 1..500; pattern `^arn:aws[a-z-]*:billing::[0-9]{12}:contract/[a-zA-Z0-9_\+=\.\@-]{0,70}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) of the contract to retrieve information about. |

Response (`GetContractInformationResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `contract` | [ContractDetails](shapes-1.md#contractdetails) |  | The contract details such as term (duration), eligible payer accounts, investment accounts, and legal entities. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetContractInformation`, lines 4415-4443 of the model file, verbatim): Invoke GetContractInformation

```json
          {
            "title": "Invoke GetContractInformation",
            "input": {
              "contractArn": "arn:aws:billing::123456789012:contract/1a2b3c4d-5e6f-7a8b-9c0d-111122223333"
            },
            "output": {
              "contract": {
                "privatePricingAddendum": {
                  "contractArn": "arn:aws:billing::123456789012:contract/1a2b3c4d-5e6f-7a8b-9c0d-111122223333",
                  "contractTerm": {
                    "startDateInclusive": 1111111111,
                    "endDateInclusive": 1222222222
                  },
                  "eligiblePayerAccounts": [
                    "123456789012",
                    "210987654321"
                  ],
                  "investmentAccounts": [
                    "123456789012"
                  ],
                  "legalEntities": [
                    {
                      "legalEntityName": "Example Legal Entity Name"
                    }
                  ]
                }
              }
            }
          }
```

### `GetCreditAllocationHistory`

- Returns the per-billing-month allocation history for credits applied to an Amazon Web Services account's bills. Traverses the consolidated billing family to capture cross-account credit applications. Supports pagination and optional filtering to a single credit.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.GetCreditAllocationHistory`
- CLI: `aws billing get-credit-allocation-history`
- boto3: `get_credit_allocation_history` (client `billing`)
- IAM actions: `billing:GetCreditAllocationHistory`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `creditAllocationHistoryList`

Request (`GetCreditAllocationHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes | pattern `^[0-9]{12}$` | The Amazon Web Services account ID whose allocation history to retrieve. Must be a 12-digit numeric string. |
| `creditId` | long | no |  | Filters the result to a single credit. When omitted, returns allocation entries for all credits. |
| `startDate` | timestamp | yes |  | The inclusive start date of the range, in Unix epoch seconds. This value must be earlier than `endDate`. You get credit allocations for bills whose billing period starts on or after `startDate` and before `endDate`. If `startDate` is in the middle of a billing period, that period isn't included. The range can't exceed 24 calendar months. |
| `endDate` | timestamp | yes |  | The exclusive end date of the range, in Unix epoch seconds. To get one billing month, set `startDate` to the first day of that month. Then set `endDate` to the first day of the next month. Use 00:00 UTC for both. |
| `nextToken` | string | no | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | Pagination token from a previous response. Pass the value returned in `nextToken` to retrieve the next page of results. |
| `maxResults` | integer | no | range 1..1000 | The maximum number of records to return per page. Range: 1 to 1000. Default: 100. |

Response (`GetCreditAllocationHistoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `creditAllocationHistoryList` | list<[CreditAllocationHistoryEntry](shapes-1.md#creditallocationhistoryentry)> |  | Allocation entries sorted by `billingMonth` in descending order. |
| `partialResults` | boolean |  | `true` when data could not be retrieved for one or more billing months. The `failedMonths` field lists which months are missing. |
| `failedMonths` | list<string> |  | Billing months in `YYYY-MM` format that failed to return data. Non-empty only when `partialResults` is `true`. |
| `nextToken` | string | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | Pagination token. Present when more pages are available; `null` when there are no more results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetCredits`

- Returns the list of Amazon Web Services account credits for the specified account. Each credit includes its identifier, type, monetary amounts, applicable products, expiration, sharing configuration, and current enabled status.<br>When the caller is the management account of a consolidated billing family and `payerAccountFlag` is `true`, the response aggregates credits across the entire family. Otherwise, the response includes only credits owned by the account specified in `accountId`.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.GetCredits`
- CLI: `aws billing get-credits`
- boto3: `get_credits` (client `billing`)
- IAM actions: `billing:GetCredits`, `aws-portal:ViewBilling`

Request (`GetCreditsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accountId` | string | yes |  | The Amazon Web Services account ID. Must be a 12-digit numeric string. |
| `startDate` | timestamp | yes |  | The start date for the credit period as Unix epoch seconds. Must be a past date that is not more than one year before the current date. |
| `endDate` | timestamp | no |  | The end date for the credit period as Unix epoch seconds. Must not be a future date and must be on or after `startDate`. Defaults to the current date when omitted. |
| `payerAccountFlag` | boolean | no |  | When `true` and the caller is the management account, the response aggregates credits across the entire consolidated billing family. When `false` or omitted, returns only credits for the specified `accountId`. |

Response (`GetCreditsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `credits` | list<[CreditData](shapes-1.md#creditdata)> |  | The list of credits matching the request. Returns an empty list when no credits exist. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEnterpriseSupportChargeSummary`

- Returns a summary of Enterprise Support data aggregated across all accounts in the Enterprise Support profile.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.GetEnterpriseSupportChargeSummary`
- CLI: `aws billing get-enterprise-support-charge-summary`
- boto3: `get_enterprise_support_charge_summary` (client `billing`)
- IAM actions: `billing:GetEnterpriseSupportChargeSummary`
- Read-only

Request (`GetEnterpriseSupportChargeSummaryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `billingMonth` | string | yes | pattern `^\d{4}-(0[1-9]\|1[0-2])$` | The billing month in YYYY-MM format. This must be a month in the past. |

Response (`GetEnterpriseSupportChargeSummaryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `payerAccountId` | string | pattern `^[0-9]{12}$` | The payer account ID that is authorized to view Enterprise Support data for all accounts in its Support profile. |
| `billingMonth` | string | pattern `^\d{4}-(0[1-9]\|1[0-2])$` | The billing month in YYYY-MM format. This must be a month in the past. |
| `billingPeriodStartDate` | timestamp |  | The start date of the billing period. |
| `billingPeriodEndDate` | timestamp |  | The end date of the billing period. |
| `isEstimated` | boolean |  | Specifies whether the Support charge amount is estimated. When false, the charge amount is finalized. |
| `billDate` | timestamp |  | The date the bill was generated. |
| `supportCharge` | string |  | The Support charge amount for the account. |
| `totalSupportCharge` | string |  | The total Support charge amount for all accounts in the Support profile. |
| `supportDiscount` | string |  | The support discount amount. |
| `totalSupportEligibleSpend` | string |  | The total Support-eligible Spend from all accounts in the Support profile. This includes eligible spend from usage of Amazon Web Services, Reserved Instances, and Savings Plans. |
| `totalSupportEligibleUsageSpend` | string |  | The total Support-eligible spend from usage of Amazon Web Services from all accounts in the Support profile. |
| `totalSupportEligibleReservedInstanceSpend` | string |  | The total Support-eligible Reserved Instance spend from all accounts in the Support profile. |
| `totalSupportEligibleSavingsPlanSpend` | string |  | The total Support-eligible Savings Plan spend from all accounts in the Support profile. |
| `supportChargePercentage` | string |  | The percentage applied to the total Support-eligible spend to calculate the total Support charge across all accounts in the Support profile. |
| `supportEffectivePricingPlan` | [PricingPlan](shapes-1.md#pricingplan) |  | The effective pricing plan used for the support charge calculation. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetEnterpriseSupportContractDetails`

- Returns Enterprise Support contract details.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.GetEnterpriseSupportContractDetails`
- CLI: `aws billing get-enterprise-support-contract-details`
- boto3: `get_enterprise_support_contract_details` (client `billing`)
- IAM actions: `billing:GetEnterpriseSupportContractDetails`
- Read-only

Request (`GetEnterpriseSupportContractDetailsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `billingMonth` | string | yes | pattern `^\d{4}-(0[1-9]\|1[0-2])$` | The billing month in YYYY-MM format. This must be a month in the past. |

Response (`GetEnterpriseSupportContractDetailsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `isContractActive` | boolean |  | When true, the Enterprise Support contract is active. When false, the Enterprise Support Contract is inactive. |
| `supportAllocationMethod` | string |  | The method used to distribute the total Support charge amount across each account in the Support profile. Valid values: Proportional, Fixed_Percentage. Proportional means support charges are distributed to each account in proportion to its eligible Spend. Fixed_Percentage means support charges are distributed across accounts according to pre-configured percentages from the contract. |
| `supportReservedInstanceAmortizationStartDate` | timestamp |  | When supportReservedInstanceTreatmentMethod = AmortizedCustom, only amortized fees for Reserved Instances purchased on or after this date are included in the calculation. This field is Null for all other treatment methods. |
| `supportReservedInstanceTreatmentMethod` | string |  | The method used to include Reserved Instance (RI) fees in the Enterprise Support charge calculation. Valid values: None (RI fees excluded from Support-eligible spend), Upfront (full upfront RI fees included in month of purchase), Amortized (RI fees spread over commitment term for RIs purchased on or after Support subscription start date), AmortizedCustom (same as Amortized but only for RIs purchased on or after a specified custom start date), AmortizedAll (RI fees amortized for all active RIs including those purchased before Support subscription started). |
| `supportSavingsPlansAmortizationStartDate` | timestamp |  | This is applicable when supportSavingsPlansTreatmentMethod = Amortized and is Null for all other methods. It shows the start date from which Savings Plan fees are included in Support Eligible Spend. |
| `supportSavingsPlansTreatmentMethod` | string |  | The method used to include Savings Plans fees in Enterprise Support charge calculations. Valid values: None (Savings Plan fees excluded from Support-eligible spend), Upfront (full upfront Savings Plan fees included in month of purchase), Amortized (Savings Plan fees spread over commitment term for Savings Plans purchased on or after Support subscription start date), AmortizedCustom (same as Amortized but only for Savings Plans purchased on or after a specified custom start date), AmortizedAll (Savings Plan fees amortized for all active Savings Plans including those purchased before Support subscription started). |
| `supportProrateStartDate` | timestamp |  | The start date for accounts subscribed or unsubscribed to Support billing during the billing month. |
| `contractPayerAccountIds` | list<[ContractAccount](shapes-1.md#contractaccount)> | length ..2000 | The list of accounts covered by the Enterprise Support contract. |
| `chargedPayerAccountIds` | list<[ChargeAccount](shapes-1.md#chargeaccount)> | length ..1000 | The list of payer accounts and their charge allocation percentages. |
| `additionalSupportCharge` | list<[AdditionalCharge](shapes-1.md#additionalcharge)> | length ..50 | Any Additional support charges applied to the contract. |
| `additionalSupportEligibleUsageSpend` | list<[AdditionalCharge](shapes-1.md#additionalcharge)> | length ..50 | Any Additional support-eligible usage spend charges. |
| `pricingPlans` | list<[PricingPlan](shapes-1.md#pricingplan)> | length ..10 | The pricing plans associated with this Enterprise Support contract. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetResourcePolicy`

- Returns the resource-based policy document attached to the resource in `JSON` format.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.GetResourcePolicy`
- CLI: `aws billing get-resource-policy`
- boto3: `get_resource_policy` (client `billing`)
- IAM actions: `billing:GetResourcePolicy`
- Read-only

Request (`GetResourcePolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:[a-zA-Z0-9/:_\+=\.\@-]{0,70}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) of the billing view resource to which the policy is attached to. |

Response (`GetResourcePolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourceArn` | string | pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:[a-zA-Z0-9/:_\+=\.\@-]{0,70}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) of the billing view resource to which the policy is attached to. |
| `policy` | string |  | The resource-based policy document attached to the resource in `JSON` format. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `GetResourcePolicy`, lines 4987-4996 of the model file, verbatim): Invoke GetResourcePolicy

```json
          {
            "title": "Invoke GetResourcePolicy",
            "input": {
              "resourceArn": "arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899"
            },
            "output": {
              "resourceArn": "arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899",
              "policy": "{\"Version\":\"2012-10-17\",\"Id\":\"46f47cb2-a11d-43f3-983d-470b5708a899\",\"Statement\":[{\"Sid\":\"ExampleStatement1\",\"Effect\":\"Allow\",\"Principal\":{\"AWS\":\"arn:aws:iam::000000000000:root\"},\"Action\":[\"ce:GetDimensionValues\",\"ce:GetCostAndUsageWithResources\",\"ce:GetCostAndUsage\",\"ce:GetCostForecast\",\"ce:GetTags\",\"ce:GetUsageForecast\",\"ce:GetCostCategories\",\"billing:GetBillingView\"],\"Resource\":\"arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899\"}]}"
            }
          }
```

### `ListBillingViewSegments`

- Lists the segments of a billing view over a given time period. Each segment identifies the billing domain (`PRO_FORMA` or `BILLABLE`) and the account relationships that apply during its time range.<br>If you don't provide an `arn`, the response includes segments for the caller's `PRIMARY` billing view.<br>If a mid-period change occurs, the response includes multiple segments, each with its own time range. The response omits hidden segments, so the segments it returns might not cover the entire requested time period.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.ListBillingViewSegments`
- CLI: `aws billing list-billing-view-segments`
- boto3: `list_billing_view_segments` (client `billing`)
- IAM actions: `billing:ListBillingViewSegments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListBillingViewSegmentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `timeRange` | [BillingViewSegmentTimeRange](shapes-1.md#billingviewsegmenttimerange) | no |  | The billing period to query. If you don't provide a time range, the current billing period, which is the calendar month in UTC, is used. |
| `arn` | string | no | pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[a-zA-Z0-9/:_\+=\.\-@]{0,75}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) of the billing view to query. If you don't provide an ARN, the request uses your `PRIMARY` billing view. The billing view must be one of the following valid types:<br>- `PRIMARY` - The billing view that contains all cost management data associated with an account.<br>- `BILLING_GROUP` - The billing view for an Billing Conductor billing group.<br>- `BILLING_TRANSFER` - The billing view for the billing data that a bill transfer account is financially responsible for.<br>- `BILLING_TRANSFER_SHOWBACK` - The billing view for billing data configured for showback or chargeback purposes.<br>`CUSTOM` billing views aren't supported.<br>In a billing transfer, the bill transfer account pays the bill of another organization, the bill source. The bill transfer account reads the bill source's segments from its own `BILLING_TRANSFER` and `BILLING_TRANSFER_SHOWBACK` views. It can't read the bill source's `PRIMARY` view. |
| `maxResults` | integer | no | range 1..100 | The number of entries a paginated response contains. Valid values range from 1 to 100. The default is 100. |
| `nextToken` | string | no | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token that is used on subsequent calls to list billing view segments. |

Response (`ListBillingViewSegmentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[BillingViewSegmentsListElement](shapes-1.md#billingviewsegmentslistelement)> |  | A list of billing view segments. Each segment covers a portion of the requested time period. The response omits hidden segments, so the segments it returns might not cover the entire requested time period. |
| `nextToken` | string | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token that is used on subsequent calls to list billing view segments. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BillingViewHealthStatusException`](shapes-1.md#billingviewhealthstatusexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListBillingViewSegments`, lines 5608-5630 of the model file, verbatim): Invoke ListBillingViewSegments

```json
          {
            "title": "Invoke ListBillingViewSegments",
            "input": {
              "timeRange": {
                "beginDateInclusive": 1719792000,
                "endDateExclusive": 1722470400
              }
            },
            "output": {
              "items": [
                {
                  "domain": "BILLABLE",
                  "timeRange": {
                    "beginDateInclusive": 1719792000,
                    "endDateExclusive": 1722470400
                  },
                  "billingTransferAccountId": "111111111111",
                  "managementAccountId": "222222222222",
                  "billingGroupPrimaryAccountId": "333333333333"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListBillingViewSegments`, lines 5631-5647 of the model file, verbatim): Error example for ListBillingViewSegments

```json
          {
            "title": "Error example for ListBillingViewSegments",
            "input": {
              "timeRange": {
                "beginDateInclusive": 1722470400,
                "endDateExclusive": 1719792000
              }
            },
            "error": {
              "shapeId": "com.amazonaws.billing#ValidationException",
              "content": {
                "message": "Failed to list billing view segments for an invalid time range.",
                "reason": "other"
              }
            },
            "allowConstraintErrors": true
          }
```

### `ListBillingViews`

- Lists the billing views available for a given time period.<br>Every Amazon Web Services account has a unique `PRIMARY` billing view that represents the billing data available by default. Accounts that use Billing Conductor also have `BILLING_GROUP` billing views representing pro forma costs associated with each created billing group.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.ListBillingViews`
- CLI: `aws billing list-billing-views`
- boto3: `list_billing_views` (client `billing`)
- IAM actions: `billing:ListBillingViews`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `billingViews`
- Read-only

Request (`ListBillingViewsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `activeTimeRange` | [ActiveTimeRange](shapes-1.md#activetimerange) | no |  | The time range for the billing views listed. `PRIMARY` billing view is always listed. `BILLING_GROUP` billing views are listed for time ranges when the associated billing group resource in Billing Conductor is active. The time range must be within one calendar month. |
| `arns` | list<string> | no | length 0..10 | The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view. |
| `billingViewTypes` | list<[BillingViewType](shapes-1.md#billingviewtype)> | no |  | The type of billing view. |
| `names` | list<[StringSearch](shapes-1.md#stringsearch)> | no | length 1..1 | Filters the list of billing views by name. You can specify search criteria to match billing view names based on the search option provided. |
| `ownerAccountId` | string | no | pattern `^[0-9]{12}$` | The list of owners of the billing view. |
| `sourceAccountId` | string | no | pattern `^[0-9]{12}$` | Filters the results to include only billing views that use the specified account as a source. |
| `maxResults` | integer | no | range 1..100 | The maximum number of billing views to retrieve. Default is 100. |
| `nextToken` | string | no | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token that is used on subsequent calls to list billing views. |

Response (`ListBillingViewsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `billingViews` | list<[BillingViewListElement](shapes-1.md#billingviewlistelement)> |  | A list of `BillingViewListElement` retrieved. |
| `nextToken` | string | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token to use on subsequent calls to list billing views. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListBillingViews`, lines 5736-5754 of the model file, verbatim): Invoke ListBillingViews

```json
          {
            "title": "Invoke ListBillingViews",
            "input": {
              "activeTimeRange": {
                "activeAfterInclusive": 1719792000,
                "activeBeforeInclusive": 1722470399.999
              }
            },
            "output": {
              "billingViews": [
                {
                  "arn": "arn:aws:billing::123456789101:billingview/primary",
                  "billingViewType": "PRIMARY",
                  "name": "Primary Billing View Account 123456789101",
                  "ownerAccountId": "123456789101"
                }
              ]
            }
          },
```

Example from the model (`smithy.api#examples` of `ListBillingViews`, lines 5755-5771 of the model file, verbatim): Error example for ListBillingViews

```json
          {
            "title": "Error example for ListBillingViews",
            "input": {
              "activeTimeRange": {
                "activeAfterInclusive": 1719792001,
                "activeBeforeInclusive": 1719792000
              }
            },
            "error": {
              "shapeId": "com.amazonaws.billing#ValidationException",
              "content": {
                "message": "Failed to get billing view data for an invalid time range.",
                "reason": "other"
              }
            },
            "allowConstraintErrors": true
          }
```

### `ListBusinessSupportAccountCharges`

- Returns Business Support charges broken down at the linked account level for a given billing month.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.ListBusinessSupportAccountCharges`
- CLI: `aws billing list-business-support-account-charges`
- boto3: `list_business_support_account_charges` (client `billing`)
- IAM actions: `billing:ListBusinessSupportAccountCharges`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `accountCharges`
- Read-only

Request (`ListBusinessSupportAccountChargesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `billingMonth` | string | yes | pattern `^\d{4}-(0[1-9]\|1[0-2])$` | The billing month to retrieve Business Support charges for, in YYYY-MM format. You can request the current month (charges will be estimated) or a past month (charges will be finalized). |
| `accountId` | string | no | pattern `^[0-9]{12}$` | The linked account ID to filter results to a specific account. If you don't specify a value, the response includes charges for all linked accounts. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return per page. Default is 100. |
| `nextToken` | string | no | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token for the next page of results. |

Response (`ListBusinessSupportAccountChargesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `billingMonth` | string | pattern `^\d{4}-(0[1-9]\|1[0-2])$` | The billing month for the returned charges, in YYYY-MM format. |
| `isEstimated` | boolean |  | Specifies whether the Support charge amount is estimated. When false, the charge amount is finalized. |
| `totalSupportCharge` | string |  | The total Business Support charge amount for all accounts in the billing month. |
| `totalSupportEligibleSpend` | string |  | The total Support-eligible spend from all accounts in the billing month. This includes eligible spend from usage of Amazon Web Services. |
| `accountCount` | integer |  | The total number of linked accounts with Business Support charges in the billing month. |
| `accountCharges` | list<[BusinessSupportAccountCharge](shapes-1.md#businesssupportaccountcharge)> | length ..100 | The list of Business Support charges per linked account. |
| `nextToken` | string | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListBusinessSupportSubscriptionHistory`

- Returns the history of Business Support subscription contracts across accounts.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.ListBusinessSupportSubscriptionHistory`
- CLI: `aws billing list-business-support-subscription-history`
- boto3: `list_business_support_subscription_history` (client `billing`)
- IAM actions: `billing:ListBusinessSupportSubscriptionHistory`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `subscriptionContracts`
- Read-only

Request (`ListBusinessSupportSubscriptionHistoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `billingMonth` | string | no | pattern `^\d{4}-(0[1-9]\|1[0-2])$` | The billing month to retrieve subscription contracts for, in YYYY-MM format. If you don't specify a value, defaults to the current month. |
| `accountId` | string | no | pattern `^[0-9]{12}$` | The account ID to filter results to a specific account. If you don't specify a value, the response includes subscription history for all accounts. |
| `startDate` | timestamp | no |  | The start date to filter subscription contracts from. |
| `endDate` | timestamp | no |  | The end date to filter subscription contracts to. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return per page. Default is 100. |
| `nextToken` | string | no | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token for the next page of results. |

Response (`ListBusinessSupportSubscriptionHistoryResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `subscriptionContracts` | list<[BusinessSupportSubscriptionContract](shapes-1.md#businesssupportsubscriptioncontract)> | length ..1000 | The list of Business Support subscription contracts. |
| `nextToken` | string | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListContracts`

- Lists the private pricing contracts that your Amazon Web Services account is an eligible payer account of. This operation is read-only and paginated.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.ListContracts`
- CLI: `aws billing list-contracts`
- boto3: `list_contracts` (client `billing`)
- IAM actions: `billing:ListContracts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListContractsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token that indicates the next set of results to retrieve. |
| `maxResults` | integer | no | range 1..100 | The maximum number of contracts to return in a single call. Minimum value of 1, maximum value of 100. |

Response (`ListContractsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[ContractSummary](shapes-1.md#contractsummary)> |  | The list of contracts that your Amazon Web Services account is an eligible payer account of. |
| `nextToken` | string | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token to use on subsequent calls to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListContracts`, lines 6145-6163 of the model file, verbatim): Invoke ListContracts

```json
          {
            "title": "Invoke ListContracts",
            "input": {
              "maxResults": 100
            },
            "output": {
              "items": [
                {
                  "contractArn": "arn:aws:billing::123456789012:contract/1a2b3c4d-5e6f-7a8b-9c0d-111122223333",
                  "contractTerm": {
                    "startDateInclusive": 1111111111,
                    "endDateInclusive": 1222222222
                  },
                  "contractType": "Cross-Service",
                  "associationStatus": "ASSOCIATED"
                }
              ]
            }
          }
```

### `ListContractualInvestmentAttestations`

- Lists the investment attestations submitted under a specific private pricing contract. Use this operation to track attestation status, including the terminal statuses `DISBURSED`, `REJECTED`, and `CANCELLED`. This operation is read-only and paginated.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.ListContractualInvestmentAttestations`
- CLI: `aws billing list-contractual-investment-attestations`
- boto3: `list_contractual_investment_attestations` (client `billing`)
- IAM actions: `billing:ListContractualInvestmentAttestations`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListContractualInvestmentAttestationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contractArn` | string | yes | length 1..500; pattern `^arn:aws[a-z-]*:billing::[0-9]{12}:contract/[a-zA-Z0-9_\+=\.\@-]{0,70}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) of the contract whose attestations you want to list. |
| `investmentSummaryId` | string | no | length 1..36; pattern `^[a-zA-Z0-9_\-]+$` | The identifier of a specific investment summary to filter the attestations by. If omitted, attestations for all investment summaries in the contract are returned. |
| `nextToken` | string | no | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token that indicates the next set of results to retrieve. |
| `maxResults` | integer | no | range 1..100 | The maximum number of attestations to return in a single call. Minimum value of 1, maximum value of 100. |

Response (`ListContractualInvestmentAttestationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[InvestmentAttestation](shapes-1.md#investmentattestation)> |  | The list of investment attestations submitted under the contract. |
| `nextToken` | string | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token to use on subsequent calls to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListContractualInvestmentAttestations`, lines 6247-6285 of the model file, verbatim): Invoke ListContractualInvestmentAttestations

```json
          {
            "title": "Invoke ListContractualInvestmentAttestations",
            "input": {
              "contractArn": "arn:aws:billing::123456789012:contract/1a2b3c4d-5e6f-7a8b-9c0d-111122223333",
              "maxResults": 25
            },
            "output": {
              "items": [
                {
                  "attestationId": "a1b2c3d4-5678-90ab-cdef-111122223333",
                  "investmentName": "Example Investment Name",
                  "outcomeDescription": "Example outcome description",
                  "investmentSummaryId": "Example-Investment-Summary-Id",
                  "investmentId": "Investment-Id",
                  "attestedAt": 1333333333,
                  "updatedAt": 1444444444,
                  "attestationStatus": "PENDING_CANCELLATION",
                  "attestedValue": {
                    "currencyCode": "USD",
                    "currencyAmount": "1.00"
                  }
                },
                {
                  "attestationId": "b2c3d4e5-6789-01bc-def0-222233334444",
                  "investmentName": "Example Investment Name",
                  "outcomeDescription": "Example outcome description",
                  "investmentSummaryId": "Example-Investment-Summary-Id",
                  "investmentId": "Investment-Id",
                  "attestedAt": 1555555555,
                  "updatedAt": 1666666666,
                  "attestationStatus": "CANCELLED",
                  "attestedValue": {
                    "currencyCode": "USD",
                    "currencyAmount": "1.00"
                  }
                }
              ]
            }
          }
```

### `ListContractualInvestmentSummaries`

- Lists the investment summaries within a specific private pricing contract. This operation is read-only and paginated.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.ListContractualInvestmentSummaries`
- CLI: `aws billing list-contractual-investment-summaries`
- boto3: `list_contractual_investment_summaries` (client `billing`)
- IAM actions: `billing:ListContractualInvestmentSummaries`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListContractualInvestmentSummariesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contractArn` | string | yes | length 1..500; pattern `^arn:aws[a-z-]*:billing::[0-9]{12}:contract/[a-zA-Z0-9_\+=\.\@-]{0,70}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) of the contract whose investment summaries you want to list. |
| `nextToken` | string | no | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token that indicates the next set of results to retrieve. |
| `maxResults` | integer | no | range 1..100 | The maximum number of investment summaries to return in a single call. Minimum value of 1, maximum value of 100. |

Response (`ListContractualInvestmentSummariesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[InvestmentSummary](shapes-1.md#investmentsummary)> |  | The list of investment summaries under the contract. It includes the investment name, maximum investment amount, and investment type. It does not provide investment details. Use this to know if the contract has investment terms and what type. |
| `nextToken` | string | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token to use on subsequent calls to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListContractualInvestmentSummaries`, lines 6382-6401 of the model file, verbatim): Invoke ListContractualInvestmentSummaries

```json
          {
            "title": "Invoke ListContractualInvestmentSummaries",
            "input": {
              "contractArn": "arn:aws:billing::123456789012:contract/1a2b3c4d-5e6f-7a8b-9c0d-111122223333",
              "maxResults": 100
            },
            "output": {
              "items": [
                {
                  "investmentSummaryId": "Example-Investment-Summary-Id",
                  "investmentName": "Example Investment Name",
                  "investmentType": "OUTCOME_BASED",
                  "maxAllowedInvestmentDisbursementValue": {
                    "currencyCode": "USD",
                    "currencyAmount": "100000000.00"
                  }
                }
              ]
            }
          }
```

### `ListContractualInvestments`

- Lists the investments within a specific investment summary. This operation is read-only and paginated.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.ListContractualInvestments`
- CLI: `aws billing list-contractual-investments`
- boto3: `list_contractual_investments` (client `billing`)
- IAM actions: `billing:ListContractualInvestments`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `items`
- Read-only

Request (`ListContractualInvestmentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `contractArn` | string | yes | length 1..500; pattern `^arn:aws[a-z-]*:billing::[0-9]{12}:contract/[a-zA-Z0-9_\+=\.\@-]{0,70}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) of the contract that contains the investment summary. |
| `investmentSummaryId` | string | yes | length 1..36; pattern `^[a-zA-Z0-9_\-]+$` | The identifier of the investment summary whose investments you want to list. |
| `nextToken` | string | no | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token that indicates the next set of results to retrieve. |
| `maxResults` | integer | no | range 1..100 | The maximum number of investments to return in a single call. Minimum value of 1, maximum value of 100. |

Response (`ListContractualInvestmentsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `items` | list<[Investment](shapes-1.md#investment)> |  | The list of investments for the investment summary. |
| `nextToken` | string | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token to use on subsequent calls to retrieve the next set of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListContractualInvestments`, lines 6492-6525 of the model file, verbatim): Invoke ListContractualInvestments

```json
          {
            "title": "Invoke ListContractualInvestments",
            "input": {
              "contractArn": "arn:aws:billing::123456789012:contract/1a2b3c4d-5e6f-7a8b-9c0d-111122223333",
              "investmentSummaryId": "Example-Investment-Summary-Id",
              "maxResults": 100
            },
            "output": {
              "items": [
                {
                  "outcomeBasedInvestment": {
                    "investmentId": "Investment-Id",
                    "outcomeDescription": "Example outcome description",
                    "attestationWindow": {
                      "startDateInclusive": 1111111111,
                      "endDateInclusive": 1222222222
                    },
                    "investmentRestrictions": [
                      {
                        "amount": {
                          "currencyCode": "USD",
                          "currencyAmount": "50000.00"
                        }
                      }
                    ],
                    "disbursedValue": {
                      "currencyCode": "USD",
                      "currencyAmount": "0.00"
                    }
                  }
                }
              ]
            }
          }
```

### `ListEnterpriseSupportLinkedAccountCharges`

- Returns Support-eligible spend broken down at linked account level.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.ListEnterpriseSupportLinkedAccountCharges`
- CLI: `aws billing list-enterprise-support-linked-account-charges`
- boto3: `list_enterprise_support_linked_account_charges` (client `billing`)
- IAM actions: `billing:ListEnterpriseSupportLinkedAccountCharges`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `linkedAccount`
- Read-only

Request (`ListEnterpriseSupportLinkedAccountChargesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `billingMonth` | string | yes | pattern `^\d{4}-(0[1-9]\|1[0-2])$` | The billing month in YYYY-MM format. This must be a month in the past. |
| `accountId` | string | no | pattern `^[0-9]{12}$` | The linked account ID to filter results to a specific account. If you don't specify a value, the response includes charges for all linked accounts. |
| `maxResults` | integer | no | range 1..100 | The maximum number of results to return per page. Default is 100. |
| `nextToken` | string | no | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token for the next page of results. |

Response (`ListEnterpriseSupportLinkedAccountChargesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `linkedAccount` | list<[LinkedAccountCharge](shapes-1.md#linkedaccountcharge)> | length ..100 | The list of Enterprise Support charges per linked account. |
| `nextToken` | string | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token for the next page of results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSourceViewsForBillingView`

- Lists the source views (managed Amazon Web Services billing views) associated with the billing view.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.ListSourceViewsForBillingView`
- CLI: `aws billing list-source-views-for-billing-view`
- boto3: `list_source_views_for_billing_view` (client `billing`)
- IAM actions: `billing:ListSourceViewsForBillingView`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`, items `sourceViews`
- Read-only

Request (`ListSourceViewsForBillingViewRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[a-zA-Z0-9/:_\+=\.\-@]{0,75}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view. |
| `maxResults` | integer | no | range 1..100 | The number of entries a paginated response contains. |
| `nextToken` | string | no | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token that is used on subsequent calls to list billing views. |

Response (`ListSourceViewsForBillingViewResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `sourceViews` | list<string> | length 1..10 | A list of billing views used as the data source for the custom billing view. |
| `nextToken` | string | length 1..4095; pattern `^[-a-zA-Z0-9+=/_]+$` | The pagination token that is used on subsequent calls to list billing views. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListSourceViewsForBillingView`, lines 6719-6729 of the model file, verbatim): Invoke ListSourceViewsForBillingView

```json
          {
            "title": "Invoke ListSourceViewsForBillingView",
            "input": {
              "arn": "arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899"
            },
            "output": {
              "sourceViews": [
                "arn:aws:billing::123456789101:billingview/primary"
              ]
            }
          }
```

### `ListTagsForResource`

- Lists tags associated with the billing view resource.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.ListTagsForResource`
- CLI: `aws billing list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `billing`)
- IAM actions: `billing:ListTagsForResource`
- Read-only

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:[a-zA-Z0-9/:_\+=\.\@-]{0,70}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) of the resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `resourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | length 0..200 | A list of tag key value pairs that are associated with the resource. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 6816-6829 of the model file, verbatim): Invoke ListTagsForResource

```json
          {
            "title": "Invoke ListTagsForResource",
            "input": {
              "resourceArn": "arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899"
            },
            "output": {
              "resourceTags": [
                {
                  "key": "ExampleTagKey",
                  "value": "ExampleTagValue"
                }
              ]
            }
          }
```

### `RedeemCredits`

- Redeems an Amazon Web Services promotional credit code on behalf of the calling account. On success, a new credit is added to the account's credit ledger with the amount, validity period, and applicable products defined by the promotion. The credit is then automatically applied to subsequent bills according to the standard credit application order.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.RedeemCredits`
- CLI: `aws billing redeem-credits`
- boto3: `redeem_credits` (client `billing`)
- IAM actions: `billing:RedeemCredits`, `aws-portal:ModifyBilling`

Request (`RedeemCreditsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `promoCode` | string | yes | length 1..256; pattern `[^<>"&\%\|'\n\t]*` | The promotional credit code to redeem. |

Response (`RedeemCreditsResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `SplitCredit`

- Splits the available balance of a credit into 2 to 99 new credits in the same account, and cancels the original credit. The new credits keep the original credit's end date and applicable products.<br>The available balance is the remaining balance minus any amount reserved for a bill that isn't finalized. The portions must add up to exactly the available balance. Each portion must be at least 100.00 in the currency of the credit. For example, if the credit is in USD, each portion must be at least USD $100.00. A reserved amount stays on the original credit and still applies to that bill.<br>A credit and every credit split from it count toward a limit of 100 credits. After a split, you can't split or transfer the original credit. You can split or transfer its new credits, and you can split a credit after you transfer it.<br>You must own the credit or be the payer of the account that owns it. You can't undo a split. This operation is idempotent and supports a dry run.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.SplitCredit`
- CLI: `aws billing split-credit`
- boto3: `split_credit` (client `billing`)
- IAM actions: `billing:SplitCredit`
- Idempotent

Request (`SplitCreditRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `creditId` | string | yes | length 1..32; pattern `^[0-9]+$` | The ID of the credit to split. |
| `portions` | list<[SplitPortion](shapes-1.md#splitportion)> | yes | length 2..99 | The new credits to create, one for each portion, in the order listed. |
| `clientToken` | string | no | pattern `^[a-zA-Z0-9-]+$` | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a successful request with the same client token and parameters, the retry completes without performing any further actions. If you reuse a client token with different parameters, the request fails with a `ValidationException`. |
| `dryRun` | boolean | no |  | Specifies whether to validate the request and return the result without changing any credit. |

Response (`SplitCreditResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `parentCreditId` | string | length 1..32; pattern `^[0-9]+$` | The ID of the credit that was split. |
| `childCredits` | list<[ChildCredit](shapes-1.md#childcredit)> | length 2..99 | The new credits, in the order of the requested portions. |
| `dryRun` | boolean |  | Specifies whether the request was a dry run. If `true`, the operation didn't change any credit. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- An API operation for adding one or more tags (key-value pairs) to a resource.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.TagResource`
- CLI: `aws billing tag-resource`
- boto3: `tag_resource` (client `billing`)
- IAM actions: `billing:TagResource`

Request (`TagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:[a-zA-Z0-9/:_\+=\.\@-]{0,70}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) of the resource. |
| `resourceTags` | list<[ResourceTag](shapes-1.md#resourcetag)> | yes | length 0..200 | A list of tag key value pairs that are associated with the resource. |

Response (`TagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `TagResource`, lines 7817-7829 of the model file, verbatim): Invoke TagResource

```json
          {
            "title": "Invoke TagResource",
            "input": {
              "resourceArn": "arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899",
              "resourceTags": [
                {
                  "key": "ExampleTagKey",
                  "value": "ExampleTagValue"
                }
              ]
            },
            "output": {}
          }
```

### `TransferCredit`

- Moves a credit to another account in the same consolidated billing family. The credit keeps its ID, balance, end date, and applicable products. Only the account that owns the credit changes.<br>The transfer removes the credit's sharing settings. The new owner or the payer can set them again. Any amount reserved for a bill that isn't finalized moves with the credit and still applies to that bill.<br>You must be the payer of both accounts. You can't transfer a credit that has ended, has no available balance, or is the original credit of a split. A transfer creates no credit, so it doesn't count toward the split limit, and the payer can transfer the credit back. This operation is idempotent and supports a dry run.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.TransferCredit`
- CLI: `aws billing transfer-credit`
- boto3: `transfer_credit` (client `billing`)
- IAM actions: `billing:TransferCredit`
- Idempotent

Request (`TransferCreditRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `creditId` | string | yes | length 1..32; pattern `^[0-9]+$` | The ID of the credit to transfer. |
| `destinationAccountId` | string | yes | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that becomes the owner of the credit. The account must be in your consolidated billing family and must not be the current owner. |
| `clientToken` | string | no | pattern `^[a-zA-Z0-9-]+$` | A unique, case-sensitive identifier that you provide to ensure that the operation completes no more than one time. If you retry a successful request with the same client token and parameters, the retry completes without performing any further actions. If you reuse a client token with different parameters, the request fails with a `ValidationException`. |
| `dryRun` | boolean | no |  | Specifies whether to validate the request and return the result without changing the credit. |

Response (`TransferCreditResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `sourceCreditId` | string | length 1..32; pattern `^[0-9]+$` | The ID of the transferred credit. The credit keeps this ID. |
| `newCreditId` | string | length 1..32; pattern `^[0-9]+$` | Always the same as `sourceCreditId`, because a transfer moves the credit and creates no new one. A dry run omits this field. |
| `destinationAccountId` | string | pattern `^[0-9]{12}$` | The Amazon Web Services account ID that owns the credit after the transfer. |
| `amount` | string | length 1..32; pattern `^[0-9]{1,25}(\.[0-9]{1,6})?$` | The available balance of the credit, which is its remaining balance minus any amount reserved for a bill that isn't finalized. |
| `dryRun` | boolean |  | Specifies whether the request was a dry run. If `true`, the operation didn't change the credit. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UntagResource`

- Removes one or more tags from a resource. Specify only tag keys in your request. Don't specify the value.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.UntagResource`
- CLI: `aws billing untag-resource`
- boto3: `untag_resource` (client `billing`)
- IAM actions: `billing:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `resourceArn` | string | yes | pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:[a-zA-Z0-9/:_\+=\.\@-]{0,70}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) of the resource. |
| `resourceTagKeys` | list<string> | yes | length 0..200 | A list of tag key value pairs that are associated with the resource. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UntagResource`, lines 8077-8086 of the model file, verbatim): Invoke UntagResource

```json
          {
            "title": "Invoke UntagResource",
            "input": {
              "resourceArn": "arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899",
              "resourceTagKeys": [
                "ExampleTagKey"
              ]
            },
            "output": {}
          }
```

### `UpdateBillingPreferences`

- Updates billing preferences for the specified feature. Each feature targets a distinct billing capability and has its own set of supported keys. The action sets the value for each provided key; keys not present in the request are unchanged.<br>To set sharing keys (`RI_SHARING`, `CREDIT_SHARING`, `CREDIT_LEVEL_SHARING`, `BENEFIT_LEVEL_SHARING`, and sharing keys under `CREDIT_PREFERENCE_OPTIONS`), you must use the management account of a consolidated billing family. To set the `credit/{creditId}/status` key, you must own the credit or use the management account of its family.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.UpdateBillingPreferences`
- CLI: `aws billing update-billing-preferences`
- boto3: `update_billing_preferences` (client `billing`)
- IAM actions: `billing:UpdateBillingPreferences`, `aws-portal:ModifyBilling`

Request (`UpdateBillingPreferencesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `feature` | [BillingFeature](shapes-1.md#billingfeature) | yes |  | The feature to update. Valid values: `BILLING_ALERTS`, `RI_SHARING`, `CREDIT_SHARING`, `CREDIT_LEVEL_SHARING`, `CREDIT_PREFERENCE_OPTIONS`, `BENEFIT_LEVEL_SHARING`. The history features (`RI_SHARING_HISTORY` and `CREDIT_SHARING_HISTORY`) are read-only and cannot be updated. |
| `billingPreferencesPerKey` | list<[BillingPreferenceForKey](shapes-1.md#billingpreferenceforkey)> | yes | length 1.. | Key/value pairs to apply. All keys in a single request must be valid for the specified `feature` and must not be duplicated. For `CREDIT_PREFERENCE_OPTIONS`, all keys must reference the same `creditId`.<br>For `BENEFIT_LEVEL_SHARING`, all keys must reference the same Reserved Instance or Savings Plan. To share it with the accounts in one Cost Category rule, send these three keys with the value `ENABLED`:<br>- `benefit/{ri\|sp}/{benefitId}/sharing/costCategoryArn/{costCategoryArn}`<br>- `benefit/{ri\|sp}/{benefitId}/sharing/ruleName/{ruleName}`<br>- `benefit/{ri\|sp}/{benefitId}/sharing/mode/{prioritized\|restricted}`<br>With `prioritized`, any benefit that the rule's accounts don't use goes to the rest of your consolidated billing family, following your family sharing settings. With `restricted`, only the owner and the rule's accounts receive it. The Cost Category must belong to your account. To stop sharing, send the same three keys with the value `DISABLED`.<br>For `RI_SHARING` and `CREDIT_SHARING`, you can share benefits by account group. Each rule in a Cost Category is one group. Send exactly one of these group keys with the value `ENABLED`:<br>- `open-sharing` - Share across the whole consolidated billing family, with no groups.<br>- `costcategory-prioritized/{costCategoryArn}` - Share within each group first, then with the rest of the family.<br>- `costcategory-restricted/{costCategoryArn}` - An account in a group shares only with accounts in the same group.<br>For `RI_SHARING`, the `costcategory-` keys use a Cost Category that supports the `billing:rispgroupsharing` resource type. To use a Cost Category that supports the `billing:benefitgroupsharing` resource type, use the `benefitgroup-prioritized/` or `benefitgroup-restricted/` prefix instead. For `CREDIT_SHARING`, the Cost Category must support the `billing:benefitgroupsharing` resource type. The Cost Category must belong to your account. `GetBillingPreferences` returns the group key that is in effect. |

Response (`UpdateBillingPreferencesResponse`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

### `UpdateBillingView`

- An API to update the attributes of the billing view.
- HTTP: `POST /` with `X-Amz-Target: AWSBilling.UpdateBillingView`
- CLI: `aws billing update-billing-view`
- boto3: `update_billing_view` (client `billing`)
- IAM actions: `billing:UpdateBillingView`
- Idempotent

Request (`UpdateBillingViewRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[a-zA-Z0-9/:_\+=\.\-@]{0,75}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view. |
| `name` | string | no | length 1..128; pattern `^[ a-zA-Z0-9_\+=\.\-@]+$`; sensitive | The name of the billing view. |
| `description` | string | no | length 0..1024; pattern `^([ a-zA-Z0-9_\+=\.\-@]+)?$`; sensitive | The description of the billing view. |
| `dataFilterExpression` | [Expression](shapes-1.md#expression) | no |  | See [Expression](https://docs.aws.amazon.com/aws-cost-management/latest/APIReference/API_billing_Expression.html). Billing view only supports `LINKED_ACCOUNT`, `Tags`, and `CostCategories`. |

Response (`UpdateBillingViewResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `arn` | string | pattern `^arn:aws[a-z-]*:(billing)::[0-9]{12}:billingview/[a-zA-Z0-9/:_\+=\.\-@]{0,75}[a-zA-Z0-9]$` | The Amazon Resource Name (ARN) that can be used to uniquely identify the billing view. |
| `updatedAt` | timestamp |  | The time when the billing view was last updated. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BillingViewHealthStatusException`](shapes-1.md#billingviewhealthstatusexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServerException`](shapes-1.md#internalserverexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceQuotaExceededException`](shapes-1.md#servicequotaexceededexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`ValidationException`](shapes-1.md#validationexception)

Example from the model (`smithy.api#examples` of `UpdateBillingView`, lines 8211-8230 of the model file, verbatim): Invoke UpdateBillingView

```json
          {
            "title": "Invoke UpdateBillingView",
            "input": {
              "name": "Example Custom Billing View",
              "arn": "arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899",
              "description": "Custom Billing View Example -- updated description",
              "dataFilterExpression": {
                "dimensions": {
                  "key": "LINKED_ACCOUNT",
                  "values": [
                    "000000000000"
                  ]
                }
              }
            },
            "output": {
              "arn": "arn:aws:billing::123456789101:billingview/custom-46f47cb2-a11d-43f3-983d-470b5708a899",
              "updatedAt": 1719792001
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/billing/service/2023-09-07/billing-2023-09-07.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_billing.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/billing/2023-09-07/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 3 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/billing/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
