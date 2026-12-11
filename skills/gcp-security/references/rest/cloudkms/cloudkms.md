---
source: https://cloudkms.googleapis.com/$discovery/rest?version=v1
---

# Cloud Key Management Service (KMS) API REST API (cloudkms)

## Signature / Usage

Base URL: `https://cloudkms.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `cloudkms.folders.getAutokeyConfig`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}`
- Returns the AutokeyConfig for a folder or project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `AutokeyConfig`

### `cloudkms.folders.getKajPolicyConfig`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}`
- Gets the KeyAccessJustificationsPolicyConfig for a given organization, folder, or project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `KeyAccessJustificationsPolicyConfig`

### `cloudkms.folders.showEffectiveAutokeyConfig`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+parent}:showEffectiveAutokeyConfig`
- Returns the effective Cloud KMS Autokey configuration for a given project or folder. Note on permissions: - If called on a project (`projects/{project}`), requires `cloudkms.projects.showEffectiveAutokeyConfig`. - If called on a folder (`folders/{folder}`), requires `cloudkms.folders.showEffectiveAutokeyConfig`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `ShowEffectiveAutokeyConfigResponse`

### `cloudkms.folders.updateAutokeyConfig`

- Versions: v1
- `PATCH https://cloudkms.googleapis.com/v1/{+name}`
- Updates the AutokeyConfig for a folder or a project. The caller must have both `cloudkms.autokeyConfigs.update` permission on the parent folder and `cloudkms.cryptoKeys.setIamPolicy` permission on the provided key project. A KeyHandle creation in the folder's descendant projects will use this configuration to determine where to create the resulting CryptoKey.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `AutokeyConfig`; Response: `AutokeyConfig`

### `cloudkms.folders.updateKajPolicyConfig`

- Versions: v1
- `PATCH https://cloudkms.googleapis.com/v1/{+name}`
- Updates the KeyAccessJustificationsPolicyConfig for a given organization, folder, or project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `KeyAccessJustificationsPolicyConfig`; Response: `KeyAccessJustificationsPolicyConfig`

### `cloudkms.organizations.getKajPolicyConfig`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}`
- Gets the KeyAccessJustificationsPolicyConfig for a given organization, folder, or project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `KeyAccessJustificationsPolicyConfig`

### `cloudkms.organizations.updateKajPolicyConfig`

- Versions: v1
- `PATCH https://cloudkms.googleapis.com/v1/{+name}`
- Updates the KeyAccessJustificationsPolicyConfig for a given organization, folder, or project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `KeyAccessJustificationsPolicyConfig`; Response: `KeyAccessJustificationsPolicyConfig`

### `cloudkms.projects.getAutokeyConfig`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}`
- Returns the AutokeyConfig for a folder or project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `AutokeyConfig`

### `cloudkms.projects.getKajPolicyConfig`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}`
- Gets the KeyAccessJustificationsPolicyConfig for a given organization, folder, or project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `KeyAccessJustificationsPolicyConfig`

### `cloudkms.projects.locations.ekmConfig.getIamPolicy`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `Policy`

### `cloudkms.projects.locations.ekmConfig.setIamPolicy`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `cloudkms.projects.locations.ekmConfig.testIamPermissions`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `cloudkms.projects.locations.ekmConnections.create`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+parent}/ekmConnections`
- Creates a new EkmConnection in a given Project and Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `EkmConnection`; Response: `EkmConnection`

### `cloudkms.projects.locations.ekmConnections.get`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}`
- Returns metadata for a given EkmConnection.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `EkmConnection`

### `cloudkms.projects.locations.ekmConnections.getIamPolicy`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `Policy`

### `cloudkms.projects.locations.ekmConnections.list`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+parent}/ekmConnections`
- Lists EkmConnections.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `ListEkmConnectionsResponse`

### `cloudkms.projects.locations.ekmConnections.patch`

- Versions: v1
- `PATCH https://cloudkms.googleapis.com/v1/{+name}`
- Updates an EkmConnection's metadata.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `EkmConnection`; Response: `EkmConnection`

### `cloudkms.projects.locations.ekmConnections.setIamPolicy`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `cloudkms.projects.locations.ekmConnections.testIamPermissions`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `cloudkms.projects.locations.ekmConnections.verifyConnectivity`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}:verifyConnectivity`
- Verifies that Cloud KMS can successfully connect to the external key manager specified by an EkmConnection. If there is an error connecting to the EKM, this method returns a FAILED_PRECONDITION status containing structured information as described at https://cloud.google.com/kms/docs/reference/ekm_errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `VerifyConnectivityResponse`

### `cloudkms.projects.locations.generateRandomBytes`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+location}:generateRandomBytes`
- Generate random bytes using the Cloud KMS randomness source in the provided location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `GenerateRandomBytesRequest`; Response: `GenerateRandomBytesResponse`

### `cloudkms.projects.locations.get`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}`
- Gets information about a location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `Location`

### `cloudkms.projects.locations.getEkmConfig`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}`
- Returns the EkmConfig singleton resource for a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `EkmConfig`

### `cloudkms.projects.locations.keyHandles.create`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+parent}/keyHandles`
- Creates a new KeyHandle, triggering the provisioning of a new CryptoKey for CMEK use with the given resource type in the configured key project and the same location. GetOperation should be used to resolve the resulting long-running operation and get the resulting KeyHandle and CryptoKey.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `KeyHandle`; Response: `Operation`

### `cloudkms.projects.locations.keyHandles.get`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}`
- Returns the KeyHandle.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `KeyHandle`

### `cloudkms.projects.locations.keyHandles.list`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+parent}/keyHandles`
- Lists KeyHandles.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `ListKeyHandlesResponse`

### `cloudkms.projects.locations.keyRings.create`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+parent}/keyRings`
- Create a new KeyRing in a given Project and Location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `KeyRing`; Response: `KeyRing`

### `cloudkms.projects.locations.keyRings.cryptoKeys.create`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+parent}/cryptoKeys`
- Create a new CryptoKey within a KeyRing. CryptoKey.purpose and CryptoKey.version_template.algorithm are required.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `CryptoKey`; Response: `CryptoKey`

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.asymmetricDecrypt`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+name}:asymmetricDecrypt`
- Decrypts data that was encrypted with a public key retrieved from GetPublicKey corresponding to a CryptoKeyVersion with CryptoKey.purpose ASYMMETRIC_DECRYPT.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `AsymmetricDecryptRequest`; Response: `AsymmetricDecryptResponse`

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.asymmetricSign`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+name}:asymmetricSign`
- Signs data using a CryptoKeyVersion with CryptoKey.purpose ASYMMETRIC_SIGN, producing a signature that can be verified with the public key retrieved from GetPublicKey.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `AsymmetricSignRequest`; Response: `AsymmetricSignResponse`

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.create`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+parent}/cryptoKeyVersions`
- Create a new CryptoKeyVersion in a CryptoKey. The server will assign the next sequential id. If unset, state will be set to ENABLED.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `CryptoKeyVersion`; Response: `CryptoKeyVersion`

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.decapsulate`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+name}:decapsulate`
- Decapsulates data that was encapsulated with a public key retrieved from GetPublicKey corresponding to a CryptoKeyVersion with CryptoKey.purpose KEY_ENCAPSULATION.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `DecapsulateRequest`; Response: `DecapsulateResponse`

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.delete`

- Versions: v1
- `DELETE https://cloudkms.googleapis.com/v1/{+name}`
- Permanently deletes the given CryptoKeyVersion. Only possible if the version has not been previously imported and if its state is one of DESTROYED, IMPORT_FAILED, or GENERATION_FAILED. Successfully imported CryptoKeyVersions cannot be deleted at this time. The specified version will be immediately and permanently deleted upon calling this method. This action cannot be undone.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `Operation`

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.destroy`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+name}:destroy`
- Schedule a CryptoKeyVersion for destruction. Upon calling this method, CryptoKeyVersion.state will be set to DESTROY_SCHEDULED, and destroy_time will be set to the time destroy_scheduled_duration in the future. At that time, the state will automatically change to DESTROYED, and the key material will be irrevocably destroyed. Before the destroy_time is reached, RestoreCryptoKeyVersion may be called to reverse the process.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `DestroyCryptoKeyVersionRequest`; Response: `CryptoKeyVersion`

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.exportTrustedKeyWrappedCryptoKeyVersion`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}:exportTrustedKeyWrappedCryptoKeyVersion`
- Exports a CryptoKeyVersion with a trusted key. The CryptoKeyVersion must have trusted_wrapping_enabled set to true. The CryptoKeyVersion of the \[wrapping_key\] must have the AES_WRAPPING purpose. The \[wrapping_key\] must have the AES_256_KWP algorithm.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `ExportTrustedKeyWrappedCryptoKeyVersionResponse`

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.get`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}`
- Returns metadata for a given CryptoKeyVersion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `CryptoKeyVersion`

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.getPublicKey`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}/publicKey`
- Returns the public key for the given CryptoKeyVersion. The CryptoKey.purpose must be ASYMMETRIC_SIGN or ASYMMETRIC_DECRYPT.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `PublicKey`

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.import`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+parent}/cryptoKeyVersions:import`
- Import wrapped key material into a CryptoKeyVersion. All requests must specify a CryptoKey. If a CryptoKeyVersion is additionally specified in the request, key material will be reimported into that version. Otherwise, a new version will be created, and will be assigned the next sequential id within the CryptoKey.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `ImportCryptoKeyVersionRequest`; Response: `CryptoKeyVersion`

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.importTrustedKeyWrappedCryptoKeyVersion`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+parent}/cryptoKeyVersions:importTrustedKeyWrappedCryptoKeyVersion`
- Import wrapped key material into a CryptoKeyVersion with a trusted key. All requests must specify a CryptoKey. If a CryptoKeyVersion is additionally specified in the request, key material will be reimported into that version. Otherwise, a new version will be created, and will be assigned the next sequential id within the CryptoKey. The CryptoKeyVersion will have trusted_wrapping_enabled set to true.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `ImportTrustedKeyWrappedCryptoKeyVersionRequest`; Response: `CryptoKeyVersion`

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.list`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+parent}/cryptoKeyVersions`
- Lists CryptoKeyVersions.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `ListCryptoKeyVersionsResponse`

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.macSign`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+name}:macSign`
- Signs data using a CryptoKeyVersion with CryptoKey.purpose MAC, producing a tag that can be verified by another source with the same key.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `MacSignRequest`; Response: `MacSignResponse`

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.macVerify`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+name}:macVerify`
- Verifies MAC tag using a CryptoKeyVersion with CryptoKey.purpose MAC, and returns a response that indicates whether or not the verification was successful.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `MacVerifyRequest`; Response: `MacVerifyResponse`

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.patch`

- Versions: v1
- `PATCH https://cloudkms.googleapis.com/v1/{+name}`
- Update a CryptoKeyVersion's metadata. state may be changed between ENABLED and DISABLED using this method. See DestroyCryptoKeyVersion and RestoreCryptoKeyVersion to move between other states.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `CryptoKeyVersion`; Response: `CryptoKeyVersion`

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.rawDecrypt`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+name}:rawDecrypt`
- Decrypts data that was originally encrypted using a raw cryptographic mechanism. The CryptoKey.purpose must be RAW_ENCRYPT_DECRYPT.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `RawDecryptRequest`; Response: `RawDecryptResponse`

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.rawEncrypt`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+name}:rawEncrypt`
- Encrypts data using portable cryptographic primitives. Most users should choose Encrypt and Decrypt rather than their raw counterparts. The CryptoKey.purpose must be RAW_ENCRYPT_DECRYPT.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `RawEncryptRequest`; Response: `RawEncryptResponse`

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.restore`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+name}:restore`
- Restore a CryptoKeyVersion in the DESTROY_SCHEDULED state. Upon restoration of the CryptoKeyVersion, state will be set to DISABLED, and destroy_time will be cleared.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `RestoreCryptoKeyVersionRequest`; Response: `CryptoKeyVersion`

### `cloudkms.projects.locations.keyRings.cryptoKeys.decrypt`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+name}:decrypt`
- Decrypts data that was protected by Encrypt. The CryptoKey.purpose must be ENCRYPT_DECRYPT.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `DecryptRequest`; Response: `DecryptResponse`

### `cloudkms.projects.locations.keyRings.cryptoKeys.delete`

- Versions: v1
- `DELETE https://cloudkms.googleapis.com/v1/{+name}`
- Permanently deletes the given CryptoKey. All child CryptoKeyVersions must have been previously deleted using KeyManagementService.DeleteCryptoKeyVersion. The specified crypto key will be immediately and permanently deleted upon calling this method. This action cannot be undone.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `Operation`

### `cloudkms.projects.locations.keyRings.cryptoKeys.encrypt`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+name}:encrypt`
- Encrypts data, so that it can only be recovered by a call to Decrypt. The CryptoKey.purpose must be ENCRYPT_DECRYPT.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `EncryptRequest`; Response: `EncryptResponse`

### `cloudkms.projects.locations.keyRings.cryptoKeys.get`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}`
- Returns metadata for a given CryptoKey, as well as its primary CryptoKeyVersion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `CryptoKey`

### `cloudkms.projects.locations.keyRings.cryptoKeys.getIamPolicy`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `Policy`

### `cloudkms.projects.locations.keyRings.cryptoKeys.list`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+parent}/cryptoKeys`
- Lists CryptoKeys.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `ListCryptoKeysResponse`

### `cloudkms.projects.locations.keyRings.cryptoKeys.patch`

- Versions: v1
- `PATCH https://cloudkms.googleapis.com/v1/{+name}`
- Update a CryptoKey.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `CryptoKey`; Response: `CryptoKey`

### `cloudkms.projects.locations.keyRings.cryptoKeys.setIamPolicy`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `cloudkms.projects.locations.keyRings.cryptoKeys.testIamPermissions`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `cloudkms.projects.locations.keyRings.cryptoKeys.updatePrimaryVersion`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+name}:updatePrimaryVersion`
- Update the version of a CryptoKey that will be used in Encrypt. Returns an error if called on a key whose purpose is not ENCRYPT_DECRYPT.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `UpdateCryptoKeyPrimaryVersionRequest`; Response: `CryptoKey`

### `cloudkms.projects.locations.keyRings.delete`

- Versions: v1
- `DELETE https://cloudkms.googleapis.com/v1/{+name}`
- Permanently deletes the given KeyRing. All child resources of the KeyRing must have been previously deleted using their corresponding Delete operations. The specified key ring will be immediately and permanently deleted upon calling this method. This action cannot be undone.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `Operation`

### `cloudkms.projects.locations.keyRings.get`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}`
- Returns metadata for a given KeyRing.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `KeyRing`

### `cloudkms.projects.locations.keyRings.getIamPolicy`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `Policy`

### `cloudkms.projects.locations.keyRings.importJobs.create`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+parent}/importJobs`
- Create a new ImportJob within a KeyRing. ImportJob.import_method is required.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `ImportJob`; Response: `ImportJob`

### `cloudkms.projects.locations.keyRings.importJobs.get`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}`
- Returns metadata for a given ImportJob.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `ImportJob`

### `cloudkms.projects.locations.keyRings.importJobs.getIamPolicy`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a resource. Returns an empty policy if the resource exists and does not have a policy set.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `Policy`

### `cloudkms.projects.locations.keyRings.importJobs.list`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+parent}/importJobs`
- Lists ImportJobs.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `ListImportJobsResponse`

### `cloudkms.projects.locations.keyRings.importJobs.setIamPolicy`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `cloudkms.projects.locations.keyRings.importJobs.testIamPermissions`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `cloudkms.projects.locations.keyRings.list`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+parent}/keyRings`
- Lists KeyRings.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `ListKeyRingsResponse`

### `cloudkms.projects.locations.keyRings.setIamPolicy`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified resource. Replaces any existing policy. Can return `NOT_FOUND`, `INVALID_ARGUMENT`, and `PERMISSION_DENIED` errors.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `cloudkms.projects.locations.keyRings.testIamPermissions`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns permissions that a caller has on the specified resource. If the resource does not exist, this will return an empty set of permissions, not a `NOT_FOUND` error. Note: This operation is designed to be used for building permission-aware UIs and command-line tools, not for authorization checking. This operation may "fail open" without warning.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `cloudkms.projects.locations.list`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}/locations`
- Lists information about the supported locations for this service. This method lists locations based on the resource scope provided in the ListLocationsRequest.name field: \* \*\*Global locations\*\*: If `name` is empty, the method lists the public locations available to all projects. \* \*\*Project-specific locations\*\*: If `name` follows the format `projects/{project}`, the method lists locations visible to that specific project. This includes public, private, or other project-specific locations enabled for the project. For gRPC and client library implementations, the resource name is passed as the `name` field. For direct service calls, the resource name is incorporated into the request path based on the specific service implementation and version.
- In the REST route above, `name` is a required path variable: set it to the project (`projects/{project}`, path pattern `^projects/[^/]+$`). The Discovery document defines no URL for the empty-`name` case in the description above.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `ListLocationsResponse`

### `cloudkms.projects.locations.operations.get`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}`
- Gets the latest state of a long-running operation. Clients can use this method to poll the operation result at intervals as recommended by the API service.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `Operation`

### `cloudkms.projects.locations.retiredResources.get`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}`
- Retrieves a specific RetiredResource resource, which represents the record of a deleted CryptoKey.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `RetiredResource`

### `cloudkms.projects.locations.retiredResources.list`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+parent}/retiredResources`
- Lists the RetiredResources which are the records of deleted CryptoKeys. RetiredResources prevent the reuse of these resource names after deletion.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `ListRetiredResourcesResponse`

### `cloudkms.projects.locations.singleTenantHsmInstances.create`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+parent}/singleTenantHsmInstances`
- Creates a new SingleTenantHsmInstance in a given Project and Location. User must create a RegisterTwoFactorAuthKeys proposal with this single-tenant HSM instance to finish setup of the instance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `SingleTenantHsmInstance`; Response: `Operation`

### `cloudkms.projects.locations.singleTenantHsmInstances.get`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}`
- Returns metadata for a given SingleTenantHsmInstance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `SingleTenantHsmInstance`

### `cloudkms.projects.locations.singleTenantHsmInstances.list`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+parent}/singleTenantHsmInstances`
- Lists SingleTenantHsmInstances.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `ListSingleTenantHsmInstancesResponse`

### `cloudkms.projects.locations.singleTenantHsmInstances.proposals.approve`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+name}:approve`
- Approves a SingleTenantHsmInstanceProposal for a given SingleTenantHsmInstance. The proposal must be in the PENDING state.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `ApproveSingleTenantHsmInstanceProposalRequest`; Response: `ApproveSingleTenantHsmInstanceProposalResponse`

### `cloudkms.projects.locations.singleTenantHsmInstances.proposals.create`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+parent}/proposals`
- Creates a new SingleTenantHsmInstanceProposal for a given SingleTenantHsmInstance.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `SingleTenantHsmInstanceProposal`; Response: `Operation`

### `cloudkms.projects.locations.singleTenantHsmInstances.proposals.delete`

- Versions: v1
- `DELETE https://cloudkms.googleapis.com/v1/{+name}`
- Deletes a SingleTenantHsmInstanceProposal.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `Empty`

### `cloudkms.projects.locations.singleTenantHsmInstances.proposals.execute`

- Versions: v1
- `POST https://cloudkms.googleapis.com/v1/{+name}:execute`
- Executes a SingleTenantHsmInstanceProposal for a given SingleTenantHsmInstance. The proposal must be in the APPROVED state.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `ExecuteSingleTenantHsmInstanceProposalRequest`; Response: `Operation`

### `cloudkms.projects.locations.singleTenantHsmInstances.proposals.get`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+name}`
- Returns metadata for a given SingleTenantHsmInstanceProposal.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `SingleTenantHsmInstanceProposal`

### `cloudkms.projects.locations.singleTenantHsmInstances.proposals.list`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+parent}/proposals`
- Lists SingleTenantHsmInstanceProposals.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `ListSingleTenantHsmInstanceProposalsResponse`

### `cloudkms.projects.locations.updateEkmConfig`

- Versions: v1
- `PATCH https://cloudkms.googleapis.com/v1/{+name}`
- Updates the EkmConfig singleton resource for a given project and location.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `EkmConfig`; Response: `EkmConfig`

### `cloudkms.projects.showEffectiveAutokeyConfig`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+parent}:showEffectiveAutokeyConfig`
- Returns the effective Cloud KMS Autokey configuration for a given project or folder. Note on permissions: - If called on a project (`projects/{project}`), requires `cloudkms.projects.showEffectiveAutokeyConfig`. - If called on a folder (`folders/{folder}`), requires `cloudkms.folders.showEffectiveAutokeyConfig`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `ShowEffectiveAutokeyConfigResponse`

### `cloudkms.projects.showEffectiveKeyAccessJustificationsEnrollmentConfig`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+project}:showEffectiveKeyAccessJustificationsEnrollmentConfig`
- Returns the KeyAccessJustificationsEnrollmentConfig of the resource closest to the given project in hierarchy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `ShowEffectiveKeyAccessJustificationsEnrollmentConfigResponse`

### `cloudkms.projects.showEffectiveKeyAccessJustificationsPolicyConfig`

- Versions: v1
- `GET https://cloudkms.googleapis.com/v1/{+project}:showEffectiveKeyAccessJustificationsPolicyConfig`
- Returns the KeyAccessJustificationsPolicyConfig of the resource closest to the given project in hierarchy.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: —; Response: `ShowEffectiveKeyAccessJustificationsPolicyConfigResponse`

### `cloudkms.projects.updateAutokeyConfig`

- Versions: v1
- `PATCH https://cloudkms.googleapis.com/v1/{+name}`
- Updates the AutokeyConfig for a folder or a project. The caller must have both `cloudkms.autokeyConfigs.update` permission on the parent folder and `cloudkms.cryptoKeys.setIamPolicy` permission on the provided key project. A KeyHandle creation in the folder's descendant projects will use this configuration to determine where to create the resulting CryptoKey.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `AutokeyConfig`; Response: `AutokeyConfig`

### `cloudkms.projects.updateKajPolicyConfig`

- Versions: v1
- `PATCH https://cloudkms.googleapis.com/v1/{+name}`
- Updates the KeyAccessJustificationsPolicyConfig for a given organization, folder, or project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`, `https://www.googleapis.com/auth/cloudkms`
- Request: `KeyAccessJustificationsPolicyConfig`; Response: `KeyAccessJustificationsPolicyConfig`

### Example request

Generated from the Discovery entry of `cloudkms.folders.getAutokeyConfig` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/folders/FOLDER/autokeyConfig HTTP/1.1
Host: cloudkms.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `cloudkms.folders.getAutokeyConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the AutokeyConfig resource, e.g. `folders/{FOLDER_NUMBER}/autokeyConfig`, `projects/{PROJECT_NUMBER}/autokeyConfig`, or `projects/{PROJECT_ID}/autokeyConfig`. Format for this method (from its `flatPath`): `folders/{foldersId}/autokeyConfig`. |

### `cloudkms.folders.getKajPolicyConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Specifies the name of the KeyAccessJustificationsPolicyConfig to get. Format for this method (from its `flatPath`): `folders/{foldersId}/kajPolicyConfig`. |

### `cloudkms.folders.showEffectiveAutokeyConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the resource project or folder to show the effective Cloud KMS Autokey configuration for. This may be helpful for evaluating the effect of nested folder configurations on a given resource project. Format: \* projects/{project} \* folders/{folder} Format for this method (from its `flatPath`): `folders/{foldersId}`. In the text, `projects/{project}` (route of `cloudkms.projects.showEffectiveAutokeyConfig`) names another route, not this method (see Notes). |

### `cloudkms.folders.updateAutokeyConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the AutokeyConfig resource, e.g. `folders/{FOLDER_NUMBER}/autokeyConfig`, `projects/{PROJECT_NUMBER}/autokeyConfig`, or `projects/{PROJECT_ID}/autokeyConfig`. Format for this method (from its `flatPath`): `folders/{foldersId}/autokeyConfig`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Masks which fields of the AutokeyConfig to update, e.g. `keyProject`. |

### `cloudkms.folders.updateKajPolicyConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Represents the resource name for this KeyAccessJustificationsPolicyConfig in the format of "{organizations\|folders\|projects}/\*/kajPolicyConfig". Format for this method (from its `flatPath`): `folders/{foldersId}/kajPolicyConfig`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Specifies the list of fields to update. |

### `cloudkms.organizations.getKajPolicyConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Specifies the name of the KeyAccessJustificationsPolicyConfig to get. Format for this method (from its `flatPath`): `organizations/{organizationsId}/kajPolicyConfig`. |

### `cloudkms.organizations.updateKajPolicyConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Represents the resource name for this KeyAccessJustificationsPolicyConfig in the format of "{organizations\|folders\|projects}/\*/kajPolicyConfig". Format for this method (from its `flatPath`): `organizations/{organizationsId}/kajPolicyConfig`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Specifies the list of fields to update. |

### `cloudkms.projects.getAutokeyConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the AutokeyConfig resource, e.g. `folders/{FOLDER_NUMBER}/autokeyConfig`, `projects/{PROJECT_NUMBER}/autokeyConfig`, or `projects/{PROJECT_ID}/autokeyConfig`. Format for this method (from its `flatPath`): `projects/{projectsId}/autokeyConfig`. |

### `cloudkms.projects.getKajPolicyConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Specifies the name of the KeyAccessJustificationsPolicyConfig to get. Format for this method (from its `flatPath`): `projects/{projectsId}/kajPolicyConfig`. |

### `cloudkms.projects.locations.ekmConfig.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ekmConfig`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `cloudkms.projects.locations.ekmConfig.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ekmConfig`. |

### `cloudkms.projects.locations.ekmConfig.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ekmConfig`. |

### `cloudkms.projects.locations.ekmConnections.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location associated with the EkmConnection, in the format `projects/*/locations/*`. |
| `ekmConnectionId` | query | string | yes | Required. It must be unique within a location and match the regular expression `[a-zA-Z0-9_-]{1,63}`. |

### `cloudkms.projects.locations.ekmConnections.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the EkmConnection to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ekmConnections/{ekmConnectionsId}`. |

### `cloudkms.projects.locations.ekmConnections.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ekmConnections/{ekmConnectionsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `cloudkms.projects.locations.ekmConnections.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location associated with the EkmConnections to list, in the format `projects/*/locations/*`. |
| `filter` | query | string | no | Optional. Only include resources that match the filter in the response. For more information, see Sorting and filtering list results (https://cloud.google.com/kms/docs/sorting-and-filtering). |
| `orderBy` | query | string | no | Optional. Specify how the results should be sorted. If not specified, the results will be sorted in the default order. For more information, see Sorting and filtering list results (https://cloud.google.com/kms/docs/sorting-and-filtering). |
| `pageSize` | query | integer (int32) | no | Optional. Optional limit on the number of EkmConnections to include in the response. Further EkmConnections can subsequently be obtained by including the ListEkmConnectionsResponse.next_page_token in a subsequent request. If unspecified, the server will pick an appropriate default. In the REST JSON response the field is `nextPageToken` (`ListEkmConnectionsResponse`). |
| `pageToken` | query | string | no | Optional. Optional pagination token, returned earlier via ListEkmConnectionsResponse.next_page_token. In the REST JSON response the field is `nextPageToken` (`ListEkmConnectionsResponse`); pass its value as `pageToken`. |

### `cloudkms.projects.locations.ekmConnections.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name for the EkmConnection in the format `projects/*/locations/*/ekmConnections/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ekmConnections/{ekmConnectionsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. List of fields to be updated in this request. |

### `cloudkms.projects.locations.ekmConnections.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ekmConnections/{ekmConnectionsId}`. |

### `cloudkms.projects.locations.ekmConnections.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ekmConnections/{ekmConnectionsId}`. |

### `cloudkms.projects.locations.ekmConnections.verifyConnectivity` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the EkmConnection to verify. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ekmConnections/{ekmConnectionsId}`. |

### `cloudkms.projects.locations.generateRandomBytes` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `location` | path | string | yes | The project-specific location in which to generate random bytes. For example, "projects/my-project/locations/us-central1". |

### `cloudkms.projects.locations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Resource name for the location. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. |

### `cloudkms.projects.locations.getEkmConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the EkmConfig to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ekmConfig`. |

### `cloudkms.projects.locations.keyHandles.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the resource project and location to create the KeyHandle in, e.g. `projects/{PROJECT_ID}/locations/{LOCATION}`. |
| `keyHandleId` | query | string | no | Optional. Id of the KeyHandle. Must be unique to the resource project and location. If not provided by the caller, a new UUID is used. |

### `cloudkms.projects.locations.keyHandles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the KeyHandle resource, e.g. `projects/{PROJECT_ID}/locations/{LOCATION}/keyHandles/{KEY_HANDLE_ID}`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyHandles/{keyHandlesId}`. |

### `cloudkms.projects.locations.keyHandles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the resource project and location from which to list KeyHandles, e.g. `projects/{PROJECT_ID}/locations/{LOCATION}`. |
| `filter` | query | string | no | Optional. Filter to apply when listing KeyHandles, e.g. `resource_type_selector="{SERVICE}.googleapis.com/{TYPE}"`. |
| `pageSize` | query | integer (int32) | no | Optional. Optional limit on the number of KeyHandles to include in the response. The service may return fewer than this value. Further KeyHandles can subsequently be obtained by including the ListKeyHandlesResponse.next_page_token in a subsequent request. If unspecified, at most 100 KeyHandles will be returned. In the REST JSON response the field is `nextPageToken` (`ListKeyHandlesResponse`). |
| `pageToken` | query | string | no | Optional. Optional pagination token, returned earlier via ListKeyHandlesResponse.next_page_token. In the REST JSON response the field is `nextPageToken` (`ListKeyHandlesResponse`); pass its value as `pageToken`. |

### `cloudkms.projects.locations.keyRings.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location associated with the KeyRings, in the format `projects/*/locations/*`. |
| `keyRingId` | query | string | yes | Required. It must be unique within a location and match the regular expression `[a-zA-Z0-9_-]{1,63}` |

### `cloudkms.projects.locations.keyRings.cryptoKeys.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the KeyRing associated with the CryptoKeys. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}`. |
| `cryptoKeyId` | query | string | yes | Required. It must be unique within a KeyRing and match the regular expression `[a-zA-Z0-9_-]{1,63}` |
| `skipInitialVersionCreation` | query | boolean | no | If set to true, the request will create a CryptoKey without any CryptoKeyVersions. You must manually call CreateCryptoKeyVersion or ImportCryptoKeyVersion before you can use this CryptoKey. |
| `trustedWrappingEnabled` | query | boolean | no | Optional. Whether trusted wrapping will be enabled on the first CryptoKeyVersions created for this CryptoKey. This field is only supported for keys with CryptoKeyVersionTemplate.protection_level HSM_SINGLE_TENANT. This field is supported for all CryptoKeyPurposes except ENCRYPT_DECRYPT. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.asymmetricDecrypt` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the CryptoKeyVersion to use for decryption. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}/cryptoKeyVersions/{cryptoKeyVersionsId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.asymmetricSign` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the CryptoKeyVersion to use for signing. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}/cryptoKeyVersions/{cryptoKeyVersionsId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the CryptoKey associated with the CryptoKeyVersions. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.decapsulate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the CryptoKeyVersion to use for decapsulation. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}/cryptoKeyVersions/{cryptoKeyVersionsId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the CryptoKeyVersion to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}/cryptoKeyVersions/{cryptoKeyVersionsId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.destroy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the CryptoKeyVersion to destroy. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}/cryptoKeyVersions/{cryptoKeyVersionsId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.exportTrustedKeyWrappedCryptoKeyVersion` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the CryptoKeyVersion to export. The CryptoKeyVersion must have trusted_wrapping_enabled set to true. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}/cryptoKeyVersions/{cryptoKeyVersionsId}`. |
| `wrappingKey` | query | string | yes | Required. The name of the CryptoKeyVersion to use as a wrapping key. The CryptoKeyVersion must have hsm_trusted set to true. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the CryptoKeyVersion to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}/cryptoKeyVersions/{cryptoKeyVersionsId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.getPublicKey` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the CryptoKeyVersion public key to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}/cryptoKeyVersions/{cryptoKeyVersionsId}`. |
| `publicKeyFormat` | query | string enum | conditional | Optional. The PublicKey format specified by the user. This field is required for PQC algorithms. If specified, the public key will be exported through the public_key field in the requested format. Otherwise, the pem field will be populated for non-PQC algorithms, and an error will be returned for PQC algorithms. Values: `PUBLIC_KEY_FORMAT_UNSPECIFIED`, `PEM`, `DER`, `NIST_PQC`, `XWING_RAW_BYTES`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.import` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the CryptoKey to be imported into. The create permission is only required on this key when creating a new CryptoKeyVersion. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.importTrustedKeyWrappedCryptoKeyVersion` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the CryptoKey to be imported into. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the CryptoKey to list, in the format `projects/*/locations/*/keyRings/*/cryptoKeys/*`. |
| `filter` | query | string | no | Optional. Only include resources that match the filter in the response. For more information, see Sorting and filtering list results (https://cloud.google.com/kms/docs/sorting-and-filtering). |
| `orderBy` | query | string | no | Optional. Specify how the results should be sorted. If not specified, the results will be sorted in the default order. For more information, see Sorting and filtering list results (https://cloud.google.com/kms/docs/sorting-and-filtering). |
| `pageSize` | query | integer (int32) | no | Optional. Optional limit on the number of CryptoKeyVersions to include in the response. Further CryptoKeyVersions can subsequently be obtained by including the ListCryptoKeyVersionsResponse.next_page_token in a subsequent request. If unspecified, the server will pick an appropriate default. In the REST JSON response the field is `nextPageToken` (`ListCryptoKeyVersionsResponse`). |
| `pageToken` | query | string | no | Optional. Optional pagination token, returned earlier via ListCryptoKeyVersionsResponse.next_page_token. In the REST JSON response the field is `nextPageToken` (`ListCryptoKeyVersionsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | The fields to include in the response. Values: `CRYPTO_KEY_VERSION_VIEW_UNSPECIFIED`, `FULL`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.macSign` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the CryptoKeyVersion to use for signing. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}/cryptoKeyVersions/{cryptoKeyVersionsId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.macVerify` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the CryptoKeyVersion to use for verification. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}/cryptoKeyVersions/{cryptoKeyVersionsId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name for this CryptoKeyVersion in the format `projects/*/locations/*/keyRings/*/cryptoKeys/*/cryptoKeyVersions/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}/cryptoKeyVersions/{cryptoKeyVersionsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. List of fields to be updated in this request. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.rawDecrypt` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the CryptoKeyVersion to use for decryption. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}/cryptoKeyVersions/{cryptoKeyVersionsId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.rawEncrypt` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the CryptoKeyVersion to use for encryption. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}/cryptoKeyVersions/{cryptoKeyVersionsId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.restore` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the CryptoKeyVersion to restore. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}/cryptoKeyVersions/{cryptoKeyVersionsId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.decrypt` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the CryptoKey to use for decryption. The server will choose the appropriate version. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the CryptoKey to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.encrypt` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the CryptoKey or CryptoKeyVersion to use for encryption. If a CryptoKey is specified, the server will use its primary version. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the CryptoKey to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `cloudkms.projects.locations.keyRings.cryptoKeys.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the KeyRing to list, in the format `projects/*/locations/*/keyRings/*`. |
| `filter` | query | string | no | Optional. Only include resources that match the filter in the response. For more information, see Sorting and filtering list results (https://cloud.google.com/kms/docs/sorting-and-filtering). |
| `orderBy` | query | string | no | Optional. Specify how the results should be sorted. If not specified, the results will be sorted in the default order. For more information, see Sorting and filtering list results (https://cloud.google.com/kms/docs/sorting-and-filtering). |
| `pageSize` | query | integer (int32) | no | Optional. Optional limit on the number of CryptoKeys to include in the response. Further CryptoKeys can subsequently be obtained by including the ListCryptoKeysResponse.next_page_token in a subsequent request. If unspecified, the server will pick an appropriate default. In the REST JSON response the field is `nextPageToken` (`ListCryptoKeysResponse`). |
| `pageToken` | query | string | no | Optional. Optional pagination token, returned earlier via ListCryptoKeysResponse.next_page_token. In the REST JSON response the field is `nextPageToken` (`ListCryptoKeysResponse`); pass its value as `pageToken`. |
| `versionView` | query | string enum | no | The fields of the primary version to include in the response. Values: `CRYPTO_KEY_VERSION_VIEW_UNSPECIFIED`, `FULL`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name for this CryptoKey in the format `projects/*/locations/*/keyRings/*/cryptoKeys/*`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. List of fields to be updated in this request. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}`. |

### `cloudkms.projects.locations.keyRings.cryptoKeys.updatePrimaryVersion` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name of the CryptoKey to update. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/cryptoKeys/{cryptoKeysId}`. |

### `cloudkms.projects.locations.keyRings.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the KeyRing to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}`. |

### `cloudkms.projects.locations.keyRings.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the KeyRing to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}`. |

### `cloudkms.projects.locations.keyRings.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `cloudkms.projects.locations.keyRings.importJobs.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the KeyRing associated with the ImportJobs. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}`. |
| `importJobId` | query | string | yes | Required. It must be unique within a KeyRing and match the regular expression `[a-zA-Z0-9_-]{1,63}` |

### `cloudkms.projects.locations.keyRings.importJobs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the ImportJob to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/importJobs/{importJobsId}`. |
| `publicKeyFormat` | query | string enum | no | Optional. Specifies the WrappingPublicKey format. If not specified: \* For RSA-based import methods, the wrapping key will be returned in PEM format \* For pure ML-KEM-based import methods, the wrapping key will be returned in the raw bytes format specified in FIPS-203 \* For X-Wing-based import methods, the wrapping key will be returned in the raw bytes format specified in https://datatracker.ietf.org/doc/draft-connolly-cfrg-xwing-kem. Values: `PUBLIC_KEY_FORMAT_UNSPECIFIED`, `PEM`, `DER`, `NIST_PQC`, `XWING_RAW_BYTES`. |

### `cloudkms.projects.locations.keyRings.importJobs.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/importJobs/{importJobsId}`. |
| `options.requestedPolicyVersion` | query | integer (int32) | conditional | Optional. The maximum policy version that will be used to format the policy. Valid values are 0, 1, and 3. Requests specifying an invalid value will be rejected. Requests for policies with any conditional role bindings must specify version 3. Policies with no conditional role bindings may specify any valid value or leave the field unset. The policy in the response might use the policy version that you specified, or it might use a lower policy version. For example, if you specify version 3, but the policy has no conditional role bindings, the response uses version 1. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `cloudkms.projects.locations.keyRings.importJobs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the KeyRing to list, in the format `projects/*/locations/*/keyRings/*`. |
| `filter` | query | string | no | Optional. Only include resources that match the filter in the response. For more information, see Sorting and filtering list results (https://cloud.google.com/kms/docs/sorting-and-filtering). |
| `orderBy` | query | string | no | Optional. Specify how the results should be sorted. If not specified, the results will be sorted in the default order. For more information, see Sorting and filtering list results (https://cloud.google.com/kms/docs/sorting-and-filtering). |
| `pageSize` | query | integer (int32) | no | Optional. Optional limit on the number of ImportJobs to include in the response. Further ImportJobs can subsequently be obtained by including the ListImportJobsResponse.next_page_token in a subsequent request. If unspecified, the server will pick an appropriate default. In the REST JSON response the field is `nextPageToken` (`ListImportJobsResponse`). |
| `pageToken` | query | string | no | Optional. Optional pagination token, returned earlier via ListImportJobsResponse.next_page_token. In the REST JSON response the field is `nextPageToken` (`ListImportJobsResponse`); pass its value as `pageToken`. |

### `cloudkms.projects.locations.keyRings.importJobs.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/importJobs/{importJobsId}`. |

### `cloudkms.projects.locations.keyRings.importJobs.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}/importJobs/{importJobsId}`. |

### `cloudkms.projects.locations.keyRings.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location associated with the KeyRings, in the format `projects/*/locations/*`. |
| `filter` | query | string | no | Optional. Only include resources that match the filter in the response. For more information, see Sorting and filtering list results (https://cloud.google.com/kms/docs/sorting-and-filtering). |
| `orderBy` | query | string | no | Optional. Specify how the results should be sorted. If not specified, the results will be sorted in the default order. For more information, see Sorting and filtering list results (https://cloud.google.com/kms/docs/sorting-and-filtering). |
| `pageSize` | query | integer (int32) | no | Optional. Optional limit on the number of KeyRings to include in the response. Further KeyRings can subsequently be obtained by including the ListKeyRingsResponse.next_page_token in a subsequent request. If unspecified, the server will pick an appropriate default. In the REST JSON response the field is `nextPageToken` (`ListKeyRingsResponse`). |
| `pageToken` | query | string | no | Optional. Optional pagination token, returned earlier via ListKeyRingsResponse.next_page_token. In the REST JSON response the field is `nextPageToken` (`ListKeyRingsResponse`); pass its value as `pageToken`. |

### `cloudkms.projects.locations.keyRings.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}`. |

### `cloudkms.projects.locations.keyRings.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/keyRings/{keyRingsId}`. |

### `cloudkms.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`ListLocationsResponse`); pass its value as `pageToken`. |

### `cloudkms.projects.locations.operations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the operation resource. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/operations/{operationsId}`. |

### `cloudkms.projects.locations.retiredResources.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the RetiredResource to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/retiredResources/{retiredResourcesId}`. |

### `cloudkms.projects.locations.retiredResources.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The project-specific location holding the RetiredResources, in the format `projects/*/locations/*`. |
| `pageSize` | query | integer (int32) | no | Optional. Optional limit on the number of RetiredResources to be included in the response. Further RetiredResources can subsequently be obtained by including the ListRetiredResourcesResponse.next_page_token in a subsequent request. If unspecified, the server will pick an appropriate default. In the REST JSON response the field is `nextPageToken` (`ListRetiredResourcesResponse`). |
| `pageToken` | query | string | no | Optional. Optional pagination token, returned earlier via ListRetiredResourcesResponse.next_page_token. In the REST JSON response the field is `nextPageToken` (`ListRetiredResourcesResponse`); pass its value as `pageToken`. |

### `cloudkms.projects.locations.singleTenantHsmInstances.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location associated with the SingleTenantHsmInstance, in the format `projects/*/locations/*`. |
| `singleTenantHsmInstanceId` | query | string | no | Optional. It must be unique within a location and match the regular expression `[a-zA-Z0-9_-]{1,63}`. |

### `cloudkms.projects.locations.singleTenantHsmInstances.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the SingleTenantHsmInstance to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/singleTenantHsmInstances/{singleTenantHsmInstancesId}`. |

### `cloudkms.projects.locations.singleTenantHsmInstances.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the location associated with the SingleTenantHsmInstances to list, in the format `projects/*/locations/*`. |
| `filter` | query | string | no | Optional. Only include resources that match the filter in the response. For more information, see Sorting and filtering list results (https://cloud.google.com/kms/docs/sorting-and-filtering). |
| `orderBy` | query | string | no | Optional. Specify how the results should be sorted. If not specified, the results will be sorted in the default order. For more information, see Sorting and filtering list results (https://cloud.google.com/kms/docs/sorting-and-filtering). |
| `pageSize` | query | integer (int32) | no | Optional. Optional limit on the number of SingleTenantHsmInstances to include in the response. Further SingleTenantHsmInstances can subsequently be obtained by including the ListSingleTenantHsmInstancesResponse.next_page_token in a subsequent request. If unspecified, the server will pick an appropriate default. In the REST JSON response the field is `nextPageToken` (`ListSingleTenantHsmInstancesResponse`). |
| `pageToken` | query | string | no | Optional. Optional pagination token, returned earlier via ListSingleTenantHsmInstancesResponse.next_page_token. In the REST JSON response the field is `nextPageToken` (`ListSingleTenantHsmInstancesResponse`); pass its value as `pageToken`. |
| `showDeleted` | query | boolean | no | Optional. If set to true, HsmManagement.ListSingleTenantHsmInstances will also return SingleTenantHsmInstances in DELETED state. |

### `cloudkms.projects.locations.singleTenantHsmInstances.proposals.approve` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the SingleTenantHsmInstanceProposal to approve. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/singleTenantHsmInstances/{singleTenantHsmInstancesId}/proposals/{proposalsId}`. |

### `cloudkms.projects.locations.singleTenantHsmInstances.proposals.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the SingleTenantHsmInstance associated with the SingleTenantHsmInstanceProposals. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/singleTenantHsmInstances/{singleTenantHsmInstancesId}`. |
| `singleTenantHsmInstanceProposalId` | query | string | no | Optional. It must be unique within a location and match the regular expression `[a-zA-Z0-9_-]{1,63}`. |

### `cloudkms.projects.locations.singleTenantHsmInstances.proposals.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the SingleTenantHsmInstanceProposal to delete. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/singleTenantHsmInstances/{singleTenantHsmInstancesId}/proposals/{proposalsId}`. |

### `cloudkms.projects.locations.singleTenantHsmInstances.proposals.execute` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the SingleTenantHsmInstanceProposal to execute. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/singleTenantHsmInstances/{singleTenantHsmInstancesId}/proposals/{proposalsId}`. |

### `cloudkms.projects.locations.singleTenantHsmInstances.proposals.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the SingleTenantHsmInstanceProposal to get. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/singleTenantHsmInstances/{singleTenantHsmInstancesId}/proposals/{proposalsId}`. |

### `cloudkms.projects.locations.singleTenantHsmInstances.proposals.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The resource name of the single tenant HSM instance associated with the SingleTenantHsmInstanceProposals to list, in the format `projects/*/locations/*/singleTenantHsmInstances/*`. |
| `filter` | query | string | no | Optional. Only include resources that match the filter in the response. For more information, see Sorting and filtering list results (https://cloud.google.com/kms/docs/sorting-and-filtering). |
| `orderBy` | query | string | no | Optional. Specify how the results should be sorted. If not specified, the results will be sorted in the default order. For more information, see Sorting and filtering list results (https://cloud.google.com/kms/docs/sorting-and-filtering). |
| `pageSize` | query | integer (int32) | no | Optional. Optional limit on the number of SingleTenantHsmInstanceProposals to include in the response. Further SingleTenantHsmInstanceProposals can subsequently be obtained by including the ListSingleTenantHsmInstanceProposalsResponse.next_page_token in a subsequent request. If unspecified, the server will pick an appropriate default. In the REST JSON response the field is `nextPageToken` (`ListSingleTenantHsmInstanceProposalsResponse`). |
| `pageToken` | query | string | no | Optional. Optional pagination token, returned earlier via ListSingleTenantHsmInstanceProposalsResponse.next_page_token. In the REST JSON response the field is `nextPageToken` (`ListSingleTenantHsmInstanceProposalsResponse`); pass its value as `pageToken`. |
| `showDeleted` | query | boolean | no | Optional. If set to true, HsmManagement.ListSingleTenantHsmInstanceProposals will also return SingleTenantHsmInstanceProposals in DELETED state. |

### `cloudkms.projects.locations.updateEkmConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name for the EkmConfig in the format `projects/*/locations/*/ekmConfig`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/ekmConfig`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. List of fields to be updated in this request. |

### `cloudkms.projects.showEffectiveAutokeyConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Name of the resource project or folder to show the effective Cloud KMS Autokey configuration for. This may be helpful for evaluating the effect of nested folder configurations on a given resource project. Format: \* projects/{project} \* folders/{folder} Format for this method (from its `flatPath`): `projects/{projectsId}`. In the text, `folders/{folder}` (route of `cloudkms.folders.showEffectiveAutokeyConfig`) names another route, not this method (see Notes). |

### `cloudkms.projects.showEffectiveKeyAccessJustificationsEnrollmentConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Required. Specifies the number or id of the project to get the effective KeyAccessJustificationsEnrollmentConfig for. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `cloudkms.projects.showEffectiveKeyAccessJustificationsPolicyConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `project` | path | string | yes | Required. Specifies the number or id of the project to get the effective KeyAccessJustificationsPolicyConfig. In the format of "projects/{\|}" |

### `cloudkms.projects.updateAutokeyConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of the AutokeyConfig resource, e.g. `folders/{FOLDER_NUMBER}/autokeyConfig`, `projects/{PROJECT_NUMBER}/autokeyConfig`, or `projects/{PROJECT_ID}/autokeyConfig`. Format for this method (from its `flatPath`): `projects/{projectsId}/autokeyConfig`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. Masks which fields of the AutokeyConfig to update, e.g. `keyProject`. |

### `cloudkms.projects.updateKajPolicyConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Represents the resource name for this KeyAccessJustificationsPolicyConfig in the format of "{organizations\|folders\|projects}/\*/kajPolicyConfig". Format for this method (from its `flatPath`): `projects/{projectsId}/kajPolicyConfig`. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Specifies the list of fields to update. |

## Notes

- Generated from the Discovery document(s) v1 of `cloudkms` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/cloudkms.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20260917) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudkms.v1.json). Resources on this page: folders, organizations, projects.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/cloudkms/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `cloudkms.projects.locations.ekmConnections.patch`, `name` in `cloudkms.projects.locations.keyRings.cryptoKeys.cryptoKeyVersions.patch`, `name` in `cloudkms.projects.locations.keyRings.cryptoKeys.patch`, `name` in `cloudkms.projects.locations.updateEkmConfig`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Regional endpoints: the Discovery document (`cloudkms` v1, revision 20260917) also lists 22 endpoints of the form `https://cloudkms.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `ca`, `europe-west3`, `europe-west6`, `europe-west8`, `europe-west9`, `in`, `me-central2`, `northamerica-northeast1`, `northamerica-northeast2`, `us`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`. The method URLs above use the global host `https://cloudkms.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://cloudkms.europe-west6.rep.googleapis.com/`) and keep the path.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Source: https://cloudkms.googleapis.com/$discovery/rest?version=v1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
