---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route-53-domains/service/2014-05-15/route-53-domains-2014-05-15.json
---

# Amazon Route 53 Domains operations (route-53-domains)

## Signature / Usage

Operations of `route-53-domains` (sdkId `Route 53 Domains`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AcceptDomainTransferFromAnotherAwsAccount`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: Route53Domains_v20140515.AcceptDomainTransferFromAnotherAwsAccount
```

## Options / Props

### `AcceptDomainTransferFromAnotherAwsAccount`

- Accepts the transfer of a domain from another Amazon Web Services account to the currentAmazon Web Services account. You initiate a transfer between Amazon Web Services accounts using [TransferDomainToAnotherAwsAccount](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_TransferDomainToAnotherAwsAccount.html).<br>If you use the CLI command at [accept-domain-transfer-from-another-aws-account](https://docs.aws.amazon.com/cli/latest/reference/route53domains/accept-domain-transfer-from-another-aws-account.html), use JSON format as input instead of text because otherwise CLI will throw an error from domain transfer input that includes single quotes.<br>Use either [ListOperations](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_ListOperations.html) or [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html) to determine whether the operation succeeded. [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html) provides additional information, for example, `Domain Transfer from Aws Account 111122223333 has been cancelled`.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.AcceptDomainTransferFromAnotherAwsAccount`
- CLI: `aws route53domains accept-domain-transfer-from-another-aws-account`
- boto3: `accept_domain_transfer_from_another_aws_account` (client `route53domains`)
- IAM actions: `route53domains:AcceptDomainTransferFromAnotherAwsAccount`

Request (`AcceptDomainTransferFromAnotherAwsAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain that was specified when another Amazon Web Services account submitted a [TransferDomainToAnotherAwsAccount](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_TransferDomainToAnotherAwsAccount.html) request. |
| `Password` | string | yes | sensitive | The password that was returned by the [TransferDomainToAnotherAwsAccount](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_TransferDomainToAnotherAwsAccount.html) request. |

Response (`AcceptDomainTransferFromAnotherAwsAccountResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | Identifier for tracking the progress of the request. To query the operation status, use [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html). |

Errors: [`DomainLimitExceeded`](shapes-1.md#domainlimitexceeded), [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `AssociateDelegationSignerToDomain`

- Creates a delegation signer (DS) record in the registry zone for this domain name.<br>Note that creating DS record at the registry impacts DNSSEC validation of your DNS records. This action may render your domain name unavailable on the internet if the steps are completed in the wrong order, or with incorrect timing. For more information about DNSSEC signing, see [Configuring DNSSEC signing](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/dns-configuring-dnssec.html) in the Route 53 developer guide.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.AssociateDelegationSignerToDomain`
- CLI: `aws route53domains associate-delegation-signer-to-domain`
- boto3: `associate_delegation_signer_to_domain` (client `route53domains`)
- IAM actions: `route53domains:AssociateDelegationSignerToDomain`

Request (`AssociateDelegationSignerToDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain. |
| `SigningAttributes` | [DnssecSigningAttributes](shapes-1.md#dnssecsigningattributes) | yes |  | The information about a key, including the algorithm, public key-value, and flags. |

Response (`AssociateDelegationSignerToDomainResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | The identifier for tracking the progress of the request. To query the operation status, use [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html). |

Errors: [`DnssecLimitExceeded`](shapes-1.md#dnsseclimitexceeded), [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`TLDRulesViolation`](shapes-1.md#tldrulesviolation), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `CancelDomainTransferToAnotherAwsAccount`

- Cancels the transfer of a domain from the current Amazon Web Services account to another Amazon Web Services account. You initiate a transfer betweenAmazon Web Services accounts using [TransferDomainToAnotherAwsAccount](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_TransferDomainToAnotherAwsAccount.html).<br>Important:<br>You must cancel the transfer before the other Amazon Web Services account accepts the transfer using [AcceptDomainTransferFromAnotherAwsAccount](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_AcceptDomainTransferFromAnotherAwsAccount.html).<br>Use either [ListOperations](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_ListOperations.html) or [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html) to determine whether the operation succeeded. [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html) provides additional information, for example, `Domain Transfer from Aws Account 111122223333 has been cancelled`.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.CancelDomainTransferToAnotherAwsAccount`
- CLI: `aws route53domains cancel-domain-transfer-to-another-aws-account`
- boto3: `cancel_domain_transfer_to_another_aws_account` (client `route53domains`)
- IAM actions: `route53domains:CancelDomainTransferToAnotherAwsAccount`

Request (`CancelDomainTransferToAnotherAwsAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain for which you want to cancel the transfer to another Amazon Web Services account. |

Response (`CancelDomainTransferToAnotherAwsAccountResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | The identifier that `TransferDomainToAnotherAwsAccount` returned to track the progress of the request. Because the transfer request was canceled, the value is no longer valid, and you can't use `GetOperationDetail` to query the operation status. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `CheckDomainAvailability`

- This operation checks the availability of one domain name. Note that if the availability status of a domain is pending, you must submit another request to determine the availability of the domain name.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.CheckDomainAvailability`
- CLI: `aws route53domains check-domain-availability`
- boto3: `check_domain_availability` (client `route53domains`)
- IAM actions: `route53domains:CheckDomainAvailability`

Request (`CheckDomainAvailabilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain that you want to get availability for. The top-level domain (TLD), such as .com, must be a TLD that Route 53 supports. For a list of supported TLDs, see [Domains that You Can Register with Amazon Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/registrar-tld-list.html) in the Amazon Route 53 Developer Guide.<br>The domain name can contain only the following characters:<br>- Letters a through z. Domain names are not case sensitive.<br>- Numbers 0 through 9.<br>- Hyphen (-). You can't specify a hyphen at the beginning or end of a label.<br>- Period (.) to separate the labels in the name, such as the `.` in `example.com`.<br>Internationalized domain names are not supported for some top-level domains. To determine whether the TLD that you want to use supports internationalized domain names, see [Domains that You Can Register with Amazon Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/registrar-tld-list.html). For more information, see [Formatting Internationalized Domain Names](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DomainNameFormat.html#domain-name-format-idns). |
| `IdnLangCode` | string | no | pattern `^(\|[A-Za-z]{2,3})$` | Reserved for future use. |

Response (`CheckDomainAvailabilityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Availability` | [DomainAvailability](shapes-1.md#domainavailability) |  | Whether the domain name is available for registering.<br>Note:<br>You can register only domains designated as `AVAILABLE`.<br>Valid values:<br>AVAILABLE<br>The domain name is available.<br>AVAILABLE_RESERVED<br>The domain name is reserved under specific conditions.<br>AVAILABLE_PREORDER<br>The domain name is available and can be preordered.<br>DONT_KNOW<br>The TLD registry didn't reply with a definitive answer about whether the domain name is available. Route 53 can return this response for a variety of reasons, for example, the registry is performing maintenance. Try again later.<br>INVALID_NAME_FOR_TLD<br>The TLD isn't valid. For example, it can contain characters that aren't allowed.<br>PENDING<br>The TLD registry didn't return a response in the expected amount of time. When the response is delayed, it usually takes just a few extra seconds. You can resubmit the request immediately.<br>RESERVED<br>The domain name has been reserved for another person or organization.<br>UNAVAILABLE<br>The domain name is not available.<br>UNAVAILABLE_PREMIUM<br>The domain name is not available.<br>UNAVAILABLE_RESTRICTED<br>The domain name is forbidden. |
| `Price` | [PriceWithCurrency](shapes-1.md#pricewithcurrency) |  | The price to register the domain name, in the currency that `Currency` specifies. If the domain has registry premium pricing, this price is different from the standard rate for the TLD that `ListPrices` returns. Use `PriceType` to determine which rate applies.<br>This element is returned only when `Availability` is `AVAILABLE`. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`TLDInMaintenance`](shapes-1.md#tldinmaintenance), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `CheckDomainTransferability`

- Checks whether a domain name can be transferred to Amazon Route 53.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.CheckDomainTransferability`
- CLI: `aws route53domains check-domain-transferability`
- boto3: `check_domain_transferability` (client `route53domains`)
- IAM actions: `route53domains:CheckDomainTransferability`

Request (`CheckDomainTransferabilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain that you want to transfer to Route 53. The top-level domain (TLD), such as .com, must be a TLD that Route 53 supports. For a list of supported TLDs, see [Domains that You Can Register with Amazon Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/registrar-tld-list.html) in the Amazon Route 53 Developer Guide.<br>The domain name can contain only the following characters:<br>- Letters a through z. Domain names are not case sensitive.<br>- Numbers 0 through 9.<br>- Hyphen (-). You can't specify a hyphen at the beginning or end of a label.<br>- Period (.) to separate the labels in the name, such as the `.` in `example.com`. |
| `AuthCode` | string | no | length 0..1024; sensitive | If the registrar for the top-level domain (TLD) requires an authorization code to transfer the domain, the code that you got from the current registrar for the domain. |

Response (`CheckDomainTransferabilityResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Transferability` | [DomainTransferability](shapes-1.md#domaintransferability) |  | A complex type that contains information about whether the specified domain can be transferred to Route 53. |
| `Message` | string |  | Provides an explanation for when a domain can't be transferred. |
| `Price` | [PriceWithCurrency](shapes-1.md#pricewithcurrency) |  | The price to transfer the domain name to Route 53, in the currency that `Currency` specifies. If the domain has registry premium pricing, this price is different from the standard rate for the TLD that `ListPrices` returns. Use `PriceType` to determine which rate applies.<br>This element is returned only when Route 53 can determine whether the domain is transferable. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`TLDInMaintenance`](shapes-1.md#tldinmaintenance), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `DeleteDomain`

- This operation deletes the specified domain. This action is permanent. For more information, see [Deleting a domain name registration](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/domain-delete.html).<br>To transfer the domain registration to another registrar, use the transfer process that’s provided by the registrar to which you want to transfer the registration. Otherwise, the following apply:<br>- You can’t get a refund for the cost of a deleted domain registration.<br>- The registry for the top-level domain might hold the domain name for a brief time before releasing it for other users to register (varies by registry).<br>- When the registration has been deleted, we'll send you a confirmation to the registrant contact. The email will come from `noreply@domainnameverification.net` or `noreply@emailverification.info` or `noreply@registrar.amazon`.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.DeleteDomain`
- CLI: `aws route53domains delete-domain`
- boto3: `delete_domain` (client `route53domains`)
- IAM actions: `route53domains:DeleteDomain`

Request (`DeleteDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | Name of the domain to be deleted. |

Response (`DeleteDomainResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | Identifier for tracking the progress of the request. To query the operation status, use [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html). |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`TLDRulesViolation`](shapes-1.md#tldrulesviolation), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `DeleteTagsForDomain`

- This operation deletes the specified tags for a domain.<br>All tag operations are eventually consistent; subsequent operations might not immediately represent all issued operations.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.DeleteTagsForDomain`
- CLI: `aws route53domains delete-tags-for-domain`
- boto3: `delete_tags_for_domain` (client `route53domains`)
- IAM actions: `route53domains:DeleteTagsForDomain`

Request (`DeleteTagsForDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The domain for which you want to delete one or more tags. |
| `TagsToDelete` | list<string> | yes |  | A list of tag keys to delete. |

Response (`DeleteTagsForDomainResponse`):

(no members)

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `DisableDomainAutoRenew`

- This operation disables automatic renewal of domain registration for the specified domain.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.DisableDomainAutoRenew`
- CLI: `aws route53domains disable-domain-auto-renew`
- boto3: `disable_domain_auto_renew` (client `route53domains`)
- IAM actions: `route53domains:DisableDomainAutoRenew`

Request (`DisableDomainAutoRenewRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain that you want to disable automatic renewal for. |

Response (`DisableDomainAutoRenewResponse`):

(no members)

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `DisableDomainTransferLock`

- This operation removes the transfer lock on the domain (specifically the `clientTransferProhibited` status) to allow domain transfers. We recommend you refrain from performing this action unless you intend to transfer the domain to a different registrar. Successful submission returns an operation ID that you can use to track the progress and completion of the action. If the request is not completed successfully, the domain registrant will be notified by email.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.DisableDomainTransferLock`
- CLI: `aws route53domains disable-domain-transfer-lock`
- boto3: `disable_domain_transfer_lock` (client `route53domains`)
- IAM actions: `route53domains:DisableDomainTransferLock`

Request (`DisableDomainTransferLockRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain that you want to remove the transfer lock for. |

Response (`DisableDomainTransferLockResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | Identifier for tracking the progress of the request. To query the operation status, use [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html). |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`TLDRulesViolation`](shapes-1.md#tldrulesviolation), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `DisassociateDelegationSignerFromDomain`

- Deletes a delegation signer (DS) record in the registry zone for this domain name.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.DisassociateDelegationSignerFromDomain`
- CLI: `aws route53domains disassociate-delegation-signer-from-domain`
- boto3: `disassociate_delegation_signer_from_domain` (client `route53domains`)
- IAM actions: `route53domains:DisassociateDelegationSignerFromDomain`

Request (`DisassociateDelegationSignerFromDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | Name of the domain. |
| `Id` | string | yes |  | An internal identification number assigned to each DS record after it’s created. You can retrieve it as part of DNSSEC information returned by [GetDomainDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetDomainDetail.html). |

Response (`DisassociateDelegationSignerFromDomainResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | Identifier for tracking the progress of the request. To query the operation status, use [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html). |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`TLDRulesViolation`](shapes-1.md#tldrulesviolation), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `EnableDomainAutoRenew`

- This operation configures Amazon Route 53 to automatically renew the specified domain before the domain registration expires. The cost of renewing your domain registration is billed to your Amazon Web Services account.<br>The period during which you can renew a domain name varies by TLD. For a list of TLDs and their renewal policies, see [Domains That You Can Register with Amazon Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/registrar-tld-list.html) in the Amazon Route 53 Developer Guide. Route 53 requires that you renew before the end of the renewal period so we can complete processing before the deadline.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.EnableDomainAutoRenew`
- CLI: `aws route53domains enable-domain-auto-renew`
- boto3: `enable_domain_auto_renew` (client `route53domains`)
- IAM actions: `route53domains:EnableDomainAutoRenew`

Request (`EnableDomainAutoRenewRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain that you want to enable automatic renewal for. |

Response (`EnableDomainAutoRenewResponse`):

(no members)

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`TLDRulesViolation`](shapes-1.md#tldrulesviolation), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `EnableDomainTransferLock`

- This operation sets the transfer lock on the domain (specifically the `clientTransferProhibited` status) to prevent domain transfers. Successful submission returns an operation ID that you can use to track the progress and completion of the action. If the request is not completed successfully, the domain registrant will be notified by email.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.EnableDomainTransferLock`
- CLI: `aws route53domains enable-domain-transfer-lock`
- boto3: `enable_domain_transfer_lock` (client `route53domains`)
- IAM actions: `route53domains:EnableDomainTransferLock`

Request (`EnableDomainTransferLockRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain that you want to set the transfer lock for. |

Response (`EnableDomainTransferLockResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | Identifier for tracking the progress of the request. To use this ID to query the operation status, use GetOperationDetail. |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`TLDRulesViolation`](shapes-1.md#tldrulesviolation), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `GetContactReachabilityStatus`

- For operations that require confirmation that the email address for the registrant contact is valid, such as registering a new domain, this operation returns information about whether the registrant contact has responded.<br>If you want us to resend the email, use the `ResendContactReachabilityEmail` operation.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.GetContactReachabilityStatus`
- CLI: `aws route53domains get-contact-reachability-status`
- boto3: `get_contact_reachability_status` (client `route53domains`)
- IAM actions: `route53domains:GetContactReachabilityStatus`

Request (`GetContactReachabilityStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | no | length 0..255 | The name of the domain for which you want to know whether the registrant contact has confirmed that the email address is valid. |

Response (`GetContactReachabilityStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `domainName` | string | length 0..255 | The domain name for which you requested the reachability status. |
| `status` | [ReachabilityStatus](shapes-1.md#reachabilitystatus) |  | Whether the registrant contact has responded. Values include the following:<br>PENDING<br>We sent the confirmation email and haven't received a response yet.<br>DONE<br>We sent the email and got confirmation from the registrant contact.<br>EXPIRED<br>The time limit expired before the registrant contact responded. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `GetDomainDetail`

- This operation returns detailed information about a specified domain that is associated with the current Amazon Web Services account. Contact information for the domain is also returned as part of the output.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.GetDomainDetail`
- CLI: `aws route53domains get-domain-detail`
- boto3: `get_domain_detail` (client `route53domains`)
- IAM actions: `route53domains:GetDomainDetail`

Request (`GetDomainDetailRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain that you want to get detailed information about. |

Response (`GetDomainDetailResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DomainName` | string | length 0..255 | The name of a domain. |
| `Nameservers` | list<[Nameserver](shapes-1.md#nameserver)> |  | The name servers of the domain. |
| `AutoRenew` | boolean |  | Specifies whether the domain registration is set to renew automatically. |
| `AdminContact` | [ContactDetail](shapes-1.md#contactdetail) | sensitive | Provides details about the domain administrative contact. |
| `RegistrantContact` | [ContactDetail](shapes-1.md#contactdetail) | sensitive | Provides details about the domain registrant. |
| `TechContact` | [ContactDetail](shapes-1.md#contactdetail) | sensitive | Provides details about the domain technical contact. |
| `AdminPrivacy` | boolean |  | Specifies whether contact information is concealed from WHOIS queries. If the value is `true`, WHOIS ("who is") queries return contact information either for Amazon Registrar or for our registrar associate, Gandi. If the value is `false`, WHOIS queries return the information that you entered for the admin contact. |
| `RegistrantPrivacy` | boolean |  | Specifies whether contact information is concealed from WHOIS queries. If the value is `true`, WHOIS ("who is") queries return contact information either for Amazon Registrar or for our registrar associate, Gandi. If the value is `false`, WHOIS queries return the information that you entered for the registrant contact (domain owner). |
| `TechPrivacy` | boolean |  | Specifies whether contact information is concealed from WHOIS queries. If the value is `true`, WHOIS ("who is") queries return contact information either for Amazon Registrar or for our registrar associate, Gandi. If the value is `false`, WHOIS queries return the information that you entered for the technical contact. |
| `RegistrarName` | string |  | Name of the registrar of the domain as identified in the registry. |
| `WhoIsServer` | string |  | The fully qualified name of the WHOIS server that can answer the WHOIS query for the domain. |
| `RegistrarUrl` | string |  | Web address of the registrar. |
| `AbuseContactEmail` | string | length 0..254; sensitive | Email address to contact to report incorrect contact information for a domain, to report that the domain is being used to send spam, to report that someone is cybersquatting on a domain name, or report some other type of abuse. |
| `AbuseContactPhone` | string | length 0..30; sensitive | Phone number for reporting abuse. |
| `RegistryDomainId` | string |  | Reserved for future use. |
| `CreationDate` | timestamp |  | The date when the domain was created as found in the response to a WHOIS query. The date and time is in Unix time format and Coordinated Universal time (UTC). |
| `UpdatedDate` | timestamp |  | The last updated date of the domain as found in the response to a WHOIS query. The date and time is in Unix time format and Coordinated Universal time (UTC). |
| `ExpirationDate` | timestamp |  | The date when the registration for the domain is set to expire. The date and time is in Unix time format and Coordinated Universal time (UTC). |
| `Reseller` | string |  | Reserved for future use. |
| `DnsSec` | string |  | Deprecated. |
| `StatusList` | list<string> |  | An array of domain name status codes, also known as Extensible Provisioning Protocol (EPP) status codes.<br>ICANN, the organization that maintains a central database of domain names, has developed a set of domain name status codes that tell you the status of a variety of operations on a domain name, for example, registering a domain name, transferring a domain name to another registrar, renewing the registration for a domain name, and so on. All registrars use this same set of status codes.<br>For a current list of domain name status codes and an explanation of what each code means, go to the [ICANN website](https://www.icann.org/) and search for `epp status codes`. (Search on the ICANN website; web searches sometimes return an old version of the document.) |
| `DnssecKeys` | list<[DnssecKey](shapes-1.md#dnsseckey)> |  | A complex type that contains information about the DNSSEC configuration. |
| `BillingContact` | [ContactDetail](shapes-1.md#contactdetail) | sensitive | Provides details about the domain billing contact. |
| `BillingPrivacy` | boolean |  | Specifies whether contact information is concealed from WHOIS queries. If the value is `true`, WHOIS ("who is") queries return contact information either for Amazon Registrar or for our registrar associate, Gandi. If the value is `false`, WHOIS queries return the information that you entered for the billing contact. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `GetDomainPrices`

- Returns the following prices for the specified domain:<br>- Registration<br>- Transfer<br>- Owner change<br>- Renewal<br>- Restoration<br>For most domains, the prices match the standard prices for the TLD that the [ListPrices](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_ListPrices.html) operation returns. For a premium domain, the registry sets the price individually. Premium prices might differ from the standard prices and can change over time.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.GetDomainPrices`
- CLI: `aws route53domains get-domain-prices`
- boto3: `get_domain_prices` (client `route53domains`)
- IAM actions: `route53domains:GetDomainPrices`
- Read-only

Request (`GetDomainPricesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain that you want to get the prices for. |

Response (`GetDomainPricesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DomainPrice` | [DomainPrice](shapes-1.md#domainprice) |  | The registration, transfer, owner change, renewal, and restoration prices for the specified domain. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`TLDInMaintenance`](shapes-1.md#tldinmaintenance), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `GetDomainSuggestions`

- The GetDomainSuggestions operation returns a list of suggested domain names.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.GetDomainSuggestions`
- CLI: `aws route53domains get-domain-suggestions`
- boto3: `get_domain_suggestions` (client `route53domains`)
- IAM actions: `route53domains:GetDomainSuggestions`

Request (`GetDomainSuggestionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | A domain name that you want to use as the basis for a list of possible domain names. The top-level domain (TLD), such as .com, must be a TLD that Route 53 supports. For a list of supported TLDs, see [Domains that You Can Register with Amazon Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/registrar-tld-list.html) in the Amazon Route 53 Developer Guide.<br>The domain name can contain only the following characters:<br>- Letters a through z. Domain names are not case sensitive.<br>- Numbers 0 through 9.<br>- Hyphen (-). You can't specify a hyphen at the beginning or end of a label.<br>- Period (.) to separate the labels in the name, such as the `.` in `example.com`.<br>Internationalized domain names are not supported for some top-level domains. To determine whether the TLD that you want to use supports internationalized domain names, see [Domains that You Can Register with Amazon Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/registrar-tld-list.html). |
| `SuggestionCount` | integer | yes | model default `0` | The number of suggested domain names that you want Route 53 to return. Specify a value between 1 and 50. Note that fewer than the requested number might be returned. |
| `OnlyAvailable` | boolean | yes |  | If `OnlyAvailable` is `true`, Route 53 returns only domain names that are available. If `OnlyAvailable` is `false`, Route 53 returns domain names without checking whether they're available to be registered. To determine whether the domain is available, call `checkDomainAvailability` for each suggestion.<br>If `OnlyAvailable` is `false`, Route 53 does not return pricing information for the suggested domain names. |
| `OnlyStandardPrices` | boolean | no |  | If `true`, Route 53 returns only domain names that are priced at the standard registration rate for their TLD. If `false`, Route 53 includes domain names with premium pricing in the suggestions list. The default is `true`. |

Response (`GetDomainSuggestionsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SuggestionsList` | list<[DomainSuggestion](shapes-1.md#domainsuggestion)> |  | A list of possible domain names. If you specified `true` for `OnlyAvailable` in the request, the list contains only domains that are available for registration. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`TLDInMaintenance`](shapes-1.md#tldinmaintenance), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `GetOperationDetail`

- This operation returns the current status of an operation that is not completed.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.GetOperationDetail`
- CLI: `aws route53domains get-operation-detail`
- boto3: `get_operation_detail` (client `route53domains`)
- IAM actions: `route53domains:GetOperationDetail`

Request (`GetOperationDetailRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OperationId` | string | yes | length 0..255 | The identifier for the operation for which you want to get the status. Route 53 returned the identifier in the response to the original request. |

Response (`GetOperationDetailResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | The identifier for the operation. |
| `Status` | [OperationStatus](shapes-1.md#operationstatus) |  | The current status of the requested operation in the system. |
| `Message` | string |  | Detailed information on the status including possible errors. |
| `DomainName` | string | length 0..255 | The name of a domain. |
| `Type` | [OperationType](shapes-1.md#operationtype) |  | The type of operation that was requested. |
| `SubmittedDate` | timestamp |  | The date when the request was submitted. |
| `LastUpdatedDate` | timestamp |  | The date when the operation was last updated. |
| `StatusFlag` | [StatusFlag](shapes-1.md#statusflag) |  | Lists any outstanding operations that require customer action. Valid values are:<br>- `PENDING_ACCEPTANCE`: The operation is waiting for acceptance from the account that is receiving the domain.<br>- `PENDING_CUSTOMER_ACTION`: The operation is waiting for customer action, for example, returning an email.<br>- `PENDING_AUTHORIZATION`: The operation is waiting for the form of authorization. For more information, see [ResendOperationAuthorization](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_ResendOperationAuthorization.html).<br>- `PENDING_PAYMENT_VERIFICATION`: The operation is waiting for the payment method to validate.<br>- `PENDING_SUPPORT_CASE`: The operation includes a support case and is waiting for its resolution. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput)

### `ListDomains`

- This operation returns all the domain names registered with Amazon Route 53 for the current Amazon Web Services account if no filtering conditions are used.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.ListDomains`
- CLI: `aws route53domains list-domains`
- boto3: `list_domains` (client `route53domains`)
- IAM actions: `route53domains:ListDomains`
- Paginated: inputToken `Marker`, outputToken `NextPageMarker`, items `Domains`, pageSize `MaxItems`

Request (`ListDomainsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `FilterConditions` | list<[FilterCondition](shapes-1.md#filtercondition)> | no |  | A complex type that contains information about the filters applied during the `ListDomains` request. The filter conditions can include domain name and domain expiration. |
| `SortCondition` | [SortCondition](shapes-1.md#sortcondition) | no |  | A complex type that contains information about the requested ordering of domains in the returned list. |
| `Marker` | string | no | length 0..4096 | For an initial request for a list of domains, omit this element. If the number of domains that are associated with the current Amazon Web Services account is greater than the value that you specified for `MaxItems`, you can use `Marker` to return additional domains. Get the value of `NextPageMarker` from the previous response, and submit another request that includes the value of `NextPageMarker` in the `Marker` element.<br>Constraints: The marker must match the value specified in the previous request. |
| `MaxItems` | integer | no | range ..100 | Number of domains to be returned.<br>Default: 20 |

Response (`ListDomainsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Domains` | list<[DomainSummary](shapes-1.md#domainsummary)> |  | A list of domains. |
| `NextPageMarker` | string | length 0..4096 | If there are more domains than you specified for `MaxItems` in the request, submit another request and include the value of `NextPageMarker` in the value of `Marker`. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput)

### `ListOperations`

- Returns information about all of the operations that return an operation ID and that have ever been performed on domains that were registered by the current account.<br>This command runs only in the us-east-1 Region.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.ListOperations`
- CLI: `aws route53domains list-operations`
- boto3: `list_operations` (client `route53domains`)
- IAM actions: `route53domains:ListOperations`
- Paginated: inputToken `Marker`, outputToken `NextPageMarker`, items `Operations`, pageSize `MaxItems`

Request (`ListOperationsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubmittedSince` | timestamp | no |  | An optional parameter that lets you get information about all the operations that you submitted after a specified date and time. Specify the date and time in Unix time format and Coordinated Universal time (UTC). |
| `Marker` | string | no | length 0..4096 | For an initial request for a list of operations, omit this element. If the number of operations that are not yet complete is greater than the value that you specified for `MaxItems`, you can use `Marker` to return additional operations. Get the value of `NextPageMarker` from the previous response, and submit another request that includes the value of `NextPageMarker` in the `Marker` element. |
| `MaxItems` | integer | no | range ..100 | Number of domains to be returned.<br>Default: 20 |
| `Status` | list<[OperationStatus](shapes-1.md#operationstatus)> | no | length 0..5 | The status of the operations. |
| `Type` | list<[OperationType](shapes-1.md#operationtype)> | no | length 0..21 | An arrays of the domains operation types. |
| `SortBy` | [ListOperationsSortAttributeName](shapes-1.md#listoperationssortattributename) | no |  | The sort type for returned values. |
| `SortOrder` | [SortOrder](shapes-1.md#sortorder) | no |  | The sort order for returned values, either ascending or descending. |

Response (`ListOperationsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Operations` | list<[OperationSummary](shapes-1.md#operationsummary)> |  | Lists summaries of the operations. |
| `NextPageMarker` | string | length 0..4096 | If there are more operations than you specified for `MaxItems` in the request, submit another request and include the value of `NextPageMarker` in the value of `Marker`. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput)

### `ListPrices`

- Lists the following prices for either all the TLDs supported by Route 53, or the specified TLD:<br>- Registration<br>- Transfer<br>- Owner change<br>- Renewal<br>- Restoration<br>Note:<br>The prices that `ListPrices` returns are the standard rates for a TLD. `ListPrices` doesn't return registry premium prices, which apply to individual domain names rather than to a TLD. To get accurate pricing for a specific domain name, including premium prices, call `GetDomainPrices`.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.ListPrices`
- CLI: `aws route53domains list-prices`
- boto3: `list_prices` (client `route53domains`)
- IAM actions: `route53domains:ListPrices`
- Paginated: inputToken `Marker`, outputToken `NextPageMarker`, items `Prices`, pageSize `MaxItems`

Request (`ListPricesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Tld` | string | no | length 2..255 | The TLD for which you want to receive the pricing information. For example. `.net`.<br>If a `Tld` value is not provided, a list of prices for all TLDs supported by Route 53 is returned. |
| `Marker` | string | no | length 0..4096 | For an initial request for a list of prices, omit this element. If the number of prices that are not yet complete is greater than the value that you specified for `MaxItems`, you can use `Marker` to return additional prices. Get the value of `NextPageMarker` from the previous response, and submit another request that includes the value of `NextPageMarker` in the `Marker` element.<br>Used only for all TLDs. If you specify a TLD, don't specify a `Marker`. |
| `MaxItems` | integer | no | range ..1000 | Number of `Prices` to be returned.<br>Used only for all TLDs. If you specify a TLD, don't specify a `MaxItems`. |

Response (`ListPricesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Prices` | list<[DomainPrice](shapes-1.md#domainprice)> |  | A complex type that includes all the pricing information. If you specify a TLD, this array contains only the pricing for that TLD. |
| `NextPageMarker` | string | length 0..4096 | If there are more prices than you specified for `MaxItems` in the request, submit another request and include the value of `NextPageMarker` in the value of `Marker`.<br>Used only for all TLDs. If you specify a TLD, don't specify a `NextPageMarker`. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `ListTagsForDomain`

- This operation returns all of the tags that are associated with the specified domain.<br>All tag operations are eventually consistent; subsequent operations might not immediately represent all issued operations.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.ListTagsForDomain`
- CLI: `aws route53domains list-tags-for-domain`
- boto3: `list_tags_for_domain` (client `route53domains`)
- IAM actions: `route53domains:ListTagsForDomain`

Request (`ListTagsForDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The domain for which you want to get a list of tags. |

Response (`ListTagsForDomainResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagList` | list<[Tag](shapes-1.md#tag)> |  | A list of the tags that are associated with the specified domain. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `PushDomain`

- Moves a domain from Amazon Web Services to another registrar.<br>Supported actions:<br>- Changes the IPS tags of a .uk domain, and pushes it to transit. Transit means that the domain is ready to be transferred to another registrar.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.PushDomain`
- CLI: `aws route53domains push-domain`
- boto3: `push_domain` (client `route53domains`)
- IAM actions: `route53domains:PushDomain`

Request (`PushDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | Name of the domain. |
| `Target` | string | yes | length 1..255 | New IPS tag for the domain. |

Response: none

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`TLDInMaintenance`](shapes-1.md#tldinmaintenance), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `RegisterDomain`

- This operation registers a domain. For some top-level domains (TLDs), this operation requires extra parameters.<br>When you register a domain, Amazon Route 53 does the following:<br>- Creates a Route 53 hosted zone that has the same name as the domain. Route 53 assigns four name servers to your hosted zone and automatically updates your domain registration with the names of these name servers.<br>- Enables auto renew, so your domain registration will renew automatically each year. We'll notify you in advance of the renewal date so you can choose whether to renew the registration.<br>- Optionally enables privacy protection, so WHOIS queries return contact for the registrar or the phrase "REDACTED FOR PRIVACY", or "On behalf of \<domain name> owner." If you don't enable privacy protection, WHOIS queries return the information that you entered for the administrative, registrant, and technical contacts.<br>Note:<br>While some domains may allow different privacy settings per contact, we recommend specifying the same privacy setting for all contacts.<br>- If registration is successful, returns an operation ID that you can use to track the progress and completion of the action. If the request is not completed successfully, the domain registrant is notified by email.<br>- Charges your Amazon Web Services account an amount based on the top-level domain. For more information, see [Amazon Route 53 Pricing](http://aws.amazon.com/route53/pricing/).
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.RegisterDomain`
- CLI: `aws route53domains register-domain`
- boto3: `register_domain` (client `route53domains`)
- IAM actions: `route53domains:RegisterDomain`, `route53:CreateHostedZone`

Request (`RegisterDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The domain name that you want to register. The top-level domain (TLD), such as .com, must be a TLD that Route 53 supports. For a list of supported TLDs, see [Domains that You Can Register with Amazon Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/registrar-tld-list.html) in the Amazon Route 53 Developer Guide.<br>The domain name can contain only the following characters:<br>- Letters a through z. Domain names are not case sensitive.<br>- Numbers 0 through 9.<br>- Hyphen (-). You can't specify a hyphen at the beginning or end of a label.<br>- Period (.) to separate the labels in the name, such as the `.` in `example.com`.<br>Internationalized domain names are not supported for some top-level domains. To determine whether the TLD that you want to use supports internationalized domain names, see [Domains that You Can Register with Amazon Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/registrar-tld-list.html). For more information, see [Formatting Internationalized Domain Names](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/DomainNameFormat.html#domain-name-format-idns). |
| `IdnLangCode` | string | no | pattern `^(\|[A-Za-z]{2,3})$` | Reserved for future use. |
| `DurationInYears` | integer | yes | range 1..10 | The number of years that you want to register the domain for. Domains are registered for a minimum of one year. The maximum period depends on the top-level domain. For the range of valid values for your domain, see [Domains that You Can Register with Amazon Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/registrar-tld-list.html) in the Amazon Route 53 Developer Guide.<br>Default: 1 |
| `AutoRenew` | boolean | no |  | Indicates whether the domain will be automatically renewed (`true`) or not (`false`). Auto renewal only takes effect after the account is charged.<br>Default: `true` |
| `AdminContact` | [ContactDetail](shapes-1.md#contactdetail) | yes | sensitive | Provides detailed contact information. For information about the values that you specify for each element, see [ContactDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_ContactDetail.html). |
| `RegistrantContact` | [ContactDetail](shapes-1.md#contactdetail) | yes | sensitive | Provides detailed contact information. For information about the values that you specify for each element, see [ContactDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_ContactDetail.html). |
| `TechContact` | [ContactDetail](shapes-1.md#contactdetail) | yes | sensitive | Provides detailed contact information. For information about the values that you specify for each element, see [ContactDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_ContactDetail.html). |
| `PrivacyProtectAdminContact` | boolean | no |  | Whether you want to conceal contact information from WHOIS queries. If you specify `true`, WHOIS ("who is") queries return contact information either for Amazon Registrar or for our registrar associate, Gandi. If you specify `false`, WHOIS queries return the information that you entered for the admin contact.<br>Note:<br>You must specify the same privacy setting for the administrative, billing, registrant, and technical contacts.<br>Default: `true` |
| `PrivacyProtectRegistrantContact` | boolean | no |  | Whether you want to conceal contact information from WHOIS queries. If you specify `true`, WHOIS ("who is") queries return contact information either for Amazon Registrar or for our registrar associate, Gandi. If you specify `false`, WHOIS queries return the information that you entered for the registrant contact (the domain owner).<br>Note:<br>You must specify the same privacy setting for the administrative, billing, registrant, and technical contacts.<br>Default: `true` |
| `PrivacyProtectTechContact` | boolean | no |  | Whether you want to conceal contact information from WHOIS queries. If you specify `true`, WHOIS ("who is") queries return contact information either for Amazon Registrar or for our registrar associate, Gandi. If you specify `false`, WHOIS queries return the information that you entered for the technical contact.<br>Note:<br>You must specify the same privacy setting for the administrative, billing, registrant, and technical contacts.<br>Default: `true` |
| `BillingContact` | [ContactDetail](shapes-1.md#contactdetail) | no | sensitive | Provides detailed contact information. For information about the values that you specify for each element, see [ContactDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_ContactDetail.html). |
| `PrivacyProtectBillingContact` | boolean | no |  | Whether you want to conceal contact information from WHOIS queries. If you specify `true`, WHOIS ("who is") queries return contact information either for Amazon Registrar or for our registrar associate, Gandi. If you specify `false`, WHOIS queries return the information that you entered for the billing contact.<br>Note:<br>You must specify the same privacy setting for the administrative, billing, registrant, and technical contacts. |
| `Consent` | [Consent](shapes-1.md#consent) | no |  | Specifies the maximum price that you agree to pay to register the domain name. This element is required if the domain has registry premium pricing, and optional if the domain is priced at the standard rate for its TLD. If you include it and the registration price is more than `MaxPrice`, the request fails. |

Response (`RegisterDomainResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | Identifier for tracking the progress of the request. To query the operation status, use [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html). |

Errors: [`DomainLimitExceeded`](shapes-1.md#domainlimitexceeded), [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`TLDRulesViolation`](shapes-1.md#tldrulesviolation), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `RejectDomainTransferFromAnotherAwsAccount`

- Rejects the transfer of a domain from another Amazon Web Services account to the current Amazon Web Services account. You initiate a transfer betweenAmazon Web Services accounts using [TransferDomainToAnotherAwsAccount](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_TransferDomainToAnotherAwsAccount.html).<br>Use either [ListOperations](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_ListOperations.html) or [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html) to determine whether the operation succeeded. [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html) provides additional information, for example, `Domain Transfer from Aws Account 111122223333 has been cancelled`.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.RejectDomainTransferFromAnotherAwsAccount`
- CLI: `aws route53domains reject-domain-transfer-from-another-aws-account`
- boto3: `reject_domain_transfer_from_another_aws_account` (client `route53domains`)
- IAM actions: `route53domains:RejectDomainTransferFromAnotherAwsAccount`

Request (`RejectDomainTransferFromAnotherAwsAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain that was specified when another Amazon Web Services account submitted a [TransferDomainToAnotherAwsAccount](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_TransferDomainToAnotherAwsAccount.html) request. |

Response (`RejectDomainTransferFromAnotherAwsAccountResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | The identifier that `TransferDomainToAnotherAwsAccount` returned to track the progress of the request. Because the transfer request was rejected, the value is no longer valid, and you can't use `GetOperationDetail` to query the operation status. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `RenewDomain`

- This operation renews a domain for the specified number of years. The cost of renewing your domain is billed to your Amazon Web Services account.<br>We recommend that you renew your domain several weeks before the expiration date. Some TLD registries delete domains before the expiration date if you haven't renewed far enough in advance. For more information about renewing domain registration, see [Renewing Registration for a Domain](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/domain-renew.html) in the Amazon Route 53 Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.RenewDomain`
- CLI: `aws route53domains renew-domain`
- boto3: `renew_domain` (client `route53domains`)
- IAM actions: `route53domains:RenewDomain`

Request (`RenewDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain that you want to renew. |
| `DurationInYears` | integer | no | range 1..10 | The number of years that you want to renew the domain for. The maximum number of years depends on the top-level domain. For the range of valid values for your domain, see [Domains that You Can Register with Amazon Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/registrar-tld-list.html) in the Amazon Route 53 Developer Guide.<br>Default: 1 |
| `CurrentExpiryYear` | integer | yes | model default `0` | The year when the registration for the domain is set to expire. This value must match the current expiration date for the domain. |
| `Consent` | [Consent](shapes-1.md#consent) | no |  | Specifies the maximum price that you agree to pay to renew the domain name. This element is required if the domain has registry premium pricing, and optional if the domain is priced at the standard rate for its TLD. If you include it and the renewal price is more than `MaxPrice`, the request fails. |

Response (`RenewDomainResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | Identifier for tracking the progress of the request. To query the operation status, use [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html). |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`TLDRulesViolation`](shapes-1.md#tldrulesviolation), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `ResendContactReachabilityEmail`

- For operations that require confirmation that the email address for the registrant contact is valid, such as registering a new domain, this operation resends the confirmation email to the current email address for the registrant contact.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.ResendContactReachabilityEmail`
- CLI: `aws route53domains resend-contact-reachability-email`
- boto3: `resend_contact_reachability_email` (client `route53domains`)
- IAM actions: `route53domains:ResendContactReachabilityEmail`

Request (`ResendContactReachabilityEmailRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `domainName` | string | no | length 0..255 | The name of the domain for which you want Route 53 to resend a confirmation email to the registrant contact. |

Response (`ResendContactReachabilityEmailResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `domainName` | string | length 0..255 | The domain name for which you requested a confirmation email. |
| `emailAddress` | string | length 0..254; sensitive | The email address for the registrant contact at the time that we sent the verification email. |
| `isAlreadyVerified` | boolean |  | `True` if the email address for the registrant contact has already been verified, and `false` otherwise. If the email address has already been verified, we don't send another confirmation email. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`TLDInMaintenance`](shapes-1.md#tldinmaintenance), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `ResendOperationAuthorization`

- Resend the form of authorization email for this operation.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.ResendOperationAuthorization`
- CLI: `aws route53domains resend-operation-authorization`
- boto3: `resend_operation_authorization` (client `route53domains`)
- IAM actions: `route53domains:ResendOperationAuthorization`

Request (`ResendOperationAuthorizationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OperationId` | string | yes | length 0..255 | Operation ID. |

Response: none

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`TLDInMaintenance`](shapes-1.md#tldinmaintenance)

### `RestoreDomain`

- Restores a domain that has expired, or was deleted, before it becomes available for others to register. The cost of restoring your domain is billed to your Amazon Web Services account.<br>Not every TLD registry supports restoring domains, and the period during which a domain can be restored varies by TLD. To find out whether your domain can be restored and the period during which you can restore it, see [Domains that you can register with Amazon Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/registrar-tld-list.html) in the Amazon Route 53 Developer Guide.<br>Important:<br>Restoring a domain typically costs more, and sometimes much more, than registering or renewing a domain. To get the restoration price for a domain before you restore it, use [GetDomainPrices](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetDomainPrices.html).<br>Restoration is asynchronous. The response includes an operation ID that you can use with [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html) to track the progress of the request. When the restoration succeeds, the domain reappears in the response to [ListDomains](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_ListDomains.html).<br>For more information, see [Restoring an expired or deleted domain](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/domain-restore-expired.html) in the Amazon Route 53 Developer Guide.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.RestoreDomain`
- CLI: `aws route53domains restore-domain`
- boto3: `restore_domain` (client `route53domains`)
- IAM actions: `route53domains:RestoreDomain`

Request (`RestoreDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain that you want to restore. The domain must have been registered to the Amazon Web Services account that submits the request. |
| `Consent` | [Consent](shapes-1.md#consent) | no |  | Specifies the maximum price that you agree to pay to restore the domain name. This element is required if the domain has registry premium pricing, and optional if the domain is priced at the standard rate for its TLD. If you include it and the restoration price is more than `MaxPrice`, the request fails. |

Response (`RestoreDomainResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | Identifier for tracking the progress of the request. To query the operation status, use [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html). |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `RetrieveDomainAuthCode`

- This operation returns the authorization code for the domain. To transfer a domain to another registrar, you provide this value to the new registrar.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.RetrieveDomainAuthCode`
- CLI: `aws route53domains retrieve-domain-auth-code`
- boto3: `retrieve_domain_auth_code` (client `route53domains`)
- IAM actions: `route53domains:RetrieveDomainAuthCode`

Request (`RetrieveDomainAuthCodeRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain that you want to get an authorization code for. |

Response (`RetrieveDomainAuthCodeResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AuthCode` | string | length 0..1024; sensitive | The authorization code for the domain. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`TLDInMaintenance`](shapes-1.md#tldinmaintenance), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `TransferDomain`

- Transfers a domain from another registrar to Amazon Route 53.<br>For more information about transferring domains, see the following topics:<br>- For transfer requirements, a detailed procedure, and information about viewing the status of a domain that you're transferring to Route 53, see [Transferring Registration for a Domain to Amazon Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/domain-transfer-to-route-53.html) in the Amazon Route 53 Developer Guide.<br>- For information about how to transfer a domain from one Amazon Web Services account to another, see [TransferDomainToAnotherAwsAccount](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_TransferDomainToAnotherAwsAccount.html).<br>- For information about how to transfer a domain to another domain registrar, see [Transferring a Domain from Amazon Route 53 to Another Registrar](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/domain-transfer-from-route-53.html) in the Amazon Route 53 Developer Guide.<br>Important:<br>During the transfer of any country code top-level domains (ccTLDs) to Route 53, except for .cc and .tv, updates to the owner contact are ignored and the owner contact data from the registry is used. You can update the owner contact after the transfer is complete. For more information, see [UpdateDomainContact](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_UpdateDomainContact.html).<br>If the registrar for your domain is also the DNS service provider for the domain, we highly recommend that you transfer your DNS service to Route 53 or to another DNS service provider before you transfer your registration. Some registrars provide free DNS service when you purchase a domain registration. When you transfer the registration, the previous registrar will not renew your domain registration and could end your DNS service at any time.<br>Important:<br>If the registrar for your domain is also the DNS service provider for the domain and you don't transfer DNS service to another provider, your website, email, and the web applications associated with the domain might become unavailable.<br>If the transfer is successful, this method returns an operation ID that you can use to track the progress and completion of the action. If the transfer doesn't complete successfully, the domain registrant will be notified by email.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.TransferDomain`
- CLI: `aws route53domains transfer-domain`
- boto3: `transfer_domain` (client `route53domains`)
- IAM actions: `route53domains:TransferDomain`

Request (`TransferDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain that you want to transfer to Route 53. The top-level domain (TLD), such as .com, must be a TLD that Route 53 supports. For a list of supported TLDs, see [Domains that You Can Register with Amazon Route 53](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/registrar-tld-list.html) in the Amazon Route 53 Developer Guide.<br>The domain name can contain only the following characters:<br>- Letters a through z. Domain names are not case sensitive.<br>- Numbers 0 through 9.<br>- Hyphen (-). You can't specify a hyphen at the beginning or end of a label.<br>- Period (.) to separate the labels in the name, such as the `.` in `example.com`. |
| `IdnLangCode` | string | no | pattern `^(\|[A-Za-z]{2,3})$` | Reserved for future use. |
| `DurationInYears` | integer | no | range 1..10 | Reserved for future use.<br>Currently, the effect of a domain transfer on the registration period varies by TLD. For information about how transferring a domain affects the expiration date, see the Transfer Term column in the pricing information at [Amazon Route 53 Pricing](http://aws.amazon.com/route53/pricing/).<br>Default: 1 |
| `Nameservers` | list<[Nameserver](shapes-1.md#nameserver)> | no |  | Contains details for the host and glue IP addresses. |
| `AuthCode` | string | no | length 0..1024; sensitive | The authorization code for the domain. You get this value from the current registrar. |
| `AutoRenew` | boolean | no |  | Indicates whether the domain will be automatically renewed (true) or not (false). Auto renewal only takes effect after the account is charged.<br>Default: true |
| `AdminContact` | [ContactDetail](shapes-1.md#contactdetail) | yes | sensitive | Provides detailed contact information. |
| `RegistrantContact` | [ContactDetail](shapes-1.md#contactdetail) | yes | sensitive | Provides detailed contact information. |
| `TechContact` | [ContactDetail](shapes-1.md#contactdetail) | yes | sensitive | Provides detailed contact information. |
| `PrivacyProtectAdminContact` | boolean | no |  | Whether you want to conceal contact information from WHOIS queries. If you specify `true`, WHOIS ("who is") queries return contact information for the registrar, the phrase "REDACTED FOR PRIVACY", or "On behalf of \<domain name> owner.".<br>Note:<br>While some domains may allow different privacy settings per contact, we recommend specifying the same privacy setting for all contacts.<br>Default: `true` |
| `PrivacyProtectRegistrantContact` | boolean | no |  | Whether you want to conceal contact information from WHOIS queries. If you specify `true`, WHOIS ("who is") queries return contact information either for Amazon Registrar or for our registrar associate, Gandi. If you specify `false`, WHOIS queries return the information that you entered for the registrant contact (domain owner).<br>Note:<br>You must specify the same privacy setting for the administrative, billing, registrant, and technical contacts.<br>Default: `true` |
| `PrivacyProtectTechContact` | boolean | no |  | Whether you want to conceal contact information from WHOIS queries. If you specify `true`, WHOIS ("who is") queries return contact information either for Amazon Registrar or for our registrar associate, Gandi. If you specify `false`, WHOIS queries return the information that you entered for the technical contact.<br>Note:<br>You must specify the same privacy setting for the administrative, billing, registrant, and technical contacts.<br>Default: `true` |
| `BillingContact` | [ContactDetail](shapes-1.md#contactdetail) | no | sensitive | Provides detailed contact information. |
| `PrivacyProtectBillingContact` | boolean | no |  | Whether you want to conceal contact information from WHOIS queries. If you specify `true`, WHOIS ("who is") queries return contact information either for Amazon Registrar or for our registrar associate, Gandi. If you specify `false`, WHOIS queries return the information that you entered for the billing contact.<br>Note:<br>You must specify the same privacy setting for the administrative, billing, registrant, and technical contacts. |
| `Consent` | [Consent](shapes-1.md#consent) | no |  | Specifies the maximum price that you agree to pay to transfer the domain name to Route 53. This element is required if the domain has registry premium pricing, and optional if the domain is priced at the standard rate for its TLD. If you include it and the transfer price is more than `MaxPrice`, the request fails. |

Response (`TransferDomainResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | Identifier for tracking the progress of the request. To query the operation status, use [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html). |

Errors: [`DomainLimitExceeded`](shapes-1.md#domainlimitexceeded), [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`TLDRulesViolation`](shapes-1.md#tldrulesviolation), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `TransferDomainToAnotherAwsAccount`

- Transfers a domain from the current Amazon Web Services account to another Amazon Web Services account. Note the following:<br>- The Amazon Web Services account that you're transferring the domain to must accept the transfer. If the other account doesn't accept the transfer within 3 days, we cancel the transfer. See [AcceptDomainTransferFromAnotherAwsAccount](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_AcceptDomainTransferFromAnotherAwsAccount.html).<br>- You can cancel the transfer before the other account accepts it. See [CancelDomainTransferToAnotherAwsAccount](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_CancelDomainTransferToAnotherAwsAccount.html).<br>- The other account can reject the transfer. See [RejectDomainTransferFromAnotherAwsAccount](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_RejectDomainTransferFromAnotherAwsAccount.html).<br>Important:<br>When you transfer a domain from one Amazon Web Services account to another, Route 53 doesn't transfer the hosted zone that is associated with the domain. DNS resolution isn't affected if the domain and the hosted zone are owned by separate accounts, so transferring the hosted zone is optional. For information about transferring the hosted zone to another Amazon Web Services account, see [Migrating a Hosted Zone to a Different Amazon Web Services Account](https://docs.aws.amazon.com/Route53/latest/DeveloperGuide/hosted-zones-migrating.html) in the Amazon Route 53 Developer Guide.<br>Use either [ListOperations](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_ListOperations.html) or [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html) to determine whether the operation succeeded. [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html) provides additional information, for example, `Domain Transfer from Aws Account 111122223333 has been cancelled`.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.TransferDomainToAnotherAwsAccount`
- CLI: `aws route53domains transfer-domain-to-another-aws-account`
- boto3: `transfer_domain_to_another_aws_account` (client `route53domains`)
- IAM actions: `route53domains:TransferDomainToAnotherAwsAccount`

Request (`TransferDomainToAnotherAwsAccountRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain that you want to transfer from the current Amazon Web Services account to another account. |
| `AccountId` | string | yes | length 12..12; pattern `^(\d{12})$` | The account ID of the Amazon Web Services account that you want to transfer the domain to, for example, `111122223333`. |

Response (`TransferDomainToAnotherAwsAccountResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | Identifier for tracking the progress of the request. To query the operation status, use [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html). |
| `Password` | string | sensitive | To finish transferring a domain to another Amazon Web Services account, the account that the domain is being transferred to must submit an [AcceptDomainTransferFromAnotherAwsAccount](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_AcceptDomainTransferFromAnotherAwsAccount.html) request. The request must include the value of the `Password` element that was returned in the `TransferDomainToAnotherAwsAccount` response. |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `UpdateDomainContact`

- This operation updates the contact information for a particular domain. You must specify information for at least one contact: registrant, administrator, or technical.<br>If the update is successful, this method returns an operation ID that you can use to track the progress and completion of the operation. If the request is not completed successfully, the domain registrant will be notified by email.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.UpdateDomainContact`
- CLI: `aws route53domains update-domain-contact`
- boto3: `update_domain_contact` (client `route53domains`)
- IAM actions: `route53domains:UpdateDomainContact`

Request (`UpdateDomainContactRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain that you want to update contact information for. |
| `AdminContact` | [ContactDetail](shapes-1.md#contactdetail) | no | sensitive | Provides detailed contact information. |
| `RegistrantContact` | [ContactDetail](shapes-1.md#contactdetail) | no | sensitive | Provides detailed contact information. |
| `TechContact` | [ContactDetail](shapes-1.md#contactdetail) | no | sensitive | Provides detailed contact information. |
| `Consent` | [Consent](shapes-1.md#consent) | no |  | The maximum amount that you agree to pay for the owner change. Required if the domain is not free (consent price is more than USD $0.00). |
| `BillingContact` | [ContactDetail](shapes-1.md#contactdetail) | no | sensitive | Provides detailed contact information. |

Response (`UpdateDomainContactResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | Identifier for tracking the progress of the request. To query the operation status, use [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html). |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`TLDRulesViolation`](shapes-1.md#tldrulesviolation), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `UpdateDomainContactPrivacy`

- This operation updates the specified domain contact's privacy setting. When privacy protection is enabled, your contact information is replaced with contact information for the registrar or with the phrase "REDACTED FOR PRIVACY", or "On behalf of \<domain name> owner."<br>Note:<br>While some domains may allow different privacy settings per contact, we recommend specifying the same privacy setting for all contacts.<br>This operation affects only the contact information for the specified contact type (administrative, registrant, or technical). If the request succeeds, Amazon Route 53 returns an operation ID that you can use with [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html) to track the progress and completion of the action. If the request doesn't complete successfully, the domain registrant will be notified by email.<br>Important:<br>By disabling the privacy service via API, you consent to the publication of the contact information provided for this domain via the public WHOIS database. You certify that you are the registrant of this domain name and have the authority to make this decision. You may withdraw your consent at any time by enabling privacy protection using either `UpdateDomainContactPrivacy` or the Route 53 console. Enabling privacy protection removes the contact information provided for this domain from the WHOIS database. For more information on our privacy practices, see [https://aws.amazon.com/privacy/](https://aws.amazon.com/privacy/).
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.UpdateDomainContactPrivacy`
- CLI: `aws route53domains update-domain-contact-privacy`
- boto3: `update_domain_contact_privacy` (client `route53domains`)
- IAM actions: `route53domains:UpdateDomainContactPrivacy`

Request (`UpdateDomainContactPrivacyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain that you want to update the privacy setting for. |
| `AdminPrivacy` | boolean | no |  | Whether you want to conceal contact information from WHOIS queries. If you specify `true`, WHOIS ("who is") queries return contact information either for Amazon Registrar or for our registrar associate, Gandi. If you specify `false`, WHOIS queries return the information that you entered for the admin contact.<br>Note:<br>You must specify the same privacy setting for the administrative, billing, registrant, and technical contacts. |
| `RegistrantPrivacy` | boolean | no |  | Whether you want to conceal contact information from WHOIS queries. If you specify `true`, WHOIS ("who is") queries return contact information either for Amazon Registrar or for our registrar associate, Gandi. If you specify `false`, WHOIS queries return the information that you entered for the registrant contact (domain owner).<br>Note:<br>You must specify the same privacy setting for the administrative, billing, registrant, and technical contacts. |
| `TechPrivacy` | boolean | no |  | Whether you want to conceal contact information from WHOIS queries. If you specify `true`, WHOIS ("who is") queries return contact information either for Amazon Registrar or for our registrar associate, Gandi. If you specify `false`, WHOIS queries return the information that you entered for the technical contact.<br>Note:<br>You must specify the same privacy setting for the administrative, billing, registrant, and technical contacts. |
| `BillingPrivacy` | boolean | no |  | Whether you want to conceal contact information from WHOIS queries. If you specify `true`, WHOIS ("who is") queries return contact information either for Amazon Registrar or for our registrar associate, Gandi. If you specify `false`, WHOIS queries return the information that you entered for the billing contact.<br>Note:<br>You must specify the same privacy setting for the administrative, billing, registrant, and technical contacts. |

Response (`UpdateDomainContactPrivacyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | Identifier for tracking the progress of the request. To use this ID to query the operation status, use GetOperationDetail. |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`TLDRulesViolation`](shapes-1.md#tldrulesviolation), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `UpdateDomainNameservers`

- This operation replaces the current set of name servers for the domain with the specified set of name servers. If you use Amazon Route 53 as your DNS service, specify the four name servers in the delegation set for the hosted zone for the domain.<br>If successful, this operation returns an operation ID that you can use to track the progress and completion of the action. If the request is not completed successfully, the domain registrant will be notified by email.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.UpdateDomainNameservers`
- CLI: `aws route53domains update-domain-nameservers`
- boto3: `update_domain_nameservers` (client `route53domains`)
- IAM actions: `route53domains:UpdateDomainNameservers`

Request (`UpdateDomainNameserversRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The name of the domain that you want to change name servers for. |
| `FIAuthKey` | string | no | length 0..255; deprecated; sensitive | The authorization key for .fi domains |
| `Nameservers` | list<[Nameserver](shapes-1.md#nameserver)> | yes |  | A list of new name servers for the domain. |

Response (`UpdateDomainNameserversResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `OperationId` | string | length 0..255 | Identifier for tracking the progress of the request. To query the operation status, use [GetOperationDetail](https://docs.aws.amazon.com/Route53/latest/APIReference/API_domains_GetOperationDetail.html). |

Errors: [`DuplicateRequest`](shapes-1.md#duplicaterequest), [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`TLDRulesViolation`](shapes-1.md#tldrulesviolation), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `UpdateTagsForDomain`

- This operation adds or updates tags for a specified domain.<br>All tag operations are eventually consistent; subsequent operations might not immediately represent all issued operations.
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.UpdateTagsForDomain`
- CLI: `aws route53domains update-tags-for-domain`
- boto3: `update_tags_for_domain` (client `route53domains`)
- IAM actions: `route53domains:UpdateTagsForDomain`

Request (`UpdateTagsForDomainRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainName` | string | yes | length 0..255 | The domain for which you want to add or update tags. |
| `TagsToUpdate` | list<[Tag](shapes-1.md#tag)> | no |  | A list of the tag keys and values that you want to add or update. If you specify a key that already exists, the corresponding value will be replaced. |

Response (`UpdateTagsForDomainResponse`):

(no members)

Errors: [`InvalidInput`](shapes-1.md#invalidinput), [`OperationLimitExceeded`](shapes-1.md#operationlimitexceeded), [`UnsupportedTLD`](shapes-1.md#unsupportedtld)

### `ViewBilling`

- Returns all the domain-related billing records for the current Amazon Web Services account for a specified period
- HTTP: `POST /` with `X-Amz-Target: Route53Domains_v20140515.ViewBilling`
- CLI: `aws route53domains view-billing`
- boto3: `view_billing` (client `route53domains`)
- IAM actions: `route53domains:ViewBilling`
- Paginated: inputToken `Marker`, outputToken `NextPageMarker`, items `BillingRecords`, pageSize `MaxItems`

Request (`ViewBillingRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Start` | timestamp | no |  | The beginning date and time for the time period for which you want a list of billing records. Specify the date and time in Unix time format and Coordinated Universal time (UTC). |
| `End` | timestamp | no |  | The end date and time for the time period for which you want a list of billing records. Specify the date and time in Unix time format and Coordinated Universal time (UTC). |
| `Marker` | string | no | length 0..4096 | For an initial request for a list of billing records, omit this element. If the number of billing records that are associated with the current Amazon Web Services account during the specified period is greater than the value that you specified for `MaxItems`, you can use `Marker` to return additional billing records. Get the value of `NextPageMarker` from the previous response, and submit another request that includes the value of `NextPageMarker` in the `Marker` element.<br>Constraints: The marker must match the value of `NextPageMarker` that was returned in the previous response. |
| `MaxItems` | integer | no | range ..100 | The number of billing records to be returned.<br>Default: 20 |

Response (`ViewBillingResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextPageMarker` | string | length 0..4096 | If there are more billing records than you specified for `MaxItems` in the request, submit another request and include the value of `NextPageMarker` in the value of `Marker`. |
| `BillingRecords` | list<[BillingRecord](shapes-1.md#billingrecord)> |  | A summary of billing records. |

Errors: [`InvalidInput`](shapes-1.md#invalidinput)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/route-53-domains/service/2014-05-15/route-53-domains-2014-05-15.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: output members of the operation `GetDomainDetail`: the model description of `DnsSec` says "Deprecated.".
- Deprecated: input members of the operation `UpdateDomainNameservers`: `FIAuthKey` is marked deprecated in the Smithy model (`smithy.api#deprecated`, no message).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_route53domains.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/route53domains/2014-05-15/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/route53domains/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
