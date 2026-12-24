---
source:
  - https://cloudbilling.googleapis.com/$discovery/rest?version=v1
  - https://cloudbilling.googleapis.com/$discovery/rest?version=v1beta
---

# Cloud Billing API message schemas (cloudbilling)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/cloudbilling/`.

### `AggregationInfo`

- Represents the aggregation level and interval for pricing of a single SKU.
- Version: v1

### `AuditConfig`

- Specifies the audit configuration for a service. The configuration determines which permission types are logged, and what identities, if any, are exempted from logging. An AuditConfig must have one or more AuditLogConfigs. If there are AuditConfigs for both `allServices` and a specific service, the union of the two AuditConfigs is used for that service: the log_types specified in each AuditConfig are enabled, and the exempted_members in each AuditLogConfig are exempted. The `Policy` example of this description is shown below with the REST JSON field names. For sampleservice, this policy enables DATA_READ, DATA_WRITE and ADMIN_READ logging. It also exempts `jose@example.com` from DATA_READ logging, and `aliya@example.com` from DATA_WRITE logging.
- Version: v1

Adapted (not in the official docs): the `Policy` example of the Discovery `AuditConfig` description, with the proto field names `audit_configs`, `audit_log_configs`, `log_type` and `exempted_members` written as the REST JSON names `auditConfigs`, `auditLogConfigs`, `logType` and `exemptedMembers` (see Notes).

```json
{
  "auditConfigs": [
    {
      "service": "allServices",
      "auditLogConfigs": [
        {
          "logType": "DATA_READ",
          "exemptedMembers": [
            "user:jose@example.com"
          ]
        },
        {
          "logType": "DATA_WRITE"
        },
        {
          "logType": "ADMIN_READ"
        }
      ]
    },
    {
      "service": "sampleservice.googleapis.com",
      "auditLogConfigs": [
        {
          "logType": "DATA_READ"
        },
        {
          "logType": "DATA_WRITE",
          "exemptedMembers": [
            "user:aliya@example.com"
          ]
        }
      ]
    }
  ]
}
```

### `AuditLogConfig`

- Provides the configuration for logging a type of permissions. Example (two `AuditLogConfig` values, the elements of `auditLogConfigs` in an `AuditConfig`, with REST JSON field names; example corrected, see Notes): `{ "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }` and `{ "logType": "DATA_WRITE" }`. This enables 'DATA_READ' and 'DATA_WRITE' logging, while exempting jose@example.com from DATA_READ logging.
- Version: v1

### `BillingAccount`

- A billing account in the Google Cloud Console (https://console.cloud.google.com/). You can assign a billing account to one or more projects.
- Version: v1

### `Binding`

- Associates `members`, or principals, with a `role`.
- Version: v1

### `Category`

- Represents the category hierarchy of a SKU.
- Version: v1

### `Decimal`

- A representation of a decimal value, such as 2.5. Clients may convert values into language-native decimal formats, such as Java's BigDecimal (https://docs.oracle.com/en/java/javase/11/docs/api/java.base/java/math/BigDecimal.html) or Python's decimal.Decimal (https://docs.python.org/3/library/decimal.html).
- Version: v1beta

### `Expr`

- Represents a textual expression in the Common Expression Language (CEL) syntax. CEL is a C-like expression language. The syntax and semantics of CEL are documented at https://github.com/google/cel-spec. Example (Comparison): title: "Summary size limit" description: "Determines if a summary is less than 100 chars" expression: "document.summary.size() < 100" Example (Equality): title: "Requestor is owner" description: "Determines if requestor is the document owner" expression: "document.owner == request.auth.claims.email" Example (Logic): title: "Public documents" description: "Determine whether the document should be publicly visible" expression: "document.type != 'private' && document.type != 'internal'" Example (Data Manipulation): title: "Notification string" description: "Create a notification string with a timestamp." expression: "'New message received at ' + string(document.create_time)" The exact variables and functions that may be referenced within an expression are determined by the service that evaluates it. See the service documentation for additional information.
- Version: v1

### `GeoTaxonomy`

- Encapsulates the geographic taxonomy data for a sku.
- Version: v1

### `GoogleCloudBillingBillingaccountpricesV1betaAggregationInfo`

- Encapsulates the aggregation information such as aggregation level and interval for a billing account price.
- Version: v1beta

### `GoogleCloudBillingBillingaccountpricesV1betaBillingAccountPrice`

- Encapsulates the latest price for a billing account SKU.
- Version: v1beta

### `GoogleCloudBillingBillingaccountpricesV1betaContractedPriceProtection`

- Encapsulates contracted price protection applicable during a billing model migration.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudBillingBillingaccountpricesV1betaDefaultPrice`

- Encapsulates a default price which is the current list price.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudBillingBillingaccountpricesV1betaFixedDiscount`

- Encapsulates a discount off the list price, anchored to the list price as of a fixed time.
- Version: v1beta

### `GoogleCloudBillingBillingaccountpricesV1betaFixedPrice`

- Encapsulates a set fixed price applicable during the terms of a contract agreement.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudBillingBillingaccountpricesV1betaFloatingDiscount`

- Encapsulates a discount off the current list price, not anchored to any list price as of a fixed time.
- Version: v1beta

### `GoogleCloudBillingBillingaccountpricesV1betaListBillingAccountPricesResponse`

- Response message for ListBillingAccountPrices.
- Version: v1beta

### `GoogleCloudBillingBillingaccountpricesV1betaListPriceAsCeiling`

- Encapsulates a contract feature that the list price (DefaultPrice) will be used for the price if the current list price drops lower than the custom fixed price. Available to new contracts after March 21, 2022. Applies to all fixed price SKUs in the contract, including FixedPrice, FixedDiscount, MigratedPrice, and MergedPrice.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudBillingBillingaccountpricesV1betaMergedPrice`

- Encapsulates a price after merging from multiple sources. With merged tiers, each individual tier can be from a different source with different discount types.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudBillingBillingaccountpricesV1betaMigratedPrice`

- Encapsulates a price migrated from other SKUs.
- Version: v1beta

### `GoogleCloudBillingBillingaccountpricesV1betaPriceReason`

- Encapsulates a price reason which contains background information about the origin of the price.
- Version: v1beta

### `GoogleCloudBillingBillingaccountpricesV1betaRate`

- Encapsulates a `Rate` price. Billing account SKUs with `Rate` price are offered by pricing tiers. The price have 1 or more rate pricing tiers.
- Version: v1beta

### `GoogleCloudBillingBillingaccountpricesV1betaRateTier`

- Encapsulates a rate price tier.
- Version: v1beta

### `GoogleCloudBillingBillingaccountpricesV1betaUnitInfo`

- Encapsulates the unit information for a Rate
- Version: v1beta

### `GoogleCloudBillingBillingaccountservicesV1betaBillingAccountService`

- Encapsulates a Google Cloud service visible to a billing account.
- Version: v1beta

### `GoogleCloudBillingBillingaccountservicesV1betaListBillingAccountServicesResponse`

- Response message for ListBillingAccountServices.
- Version: v1beta

### `GoogleCloudBillingBillingaccountskugroupsV1betaBillingAccountSkuGroup`

- Encapsulates a stock keeping (SKU) group visible to a billing account. A SKU group represents a collection of SKUs that are related to each other. For example, the `AI Platform APIs` SKU group includes SKUs from the Cloud Dialogflow API, the Cloud Text-to-Speech API, and additional related APIs.
- Version: v1beta

### `GoogleCloudBillingBillingaccountskugroupsV1betaListBillingAccountSkuGroupsResponse`

- Response message for ListBillingAccountSkuGroups.
- Version: v1beta

### `GoogleCloudBillingBillingaccountskugroupskusV1betaBillingAccountSkuGroupSku`

- Encapsulates a SKU that is part of a billing account SKU group.
- Version: v1beta

### `GoogleCloudBillingBillingaccountskugroupskusV1betaGeoTaxonomy`

- Encapsulates geographic metadata, such as regions and multi-regions like `us-east4` or `European Union`.
- Version: v1beta

### `GoogleCloudBillingBillingaccountskugroupskusV1betaGeoTaxonomyGlobal`

- Encapsulates a global geographic taxonomy.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudBillingBillingaccountskugroupskusV1betaGeoTaxonomyMultiRegional`

- Encapsulates a multi-regional geographic taxonomy.
- Version: v1beta

### `GoogleCloudBillingBillingaccountskugroupskusV1betaGeoTaxonomyRegion`

- Encapsulates a Google Cloud region.
- Version: v1beta

### `GoogleCloudBillingBillingaccountskugroupskusV1betaGeoTaxonomyRegional`

- Encapsulates a regional geographic taxonomy.
- Version: v1beta

### `GoogleCloudBillingBillingaccountskugroupskusV1betaListBillingAccountSkuGroupSkusResponse`

- Response message for ListBillingAccountSkuGroupSkus.
- Version: v1beta

### `GoogleCloudBillingBillingaccountskugroupskusV1betaProductTaxonomy`

- Encapsulates product categories, such as `Serverless`, `Cloud Run`, `TaskQueue`, and others.
- Version: v1beta

### `GoogleCloudBillingBillingaccountskugroupskusV1betaTaxonomyCategory`

- Encapsulates a product category.
- Version: v1beta

### `GoogleCloudBillingBillingaccountskusV1betaBillingAccountSku`

- Encapsulates a stock keeping unit (SKU) visible to a billing account. A SKU distinctly identifies a resource that you can purchase. For a list of available SKUs, see SKUs (https://cloud.google.com/skus).
- Version: v1beta

### `GoogleCloudBillingBillingaccountskusV1betaGeoTaxonomy`

- Encapsulates geographic metadata, such as regions and multi-regions like `us-east4` or `European Union`.
- Version: v1beta

### `GoogleCloudBillingBillingaccountskusV1betaGeoTaxonomyGlobal`

- Encapsulates a global geographic taxonomy.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudBillingBillingaccountskusV1betaGeoTaxonomyMultiRegional`

- Encapsulates a multi-regional geographic taxonomy.
- Version: v1beta

### `GoogleCloudBillingBillingaccountskusV1betaGeoTaxonomyRegion`

- Encapsulates a Google Cloud region.
- Version: v1beta

### `GoogleCloudBillingBillingaccountskusV1betaGeoTaxonomyRegional`

- Encapsulates a regional geographic taxonomy.
- Version: v1beta

### `GoogleCloudBillingBillingaccountskusV1betaListBillingAccountSkusResponse`

- Response message for ListBillingAccountSkus.
- Version: v1beta

### `GoogleCloudBillingBillingaccountskusV1betaProductTaxonomy`

- Encapsulates product categories, such as `Serverless`, `Cloud Run`, `TaskQueue`, and others.
- Version: v1beta

### `GoogleCloudBillingBillingaccountskusV1betaTaxonomyCategory`

- Encapsulates a product category.
- Version: v1beta

### `GoogleCloudBillingPricesV1betaAggregationInfo`

- Encapsulates the aggregation information such as aggregation level and interval for a price.
- Version: v1beta

### `GoogleCloudBillingPricesV1betaListPricesResponse`

- Response message for ListPrices.
- Version: v1beta

### `GoogleCloudBillingPricesV1betaPrice`

- Encapsulates the latest price for a SKU.
- Version: v1beta

### `GoogleCloudBillingPricesV1betaRate`

- Encapsulates a `Rate` price. SKUs with `Rate` price are offered by pricing tiers. The price have 1 or more rate pricing tiers.
- Version: v1beta

### `GoogleCloudBillingPricesV1betaRateTier`

- Encapsulates a rate price tier.
- Version: v1beta

### `GoogleCloudBillingPricesV1betaUnitInfo`

- Encapsulates the unit information for a Rate
- Version: v1beta

### `GoogleCloudBillingSkugroupsV1betaListSkuGroupsResponse`

- Response message for ListSkuGroups.
- Version: v1beta

### `GoogleCloudBillingSkugroupsV1betaSkuGroup`

- Encapsulates a publicly listed stock keeping unit (SKU) group. A SKU group represents a collection of SKUs that are related to each other. For example, the `AI Platform APIs` SKU group includes SKUs from the Cloud Dialogflow API, the Cloud Text-to-Speech API, and additional related APIs.
- Version: v1beta

### `GoogleCloudBillingSkugroupskusV1betaGeoTaxonomy`

- Encapsulates geographic metadata, such as regions and multi-regions like `us-east4` or `European Union`.
- Version: v1beta

### `GoogleCloudBillingSkugroupskusV1betaGeoTaxonomyGlobal`

- Encapsulates a global geographic taxonomy.
- Version: v1beta
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudBillingSkugroupskusV1betaGeoTaxonomyMultiRegional`

- Encapsulates a multi-regional geographic taxonomy.
- Version: v1beta

### `GoogleCloudBillingSkugroupskusV1betaGeoTaxonomyRegion`

- Encapsulates a Google Cloud region.
- Version: v1beta

### `GoogleCloudBillingSkugroupskusV1betaGeoTaxonomyRegional`

- Encapsulates a regional geographic taxonomy.
- Version: v1beta

### `GoogleCloudBillingSkugroupskusV1betaListSkuGroupSkusResponse`

- Response message for ListSkuGroupSkus.
- Version: v1beta

### `GoogleCloudBillingSkugroupskusV1betaProductTaxonomy`

- Encapsulates product categories, such as `Serverless`, `Cloud Run`, `TaskQueue`, and others.
- Version: v1beta

### `GoogleCloudBillingSkugroupskusV1betaSkuGroupSku`

- Encapsulates a publicly listed stock keeping unit (SKU) that is part of a publicly listed SKU group. A SKU group represents a collection of SKUs that are related to each other. For example, the `AI Platform APIs` SKU group includes SKUs from the Cloud Dialogflow API, the Cloud Text-to-Speech API, and additional related APIs.
- Version: v1beta

### `GoogleCloudBillingSkugroupskusV1betaTaxonomyCategory`

- Encapsulates a product category.
- Version: v1beta

### `ListBillingAccountsResponse`

- Response message for `ListBillingAccounts`.
- Version: v1

### `ListProjectBillingInfoResponse`

- Request message for `ListProjectBillingInfoResponse`.
- Version: v1

### `ListServicesResponse`

- Response message for `ListServices`.
- Version: v1

### `ListSkusResponse`

- Response message for `ListSkus`.
- Version: v1

### `Money`

- Represents an amount of money with its currency type.
- Version: v1 (same fields in v1beta)

### `MoveBillingAccountRequest`

- Request message for `MoveBillingAccount` RPC.
- Version: v1

### `Policy`

- An Identity and Access Management (IAM) policy, which specifies access controls for Google Cloud resources. A `Policy` is a collection of `bindings`. A `binding` binds one or more `members`, or principals, to a single `role`. Principals can be user accounts, service accounts, Google groups, and domains (such as G Suite). A `role` is a named list of permissions; each `role` can be an IAM predefined role or a user-created custom role. For some types of Google Cloud resources, a `binding` can also specify a `condition`, which is a logical expression that allows access to a resource only if the expression evaluates to `true`. A condition can add constraints based on attributes of the request, the resource, or both. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). The JSON and YAML examples of this description are shown below. For a description of IAM and its features, see the IAM documentation (https://cloud.google.com/iam/docs/).
- Version: v1

Adapted (not in the official docs): the JSON example of the Discovery `Policy` description, quoted as a JSON block; only the trailing comma after the `condition.expression` value is removed, so that the block is valid JSON, and the `domain:google.com` member is written as `domain:example.com` (see Notes).

```json
{
  "bindings": [
    {
      "role": "roles/resourcemanager.organizationAdmin",
      "members": [
        "user:mike@example.com",
        "group:admins@example.com",
        "domain:example.com",
        "serviceAccount:my-project-id@appspot.gserviceaccount.com"
      ]
    },
    {
      "role": "roles/resourcemanager.organizationViewer",
      "members": [
        "user:eve@example.com"
      ],
      "condition": {
        "title": "expirable access",
        "description": "Does not grant access after Sep 2020",
        "expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')"
      }
    }
  ],
  "etag": "BwWWja0YfJA=",
  "version": 3
}
```

Adapted (not in the official docs): the YAML example of the description, with line breaks and indentation restored from the source proto and the `domain:google.com` member written as `domain:example.com` (see Notes).

```yaml
bindings:
- members:
  - user:mike@example.com
  - group:admins@example.com
  - domain:example.com
  - serviceAccount:my-project-id@appspot.gserviceaccount.com
  role: roles/resourcemanager.organizationAdmin
- members:
  - user:eve@example.com
  role: roles/resourcemanager.organizationViewer
  condition:
    title: expirable access
    description: Does not grant access after Sep 2020
    expression: request.time < timestamp('2020-10-01T00:00:00.000Z')
etag: BwWWja0YfJA=
version: 3
```

### `PricingExpression`

- Expresses a mathematical pricing formula. For Example:- `usage_unit: GBy` `tiered_rates:` `[start_usage_amount: 20, unit_price: $10]` `[start_usage_amount: 100, unit_price: $5]` The above expresses a pricing formula where the first 20GB is free, the next 80GB is priced at $10 per GB followed by $5 per GB for additional usage.
- Version: v1

### `PricingInfo`

- Represents the pricing information for a SKU at a single point of time.
- Version: v1

### `ProjectBillingInfo`

- Encapsulation of billing information for a Google Cloud Console project. A project has at most one associated billing account at a time (but a billing account can be assigned to multiple projects).
- Version: v1

### `Service`

- Encapsulates a single service in Google Cloud Platform.
- Version: v1

### `SetIamPolicyRequest`

- Request message for `SetIamPolicy` method.
- Version: v1

### `Sku`

- Encapsulates a single SKU in Google Cloud
- Version: v1

### `TestIamPermissionsRequest`

- Request message for `TestIamPermissions` method.
- Version: v1

### `TestIamPermissionsResponse`

- Response message for `TestIamPermissions` method.
- Version: v1

### `TierRate`

- The price rate indicating starting usage and its corresponding price.
- Version: v1

### Shape of `AggregationInfo`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "aggregationCount": "integer (int32)",
  "aggregationInterval": "string enum",
  "aggregationLevel": "string enum"
}
```

### Example `AggregationInfo` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "aggregationCount": 0,
  "aggregationInterval": "AGGREGATION_INTERVAL_UNSPECIFIED",
  "aggregationLevel": "AGGREGATION_LEVEL_UNSPECIFIED"
}
```

## Options / Props

### `AggregationInfo` fields

| Field | Type | Description |
|---|---|---|
| `aggregationCount` | integer (int32) | The number of intervals to aggregate over. Example: If aggregation_level is "DAILY" and aggregation_count is 14, aggregation will be over 14 days. |
| `aggregationInterval` | string enum | — Values: `AGGREGATION_INTERVAL_UNSPECIFIED`, `DAILY`, `MONTHLY`. |
| `aggregationLevel` | string enum | — Values: `AGGREGATION_LEVEL_UNSPECIFIED`, `ACCOUNT`, `PROJECT`. |

### `AuditConfig` fields

| Field | Type | Description |
|---|---|---|
| `auditLogConfigs` | `array<AuditLogConfig>` | The configuration for logging of each type of permission. |
| `service` | string | Specifies a service that will be enabled for audit logging. For example, `storage.googleapis.com`, `cloudsql.googleapis.com`. `allServices` is a special value that covers all services. |

### `AuditLogConfig` fields

| Field | Type | Description |
|---|---|---|
| `exemptedMembers` | `array<string>` | Specifies the identities that do not cause logging for this type of permission. Follows the same format of Binding.members. |
| `logType` | string enum | The log type that this config enables. Values: `LOG_TYPE_UNSPECIFIED`, `ADMIN_READ`, `DATA_WRITE`, `DATA_READ`. |

### `BillingAccount` fields

| Field | Type | Description |
|---|---|---|
| `currencyCode` | string | Optional. The currency in which the billing account is billed and charged, represented as an ISO 4217 code such as `USD`. Billing account currency is determined at the time of billing account creation and cannot be updated subsequently, so this field should not be set on update requests. In addition, a subaccount always matches the currency of its parent billing account, so this field should not be set on subaccount creation requests. Clients can read this field to determine the currency of an existing billing account. |
| `displayName` | string | The display name given to the billing account, such as `My Billing Account`. This name is displayed in the Google Cloud Console. |
| `masterBillingAccount` | string | If this account is a subaccount (https://cloud.google.com/billing/docs/concepts), then this will be the resource name of the parent billing account that it is being resold through. Otherwise this will be empty. |
| `name` | string | Output only. The resource name of the billing account. The resource name has the form `billingAccounts/{billing_account_id}`. For example, `billingAccounts/012345-567890-ABCDEF` would be the resource name for billing account `012345-567890-ABCDEF`. |
| `open` | boolean | Output only. True if the billing account is open, and will therefore be charged for any usage on associated projects. False if the billing account is closed, and therefore projects associated with it are unable to use paid services. |
| `parent` | string | Output only. The billing account's parent resource identifier. Use the `MoveBillingAccount` method to update the account's parent resource if it is a organization. Format: - `organizations/{organization_id}`, for example, `organizations/12345678` - `billingAccounts/{billing_account_id}`, for example, `billingAccounts/012345-567890-ABCDEF` |

### `Binding` fields

| Field | Type | Description |
|---|---|---|
| `condition` | Expr | The condition that is associated with this binding. If the condition evaluates to `true`, then this binding applies to the current request. If the condition evaluates to `false`, then this binding does not apply to the current request. However, a different role binding might grant the same role to one or more of the principals in this binding. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |
| `members` | `array<string>` | Specifies the principals requesting access for a Google Cloud resource. `members` can have the following values: \* `allUsers`: A special identifier that represents anyone who is on the internet; with or without a Google account. \* `allAuthenticatedUsers`: A special identifier that represents anyone who is authenticated with a Google account or a service account. Does not include identities that come from external identity providers (IdPs) through identity federation. \* `user:{emailid}`: An email address that represents a specific Google account. For example, `alice@example.com` . \* `serviceAccount:{emailid}`: An email address that represents a Google service account. For example, `my-other-app@appspot.gserviceaccount.com`. \* `serviceAccount:{projectid}.svc.id.goog[{namespace}/{kubernetes-sa}]`: An identifier for a Kubernetes service account (https://cloud.google.com/kubernetes-engine/docs/how-to/kubernetes-service-accounts). For example, `my-project.svc.id.goog[my-namespace/my-kubernetes-sa]`. \* `group:{emailid}`: An email address that represents a Google group. For example, `admins@example.com`. \* `domain:{domain}`: The G Suite domain (primary) that represents all the users of that domain. For example, `google.com` or `example.com`. \* `principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workforce identity pool. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/group/{group_id}`: All workforce identities in a group. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All workforce identities with a specific attribute value. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/*`: All identities in a workforce identity pool. \* `principal://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workload identity pool. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/group/{group_id}`: A workload identity pool group. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All identities in a workload identity pool with a certain attribute. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/*`: All identities in a workload identity pool. \* `deleted:user:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a user that has been recently deleted. For example, `alice@example.com?uid=123456789012345678901`. If the user is recovered, this value reverts to `user:{emailid}` and the recovered user retains the role in the binding. \* `deleted:serviceAccount:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a service account that has been recently deleted. For example, `my-other-app@appspot.gserviceaccount.com?uid=123456789012345678901`. If the service account is undeleted, this value reverts to `serviceAccount:{emailid}` and the undeleted service account retains the role in the binding. \* `deleted:group:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a Google group that has been recently deleted. For example, `admins@example.com?uid=123456789012345678901`. If the group is recovered, this value reverts to `group:{emailid}` and the recovered group retains the role in the binding. \* `deleted:principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: Deleted single identity in a workforce identity pool. For example, `deleted:principal://iam.googleapis.com/locations/global/workforcePools/my-pool-id/subject/my-subject-attribute-value`. |
| `role` | string | Role that is assigned to the list of `members`, or principals. For example, `roles/viewer`, `roles/editor`, or `roles/owner`. For an overview of the IAM roles and permissions, see the IAM documentation (https://cloud.google.com/iam/docs/roles-overview). For a list of the available pre-defined roles, see here (https://cloud.google.com/iam/docs/understanding-roles). |

### `Category` fields

| Field | Type | Description |
|---|---|---|
| `resourceFamily` | string | The type of product the SKU refers to. Example: "Compute", "Storage", "Network", "ApplicationServices" etc. |
| `resourceGroup` | string | A group classification for related SKUs. Example: "RAM", "GPU", "Prediction", "Ops", "GoogleEgress" etc. |
| `serviceDisplayName` | string | The display name of the service this SKU belongs to. |
| `usageType` | string | Represents how the SKU is consumed. Example: "OnDemand", "Preemptible", "Commit1Mo", "Commit1Yr" etc. |

### `Decimal` fields

| Field | Type | Description |
|---|---|---|
| `value` | string | The decimal value, as a string. The string representation consists of an optional sign, `+` (`U+002B`) or `-` (`U+002D`), followed by a sequence of zero or more decimal digits ("the integer"), optionally followed by a fraction, optionally followed by an exponent. An empty string \*\*should\*\* be interpreted as `0`. The fraction consists of a decimal point followed by zero or more decimal digits. The string must contain at least one digit in either the integer or the fraction. The number formed by the sign, the integer and the fraction is referred to as the significand. The exponent consists of the character `e` (`U+0065`) or `E` (`U+0045`) followed by one or more decimal digits. Services \*\*should\*\* normalize decimal values before storing them by: - Removing an explicitly-provided `+` sign (`+2.5` -> `2.5`). - Replacing a zero-length integer value with `0` (`.5` -> `0.5`). - Coercing the exponent character to upper-case, with explicit sign (`2.5e8` -> `2.5E+8`). - Removing an explicitly-provided zero exponent (`2.5E0` -> `2.5`). Services \*\*may\*\* perform additional normalization based on its own needs and the internal decimal implementation selected, such as shifting the decimal point and exponent value together (example: `2.5E-1` <-> `0.25`). Additionally, services \*\*may\*\* preserve trailing zeroes in the fraction to indicate increased precision, but are not required to do so. Note that only the `.` character is supported to divide the integer and the fraction; `,` \*\*should not\*\* be supported regardless of locale. Additionally, thousand separators \*\*should not\*\* be supported. If a service does support them, values \*\*must\*\* be normalized. The ENBF grammar is: DecimalString = '' \| \[Sign\] Significand \[Exponent\]; Sign = '+' \| '-'; Significand = Digits '.' \| \[Digits\] '.' Digits; Exponent = ('e' \| 'E') \[Sign\] Digits; Digits = { '0' \| '1' \| '2' \| '3' \| '4' \| '5' \| '6' \| '7' \| '8' \| '9' }; Services \*\*should\*\* clearly document the range of supported values, the maximum supported precision (total number of digits), and, if applicable, the scale (number of digits after the decimal point), as well as how it behaves when receiving out-of-bounds values. Services \*\*may\*\* choose to accept values passed as input even when the value has a higher precision or scale than the service supports, and \*\*should\*\* round the value to fit the supported scale. Alternatively, the service \*\*may\*\* error with `400 Bad Request` (`INVALID_ARGUMENT` in gRPC) if precision would be lost. Services \*\*should\*\* error with `400 Bad Request` (`INVALID_ARGUMENT` in gRPC) if the service receives a value outside of the supported range. |

### `Expr` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Optional. Description of the expression. This is a longer text which describes the expression, e.g. when hovered over it in a UI. |
| `expression` | string | Textual representation of an expression in Common Expression Language syntax. |
| `location` | string | Optional. String indicating the location of the expression for error reporting, e.g. a file name and a position in the file. |
| `title` | string | Optional. Title for the expression, i.e. a short string describing its purpose. This can be used e.g. in UIs which allow to enter the expression. |

### `GeoTaxonomy` fields

| Field | Type | Description |
|---|---|---|
| `regions` | `array<string>` | The list of regions associated with a sku. Empty for Global skus, which are associated with all Google Cloud regions. |
| `type` | string enum | The type of Geo Taxonomy: GLOBAL, REGIONAL, or MULTI_REGIONAL. Values: `TYPE_UNSPECIFIED`, `GLOBAL`, `REGIONAL`, `MULTI_REGIONAL`. |

### `GoogleCloudBillingBillingaccountpricesV1betaAggregationInfo` fields

| Field | Type | Description |
|---|---|---|
| `interval` | string enum | Interval at which usage is aggregated to compute cost. Example: "MONTHLY" interval indicates that usage is aggregated every month. Values: `INTERVAL_UNSPECIFIED`, `INTERVAL_MONTHLY`, `INTERVAL_DAILY`. |
| `level` | string enum | Level at which usage is aggregated to compute cost. Example: "ACCOUNT" level indicates that usage is aggregated across all projects in a single account. Values: `LEVEL_UNSPECIFIED`, `LEVEL_ACCOUNT`, `LEVEL_PROJECT`. |

### `GoogleCloudBillingBillingaccountpricesV1betaBillingAccountPrice` fields

| Field | Type | Description |
|---|---|---|
| `currencyCode` | string | ISO-4217 currency code for the price. |
| `name` | string | Resource name for the latest billing account price. |
| `priceReason` | GoogleCloudBillingBillingaccountpricesV1betaPriceReason | Background information on the origin of the price. |
| `rate` | GoogleCloudBillingBillingaccountpricesV1betaRate | Rate price metadata. Billing account SKUs with `Rate` price are offered by pricing tiers. The price can have 1 or more rate pricing tiers. |
| `valueType` | string | Type of the price. The possible values are: \["unspecified", "rate"\]. |

### `GoogleCloudBillingBillingaccountpricesV1betaFixedDiscount` fields

| Field | Type | Description |
|---|---|---|
| `discountPercent` | Decimal | Percentage of the fixed discount. |
| `discountScopeType` | string | Type of the fixed discount scope which indicates the source of the discount. It can have values such as 'unspecified' and 'sku-group'. |
| `fixTime` | string (google-datetime) | Time that the fixed discount is anchored to. |
| `skuGroup` | string | SKU group where the fixed discount comes from. |

### `GoogleCloudBillingBillingaccountpricesV1betaFloatingDiscount` fields

| Field | Type | Description |
|---|---|---|
| `discountPercent` | Decimal | Percentage of the floating discount. |
| `discountScopeType` | string | Type of the floating discount scope which indicates the source of the discount. It can have values such as 'unspecified' and 'sku-group'. |
| `skuGroup` | string | SKU group where the floating discount comes from. |

### `GoogleCloudBillingBillingaccountpricesV1betaListBillingAccountPricesResponse` fields

| Field | Type | Description |
|---|---|---|
| `billingAccountPrices` | `array<GoogleCloudBillingBillingaccountpricesV1betaBillingAccountPrice>` | The returned billing account prices. |
| `nextPageToken` | string | Token that can be sent as `page_token` in the subsequent request to retrieve the next page. If this field is empty, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudBillingBillingaccountpricesV1betaMigratedPrice` fields

| Field | Type | Description |
|---|---|---|
| `sourceSku` | string | Source SKU where the discount is migrated from. Format: billingAccounts/{billing_account}/skus/{sku} |

### `GoogleCloudBillingBillingaccountpricesV1betaPriceReason` fields

| Field | Type | Description |
|---|---|---|
| `contractedPriceProtection` | GoogleCloudBillingBillingaccountpricesV1betaContractedPriceProtection | Contracted price protection applicable during a billing model migration. |
| `defaultPrice` | GoogleCloudBillingBillingaccountpricesV1betaDefaultPrice | Default price which is the current list price. |
| `fixedDiscount` | GoogleCloudBillingBillingaccountpricesV1betaFixedDiscount | Discount off the list price, anchored to the list price as of a fixed time. |
| `fixedPrice` | GoogleCloudBillingBillingaccountpricesV1betaFixedPrice | Fixed price applicable during the terms of a contract agreement. |
| `floatingDiscount` | GoogleCloudBillingBillingaccountpricesV1betaFloatingDiscount | Discount off the current list price, not anchored to any list price as of a fixed time. |
| `listPriceAsCeiling` | GoogleCloudBillingBillingaccountpricesV1betaListPriceAsCeiling | Contract feature that the list price (DefaultPrice) will be used for the price if the current list price drops lower than the custom fixed price. Available to new contracts after March 21, 2022. Applies to all fixed price SKUs in the contract, including FixedPrice, FixedDiscount, MigratedPrice, and MergedPrice. |
| `mergedPrice` | GoogleCloudBillingBillingaccountpricesV1betaMergedPrice | Price after merging from multiple sources. |
| `migratedPrice` | GoogleCloudBillingBillingaccountpricesV1betaMigratedPrice | Price migrated from other SKUs. |
| `type` | string | Type of the price reason. It can have values such as 'unspecified', 'default-price', 'fixed-price', 'fixed-discount', 'floating-discount', 'migrated-price', 'merged-price', 'list-price-as-ceiling', 'contracted-price-protection'. |

### `GoogleCloudBillingBillingaccountpricesV1betaRate` fields

| Field | Type | Description |
|---|---|---|
| `aggregationInfo` | GoogleCloudBillingBillingaccountpricesV1betaAggregationInfo | Aggregation info for tiers such as aggregation level and interval. |
| `tiers` | `array<GoogleCloudBillingBillingaccountpricesV1betaRateTier>` | All tiers associated with the `Rate` price. |
| `unitInfo` | GoogleCloudBillingBillingaccountpricesV1betaUnitInfo | Unit info such as name and quantity. |

### `GoogleCloudBillingBillingaccountpricesV1betaRateTier` fields

| Field | Type | Description |
|---|---|---|
| `contractPrice` | Money | Negotiated contract price specific for a billing account. |
| `effectiveDiscountPercent` | Decimal | Percentage of effective discount calculated using the current list price per pricing tier. Formula used: effective_discount_percent = (list_price - contract_price) / list_price × 100 If list_price and contract_price are zero, this field is the same as `discount_percent` of FixedDiscount and FloatingDiscount. If your contract does NOT have the feature LIST_PRICE_AS_CEILING enabled, the effective_discount_percent can be negative if the SKU has a FixedDiscount and the current list price is lower than the list price on the date of the contract agreement. See the `FixedDiscount.fix_time` on when the discount was set. If you have questions regarding pricing per SKU, contact your Account team for more details. |
| `listPrice` | Money | List price of one tier. |
| `startAmount` | Decimal | Lower bound amount for a tier. Tiers 0-100, 100-200 will be represented with two tiers with `start_amount` 0 and 100. |

### `GoogleCloudBillingBillingaccountpricesV1betaUnitInfo` fields

| Field | Type | Description |
|---|---|---|
| `unit` | string | Shorthand for the unit. Example: GiBy.mo. |
| `unitDescription` | string | Human-readable description of the unit. Example: gibibyte month. |
| `unitQuantity` | Decimal | Unit quantity for the tier. Example: if the RateTier price is $1 per 1000000 Bytes, then `unit_quantity` is set to 1000000. |

### `GoogleCloudBillingBillingaccountservicesV1betaBillingAccountService` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Description of the BillingAccountService. Example: "BigQuery", "Compute Engine". |
| `name` | string | Resource name for the BillingAccountService. Example: "billingAccounts/012345-567890-ABCDEF/services/DA34-426B-A397". |
| `serviceId` | string | Identifier for the service. It is the string after the collection identifier "services/". Example: "DA34-426B-A397". |

### `GoogleCloudBillingBillingaccountservicesV1betaListBillingAccountServicesResponse` fields

| Field | Type | Description |
|---|---|---|
| `billingAccountServices` | `array<GoogleCloudBillingBillingaccountservicesV1betaBillingAccountService>` | The returned billing account services. |
| `nextPageToken` | string | Token that can be sent as `page_token` in the subsequent request to retrieve the next page. If this field is empty, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudBillingBillingaccountskugroupsV1betaBillingAccountSkuGroup` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Description of the BillingAccountSkuGroup. Example: "A2 VMs (1 Year CUD)". |
| `name` | string | Resource name for the BillingAccountSkuGroup. Example: "billingAccounts/012345-567890-ABCDEF/skuGroups/0e6403d1-4694-44d2-a696-7a78b1a69301". |

### `GoogleCloudBillingBillingaccountskugroupsV1betaListBillingAccountSkuGroupsResponse` fields

| Field | Type | Description |
|---|---|---|
| `billingAccountSkuGroups` | `array<GoogleCloudBillingBillingaccountskugroupsV1betaBillingAccountSkuGroup>` | The returned publicly listed billing account SKU groups. |
| `nextPageToken` | string | Token that can be sent as `page_token` in the subsequent request to retrieve the next page. If this field is empty, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudBillingBillingaccountskugroupskusV1betaBillingAccountSkuGroupSku` fields

| Field | Type | Description |
|---|---|---|
| `billingAccountService` | string | BillingAccountService that the BillingAccountSkuGroupSku belongs to. |
| `displayName` | string | Description of the BillingAccountSkuGroupSku. Example: "A2 Instance Core running in Hong Kong". |
| `geoTaxonomy` | GoogleCloudBillingBillingaccountskugroupskusV1betaGeoTaxonomy | Geographic metadata that applies to the BillingAccountSkuGroupSku. |
| `name` | string | Resource name for the BillingAccountSkuGroupSku. Example: "billingAccounts/012345-567890-ABCDEF/skuGroups/0e6403d1-4694-44d2-a696-7a78b1a69301/skus/AA95-CD31-42FE". |
| `productTaxonomy` | GoogleCloudBillingBillingaccountskugroupskusV1betaProductTaxonomy | List of product categories that apply to the BillingAccountSkuGroupSku. |
| `skuId` | string | Unique identifier for the SKU. It is the string after the collection identifier "skus/" Example: "AA95-CD31-42FE". |

### `GoogleCloudBillingBillingaccountskugroupskusV1betaGeoTaxonomy` fields

| Field | Type | Description |
|---|---|---|
| `globalMetadata` | GoogleCloudBillingBillingaccountskugroupskusV1betaGeoTaxonomyGlobal | Global geographic metadata with no regions. |
| `multiRegionalMetadata` | GoogleCloudBillingBillingaccountskugroupskusV1betaGeoTaxonomyMultiRegional | Multi-regional geographic metadata with 2 or more regions. |
| `regionalMetadata` | GoogleCloudBillingBillingaccountskugroupskusV1betaGeoTaxonomyRegional | Regional geographic metadata with 1 region. |
| `type` | string enum | Type of geographic taxonomy associated with the billing account SKU group SKU. Values: `TYPE_UNSPECIFIED`, `TYPE_GLOBAL`, `TYPE_REGIONAL`, `TYPE_MULTI_REGIONAL`. |

### `GoogleCloudBillingBillingaccountskugroupskusV1betaGeoTaxonomyMultiRegional` fields

| Field | Type | Description |
|---|---|---|
| `regions` | `array<GoogleCloudBillingBillingaccountskugroupskusV1betaGeoTaxonomyRegion>` | Google Cloud regions associated with the multi-regional geographic taxonomy. |

### `GoogleCloudBillingBillingaccountskugroupskusV1betaGeoTaxonomyRegion` fields

| Field | Type | Description |
|---|---|---|
| `region` | string | Description of a Google Cloud region. Example: "us-west2". |

### `GoogleCloudBillingBillingaccountskugroupskusV1betaGeoTaxonomyRegional` fields

| Field | Type | Description |
|---|---|---|
| `region` | GoogleCloudBillingBillingaccountskugroupskusV1betaGeoTaxonomyRegion | Google Cloud region associated with the regional geographic taxonomy. |

### `GoogleCloudBillingBillingaccountskugroupskusV1betaListBillingAccountSkuGroupSkusResponse` fields

| Field | Type | Description |
|---|---|---|
| `billingAccountSkuGroupSkus` | `array<GoogleCloudBillingBillingaccountskugroupskusV1betaBillingAccountSkuGroupSku>` | The returned billing account SKU group SKUs. |
| `nextPageToken` | string | Token that can be sent as `page_token` in the subsequent request to retrieve the next page. If this field is empty, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudBillingBillingaccountskugroupskusV1betaProductTaxonomy` fields

| Field | Type | Description |
|---|---|---|
| `taxonomyCategories` | `array<GoogleCloudBillingBillingaccountskugroupskusV1betaTaxonomyCategory>` | All product categories that the billing account SKU group SKU belong to. |

### `GoogleCloudBillingBillingaccountskugroupskusV1betaTaxonomyCategory` fields

| Field | Type | Description |
|---|---|---|
| `category` | string | Name of the product category. |

### `GoogleCloudBillingBillingaccountskusV1betaBillingAccountSku` fields

| Field | Type | Description |
|---|---|---|
| `billingAccountService` | string | BillingAccountService that the BillingAccountSku belongs to. |
| `displayName` | string | Description of the BillingAccountSku. Example: "A2 Instance Core running in Hong Kong". |
| `geoTaxonomy` | GoogleCloudBillingBillingaccountskusV1betaGeoTaxonomy | Geographic metadata that applies to the BillingAccountSku. |
| `name` | string | Resource name for the BillingAccountSku. Example: "billingAccounts/012345-567890-ABCDEF/skus/AA95-CD31-42FE". |
| `productTaxonomy` | GoogleCloudBillingBillingaccountskusV1betaProductTaxonomy | List of product categories that apply to the BillingAccountSku. |
| `skuId` | string | Unique identifier for the SKU. It is the string after the collection identifier "skus/" Example: "AA95-CD31-42FE". |

### `GoogleCloudBillingBillingaccountskusV1betaGeoTaxonomy` fields

| Field | Type | Description |
|---|---|---|
| `globalMetadata` | GoogleCloudBillingBillingaccountskusV1betaGeoTaxonomyGlobal | Global geographic metadata with no regions. |
| `multiRegionalMetadata` | GoogleCloudBillingBillingaccountskusV1betaGeoTaxonomyMultiRegional | Multi-regional geographic metadata with 2 or more regions. |
| `regionalMetadata` | GoogleCloudBillingBillingaccountskusV1betaGeoTaxonomyRegional | Regional geographic metadata with 1 region. |
| `type` | string enum | Type of geographic taxonomy associated with the billing account SKU. Values: `TYPE_UNSPECIFIED`, `TYPE_GLOBAL`, `TYPE_REGIONAL`, `TYPE_MULTI_REGIONAL`. |

### `GoogleCloudBillingBillingaccountskusV1betaGeoTaxonomyMultiRegional` fields

| Field | Type | Description |
|---|---|---|
| `regions` | `array<GoogleCloudBillingBillingaccountskusV1betaGeoTaxonomyRegion>` | Google Cloud regions associated with the multi-regional geographic taxonomy. |

### `GoogleCloudBillingBillingaccountskusV1betaGeoTaxonomyRegion` fields

| Field | Type | Description |
|---|---|---|
| `region` | string | Description of a Google Cloud region. Example: "us-west2". |

### `GoogleCloudBillingBillingaccountskusV1betaGeoTaxonomyRegional` fields

| Field | Type | Description |
|---|---|---|
| `region` | GoogleCloudBillingBillingaccountskusV1betaGeoTaxonomyRegion | Google Cloud region associated with the regional geographic taxonomy. |

### `GoogleCloudBillingBillingaccountskusV1betaListBillingAccountSkusResponse` fields

| Field | Type | Description |
|---|---|---|
| `billingAccountSkus` | `array<GoogleCloudBillingBillingaccountskusV1betaBillingAccountSku>` | The returned billing account SKUs. |
| `nextPageToken` | string | Token that can be sent as `page_token` in the subsequent request to retrieve the next page. If this field is empty, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `GoogleCloudBillingBillingaccountskusV1betaProductTaxonomy` fields

| Field | Type | Description |
|---|---|---|
| `taxonomyCategories` | `array<GoogleCloudBillingBillingaccountskusV1betaTaxonomyCategory>` | All product categories that the billing account SKU belong to. |

### `GoogleCloudBillingBillingaccountskusV1betaTaxonomyCategory` fields

| Field | Type | Description |
|---|---|---|
| `category` | string | Name of the product category. |

### `GoogleCloudBillingPricesV1betaAggregationInfo` fields

| Field | Type | Description |
|---|---|---|
| `interval` | string enum | Interval at which usage is aggregated to compute cost. Example: "MONTHLY" interval indicates that usage is aggregated every month. Values: `INTERVAL_UNSPECIFIED`, `INTERVAL_MONTHLY`, `INTERVAL_DAILY`. |
| `level` | string enum | Level at which usage is aggregated to compute cost. Example: "ACCOUNT" level indicates that usage is aggregated across all projects in a single account. Values: `LEVEL_UNSPECIFIED`, `LEVEL_ACCOUNT`, `LEVEL_PROJECT`. |

### `GoogleCloudBillingPricesV1betaListPricesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Token that can be sent as `page_token` in the subsequent request to retrieve the next page. If this field is empty, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `prices` | `array<GoogleCloudBillingPricesV1betaPrice>` | The returned publicly listed prices. |

### `GoogleCloudBillingPricesV1betaPrice` fields

| Field | Type | Description |
|---|---|---|
| `currencyCode` | string | ISO-4217 currency code for the price. |
| `name` | string | Resource name for the latest price. |
| `rate` | GoogleCloudBillingPricesV1betaRate | Rate price metadata. SKUs with `Rate` price are offered by pricing tiers. The price can have 1 or more rate pricing tiers. |
| `valueType` | string | Type of the price. It can have values: \["unspecified", "rate"\]. |

### `GoogleCloudBillingPricesV1betaRate` fields

| Field | Type | Description |
|---|---|---|
| `aggregationInfo` | GoogleCloudBillingPricesV1betaAggregationInfo | Aggregation info for tiers such as aggregation level and interval. |
| `tiers` | `array<GoogleCloudBillingPricesV1betaRateTier>` | All tiers associated with the `Rate` price. |
| `unitInfo` | GoogleCloudBillingPricesV1betaUnitInfo | Unit info such as name and quantity. |

### `GoogleCloudBillingPricesV1betaRateTier` fields

| Field | Type | Description |
|---|---|---|
| `listPrice` | Money | List price of one tier. |
| `startAmount` | Decimal | Lower bound amount for a tier. Tiers 0-100, 100-200 will be represented with two tiers with `start_amount` 0 and 100. |

### `GoogleCloudBillingPricesV1betaUnitInfo` fields

| Field | Type | Description |
|---|---|---|
| `unit` | string | Shorthand for the unit. Example: GiBy.mo. |
| `unitDescription` | string | Human-readable description of the unit. Example: gibibyte month. |
| `unitQuantity` | Decimal | Unit quantity for the tier. Example: if the RateTier price is $1 per 1000000 Bytes, then `unit_quantity` is set to 1000000. |

### `GoogleCloudBillingSkugroupsV1betaListSkuGroupsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Token that can be sent as `page_token` in the subsequent request to retrieve the next page. If this field is empty, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `skuGroups` | `array<GoogleCloudBillingSkugroupsV1betaSkuGroup>` | The returned publicly listed SKU groups. |

### `GoogleCloudBillingSkugroupsV1betaSkuGroup` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Description of the SKU group. Example: "A2 VMs (1 Year CUD)". |
| `name` | string | Resource name for the SKU group. Example: "skuGroups/0e6403d1-4694-44d2-a696-7a78b1a69301". |

### `GoogleCloudBillingSkugroupskusV1betaGeoTaxonomy` fields

| Field | Type | Description |
|---|---|---|
| `globalMetadata` | GoogleCloudBillingSkugroupskusV1betaGeoTaxonomyGlobal | Global geographic metadata with no regions. |
| `multiRegionalMetadata` | GoogleCloudBillingSkugroupskusV1betaGeoTaxonomyMultiRegional | Multi-regional geographic metadata with 2 or more regions. |
| `regionalMetadata` | GoogleCloudBillingSkugroupskusV1betaGeoTaxonomyRegional | Regional geographic metadata with 1 region. |
| `type` | string enum | Type of geographic taxonomy associated with the SKU group SKU. Values: `TYPE_UNSPECIFIED`, `TYPE_GLOBAL`, `TYPE_REGIONAL`, `TYPE_MULTI_REGIONAL`. |

### `GoogleCloudBillingSkugroupskusV1betaGeoTaxonomyMultiRegional` fields

| Field | Type | Description |
|---|---|---|
| `regions` | `array<GoogleCloudBillingSkugroupskusV1betaGeoTaxonomyRegion>` | Google Cloud regions associated with the multi-regional geographic taxonomy. |

### `GoogleCloudBillingSkugroupskusV1betaGeoTaxonomyRegion` fields

| Field | Type | Description |
|---|---|---|
| `region` | string | Description of a Google Cloud region. Example: "us-west2". |

### `GoogleCloudBillingSkugroupskusV1betaGeoTaxonomyRegional` fields

| Field | Type | Description |
|---|---|---|
| `region` | GoogleCloudBillingSkugroupskusV1betaGeoTaxonomyRegion | Google Cloud region associated with the regional geographic taxonomy. |

### `GoogleCloudBillingSkugroupskusV1betaListSkuGroupSkusResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Token that can be sent as `page_token` in the subsequent request to retrieve the next page. If this field is empty, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `skuGroupSkus` | `array<GoogleCloudBillingSkugroupskusV1betaSkuGroupSku>` | The returned SKU group SKUs. |

### `GoogleCloudBillingSkugroupskusV1betaProductTaxonomy` fields

| Field | Type | Description |
|---|---|---|
| `taxonomyCategories` | `array<GoogleCloudBillingSkugroupskusV1betaTaxonomyCategory>` | All product categories that the SKU group SKU belongs to. |

### `GoogleCloudBillingSkugroupskusV1betaSkuGroupSku` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Description of the SkuGroupSku. Example: "A2 Instance Core running in Hong Kong". |
| `geoTaxonomy` | GoogleCloudBillingSkugroupskusV1betaGeoTaxonomy | Geographic metadata that applies to the SkuGroupSku. |
| `name` | string | Resource name for the SkuGroupSku. Example: "skuGroups/0e6403d1-4694-44d2-a696-7a78b1a69301/skus/AA95-CD31-42FE". |
| `productTaxonomy` | GoogleCloudBillingSkugroupskusV1betaProductTaxonomy | List of product categories that apply to the SkuGroupSku. |
| `service` | string | Service that the SkuGroupSku belongs to. |
| `skuId` | string | Unique identifier for the SKU. It is the string after the collection identifier "skus/" Example: "AA95-CD31-42FE". |

### `GoogleCloudBillingSkugroupskusV1betaTaxonomyCategory` fields

| Field | Type | Description |
|---|---|---|
| `category` | string | Name of the product category. |

### `ListBillingAccountsResponse` fields

| Field | Type | Description |
|---|---|---|
| `billingAccounts` | `array<BillingAccount>` | A list of billing accounts. |
| `nextPageToken` | string | A token to retrieve the next page of results. To retrieve the next page, call `ListBillingAccounts` again with the `page_token` field set to this value. This field is empty if there are no more results to retrieve. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListProjectBillingInfoResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token to retrieve the next page of results. To retrieve the next page, call `ListProjectBillingInfo` again with the `page_token` field set to this value. This field is empty if there are no more results to retrieve. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `projectBillingInfo` | `array<ProjectBillingInfo>` | A list of `ProjectBillingInfo` resources representing the projects associated with the billing account. |

### `ListServicesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token to retrieve the next page of results. To retrieve the next page, call `ListServices` again with the `page_token` field set to this value. This field is empty if there are no more results to retrieve. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `services` | `array<Service>` | A list of services. |

### `ListSkusResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token to retrieve the next page of results. To retrieve the next page, call `ListSkus` again with the `page_token` field set to this value. This field is empty if there are no more results to retrieve. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `skus` | `array<Sku>` | The list of public SKUs of the given service. |

### `Money` fields

| Field | Type | Description |
|---|---|---|
| `currencyCode` | string | The three-letter currency code defined in ISO 4217. |
| `nanos` | integer (int32) | Number of nano (10^-9) units of the amount. The value must be between -999,999,999 and +999,999,999 inclusive. If `units` is positive, `nanos` must be positive or zero. If `units` is zero, `nanos` can be positive, zero, or negative. If `units` is negative, `nanos` must be negative or zero. For example $-1.75 is represented as `units`=-1 and `nanos`=-750,000,000. |
| `units` | string (int64) | The whole units of the amount. For example if `currencyCode` is `"USD"`, then 1 unit is one US dollar. |

### `MoveBillingAccountRequest` fields

| Field | Type | Description |
|---|---|---|
| `destinationParent` | string | Required. The resource name of the Organization to move the billing account under. Must be of the form `organizations/{organization_id}`. |

### `Policy` fields

| Field | Type | Description |
|---|---|---|
| `auditConfigs` | `array<AuditConfig>` | Specifies cloud audit logging configuration for this policy. |
| `bindings` | `array<Binding>` | Associates a list of `members`, or principals, with a `role`. Optionally, may specify a `condition` that determines how and when the `bindings` are applied. Each of the `bindings` must contain at least one principal. The `bindings` in a `Policy` can refer to up to 1,500 principals; up to 250 of these principals can be Google groups. Each occurrence of a principal counts towards these limits. For example, if the `bindings` grant 50 different roles to `user:alice@example.com`, and not to any other principal, then you can add another 1,450 principals to the `bindings` in the `Policy`. |
| `etag` | string (byte) | `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a policy from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform policy updates in order to avoid race conditions: An `etag` is returned in the response to `getIamPolicy`, and systems are expected to put that etag in the request to `setIamPolicy` to ensure that their change will be applied to the same version of the policy. \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. |
| `version` | integer (int32) | Specifies the format of the policy. Valid values are `0`, `1`, and `3`. Requests that specify an invalid value are rejected. Any operation that affects conditional role bindings must specify version `3`. This requirement applies to the following operations: \* Getting a policy that includes a conditional role binding \* Adding a conditional role binding to a policy \* Changing a conditional role binding in a policy \* Removing any role binding, with or without a condition, from a policy that includes conditions \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. If a policy does not include any conditions, operations on that policy may specify any valid version or leave the field unset. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `PricingExpression` fields

| Field | Type | Description |
|---|---|---|
| `baseUnit` | string | The base unit for the SKU which is the unit used in usage exports. Example: "By" |
| `baseUnitConversionFactor` | number (double) | Conversion factor for converting from price per usage_unit to price per base_unit, and start_usage_amount to start_usage_amount in base_unit. unit_price / base_unit_conversion_factor = price per base_unit. start_usage_amount \* base_unit_conversion_factor = start_usage_amount in base_unit. |
| `baseUnitDescription` | string | The base unit in human readable form. Example: "byte". |
| `displayQuantity` | number (double) | The recommended quantity of units for displaying pricing info. When displaying pricing info it is recommended to display: (unit_price \* display_quantity) per display_quantity usage_unit. This field does not affect the pricing formula and is for display purposes only. Example: If the unit_price is "0.0001 USD", the usage_unit is "GB" and the display_quantity is "1000" then the recommended way of displaying the pricing info is "0.10 USD per 1000 GB" |
| `tieredRates` | `array<TierRate>` | The list of tiered rates for this pricing. The total cost is computed by applying each of the tiered rates on usage. This repeated list is sorted by ascending order of start_usage_amount. |
| `usageUnit` | string | The short hand for unit of usage this pricing is specified in. Example: usage_unit of "GiBy" means that usage is specified in "Gibi Byte". |
| `usageUnitDescription` | string | The unit of usage in human readable form. Example: "gibi byte". |

### `PricingInfo` fields

| Field | Type | Description |
|---|---|---|
| `aggregationInfo` | AggregationInfo | Aggregation Info. This can be left unspecified if the pricing expression doesn't require aggregation. |
| `currencyConversionRate` | number (double) | Conversion rate used for currency conversion, from USD to the currency specified in the request. This includes any surcharge collected for billing in non USD currency. If a currency is not specified in the request this defaults to 1.0. Example: USD \* currency_conversion_rate = JPY |
| `effectiveTime` | string (google-datetime) | The timestamp from which this pricing was effective within the requested time range. This is guaranteed to be greater than or equal to the start_time field in the request and less than the end_time field in the request. If a time range was not specified in the request this field will be equivalent to a time within the last 12 hours, indicating the latest pricing info. |
| `pricingExpression` | PricingExpression | Expresses the pricing formula. See `PricingExpression` for an example. |
| `summary` | string | An optional human readable summary of the pricing information, has a maximum length of 256 characters. |

### `ProjectBillingInfo` fields

| Field | Type | Description |
|---|---|---|
| `billingAccountName` | string | The resource name of the billing account associated with the project, if any. For example, `billingAccounts/012345-567890-ABCDEF`. |
| `billingEnabled` | boolean | Output only. True if the project is associated with an open billing account, to which usage on the project is charged. False if the project is associated with a closed billing account, or no billing account at all, and therefore cannot use paid services. |
| `name` | string | Output only. The resource name for the `ProjectBillingInfo`; has the form `projects/{project_id}/billingInfo`. For example, the resource name for the billing information for project `tokyo-rain-123` would be `projects/tokyo-rain-123/billingInfo`. |
| `projectId` | string | Output only. The ID of the project that this `ProjectBillingInfo` represents, such as `tokyo-rain-123`. This is a convenience field so that you don't need to parse the `name` field to obtain a project ID. |

### `Service` fields

| Field | Type | Description |
|---|---|---|
| `businessEntityName` | string | The business under which the service is offered. Ex. "businessEntities/GCP", "businessEntities/Maps" |
| `displayName` | string | A human readable display name for this service. |
| `name` | string | The resource name for the service. Example: "services/6F81-5844-456A" |
| `serviceId` | string | The identifier for the service. Example: "6F81-5844-456A" |

### `SetIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `policy` | Policy | REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them. |
| `updateMask` | string (google-fieldmask) | OPTIONAL: A FieldMask specifying which fields of the policy to modify. Only the fields in the mask will be modified. If no mask is provided, the following default mask is used: `paths: "bindings, etag"` |

### `Sku` fields

| Field | Type | Description |
|---|---|---|
| `category` | Category | The category hierarchy of this SKU, purely for organizational purpose. |
| `description` | string | A human readable description of the SKU, has a maximum length of 256 characters. |
| `geoTaxonomy` | GeoTaxonomy | The geographic taxonomy for this sku. |
| `name` | string | The resource name for the SKU. Example: "services/6F81-5844-456A/skus/D041-B8A1-6E0B" |
| `pricingInfo` | `array<PricingInfo>` | A timeline of pricing info for this SKU in chronological order. |
| `serviceProviderName` | string | Identifies the service provider. This is 'Google' for first party services in Google Cloud Platform. |
| `serviceRegions` | `array<string>` | List of service regions this SKU is offered at. Example: "asia-east1" Service regions can be found at https://cloud.google.com/about/locations/ |
| `skuId` | string | The identifier for the SKU. Example: "D041-B8A1-6E0B" |

### `TestIamPermissionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `TestIamPermissionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | A subset of `TestIamPermissionsRequest.permissions` that the caller is allowed (request type name corrected; see Notes). |

### `TierRate` fields

| Field | Type | Description |
|---|---|---|
| `startUsageAmount` | number (double) | Usage is priced at this rate only after this amount. Example: start_usage_amount of 10 indicates that the usage will be priced at the unit_price after the first 10 usage_units. |
| `unitPrice` | Money | The price per unit of usage. Example: unit_price of amount $10 indicates that each unit will cost $10. |

## Notes

- Generated from the Discovery document(s) v1, v1beta of `cloudbilling` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/cloudbilling.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/cloudbilling.v1.json, v1beta (revision 20261130) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/cloudbilling.v1beta.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` rows of 12 types (`GoogleCloudBillingBillingaccountpricesV1betaListBillingAccountPricesResponse` … `ListSkusResponse`) end with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery descriptions do not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Adapted from the Discovery document: the JSON and YAML examples of the `Policy` description grant `roles/resourcemanager.organizationAdmin` to `domain:google.com`, a real domain; this page writes that member as `domain:example.com`, a domain reserved for examples (RFC 2606). The examples show the policy format only: do not apply them as they are, and grant each principal only the narrowest role it needs on the target resource.
- Adapted from the Discovery document: the `AuditConfig` description embeds an "Example Policy with multiple AuditConfigs" in one line with the proto field names (`audit_configs`, `audit_log_configs`, `log_type`, `exempted_members`); this page shows it as a JSON block of a `Policy` with the REST JSON (camelCase) field names; the values are unchanged.
- Corrected from the Discovery document: the JSON example in the `Policy` description (the `google.iam.v1` text shared by the IAM methods) has a trailing comma after the `condition.expression` value (`"expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')", } }`), which is not valid JSON; the same comma is in the proto comment. This page shows the example as a JSON block without that comma. The Discovery text of the YAML example has lost its line breaks and indentation, so the YAML block is taken from the proto comment (`google/iam/v1/policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- Corrected from the official docs (the Discovery text above is verbatim): the `ListProjectBillingInfoResponse` schema is described as "Request message for `ListProjectBillingInfoResponse`.", but it is the response message of `cloudbilling.billingAccounts.projects.list` (the method's `response` in the Discovery document), not a request.
- Corrected from the Discovery document: the `AuditLogConfig` description gives the example `{ "audit_log_configs": [ { "log_type": "DATA_READ", "exempted_members": [ "user:jose@example.com" ] }, { "log_type": "DATA_WRITE" } ] }`, which is the `auditLogConfigs` array of the parent `AuditConfig` written with proto field names, not an `AuditLogConfig` value; the `AuditLogConfig` example above shows the two array elements as `AuditLogConfig` values with the REST JSON (camelCase) field names `logType` and `exemptedMembers` (a whole `AuditConfig` with the same values in REST JSON: `{ "service": "allServices", "auditLogConfigs": [ { "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }, { "logType": "DATA_WRITE" } ] }`).
- Corrected from the Discovery document: the `TestIamPermissionsResponse.permissions` description reads "A subset of `TestPermissionsRequest.permissions` that the caller is allowed."; the same text is in the `google.iam.v1` proto, where the request message of `TestIamPermissions` is `TestIamPermissionsRequest` (`google/iam/v1/iam_policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/iam_policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Source: https://cloudbilling.googleapis.com/$discovery/rest?version=v1, https://cloudbilling.googleapis.com/$discovery/rest?version=v1beta (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
