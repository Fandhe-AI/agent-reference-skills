---
source:
  - https://containeranalysis.googleapis.com/$discovery/rest?version=v1
  - https://containeranalysis.googleapis.com/$discovery/rest?version=v1beta1
  - https://containeranalysis.googleapis.com/$discovery/rest?version=v1alpha1
---

# Container Analysis API message schemas (containeranalysis) (part 3/3)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/containeranalysis/`.

### `SecretStatus`

- The status of the secret with a timestamp.
- Version: v1 (same fields in v1beta1, v1alpha1)

### `SetIamPolicyRequest`

- Request message for `SetIamPolicy` method.
- Version: v1 (same fields in v1beta1, v1alpha1)

### `SeverityCount`

- The number of occurrences created for a specific severity.
- Version: v1alpha1

### `Signature`

- Verifiers (e.g. Kritis implementations) MUST verify signatures with respect to the trust anchors defined in policy (e.g. a Kritis policy). Typically this means that the verifier has been configured with a map from `public_key_id` to public key material (and any required parameters, e.g. signing algorithm). In particular, verification implementations MUST NOT treat the signature `public_key_id` as anything more than a key lookup hint. The `public_key_id` DOES NOT validate or authenticate a public key; it only provides a mechanism for quickly selecting a public key ALREADY CONFIGURED on the verifier through a trusted channel. Verification implementations MUST reject signatures in any of the following circumstances: \* The `public_key_id` is not recognized by the verifier. \* The public key that `public_key_id` refers to does not verify the signature with respect to the payload. The `signature` contents SHOULD NOT be "attached" (where the payload is included with the serialized `signature` bytes). Verifiers MUST ignore any "attached" payload and only verify signatures with respect to explicitly provided payload (e.g. a `payload` field on the proto message that holds this Signature, or the canonical serialization of the proto message that holds this signature).
- Version: v1 (same fields in v1beta1)

### `SigningKey`

- This defines the format used to record keys used in the software supply chain. An in-toto link is attested using one or more keys defined in the in-toto layout. An example of this is: { "key_id": "776a00e29f3559e0141b3b096f696abc6cfb0c657ab40f441132b345b0...", "key_type": "rsa", "public_key_value": "-----BEGIN PUBLIC KEY-----\nMIIBojANBgkqhkiG9w0B...", "key_scheme": "rsassa-pss-sha256" } The format for in-toto's key definition can be found in section 4.2 of the in-toto specification.
- Version: v1beta1

### `SlsaBuilder`

- Version: v1 (same fields in v1alpha1)

### `SlsaCompleteness`

- Indicates that the builder claims certain fields in this message to be complete.
- Version: v1 (same fields in v1alpha1)

### `SlsaMetadata`

- Other properties of the build.
- Version: v1 (same fields in v1alpha1)

### `SlsaProvenance`

- Version: v1 (same fields in v1alpha1)

### `SlsaProvenanceV1`

- Keep in sync with schema at https://github.com/slsa-framework/slsa/blob/main/docs/provenance/schema/v1/provenance.proto Builder renamed to ProvenanceBuilder because of Java conflicts.
- Version: v1 (same fields in v1beta1, v1alpha1)

### `SlsaProvenanceZeroTwo`

- See full explanation of fields at slsa.dev/provenance/v0.2.
- Version: v1

### `SlsaProvenanceZeroTwo` (v1alpha1)

- SlsaProvenanceZeroTwo is the slsa provenance as defined by the slsa spec. See full explanation of fields at slsa.dev/provenance/v0.2.
- Version: v1alpha1

### `SlsaRecipe`

- Steps taken to build the artifact. For a TaskRun, typically each container corresponds to one step in the recipe.
- Version: v1 (same fields in v1alpha1)

### `Source`

- Source describes the location of the source used for the build.
- Version: v1 (same fields in v1beta1)

### `Source` (v1alpha1)

- Source describes the location of the source used for the build.
- Version: v1alpha1

### `SourceContext`

- A SourceContext is a reference to a tree of files. A SourceContext together with a path point to a unique revision of a single file or directory.
- Version: v1 (same fields in v1beta1)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1beta1, v1alpha1)

### `StepResult`

- StepResult is the declaration of a result for a build step.
- Version: v1 (same fields in v1beta1, v1alpha1)

### `StorageSource`

- StorageSource describes the location of the source in an archive file in Google Cloud Storage.
- Version: v1alpha1

### `Subject`

- Version: v1 (same fields in v1beta1, v1alpha1)

### `TestIamPermissionsRequest`

- Request message for `TestIamPermissions` method.
- Version: v1 (same fields in v1beta1, v1alpha1)

### `TestIamPermissionsResponse`

- Response message for `TestIamPermissions` method.
- Version: v1 (same fields in v1beta1, v1alpha1)

### `TimeSpan`

- Start and end times for a build execution phase. Next ID: 3
- Version: v1 (same fields in v1beta1, v1alpha1)

### `TokenUsage`

- Token usage associated with an AI scan.
- Version: v1 (same fields in v1beta1, v1alpha1)

### `URI`

- An URI message.
- Version: v1alpha1

### `UpdateOperationRequest`

- Request for updating an existing operation
- Version: v1alpha1

### `UpgradeDistribution`

- The Upgrade Distribution represents metadata about the Upgrade for each operating system (CPE). Some distributions have additional metadata around updates, classifying them into various categories and severities.
- Version: v1 (same fields in v1alpha1)

### `UpgradeNote`

- An Upgrade Note represents a potential upgrade of a package to a given version. For each package version combination (i.e. bash 4.0, bash 4.1, bash 4.1.2), there will be an Upgrade Note. For Windows, windows_update field represents the information related to the update.
- Version: v1

### `UpgradeNote` (v1alpha1)

- An Upgrade Note represents a potential upgrade of a package to a given version. For each package version combination (i.e. bash 4.0, bash 4.1, bash 4.1.2), there will be a Upgrade Note.
- Version: v1alpha1

### `UpgradeOccurrence`

- An Upgrade Occurrence represents that a specific resource_url could install a specific upgrade. This presence is supplied via local sources (i.e. it is present in the mirror and the running system has noticed its availability). For Windows, both distribution and windows_update contain information for the Windows update.
- Version: v1

### `UpgradeOccurrence` (v1alpha1)

- An Upgrade Occurrence represents that a specific resource_url could install a specific upgrade. This presence is supplied via local sources (i.e. it is present in the mirror and the running system has noticed its availability).
- Version: v1alpha1

### `Version`

- Version contains structured information about the version of a package.
- Version: v1

### `Version` (v1alpha1)

- Version contains structured information about the version of the package. For a discussion of this in Debian/Ubuntu: http://serverfault.com/questions/604541/debian-packages-version-convention For a discussion of this in Redhat/Fedora/Centos: http://blog.jasonantman.com/2014/07/how-yum-and-rpm-compare-versions/
- Version: v1alpha1

### `Version` (v1beta1)

- Version contains structured information about the version of a package.
- Version: v1beta1

### `VexAssessment`

- VexAssessment provides all publisher provided Vex information that is related to this vulnerability.
- Version: v1 (same fields in v1beta1)

### `VexAssessment` (v1alpha1)

- VexAssessment provides all publisher provided Vex information that is related to this vulnerability.
- Version: v1alpha1

### `Volume`

- Volume describes a Docker container volume which is mounted into build steps in order to persist files across build step execution. Next ID: 3
- Version: v1 (same fields in v1beta1, v1alpha1)

### `Vulnerability`

- Vulnerability provides metadata about a security vulnerability in a Note.
- Version: v1beta1

### `VulnerabilityAssessmentNote`

- A single VulnerabilityAssessmentNote represents one particular product's vulnerability assessment for one CVE.
- Version: v1 (same fields in v1beta1, v1alpha1)

### `VulnerabilityAttestation`

- The status of a vulnerability attestation generation.
- Version: v1alpha1

### `VulnerabilityDetails`

- Used by Occurrence to point to where the vulnerability exists and how to fix it.
- Version: v1alpha1

### `VulnerabilityLocation`

- The location of the vulnerability.
- Version: v1beta1

### `VulnerabilityLocation` (v1alpha1)

- The location of the vulnerability
- Version: v1alpha1

### `VulnerabilityNote`

- A security vulnerability that can be found in resources.
- Version: v1

### `VulnerabilityOccurrence`

- An occurrence of a severity vulnerability on a resource.
- Version: v1

### `VulnerabilityOccurrencesSummary`

- A summary of how many vulnerability occurrences there are per resource and severity type.
- Version: v1 (same fields in v1beta1)

### `VulnerabilityType`

- VulnerabilityType provides metadata about a security vulnerability.
- Version: v1alpha1

### `WindowsDetail`

- Version: v1 (same fields in v1beta1)

### `WindowsUpdate`

- Windows Update represents the metadata about the update for the Windows operating system. The fields in this message come from the Windows Update API documented at https://docs.microsoft.com/en-us/windows/win32/api/wuapi/nn-wuapi-iupdate.
- Version: v1

### `WorkspacePolicyResult`

- Result of Workspace Policy scan.
- Version: v1 (same fields in v1beta1)

### `WorkspacePolicyResult` (v1alpha1)

- Result of Workspace Policy scan.
- Version: v1alpha1

### Shape of `SecretStatus`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "message": "string",
  "status": "string enum",
  "updateTime": "string (google-datetime)"
}
```

### Example `SecretStatus` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "message": "",
  "status": "UNKNOWN",
  "updateTime": "2026-01-01T00:00:00Z"
}
```

## Options / Props

### `SecretStatus` fields

| Field | Type | Description |
|---|---|---|
| `message` | string | Optional. Optional message about the status code. |
| `status` | string enum | Optional. The status of the secret. Values: `STATUS_UNSPECIFIED`, `UNKNOWN`, `VALID`, `INVALID`. |
| `updateTime` | string (google-datetime) | Optional. The time the secret status was last updated. |

### `SetIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `policy` | Policy | REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them. |

### `SeverityCount` fields

| Field | Type | Description |
|---|---|---|
| `count` | string (int64) | The number of occurrences with the severity. |
| `severity` | string enum | The severity of the occurrences. Values: `SEVERITY_UNSPECIFIED`, `MINIMAL`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`. |

### `Signature` fields

| Field | Type | Description |
|---|---|---|
| `publicKeyId` | string | The identifier for the public key that verifies this signature. \* The `public_key_id` is required. \* The `public_key_id` SHOULD be an RFC3986 conformant URI. \* When possible, the `public_key_id` SHOULD be an immutable reference, such as a cryptographic digest. Examples of valid `public_key_id`s: OpenPGP V4 public key fingerprint: \* "openpgp4fpr:74FAF3B861BDA0870C7B6DEF607E48D2A663AEEA" See https://www.iana.org/assignments/uri-schemes/prov/openpgp4fpr for more details on this scheme. RFC6920 digest-named SubjectPublicKeyInfo (digest of the DER serialization): \* "ni:///sha-256;cD9o9Cq6LG3jD0iKXqEi_vdjJGecm_iXkbqVoScViaU" \* "nih:///sha-256;703f68f42aba2c6de30f488a5ea122fef76324679c9bf89791ba95a1271589a5" |
| `signature` | string (byte) | The content of the signature, an opaque bytestring. The payload that this signature verifies MUST be unambiguously provided with the Signature during verification. A wrapper message might provide the payload explicitly. Alternatively, a message might have a canonical serialization that can always be unambiguously computed to derive the payload. |

### `SigningKey` fields

| Field | Type | Description |
|---|---|---|
| `keyId` | string | key_id is an identifier for the signing key. |
| `keyScheme` | string | This field contains the corresponding signature scheme. Eg: "rsassa-pss-sha256". |
| `keyType` | string | This field identifies the specific signing method. Eg: "rsa", "ed25519", and "ecdsa". |
| `publicKeyValue` | string | This field contains the actual public key. |

### `SlsaBuilder` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | — |

### `SlsaCompleteness` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | boolean | If true, the builder claims that recipe.arguments is complete, meaning that all external inputs are properly captured in the recipe. |
| `environment` | boolean | If true, the builder claims that recipe.environment is claimed to be complete. |
| `materials` | boolean | If true, the builder claims that materials are complete, usually through some controls to prevent network access. Sometimes called "hermetic". |

### `SlsaMetadata` fields

| Field | Type | Description |
|---|---|---|
| `buildFinishedOn` | string (google-datetime) | The timestamp of when the build completed. |
| `buildInvocationId` | string | Identifies the particular build invocation, which can be useful for finding associated logs or other ad-hoc analysis. The value SHOULD be globally unique, per in-toto Provenance spec. |
| `buildStartedOn` | string (google-datetime) | The timestamp of when the build started. |
| `completeness` | SlsaCompleteness | Indicates that the builder claims certain fields in this message to be complete. |
| `reproducible` | boolean | If true, the builder claims that running the recipe on materials will produce bit-for-bit identical output. |

### `SlsaProvenance` fields

| Field | Type | Description |
|---|---|---|
| `builder` | SlsaBuilder | required |
| `materials` | `array<Material>` | The collection of artifacts that influenced the build including sources, dependencies, build tools, base images, and so on. This is considered to be incomplete unless metadata.completeness.materials is true. Unset or null is equivalent to empty. |
| `metadata` | SlsaMetadata | — |
| `recipe` | SlsaRecipe | Identifies the configuration used for the build. When combined with materials, this SHOULD fully describe the build, such that re-running this recipe results in bit-for-bit identical output (if the build is reproducible). required |

### `SlsaProvenanceV1` fields

| Field | Type | Description |
|---|---|---|
| `buildDefinition` | BuildDefinition | — |
| `runDetails` | RunDetails | — |

### `SlsaProvenanceZeroTwo` fields

| Field | Type | Description |
|---|---|---|
| `buildConfig` | `map<string, any>` | — |
| `buildType` | string | — |
| `builder` | GrafeasV1SlsaProvenanceZeroTwoSlsaBuilder | — |
| `invocation` | GrafeasV1SlsaProvenanceZeroTwoSlsaInvocation | — |
| `materials` | `array<GrafeasV1SlsaProvenanceZeroTwoSlsaMaterial>` | — |
| `metadata` | GrafeasV1SlsaProvenanceZeroTwoSlsaMetadata | — |

### `SlsaProvenanceZeroTwo` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `buildConfig` | `map<string, any>` | Lists the steps in the build. |
| `buildType` | string | URI indicating what type of build was performed. |
| `builder` | GoogleDevtoolsContaineranalysisV1alpha1SlsaProvenanceZeroTwoSlsaBuilder | Identifies the entity that executed the recipe, which is trusted to have correctly performed the operation and populated this provenance. |
| `invocation` | GoogleDevtoolsContaineranalysisV1alpha1SlsaProvenanceZeroTwoSlsaInvocation | Identifies the event that kicked off the build. |
| `materials` | `array<GoogleDevtoolsContaineranalysisV1alpha1SlsaProvenanceZeroTwoSlsaMaterial>` | The collection of artifacts that influenced the build including sources, dependencies, build tools, base images, and so on. |
| `metadata` | GoogleDevtoolsContaineranalysisV1alpha1SlsaProvenanceZeroTwoSlsaMetadata | Other properties of the build. |

### `SlsaRecipe` fields

| Field | Type | Description |
|---|---|---|
| `arguments` | `map<string, any>` | Collection of all external inputs that influenced the build on top of recipe.definedInMaterial and recipe.entryPoint. For example, if the recipe type were "make", then this might be the flags passed to make aside from the target, which is captured in recipe.entryPoint. Depending on the recipe Type, the structure may be different. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `definedInMaterial` | string (int64) | Index in materials containing the recipe steps that are not implied by recipe.type. For example, if the recipe type were "make", then this would point to the source containing the Makefile, not the make program itself. Set to -1 if the recipe doesn't come from a material, as zero is default unset value for int64. |
| `entryPoint` | string | String identifying the entry point into the build. This is often a path to a configuration file and/or a target label within that file. The syntax and meaning are defined by recipe.type. For example, if the recipe type were "make", then this would reference the directory in which to run make as well as which target to use. |
| `environment` | `map<string, any>` | Any other builder-controlled inputs necessary for correctly evaluating the recipe. Usually only needed for reproducing the build but not evaluated as part of policy. Depending on the recipe Type, the structure may be different. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `type` | string | URI indicating what type of recipe was performed. It determines the meaning of recipe.entryPoint, recipe.arguments, recipe.environment, and materials. |

### `Source` fields

| Field | Type | Description |
|---|---|---|
| `additionalContexts` | `array<SourceContext>` | If provided, some of the source code used for the build may be found in these locations, in the case where the source repository had multiple remotes or submodules. This list will not include the context specified in the context field. |
| `artifactStorageSourceUri` | string | If provided, the input binary artifacts for the build came from this location. |
| `context` | SourceContext | If provided, the source code used for the build came from this location. |
| `fileHashes` | `map<string, FileHashes>` | Hash(es) of the build source, which can be used to verify that the original source integrity was maintained in the build. The keys to this map are file paths used as build source and the values contain the hash values for those files. If the build source came in a single package such as a gzipped tarfile (.tar.gz), the FileHash will be for the single path to that file. |

### `Source` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `additionalContexts` | `array<GoogleDevtoolsContaineranalysisV1alpha1SourceContext>` | If provided, some of the source code used for the build may be found in these locations, in the case where the source repository had multiple remotes or submodules. This list will not include the context specified in the context field. |
| `artifactStorageSource` | StorageSource | If provided, the input binary artifacts for the build came from this location. |
| `context` | GoogleDevtoolsContaineranalysisV1alpha1SourceContext | If provided, the source code used for the build came from this location. |
| `fileHashes` | `map<string, FileHashes>` | Hash(es) of the build source, which can be used to verify that the original source integrity was maintained in the build. The keys to this map are file paths used as build source and the values contain the hash values for those files. If the build source came in a single package such as a gzipped tarfile (.tar.gz), the FileHash will be for the single path to that file. |
| `repoSource` | RepoSource | If provided, get source from this location in a Cloud Repo. Deprecated (`deprecated: true` in the Discovery document; see Notes). |
| `storageSource` | StorageSource | If provided, get the source from this location in Google Cloud Storage. Deprecated (`deprecated: true` in the Discovery document; see Notes). |

### `SourceContext` fields

| Field | Type | Description |
|---|---|---|
| `cloudRepo` | CloudRepoSourceContext | A SourceContext referring to a revision in a Google Cloud Source Repo. |
| `gerrit` | GerritSourceContext | A SourceContext referring to a Gerrit project. |
| `git` | GitSourceContext | A SourceContext referring to any third party Git repo (e.g., GitHub). |
| `labels` | `map<string, string>` | Labels with user defined metadata. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `StepResult` fields

| Field | Type | Description |
|---|---|---|
| `attestationContentName` | string | — |
| `attestationType` | string | — |
| `name` | string | — |

### `StorageSource` fields

| Field | Type | Description |
|---|---|---|
| `bucket` | string | Google Cloud Storage bucket containing source (see Bucket Name Requirements (https://cloud.google.com/storage/docs/bucket-naming#requirements)). |
| `generation` | string (int64) | Google Cloud Storage generation for the object. |
| `object` | string | Google Cloud Storage object containing source. |

### `Subject` fields

| Field | Type | Description |
|---|---|---|
| `digest` | `map<string, string>` | `"": ""` Algorithms can be e.g. sha256, sha512 See https://github.com/in-toto/attestation/blob/main/spec/field_types.md#DigestSet |
| `name` | string | — |

### `TestIamPermissionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `TestIamPermissionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | A subset of `TestIamPermissionsRequest.permissions` that the caller is allowed (request type name corrected; see Notes). |

### `TimeSpan` fields

| Field | Type | Description |
|---|---|---|
| `endTime` | string (google-datetime) | End of time span. |
| `startTime` | string (google-datetime) | Start of time span. |

### `TokenUsage` fields

| Field | Type | Description |
|---|---|---|
| `cacheCount` | string (int64) | Cache matched tokens for implicit cache. |
| `candidateCount` | string (int64) | Tokens in the model response. |
| `promptCount` | string (int64) | Tokens in the user request. |
| `thinkingCount` | string (int64) | Tokens in the thinking output. |
| `toolUsePromptCount` | string (int64) | Prompt tokens for using tools. |

### `URI` fields

| Field | Type | Description |
|---|---|---|
| `label` | string | A label for the URI. |
| `uri` | string | The unique resource identifier. |

### `UpdateOperationRequest` fields

| Field | Type | Description |
|---|---|---|
| `operation` | Operation | The operation to create. |
| `updateMask` | string (google-fieldmask) | The fields to update. |

### `UpgradeDistribution` fields

| Field | Type | Description |
|---|---|---|
| `classification` | string | The operating system classification of this Upgrade, as specified by the upstream operating system upgrade feed. For Windows the classification is one of the category_ids listed at https://docs.microsoft.com/en-us/previous-versions/windows/desktop/ff357803(v=vs.85) |
| `cpeUri` | string | Required - The specific operating system this metadata applies to. See https://cpe.mitre.org/specification/. |
| `cve` | `array<string>` | The cve tied to this Upgrade. |
| `severity` | string | The severity as specified by the upstream operating system. |

### `UpgradeNote` fields

| Field | Type | Description |
|---|---|---|
| `distributions` | `array<UpgradeDistribution>` | Metadata about the upgrade for each specific operating system. |
| `package` | string | Required for non-Windows OS. The package this Upgrade is for. |
| `version` | Version (definition for this version: [`Version` (v1)](#version)) | Required for non-Windows OS. The version of the package in machine + human readable form. |
| `windowsUpdate` | WindowsUpdate | Required for Windows OS. Represents the metadata about the Windows update. |

### `UpgradeNote` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `distributions` | `array<UpgradeDistribution>` | Metadata about the upgrade for each specific operating system. |
| `package` | string | Required - The package this Upgrade is for. |
| `version` | Version (definition for this version: [`Version` (v1alpha1)](#version-v1alpha1)) | Required - The version of the package in machine + human readable form. |

### `UpgradeOccurrence` fields

| Field | Type | Description |
|---|---|---|
| `distribution` | UpgradeDistribution | Metadata about the upgrade for available for the specific operating system for the resource_url. This allows efficient filtering, as well as making it easier to use the occurrence. |
| `package` | string | Required for non-Windows OS. The package this Upgrade is for. |
| `parsedVersion` | Version (definition for this version: [`Version` (v1)](#version)) | Required for non-Windows OS. The version of the package in a machine + human readable form. |
| `windowsUpdate` | WindowsUpdate | Required for Windows OS. Represents the metadata about the Windows update. |

### `UpgradeOccurrence` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `distribution` | UpgradeDistribution | Metadata about the upgrade for available for the specific operating system for the resource_url. This allows efficient filtering, as well as making it easier to use the occurrence. |
| `package` | string | Required - The package this Upgrade is for. |
| `parsedVersion` | Version (definition for this version: [`Version` (v1alpha1)](#version-v1alpha1)) | Required - The version of the package in a machine + human readable form. |

### `Version` fields

| Field | Type | Description |
|---|---|---|
| `epoch` | integer (int32) | Used to correct mistakes in the version numbering scheme. |
| `fullName` | string | Human readable version string. This string is of the form :- and is only set when kind is NORMAL. |
| `inclusive` | boolean | Whether this version is specifying part of an inclusive range. Grafeas does not have the capability to specify version ranges; instead we have fields that specify start version and end versions. At times this is insufficient - we also need to specify whether the version is included in the range or is excluded from the range. This boolean is expected to be set to true when the version is included in a range. |
| `kind` | string enum | Required. Distinguishes between sentinel MIN/MAX versions and normal versions. Values: `VERSION_KIND_UNSPECIFIED`, `NORMAL`, `MINIMUM`, `MAXIMUM`. |
| `name` | string | Required only when version kind is NORMAL. The main part of the version name. |
| `revision` | string | The iteration of the package build from the above version. |

### `Version` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `epoch` | integer (int32) | Used to correct mistakes in the version numbering scheme. |
| `inclusive` | boolean | Whether this version is vulnerable, when defining the version bounds. For example, if the minimum version is 2.0, inclusive=true would say 2.0 is vulnerable, while inclusive=false would say it's not |
| `kind` | string enum | Distinguish between sentinel MIN/MAX versions and normal versions. If kind is not NORMAL, then the other fields are ignored. Values: `NORMAL`, `MINIMUM`, `MAXIMUM`. |
| `name` | string | The main part of the version name. |
| `revision` | string | The iteration of the package build from the above version. |

### `Version` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `epoch` | integer (int32) | Used to correct mistakes in the version numbering scheme. |
| `inclusive` | boolean | Whether this version is specifying part of an inclusive range. Grafeas does not have the capability to specify version ranges; instead we have fields that specify start version and end versions. At times this is insufficient - we also need to specify whether the version is included in the range or is excluded from the range. This boolean is expected to be set to true when the version is included in a range. |
| `kind` | string enum | Required. Distinguishes between sentinel MIN/MAX versions and normal versions. Values: `VERSION_KIND_UNSPECIFIED`, `NORMAL`, `MINIMUM`, `MAXIMUM`. |
| `name` | string | Required only when version kind is NORMAL. The main part of the version name. |
| `revision` | string | The iteration of the package build from the above version. |

### `VexAssessment` fields

| Field | Type | Description |
|---|---|---|
| `cve` | string | Holds the MITRE standard Common Vulnerabilities and Exposures (CVE) tracking number for the vulnerability. Deprecated: Use vulnerability_id instead to denote CVEs. REST JSON field name of the replacement (a separate field with its own type; see its row): `vulnerabilityId` (`vulnerability_id` in the description). |
| `impacts` | `array<string>` | Contains information about the impact of this vulnerability, this will change with time. |
| `justification` | Justification | Justification provides the justification when the state of the assessment if NOT_AFFECTED. |
| `noteName` | string | The VulnerabilityAssessment note from which this VexAssessment was generated. This will be of the form: `projects/[PROJECT_ID]/notes/[NOTE_ID]`. |
| `relatedUris` | `array<RelatedUrl>` | Holds a list of references associated with this vulnerability item and assessment. |
| `remediations` | `array<Remediation>` (definition for this version: [`Remediation` (v1, v1beta1)](./containeranalysis-2.md#remediation)) | Specifies details on how to handle (and presumably, fix) a vulnerability. |
| `state` | string enum | Provides the state of this Vulnerability assessment. Values: `STATE_UNSPECIFIED`, `AFFECTED`, `NOT_AFFECTED`, `FIXED`, `UNDER_INVESTIGATION`. |
| `vulnerabilityId` | string | The vulnerability identifier for this Assessment. Will hold one of common identifiers e.g. CVE, GHSA etc. |

### `VexAssessment` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `cve` | string | Holds the MITRE standard Common Vulnerabilities and Exposures (CVE) tracking number for the vulnerability. |
| `impacts` | `array<string>` | Contains information about the impact of this vulnerability, this will change with time. |
| `justification` | Justification | Justification provides the justification when the state of the assessment if NOT_AFFECTED. |
| `noteName` | string | The VulnerabilityAssessment note from which this VexAssessment was generated. This will be of the form: `projects/[PROJECT_ID]/notes/[NOTE_ID]`. |
| `relatedUris` | `array<URI>` | Holds a list of references associated with this vulnerability item and assessment. These uris have additional information about the vulnerability and the assessment itself. E.g. Link to a document which details how this assessment concluded the state of this vulnerability. |
| `remediations` | `array<Remediation>` (definition for this version: [`Remediation` (v1alpha1)](./containeranalysis-2.md#remediation-v1alpha1)) | Specifies details on how to handle (and presumably, fix) a vulnerability. |
| `state` | string enum | Provides the state of this Vulnerability assessment. Values: `STATE_UNSPECIFIED`, `AFFECTED`, `NOT_AFFECTED`, `FIXED`, `UNDER_INVESTIGATION`. |
| `vulnerabilityId` | string | The vulnerability identifier for this Assessment. Will hold one of common identifiers e.g. CVE, GHSA etc. |

### `Volume` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Name of the volume to mount. Volume names must be unique per build step and must be valid names for Docker volumes. Each named volume must be used by at least two build steps. |
| `path` | string | Path at which to mount the volume. Paths must be absolute and cannot conflict with other volume paths on the same build step or with certain reserved volume paths. |

### `Vulnerability` fields

| Field | Type | Description |
|---|---|---|
| `advisoryPublishTime` | string (google-datetime) | The time this advisory was published by the source. |
| `cvssScore` | number (float) | The CVSS score for this vulnerability. |
| `cvssV2` | CVSS | The full description of the CVSS for version 2. |
| `cvssV3` | CVSSv3 | The full description of the CVSS for version 3. |
| `cvssV4` | CVSS | The full description of the CVSS for version 4. |
| `cvssVersion` | string enum | CVSS version used to populate cvss_score and severity. Values: `CVSS_VERSION_UNSPECIFIED`, `CVSS_VERSION_2`, `CVSS_VERSION_3`, `CVSS_VERSION_4`. |
| `cwe` | `array<string>` | A list of CWE for this vulnerability. For details, see: https://cwe.mitre.org/index.html |
| `details` | `array<Detail>` (definition for this version: [`Detail` (v1beta1)](./containeranalysis-1.md#detail-v1beta1)) | All information about the package to specifically identify this vulnerability. One entry per (version range and cpe_uri) the package vulnerability has manifested in. |
| `severity` | string enum | Note provider assigned impact of the vulnerability. Values: `SEVERITY_UNSPECIFIED`, `MINIMAL`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`. |
| `sourceUpdateTime` | string (google-datetime) | The time this information was last changed at the source. This is an upstream timestamp from the underlying information source - e.g. Ubuntu security tracker. |
| `windowsDetails` | `array<WindowsDetail>` | Windows details get their own format because the information format and model don't match a normal detail. Specifically Windows updates are done as patches, thus Windows vulnerabilities really are a missing package, rather than a package being at an incorrect version. |

### `VulnerabilityAssessmentNote` fields

| Field | Type | Description |
|---|---|---|
| `assessment` | Assessment (definitions by version: [`Assessment` (v1, v1beta1)](./containeranalysis-1.md#assessment), [`Assessment` (v1alpha1)](./containeranalysis-1.md#assessment-v1alpha1)) | Represents a vulnerability assessment for the product. |
| `languageCode` | string | Identifies the language used by this document, corresponding to IETF BCP 47 / RFC 5646. |
| `longDescription` | string | A detailed description of this Vex. |
| `product` | Product (definitions by version: [`Product` (v1, v1beta1)](./containeranalysis-2.md#product), [`Product` (v1alpha1)](./containeranalysis-2.md#product-v1alpha1)) | The product affected by this vex. |
| `publisher` | Publisher | Publisher details of this Note. |
| `shortDescription` | string | A one sentence description of this Vex. |
| `title` | string | The title of the note. E.g. `Vex-Debian-11.4` |

### `VulnerabilityAttestation` fields

| Field | Type | Description |
|---|---|---|
| `error` | string | Output only. If failure, the error reason for why the attestation generation failed. |
| `lastAttemptTime` | string (google-datetime) | Output only. The last time we attempted to generate an attestation. |
| `state` | string enum | Output only. The success/failure state of the latest attestation attempt. Values: `VULNERABILITY_ATTESTATION_STATE_UNSPECIFIED`, `SUCCESS`, `FAILURE`. |

### `VulnerabilityDetails` fields

| Field | Type | Description |
|---|---|---|
| `cvssScore` | number (float) | Output only. The CVSS score of this vulnerability. CVSS score is on a scale of 0-10 where 0 indicates low severity and 10 indicates high severity. |
| `cvssV2` | CVSS | The CVSS v2 score of this vulnerability. |
| `cvssV3` | CVSS | The CVSS v3 score of this vulnerability. |
| `cvssV4` | CVSS | Optional. The CVSS v4 score of this vulnerability. |
| `cvssVersion` | string enum | Output only. CVSS version used to populate cvss_score and severity. Values: `CVSS_VERSION_UNSPECIFIED`, `CVSS_VERSION_2`, `CVSS_VERSION_3`, `CVSS_VERSION_4`. |
| `effectiveSeverity` | string enum | The distro assigned severity for this vulnerability when that is available and note provider assigned severity when distro has not yet assigned a severity for this vulnerability. When there are multiple package issues for this vulnerability, they can have different effective severities because some might come from the distro and some might come from installed language packs (e.g. Maven JARs or Go binaries). For this reason, it is advised to use the effective severity on the PackageIssue level, as this field may eventually be deprecated. In the case where multiple PackageIssues have different effective severities, the one set here will be the highest severity of any of the PackageIssues. Values: `SEVERITY_UNSPECIFIED`, `MINIMAL`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`. |
| `extraDetails` | string | Occurrence-specific extra details about the vulnerability. |
| `packageIssue` | `array<PackageIssue>` (definition for this version: [`PackageIssue` (v1beta1, v1alpha1)](./containeranalysis-2.md#packageissue-v1beta1)) | The set of affected locations and their fixes (if available) within the associated resource. |
| `risk` | Risk | Risk information about the vulnerability, such as CISA, EPSS, etc. |
| `severity` | string enum | Output only. The note provider assigned Severity of the vulnerability. Values: `SEVERITY_UNSPECIFIED`, `MINIMAL`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`. |
| `type` | string | The type of package; whether native or non native(ruby gems, node.js packages etc). This may be deprecated in the future because we can have multiple PackageIssues with different package types. |
| `vexAssessment` | VexAssessment (definition for this version: [`VexAssessment` (v1alpha1)](#vexassessment-v1alpha1)) | VexAssessment provides all publisher provided Vex information that is related to this vulnerability for this resource. |

### `VulnerabilityLocation` fields

| Field | Type | Description |
|---|---|---|
| `cpeUri` | string | Required. The CPE URI in cpe format (https://cpe.mitre.org/specification/) format. Examples include distro or storage location for vulnerable jar. |
| `package` | string | Required. The package being described. |
| `version` | Version (definition for this version: [`Version` (v1beta1)](#version-v1beta1)) | Required. The version of the package being described. |

### `VulnerabilityLocation` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `cpeUri` | string | The cpe_uri in cpe format (https://cpe.mitre.org/specification/) format. Examples include distro or storage location for vulnerable jar. This field can be used as a filter in list requests. |
| `fileLocation` | `array<FileLocation>` (definition for this version: [`FileLocation` (v1alpha1)](./containeranalysis-2.md#filelocation-v1alpha1)) | The file location at which this package was found. |
| `package` | string | The package being described. |
| `version` | Version (definition for this version: [`Version` (v1alpha1)](#version-v1alpha1)) | The version of the package being described. This field can be used as a filter in list requests. |

### `VulnerabilityNote` fields

| Field | Type | Description |
|---|---|---|
| `advisoryPublishTime` | string (google-datetime) | The time this advisory was published by the source. |
| `cvssScore` | number (float) | The CVSS score of this vulnerability. CVSS score is on a scale of 0 - 10 where 0 indicates low severity and 10 indicates high severity. |
| `cvssV2` | CVSS | The full description of the v2 CVSS for this vulnerability. |
| `cvssV3` | CVSSv3 | The full description of the CVSSv3 for this vulnerability. |
| `cvssV4` | CVSS | The full description of the v4 CVSS for this vulnerability. |
| `cvssVersion` | string enum | CVSS version used to populate cvss_score and severity. Values: `CVSS_VERSION_UNSPECIFIED`, `CVSS_VERSION_2`, `CVSS_VERSION_3`, `CVSS_VERSION_4`. |
| `details` | `array<Detail>` (definition for this version: [`Detail` (v1)](./containeranalysis-1.md#detail)) | Details of all known distros and packages affected by this vulnerability. |
| `severity` | string enum | The note provider assigned severity of this vulnerability. Values: `SEVERITY_UNSPECIFIED`, `MINIMAL`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`. |
| `sourceUpdateTime` | string (google-datetime) | The time this information was last changed at the source. This is an upstream timestamp from the underlying information source - e.g. Ubuntu security tracker. |
| `windowsDetails` | `array<WindowsDetail>` | Windows details get their own format because the information format and model don't match a normal detail. Specifically Windows updates are done as patches, thus Windows vulnerabilities really are a missing package, rather than a package being at an incorrect version. |

### `VulnerabilityOccurrence` fields

| Field | Type | Description |
|---|---|---|
| `cvssScore` | number (float) | Output only. The CVSS score of this vulnerability. CVSS score is on a scale of 0 - 10 where 0 indicates low severity and 10 indicates high severity. |
| `cvssV2` | CVSS | The cvss v2 score for the vulnerability. |
| `cvssV4` | CVSS | The cvss v4 score for the vulnerability. |
| `cvssVersion` | string enum | Output only. CVSS version used to populate cvss_score and severity. Values: `CVSS_VERSION_UNSPECIFIED`, `CVSS_VERSION_2`, `CVSS_VERSION_3`, `CVSS_VERSION_4`. |
| `cvssv3` | CVSS | The cvss v3 score for the vulnerability. |
| `effectiveSeverity` | string enum | The distro assigned severity for this vulnerability when it is available, otherwise this is the note provider assigned severity. When there are multiple PackageIssues for this vulnerability, they can have different effective severities because some might be provided by the distro while others are provided by the language ecosystem for a language pack. For this reason, it is advised to use the effective severity on the PackageIssue level. In the case where multiple PackageIssues have differing effective severities, this field should be the highest severity for any of the PackageIssues. Values: `SEVERITY_UNSPECIFIED`, `MINIMAL`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`. |
| `extraDetails` | string | Occurrence-specific extra details about the vulnerability. |
| `fixAvailable` | boolean | Output only. Whether at least one of the affected packages has a fix available. |
| `longDescription` | string | Output only. A detailed description of this vulnerability. |
| `packageIssue` | `array<PackageIssue>` (definition for this version: [`PackageIssue` (v1)](./containeranalysis-2.md#packageissue)) | Required. The set of affected locations and their fixes (if available) within the associated resource. |
| `relatedUrls` | `array<RelatedUrl>` | Output only. URLs related to this vulnerability. |
| `risk` | Risk | Risk information about the vulnerability, such as CISA, EPSS, etc. |
| `severity` | string enum | Output only. The note provider assigned severity of this vulnerability. Values: `SEVERITY_UNSPECIFIED`, `MINIMAL`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`. |
| `shortDescription` | string | Output only. A one sentence description of this vulnerability. |
| `type` | string | The type of package; whether native or non native (e.g., ruby gems, node.js packages, etc.). |
| `vexAssessment` | VexAssessment (definition for this version: [`VexAssessment` (v1, v1beta1)](#vexassessment)) | — |

### `VulnerabilityOccurrencesSummary` fields

| Field | Type | Description |
|---|---|---|
| `counts` | `array<FixableTotalByDigest>` (definitions by version: [`FixableTotalByDigest` (v1)](./containeranalysis-2.md#fixabletotalbydigest), [`FixableTotalByDigest` (v1beta1)](./containeranalysis-2.md#fixabletotalbydigest-v1beta1)) | A listing by resource of the number of fixable and total vulnerabilities. |
| `unreachable` | `array<string>` | Unordered list. Unreachable regions. Populated for requests from the global region when `return_partial_success` is set. Format: `projects/[PROJECT_ID]/locations/[LOCATION]` |

### `VulnerabilityType` fields

| Field | Type | Description |
|---|---|---|
| `advisoryPublishTime` | string (google-datetime) | Time this advisory was published by the source. |
| `cvssScore` | number (float) | The CVSS score for this Vulnerability. |
| `cvssV2` | CVSS | The full description of the CVSS for version 2. |
| `cvssV4` | CVSS | Optional. The full description of the CVSS for version 4. |
| `cvssVersion` | string enum | CVSS version used to populate cvss_score and severity. Values: `CVSS_VERSION_UNSPECIFIED`, `CVSS_VERSION_2`, `CVSS_VERSION_3`, `CVSS_VERSION_4`. |
| `cwe` | `array<string>` | A list of CWE for this vulnerability. For details, see: https://cwe.mitre.org/index.html |
| `details` | `array<Detail>` (definition for this version: [`Detail` (v1alpha1)](./containeranalysis-1.md#detail-v1alpha1)) | All information about the package to specifically identify this vulnerability. One entry per (version range and cpe_uri) the package vulnerability has manifested in. |
| `severity` | string enum | Note provider assigned impact of the vulnerability Values: `SEVERITY_UNSPECIFIED`, `MINIMAL`, `LOW`, `MEDIUM`, `HIGH`, `CRITICAL`. |

### `WindowsDetail` fields

| Field | Type | Description |
|---|---|---|
| `cpeUri` | string | Required. The CPE URI (https://cpe.mitre.org/specification/) this vulnerability affects. |
| `description` | string | The description of this vulnerability. |
| `fixingKbs` | `array<KnowledgeBase>` | Required. The names of the KBs which have hotfixes to mitigate this vulnerability. Note that there may be multiple hotfixes (and thus multiple KBs) that mitigate a given vulnerability. Currently any listed KBs presence is considered a fix. |
| `name` | string | Required. The name of this vulnerability. |

### `WindowsUpdate` fields

| Field | Type | Description |
|---|---|---|
| `categories` | `array<Category>` | The list of categories to which the update belongs. |
| `description` | string | The localized description of the update. |
| `identity` | Identity | Required - The unique identifier for the update. |
| `kbArticleIds` | `array<string>` | The Microsoft Knowledge Base article IDs that are associated with the update. |
| `lastPublishedTimestamp` | string (google-datetime) | The last published timestamp of the update. |
| `supportUrl` | string | The hyperlink to the support information for the update. |
| `title` | string | The localized title of the update. |

### `WorkspacePolicyResult` fields

| Field | Type | Description |
|---|---|---|
| `scanStatus` | string enum | Status of the scan. Values: `SCAN_STATUS_UNSPECIFIED`, `PERFORMED`, `NOT_PERFORMED`. |
| `verdict` | string enum | Verdict of the scan. Values: `VERDICT_UNSPECIFIED`, `PASSED`, `FAILED`. |

### `WorkspacePolicyResult` (v1alpha1) fields

| Field | Type | Description |
|---|---|---|
| `scanState` | string enum | Output only. State of the scan. Values: `SCAN_STATE_UNSPECIFIED`, `PERFORMED`, `NOT_PERFORMED`. |
| `verdict` | string enum | Optional. Verdict of the scan. Values: `VERDICT_UNSPECIFIED`, `PASSED`, `FAILED`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1, v1alpha1 of `containeranalysis` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/containeranalysis.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261002) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/containeranalysis.v1.json, v1beta1 (revision 20261002) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/containeranalysis.v1beta1.json, v1alpha1 (revision 20261002) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/containeranalysis.v1alpha1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Corrected from the source proto: the `fullName` format `:-` lost its placeholders in the Discovery document; the proto comment reads "This string is of the form `<epoch>:<name>-<revision>` and is only set when kind is NORMAL." (backticks added) (`grafeas/v1/package.proto`, https://github.com/googleapis/googleapis/blob/6f8ddc394a90ea2c6a355afd2e9d21f56622df14/grafeas/v1/package.proto, commit `6f8ddc3`, retrieved 2026-11-18).
- Corrected from the Discovery document: the `TestIamPermissionsResponse.permissions` description reads "A subset of `TestPermissionsRequest.permissions` that the caller is allowed."; the same text is in the `google.iam.v1` proto, where the request message of `TestIamPermissions` is `TestIamPermissionsRequest` (`google/iam/v1/iam_policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/iam_policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Deprecated: `Source.repoSource` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `Source.storageSource` (v1alpha1) (`deprecated: true` in the Discovery document). The Discovery document states no replacement.
- Deprecated: `VexAssessment.cve` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: Use vulnerability_id instead to denote CVEs." REST JSON field name of the replacement (a separate field with its own type; see its row): `vulnerabilityId` (`vulnerability_id` in the description).
- Source: https://containeranalysis.googleapis.com/$discovery/rest?version=v1, https://containeranalysis.googleapis.com/$discovery/rest?version=v1beta1, https://containeranalysis.googleapis.com/$discovery/rest?version=v1alpha1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
