---
source:
  - https://cloudasset.googleapis.com/$discovery/rest?version=v1
  - https://cloudasset.googleapis.com/$discovery/rest?version=v1p7beta1
  - https://cloudasset.googleapis.com/$discovery/rest?version=v1p1beta1
  - https://cloudasset.googleapis.com/$discovery/rest?version=v1beta1
---

# Cloud Asset API message schemas (cloudasset) (part 2/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/cloudasset/`.

### `ResourceSearchResult`

- A result of Resource Search, containing information of a cloud resource.
- Version: v1

### `ResourceSelector`

- Specifies the resource to analyze for access policies, which may be set directly on the resource, or on ancestors such as organizations, folders or projects.
- Version: v1

### `SavedQuery`

- A saved query which can be shared with others or used later.
- Version: v1

### `SearchAllIamPoliciesResponse`

- Search all IAM policies response.
- Version: v1 (same fields in v1p1beta1)

### `SearchAllResourcesResponse`

- Search all resources response.
- Version: v1

### `SearchAllResourcesResponse` (v1p1beta1)

- Search all resources response.
- Version: v1p1beta1

### `SoftwarePackage`

- Software package information of the operating system.
- Version: v1

### `StandardResourceMetadata`

- The standard metadata of a cloud resource.
- Version: v1p1beta1

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1p7beta1, v1beta1)

### `TableFieldSchema`

- A field in TableSchema.
- Version: v1

### `TableSchema`

- BigQuery Compatible table schema.
- Version: v1

### `Tag`

- The key and value for a tag (https://cloud.google.com/resource-manager/docs/tags/tags-overview).
- Version: v1

### `TemporalAsset`

- An asset in Google Cloud and its temporal metadata, including the time window when it was observed and its status during that window.
- Version: v1

### `TemporalAsset` (v1beta1)

- An asset in Google Cloud and its temporal metadata, including the time window when it was observed and its status during that window.
- Version: v1beta1

### `TimeWindow`

- A time window specified by its `start_time` and `end_time`.
- Version: v1 (same fields in v1beta1)

### `UpdateFeedRequest`

- Update asset feed request.
- Version: v1

### `VersionedPackage`

- Information related to the a standard versioned package. This includes package info for APT, Yum, Zypper, and Googet package managers.
- Version: v1

### `VersionedResource`

- Resource representation as defined by the corresponding service providing the resource for a given API version.
- Version: v1

### `WindowsApplication`

- Contains information about a Windows application that is retrieved from the Windows Registry. For more information about these fields, see: https://docs.microsoft.com/en-us/windows/win32/msi/uninstall-registry-key
- Version: v1

### `WindowsQuickFixEngineeringPackage`

- Information related to a Quick Fix Engineering package. Fields are taken from Windows QuickFixEngineering Interface and match the source names: https://docs.microsoft.com/en-us/windows/win32/cimwin32prov/win32-quickfixengineering
- Version: v1

### `WindowsUpdateCategory`

- Categories specified by the Windows Update.
- Version: v1

### `WindowsUpdatePackage`

- Details related to a Windows Update package. Field data and names are taken from Windows Update API IUpdate Interface: https://docs.microsoft.com/en-us/windows/win32/api/\_wua/ Descriptive fields like title, and description are localized based on the locale of the VM being updated.
- Version: v1

### `ZypperPatch`

- Details related to a Zypper Patch.
- Version: v1

### Shape of `ResourceSearchResult`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "additionalAttributes": "map<string, any>",
  "assetType": "string",
  "attachedResources": "array<AttachedResource>",
  "createTime": "string (google-datetime)",
  "description": "string",
  "displayName": "string",
  "effectiveTags": "array<EffectiveTagDetails>",
  "enrichments": "array<AssetEnrichment>",
  "folders": "array<string>",
  "kmsKey": "string",
  "kmsKeys": "array<string>",
  "labels": "map<string, string>",
  "location": "string",
  "name": "string",
  "networkTags": "array<string>",
  "organization": "string",
  "parentAssetType": "string",
  "parentFullResourceName": "string",
  "project": "string",
  "relationships": "map<string, RelatedResources>",
  "sccSecurityMarks": "map<string, string>",
  "state": "string",
  "tagKeys": "array<string>",
  "tagValueIds": "array<string>",
  "tagValues": "array<string>",
  "tags": "array<Tag>",
  "updateTime": "string (google-datetime)",
  "versionedResources": "array<VersionedResource>"
}
```

### Example `ResourceSearchResult` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). Deprecated fields are left out (`kmsKey`, `tagKeys`, `tagValueIds`, `tagValues`; see the table and Notes).

```json
{
  "additionalAttributes": {},
  "assetType": "",
  "attachedResources": [],
  "createTime": "",
  "description": "",
  "displayName": "",
  "effectiveTags": [],
  "enrichments": [],
  "folders": [],
  "kmsKeys": [],
  "labels": {},
  "location": "",
  "name": "",
  "networkTags": [],
  "organization": "",
  "parentAssetType": "",
  "parentFullResourceName": "",
  "project": "",
  "relationships": {},
  "sccSecurityMarks": {},
  "state": "",
  "tags": [],
  "updateTime": "",
  "versionedResources": []
}
```

## Options / Props

### `ResourceSearchResult` fields

| Field | Type | Description |
|---|---|---|
| `additionalAttributes` | `map<string, any>` | The additional searchable attributes of this resource. The attributes may vary from one resource type to another. Examples: `projectId` for Project, `dnsName` for DNS ManagedZone. This field contains a subset of the resource metadata fields that are returned by the List or Get APIs provided by the corresponding Google Cloud service (e.g., Compute Engine). see API references and supported searchable attributes (https://cloud.google.com/asset-inventory/docs/supported-asset-types) to see which fields are included. You can search values of these fields through free text search. However, you should not consume the field programically as the field names and values may change as the Google Cloud service updates to a new incompatible API version. To search against the `additional_attributes`: \* Use a free text query to match the attributes values. Example: to search `additional_attributes = { dnsName: "foobar" }`, you can issue a query `foobar`. |
| `assetType` | string | The type of this resource. Example: `compute.googleapis.com/Disk`. To search against the `asset_type`: \* Specify the `asset_type` field in your search request. |
| `attachedResources` | `array<AttachedResource>` | Attached resources of this resource. For example, an OSConfig Inventory is an attached resource of a Compute Instance. This field is repeated because a resource could have multiple attached resources. This `attached_resources` field is not searchable. Some attributes of the attached resources are exposed in `additional_attributes` field, so as to allow users to search on them. |
| `createTime` | string (google-datetime) | The create timestamp of this resource, at which the resource was created. The granularity is in seconds. Timestamp.nanos will always be 0. This field is available only when the resource's Protobuf contains it. To search against `create_time`: \* Use a field query. - value in seconds since unix epoch. Example: `createTime > 1609459200` - value in date string. Example: `createTime > 2021-01-01` - value in date-time string (must be quoted). Example: `createTime > "2021-01-01T00:00:00"` |
| `description` | string | One or more paragraphs of text description of this resource. Maximum length could be up to 1M bytes. This field is available only when the resource's Protobuf contains it. To search against the `description`: \* Use a field query. Example: `description:"important instance"` \* Use a free text query. Example: `"important instance"` |
| `displayName` | string | The display name of this resource. This field is available only when the resource's Protobuf contains it. To search against the `display_name`: \* Use a field query. Example: `displayName:"My Instance"` \* Use a free text query. Example: `"My Instance"` |
| `effectiveTags` | `array<EffectiveTagDetails>` | The effective tags on this resource. All of the tags that are both attached to and inherited by a resource are collectively called the effective tags. For more information, see tag inheritance (https://cloud.google.com/resource-manager/docs/tags/tags-overview#inheritance). To search against the `effective_tags`: \* Use a field query. Example: - `effectiveTagKeys:"123456789/env*"` - `effectiveTagKeys="123456789/env"` - `effectiveTagKeys:"env"` - `effectiveTagKeyIds="tagKeys/123"` - `effectiveTagValues:"env"` - `effectiveTagValues:"env/prod"` - `effectiveTagValues:"123456789/env/prod*"` - `effectiveTagValues="123456789/env/prod"` - `effectiveTagValueIds="tagValues/456"` |
| `enrichments` | `array<AssetEnrichment>` | Enrichments of the asset. Currently supported enrichment types with SearchAllResources API: \* RESOURCE_OWNERS The corresponding read masks in order to get the enrichment: \* enrichments.resource_owners The corresponding required permissions: \* cloudasset.assets.searchEnrichmentResourceOwners Example query to get resource owner enrichment: scope: "projects/my-project" query: "name: my-project" assetTypes: "cloudresourcemanager.googleapis.com/Project" readMask: { paths: "asset_type" paths: "name" paths: "enrichments.resource_owners" } |
| `folders` | `array<string>` | The folder(s) that this resource belongs to, in the form of folders/{FOLDER_NUMBER}. This field is available when the resource belongs to one or more folders. To search against `folders`: \* Use a field query. Example: `folders:(123 OR 456)` \* Use a free text query. Example: `123` \* Specify the `scope` field as this folder in your search request. |
| `kmsKey` | string | The Cloud KMS CryptoKey (https://cloud.google.com/kms/docs/reference/rest/v1/projects.locations.keyRings.cryptoKeys) name or CryptoKeyVersion (https://cloud.google.com/kms/docs/reference/rest/v1/projects.locations.keyRings.cryptoKeys.cryptoKeyVersions) name. This field only presents for the purpose of backward compatibility. Use the `kms_keys` field to retrieve Cloud KMS key information. This field is available only when the resource's Protobuf contains it and will only be populated for these resource types (https://cloud.google.com/asset-inventory/docs/legacy-field-names#resource_types_with_the_to_be_deprecated_kmskey_field) for backward compatible purposes. To search against the `kms_key`: \* Use a field query. Example: `kmsKey:key` \* Use a free text query. Example: `key` REST JSON field name of the replacement (a separate field with its own type; see its row): `kmsKeys` (`kms_keys` in the description). |
| `kmsKeys` | `array<string>` | The Cloud KMS CryptoKey (https://cloud.google.com/kms/docs/reference/rest/v1/projects.locations.keyRings.cryptoKeys) names or CryptoKeyVersion (https://cloud.google.com/kms/docs/reference/rest/v1/projects.locations.keyRings.cryptoKeys.cryptoKeyVersions) names. This field is available only when the resource's Protobuf contains it. To search against the `kms_keys`: \* Use a field query. Example: `kmsKeys:key` \* Use a free text query. Example: `key` |
| `labels` | `map<string, string>` | User labels associated with this resource. See Labelling and grouping Google Cloud resources (https://cloud.google.com/blog/products/gcp/labelling-and-grouping-your-google-cloud-platform-resources) for more information. This field is available only when the resource's Protobuf contains it. To search against the `labels`: \* Use a field query: - query on any label's key or value. Example: `labels:prod` - query by a given label. Example: `labels.env:prod` - query by a given label's existence. Example: `labels.env:*` \* Use a free text query. Example: `prod` |
| `location` | string | Location can be `global`, regional like `us-east1`, or zonal like `us-west1-b`. This field is available only when the resource's Protobuf contains it. To search against the `location`: \* Use a field query. Example: `location:us-west*` \* Use a free text query. Example: `us-west*` |
| `name` | string | The full resource name of this resource. Example: `//compute.googleapis.com/projects/my_project_123/zones/zone1/instances/instance1`. See Cloud Asset Inventory Resource Name Format (https://cloud.google.com/asset-inventory/docs/resource-name-format) for more information. To search against the `name`: \* Use a field query. Example: `name:instance1` \* Use a free text query. Example: `instance1` |
| `networkTags` | `array<string>` | Network tags associated with this resource. Like labels, network tags are a type of annotations used to group Google Cloud resources. See Labelling Google Cloud resources (https://cloud.google.com/blog/products/gcp/labelling-and-grouping-your-google-cloud-platform-resources) for more information. This field is available only when the resource's Protobuf contains it. To search against the `network_tags`: \* Use a field query. Example: `networkTags:internal` \* Use a free text query. Example: `internal` |
| `organization` | string | The organization that this resource belongs to, in the form of organizations/{ORGANIZATION_NUMBER}. This field is available when the resource belongs to an organization. To search against `organization`: \* Use a field query. Example: `organization:123` \* Use a free text query. Example: `123` \* Specify the `scope` field as this organization in your search request. |
| `parentAssetType` | string | The type of this resource's immediate parent, if there is one. To search against the `parent_asset_type`: \* Use a field query. Example: `parentAssetType:"cloudresourcemanager.googleapis.com/Project"` \* Use a free text query. Example: `cloudresourcemanager.googleapis.com/Project` |
| `parentFullResourceName` | string | The full resource name of this resource's parent, if it has one. To search against the `parent_full_resource_name`: \* Use a field query. Example: `parentFullResourceName:"project-name"` \* Use a free text query. Example: `project-name` |
| `project` | string | The project that this resource belongs to, in the form of projects/{PROJECT_NUMBER}. This field is available when the resource belongs to a project. To search against `project`: \* Use a field query. Example: `project:12345` \* Use a free text query. Example: `12345` \* Specify the `scope` field as this project in your search request. |
| `relationships` | `map<string, RelatedResources>` | A map of related resources of this resource, keyed by the relationship type. A relationship type is in the format of {SourceType}\_{ACTION}\_{DestType}. Example: `DISK_TO_INSTANCE`, `DISK_TO_NETWORK`, `INSTANCE_TO_INSTANCEGROUP`. See supported relationship types (https://cloud.google.com/asset-inventory/docs/supported-asset-types#supported_relationship_types). |
| `sccSecurityMarks` | `map<string, string>` | The actual content of Security Command Center security marks associated with the asset. To search against SCC SecurityMarks field: \* Use a field query: - query by a given key value pair. Example: `sccSecurityMarks.foo=bar` - query by a given key's existence. Example: `sccSecurityMarks.foo:*` |
| `state` | string | The state of this resource. Different resources types have different state definitions that are mapped from various fields of different resource types. This field is available only when the resource's Protobuf contains it. Example: If the resource is an instance provided by Compute Engine, its state will include PROVISIONING, STAGING, RUNNING, STOPPING, SUSPENDING, SUSPENDED, REPAIRING, and TERMINATED. See `status` definition in API Reference (https://cloud.google.com/compute/docs/reference/rest/v1/instances). If the resource is a project provided by Resource Manager, its state will include LIFECYCLE_STATE_UNSPECIFIED, ACTIVE, DELETE_REQUESTED and DELETE_IN_PROGRESS. See `lifecycleState` definition in API Reference (https://cloud.google.com/resource-manager/reference/rest/v1/projects). To search against the `state`: \* Use a field query. Example: `state:RUNNING` \* Use a free text query. Example: `RUNNING` |
| `tagKeys` | `array<string>` | This field is only present for the purpose of backward compatibility. Use the `tags` field instead. TagKey namespaced names, in the format of {ORG_ID}/{TAG_KEY_SHORT_NAME}. To search against the `tagKeys`: \* Use a field query. Example: - `tagKeys:"123456789/env*"` - `tagKeys="123456789/env"` - `tagKeys:"env"` \* Use a free text query. Example: - `env` Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `tagValueIds` | `array<string>` | This field is only present for the purpose of backward compatibility. Use the `tags` field instead. TagValue IDs, in the format of tagValues/{TAG_VALUE_ID}. To search against the `tagValueIds`: \* Use a field query. Example: - `tagValueIds="tagValues/456"` \* Use a free text query. Example: - `456` Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `tagValues` | `array<string>` | This field is only present for the purpose of backward compatibility. Use the `tags` field instead. TagValue namespaced names, in the format of {ORG_ID}/{TAG_KEY_SHORT_NAME}/{TAG_VALUE_SHORT_NAME}. To search against the `tagValues`: \* Use a field query. Example: - `tagValues:"env"` - `tagValues:"env/prod"` - `tagValues:"123456789/env/prod*"` - `tagValues="123456789/env/prod"` \* Use a free text query. Example: - `prod` Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `tags` | `array<Tag>` | The tags directly attached to this resource. To search against the `tags`: \* Use a field query. Example: - `tagKeys:"123456789/env*"` - `tagKeys="123456789/env"` - `tagKeys:"env"` - `tagKeyIds="tagKeys/123"` - `tagValues:"env"` - `tagValues:"env/prod"` - `tagValues:"123456789/env/prod*"` - `tagValues="123456789/env/prod"` - `tagValueIds="tagValues/456"` \* Use a free text query. Example: - `env/prod` |
| `updateTime` | string (google-datetime) | The last update timestamp of this resource, at which the resource was last modified or deleted. The granularity is in seconds. Timestamp.nanos will always be 0. This field is available only when the resource's Protobuf contains it. To search against `update_time`: \* Use a field query. - value in seconds since unix epoch. Example: `updateTime < 1609459200` - value in date string. Example: `updateTime < 2021-01-01` - value in date-time string (must be quoted). Example: `updateTime < "2021-01-01T00:00:00"` |
| `versionedResources` | `array<VersionedResource>` | Versioned resource representations of this resource. This is repeated because there could be multiple versions of resource representations during version migration. This `versioned_resources` field is not searchable. Some attributes of the resource representations are exposed in `additional_attributes` field, so as to allow users to search on them. |

### `ResourceSelector` fields

| Field | Type | Description |
|---|---|---|
| `fullResourceName` | string | Required. The full resource name (https://cloud.google.com/asset-inventory/docs/resource-name-format) of a resource of supported resource types (https://cloud.google.com/asset-inventory/docs/supported-asset-types#analyzable_asset_types). |

### `SavedQuery` fields

| Field | Type | Description |
|---|---|---|
| `content` | QueryContent | The query content. |
| `createTime` | string (google-datetime) | Output only. The create time of this saved query. |
| `creator` | string | Output only. The account's email address who has created this saved query. |
| `description` | string | The description of this saved query. This value should be fewer than 255 characters. |
| `labels` | `map<string, string>` | Labels applied on the resource. This value should not contain more than 10 entries. The key and value of each entry must be non-empty and fewer than 64 characters. |
| `lastUpdateTime` | string (google-datetime) | Output only. The last update time of this saved query. |
| `lastUpdater` | string | Output only. The account's email address who has updated this saved query most recently. |
| `name` | string | The resource name of the saved query. The format must be: \* projects/project_number/savedQueries/saved_query_id \* folders/folder_number/savedQueries/saved_query_id \* organizations/organization_number/savedQueries/saved_query_id |

### `SearchAllIamPoliciesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | Set if there are more results than those appearing in this response; to get the next set of results, call this method again, using this value as the `page_token`. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `results` | `array<IamPolicySearchResult>` (definitions by version: [`IamPolicySearchResult` (v1)](./cloudasset-1.md#iampolicysearchresult), [`IamPolicySearchResult` (v1p1beta1)](./cloudasset-1.md#iampolicysearchresult-v1p1beta1)) | A list of IAM policies that match the search query. Related information such as the associated resource is returned along with the policy. |

### `SearchAllResourcesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | If there are more results than those appearing in this response, then `next_page_token` is included. To get the next set of results, call this method again using the value of `next_page_token` as `page_token`. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `results` | `array<ResourceSearchResult>` | A list of Resources that match the search query. It contains the resource standard metadata information. |

### `SearchAllResourcesResponse` (v1p1beta1) fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | If there are more results than those appearing in this response, then `next_page_token` is included. To get the next set of results, call this method again using the value of `next_page_token` as `page_token`. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `results` | `array<StandardResourceMetadata>` | A list of resource that match the search query. |

### `SoftwarePackage` fields

| Field | Type | Description |
|---|---|---|
| `aptPackage` | VersionedPackage | Details of an APT package. For details about the apt package manager, see https://wiki.debian.org/Apt. |
| `cosPackage` | VersionedPackage | Details of a COS package. |
| `googetPackage` | VersionedPackage | Details of a Googet package. For details about the googet package manager, see https://github.com/google/googet. |
| `qfePackage` | WindowsQuickFixEngineeringPackage | Details of a Windows Quick Fix engineering package. See https://docs.microsoft.com/en-us/windows/win32/cimwin32prov/win32-quickfixengineering for info in Windows Quick Fix Engineering. |
| `windowsApplication` | WindowsApplication | Details of Windows Application. |
| `wuaPackage` | WindowsUpdatePackage | Details of a Windows Update package. See https://docs.microsoft.com/en-us/windows/win32/api/\_wua/ for information about Windows Update. |
| `yumPackage` | VersionedPackage | Yum package info. For details about the yum package manager, see https://access.redhat.com/documentation/en-us/red_hat_enterprise_linux/6/html/deployment_guide/ch-yum. |
| `zypperPackage` | VersionedPackage | Details of a Zypper package. For details about the Zypper package manager, see https://en.opensuse.org/SDB:Zypper_manual. |
| `zypperPatch` | ZypperPatch | Details of a Zypper patch. For details about the Zypper package manager, see https://en.opensuse.org/SDB:Zypper_manual. |

### `StandardResourceMetadata` fields

| Field | Type | Description |
|---|---|---|
| `additionalAttributes` | `array<string>` | Additional searchable attributes of this resource. Informational only. The exact set of attributes is subject to change. For example: project id, DNS name etc. |
| `assetType` | string | The type of this resource. For example: "compute.googleapis.com/Disk". |
| `description` | string | One or more paragraphs of text description of this resource. Maximum length could be up to 1M bytes. |
| `displayName` | string | The display name of this resource. |
| `labels` | `map<string, string>` | Labels associated with this resource. See Labelling and grouping Google Cloud resources (https://cloud.google.com/blog/products/gcp/labelling-and-grouping-your-google-cloud-platform-resources) for more information. |
| `location` | string | Location can be "global", regional like "us-east1", or zonal like "us-west1-b". |
| `name` | string | The full resource name. For example: `//compute.googleapis.com/projects/my_project_123/zones/zone1/instances/instance1`. See Resource Names (https://cloud.google.com/apis/design/resource_names#full_resource_name) for more information. |
| `networkTags` | `array<string>` | Network tags associated with this resource. Like labels, network tags are a type of annotations used to group Google Cloud resources. See \[Labelling Google Cloud resources\](lhttps://cloud.google.com/blog/products/gcp/labelling-and-grouping-your-google-cloud-platform-resources) for more information. |
| `project` | string | The project that this resource belongs to, in the form of `projects/{project_number}`. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `TableFieldSchema` fields

| Field | Type | Description |
|---|---|---|
| `field` | string | The field name. The name must contain only letters (a-z, A-Z), numbers (0-9), or underscores (\_), and must start with a letter or underscore. The maximum length is 128 characters. |
| `fields` | `array<TableFieldSchema>` | Describes the nested schema fields if the type property is set to RECORD. |
| `mode` | string | The field mode. Possible values include NULLABLE, REQUIRED and REPEATED. The default value is NULLABLE. |
| `type` | string | The field data type. Possible values include \* STRING \* BYTES \* INTEGER \* FLOAT \* BOOLEAN \* TIMESTAMP \* DATE \* TIME \* DATETIME \* GEOGRAPHY, \* NUMERIC, \* BIGNUMERIC, \* RECORD (where RECORD indicates that the field contains a nested schema). |

### `TableSchema` fields

| Field | Type | Description |
|---|---|---|
| `fields` | `array<TableFieldSchema>` | Describes the fields in a table. |

### `Tag` fields

| Field | Type | Description |
|---|---|---|
| `tagKey` | string | TagKey namespaced name, in the format of {ORG_ID}/{TAG_KEY_SHORT_NAME}. |
| `tagKeyId` | string | TagKey ID, in the format of tagKeys/{TAG_KEY_ID}. |
| `tagValue` | string | TagValue namespaced name, in the format of {ORG_ID}/{TAG_KEY_SHORT_NAME}/{TAG_VALUE_SHORT_NAME}. |
| `tagValueId` | string | TagValue ID, in the format of tagValues/{TAG_VALUE_ID}. |

### `TemporalAsset` fields

| Field | Type | Description |
|---|---|---|
| `asset` | Asset (definition for this version: [`Asset` (v1)](./cloudasset-1.md#asset)) | An asset in Google Cloud. |
| `deleted` | boolean | Whether the asset has been deleted or not. |
| `priorAsset` | Asset (definition for this version: [`Asset` (v1)](./cloudasset-1.md#asset)) | Prior copy of the asset. Populated if prior_asset_state is PRESENT. Currently this is only set for responses in Real-Time Feed. |
| `priorAssetState` | string enum | State of prior_asset. Values: `PRIOR_ASSET_STATE_UNSPECIFIED`, `PRESENT`, `INVALID`, `DOES_NOT_EXIST`, `DELETED`. |
| `window` | TimeWindow | The time window when the asset data and state was observed. |

### `TemporalAsset` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `asset` | Asset (definition for this version: [`Asset` (v1beta1)](./cloudasset-1.md#asset-v1beta1)) | An asset in Google Cloud. |
| `deleted` | boolean | Whether the asset has been deleted or not. |
| `window` | TimeWindow | The time window when the asset data and state was observed. |

### `TimeWindow` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | End time of the time window (inclusive). If not specified, the current timestamp is used instead. |
| `startTime` | string (google-datetime) | Start time of the time window (exclusive). |

### `UpdateFeedRequest` fields

| Field | Type | Description |
|---|---|---|
| `feed` | Feed | Required. The new values of feed details. It must match an existing feed and the field `name` must be in the format of: projects/project_number/feeds/feed_id or folders/folder_number/feeds/feed_id or organizations/organization_number/feeds/feed_id. |
| `updateMask` | string (google-fieldmask) | Required. Only updates the `feed` fields indicated by this mask. The field mask must not be empty, and it must not contain fields that are immutable or only set by the server. |

### `VersionedPackage` fields

| Field | Type | Description |
|---|---|---|
| `architecture` | string | The system architecture this package is intended for. |
| `packageName` | string | The name of the package. |
| `version` | string | The version of the package. |

### `VersionedResource` fields

| Field | Type | Description |
|---|---|---|
| `assetExceptions` | `array<AssetException>` | The exceptions of a resource. |
| `resource` | `map<string, any>` | JSON representation of the resource as defined by the corresponding service providing this resource. Example: If the resource is an instance provided by Compute Engine, this field will contain the JSON representation of the instance as defined by Compute Engine: `https://cloud.google.com/compute/docs/reference/rest/v1/instances`. You can find the resource definition for each supported resource type in this table: `https://cloud.google.com/asset-inventory/docs/supported-asset-types` |
| `version` | string | API version of the resource. Example: If the resource is an instance provided by Compute Engine v1 API as defined in `https://cloud.google.com/compute/docs/reference/rest/v1/instances`, version will be "v1". |

### `WindowsApplication` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The name of the application or product. |
| `displayVersion` | string | The version of the product or application in string format. |
| `helpLink` | string | The internet address for technical support. |
| `installDate` | Date | The last time this product received service. The value of this property is replaced each time a patch is applied or removed from the product or the command-line option is used to repair the product. |
| `publisher` | string | The name of the manufacturer for the product or application. |

### `WindowsQuickFixEngineeringPackage` fields

| Field | Type | Description |
|---|---|---|
| `caption` | string | A short textual description of the QFE update. |
| `description` | string | A textual description of the QFE update. |
| `hotFixId` | string | Unique identifier associated with a particular QFE update. |
| `installTime` | string (google-datetime) | Date that the QFE update was installed. Mapped from installed_on field. |

### `WindowsUpdateCategory` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | The identifier of the windows update category. |
| `name` | string | The name of the windows update category. |

### `WindowsUpdatePackage` fields

| Field | Type | Description |
|---|---|---|
| `categories` | `array<WindowsUpdateCategory>` | The categories that are associated with this update package. |
| `description` | string | The localized description of the update package. |
| `kbArticleIds` | `array<string>` | A collection of Microsoft Knowledge Base article IDs that are associated with the update package. |
| `lastDeploymentChangeTime` | string (google-datetime) | The last published date of the update, in (UTC) date and time. |
| `moreInfoUrls` | `array<string>` | A collection of URLs that provide more information about the update package. |
| `revisionNumber` | integer (int32) | The revision number of this update package. |
| `supportUrl` | string | A hyperlink to the language-specific support information for the update. |
| `title` | string | The localized title of the update package. |
| `updateId` | string | Gets the identifier of an update package. Stays the same across revisions. |

### `ZypperPatch` fields

| Field | Type | Description |
|---|---|---|
| `category` | string | The category of the patch. |
| `patchName` | string | The name of the patch. |
| `severity` | string | The severity specified for this patch |
| `summary` | string | Any summary information provided about this patch. |

## Notes

- Generated from the Discovery document(s) v1, v1p7beta1, v1p1beta1, v1beta1 of `cloudasset` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/cloudasset.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261017) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudasset.v1.json, v1p7beta1 (revision 20261017) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudasset.v1p7beta1.json, v1p1beta1 (revision 20261017) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudasset.v1p1beta1.json, v1beta1 (revision 20261017) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudasset.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` rows of `SearchAllIamPoliciesResponse` and `SearchAllResourcesResponse` end with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery descriptions do not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Deprecated: `ResourceSearchResult.kmsKey` (v1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use the `kms_keys` field to retrieve Cloud KMS key information." "To search against the `kms_key`: \* Use a field query." "Example: `kmsKey:key` \* Use a free text query." REST JSON field name of the replacement (a separate field with its own type; see its row): `kmsKeys` (`kms_keys` in the description).
- Deprecated: `ResourceSearchResult.tagKeys` (v1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use the `tags` field instead." "To search against the `tagKeys`: \* Use a field query." "Example: - `tagKeys:"123456789/env*"` - `tagKeys="123456789/env"` - `tagKeys:"env"` \* Use a free text query."
- Deprecated: `ResourceSearchResult.tagValueIds` (v1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use the `tags` field instead." "To search against the `tagValueIds`: \* Use a field query." "Example: - `tagValueIds="tagValues/456"` \* Use a free text query."
- Deprecated: `ResourceSearchResult.tagValues` (v1) (`deprecated: true` in the Discovery document). Replacement or status stated in the description: "Use the `tags` field instead." "To search against the `tagValues`: \* Use a field query." "Example: - `tagValues:"env"` - `tagValues:"env/prod"` - `tagValues:"123456789/env/prod*"` - `tagValues="123456789/env/prod"` \* Use a free text query."
- Source: https://cloudasset.googleapis.com/$discovery/rest?version=v1, https://cloudasset.googleapis.com/$discovery/rest?version=v1p7beta1, https://cloudasset.googleapis.com/$discovery/rest?version=v1p1beta1, https://cloudasset.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
