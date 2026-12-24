---
source: https://recaptchaenterprise.googleapis.com/$discovery/rest?version=v1
---

# reCAPTCHA Enterprise API message schemas (recaptchaenterprise)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/recaptchaenterprise/`.

### `GoogleCloudRecaptchaenterpriseV1AccountDefenderAssessment`

- Account defense risk assessment.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1AccountDefenderAssessmentAccountRiskReason`

- Risk explainability reasons for Account defense.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1AccountDefenderAssessmentAccountTakeoverVerdict`

- Account takeover risk assessment.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1AccountDefenderAssessmentAccountTrustReason`

- Trust explainability reasons for Account defense.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1AccountVerificationInfo`

- Information about account verification, used for identity verification.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1AddIpOverrideRequest`

- The AddIpOverride request message.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1AddIpOverrideResponse`

- Response for AddIpOverride.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRecaptchaenterpriseV1AndroidKeySettings`

- Settings specific to keys that can be used by Android apps.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1AnnotateAssessmentRequest`

- The request message to annotate an Assessment.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1AnnotateAssessmentResponse`

- Empty response for AnnotateAssessment.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRecaptchaenterpriseV1AppleDeveloperId`

- Contains fields that are required to perform Apple-specific integrity checks.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1Assessment`

- A reCAPTCHA Enterprise assessment resource.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1AssessmentEnvironment`

- The environment creating the assessment. This describes your environment (the system invoking CreateAssessment), NOT the environment of your user.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1Bot`

- Bot information and metadata.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1BotVerificationInfo`

- Verification metadata and trust assessment for a detected bot.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1ChallengeMetrics`

- Metrics related to challenges.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1ChallengeRule`

- A rule to configure the behavior of reCAPTCHA for conditionally presenting a challenge.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1ChallengeRuleChallengeOutcome`

- Indicates that a challenge should be presented to the user.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1ChallengeRuleEvaluation`

- Information about the evaluation of a `ChallengeRule`.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRecaptchaenterpriseV1ChallengeRuleGroup`

- A collection of challenge rules that applies to one or more actions.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1ChallengeRuleNoChallengeOutcome`

- Indicates that no challenge should be presented to the user.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRecaptchaenterpriseV1ClientSettings`

- Configuration for clients to protect with reCAPTCHA.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1EndpointVerificationInfo`

- Information about a verification endpoint that can be used for 2FA.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1Event`

- The event being assessed.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1ExpressKeySettings`

- Settings specific to keys that can be used for reCAPTCHA Express.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRecaptchaenterpriseV1FirewallAction`

- An individual action. Each action represents what to do if a policy matches.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1FirewallActionAllowAction`

- An allow action continues processing a request unimpeded.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRecaptchaenterpriseV1FirewallActionBlockAction`

- A block action serves an HTTP error code a prevents the request from hitting the backend.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRecaptchaenterpriseV1FirewallActionIncludeRecaptchaScriptAction`

- An include reCAPTCHA script action involves injecting reCAPTCHA JavaScript code into the HTML returned by the site backend. This reCAPTCHA script is tasked with collecting user signals on the requested web page, issuing tokens as a cookie within the site domain, and enabling their utilization in subsequent page requests.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRecaptchaenterpriseV1FirewallActionRedirectAction`

- A redirect action returns a 307 (temporary redirect) response, pointing the user to a reCAPTCHA interstitial page to attach a token.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRecaptchaenterpriseV1FirewallActionSetHeaderAction`

- A set header action sets a header and forwards the request to the backend. This can be used to trigger custom protection implemented on the backend.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1FirewallActionSubstituteAction`

- A substitute action transparently serves a different page than the one requested.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1FirewallPolicy`

- A FirewallPolicy represents a single matching pattern and resulting actions to take.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1FirewallPolicyAssessment`

- Policy config assessment.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1FraudPreventionAssessment`

- Assessment for Fraud Prevention.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1FraudPreventionAssessmentBehavioralTrustVerdict`

- Information about behavioral trust of the transaction.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1FraudPreventionAssessmentCardTestingVerdict`

- Information about card testing fraud, where an adversary is testing fraudulently obtained cards or brute forcing their details.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1FraudPreventionAssessmentRiskReason`

- Risk reasons applicable to the Fraud Prevention assessment.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1FraudPreventionAssessmentStolenInstrumentVerdict`

- Information about stolen instrument fraud, where the user is not the legitimate owner of the instrument being used for the purchase.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1FraudSignals`

- Fraud signals describing users and cards involved in the transaction.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1FraudSignalsCardSignals`

- Signals describing the payment card used in this transaction.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1FraudSignalsUserSignals`

- Signals describing the user involved in this transaction.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1IOSKeySettings`

- Settings specific to keys that can be used by iOS apps.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1IpOverrideData`

- Information about the IP or IP range override.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1Key`

- A key used to identify and configure applications (web and/or mobile) that use reCAPTCHA Enterprise.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1ListFirewallPoliciesResponse`

- Response to request to list firewall policies belonging to a project.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1ListIpOverridesResponse`

- Response for ListIpOverrides.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1ListKeysResponse`

- Response to request to list keys in a project.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1ListRelatedAccountGroupMembershipsResponse`

- The response to a `ListRelatedAccountGroupMemberships` call.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1ListRelatedAccountGroupsResponse`

- The response to a `ListRelatedAccountGroups` call.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1Metrics`

- Metrics for a single Key.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1MigrateKeyRequest`

- The migrate key request message.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1PhoneAuthenticationEvent`

- Details on a phone authentication event
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1PhoneFraudAssessment`

- Assessment for Phone Fraud
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1Policy`

- A complete configuration set containing multiple grouped rules defining the behavior of reCAPTCHA for fraud detection and prevention.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1PolicyEvaluation`

- Information about the policy evaluation.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1PrivatePasswordLeakVerification`

- Private password leak verification info.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1ProtectedEndpoint`

- Configuration for an API endpoint to protect with reCAPTCHA.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1ProtectedEndpointGroup`

- Configuration for API endpoints to protect with reCAPTCHA.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1RelatedAccountGroup`

- A group of related accounts.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1RelatedAccountGroupMembership`

- A membership in a group of related accounts.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1RemoveIpOverrideRequest`

- The RemoveIpOverride request message.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1RemoveIpOverrideResponse`

- Response for RemoveIpOverride.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRecaptchaenterpriseV1ReorderFirewallPoliciesRequest`

- The reorder firewall policies request message.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1ReorderFirewallPoliciesResponse`

- The reorder firewall policies response message.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRecaptchaenterpriseV1RetrieveLegacySecretKeyResponse`

- Secret key is used only in legacy reCAPTCHA. It must be used in a 3rd party integration with legacy reCAPTCHA.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1RiskAnalysis`

- Risk analysis result for an event.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1ScoreDistribution`

- Score distribution.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1ScoreMetrics`

- Metrics related to scoring.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1SearchRelatedAccountGroupMembershipsRequest`

- The request message to search related account group memberships.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1SearchRelatedAccountGroupMembershipsResponse`

- The response to a `SearchRelatedAccountGroupMemberships` call.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1SmsTollFraudVerdict`

- Information about SMS toll fraud.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1TestingOptions`

- Options for user acceptance testing.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1TokenProperties`

- Properties of the provided event token.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1TokenPropertiesClientProperties`

- Information collected by the reCAPTCHA Enterprise client-side integration when the token is generated.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1TransactionData`

- Transaction data associated with a payment protected by reCAPTCHA Enterprise.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1TransactionDataAddress`

- Structured address format for billing and shipping addresses.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1TransactionDataGatewayInfo`

- Details about the transaction from the gateway.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1TransactionDataItem`

- Line items being purchased in this transaction.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1TransactionDataUser`

- Details about a user's account involved in the transaction.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1TransactionEvent`

- Describes an event in the lifecycle of a payment transaction.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1UniversalKeySettings`

- Settings for keys that are configured through their Policy.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudRecaptchaenterpriseV1UserId`

- An identifier associated with a user.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1UserInfo`

- User information associated with a request protected by reCAPTCHA Enterprise.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1WafSettings`

- Settings specific to keys that can be used for WAF (Web Application Firewall).
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1WebKeySettings`

- Settings specific to keys that can be used by websites.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1WebKeySettingsActionSettings`

- Per-action challenge settings.
- Version: v1

### `GoogleCloudRecaptchaenterpriseV1WebKeySettingsChallengeSettings`

- Settings for POLICY_BASED_CHALLENGE keys to control when a challenge is triggered.
- Version: v1

### `GoogleProtobufEmpty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleRpcStatus`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1

### Shape of `GoogleCloudRecaptchaenterpriseV1AccountDefenderAssessment`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "accountTakeoverVerdict": "GoogleCloudRecaptchaenterpriseV1AccountDefenderAssessmentAccountTakeoverVerdict",
  "labels": "array<string enum>"
}
```

### Example `GoogleCloudRecaptchaenterpriseV1AccountDefenderAssessment` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "accountTakeoverVerdict": {},
  "labels": []
}
```

## Options / Props

### `GoogleCloudRecaptchaenterpriseV1AccountDefenderAssessment` fields

| Field | Type | Description |
|---|---|---|
| `accountTakeoverVerdict` | GoogleCloudRecaptchaenterpriseV1AccountDefenderAssessmentAccountTakeoverVerdict | Output only. Account takeover risk assessment for this request. |
| `labels` | `array<string enum>` | Output only. Labels for this request. Values: `ACCOUNT_DEFENDER_LABEL_UNSPECIFIED`, `PROFILE_MATCH`, `SUSPICIOUS_LOGIN_ACTIVITY`, `SUSPICIOUS_ACCOUNT_CREATION`, `RELATED_ACCOUNTS_NUMBER_HIGH`. |

### `GoogleCloudRecaptchaenterpriseV1AccountDefenderAssessmentAccountRiskReason` fields

| Field | Type | Description |
|---|---|---|
| `reason` | string enum | Output only. A risk reason associated with this request. Values: `RISK_REASON_UNSPECIFIED`, `CLIENT_HISTORICAL_BOT_ACTIVITY`, `ACCOUNT_IN_LARGE_RELATED_GROUP`, `CLIENT_ACCESSED_MANY_ACCOUNTS`, `DISPOSABLE_EMAIL_DOMAIN`. |

### `GoogleCloudRecaptchaenterpriseV1AccountDefenderAssessmentAccountTakeoverVerdict` fields

| Field | Type | Description |
|---|---|---|
| `risk` | number (float) | Output only. Account takeover attempt probability. Values are from 0.0 (lowest risk) to 1.0 (highest risk). |
| `riskReasons` | `array<GoogleCloudRecaptchaenterpriseV1AccountDefenderAssessmentAccountRiskReason>` | Output only. Unordered list. Reasons why the request appears risky. Risk reasons can be returned even if the risk is low, as trustworthy requests can still have some risk signals. |
| `trustReasons` | `array<GoogleCloudRecaptchaenterpriseV1AccountDefenderAssessmentAccountTrustReason>` | Output only. Unordered list. Reasons why the request appears trustworthy. Trust reasons can be returned even if the risk is high, as risky requests can still have some trust signals. |

### `GoogleCloudRecaptchaenterpriseV1AccountDefenderAssessmentAccountTrustReason` fields

| Field | Type | Description |
|---|---|---|
| `reason` | string enum | Output only. A trust reason associated with this request. Values: `TRUST_REASON_UNSPECIFIED`, `PROFILE_MATCH`, `ACCOUNT_HISTORY_REPUTABLE`, `IDENTITY_GLOBAL_ACTIVITY_REPUTABLE`, `IDENTITY_HISTORY_REPUTABLE`. |

### `GoogleCloudRecaptchaenterpriseV1AccountVerificationInfo` fields

| Field | Type | Description |
|---|---|---|
| `endpoints` | `array<GoogleCloudRecaptchaenterpriseV1EndpointVerificationInfo>` | Optional. Endpoints that can be used for identity verification. |
| `languageCode` | string | Optional. Language code preference for the verification message, set as a IETF BCP 47 language code. |
| `latestVerificationResult` | string enum | Output only. Result of the latest account verification challenge. Values: `RESULT_UNSPECIFIED`, `SUCCESS_USER_VERIFIED`, `ERROR_USER_NOT_VERIFIED`, `ERROR_SITE_ONBOARDING_INCOMPLETE`, `ERROR_RECIPIENT_NOT_ALLOWED`, `ERROR_RECIPIENT_ABUSE_LIMIT_EXHAUSTED`, `ERROR_CRITICAL_INTERNAL`, `ERROR_CUSTOMER_QUOTA_EXHAUSTED`, `ERROR_VERIFICATION_BYPASSED`, `ERROR_VERDICT_MISMATCH`. |
| `username` | string | Username of the account that is being verified. Deprecated. Customers should now provide the `account_id` field in `event.user_info`. REST JSON path of the replacement: `event.userInfo.accountId` of the enclosing `GoogleCloudRecaptchaenterpriseV1Assessment` (`account_id` field in `event.user_info` in the description), not a field of this message. |

### `GoogleCloudRecaptchaenterpriseV1AddIpOverrideRequest` fields

| Field | Type | Description |
|---|---|---|
| `ipOverrideData` | GoogleCloudRecaptchaenterpriseV1IpOverrideData | Required. IP override added to the key. |

### `GoogleCloudRecaptchaenterpriseV1AndroidKeySettings` fields

| Field | Type | Description |
|---|---|---|
| `allowAllPackageNames` | boolean | Optional. If set to true, allowed_package_names are not enforced. |
| `allowedPackageNames` | `array<string>` | Optional. Android package names of apps allowed to use the key. Example: 'com.companyname.appname' Each key supports a maximum of 250 package names. To use a key on more apps, set `allow_all_package_names` to true. When this is set, you are responsible for validating the package name by checking the `token_properties.android_package_name` field in each assessment response against your list of allowed package names. |
| `supportNonGoogleAppStoreDistribution` | boolean | Optional. Set to true for keys that are used in an Android application that is available for download in app stores in addition to the Google Play Store. |

### `GoogleCloudRecaptchaenterpriseV1AnnotateAssessmentRequest` fields

| Field | Type | Description |
|---|---|---|
| `accountId` | string | Optional. A stable account identifier to apply to the assessment. This is an alternative to setting `account_id` in `CreateAssessment`, for example when a stable account identifier is not yet known in the initial request. |
| `annotation` | string enum | Optional. The annotation that is assigned to the Event. This field can be left empty to provide reasons that apply to an event without concluding whether the event is legitimate or fraudulent. Values: `ANNOTATION_UNSPECIFIED`, `LEGITIMATE`, `FRAUDULENT`, `PASSWORD_CORRECT` (deprecated, see Notes), `PASSWORD_INCORRECT` (deprecated, see Notes). |
| `hashedAccountId` | string (byte) | Optional. A stable hashed account identifier to apply to the assessment. This is an alternative to setting `hashed_account_id` in `CreateAssessment`, for example when a stable account identifier is not yet known in the initial request. |
| `phoneAuthenticationEvent` | GoogleCloudRecaptchaenterpriseV1PhoneAuthenticationEvent | Optional. If using an external multi-factor authentication provider, provide phone authentication details for fraud detection purposes. |
| `reasons` | `array<string enum>` | Optional. Reasons for the annotation that are assigned to the event. Values: `REASON_UNSPECIFIED`, `CHARGEBACK`, `CHARGEBACK_FRAUD`, `CHARGEBACK_DISPUTE`, `REFUND`, `REFUND_FRAUD`, `TRANSACTION_ACCEPTED`, `TRANSACTION_DECLINED`, `PAYMENT_HEURISTICS`, `INITIATED_TWO_FACTOR`, `PASSED_TWO_FACTOR`, `FAILED_TWO_FACTOR`, `CORRECT_PASSWORD`, `INCORRECT_PASSWORD`, `SOCIAL_SPAM`. |
| `transactionEvent` | GoogleCloudRecaptchaenterpriseV1TransactionEvent | Optional. If the assessment is part of a payment transaction, provide details on payment lifecycle events that occur in the transaction. |

### `GoogleCloudRecaptchaenterpriseV1AppleDeveloperId` fields

| Field | Type | Description |
|---|---|---|
| `keyId` | string | Required. The Apple developer key ID (10-character string). |
| `privateKey` | string | Required. Input only. A private key (downloaded as a text file with a .p8 file extension) generated for your Apple Developer account. Ensure that Apple DeviceCheck is enabled for the private key. |
| `teamId` | string | Required. The Apple team ID (10-character string) owning the provisioning profile used to build your application. |

### `GoogleCloudRecaptchaenterpriseV1Assessment` fields

| Field | Type | Description |
|---|---|---|
| `accountDefenderAssessment` | GoogleCloudRecaptchaenterpriseV1AccountDefenderAssessment | Output only. Assessment returned by Account defense when an account identifier is provided. |
| `accountVerification` | GoogleCloudRecaptchaenterpriseV1AccountVerificationInfo | Optional. Account verification information for identity verification. The assessment event must include a token and site key to use this feature. |
| `assessmentEnvironment` | GoogleCloudRecaptchaenterpriseV1AssessmentEnvironment | Optional. The environment creating the assessment. This describes your environment (the system invoking CreateAssessment), NOT the environment of your user. |
| `event` | GoogleCloudRecaptchaenterpriseV1Event | Optional. The event being assessed. |
| `firewallPolicyAssessment` | GoogleCloudRecaptchaenterpriseV1FirewallPolicyAssessment | Output only. Assessment returned when firewall policies belonging to the project are evaluated using the field firewall_policy_evaluation. |
| `fraudPreventionAssessment` | GoogleCloudRecaptchaenterpriseV1FraudPreventionAssessment | Output only. Assessment returned by Fraud Prevention when TransactionData is provided. |
| `fraudSignals` | GoogleCloudRecaptchaenterpriseV1FraudSignals | Output only. Fraud Signals specific to the users involved in a payment transaction. |
| `name` | string | Output only. Identifier. The resource name for the Assessment in the format `projects/{project}/assessments/{assessment}`. |
| `phoneFraudAssessment` | GoogleCloudRecaptchaenterpriseV1PhoneFraudAssessment | Output only. Assessment returned when a site key, a token, `user_info.account_id`, and a phone number in `user_info.user_ids` are provided. SMS defense must be enabled. |
| `policyEvaluation` | GoogleCloudRecaptchaenterpriseV1PolicyEvaluation | Output only. Provides information about the policy evaluation for this assessment. |
| `privatePasswordLeakVerification` | GoogleCloudRecaptchaenterpriseV1PrivatePasswordLeakVerification | Optional. The private password leak verification field contains the parameters that are used to to check for leaks privately without sharing user credentials. |
| `riskAnalysis` | GoogleCloudRecaptchaenterpriseV1RiskAnalysis | Output only. The risk analysis result for the event being assessed. |
| `tokenProperties` | GoogleCloudRecaptchaenterpriseV1TokenProperties | Output only. Properties of the provided event token. |

### `GoogleCloudRecaptchaenterpriseV1AssessmentEnvironment` fields

| Field | Type | Description |
|---|---|---|
| `client` | string | Optional. Identifies the client module initiating the CreateAssessment request. This can be the link to the client module's project. Examples include: - "github.com/GoogleCloudPlatform/recaptcha-enterprise-google-tag-manager" - "wordpress.org/plugins/recaptcha-something" |
| `version` | string | Optional. The version of the client module. For example, "1.0.0". |

### `GoogleCloudRecaptchaenterpriseV1Bot` fields

| Field | Type | Description |
|---|---|---|
| `botType` | string enum | Optional. Enumerated field representing the type of bot. Values: `BOT_TYPE_UNSPECIFIED`, `AI_AGENT`, `CONTENT_SCRAPER`, `SEARCH_INDEXER`. |
| `name` | string | Optional. Enumerated string value that indicates the identity of the bot, formatted in kebab-case. Current example values include the following: \* google-agent - AI_AGENT \* browser-base - AI_AGENT \* chat-gpt - AI_AGENT \* aws-bedrock - AI_AGENT \* cybaa-bot - AI_AGENT \* cloudflare - AI_AGENT \* payhawk - AI_AGENT \* duck-duck-go - AI_AGENT \* mediaboard - CONTENT_SCRAPER \* marker-io - AI_AGENT \* anchor-browser - AI_AGENT \* shopify - AI_AGENT \* stackscope - CONTENT_SCRAPER \* manus - AI_AGENT \* kernel-sh - AI_AGENT \* zvelo - SEARCH_INDEXER \* meta-muse - AI_AGENT \* duck-duck-bot - SEARCH_INDEXER \* my-porta - SEARCH_INDEXER \* ison-search - SEARCH_INDEXER \* rokt - SEARCH_INDEXER Ensure that your applications can handle identifier values not explicitly listed here. Deprecated values might take some time to stop showing up in responses. New values can be pushed so this list should be taken as non exhaustive. |
| `verificationInfo` | GoogleCloudRecaptchaenterpriseV1BotVerificationInfo | Optional. Verification details and confidence tier for the bot's claimed or detected identity. |

### `GoogleCloudRecaptchaenterpriseV1BotVerificationInfo` fields

| Field | Type | Description |
|---|---|---|
| `verificationLevel` | string enum | Optional. The verification level indicating reCAPTCHA's confidence in the bot's identity. Values: `VERIFICATION_LEVEL_UNSPECIFIED`, `SUSPECTED`, `UNDECLARED`, `SELF_IDENTIFIED`, `VERIFIED`. |

### `GoogleCloudRecaptchaenterpriseV1ChallengeMetrics` fields

| Field | Type | Description |
|---|---|---|
| `failedCount` | string (int64) | Count of submitted challenge solutions that were incorrect or otherwise deemed suspicious such that a subsequent challenge was triggered. |
| `nocaptchaCount` | string (int64) | Count of nocaptchas (successful verification without a challenge) issued. |
| `pageloadCount` | string (int64) | Count of reCAPTCHA checkboxes or badges rendered. This is mostly equivalent to a count of pageloads for pages that include reCAPTCHA. |
| `passedCount` | string (int64) | Count of nocaptchas (successful verification without a challenge) plus submitted challenge solutions that were correct and resulted in verification. |

### `GoogleCloudRecaptchaenterpriseV1ChallengeRule` fields

| Field | Type | Description |
|---|---|---|
| `challenge` | GoogleCloudRecaptchaenterpriseV1ChallengeRuleChallengeOutcome | Indicates that a challenge should be presented to the user. |
| `condition` | string | Optional. A CEL condition that must be met for this rule to apply. If unspecified, the rule applies unconditionally. The following fields can be referenced in the condition: \* `score` \* `user_ip_address` \* `user_asn` \* `user_agent` \* `region_code` \* `verified_bots.name` \* `verified_bots.bot_type` Examples: \* `score < 0.5` \* `user_ip_address == "123.45.67.89"` \* `user_agent.contains("Chrome")` \* `score < 0.5 && user_ip_address == "123.45.67.89"` |
| `noChallenge` | GoogleCloudRecaptchaenterpriseV1ChallengeRuleNoChallengeOutcome | Indicates that no challenge should be presented to the user. |

### `GoogleCloudRecaptchaenterpriseV1ChallengeRuleChallengeOutcome` fields

| Field | Type | Description |
|---|---|---|
| `difficulty` | string enum | Optional. The difficulty of the challenge to present to the user. If unspecified, `BALANCE` is used. Values: `CHALLENGE_SECURITY_PREFERENCE_UNSPECIFIED`, `USABILITY`, `BALANCE`, `SECURITY`. |

### `GoogleCloudRecaptchaenterpriseV1ChallengeRuleGroup` fields

| Field | Type | Description |
|---|---|---|
| `actions` | `array<string>` | Required. Action name provided at token generation. The action name is not case-sensitive and can only contain alphanumeric characters, slashes, and underscores. If "\*" is provided, the rule group applies to all actions. If multiple actions are provided, the rule group is applied to all of them. This field is required. |
| `challengeRules` | `array<GoogleCloudRecaptchaenterpriseV1ChallengeRule>` | Required. A list of rules that configure when and how reCAPTCHA presents a challenge. reCAPTCHA evaluates these rules in order and applies the first one that matches. |

### `GoogleCloudRecaptchaenterpriseV1ClientSettings` fields

| Field | Type | Description |
|---|---|---|
| `allowAllDomains` | boolean | Optional. If set to true, it means allowed_domains are not enforced. |
| `allowedDomains` | `array<string>` | Optional. Domains or subdomains of websites allowed to use the policy. All subdomains of an allowed domain are automatically allowed. A valid domain requires a host and must not include any path, port, query or fragment. Examples: 'example.com' or 'subdomain.example.com' Each policy supports a maximum of 250 domains. To use a policy on more domains, set `allow_all_domains` to true. When this is set, you are responsible for validating the hostname by checking the `token_properties.hostname` field in each assessment response against your list of allowed domains. |
| `protectedEndpointGroup` | GoogleCloudRecaptchaenterpriseV1ProtectedEndpointGroup | Optional. Configuration for all API endpoints to protect with reCAPTCHA. If this field is not set, reCAPTCHA will not automatically request tokens on any API endpoints. |

### `GoogleCloudRecaptchaenterpriseV1EndpointVerificationInfo` fields

| Field | Type | Description |
|---|---|---|
| `emailAddress` | string | Email address for which to trigger a verification request. |
| `lastVerificationTime` | string (google-datetime) | Output only. Timestamp of the last successful verification for the endpoint, if any. |
| `phoneNumber` | string | Phone number for which to trigger a verification request. Should be given in E.164 format. |
| `requestToken` | string | Output only. Token to provide to the client to trigger endpoint verification. It must be used within 15 minutes. |

### `GoogleCloudRecaptchaenterpriseV1Event` fields

| Field | Type | Description |
|---|---|---|
| `expectedAction` | string | Optional. The expected action for this type of event. This should be the same action provided at token generation time on client-side platforms already integrated with recaptcha enterprise. Required for Universal keys. |
| `express` | boolean | Optional. Flag for a reCAPTCHA express request for an assessment without a token. If enabled, `site_key` must reference an Express site key. |
| `firewallPolicyEvaluation` | boolean | Optional. Flag for enabling firewall policy config assessment. If this flag is enabled, the firewall policy is evaluated and a suggested firewall action is returned in the response. |
| `fraudPrevention` | string enum | Optional. The Fraud Prevention setting for this assessment. Values: `FRAUD_PREVENTION_UNSPECIFIED`, `ENABLED`, `DISABLED`. |
| `hashedAccountId` | string (byte) | Optional. Deprecated: use `user_info.account_id` instead. Unique stable hashed user identifier for the request. The identifier must be hashed using hmac-sha256 with stable secret. REST JSON field name of the replacement (a separate field with its own type; see its row): `userInfo` (`user_info` in the description). |
| `headers` | `array<string>` | Optional. HTTP header information about the request. |
| `ja3` | string | Optional. JA3 fingerprint for SSL clients. To learn how to compute this fingerprint, please refer to https://github.com/salesforce/ja3. |
| `ja4` | string | Optional. JA4 fingerprint for SSL clients. To learn how to compute this fingerprint, please refer to https://github.com/FoxIO-LLC/ja4. |
| `requestedUri` | string | Optional. The URI resource the user requested that triggered an assessment. |
| `siteKey` | string | Optional. The site key that was used to invoke reCAPTCHA Enterprise on your site and generate the token. |
| `token` | string | Optional. The user response token provided by the reCAPTCHA Enterprise client-side integration on your site. |
| `transactionData` | GoogleCloudRecaptchaenterpriseV1TransactionData | Optional. Data describing a payment transaction to be assessed. Sending this data enables reCAPTCHA Enterprise Fraud Prevention and the FraudPreventionAssessment component in the response. |
| `userAgent` | string | Optional. The user agent present in the request from the user's device related to this event. |
| `userInfo` | GoogleCloudRecaptchaenterpriseV1UserInfo | Optional. Information about the user that generates this event, when they can be identified. They are often identified through the use of an account for logged-in requests or login/registration requests, or by providing user identifiers for guest actions like checkout. |
| `userIpAddress` | string | Optional. The IP address in the request from the user's device related to this event. |
| `wafTokenAssessment` | boolean | Optional. Flag for running Web Application Firewall (WAF) token assessment. If enabled, the token must be specified, and have been created by a WAF-enabled key. |

### `GoogleCloudRecaptchaenterpriseV1FirewallAction` fields

| Field | Type | Description |
|---|---|---|
| `allow` | GoogleCloudRecaptchaenterpriseV1FirewallActionAllowAction | The user request did not match any policy and should be allowed access to the requested resource. |
| `block` | GoogleCloudRecaptchaenterpriseV1FirewallActionBlockAction | This action denies access to a given page. The user gets an HTTP error code. |
| `includeRecaptchaScript` | GoogleCloudRecaptchaenterpriseV1FirewallActionIncludeRecaptchaScriptAction | This action injects reCAPTCHA JavaScript code into the HTML page returned by the site backend. |
| `redirect` | GoogleCloudRecaptchaenterpriseV1FirewallActionRedirectAction | This action redirects the request to a reCAPTCHA interstitial to attach a token. |
| `setHeader` | GoogleCloudRecaptchaenterpriseV1FirewallActionSetHeaderAction | This action sets a custom header but allow the request to continue to the customer backend. |
| `substitute` | GoogleCloudRecaptchaenterpriseV1FirewallActionSubstituteAction | This action transparently serves a different page to an offending user. |

### `GoogleCloudRecaptchaenterpriseV1FirewallActionSetHeaderAction` fields

| Field | Type | Description |
|---|---|---|
| `key` | string | Optional. The header key to set in the request to the backend server. |
| `value` | string | Optional. The header value to set in the request to the backend server. |

### `GoogleCloudRecaptchaenterpriseV1FirewallActionSubstituteAction` fields

| Field | Type | Description |
|---|---|---|
| `path` | string | Optional. The address to redirect to. The target is a relative path in the current host. Example: "/blog/404.html". |

### `GoogleCloudRecaptchaenterpriseV1FirewallPolicy` fields

| Field | Type | Description |
|---|---|---|
| `actions` | `array<GoogleCloudRecaptchaenterpriseV1FirewallAction>` | Optional. The actions that the caller should take regarding user access. There should be at most one terminal action. A terminal action is any action that forces a response, such as `AllowAction`, `BlockAction` or `SubstituteAction`. Zero or more non-terminal actions such as `SetHeader` might be specified. A single policy can contain up to 16 actions. |
| `condition` | string | Optional. A CEL (Common Expression Language) conditional expression that specifies if this policy applies to an incoming user request. If this condition evaluates to true and the requested path matched the path pattern, the associated actions should be executed by the caller. The condition string is checked for CEL syntax correctness on creation. For more information, see the CEL spec (https://github.com/google/cel-spec) and its language definition (https://github.com/google/cel-spec/blob/master/doc/langdef.md). A condition has a max length of 500 characters. |
| `description` | string | Optional. A description of what this policy aims to achieve, for convenience purposes. The description can at most include 256 UTF-8 characters. |
| `name` | string | Identifier. The resource name for the FirewallPolicy in the format `projects/{project}/firewallpolicies/{firewallpolicy}`. |
| `path` | string | Optional. The path for which this policy applies, specified as a glob pattern. For more information on glob, see the manual page (https://man7.org/linux/man-pages/man7/glob.7.html). A path has a max length of 200 characters. |

### `GoogleCloudRecaptchaenterpriseV1FirewallPolicyAssessment` fields

| Field | Type | Description |
|---|---|---|
| `error` | GoogleRpcStatus | Output only. If the processing of a policy config fails, an error is populated and the firewall_policy is left empty. |
| `firewallPolicy` | GoogleCloudRecaptchaenterpriseV1FirewallPolicy | Output only. The policy that matched the request. If more than one policy may match, this is the first match. If no policy matches the incoming request, the policy field is left empty. |

### `GoogleCloudRecaptchaenterpriseV1FraudPreventionAssessment` fields

| Field | Type | Description |
|---|---|---|
| `behavioralTrustVerdict` | GoogleCloudRecaptchaenterpriseV1FraudPreventionAssessmentBehavioralTrustVerdict | Output only. Assessment of this transaction for behavioral trust. |
| `cardTestingVerdict` | GoogleCloudRecaptchaenterpriseV1FraudPreventionAssessmentCardTestingVerdict | Output only. Assessment of this transaction for risk of being part of a card testing attack. |
| `riskReasons` | `array<GoogleCloudRecaptchaenterpriseV1FraudPreventionAssessmentRiskReason>` | Output only. Reasons why the transaction is probably fraudulent and received a high transaction risk score. |
| `stolenInstrumentVerdict` | GoogleCloudRecaptchaenterpriseV1FraudPreventionAssessmentStolenInstrumentVerdict | Output only. Assessment of this transaction for risk of a stolen instrument. |
| `transactionRisk` | number (float) | Output only. Probability of this transaction being fraudulent. Summarizes the combined risk of attack vectors below. Values are from 0.0 (lowest) to 1.0 (highest). |

### `GoogleCloudRecaptchaenterpriseV1FraudPreventionAssessmentBehavioralTrustVerdict` fields

| Field | Type | Description |
|---|---|---|
| `trust` | number (float) | Output only. Probability of this transaction attempt being executed in a behaviorally trustworthy way. Values are from 0.0 (lowest) to 1.0 (highest). |

### `GoogleCloudRecaptchaenterpriseV1FraudPreventionAssessmentCardTestingVerdict` fields

| Field | Type | Description |
|---|---|---|
| `risk` | number (float) | Output only. Probability of this transaction attempt being part of a card testing attack. Values are from 0.0 (lowest) to 1.0 (highest). |

### `GoogleCloudRecaptchaenterpriseV1FraudPreventionAssessmentRiskReason` fields

| Field | Type | Description |
|---|---|---|
| `reason` | string enum | Output only. Risk reasons applicable to the Fraud Prevention assessment. Values: `REASON_UNSPECIFIED`, `HIGH_TRANSACTION_VELOCITY`, `EXCESSIVE_ENUMERATION_PATTERN`, `SHORT_IDENTITY_HISTORY`, `GEOLOCATION_DISCREPANCY`, `ASSOCIATED_WITH_FRAUD_CLUSTER`. |

### `GoogleCloudRecaptchaenterpriseV1FraudPreventionAssessmentStolenInstrumentVerdict` fields

| Field | Type | Description |
|---|---|---|
| `risk` | number (float) | Output only. Probability of this transaction being executed with a stolen instrument. Values are from 0.0 (lowest) to 1.0 (highest). |

### `GoogleCloudRecaptchaenterpriseV1FraudSignals` fields

| Field | Type | Description |
|---|---|---|
| `cardSignals` | GoogleCloudRecaptchaenterpriseV1FraudSignalsCardSignals | Output only. Signals describing the payment card or cards used in this transaction. |
| `userSignals` | GoogleCloudRecaptchaenterpriseV1FraudSignalsUserSignals | Output only. Signals describing the end user in this transaction. |

### `GoogleCloudRecaptchaenterpriseV1FraudSignalsCardSignals` fields

| Field | Type | Description |
|---|---|---|
| `cardLabels` | `array<string enum>` | Output only. The labels for the payment card in this transaction. Values: `CARD_LABEL_UNSPECIFIED`, `PREPAID`, `VIRTUAL`, `UNEXPECTED_LOCATION`. |

### `GoogleCloudRecaptchaenterpriseV1FraudSignalsUserSignals` fields

| Field | Type | Description |
|---|---|---|
| `activeDaysLowerBound` | integer (int32) | Output only. This user (based on email, phone, and other identifiers) has been seen on the internet for at least this number of days. |
| `syntheticRisk` | number (float) | Output only. Likelihood (from 0.0 to 1.0) this user includes synthetic components in their identity, such as a randomly generated email address, temporary phone number, or fake shipping address. |

### `GoogleCloudRecaptchaenterpriseV1IOSKeySettings` fields

| Field | Type | Description |
|---|---|---|
| `allowAllBundleIds` | boolean | Optional. If set to true, allowed_bundle_ids are not enforced. |
| `allowedBundleIds` | `array<string>` | Optional. iOS bundle IDs of apps allowed to use the key. Example: 'com.companyname.productname.appname' Each key supports a maximum of 250 bundle IDs. To use a key on more apps, set `allow_all_bundle_ids` to true. When this is set, you are responsible for validating the bundle id by checking the `token_properties.ios_bundle_id` field in each assessment response against your list of allowed bundle IDs. |
| `appleDeveloperId` | GoogleCloudRecaptchaenterpriseV1AppleDeveloperId | Optional. Apple Developer account details for the app that is protected by the reCAPTCHA Key. reCAPTCHA leverages platform-specific checks like Apple App Attest and Apple DeviceCheck to protect your app from abuse. Providing these fields allows reCAPTCHA to get a better assessment of the integrity of your app. |

### `GoogleCloudRecaptchaenterpriseV1IpOverrideData` fields

| Field | Type | Description |
|---|---|---|
| `ip` | string | Required. The IP address to override (can be IPv4, IPv6 or CIDR). The IP override must be a valid IPv4 or IPv6 address, or a CIDR range. The IP override must be a public IP address. Example of IPv4: 168.192.5.6 Example of IPv6: 2001:0000:130F:0000:0000:09C0:876A:130B Example of IPv4 with CIDR: 168.192.5.0/24 Example of IPv6 with CIDR: 2001:0DB8:1234::/48 |
| `overrideType` | string enum | Required. Describes the type of IP override. Values: `OVERRIDE_TYPE_UNSPECIFIED`, `ALLOW`. |

### `GoogleCloudRecaptchaenterpriseV1Key` fields

| Field | Type | Description |
|---|---|---|
| `androidSettings` | GoogleCloudRecaptchaenterpriseV1AndroidKeySettings | Settings for keys that can be used by Android apps. |
| `createTime` | string (google-datetime) | Output only. The timestamp corresponding to the creation of this key. |
| `displayName` | string | Required. Human-readable display name of this key. Modifiable by user. |
| `expressSettings` | GoogleCloudRecaptchaenterpriseV1ExpressKeySettings | Settings for keys that can be used by reCAPTCHA Express. |
| `iosSettings` | GoogleCloudRecaptchaenterpriseV1IOSKeySettings | Settings for keys that can be used by iOS apps. |
| `labels` | `map<string, string>` | Optional. See Creating and managing labels (https://cloud.google.com/recaptcha/docs/labels). |
| `name` | string | Identifier. The resource name for the Key in the format `projects/{project}/keys/{key}`. |
| `testingOptions` | GoogleCloudRecaptchaenterpriseV1TestingOptions | Optional. Options for user acceptance testing. |
| `universalSettings` | GoogleCloudRecaptchaenterpriseV1UniversalKeySettings | Settings for keys that are configured through their Policy. |
| `wafSettings` | GoogleCloudRecaptchaenterpriseV1WafSettings | Optional. Settings for Web Application Firewall (WAF). |
| `webSettings` | GoogleCloudRecaptchaenterpriseV1WebKeySettings | Settings for keys that can be used by websites. |

### `GoogleCloudRecaptchaenterpriseV1ListFirewallPoliciesResponse` fields

| Field | Type | Description |
|---|---|---|
| `firewallPolicies` | `array<GoogleCloudRecaptchaenterpriseV1FirewallPolicy>` | Policy details. |
| `nextPageToken` | string | Token to retrieve the next page of results. It is set to empty if no policies remain in results. |

### `GoogleCloudRecaptchaenterpriseV1ListIpOverridesResponse` fields

| Field | Type | Description |
|---|---|---|
| `ipOverrides` | `array<GoogleCloudRecaptchaenterpriseV1IpOverrideData>` | IP Overrides details. |
| `nextPageToken` | string | Token to retrieve the next page of results. If this field is empty, no keys remain in the results. |

### `GoogleCloudRecaptchaenterpriseV1ListKeysResponse` fields

| Field | Type | Description |
|---|---|---|
| `keys` | `array<GoogleCloudRecaptchaenterpriseV1Key>` | Key details. |
| `nextPageToken` | string | Token to retrieve the next page of results. It is set to empty if no keys remain in results. |

### `GoogleCloudRecaptchaenterpriseV1ListRelatedAccountGroupMembershipsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `relatedAccountGroupMemberships` | `array<GoogleCloudRecaptchaenterpriseV1RelatedAccountGroupMembership>` | The memberships listed by the query. |

### `GoogleCloudRecaptchaenterpriseV1ListRelatedAccountGroupsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `relatedAccountGroups` | `array<GoogleCloudRecaptchaenterpriseV1RelatedAccountGroup>` | The groups of related accounts listed by the query. |

### `GoogleCloudRecaptchaenterpriseV1Metrics` fields

| Field | Type | Description |
|---|---|---|
| `challengeMetrics` | `array<GoogleCloudRecaptchaenterpriseV1ChallengeMetrics>` | Metrics are continuous and in order by dates, and in the granularity of day. Only challenge-based keys (CHECKBOX, INVISIBLE) have challenge-based data. |
| `name` | string | Output only. Identifier. The name of the metrics, in the format `projects/{project}/keys/{key}/metrics`. |
| `scoreMetrics` | `array<GoogleCloudRecaptchaenterpriseV1ScoreMetrics>` | Metrics are continuous and in order by dates, and in the granularity of day. All Key types should have score-based data. |
| `startTime` | string (google-datetime) | Inclusive start time aligned to a day in the America/Los_Angeles (Pacific) timezone. |

### `GoogleCloudRecaptchaenterpriseV1MigrateKeyRequest` fields

| Field | Type | Description |
|---|---|---|
| `skipBillingCheck` | boolean | Optional. If true, skips the billing check. A reCAPTCHA Enterprise key or migrated key behaves differently than a reCAPTCHA (non-Enterprise version) key when you reach a quota limit (see https://docs.cloud.google.com/recaptcha/quotas#quota_limit). To avoid any disruption of your usage, we check that a billing account is present. If your usage of reCAPTCHA is under the free quota, you can safely skip the billing check and proceed with the migration. See https://cloud.google.com/recaptcha/docs/billing-information. |

### `GoogleCloudRecaptchaenterpriseV1PhoneAuthenticationEvent` fields

| Field | Type | Description |
|---|---|---|
| `eventTime` | string (google-datetime) | Optional. The time at which the multi-factor authentication event (challenge or verification) occurred. |
| `phoneNumber` | string | Required. Phone number in E.164 format for which a multi-factor authentication challenge was initiated, succeeded, or failed. |

### `GoogleCloudRecaptchaenterpriseV1PhoneFraudAssessment` fields

| Field | Type | Description |
|---|---|---|
| `smsTollFraudVerdict` | GoogleCloudRecaptchaenterpriseV1SmsTollFraudVerdict | Output only. Assessment of this phone event for risk of SMS toll fraud. |

### `GoogleCloudRecaptchaenterpriseV1Policy` fields

| Field | Type | Description |
|---|---|---|
| `challengeRuleGroups` | `array<GoogleCloudRecaptchaenterpriseV1ChallengeRuleGroup>` | Optional. Rules to configure the behavior of reCAPTCHA for showing a challenge. Rule groups are evaluated in order. Evaluation stops when the first matching rule group is found. |
| `clientSettings` | GoogleCloudRecaptchaenterpriseV1ClientSettings | Required. Configuration for clients protected by this policy. |
| `name` | string | Identifier. Resource name for this policy. Format: "projects/{project}/keys/{key}/policy" for a policy under a key. |

### `GoogleCloudRecaptchaenterpriseV1PolicyEvaluation` fields

| Field | Type | Description |
|---|---|---|
| `challengeRuleEvaluation` | GoogleCloudRecaptchaenterpriseV1ChallengeRuleEvaluation | Output only. Populated if one or more Challenge rules were matched. Its presence in the assessment indicates that at least one challenge rule was matched and determined whether a challenge was presented to the user. |

### `GoogleCloudRecaptchaenterpriseV1PrivatePasswordLeakVerification` fields

| Field | Type | Description |
|---|---|---|
| `encryptedLeakMatchPrefixes` | `array<string (byte)>` | Output only. List of prefixes of the encrypted potential password leaks that matched the given parameters. They must be compared with the client-side decryption prefix of `reencrypted_user_credentials_hash` |
| `encryptedUserCredentialsHash` | string (byte) | Optional. Encrypted Scrypt hash of the canonicalized username+password. It is re-encrypted by the server and returned through `reencrypted_user_credentials_hash`. |
| `lookupHashPrefix` | string (byte) | Required. Exactly 26-bit prefix of the SHA-256 hash of the canonicalized username. It is used to look up password leaks associated with that hash prefix. |
| `reencryptedUserCredentialsHash` | string (byte) | Output only. Corresponds to the re-encryption of the `encrypted_user_credentials_hash` field. It is used to match potential password leaks within `encrypted_leak_match_prefixes`. |

### `GoogleCloudRecaptchaenterpriseV1ProtectedEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `action` | string | Required. Action name to be used for token generation for this endpoint. The action name can only contain alphanumeric characters, slashes, and underscores. |
| `path` | string | Required. The URI path of the API endpoint to protect. The path is case-sensitive and must meet the following criteria: \* Be unique, start with `/`, and contain 1 to 200 characters without consecutive slashes (`//`). \* Include at least one non-wildcard segment. For example, cannot be `/`, `/*`, `/**`, or `/*/`. \* Wildcards must occupy complete segments: `*` matches a single segment. For example, `/api/*/login` or `/api/*` are valid; `/api/login*` is invalid, and `**` matches multiple segments as the final segment only. For example, `/api/**` is valid; `/api/**/login` is invalid. Matching is evaluated against the URL path only. Domain, scheme, and query parameters are ignored. Examples: \* `/login` matches `/login`, `https://example.com/login`, and `/login?query=1`, but not `/login/step1`. \* `/products/*` matches `/products/123`, but not `/products/123/456`. \* `/content/**` matches `/content/articles/2024/01/01`. |

### `GoogleCloudRecaptchaenterpriseV1ProtectedEndpointGroup` fields

| Field | Type | Description |
|---|---|---|
| `protectedEndpoints` | `array<GoogleCloudRecaptchaenterpriseV1ProtectedEndpoint>` | Optional. List of API endpoints to automatically protect with reCAPTCHA. If any of these endpoints is invoked from a page where a key bound to this policy is installed, a reCAPTCHA token is automatically generated and attached to the request. If multiple protected endpoints match a given API endpoint, the first one in the list is used. |

### `GoogleCloudRecaptchaenterpriseV1RelatedAccountGroup` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. Identifier. The resource name for the related account group in the format `projects/{project}/relatedaccountgroups/{related_account_group}`. |

### `GoogleCloudRecaptchaenterpriseV1RelatedAccountGroupMembership` fields

| Field | Type | Description |
|---|---|---|
| `accountId` | string | The unique stable account identifier of the member. The identifier corresponds to an `account_id` provided in a previous `CreateAssessment` or `AnnotateAssessment` call. |
| `hashedAccountId` | string (byte) | Deprecated: use `account_id` instead. The unique stable hashed account identifier of the member. The identifier corresponds to a `hashed_account_id` provided in a previous `CreateAssessment` or `AnnotateAssessment` call. REST JSON field name of the replacement (a separate field with its own type; see its row): `accountId` (`account_id` in the description). |
| `name` | string | Required. Identifier. The resource name for this membership in the format `projects/{project}/relatedaccountgroups/{relatedaccountgroup}/memberships/{membership}`. |

### `GoogleCloudRecaptchaenterpriseV1RemoveIpOverrideRequest` fields

| Field | Type | Description |
|---|---|---|
| `ipOverrideData` | GoogleCloudRecaptchaenterpriseV1IpOverrideData | Required. IP override to be removed from the key. |

### `GoogleCloudRecaptchaenterpriseV1ReorderFirewallPoliciesRequest` fields

| Field | Type | Description |
|---|---|---|
| `names` | `array<string>` | Required. A list containing all policy names, in the new order. Each name is in the format `projects/{project}/firewallpolicies/{firewallpolicy}`. |

### `GoogleCloudRecaptchaenterpriseV1RetrieveLegacySecretKeyResponse` fields

| Field | Type | Description |
|---|---|---|
| `legacySecretKey` | string | The secret key (also known as shared secret) authorizes communication between your application backend and the reCAPTCHA Enterprise server to create an assessment. The secret key needs to be kept safe for security purposes. |

### `GoogleCloudRecaptchaenterpriseV1RiskAnalysis` fields

| Field | Type | Description |
|---|---|---|
| `challenge` | string enum | Output only. Challenge information for Universal, `POLICY_BASED_CHALLENGE` and `INVISIBLE` keys. Values: `CHALLENGE_UNSPECIFIED`, `NOCAPTCHA`, `PASSED`, `FAILED`. |
| `detectedBots` | `array<GoogleCloudRecaptchaenterpriseV1Bot>` | Output only. Bots detected in the event, ordered from highest to lowest trust and confidence in the bot's identity (`VERIFIED`, `SELF_IDENTIFIED`, `UNDECLARED`, `SUSPECTED`). Empty when no bots are detected, and typically contains at most one entry unless multiple bot signatures match the event. |
| `extendedVerdictReasons` | `array<string>` | Output only. Additional reasons contributing to the risk analysis verdict. These reasons are available to Enterprise tier projects only. Contact sales for more information. The set of reasons is subject to change. |
| `lastChallengeType` | string enum | Output only. Type of the last challenge presented to the user for Universal, `POLICY_BASED_CHALLENGE` and `INVISIBLE` keys. The field is only set when a challenge was presented to the user. Values: `CHALLENGE_TYPE_UNSPECIFIED`, `CHALLENGE_TYPE_VISUAL`, `CHALLENGE_TYPE_AUDIO`, `CHALLENGE_TYPE_QR_CODE`. |
| `reasons` | `array<string enum>` | Output only. Reasons contributing to the risk analysis verdict. Values: `CLASSIFICATION_REASON_UNSPECIFIED`, `AUTOMATION`, `UNEXPECTED_ENVIRONMENT`, `TOO_MUCH_TRAFFIC`, `UNEXPECTED_USAGE_PATTERNS`, `LOW_CONFIDENCE_SCORE`, `SUSPECTED_CARDING` (deprecated, see Notes), `SUSPECTED_CHARGEBACK` (deprecated, see Notes). |
| `score` | number (float) | Output only. Legitimate event score from 0.0 to 1.0. (1.0 means very likely legitimate traffic while 0.0 means very likely non-legitimate traffic). |
| `verifiedBots` | `array<GoogleCloudRecaptchaenterpriseV1Bot>` | Output only. Bots with identities that have been verified by reCAPTCHA and detected in the event. |

### `GoogleCloudRecaptchaenterpriseV1ScoreDistribution` fields

| Field | Type | Description |
|---|---|---|
| `scoreBuckets` | `map<string, string (int64)>` | Map key is score value multiplied by 100. The scores are discrete values between \[0, 1\]. The maximum number of buckets is on order of a few dozen, but typically much lower (ie. 10). |

### `GoogleCloudRecaptchaenterpriseV1ScoreMetrics` fields

| Field | Type | Description |
|---|---|---|
| `actionMetrics` | `map<string, GoogleCloudRecaptchaenterpriseV1ScoreDistribution>` | Action-based metrics. The map key is the action name which specified by the site owners at time of the "execute" client-side call. |
| `overallMetrics` | GoogleCloudRecaptchaenterpriseV1ScoreDistribution | Aggregated score metrics for all traffic. |

### `GoogleCloudRecaptchaenterpriseV1SearchRelatedAccountGroupMembershipsRequest` fields

| Field | Type | Description |
|---|---|---|
| `accountId` | string | Optional. The unique stable account identifier used to search connections. The identifier should correspond to an `account_id` provided in a previous `CreateAssessment` or `AnnotateAssessment` call. Either hashed_account_id or account_id must be set, but not both. |
| `hashedAccountId` | string (byte) | Optional. Deprecated: use `account_id` instead. The unique stable hashed account identifier used to search connections. The identifier should correspond to a `hashed_account_id` provided in a previous `CreateAssessment` or `AnnotateAssessment` call. Either hashed_account_id or account_id must be set, but not both. REST JSON field name of the replacement (a separate field with its own type; see its row): `accountId` (`account_id` in the description). |
| `pageSize` | integer (int32) | Optional. The maximum number of groups to return. The service might return fewer than this value. If unspecified, at most 50 groups are returned. The maximum value is 1000; values above 1000 are coerced to 1000. |
| `pageToken` | string | Optional. A page token, received from a previous `SearchRelatedAccountGroupMemberships` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `SearchRelatedAccountGroupMemberships` must match the call that provided the page token. |

### `GoogleCloudRecaptchaenterpriseV1SearchRelatedAccountGroupMembershipsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name). |
| `relatedAccountGroupMemberships` | `array<GoogleCloudRecaptchaenterpriseV1RelatedAccountGroupMembership>` | The queried memberships. |

### `GoogleCloudRecaptchaenterpriseV1SmsTollFraudVerdict` fields

| Field | Type | Description |
|---|---|---|
| `reasons` | `array<string enum>` | Output only. Reasons contributing to the SMS toll fraud verdict. Values: `SMS_TOLL_FRAUD_REASON_UNSPECIFIED`, `INVALID_PHONE_NUMBER`. |
| `risk` | number (float) | Output only. Probability of an SMS event being fraudulent. Values are from 0.0 (lowest) to 1.0 (highest). |

### `GoogleCloudRecaptchaenterpriseV1TestingOptions` fields

| Field | Type | Description |
|---|---|---|
| `testingChallenge` | string enum | Optional. For challenge-based keys only (`CHECKBOX`, `INVISIBLE`), all challenge requests for this site do not show a challenge if `NOCAPTCHA`, or show an unsolvable challenge if `UNSOLVABLE_CHALLENGE`. Values: `TESTING_CHALLENGE_UNSPECIFIED`, `NOCAPTCHA`, `UNSOLVABLE_CHALLENGE`. |
| `testingScore` | number (float) | Optional. All assessments for this Key return this score. Must be between 0 (likely not legitimate) and 1 (likely legitimate) inclusive. |

### `GoogleCloudRecaptchaenterpriseV1TokenProperties` fields

| Field | Type | Description |
|---|---|---|
| `action` | string | Output only. Action name provided at token generation. |
| `androidPackageName` | string | Output only. The name of the Android package with which the token was generated (Android keys only). |
| `clientProperties` | GoogleCloudRecaptchaenterpriseV1TokenPropertiesClientProperties | Output only. Information collected by the reCAPTCHA Enterprise client-side integration when the token is generated. |
| `clientSignalsFailed` | boolean | Output only. Indicates a failure collecting reCAPTCHA signals at token generation. This might be a transient condition, or persistent for a user's environment. |
| `createTime` | string (google-datetime) | Output only. The timestamp corresponding to the generation of the token. |
| `hostname` | string | Output only. The hostname of the page on which the token was generated (Web keys only). |
| `invalidReason` | string enum | Output only. Reason associated with the response when valid = false. Values: `INVALID_REASON_UNSPECIFIED`, `UNKNOWN_INVALID_REASON`, `MALFORMED`, `EXPIRED`, `DUPE`, `MISSING`, `BROWSER_ERROR`, `UNEXPECTED_ACTION`, `KEY_MISMATCH`, `DOMAIN_MISMATCH`. |
| `iosBundleId` | string | Output only. The ID of the iOS bundle with which the token was generated (iOS keys only). |
| `valid` | boolean | Output only. Indicates whether the provided user response token is valid. If `false`, the token is invalid, either because the user failed the challenge or for a reason provided in the `invalid_reason` field. |

### `GoogleCloudRecaptchaenterpriseV1TokenPropertiesClientProperties` fields

| Field | Type | Description |
|---|---|---|
| `userAgent` | string | Output only. The `User-Agent` header string observed by reCAPTCHA during token generation. This string is truncated to a maximum length of 1000 characters. |
| `userIpAddress` | string | Output only. The user's IP address at token generation. This can be either an IPv4 address (e.g., `192.0.2.1`) or an IPv6 address in canonical format per RFC 5952 section 4 (e.g., `2001:db8::1`). IPv4-mapped IPv6 addresses are canonicalized to standard IPv4. |

### `GoogleCloudRecaptchaenterpriseV1TransactionData` fields

| Field | Type | Description |
|---|---|---|
| `billingAddress` | GoogleCloudRecaptchaenterpriseV1TransactionDataAddress | Optional. Address associated with the payment method when applicable. |
| `cardBin` | string | Optional. The Bank Identification Number - generally the first 6 or 8 digits of the card. |
| `cardLastFour` | string | Optional. The last four digits of the card. |
| `currencyCode` | string | Optional. The currency code in ISO-4217 format. |
| `gatewayInfo` | GoogleCloudRecaptchaenterpriseV1TransactionDataGatewayInfo | Optional. Information about the payment gateway's response to the transaction. |
| `items` | `array<GoogleCloudRecaptchaenterpriseV1TransactionDataItem>` | Optional. Items purchased in this transaction. |
| `merchants` | `array<GoogleCloudRecaptchaenterpriseV1TransactionDataUser>` | Optional. Information about the user or users fulfilling the transaction. |
| `paymentMethod` | string | Optional. The payment method for the transaction. The allowed values are: \* credit-card \* debit-card \* gift-card \* processor-{name} (If a third-party is used, for example, processor-paypal) \* custom-{name} (If an alternative method is used, for example, custom-crypto) |
| `shippingAddress` | GoogleCloudRecaptchaenterpriseV1TransactionDataAddress | Optional. Destination address if this transaction involves shipping a physical item. |
| `shippingValue` | number (double) | Optional. The value of shipping in the specified currency. 0 for free or no shipping. |
| `transactionId` | string | Unique identifier for the transaction. This custom identifier can be used to reference this transaction in the future, for example, labeling a refund or chargeback event. Two attempts at the same transaction should use the same transaction id. |
| `user` | GoogleCloudRecaptchaenterpriseV1TransactionDataUser | Optional. Information about the user paying/initiating the transaction. |
| `value` | number (double) | Optional. The decimal value of the transaction in the specified currency. |

### `GoogleCloudRecaptchaenterpriseV1TransactionDataAddress` fields

| Field | Type | Description |
|---|---|---|
| `address` | `array<string>` | Optional. The first lines of the address. The first line generally contains the street name and number, and further lines may include information such as an apartment number. |
| `administrativeArea` | string | Optional. The state, province, or otherwise administrative area of the address. |
| `locality` | string | Optional. The town/city of the address. |
| `postalCode` | string | Optional. The postal or ZIP code of the address. |
| `recipient` | string | Optional. The recipient name, potentially including information such as "care of". |
| `regionCode` | string | Optional. The CLDR country/region of the address. |

### `GoogleCloudRecaptchaenterpriseV1TransactionDataGatewayInfo` fields

| Field | Type | Description |
|---|---|---|
| `avsResponseCode` | string | Optional. AVS response code from the gateway (available only when reCAPTCHA Enterprise is called after authorization). |
| `cvvResponseCode` | string | Optional. CVV response code from the gateway (available only when reCAPTCHA Enterprise is called after authorization). |
| `gatewayResponseCode` | string | Optional. Gateway response code describing the state of the transaction. |
| `name` | string | Optional. Name of the gateway service (for example, stripe, square, paypal). |

### `GoogleCloudRecaptchaenterpriseV1TransactionDataItem` fields

| Field | Type | Description |
|---|---|---|
| `merchantAccountId` | string | Optional. When a merchant is specified, its corresponding account_id. Necessary to populate marketplace-style transactions. |
| `name` | string | Optional. The full name of the item. |
| `quantity` | string (int64) | Optional. The quantity of this item that is being purchased. |
| `value` | number (double) | Optional. The value per item that the user is paying, in the transaction currency, after discounts. |

### `GoogleCloudRecaptchaenterpriseV1TransactionDataUser` fields

| Field | Type | Description |
|---|---|---|
| `accountId` | string | Optional. Unique account identifier for this user. If using Account defense, this should match the `user_info.account_id` field. Otherwise, a unique and persistent identifier for this account. |
| `creationMs` | string (int64) | Optional. The epoch milliseconds of the user's account creation. |
| `email` | string | Optional. The email address of the user. |
| `emailVerified` | boolean | Optional. Whether the email has been verified to be accessible by the user (OTP or similar). |
| `phoneNumber` | string | Optional. The phone number of the user, with country code. |
| `phoneVerified` | boolean | Optional. Whether the phone number has been verified to be accessible by the user (OTP or similar). |

### `GoogleCloudRecaptchaenterpriseV1TransactionEvent` fields

| Field | Type | Description |
|---|---|---|
| `eventTime` | string (google-datetime) | Optional. Timestamp when this transaction event occurred; otherwise assumed to be the time of the API call. |
| `eventType` | string enum | Optional. The type of this transaction event. Values: `TRANSACTION_EVENT_TYPE_UNSPECIFIED`, `MERCHANT_APPROVE`, `MERCHANT_DENY`, `MANUAL_REVIEW`, `AUTHORIZATION`, `AUTHORIZATION_DECLINE`, `PAYMENT_CAPTURE`, `PAYMENT_CAPTURE_DECLINE`, `CANCEL`, `CHARGEBACK_INQUIRY`, `CHARGEBACK_ALERT`, `FRAUD_NOTIFICATION`, `CHARGEBACK`, `CHARGEBACK_REPRESENTMENT`, `CHARGEBACK_REVERSE`, `REFUND_REQUEST`, `REFUND_DECLINE`, `REFUND`, `REFUND_REVERSE`. |
| `reason` | string | Optional. The reason or standardized code that corresponds with this transaction event, if one exists. For example, a CHARGEBACK event with code 6005. |
| `value` | number (double) | Optional. The value that corresponds with this transaction event, if one exists. For example, a refund event where $5.00 was refunded. Currency is obtained from the original transaction data. |

### `GoogleCloudRecaptchaenterpriseV1UserId` fields

| Field | Type | Description |
|---|---|---|
| `email` | string | Optional. An email address. |
| `phoneNumber` | string | Optional. A phone number. Should use the E.164 format. |
| `username` | string | Optional. A unique username, if different from all the other identifiers and `account_id` that are provided. Can be a unique login handle or display name for a user. |

### `GoogleCloudRecaptchaenterpriseV1UserInfo` fields

| Field | Type | Description |
|---|---|---|
| `accountId` | string | Optional. For logged-in requests or login/registration requests, the unique account identifier associated with this user. You can use the username if it is stable (meaning it is the same for every request associated with the same user), or any stable user ID of your choice. Leave blank for non logged-in actions or guest checkout. |
| `createAccountTime` | string (google-datetime) | Optional. Creation time for this account associated with this user. Leave blank for non logged-in actions, guest checkout, or when there is no account associated with the current user. |
| `userIds` | `array<GoogleCloudRecaptchaenterpriseV1UserId>` | Optional. Identifiers associated with this user or request. |

### `GoogleCloudRecaptchaenterpriseV1WafSettings` fields

| Field | Type | Description |
|---|---|---|
| `wafFeature` | string enum | Required. The Web Application Firewall (WAF) feature for which this key is enabled. Values: `WAF_FEATURE_UNSPECIFIED`, `CHALLENGE_PAGE`, `SESSION_TOKEN`, `ACTION_TOKEN`, `EXPRESS` (deprecated; use `express_settings`, see Notes). |
| `wafService` | string enum | Required. The Web Application Firewall (WAF) service that uses this key. Values: `WAF_SERVICE_UNSPECIFIED`, `CA`, `FASTLY`, `CLOUDFLARE`, `AKAMAI`. |

### `GoogleCloudRecaptchaenterpriseV1WebKeySettings` fields

| Field | Type | Description |
|---|---|---|
| `allowAllDomains` | boolean | Optional. If set to true, it means allowed_domains are not enforced. |
| `allowAmpTraffic` | boolean | Optional. If set to true, the key can be used on AMP (Accelerated Mobile Pages) websites. This is supported only for the SCORE integration type. |
| `allowedDomains` | `array<string>` | Optional. Domains or subdomains of websites allowed to use the key. All subdomains of an allowed domain are automatically allowed. A valid domain requires a host and must not include any path, port, query or fragment. Examples: 'example.com' or 'subdomain.example.com' Each key supports a maximum of 250 domains. To use a key on more domains, set `allow_all_domains` to true. When this is set, you are responsible for validating the hostname by checking the `token_properties.hostname` field in each assessment response against your list of allowed domains. |
| `challengeSecurityPreference` | string enum | Optional. Settings for the frequency and difficulty at which this key triggers captcha challenges. This should only be specified for `IntegrationType` CHECKBOX (defaults to BALANCE), INVISIBLE (defaults to USABILITY), or POLICY_BASED_CHALLENGE (defaults to USABILITY). Values: `CHALLENGE_SECURITY_PREFERENCE_UNSPECIFIED`, `USABILITY`, `BALANCE`, `SECURITY`. |
| `challengeSettings` | GoogleCloudRecaptchaenterpriseV1WebKeySettingsChallengeSettings | Optional. Challenge settings. |
| `integrationType` | string enum | Required. Describes how this key is integrated with the website. Values: `INTEGRATION_TYPE_UNSPECIFIED`, `SCORE`, `CHECKBOX`, `INVISIBLE`, `POLICY_BASED_CHALLENGE`. |

### `GoogleCloudRecaptchaenterpriseV1WebKeySettingsActionSettings` fields

| Field | Type | Description |
|---|---|---|
| `scoreThreshold` | number (float) | Required. A challenge is triggered if the end-user score is below that threshold. Value must be between 0 and 1 (inclusive). |

### `GoogleCloudRecaptchaenterpriseV1WebKeySettingsChallengeSettings` fields

| Field | Type | Description |
|---|---|---|
| `actionSettings` | `map<string, GoogleCloudRecaptchaenterpriseV1WebKeySettingsActionSettings>` | Optional. The action to score threshold map. The action name should be the same as the action name passed in the `data-action` attribute (see https://cloud.google.com/recaptcha/docs/actions-website). Action names are case-insensitive. There is a maximum of 100 action settings. An action name has a maximum length of 100. |
| `defaultSettings` | GoogleCloudRecaptchaenterpriseV1WebKeySettingsActionSettings | Required. Defines when a challenge is triggered (unless the default threshold is overridden for the given action, see `action_settings`). |

### `GoogleRpcStatus` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

## Notes

- Generated from the Discovery document(s) v1 of `recaptchaenterprise` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/recaptchaenterprise.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261202) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/recaptchaenterprise.v1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` rows of `GoogleCloudRecaptchaenterpriseV1ListRelatedAccountGroupMembershipsResponse` and `GoogleCloudRecaptchaenterpriseV1ListRelatedAccountGroupsResponse` end with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery descriptions do not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Added to the Discovery description: the `nextPageToken` row of `GoogleCloudRecaptchaenterpriseV1SearchRelatedAccountGroupMembershipsResponse` ends with "In REST, pass the value as the `pageToken` field of the request body of the next request to the same method (`page_token` is the proto field name)."; the Discovery description does not say this. It restates the `pageToken` field that the request body type of the method returning this type defines in the same Discovery document.
- Added to the Discovery description: the `GoogleCloudRecaptchaenterpriseV1Event.hashedAccountId`, `GoogleCloudRecaptchaenterpriseV1RelatedAccountGroupMembership.hashedAccountId` and `GoogleCloudRecaptchaenterpriseV1SearchRelatedAccountGroupMembershipsRequest.hashedAccountId` rows end with a sentence that starts "REST JSON field name of the replacement" and names the REST JSON (camelCase) field of the replacement that the Discovery description names with its proto (snake_case) name; the Discovery description does not have this sentence.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `GoogleCloudRecaptchaenterpriseV1AccountVerificationInfo.username` (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Customers should now provide the `account_id` field in `event.user_info`." REST JSON path of the replacement: `event.userInfo.accountId` of the enclosing `GoogleCloudRecaptchaenterpriseV1Assessment` (`account_id` field in `event.user_info` in the description), not a field of this message.
- Deprecated: `GoogleCloudRecaptchaenterpriseV1Event.hashedAccountId` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: use `user_info.account_id` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `userInfo` (`user_info` in the description).
- Deprecated: `GoogleCloudRecaptchaenterpriseV1RelatedAccountGroupMembership.hashedAccountId` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: use `account_id` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `accountId` (`account_id` in the description).
- Deprecated: `GoogleCloudRecaptchaenterpriseV1SearchRelatedAccountGroupMembershipsRequest.hashedAccountId` (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: use `account_id` instead." REST JSON field name of the replacement (a separate field with its own type; see its row): `accountId` (`account_id` in the description).
- Source: https://recaptchaenterprise.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
