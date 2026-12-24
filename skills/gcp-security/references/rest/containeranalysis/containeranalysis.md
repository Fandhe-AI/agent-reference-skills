---
source:
  - https://containeranalysis.googleapis.com/$discovery/rest?version=v1
  - https://containeranalysis.googleapis.com/$discovery/rest?version=v1beta1
  - https://containeranalysis.googleapis.com/$discovery/rest?version=v1alpha1
---

# Container Analysis API REST API (containeranalysis)

## Signature / Usage

Base URL: `https://containeranalysis.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `containeranalysis.projects.locations.notes.batchCreate`

- Versions: v1, v1beta1
- `POST https://containeranalysis.googleapis.com/v1/{+parent}/notes:batchCreate`
- Creates new notes in batch.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`BatchCreateNotesRequest`](../../rest-schemas/containeranalysis/containeranalysis-1.md#batchcreatenotesrequest) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`BatchCreateNotesResponse`](../../rest-schemas/containeranalysis/containeranalysis-1.md#batchcreatenotesresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `containeranalysis.projects.locations.notes.create`

- Versions: v1, v1beta1
- `POST https://containeranalysis.googleapis.com/v1/{+parent}/notes`
- Creates a new note.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Note` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note), [`Note` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1beta1); Response: [`Note` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note), [`Note` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1beta1)
- Request body fields that not every version has (Discovery documents): `attestation`, `compliance`, `deployment`, `dsseAttestation`, `image`, `upgrade` (v1 only); `attestationAuthority`, `baseImage`, `deployable`, `intoto`, `sbom`, `spdxFile`, `spdxPackage`, `spdxRelationship` (v1beta1 only). Send only the fields of the version you call.

### `containeranalysis.projects.locations.notes.delete`

- Versions: v1, v1beta1
- `DELETE https://containeranalysis.googleapis.com/v1/{+name}`
- Deletes the specified note.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `containeranalysis.projects.locations.notes.get`

- Versions: v1, v1beta1
- `GET https://containeranalysis.googleapis.com/v1/{+name}`
- Gets the specified note.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Note` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note), [`Note` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1beta1)

### `containeranalysis.projects.locations.notes.getIamPolicy`

- Versions: v1, v1beta1
- `POST https://containeranalysis.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a note or an occurrence resource. Requires `containeranalysis.notes.setIamPolicy` or `containeranalysis.occurrences.setIamPolicy` permission if the resource is a note or occurrence, respectively. The resource takes the format `projects/[PROJECT_ID]/notes/[NOTE_ID]` for notes and `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]` for occurrences.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `containeranalysis.projects.locations.notes.list`

- Versions: v1, v1beta1
- `GET https://containeranalysis.googleapis.com/v1/{+parent}/notes`
- Lists notes for the specified project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListNotesResponse`](../../rest-schemas/containeranalysis/containeranalysis-2.md#listnotesresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `containeranalysis.projects.locations.notes.occurrences.list`

- Versions: v1, v1beta1
- `GET https://containeranalysis.googleapis.com/v1/{+name}/occurrences`
- Lists occurrences referencing the specified note. Provider projects can use this method to get all occurrences across consumer projects referencing the specified note.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListNoteOccurrencesResponse`](../../rest-schemas/containeranalysis/containeranalysis-2.md#listnoteoccurrencesresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `containeranalysis.projects.locations.notes.patch`

- Versions: v1, v1beta1
- `PATCH https://containeranalysis.googleapis.com/v1/{+name}`
- Updates the specified note.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Note` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note), [`Note` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1beta1); Response: [`Note` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note), [`Note` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1beta1)
- Request body fields that not every version has (Discovery documents): `attestation`, `compliance`, `deployment`, `dsseAttestation`, `image`, `upgrade` (v1 only); `attestationAuthority`, `baseImage`, `deployable`, `intoto`, `sbom`, `spdxFile`, `spdxPackage`, `spdxRelationship` (v1beta1 only). Send only the fields of the version you call.

### `containeranalysis.projects.locations.notes.setIamPolicy`

- Versions: v1, v1beta1
- `POST https://containeranalysis.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified note or occurrence. Requires `containeranalysis.notes.setIamPolicy` or `containeranalysis.occurrences.setIamPolicy` permission if the resource is a note or an occurrence, respectively. The resource takes the format `projects/[PROJECT_ID]/notes/[NOTE_ID]` for notes and `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]` for occurrences.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `containeranalysis.projects.locations.notes.testIamPermissions`

- Versions: v1, v1beta1
- `POST https://containeranalysis.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns the permissions that a caller has on the specified note or occurrence. Requires list permission on the project (for example, `containeranalysis.notes.list`). The resource takes the format `projects/[PROJECT_ID]/notes/[NOTE_ID]` for notes and `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]` for occurrences.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `containeranalysis.projects.locations.occurrences.batchCreate`

- Versions: v1, v1beta1
- `POST https://containeranalysis.googleapis.com/v1/{+parent}/occurrences:batchCreate`
- Creates new occurrences in batch.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`BatchCreateOccurrencesRequest`](../../rest-schemas/containeranalysis/containeranalysis-1.md#batchcreateoccurrencesrequest) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`BatchCreateOccurrencesResponse`](../../rest-schemas/containeranalysis/containeranalysis-1.md#batchcreateoccurrencesresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `containeranalysis.projects.locations.occurrences.create`

- Versions: v1, v1beta1
- `POST https://containeranalysis.googleapis.com/v1/{+parent}/occurrences`
- Creates a new occurrence.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Occurrence` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence), [`Occurrence` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence-v1beta1); Response: [`Occurrence` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence), [`Occurrence` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence-v1beta1)
- Request body fields that not every version has (Discovery documents): `advisoryPublishTime`, `compliance`, `discovery`, `dsseAttestation`, `image`, `package`, `resourceUri`, `upgrade` (v1 only); `derivedImage`, `discovered`, `installation`, `intoto`, `resource`, `sbom`, `spdxFile`, `spdxPackage`, `spdxRelationship` (v1beta1 only). Send only the fields of the version you call.

### `containeranalysis.projects.locations.occurrences.delete`

- Versions: v1, v1beta1
- `DELETE https://containeranalysis.googleapis.com/v1/{+name}`
- Deletes the specified occurrence. For example, use this method to delete an occurrence when the occurrence is no longer applicable for the given resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `containeranalysis.projects.locations.occurrences.get`

- Versions: v1, v1beta1
- `GET https://containeranalysis.googleapis.com/v1/{+name}`
- Gets the specified occurrence.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Occurrence` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence), [`Occurrence` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence-v1beta1)

### `containeranalysis.projects.locations.occurrences.getIamPolicy`

- Versions: v1, v1beta1
- `POST https://containeranalysis.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a note or an occurrence resource. Requires `containeranalysis.notes.setIamPolicy` or `containeranalysis.occurrences.setIamPolicy` permission if the resource is a note or occurrence, respectively. The resource takes the format `projects/[PROJECT_ID]/notes/[NOTE_ID]` for notes and `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]` for occurrences.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `containeranalysis.projects.locations.occurrences.getNotes`

- Versions: v1, v1beta1
- `GET https://containeranalysis.googleapis.com/v1/{+name}/notes`
- Gets the note attached to the specified occurrence. Consumer projects can use this method to get a note that belongs to a provider project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Note` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note), [`Note` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1beta1)

### `containeranalysis.projects.locations.occurrences.getVulnerabilitySummary`

- Versions: v1, v1beta1
- `GET https://containeranalysis.googleapis.com/v1/{+parent}/occurrences:vulnerabilitySummary`
- Gets a summary of the number and severity of occurrences.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`VulnerabilityOccurrencesSummary`](../../rest-schemas/containeranalysis/containeranalysis-3.md#vulnerabilityoccurrencessummary) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `containeranalysis.projects.locations.occurrences.list`

- Versions: v1, v1beta1
- `GET https://containeranalysis.googleapis.com/v1/{+parent}/occurrences`
- Lists occurrences for the specified project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListOccurrencesResponse`](../../rest-schemas/containeranalysis/containeranalysis-2.md#listoccurrencesresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `containeranalysis.projects.locations.occurrences.patch`

- Versions: v1, v1beta1
- `PATCH https://containeranalysis.googleapis.com/v1/{+name}`
- Updates the specified occurrence.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Occurrence` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence), [`Occurrence` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence-v1beta1); Response: [`Occurrence` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence), [`Occurrence` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence-v1beta1)
- Request body fields that not every version has (Discovery documents): `advisoryPublishTime`, `compliance`, `discovery`, `dsseAttestation`, `image`, `package`, `resourceUri`, `upgrade` (v1 only); `derivedImage`, `discovered`, `installation`, `intoto`, `resource`, `sbom`, `spdxFile`, `spdxPackage`, `spdxRelationship` (v1beta1 only). Send only the fields of the version you call.

### `containeranalysis.projects.locations.occurrences.setIamPolicy`

- Versions: v1, v1beta1
- `POST https://containeranalysis.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified note or occurrence. Requires `containeranalysis.notes.setIamPolicy` or `containeranalysis.occurrences.setIamPolicy` permission if the resource is a note or an occurrence, respectively. The resource takes the format `projects/[PROJECT_ID]/notes/[NOTE_ID]` for notes and `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]` for occurrences.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `containeranalysis.projects.locations.occurrences.testIamPermissions`

- Versions: v1, v1beta1
- `POST https://containeranalysis.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns the permissions that a caller has on the specified note or occurrence. Requires list permission on the project (for example, `containeranalysis.notes.list`). The resource takes the format `projects/[PROJECT_ID]/notes/[NOTE_ID]` for notes and `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]` for occurrences.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `containeranalysis.projects.locations.resources.exportSBOM`

- Versions: v1, v1beta1
- `POST https://containeranalysis.googleapis.com/v1/{+name}:exportSBOM`
- Generates an SBOM for the given resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`ExportSBOMRequest` (v1)](../../rest-schemas/containeranalysis/containeranalysis-1.md#exportsbomrequest), [`ExportSBOMRequest` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-1.md#exportsbomrequest-v1beta1); Response: [`ExportSBOMResponse` (v1)](../../rest-schemas/containeranalysis/containeranalysis-1.md#exportsbomresponse), [`ExportSBOMResponse` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-1.md#exportsbomresponse-v1beta1)
- Request body fields that not every version has (Discovery documents): `cloudStorageLocation` (v1 only). Send only the fields of the version you call.

### `containeranalysis.projects.locations.resources.generatePackagesSummary`

- Versions: v1beta1
- `POST https://containeranalysis.googleapis.com/v1beta1/{+name}:generatePackagesSummary`
- Gets a summary of the packages within a given resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GeneratePackagesSummaryRequest`; Response: `PackagesSummaryResponse`

### `containeranalysis.projects.notes.batchCreate`

- Versions: v1, v1beta1
- `POST https://containeranalysis.googleapis.com/v1/{+parent}/notes:batchCreate`
- Creates new notes in batch.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`BatchCreateNotesRequest`](../../rest-schemas/containeranalysis/containeranalysis-1.md#batchcreatenotesrequest) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`BatchCreateNotesResponse`](../../rest-schemas/containeranalysis/containeranalysis-1.md#batchcreatenotesresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `containeranalysis.projects.notes.create`

- Versions: v1, v1beta1, v1alpha1
- `POST https://containeranalysis.googleapis.com/v1/{+parent}/notes`
- Creates a new note.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Note` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note), [`Note` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1beta1), [`Note` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1alpha1); Response: [`Note` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note), [`Note` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1beta1), [`Note` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1alpha1)
- Request body fields that not every version has (Discovery documents): `attestation`, `deployment`, `image` (v1 only); `buildType`, `vulnerabilityType` (v1alpha1 only); `intoto` (v1beta1 only); `compliance`, `dsseAttestation`, `upgrade` (v1, v1alpha1 only); `build`, `relatedNoteNames`, `vulnerability` (v1, v1beta1 only); `attestationAuthority`, `baseImage`, `deployable`, `sbom`, `spdxFile`, `spdxPackage`, `spdxRelationship` (v1beta1, v1alpha1 only). Send only the fields of the version you call.

### `containeranalysis.projects.notes.delete`

- Versions: v1, v1beta1, v1alpha1
- `DELETE https://containeranalysis.googleapis.com/v1/{+name}`
- Deletes the specified note.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `containeranalysis.projects.notes.get`

- Versions: v1, v1beta1, v1alpha1
- `GET https://containeranalysis.googleapis.com/v1/{+name}`
- Gets the specified note.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Note` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note), [`Note` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1beta1), [`Note` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1alpha1)

### `containeranalysis.projects.notes.getIamPolicy`

- Versions: v1, v1beta1, v1alpha1
- `POST https://containeranalysis.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a note or an occurrence resource. Requires `containeranalysis.notes.setIamPolicy` or `containeranalysis.occurrences.setIamPolicy` permission if the resource is a note or occurrence, respectively. The resource takes the format `projects/[PROJECT_ID]/notes/[NOTE_ID]` for notes and `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]` for occurrences.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `containeranalysis.projects.notes.list`

- Versions: v1, v1beta1, v1alpha1
- `GET https://containeranalysis.googleapis.com/v1/{+parent}/notes`
- Lists notes for the specified project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListNotesResponse`](../../rest-schemas/containeranalysis/containeranalysis-2.md#listnotesresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)), [`ListNotesResponse` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#listnotesresponse-v1alpha1)

### `containeranalysis.projects.notes.occurrences.list`

- Versions: v1, v1beta1, v1alpha1
- `GET https://containeranalysis.googleapis.com/v1/{+name}/occurrences`
- Lists occurrences referencing the specified note. Provider projects can use this method to get all occurrences across consumer projects referencing the specified note.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListNoteOccurrencesResponse`](../../rest-schemas/containeranalysis/containeranalysis-2.md#listnoteoccurrencesresponse) (same fields in v1, v1beta1, v1alpha1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `containeranalysis.projects.notes.patch`

- Versions: v1, v1beta1, v1alpha1
- `PATCH https://containeranalysis.googleapis.com/v1/{+name}`
- Updates the specified note.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Note` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note), [`Note` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1beta1), [`Note` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1alpha1); Response: [`Note` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note), [`Note` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1beta1), [`Note` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1alpha1)
- Request body fields that not every version has (Discovery documents): `attestation`, `deployment`, `image` (v1 only); `buildType`, `vulnerabilityType` (v1alpha1 only); `intoto` (v1beta1 only); `compliance`, `dsseAttestation`, `upgrade` (v1, v1alpha1 only); `build`, `relatedNoteNames`, `vulnerability` (v1, v1beta1 only); `attestationAuthority`, `baseImage`, `deployable`, `sbom`, `spdxFile`, `spdxPackage`, `spdxRelationship` (v1beta1, v1alpha1 only). Send only the fields of the version you call.

### `containeranalysis.projects.notes.setIamPolicy`

- Versions: v1, v1beta1, v1alpha1
- `POST https://containeranalysis.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified note or occurrence. Requires `containeranalysis.notes.setIamPolicy` or `containeranalysis.occurrences.setIamPolicy` permission if the resource is a note or an occurrence, respectively. The resource takes the format `projects/[PROJECT_ID]/notes/[NOTE_ID]` for notes and `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]` for occurrences.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `containeranalysis.projects.notes.testIamPermissions`

- Versions: v1, v1beta1, v1alpha1
- `POST https://containeranalysis.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns the permissions that a caller has on the specified note or occurrence. Requires list permission on the project (for example, `containeranalysis.notes.list`). The resource takes the format `projects/[PROJECT_ID]/notes/[NOTE_ID]` for notes and `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]` for occurrences.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `containeranalysis.projects.occurrences.batchCreate`

- Versions: v1, v1beta1
- `POST https://containeranalysis.googleapis.com/v1/{+parent}/occurrences:batchCreate`
- Creates new occurrences in batch.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`BatchCreateOccurrencesRequest`](../../rest-schemas/containeranalysis/containeranalysis-1.md#batchcreateoccurrencesrequest) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)); Response: [`BatchCreateOccurrencesResponse`](../../rest-schemas/containeranalysis/containeranalysis-1.md#batchcreateoccurrencesresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `containeranalysis.projects.occurrences.create`

- Versions: v1, v1beta1, v1alpha1
- `POST https://containeranalysis.googleapis.com/v1/{+parent}/occurrences`
- Creates a new occurrence.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Occurrence` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence), [`Occurrence` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence-v1beta1), [`Occurrence` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence-v1alpha1); Response: [`Occurrence` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence), [`Occurrence` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence-v1beta1), [`Occurrence` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence-v1alpha1)
- Request body fields that not every version has (Discovery documents): `advisoryPublishTime`, `discovery`, `image`, `package`, `resourceUri` (v1 only); `buildDetails`, `resourceUrl`, `vulnerabilityDetails` (v1alpha1 only); `intoto` (v1beta1 only); `compliance`, `dsseAttestation`, `upgrade` (v1, v1alpha1 only); `build`, `vulnerability` (v1, v1beta1 only); `derivedImage`, `discovered`, `installation`, `resource`, `sbom`, `spdxFile`, `spdxPackage`, `spdxRelationship` (v1beta1, v1alpha1 only). Send only the fields of the version you call.

### `containeranalysis.projects.occurrences.delete`

- Versions: v1, v1beta1, v1alpha1
- `DELETE https://containeranalysis.googleapis.com/v1/{+name}`
- Deletes the specified occurrence. For example, use this method to delete an occurrence when the occurrence is no longer applicable for the given resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `containeranalysis.projects.occurrences.get`

- Versions: v1, v1beta1, v1alpha1
- `GET https://containeranalysis.googleapis.com/v1/{+name}`
- Gets the specified occurrence.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Occurrence` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence), [`Occurrence` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence-v1beta1), [`Occurrence` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence-v1alpha1)

### `containeranalysis.projects.occurrences.getIamPolicy`

- Versions: v1, v1beta1, v1alpha1
- `POST https://containeranalysis.googleapis.com/v1/{+resource}:getIamPolicy`
- Gets the access control policy for a note or an occurrence resource. Requires `containeranalysis.notes.setIamPolicy` or `containeranalysis.occurrences.setIamPolicy` permission if the resource is a note or occurrence, respectively. The resource takes the format `projects/[PROJECT_ID]/notes/[NOTE_ID]` for notes and `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]` for occurrences.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `containeranalysis.projects.occurrences.getNotes`

- Versions: v1, v1beta1, v1alpha1
- `GET https://containeranalysis.googleapis.com/v1/{+name}/notes`
- Gets the note attached to the specified occurrence. Consumer projects can use this method to get a note that belongs to a provider project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Note` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note), [`Note` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1beta1), [`Note` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1alpha1)

### `containeranalysis.projects.occurrences.getVulnerabilitySummary`

- Versions: v1, v1beta1, v1alpha1
- `GET https://containeranalysis.googleapis.com/v1/{+parent}/occurrences:vulnerabilitySummary`
- Gets a summary of the number and severity of occurrences.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`VulnerabilityOccurrencesSummary`](../../rest-schemas/containeranalysis/containeranalysis-3.md#vulnerabilityoccurrencessummary) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)), [`GetVulnzOccurrencesSummaryResponse` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#getvulnzoccurrencessummaryresponse)

### `containeranalysis.projects.occurrences.list`

- Versions: v1, v1beta1, v1alpha1
- `GET https://containeranalysis.googleapis.com/v1/{+parent}/occurrences`
- Lists occurrences for the specified project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListOccurrencesResponse`](../../rest-schemas/containeranalysis/containeranalysis-2.md#listoccurrencesresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes)), [`ListOccurrencesResponse` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#listoccurrencesresponse-v1alpha1)

### `containeranalysis.projects.occurrences.patch`

- Versions: v1, v1beta1, v1alpha1
- `PATCH https://containeranalysis.googleapis.com/v1/{+name}`
- Updates the specified occurrence.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Occurrence` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence), [`Occurrence` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence-v1beta1), [`Occurrence` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence-v1alpha1); Response: [`Occurrence` (v1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence), [`Occurrence` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence-v1beta1), [`Occurrence` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#occurrence-v1alpha1)
- Request body fields that not every version has (Discovery documents): `advisoryPublishTime`, `discovery`, `image`, `package`, `resourceUri` (v1 only); `buildDetails`, `resourceUrl`, `vulnerabilityDetails` (v1alpha1 only); `intoto` (v1beta1 only); `compliance`, `dsseAttestation`, `upgrade` (v1, v1alpha1 only); `build`, `vulnerability` (v1, v1beta1 only); `derivedImage`, `discovered`, `installation`, `resource`, `sbom`, `spdxFile`, `spdxPackage`, `spdxRelationship` (v1beta1, v1alpha1 only). Send only the fields of the version you call.

### `containeranalysis.projects.occurrences.setIamPolicy`

- Versions: v1, v1beta1, v1alpha1
- `POST https://containeranalysis.googleapis.com/v1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified note or occurrence. Requires `containeranalysis.notes.setIamPolicy` or `containeranalysis.occurrences.setIamPolicy` permission if the resource is a note or an occurrence, respectively. The resource takes the format `projects/[PROJECT_ID]/notes/[NOTE_ID]` for notes and `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]` for occurrences.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `containeranalysis.projects.occurrences.testIamPermissions`

- Versions: v1, v1beta1, v1alpha1
- `POST https://containeranalysis.googleapis.com/v1/{+resource}:testIamPermissions`
- Returns the permissions that a caller has on the specified note or occurrence. Requires list permission on the project (for example, `containeranalysis.notes.list`). The resource takes the format `projects/[PROJECT_ID]/notes/[NOTE_ID]` for notes and `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]` for occurrences.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### `containeranalysis.projects.operations.create`

- Versions: v1alpha1
- `POST https://containeranalysis.googleapis.com/v1alpha1/{+parent}/operations`
- Creates a new `Operation`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `CreateOperationRequest`; Response: `Operation`

### `containeranalysis.projects.operations.patch`

- Versions: v1alpha1
- `PATCH https://containeranalysis.googleapis.com/v1alpha1/{+name}`
- Updates an existing operation returns an error if operation does not exist. The only valid operations are to update mark the done bit change the result.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `UpdateOperationRequest`; Response: `Operation`

### `containeranalysis.projects.resources.exportSBOM`

- Versions: v1, v1beta1
- `POST https://containeranalysis.googleapis.com/v1/{+name}:exportSBOM`
- Generates an SBOM for the given resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`ExportSBOMRequest` (v1)](../../rest-schemas/containeranalysis/containeranalysis-1.md#exportsbomrequest), [`ExportSBOMRequest` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-1.md#exportsbomrequest-v1beta1); Response: [`ExportSBOMResponse` (v1)](../../rest-schemas/containeranalysis/containeranalysis-1.md#exportsbomresponse), [`ExportSBOMResponse` (v1beta1)](../../rest-schemas/containeranalysis/containeranalysis-1.md#exportsbomresponse-v1beta1)
- Request body fields that not every version has (Discovery documents): `cloudStorageLocation` (v1 only). Send only the fields of the version you call.

### `containeranalysis.projects.resources.generatePackagesSummary`

- Versions: v1beta1
- `POST https://containeranalysis.googleapis.com/v1beta1/{+name}:generatePackagesSummary`
- Gets a summary of the packages within a given resource.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GeneratePackagesSummaryRequest`; Response: `PackagesSummaryResponse`

### `containeranalysis.projects.scanConfigs.get`

- Versions: v1alpha1
- `GET https://containeranalysis.googleapis.com/v1alpha1/{+name}`
- Gets a specific scan configuration for a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ScanConfig`

### `containeranalysis.projects.scanConfigs.list`

- Versions: v1alpha1
- `GET https://containeranalysis.googleapis.com/v1alpha1/{+parent}/scanConfigs`
- Lists scan configurations for a project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListScanConfigsResponse`

### `containeranalysis.projects.scanConfigs.patch`

- Versions: v1alpha1
- `PATCH https://containeranalysis.googleapis.com/v1alpha1/{+name}`
- Updates the scan configuration to a new value.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `ScanConfig`; Response: `ScanConfig`

### `containeranalysis.providers.notes.create`

- Versions: v1alpha1
- `POST https://containeranalysis.googleapis.com/v1alpha1/{+name}/notes`
- Creates a new `Note`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Note` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1alpha1); Response: [`Note` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1alpha1)

### `containeranalysis.providers.notes.delete`

- Versions: v1alpha1
- `DELETE https://containeranalysis.googleapis.com/v1alpha1/{+name}`
- Deletes the given `Note` from the system.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Empty`

### `containeranalysis.providers.notes.get`

- Versions: v1alpha1
- `GET https://containeranalysis.googleapis.com/v1alpha1/{+name}`
- Returns the requested `Note`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Note` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1alpha1)

### `containeranalysis.providers.notes.getIamPolicy`

- Versions: v1alpha1
- `POST https://containeranalysis.googleapis.com/v1alpha1/{+resource}:getIamPolicy`
- Gets the access control policy for a note or an `Occurrence` resource. Requires `containeranalysis.notes.setIamPolicy` or `containeranalysis.occurrences.setIamPolicy` permission if the resource is a note or occurrence, respectively. Attempting to call this method on a resource without the required permission will result in a `PERMISSION_DENIED` error. Attempting to call this method on a non-existent resource will result in a `NOT_FOUND` error if the user has list permission on the project, or a `PERMISSION_DENIED` error otherwise. The resource takes the following formats: `projects/{PROJECT_ID}/occurrences/{OCCURRENCE_ID}` for occurrences and projects/{PROJECT_ID}/notes/{NOTE_ID} for notes
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `GetIamPolicyRequest`; Response: `Policy`

### `containeranalysis.providers.notes.list`

- Versions: v1alpha1
- `GET https://containeranalysis.googleapis.com/v1alpha1/{+name}/notes`
- Lists all `Notes` for a given project.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListNotesResponse` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#listnotesresponse-v1alpha1)

### `containeranalysis.providers.notes.occurrences.list`

- Versions: v1alpha1
- `GET https://containeranalysis.googleapis.com/v1alpha1/{+name}/occurrences`
- Lists `Occurrences` referencing the specified `Note`. Use this method to get all occurrences referencing your `Note` across all your customer projects.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListNoteOccurrencesResponse`

### `containeranalysis.providers.notes.patch`

- Versions: v1alpha1
- `PATCH https://containeranalysis.googleapis.com/v1alpha1/{+name}`
- Updates an existing `Note`.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Note` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1alpha1); Response: [`Note` (v1alpha1)](../../rest-schemas/containeranalysis/containeranalysis-2.md#note-v1alpha1)

### `containeranalysis.providers.notes.setIamPolicy`

- Versions: v1alpha1
- `POST https://containeranalysis.googleapis.com/v1alpha1/{+resource}:setIamPolicy`
- Sets the access control policy on the specified `Note` or `Occurrence`. Requires `containeranalysis.notes.setIamPolicy` or `containeranalysis.occurrences.setIamPolicy` permission if the resource is a `Note` or an `Occurrence`, respectively. Attempting to call this method without these permissions will result in a ` `PERMISSION_DENIED` error. Attempting to call this method on a non-existent resource will result in a `NOT_FOUND` error if the user has `containeranalysis.notes.list` permission on a `Note` or `containeranalysis.occurrences.list` on an `Occurrence`, or a `PERMISSION_DENIED` error otherwise. The resource takes the following formats: `projects/{projectid}/occurrences/{occurrenceid}\` for occurrences and projects/{projectid}/notes/{noteid} for notes
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `SetIamPolicyRequest`; Response: `Policy`

### `containeranalysis.providers.notes.testIamPermissions`

- Versions: v1alpha1
- `POST https://containeranalysis.googleapis.com/v1alpha1/{+resource}:testIamPermissions`
- Returns the permissions that a caller has on the specified note or occurrence resource. Requires list permission on the project (for example, "storage.objects.list" on the containing bucket for testing permission of an object). Attempting to call this method on a non-existent resource will result in a `NOT_FOUND` error if the user has list permission on the project, or a `PERMISSION_DENIED` error otherwise. The resource takes the following formats: `projects/{PROJECT_ID}/occurrences/{OCCURRENCE_ID}` for `Occurrences` and `projects/{PROJECT_ID}/notes/{NOTE_ID}` for `Notes`
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: `TestIamPermissionsRequest`; Response: `TestIamPermissionsResponse`

### Example request

Generated from the Discovery entry of `containeranalysis.projects.locations.notes.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/projects/PROJECT/locations/LOCATION/notes/NOTE HTTP/1.1
Host: containeranalysis.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `containeranalysis.projects.locations.notes.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. The Discovery description reads "The name of the project in the form of `projects/[PROJECT_ID]`, under which the notes are to be created."; in it, `projects/[PROJECT_ID]` (route of `containeranalysis.projects.notes.batchCreate`) names another route, not this method (see Notes). |

### `containeranalysis.projects.locations.notes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. The Discovery description reads "The name of the project in the form of `projects/[PROJECT_ID]`, under which the note is to be created."; in it, `projects/[PROJECT_ID]` (route of `containeranalysis.projects.notes.create`) names another route, not this method (see Notes). |
| `noteId` | query | string | yes | Required. The ID to use for this note. |

### `containeranalysis.projects.locations.notes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notes/{notesId}`. The Discovery description reads "The name of the note in the form of `projects/[PROVIDER_ID]/notes/[NOTE_ID]`."; in it, `projects/[PROVIDER_ID]/notes/[NOTE_ID]` (route of `containeranalysis.projects.notes.delete`) names another route, not this method (see Notes). |

### `containeranalysis.projects.locations.notes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notes/{notesId}`. The Discovery description reads "The name of the note in the form of `projects/[PROVIDER_ID]/notes/[NOTE_ID]`."; in it, `projects/[PROVIDER_ID]/notes/[NOTE_ID]` (route of `containeranalysis.projects.notes.get`) names another route, not this method (see Notes). |

### `containeranalysis.projects.locations.notes.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notes/{notesId}`. |

### `containeranalysis.projects.locations.notes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. The Discovery description reads "The name of the project to list notes for in the form of `projects/[PROJECT_ID]`."; in it, `projects/[PROJECT_ID]` (route of `containeranalysis.projects.notes.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | The filter expression. |
| `pageSize` | query | integer (int32) | no | Number of notes to return in the list. Must be positive. Max allowed page size is 1000. If not specified, page size defaults to 20. |
| `pageToken` | query | string | no | Token to provide to skip to a particular spot in the list. In the REST JSON response the field is `nextPageToken` (`ListNotesResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | If set, the request will return all reachable Notes and report all unreachable regions in the `unreachable` field in the response. Only applicable for requests in the global region. |

### `containeranalysis.projects.locations.notes.occurrences.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notes/{notesId}`. The Discovery description reads "The name of the note to list occurrences for in the form of `projects/[PROVIDER_ID]/notes/[NOTE_ID]`."; in it, `projects/[PROVIDER_ID]/notes/[NOTE_ID]` (route of `containeranalysis.projects.notes.occurrences.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | The filter expression. |
| `pageSize` | query | integer (int32) | no | Number of occurrences to return in the list. |
| `pageToken` | query | string | no | Token to provide to skip to a particular spot in the list. In the REST JSON response the field is `nextPageToken` (`ListNoteOccurrencesResponse`); pass its value as `pageToken`. |

### `containeranalysis.projects.locations.notes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notes/{notesId}`. The Discovery description reads "The name of the note in the form of `projects/[PROVIDER_ID]/notes/[NOTE_ID]`."; in it, `projects/[PROVIDER_ID]/notes/[NOTE_ID]` (route of `containeranalysis.projects.notes.patch`) names another route, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | The fields to update. |

### `containeranalysis.projects.locations.notes.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notes/{notesId}`. |

### `containeranalysis.projects.locations.notes.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/notes/{notesId}`. |

### `containeranalysis.projects.locations.occurrences.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. The Discovery description reads "The name of the project in the form of `projects/[PROJECT_ID]`, under which the occurrences are to be created."; in it, `projects/[PROJECT_ID]` (route of `containeranalysis.projects.occurrences.batchCreate`) names another route, not this method (see Notes). |

### `containeranalysis.projects.locations.occurrences.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. The Discovery description reads "The name of the project in the form of `projects/[PROJECT_ID]`, under which the occurrence is to be created."; in it, `projects/[PROJECT_ID]` (route of `containeranalysis.projects.occurrences.create`) names another route, not this method (see Notes). |

### `containeranalysis.projects.locations.occurrences.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/occurrences/{occurrencesId}`. The Discovery description reads "The name of the occurrence in the form of `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]`."; in it, `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]` (route of `containeranalysis.projects.occurrences.delete`) names another route, not this method (see Notes). |

### `containeranalysis.projects.locations.occurrences.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/occurrences/{occurrencesId}`. The Discovery description reads "The name of the occurrence in the form of `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]`."; in it, `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]` (route of `containeranalysis.projects.occurrences.get`) names another route, not this method (see Notes). |

### `containeranalysis.projects.locations.occurrences.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/occurrences/{occurrencesId}`. |

### `containeranalysis.projects.locations.occurrences.getNotes` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/occurrences/{occurrencesId}`. The Discovery description reads "The name of the occurrence in the form of `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]`."; in it, `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]` (route of `containeranalysis.projects.occurrences.getNotes`) names another route, not this method (see Notes). |

### `containeranalysis.projects.locations.occurrences.getVulnerabilitySummary` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. The Discovery description reads "The name of the project to get a vulnerability summary for in the form of `projects/[PROJECT_ID]`."; in it, `projects/[PROJECT_ID]` (route of `containeranalysis.projects.occurrences.getVulnerabilitySummary`) names another route, not this method (see Notes). |
| `filter` | query | string | no | The filter expression. |
| `returnPartialSuccess` | query | boolean | no | If set, the request will return all reachable occurrence summaries and report all unreachable regions in the `unreachable` field in the response. Only applicable for requests in the global region. |

### `containeranalysis.projects.locations.occurrences.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}`. The Discovery description reads "The name of the project to list occurrences for in the form of `projects/[PROJECT_ID]`."; in it, `projects/[PROJECT_ID]` (route of `containeranalysis.projects.occurrences.list`) names another route, not this method (see Notes). |
| `filter` | query | string | no | The filter expression. |
| `pageSize` | query | integer (int32) | no | Number of occurrences to return in the list. Must be positive. Max allowed page size is 1000. If not specified, page size defaults to 20. |
| `pageToken` | query | string | no | Token to provide to skip to a particular spot in the list. In the REST JSON response the field is `nextPageToken` (`ListOccurrencesResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | If set, the request will return all reachable Occurrences and report all unreachable regions in the `unreachable` field in the response. Only applicable for requests in the global region. |

### `containeranalysis.projects.locations.occurrences.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/occurrences/{occurrencesId}`. The Discovery description reads "The name of the occurrence in the form of `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]`."; in it, `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]` (route of `containeranalysis.projects.occurrences.patch`) names another route, not this method (see Notes). |
| `updateMask` | query | string (google-fieldmask) | no | The fields to update. |

### `containeranalysis.projects.locations.occurrences.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/occurrences/{occurrencesId}`. |

### `containeranalysis.projects.locations.occurrences.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/occurrences/{occurrencesId}`. |

### `containeranalysis.projects.locations.resources.exportSBOM` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/resources/{resourcesId}`. The Discovery description reads "The name of the resource in the form of `projects/[PROJECT_ID]/resources/[RESOURCE_URL]`."; in it, `projects/[PROJECT_ID]/resources/[RESOURCE_URL]` (route of `containeranalysis.projects.resources.exportSBOM`) names another route, not this method (see Notes). |

### `containeranalysis.projects.locations.resources.generatePackagesSummary` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/resources/{resourcesId}`. The Discovery description reads "The name of the resource to get a packages summary for in the form of `projects/[PROJECT_ID]/resources/[RESOURCE_URL]`."; in it, `projects/[PROJECT_ID]/resources/[RESOURCE_URL]` (route of `containeranalysis.projects.resources.generatePackagesSummary`) names another route, not this method (see Notes). |

### `containeranalysis.projects.notes.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project in the form of `projects/[PROJECT_ID]`, under which the notes are to be created. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `containeranalysis.projects.notes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project in the form of `projects/[PROJECT_ID]`, under which the note is to be created. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `noteId` | query | string | yes | Required. The ID to use for this note. |
| `name` | query | string | no | The name of the project. Should be of the form "providers/{provider_id}". @Deprecated. Only in v1alpha1 (not in v1, v1beta1). |

### `containeranalysis.projects.notes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the note in the form of `projects/[PROVIDER_ID]/notes/[NOTE_ID]`. Format for this method (from its `flatPath`): `projects/{projectsId}/notes/{notesId}`. |

### `containeranalysis.projects.notes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the note in the form of `projects/[PROVIDER_ID]/notes/[NOTE_ID]`. Format for this method (from its `flatPath`): `projects/{projectsId}/notes/{notesId}`. |

### `containeranalysis.projects.notes.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/notes/{notesId}`. |

### `containeranalysis.projects.notes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project to list notes for in the form of `projects/[PROJECT_ID]`. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `filter` | query | string | no | The filter expression. |
| `pageSize` | query | integer (int32) | no | Number of notes to return in the list. Must be positive. Max allowed page size is 1000. If not specified, page size defaults to 20. |
| `pageToken` | query | string | no | Token to provide to skip to a particular spot in the list. In the REST JSON response the field is `nextPageToken` (`ListNotesResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | If set, the request will return all reachable Notes and report all unreachable regions in the `unreachable` field in the response. Only applicable for requests in the global region. Only in v1, v1beta1 (not in v1alpha1). |
| `name` | query | string | no | The name field will contain the project Id for example: "providers/{provider_id} @Deprecated. Only in v1alpha1 (not in v1, v1beta1). |

### `containeranalysis.projects.notes.occurrences.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the note to list occurrences for in the form of `projects/[PROVIDER_ID]/notes/[NOTE_ID]`. Format for this method (from its `flatPath`): `projects/{projectsId}/notes/{notesId}`. |
| `filter` | query | string | no | The filter expression. |
| `pageSize` | query | integer (int32) | no | Number of occurrences to return in the list. |
| `pageToken` | query | string | no | Token to provide to skip to a particular spot in the list. In the REST JSON response the field is `nextPageToken` (`ListNoteOccurrencesResponse`); pass its value as `pageToken`. |

### `containeranalysis.projects.notes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the note in the form of `projects/[PROVIDER_ID]/notes/[NOTE_ID]`. Format for this method (from its `flatPath`): `projects/{projectsId}/notes/{notesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The fields to update. |

### `containeranalysis.projects.notes.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/notes/{notesId}`. |

### `containeranalysis.projects.notes.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/notes/{notesId}`. |

### `containeranalysis.projects.occurrences.batchCreate` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project in the form of `projects/[PROJECT_ID]`, under which the occurrences are to be created. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `containeranalysis.projects.occurrences.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project in the form of `projects/[PROJECT_ID]`, under which the occurrence is to be created. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `name` | query | string | no | The name of the project. Should be of the form "projects/{project_id}". @Deprecated. Only in v1alpha1 (not in v1, v1beta1). |

### `containeranalysis.projects.occurrences.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the occurrence in the form of `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]`. Format for this method (from its `flatPath`): `projects/{projectsId}/occurrences/{occurrencesId}`. |

### `containeranalysis.projects.occurrences.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the occurrence in the form of `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]`. Format for this method (from its `flatPath`): `projects/{projectsId}/occurrences/{occurrencesId}`. |

### `containeranalysis.projects.occurrences.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/occurrences/{occurrencesId}`. |

### `containeranalysis.projects.occurrences.getNotes` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the occurrence in the form of `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]`. Format for this method (from its `flatPath`): `projects/{projectsId}/occurrences/{occurrencesId}`. |

### `containeranalysis.projects.occurrences.getVulnerabilitySummary` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project to get a vulnerability summary for in the form of `projects/[PROJECT_ID]`. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `filter` | query | string | no | The filter expression. |
| `returnPartialSuccess` | query | boolean | no | If set, the request will return all reachable occurrence summaries and report all unreachable regions in the `unreachable` field in the response. Only applicable for requests in the global region. Only in v1, v1beta1 (not in v1alpha1). |

### `containeranalysis.projects.occurrences.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The name of the project to list occurrences for in the form of `projects/[PROJECT_ID]`. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `filter` | query | string | no | The filter expression. |
| `pageSize` | query | integer (int32) | no | Number of occurrences to return in the list. Must be positive. Max allowed page size is 1000. If not specified, page size defaults to 20. |
| `pageToken` | query | string | no | Token to provide to skip to a particular spot in the list. In the REST JSON response the field is `nextPageToken` (`ListOccurrencesResponse`); pass its value as `pageToken`. |
| `returnPartialSuccess` | query | boolean | no | If set, the request will return all reachable Occurrences and report all unreachable regions in the `unreachable` field in the response. Only applicable for requests in the global region. Only in v1, v1beta1 (not in v1alpha1). |
| `kind` | query | string enum | no | The kind of occurrences to filter on. Values: `KIND_UNSPECIFIED`, `PACKAGE_VULNERABILITY`, `BUILD_DETAILS`, `IMAGE_BASIS`, `PACKAGE_MANAGER`, `DEPLOYABLE`, `DISCOVERY`, `ATTESTATION_AUTHORITY`, `UPGRADE`, `COMPLIANCE`, `SBOM`, `SPDX_PACKAGE`, `SPDX_FILE`, `SPDX_RELATIONSHIP`, `DSSE_ATTESTATION`, `VULNERABILITY_ASSESSMENT`, `SBOM_REFERENCE`, `SECRET`, `AI_SKILL_ANALYSIS`. Only in v1alpha1 (not in v1, v1beta1). |
| `name` | query | string | no | The name field contains the project Id. For example: "projects/{project_id} @Deprecated. Only in v1alpha1 (not in v1, v1beta1). |

### `containeranalysis.projects.occurrences.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the occurrence in the form of `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]`. Format for this method (from its `flatPath`): `projects/{projectsId}/occurrences/{occurrencesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The fields to update. |

### `containeranalysis.projects.occurrences.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/occurrences/{occurrencesId}`. |

### `containeranalysis.projects.occurrences.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `projects/{projectsId}/occurrences/{occurrencesId}`. |

### `containeranalysis.projects.operations.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | The project Id that this operation should be created under. Format for this method (from its `flatPath`): `projects/{projectsId}`. |

### `containeranalysis.projects.operations.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the Operation. Should be of the form "projects/{provider_id}/operations/{operation_id}". Format for this method (from its `flatPath`): `projects/{projectsId}/operations/{operationsId}`. |

### `containeranalysis.projects.resources.exportSBOM` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the resource in the form of `projects/[PROJECT_ID]/resources/[RESOURCE_URL]`. Format for this method (from its `flatPath`): `projects/{projectsId}/resources/{resourcesId}`. |

### `containeranalysis.projects.resources.generatePackagesSummary` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the resource to get a packages summary for in the form of `projects/[PROJECT_ID]/resources/[RESOURCE_URL]`. Format for this method (from its `flatPath`): `projects/{projectsId}/resources/{resourcesId}`. |

### `containeranalysis.projects.scanConfigs.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the ScanConfig in the form projects/{project_id}/scanConfigs/{scan_config_id} Format for this method (from its `flatPath`): `projects/{projectsId}/scanConfigs/{scanConfigsId}`. |

### `containeranalysis.projects.scanConfigs.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | This containers the project Id i.e.: projects/{project_id} |
| `filter` | query | string | no | The filter expression. |
| `pageSize` | query | integer (int32) | no | The number of items to return. |
| `pageToken` | query | string | no | The page token to use for the next request. In the REST JSON response the field is `nextPageToken` (`ListScanConfigsResponse`); pass its value as `pageToken`. |

### `containeranalysis.projects.scanConfigs.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The scan config to update of the form projects/{project_id}/scanConfigs/{scan_config_id}. |
| `updateMask` | query | string (google-fieldmask) | no | The fields to update. |

### `containeranalysis.providers.notes.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the project. Should be of the form "providers/{provider_id}". @Deprecated |
| `noteId` | query | string | no | The ID to use for this note. |
| `parent` | query | string | no | This field contains the project Id for example: "projects/{project_id} |

### `containeranalysis.providers.notes.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the note in the form of "providers/{provider_id}/notes/{NOTE_ID}" |

### `containeranalysis.providers.notes.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the note in the form of "providers/{provider_id}/notes/{NOTE_ID}" Format for this method (from its `flatPath`): `providers/{providersId}/notes/{notesId}`. |

### `containeranalysis.providers.notes.getIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `providers/{providersId}/notes/{notesId}`. |

### `containeranalysis.providers.notes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name field will contain the project Id for example: "providers/{provider_id} @Deprecated |
| `filter` | query | string | no | The filter expression. |
| `pageSize` | query | integer (int32) | no | Number of notes to return in the list. |
| `pageToken` | query | string | no | Token to provide to skip to a particular spot in the list. In the REST JSON response the field is `nextPageToken` (`ListNotesResponse`); pass its value as `pageToken`. |
| `parent` | query | string | no | This field contains the project Id for example: "projects/{PROJECT_ID}". |

### `containeranalysis.providers.notes.occurrences.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name field will contain the note name for example: "provider/{provider_id}/notes/{note_id}" Format for this method (from its `flatPath`): `providers/{providersId}/notes/{notesId}`. |
| `filter` | query | string | no | The filter expression. |
| `pageSize` | query | integer (int32) | no | Number of notes to return in the list. |
| `pageToken` | query | string | no | Token to provide to skip to a particular spot in the list. In the REST JSON response the field is `nextPageToken` (`ListNoteOccurrencesResponse`); pass its value as `pageToken`. |

### `containeranalysis.providers.notes.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The name of the note. Should be of the form "projects/{provider_id}/notes/{note_id}". Format for this method (from its `flatPath`): `providers/{providersId}/notes/{notesId}`. |
| `updateMask` | query | string (google-fieldmask) | no | The fields to update. |

### `containeranalysis.providers.notes.setIamPolicy` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy is being specified. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `providers/{providersId}/notes/{notesId}`. |

### `containeranalysis.providers.notes.testIamPermissions` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `resource` | path | string | yes | REQUIRED: The resource for which the policy detail is being requested. See Resource names (https://cloud.google.com/apis/design/resource_names) for the appropriate value for this field. Format for this method (from its `flatPath`): `providers/{providersId}/notes/{notesId}`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1, v1alpha1 of `containeranalysis` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/containeranalysis.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261002) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/containeranalysis.v1.json, v1beta1 (revision 20261002) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/containeranalysis.v1beta1.json, v1alpha1 (revision 20261002) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/containeranalysis.v1alpha1.json). Resources on this page: projects, providers.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/containeranalysis/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Corrected from the Discovery document: the description of `parent` in `containeranalysis.projects.locations.notes.batchCreate` gives the resource name format `projects/[PROJECT_ID]`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `containeranalysis.projects.locations.notes.create` gives the resource name format `projects/[PROJECT_ID]`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `containeranalysis.projects.locations.notes.delete` gives the resource name format `projects/[PROVIDER_ID]/notes/[NOTE_ID]`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/notes/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `containeranalysis.projects.locations.notes.get` gives the resource name format `projects/[PROVIDER_ID]/notes/[NOTE_ID]`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/notes/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `containeranalysis.projects.locations.notes.list` gives the resource name format `projects/[PROJECT_ID]`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `containeranalysis.projects.locations.notes.occurrences.list` gives the resource name format `projects/[PROVIDER_ID]/notes/[NOTE_ID]`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/notes/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `containeranalysis.projects.locations.notes.patch` gives the resource name format `projects/[PROVIDER_ID]/notes/[NOTE_ID]`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/notes/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `containeranalysis.projects.locations.occurrences.batchCreate` gives the resource name format `projects/[PROJECT_ID]`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `containeranalysis.projects.locations.occurrences.create` gives the resource name format `projects/[PROJECT_ID]`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `containeranalysis.projects.locations.occurrences.delete` gives the resource name format `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/occurrences/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `containeranalysis.projects.locations.occurrences.get` gives the resource name format `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/occurrences/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `containeranalysis.projects.locations.occurrences.getNotes` gives the resource name format `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/occurrences/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `containeranalysis.projects.locations.occurrences.getVulnerabilitySummary` gives the resource name format `projects/[PROJECT_ID]`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `parent` in `containeranalysis.projects.locations.occurrences.list` gives the resource name format `projects/[PROJECT_ID]`, but the path pattern of `parent` is `^projects/[^/]+/locations/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `containeranalysis.projects.locations.occurrences.patch` gives the resource name format `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/occurrences/[^/]+$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `containeranalysis.projects.locations.resources.exportSBOM` gives the resource name format `projects/[PROJECT_ID]/resources/[RESOURCE_URL]`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/resources/.*$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `containeranalysis.projects.locations.resources.generatePackagesSummary` gives the resource name format `projects/[PROJECT_ID]/resources/[RESOURCE_URL]`, but the path pattern of `name` is `^projects/[^/]+/locations/[^/]+/resources/.*$`; a value must match the pattern to reach the route.
- Corrected from the Discovery document: the description of `name` in `containeranalysis.providers.notes.patch` gives the resource name format `projects/{provider_id}/notes/{note_id}`, but the path pattern of `name` is `^providers/[^/]+/notes/[^/]+$`; a value must match the pattern to reach the route.
- Regional endpoints: the Discovery documents (`containeranalysis` v1 revision 20261002, v1beta1 revision 20261002, v1alpha1 revision 20261002) each list 43 endpoints of the form `https://containeranalysis.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `africa-south1`, `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `australia-southeast1`, `australia-southeast2`, `eu`, `europe-central2`, `europe-north1`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1`, `northamerica-northeast1`, `northamerica-northeast2`, `southamerica-east1`, `southamerica-west1`, `us`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`. The method URLs above use the global host `https://containeranalysis.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://containeranalysis.asia-east1.rep.googleapis.com/`) and keep the path.
- Corrected from the official docs (the Discovery text in the tables is verbatim, apart from the appended "Format for this method" sentences): the `parent`, `name` and `resource` descriptions of the `containeranalysis.projects.locations.*` methods give forms without the location (`projects/[PROJECT_ID]`, `projects/[PROVIDER_ID]/notes/[NOTE_ID]`, `projects/[PROJECT_ID]/occurrences/[OCCURRENCE_ID]`, `projects/[PROJECT_ID]/resources/[RESOURCE_URL]`), but their path patterns include it: `projects/[PROJECT_ID]/locations/[LOCATION]`, `projects/[PROJECT_ID]/locations/[LOCATION]/notes/[NOTE_ID]`, `projects/[PROJECT_ID]/locations/[LOCATION]/occurrences/[OCCURRENCE_ID]` and `projects/[PROJECT_ID]/locations/[LOCATION]/resources/[RESOURCE_URL]` (see each method's HTTP path). The forms without `locations/` are the routes of the `containeranalysis.projects.*` methods, which do not take a location.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Source: https://containeranalysis.googleapis.com/$discovery/rest?version=v1, https://containeranalysis.googleapis.com/$discovery/rest?version=v1beta1, https://containeranalysis.googleapis.com/$discovery/rest?version=v1alpha1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
