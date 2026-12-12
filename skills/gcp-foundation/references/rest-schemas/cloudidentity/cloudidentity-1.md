---
source:
  - https://cloudidentity.googleapis.com/$discovery/rest?version=v1
  - https://cloudidentity.googleapis.com/$discovery/rest?version=v1beta1
---

# Cloud Identity API message schemas (cloudidentity) (part 1/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/cloudidentity/`.

### `AddIdpCredentialOperationMetadata`

- LRO response metadata for InboundSamlSsoProfilesService.AddIdpCredential.
- Version: v1 (same fields in v1beta1)

### `AddIdpCredentialRequest`

- The request for creating an IdpCredential with its associated payload. An InboundSamlSsoProfile can own up to 2 credentials.
- Version: v1 (same fields in v1beta1)

### `AllowlistedDomain`

- This resource object defines a domain that has been designated as allowlisted.
- Version: v1 (same fields in v1beta1)

### `AndroidAttributes`

- Resource representing the Android specific attributes of a Device.
- Version: v1beta1

### `AntivirusInfo`

- Resource representing the anti-virus information of a Device.
- Version: v1beta1

### `ApproveDeviceUserRequest`

- Request message for approving the device to access user data.
- Version: v1beta1

### `ApproveDeviceUserResponse`

- Response message for approving the device to access user data.
- Version: v1beta1

### `BlockDeviceUserRequest`

- Request message for blocking account on device.
- Version: v1beta1

### `BlockDeviceUserResponse`

- Response message for blocking the device from accessing user data.
- Version: v1beta1

### `BrowserAttributes`

- Contains information about browser profiles reported by the clients on the device (e.g. Endpoint Verification extension (https://chromewebstore.google.com/detail/endpoint-verification/callobklhcbilhphinckomhgkigmfocg?pli=1)).
- Version: v1beta1

### `BrowserInfo`

- Browser-specific fields reported by clients on the device, such as Endpoint Verification extension (https://chromewebstore.google.com/detail/endpoint-verification/callobklhcbilhphinckomhgkigmfocg?pli=1).
- Version: v1beta1

### `CancelUserInvitationRequest`

- Request to cancel sent invitation for target email in UserInvitation.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CancelWipeDeviceRequest`

- Request message for cancelling an unfinished device wipe.
- Version: v1beta1

### `CancelWipeDeviceResponse`

- Response message for cancelling an unfinished device wipe.
- Version: v1beta1

### `CancelWipeDeviceUserRequest`

- Request message for cancelling an unfinished user account wipe.
- Version: v1beta1

### `CancelWipeDeviceUserResponse`

- Response message for cancelling an unfinished user account wipe.
- Version: v1beta1

### `CertificateAttributes`

- Stores information about a certificate.
- Version: v1beta1

### `CertificateTemplate`

- CertificateTemplate (v3 Extension in X.509).
- Version: v1beta1

### `CheckTransitiveMembershipResponse`

- The response message for MembershipsService.CheckTransitiveMembership.
- Version: v1 (same fields in v1beta1)

### `ChromePolicy`

- Represents a Chrome policy and its current state.
- Version: v1beta1

### `ClientState`

- Represents the state associated with an API client calling the Devices API. Resource representing ClientState and supports updates from API users
- Version: v1beta1

### `CreateDeviceRequest`

- Request message for creating a Company Owned device.
- Version: v1beta1

### `CreateGroupMetadata`

- Metadata for CreateGroup LRO.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CreateInboundOidcSsoProfileOperationMetadata`

- LRO response metadata for InboundOidcSsoProfilesService.CreateInboundOidcSsoProfile.
- Version: v1 (same fields in v1beta1)

### `CreateInboundSamlSsoProfileOperationMetadata`

- LRO response metadata for InboundSamlSsoProfilesService.CreateInboundSamlSsoProfile.
- Version: v1 (same fields in v1beta1)

### `CreateInboundSsoAssignmentOperationMetadata`

- LRO response metadata for InboundSsoAssignmentsService.CreateInboundSsoAssignment.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CreateMembershipMetadata`

- Metadata for CreateMembership LRO.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CustomAttributeValue`

- Additional custom attribute values may be one of these types
- Version: v1beta1

### `DeleteGroupMetadata`

- Metadata for DeleteGroup LRO.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `DeleteIdpCredentialOperationMetadata`

- LRO response metadata for InboundSamlSsoProfilesService.DeleteIdpCredential.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `DeleteInboundOidcSsoProfileOperationMetadata`

- LRO response metadata for InboundOidcSsoProfilesService.DeleteInboundOidcSsoProfile.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `DeleteInboundSamlSsoProfileOperationMetadata`

- LRO response metadata for InboundSamlSsoProfilesService.DeleteInboundSamlSsoProfile.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `DeleteInboundSsoAssignmentOperationMetadata`

- LRO response metadata for InboundSsoAssignmentsService.DeleteInboundSsoAssignment.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `DeleteMembershipMetadata`

- Metadata for DeleteMembership LRO.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Device`

- A Device within the Cloud Identity Devices API. Represents a Device known to Google Cloud, independent of the device ownership, type, and whether it is assigned or in use by a user. Important: Device API scopes require that you use domain-wide delegation to access the API. For more information, see Set up the Devices API (https://cloud.google.com/identity/docs/how-to/setup-devices).
- Version: v1beta1

### `DeviceUser`

- Represents a user's use of a Device in the Cloud Identity Devices API. A DeviceUser is a resource representing a user's use of a Device
- Version: v1beta1

### `DsaPublicKeyInfo`

- Information of a DSA public key.
- Version: v1 (same fields in v1beta1)

### `DynamicGroupMetadata`

- Dynamic group metadata like queries and status.
- Version: v1 (same fields in v1beta1)

### `DynamicGroupQuery`

- Defines a query on a resource.
- Version: v1 (same fields in v1beta1)

### `DynamicGroupStatus`

- The current status of a dynamic group along with timestamp.
- Version: v1 (same fields in v1beta1)

### `EndpointVerificationSpecificAttributes`

- Resource representing the Endpoint Verification-specific attributes (https://cloud.google.com/endpoint-verification/docs/device-information) of a device.
- Version: v1beta1

### `EntityKey`

- A unique identifier for an entity in the Cloud Identity Groups API. An entity can represent either a group with an optional `namespace` or a user without a `namespace`. The combination of `id` and `namespace` must be unique; however, the same `id` can be used with different `namespace`s.
- Version: v1 (same fields in v1beta1)

### `ExpiryDetail`

- The `MembershipRole` expiry details.
- Version: v1 (same fields in v1beta1)

### `ExternalId`

- Represents an external identifier that links a Group in the Cloud Identity Groups API with a corresponding entity in an external directory or identity provider.
- Version: v1 (same fields in v1beta1)

### `GetMembershipGraphMetadata`

- Metadata of GetMembershipGraphResponse LRO. This is currently empty to permit future extensibility.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GetMembershipGraphResponse`

- The response message for MembershipsService.GetMembershipGraph.
- Version: v1 (same fields in v1beta1)

### `GoogleAppsCloudidentityDevicesV1AndroidAttributes`

- Resource representing the Android specific attributes of a Device.
- Version: v1 (same fields in v1beta1)

### `GoogleAppsCloudidentityDevicesV1ApproveDeviceUserMetadata`

- Metadata for ApproveDeviceUser LRO.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleAppsCloudidentityDevicesV1ApproveDeviceUserRequest`

- Request message for approving the device to access user data.
- Version: v1

### `GoogleAppsCloudidentityDevicesV1ApproveDeviceUserResponse`

- Response message for approving the device to access user data.
- Version: v1 (same fields in v1beta1)

### `GoogleAppsCloudidentityDevicesV1BlockDeviceUserMetadata`

- Metadata for BlockDeviceUser LRO.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleAppsCloudidentityDevicesV1BlockDeviceUserRequest`

- Request message for blocking account on device.
- Version: v1

### `GoogleAppsCloudidentityDevicesV1BlockDeviceUserResponse`

- Response message for blocking the device from accessing user data.
- Version: v1 (same fields in v1beta1)

### `GoogleAppsCloudidentityDevicesV1BrowserAttributes`

- Contains information about browser profiles reported by the Endpoint Verification extension (https://chromewebstore.google.com/detail/endpoint-verification/callobklhcbilhphinckomhgkigmfocg?pli=1).
- Version: v1 (same fields in v1beta1)

### `GoogleAppsCloudidentityDevicesV1BrowserInfo`

- Browser-specific fields reported by the Endpoint Verification extension (https://chromewebstore.google.com/detail/endpoint-verification/callobklhcbilhphinckomhgkigmfocg?pli=1).
- Version: v1 (same fields in v1beta1)

### `GoogleAppsCloudidentityDevicesV1CancelWipeDeviceMetadata`

- Metadata for CancelWipeDevice LRO.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleAppsCloudidentityDevicesV1CancelWipeDeviceRequest`

- Request message for cancelling an unfinished device wipe.
- Version: v1

### `GoogleAppsCloudidentityDevicesV1CancelWipeDeviceResponse`

- Response message for cancelling an unfinished device wipe.
- Version: v1 (same fields in v1beta1)

### `GoogleAppsCloudidentityDevicesV1CancelWipeDeviceUserMetadata`

- Metadata for CancelWipeDeviceUser LRO.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleAppsCloudidentityDevicesV1CancelWipeDeviceUserRequest`

- Request message for cancelling an unfinished user account wipe.
- Version: v1

### `GoogleAppsCloudidentityDevicesV1CancelWipeDeviceUserResponse`

- Response message for cancelling an unfinished user account wipe.
- Version: v1 (same fields in v1beta1)

### `GoogleAppsCloudidentityDevicesV1CertificateAttributes`

- Stores information about a certificate.
- Version: v1 (same fields in v1beta1)

### `GoogleAppsCloudidentityDevicesV1CertificateTemplate`

- CertificateTemplate (v3 Extension in X.509).
- Version: v1 (same fields in v1beta1)

### `GoogleAppsCloudidentityDevicesV1ClientState`

- Represents the state associated with an API client calling the Devices API. Resource representing ClientState and supports updates from API users
- Version: v1 (same fields in v1beta1)

### `GoogleAppsCloudidentityDevicesV1CreateDeviceMetadata`

- Metadata for CreateDevice LRO.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleAppsCloudidentityDevicesV1CustomAttributeValue`

- Additional custom attribute values may be one of these types
- Version: v1 (same fields in v1beta1)

### `GoogleAppsCloudidentityDevicesV1DeleteDeviceMetadata`

- Metadata for DeleteDevice LRO.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleAppsCloudidentityDevicesV1DeleteDeviceUserMetadata`

- Metadata for DeleteDeviceUser LRO.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleAppsCloudidentityDevicesV1Device`

- A Device within the Cloud Identity Devices API. Represents a Device known to Google Cloud, independent of the device ownership, type, and whether it is assigned or in use by a user.
- Version: v1 (same fields in v1beta1)

### `GoogleAppsCloudidentityDevicesV1DeviceUser`

- Represents a user's use of a Device in the Cloud Identity Devices API. A DeviceUser is a resource representing a user's use of a Device
- Version: v1 (same fields in v1beta1)

### `GoogleAppsCloudidentityDevicesV1EndpointVerificationSpecificAttributes`

- Resource representing the Endpoint Verification-specific attributes (https://cloud.google.com/endpoint-verification/docs/device-information) of a device.
- Version: v1 (same fields in v1beta1)

### `GoogleAppsCloudidentityDevicesV1ListClientStatesResponse`

- Response message that is returned in ListClientStates.
- Version: v1

### `GoogleAppsCloudidentityDevicesV1ListDeviceUsersResponse`

- Response message that is returned from the ListDeviceUsers method.
- Version: v1

### `GoogleAppsCloudidentityDevicesV1ListDevicesResponse`

- Response message that is returned from the ListDevices method.
- Version: v1

### `GoogleAppsCloudidentityDevicesV1ListEndpointAppsMetadata`

- Metadata for ListEndpointApps LRO.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleAppsCloudidentityDevicesV1LookupSelfDeviceUsersResponse`

- Response containing resource names of the DeviceUsers associated with the caller's credentials.
- Version: v1

### `GoogleAppsCloudidentityDevicesV1SignoutDeviceUserMetadata`

- Metadata for SignoutDeviceUser LRO.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleAppsCloudidentityDevicesV1UpdateClientStateMetadata`

- Metadata for UpdateClientState LRO.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleAppsCloudidentityDevicesV1UpdateDeviceMetadata`

- Metadata for UpdateDevice LRO.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleAppsCloudidentityDevicesV1WipeDeviceMetadata`

- Metadata for WipeDevice LRO.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleAppsCloudidentityDevicesV1WipeDeviceRequest`

- Request message for wiping all data on the device.
- Version: v1

### `GoogleAppsCloudidentityDevicesV1WipeDeviceResponse`

- Response message for wiping all data on the device.
- Version: v1 (same fields in v1beta1)

### `GoogleAppsCloudidentityDevicesV1WipeDeviceUserMetadata`

- Metadata for WipeDeviceUser LRO.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleAppsCloudidentityDevicesV1WipeDeviceUserRequest`

- Request message for starting an account wipe on device.
- Version: v1

### `GoogleAppsCloudidentityDevicesV1WipeDeviceUserResponse`

- Response message for wiping the user's account from the device.
- Version: v1 (same fields in v1beta1)

### `Group`

- A group within the Cloud Identity Groups API. A `Group` is a collection of entities, where each entity is either a user, another group, or a service account.
- Version: v1

### `Group` (v1beta1)

- A group within the Cloud Identity Groups API. A `Group` is a collection of entities, where each entity is either a user, another group, or a service account.
- Version: v1beta1

### `GroupRelation`

- Message representing a transitive group of a user or a group.
- Version: v1 (same fields in v1beta1)

### `IdpCredential`

- Credential for verifying signatures produced by the Identity Provider.
- Version: v1 (same fields in v1beta1)

### `InboundOidcSsoProfile`

- An OIDC (https://openid.net/developers/how-connect-works/) federation between a Google enterprise customer and an OIDC identity provider.
- Version: v1 (same fields in v1beta1)

### `InboundSamlSsoProfile`

- A SAML 2.0 (https://www.oasis-open.org/standards#samlv2.0) federation between a Google enterprise customer and a SAML identity provider.
- Version: v1 (same fields in v1beta1)

### `InboundSsoAssignment`

- Targets with "set" SSO assignments and their respective assignments.
- Version: v1 (same fields in v1beta1)

### `IsInvitableUserResponse`

- Response for IsInvitableUser RPC.
- Version: v1 (same fields in v1beta1)

### `ListAllowlistedDomainsResponse`

- Response message for AllowlistedDomainsService.ListAllowlistedDomains.
- Version: v1 (same fields in v1beta1)

### `ListClientStatesResponse`

- Response message that is returned in LRO result of ListClientStates Operation.
- Version: v1beta1

### `ListDeviceUsersResponse`

- Response message that is returned from the ListDeviceUsers method.
- Version: v1beta1

### `ListDevicesResponse`

- Response message that is returned from the ListDevices method.
- Version: v1beta1

### `ListGroupsResponse`

- Response message for ListGroups operation.
- Version: v1 (same fields in v1beta1)

### `ListIdpCredentialsResponse`

- Response of the InboundSamlSsoProfilesService.ListIdpCredentials method.
- Version: v1 (same fields in v1beta1)

### `ListInboundOidcSsoProfilesResponse`

- Response of the InboundOidcSsoProfilesService.ListInboundOidcSsoProfiles method.
- Version: v1 (same fields in v1beta1)

### `ListInboundSamlSsoProfilesResponse`

- Response of the InboundSamlSsoProfilesService.ListInboundSamlSsoProfiles method.
- Version: v1 (same fields in v1beta1)

### `ListInboundSsoAssignmentsResponse`

- Response of the InboundSsoAssignmentsService.ListInboundSsoAssignments method.
- Version: v1 (same fields in v1beta1)

### `ListMembershipsResponse`

- The response message for MembershipsService.ListMemberships.
- Version: v1 (same fields in v1beta1)

### `ListOrgMembershipsResponse`

- The response message for OrgMembershipsService.ListOrgMemberships.
- Version: v1beta1

### `ListPoliciesResponse`

- The response message for PoliciesService.ListPolicies.
- Version: v1 (same fields in v1beta1)

### `ListUserInvitationsResponse`

- Response message for UserInvitation listing request.
- Version: v1 (same fields in v1beta1)

### `LookupGroupNameResponse`

- The response message for GroupsService.LookupGroupName.
- Version: v1 (same fields in v1beta1)

### `LookupMembershipNameResponse`

- The response message for MembershipsService.LookupMembershipName.
- Version: v1 (same fields in v1beta1)

### `LookupSelfDeviceUsersResponse`

- Response containing resource names of the DeviceUsers associated with the caller's credentials.
- Version: v1beta1

### `MemberRelation`

- Message representing a transitive membership of a group.
- Version: v1 (same fields in v1beta1)

### `MemberRestriction`

- The definition of MemberRestriction
- Version: v1 (same fields in v1beta1)

### `Membership`

- A membership within the Cloud Identity Groups API. A `Membership` defines a relationship between a `Group` and an entity belonging to that `Group`, referred to as a "member".
- Version: v1

### `Membership` (v1beta1)

- A membership within the Cloud Identity Groups API. A `Membership` defines a relationship between a `Group` and an entity belonging to that `Group`, referred to as a "member".
- Version: v1beta1

### `MembershipAdjacencyList`

- Membership graph's path information as an adjacency list.
- Version: v1 (same fields in v1beta1)

### `MembershipRelation`

- Message containing membership relation.
- Version: v1 (same fields in v1beta1)

### `MembershipRole`

- A membership role within the Cloud Identity Groups API. A `MembershipRole` defines the privileges granted to a `Membership`.
- Version: v1 (same fields in v1beta1)

### `MembershipRoleRestrictionEvaluation`

- The evaluated state of this restriction.
- Version: v1 (same fields in v1beta1)

### `ModifyMembershipRolesRequest`

- The request message for MembershipsService.ModifyMembershipRoles.
- Version: v1 (same fields in v1beta1)

### `ModifyMembershipRolesResponse`

- The response message for MembershipsService.ModifyMembershipRoles.
- Version: v1 (same fields in v1beta1)

### `MoveOrgMembershipRequest`

- The request message for OrgMembershipsService.MoveOrgMembership.
- Version: v1beta1

### `OidcIdpConfig`

- OIDC IDP (identity provider) configuration.
- Version: v1 (same fields in v1beta1)

### `OidcRpConfig`

- OIDC RP (relying party) configuration.
- Version: v1 (same fields in v1beta1)

### `OidcSsoInfo`

- Details that are applicable when `sso_mode` is set to `OIDC_SSO`.
- Version: v1 (same fields in v1beta1)

### `Operation`

- This resource represents a long-running operation that is the result of a network API call.
- Version: v1 (same fields in v1beta1)

### `OrgMembership`

- A membership in an OrgUnit. An `OrgMembership` defines a relationship between an `OrgUnit` and an entity belonging to that `OrgUnit`, referred to as a "member".
- Version: v1beta1

### `Policy`

- A Policy resource binds an instance of a single Setting with the scope of a PolicyQuery. The Setting instance will be applied to all entities that satisfy the query.
- Version: v1 (same fields in v1beta1)

### `PolicyConflict`

- Represents a policy value from a source that was not applied because a higher-priority source took precedence.
- Version: v1beta1

### `PolicyQuery`

- PolicyQuery
- Version: v1 (same fields in v1beta1)

### `PosixGroup`

- POSIX Group definition to represent a group in a POSIX compliant system. Caution: POSIX groups are deprecated. As of September 26, 2024, you can no longer create new POSIX groups. For more information, see https://cloud.google.com/identity/docs/deprecations/posix-groups
- Version: v1beta1

### `RestrictionEvaluation`

- The evaluated state of this restriction.
- Version: v1 (same fields in v1beta1)

### `RestrictionEvaluations`

- Evaluations of restrictions applied to parent group on this membership.
- Version: v1 (same fields in v1beta1)

### `RsaPublicKeyInfo`

- Information of a RSA public key.
- Version: v1 (same fields in v1beta1)

### `SamlIdpConfig`

- SAML IDP (identity provider) configuration.
- Version: v1 (same fields in v1beta1)

### `SamlSpConfig`

- SAML SP (service provider) configuration.
- Version: v1 (same fields in v1beta1)

### `SamlSsoInfo`

- Details that are applicable when `sso_mode` == `SAML_SSO`.
- Version: v1 (same fields in v1beta1)

### `SearchDirectGroupsResponse`

- The response message for MembershipsService.SearchDirectGroups.
- Version: v1 (same fields in v1beta1)

### `SearchGroupsResponse`

- The response message for GroupsService.SearchGroups.
- Version: v1 (same fields in v1beta1)

### `SearchTransitiveGroupsResponse`

- The response message for MembershipsService.SearchTransitiveGroups.
- Version: v1 (same fields in v1beta1)

### `SearchTransitiveMembershipsResponse`

- The response message for MembershipsService.SearchTransitiveMemberships.
- Version: v1 (same fields in v1beta1)

### `SecuritySettings`

- The definition of security settings.
- Version: v1 (same fields in v1beta1)

### `SendUserInvitationRequest`

- A request to send email for inviting target user corresponding to the UserInvitation.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Setting`

- Setting
- Version: v1 (same fields in v1beta1)

### `SignInBehavior`

- Controls sign-in behavior.
- Version: v1 (same fields in v1beta1)

### `Status`

- The `Status` type defines a logical error model that is suitable for different programming environments, including REST APIs and RPC APIs. It is used by gRPC (https://github.com/grpc). Each `Status` message contains three pieces of data: error code, error message, and error details. You can find out more about this error model and how to work with it in the API Design Guide (https://cloud.google.com/apis/design/errors).
- Version: v1 (same fields in v1beta1)

### `TransitiveMembershipRole`

- Message representing the role of a TransitiveMembership.
- Version: v1 (same fields in v1beta1)

### `UpdateGroupMetadata`

- Metadata for UpdateGroup LRO.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `UpdateInboundOidcSsoProfileOperationMetadata`

- LRO response metadata for InboundOidcSsoProfilesService.UpdateInboundOidcSsoProfile.
- Version: v1 (same fields in v1beta1)

### `UpdateInboundSamlSsoProfileOperationMetadata`

- LRO response metadata for InboundSamlSsoProfilesService.UpdateInboundSamlSsoProfile.
- Version: v1 (same fields in v1beta1)

### `UpdateInboundSsoAssignmentOperationMetadata`

- LRO response metadata for InboundSsoAssignmentsService.UpdateInboundSsoAssignment.
- Version: v1 (same fields in v1beta1)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `UpdateMembershipMetadata`

- Metadata for UpdateMembership LRO.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `UpdateMembershipRolesParams`

- The details of an update to a `MembershipRole`.
- Version: v1 (same fields in v1beta1)

### `UserInvitation`

- The `UserInvitation` resource represents an email that can be sent to an unmanaged user account inviting them to join the customer's Google Workspace or Cloud Identity account. An unmanaged account shares an email address domain with the Google Workspace or Cloud Identity account but is not managed by it yet. If the user accepts the `UserInvitation`, the user account will become managed.
- Version: v1 (same fields in v1beta1)

### `WindowsSpecificDeviceAttributes`

- Represents the Windows specific attributes of a Device.
- Version: v1beta1

### `WipeDeviceRequest`

- Request message for wiping all data on the device.
- Version: v1beta1

### `WipeDeviceResponse`

- Response message for wiping all data on the device.
- Version: v1beta1

### `WipeDeviceUserRequest`

- Request message for starting an account wipe on device.
- Version: v1beta1

### Shape of `AddIdpCredentialOperationMetadata`

Generated from the Discovery schema (not in the official docs); values show each field type, and the JSON shows the shape only (not a request to send as is):

```json
{
  "state": "string"
}
```

### Example `AddIdpCredentialOperationMetadata` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests).

```json
{
  "state": ""
}
```

## Options / Props

### `AddIdpCredentialOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `state` | string | State of this Operation Will be "awaiting-multi-party-approval" when the operation is deferred due to the target customer having enabled Multi-party approval for sensitive actions (https://support.google.com/a/answer/13790448). |

### `AddIdpCredentialRequest` fields

| Field | Type | Description |
|---|---|---|
| `pemData` | string | PEM encoded x509 certificate containing the public key for verifying IdP signatures. |

### `AllowlistedDomain` fields

| Field | Type | Description |
|---|---|---|
| `domain` | string | Required. Immutable. Name of the domain that is in the allowlist. e.g. "google.com" |
| `name` | string | Output only. Identifier. Resource name of the domain in the allowlist e.g. "allowlistedDomains/0184mhaj1smlusv" |

### `AndroidAttributes` fields

| Field | Type | Description |
|---|---|---|
| `ctsProfileMatch` | boolean | Whether the device passes Android CTS compliance. |
| `enabledUnknownSources` | boolean | Whether applications from unknown sources can be installed on device. |
| `hasPotentiallyHarmfulApps` | boolean | Whether any potentially harmful apps were detected on the device. |
| `ownerProfileAccount` | boolean | Whether this account is on an owner/primary profile. For phones, only true for owner profiles. Android 4+ devices can have secondary or restricted user profiles. |
| `ownershipPrivilege` | string enum | Ownership privileges on device. Values: `OWNERSHIP_PRIVILEGE_UNSPECIFIED`, `DEVICE_ADMINISTRATOR`, `PROFILE_OWNER`, `DEVICE_OWNER`. |
| `supportsWorkProfile` | boolean | Whether the device supports Android work profiles. If false, this service will not block access to corp data even if an administrator turns on the "Enforce Work Profile" policy. |
| `verifiedBoot` | boolean | Whether Android verified boot status is GREEN. |
| `verifyAppsEnabled` | boolean | Whether Google Play Protect Verify Apps is enabled. |

### `AntivirusInfo` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Output only. The display name of the anti-virus software. |
| `productGuid` | string | Output only. The GUID of the anti-virus product. |
| `productState` | string enum | Output only. The state of the anti-virus. Values: `PRODUCT_STATE_UNSPECIFIED`, `PRODUCT_STATE_ON`, `PRODUCT_STATE_OFF`, `PRODUCT_STATE_SNOOZED`, `PRODUCT_STATE_EXPIRED`. |

### `ApproveDeviceUserRequest` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer_id}`, where customer_id is the customer to whom the device belongs. |

### `ApproveDeviceUserResponse` fields

| Field | Type | Description |
|---|---|---|
| `deviceUser` | DeviceUser | Resultant DeviceUser object for the action. |

### `BlockDeviceUserRequest` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer_id}`, where customer_id is the customer to whom the device belongs. |

### `BlockDeviceUserResponse` fields

| Field | Type | Description |
|---|---|---|
| `deviceUser` | DeviceUser | Resultant DeviceUser object for the action. |

### `BrowserAttributes` fields

| Field | Type | Description |
|---|---|---|
| `chromeBrowserInfo` | BrowserInfo | Represents the current state of the Chrome browser attributes (https://cloud.google.com/access-context-manager/docs/browser-attributes) sent by the clients on the device, such as Endpoint Verification extension (https://chromewebstore.google.com/detail/endpoint-verification/callobklhcbilhphinckomhgkigmfocg?pli=1). |
| `chromeProfileId` | string | Chrome profile ID that is exposed by the Chrome API. It is unique for each device. |
| `lastProfileSyncTime` | string (google-datetime) | Timestamp in milliseconds since the Unix epoch when the profile/gcm id was last synced. |

### `BrowserInfo` fields

| Field | Type | Description |
|---|---|---|
| `browserManagementState` | string enum | Output only. Browser's management state. Values: `UNSPECIFIED`, `UNMANAGED`, `MANAGED_BY_OTHER_DOMAIN`, `PROFILE_MANAGED`, `BROWSER_MANAGED`. |
| `browserVersion` | string | Version of the request initiating browser. E.g. `91.0.4442.4`. |
| `isBuiltInDnsClientEnabled` | boolean | Current state of built-in DNS client (https://chromeenterprise.google/policies/#BuiltInDnsClientEnabled). |
| `isBulkDataEntryAnalysisEnabled` | boolean | Current state of bulk data analysis (https://chromeenterprise.google/policies/#OnBulkDataEntryEnterpriseConnector). Set to true if provider list from Chrome is non-empty. |
| `isChromeCleanupEnabled` | boolean | Deprecated: This field is not used for Chrome version 118 and later. Current state of Chrome Cleanup (https://chromeenterprise.google/policies/#ChromeCleanupEnabled). |
| `isChromeRemoteDesktopAppBlocked` | boolean | Current state of Chrome Remote Desktop app (https://chromeenterprise.google/policies/#URLBlocklist). |
| `isFileDownloadAnalysisEnabled` | boolean | Current state of file download analysis (https://chromeenterprise.google/policies/#OnFileDownloadedEnterpriseConnector). Set to true if provider list from Chrome is non-empty. |
| `isFileUploadAnalysisEnabled` | boolean | Current state of file upload analysis (https://chromeenterprise.google/policies/#OnFileAttachedEnterpriseConnector). Set to true if provider list from Chrome is non-empty. |
| `isRealtimeUrlCheckEnabled` | boolean | Current state of real-time URL check (https://chromeenterprise.google/policies/#EnterpriseRealTimeUrlCheckMode). Set to true if provider list from Chrome is non-empty. |
| `isSecurityEventAnalysisEnabled` | boolean | Current state of security event analysis (https://chromeenterprise.google/policies/#OnSecurityEventEnterpriseConnector). Set to true if provider list from Chrome is non-empty. |
| `isSiteIsolationEnabled` | boolean | Current state of site isolation (https://chromeenterprise.google/policies/?policy=IsolateOrigins). |
| `isThirdPartyBlockingEnabled` | boolean | Current state of third-party blocking (https://chromeenterprise.google/policies/#ThirdPartyBlockingEnabled). |
| `passwordProtectionWarningTrigger` | string enum | Current state of password protection trigger (https://chromeenterprise.google/policies/#PasswordProtectionWarningTrigger). Values: `PASSWORD_PROTECTION_TRIGGER_UNSPECIFIED`, `PROTECTION_OFF`, `PASSWORD_REUSE`, `PHISHING_REUSE`. |
| `policies` | `array<ChromePolicy>` | Output only. Chrome policies information for the browser as can be seen in chrome://policy. Full possibilities of policies can be consulted in Chrome Enterprise Policy List (https://chromeenterprise.google/policies/). |
| `safeBrowsingProtectionLevel` | string enum | Current state of Safe Browsing protection level (https://chromeenterprise.google/policies/#SafeBrowsingProtectionLevel). Values: `SAFE_BROWSING_LEVEL_UNSPECIFIED`, `DISABLED`, `STANDARD`, `ENHANCED`. |

### `CancelWipeDeviceRequest` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer_id}`, where customer_id is the customer to whom the device belongs. |

### `CancelWipeDeviceResponse` fields

| Field | Type | Description |
|---|---|---|
| `device` | Device | Resultant Device object for the action. Note that asset tags will not be returned in the device object. |

### `CancelWipeDeviceUserRequest` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer_id}`, where customer_id is the customer to whom the device belongs. |

### `CancelWipeDeviceUserResponse` fields

| Field | Type | Description |
|---|---|---|
| `deviceUser` | DeviceUser | Resultant DeviceUser object for the action. |

### `CertificateAttributes` fields

| Field | Type | Description |
|---|---|---|
| `certificateTemplate` | CertificateTemplate | The X.509 extension for CertificateTemplate. |
| `fingerprint` | string | The encoded certificate fingerprint. |
| `issuer` | string | The name of the issuer of this certificate. |
| `serialNumber` | string | Serial number of the certificate, Example: "123456789". |
| `subject` | string | The subject name of this certificate. |
| `thumbprint` | string | The certificate thumbprint. |
| `validationState` | string enum | Validation state of this certificate. Values: `CERTIFICATE_VALIDATION_STATE_UNSPECIFIED`, `VALIDATION_SUCCESSFUL`, `VALIDATION_FAILED`. |
| `validityExpirationTime` | string (google-datetime) | Certificate not valid at or after this timestamp. |
| `validityStartTime` | string (google-datetime) | Certificate not valid before this timestamp. |

### `CertificateTemplate` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | The template id of the template. Example: "1.3.6.1.4.1.311.21.8.15608621.11768144.5720724.16068415.6889630.81.2472537.7784047". |
| `majorVersion` | integer (int32) | The Major version of the template. Example: 100. |
| `minorVersion` | integer (int32) | The minor version of the template. Example: 12. |

### `CheckTransitiveMembershipResponse` fields

| Field | Type | Description |
|---|---|---|
| `hasMembership` | boolean | Response does not include the possible roles of a member since the behavior of this rpc is not all-or-nothing unlike the other rpcs. So, it may not be possible to list all the roles definitively, due to possible lack of authorization in some of the paths. |

### `ChromePolicy` fields

| Field | Type | Description |
|---|---|---|
| `conflicts` | `array<PolicyConflict>` | Output only. A list of other policy values for the same policy name that were not applied due to lower precedence. This field is empty if there were no conflicts. |
| `name` | string | Output only. The unique name of the Chrome policy. These names correspond to the policy names listed in Chrome Enterprise Policy List (https://chromeenterprise.google/policies/) |
| `scope` | string enum | Output only. The scope at which the \*applied\* policy value is set (USER or MACHINE). Values: `SCOPE_UNKNOWN`, `USER`, `MACHINE`. |
| `source` | string enum | Output only. The source from which the \*applied\* policy value originated. Values: `SOURCE_UNKNOWN`, `ENTERPRISE_DEFAULT`, `CLOUD`, `ACTIVE_DIRECTORY`, `DEVICE_LOCAL_ACCOUNT_OVERRIDE_DEPRECATED` (deprecated, see Notes), `PLATFORM`, `PRIORITY_CLOUD_DEPRECATED` (deprecated, see Notes), `MERGED`, `COMMAND_LINE`, `CLOUD_FROM_ASH`, `RESTRICTED_MANAGED_GUEST_SESSION_OVERRIDE`. |
| `value` | string | Output only. The currently applied value of the policy. The format depends on the policy type (e.g., boolean, string, JSON array/object). |

### `ClientState` fields

| Field | Type | Description |
|---|---|---|
| `assetTags` | `array<string>` | The caller can specify asset tags for this resource |
| `complianceState` | string enum | The compliance state of the resource as specified by the API client. Values: `COMPLIANCE_STATE_UNSPECIFIED`, `COMPLIANT`, `NON_COMPLIANT`. |
| `createTime` | string (google-datetime) | Output only. The time the client state data was created. |
| `customId` | string | This field may be used to store a unique identifier for the API resource within which these CustomAttributes are a field. |
| `etag` | string | The token that needs to be passed back for concurrency control in updates. Token needs to be passed back in UpdateRequest |
| `healthScore` | string enum | The Health score of the resource Values: `HEALTH_SCORE_UNSPECIFIED`, `VERY_POOR`, `POOR`, `NEUTRAL`, `GOOD`, `VERY_GOOD`. |
| `keyValuePairs` | `map<string, CustomAttributeValue>` | The map of key-value attributes stored by callers specific to a device. The total serialized length of this map may not exceed 10KB. No limit is placed on the number of attributes in a map. |
| `lastUpdateTime` | string (google-datetime) | Output only. The time the client state data was last updated. |
| `managed` | string enum | The management state of the resource as specified by the API client. Values: `MANAGED_STATE_UNSPECIFIED`, `MANAGED`, `UNMANAGED`. |
| `name` | string | Output only. Resource name (https://cloud.google.com/apis/design/resource_names) of the ClientState in format: `devices/{device_id}/deviceUsers/{device_user_id}/clientState/{partner_id}`, where partner_id corresponds to the partner storing the data. |
| `ownerType` | string enum | Output only. The owner of the ClientState Values: `OWNER_TYPE_UNSPECIFIED`, `OWNER_TYPE_CUSTOMER`, `OWNER_TYPE_PARTNER`. |
| `scoreReason` | string | A descriptive cause of the health score. |

### `CreateDeviceRequest` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer_id}`, where customer_id is the customer to whom the device belongs. |
| `device` | Device | Required. The device to be created. The name field within this device is ignored in the create method. A new name is created by the method, and returned within the response. Only the fields `device_type`, `serial_number` and `asset_tag` (if present) are used to create the device. All other fields are ignored. The `device_type` and `serial_number` fields are required. |

### `CreateInboundOidcSsoProfileOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `state` | string | State of this Operation Will be "awaiting-multi-party-approval" when the operation is deferred due to the target customer having enabled Multi-party approval for sensitive actions (https://support.google.com/a/answer/13790448). |

### `CreateInboundSamlSsoProfileOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `state` | string | State of this Operation Will be "awaiting-multi-party-approval" when the operation is deferred due to the target customer having enabled Multi-party approval for sensitive actions (https://support.google.com/a/answer/13790448). |

### `CustomAttributeValue` fields

| Field | Type | Description |
|---|---|---|
| `boolValue` | boolean | Represents a boolean value. |
| `numberValue` | number (double) | Represents a double value. |
| `stringValue` | string | Represents a string value. |

### `Device` fields

| Field | Type | Description |
|---|---|---|
| `androidSpecificAttributes` | AndroidAttributes | Output only. Attributes specific to Android devices. |
| `antivirusInfo` | `array<AntivirusInfo>` | Output only. Anti-virus information for the device. |
| `assetTag` | string | Asset tag of the device. |
| `basebandVersion` | string | Output only. Baseband version of the device. |
| `bootloaderVersion` | string | Output only. Device bootloader version. Example: 0.6.7. |
| `brand` | string | Output only. Device brand. Example: Samsung. |
| `browserProfiles` | `array<BrowserAttributes>` | Browser profiles on the device. This is a copy of the BrowserAttributes message defined in EndpointVerificationSpecificAttributes. We are replicating it here since EndpointVerification isn't the only client reporting browser profiles. |
| `buildNumber` | string | Output only. Build number of the device. |
| `clientTypes` | `array<string enum>` | List of the clients the device is reporting to. Values: `CLIENT_TYPE_UNSPECIFIED`, `DRIVE_FS`, `FUNDAMENTAL`, `ENDPOINT_VERIFICATION`, `WINDOWS_ADVANCED`, `GOOGLE_CREDENTIALS_PROVIDER_FOR_WINDOWS`. |
| `compromisedState` | string enum | Output only. Represents whether the Device is compromised. Values: `COMPROMISED_STATE_UNSPECIFIED`, `COMPROMISED`, `UNCOMPROMISED`. |
| `createTime` | string (google-datetime) | Output only. When the Company-Owned device was imported. This field is empty for BYOD devices. |
| `deviceId` | string | Unique identifier for the device. |
| `deviceType` | string enum | Output only. Type of device. Values: `DEVICE_TYPE_UNSPECIFIED`, `ANDROID`, `IOS`, `GOOGLE_SYNC`, `WINDOWS`, `MAC_OS`, `LINUX`, `CHROME_OS`, `GOOGLEBOOK`. |
| `enabledDeveloperOptions` | boolean | Output only. Whether developer options is enabled on device. |
| `enabledUsbDebugging` | boolean | Output only. Whether USB debugging is enabled on device. |
| `encryptionState` | string enum | Output only. Device encryption state. Values: `ENCRYPTION_STATE_UNSPECIFIED`, `UNSUPPORTED_BY_DEVICE`, `ENCRYPTED`, `NOT_ENCRYPTED`. |
| `endpointVerificationSpecificAttributes` | EndpointVerificationSpecificAttributes | Output only. Attributes specific to Endpoint Verification (https://cloud.google.com/endpoint-verification/docs/overview) devices. |
| `hostname` | string | Host name of the device. |
| `imei` | string | Output only. IMEI number of device if GSM device; empty otherwise. |
| `kernelVersion` | string | Output only. Kernel version of the device. |
| `lastSyncTime` | string (google-datetime) | Most recent time when device synced with this service. |
| `managementState` | string enum | Output only. Management state of the device Values: `MANAGEMENT_STATE_UNSPECIFIED`, `APPROVED`, `BLOCKED`, `PENDING`, `UNPROVISIONED`, `WIPING`, `WIPED`. |
| `manufacturer` | string | Output only. Device manufacturer. Example: Motorola. |
| `meid` | string | Output only. MEID number of device if CDMA device; empty otherwise. |
| `model` | string | Output only. Model name of device. Example: Pixel 3. |
| `name` | string | Output only. Resource name (https://cloud.google.com/apis/design/resource_names) of the Device in format: `devices/{device_id}`, where device_id is the unique id assigned to the Device. |
| `networkOperator` | string | Output only. Mobile or network operator of device, if available. |
| `osFirewallStatus` | string enum | Output only. OS firewall status of the device. Values: `OS_FIREWALL_STATUS_UNSPECIFIED`, `OS_FIREWALL_STATUS_UNKNOWN`, `OS_FIREWALL_STATUS_ENABLED`, `OS_FIREWALL_STATUS_DISABLED`. |
| `osVersion` | string | Output only. OS version of the device. Example: Android 8.1.0. |
| `otherAccounts` | `array<string>` | Output only. Domain name for Google accounts on device. Type for other accounts on device. On Android, will only be populated if \|ownership_privilege\| is \|PROFILE_OWNER\| or \|DEVICE_OWNER\|. Does not include the account signed in to the device policy app if that account's domain has only one account. Examples: "com.example", "xyz.com". |
| `ownerType` | string enum | Output only. Whether the device is owned by the company or an individual Values: `DEVICE_OWNERSHIP_UNSPECIFIED`, `COMPANY`, `BYOD`. |
| `releaseVersion` | string | Output only. OS release version. Example: 6.0. |
| `securityPatchTime` | string (google-datetime) | Output only. OS security patch update time on device. |
| `serialNumber` | string | Serial Number of device. Example: HT82V1A01076. |
| `unifiedDeviceId` | string | Output only. Unified device id of the device. |
| `wifiMacAddresses` | `array<string>` | WiFi MAC addresses of device. |
| `windowsSpecificDeviceAttributes` | WindowsSpecificDeviceAttributes | Output only. Attributes specific to Windows devices. |

### `DeviceUser` fields

| Field | Type | Description |
|---|---|---|
| `compromisedState` | string enum | Compromised State of the DeviceUser object Values: `COMPROMISED_STATE_UNSPECIFIED`, `COMPROMISED`, `NOT_COMPROMISED`. |
| `createTime` | string (google-datetime) | When the user first signed in to the device |
| `firstSyncTime` | string (google-datetime) | Output only. Most recent time when user registered with this service. |
| `languageCode` | string | Output only. Default locale used on device, in IETF BCP-47 format. |
| `lastSyncTime` | string (google-datetime) | Output only. Last time when user synced with policies. |
| `managementState` | string enum | Output only. Management state of the user on the device. Values: `MANAGEMENT_STATE_UNSPECIFIED`, `WIPING`, `WIPED`, `APPROVED`, `BLOCKED`, `PENDING_APPROVAL`, `UNENROLLED`. |
| `name` | string | Output only. Resource name (https://cloud.google.com/apis/design/resource_names) of the DeviceUser in format: `devices/{device_id}/deviceUsers/{device_user_id}`, where `device_user_id` uniquely identifies a user's use of a device. |
| `passwordState` | string enum | Password state of the DeviceUser object Values: `PASSWORD_STATE_UNSPECIFIED`, `PASSWORD_SET`, `PASSWORD_NOT_SET`. |
| `userAgent` | string | Output only. User agent on the device for this specific user |
| `userEmail` | string | Email address of the user registered on the device. |

### `DsaPublicKeyInfo` fields

| Field | Type | Description |
|---|---|---|
| `keySize` | integer (int32) | Key size in bits (size of parameter P). |

### `DynamicGroupMetadata` fields

| Field | Type | Description |
|---|---|---|
| `queries` | `array<DynamicGroupQuery>` | Memberships will be the union of all queries. Only one entry with USER resource is currently supported. Customers can create up to 500 dynamic groups. |
| `status` | DynamicGroupStatus | Output only. Status of the dynamic group. |

### `DynamicGroupQuery` fields

| Field | Type | Description |
|---|---|---|
| `query` | string | Query that determines the memberships of the dynamic group. Examples: All users with at least one `organizations.department` of engineering. `user.organizations.exists(org, org.department=='engineering')` All users with at least one location that has `area` of `foo` and `building_id` of `bar`. `user.locations.exists(loc, loc.area=='foo' && loc.building_id=='bar')` All users with any variation of the name John Doe (case-insensitive queries add `equalsIgnoreCase()` to the value being queried). `user.name.value.equalsIgnoreCase('jOhn DoE')` |
| `resourceType` | string enum | Resource type for the Dynamic Group Query Values: `RESOURCE_TYPE_UNSPECIFIED`, `USER`. |

### `DynamicGroupStatus` fields

| Field | Type | Description |
|---|---|---|
| `status` | string enum | Status of the dynamic group. Values: `STATUS_UNSPECIFIED`, `UP_TO_DATE`, `UPDATING_MEMBERSHIPS`, `INVALID_QUERY`. |
| `statusTime` | string (google-datetime) | The latest time at which the dynamic group is guaranteed to be in the given status. If status is `UP_TO_DATE`, the latest time at which the dynamic group was confirmed to be up-to-date. If status is `UPDATING_MEMBERSHIPS`, the time at which dynamic group was created. |

### `EndpointVerificationSpecificAttributes` fields

| Field | Type | Description |
|---|---|---|
| `additionalSignals` | `map<string, any>` | Additional signals (https://cloud.google.com/endpoint-verification/docs/device-information) reported by Endpoint Verification. It includes the following attributes: \* Non-configurable attributes: hotfixes, av_installed, av_enabled, windows_domain_name, is_os_native_firewall_enabled, and is_secure_boot_enabled. \* Configurable attributes (https://cloud.google.com/endpoint-verification/docs/collect-config-attributes): file, folder, and binary attributes; registry entries; and properties in a plist. |
| `browserAttributes` | `array<BrowserAttributes>` | Details of browser profiles reported by Endpoint Verification. |
| `certificateAttributes` | `array<CertificateAttributes>` | Details of certificates. |

### `EntityKey` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | The ID of the entity. For Google-managed entities, the `id` should be the email address of an existing group or user. Email addresses need to adhere to name guidelines for users and groups (https://support.google.com/a/answer/9193374). For external-identity-mapped entities, the `id` must be a string conforming to the Identity Source's requirements. Must be unique within a `namespace`. |
| `namespace` | string | The namespace in which the entity exists. If not specified, the `EntityKey` represents a Google-managed entity such as a Google user or a Google Group. If specified, the `EntityKey` represents an external-identity-mapped group. The namespace must correspond to an identity source created in Admin Console and must be in the form of `identitysources/{identity_source}`. |

### `ExpiryDetail` fields

| Field | Type | Description |
|---|---|---|
| `expireTime` | string (google-datetime) | The time at which the `MembershipRole` will expire. |

### `ExternalId` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Required. The unique identifier assigned by the external identity provider. The API does not enforce unique IDs across entities, but clients \*\*must\*\* ensure IDs are unique within their namespace. |
| `namespace` | string | Required. The namespace in which the entity exists. The only supported namespace is `system/external`. |

### `GetMembershipGraphResponse` fields

| Field | Type | Description |
|---|---|---|
| `adjacencyList` | `array<MembershipAdjacencyList>` | The membership graph's path information represented as an adjacency list. |
| `groups` | `array<Group>` (definitions by version: [`Group` (v1)](#group), [`Group` (v1beta1)](#group-v1beta1)) | The resources representing each group in the adjacency list. Each group in this list can be correlated to a 'group' of the MembershipAdjacencyList using the 'name' of the Group resource. |

### `GoogleAppsCloudidentityDevicesV1AndroidAttributes` fields

| Field | Type | Description |
|---|---|---|
| `ctsProfileMatch` | boolean | Whether the device passes Android CTS compliance. |
| `enabledUnknownSources` | boolean | Whether applications from unknown sources can be installed on device. |
| `hasPotentiallyHarmfulApps` | boolean | Whether any potentially harmful apps were detected on the device. |
| `ownerProfileAccount` | boolean | Whether this account is on an owner/primary profile. For phones, only true for owner profiles. Android 4+ devices can have secondary or restricted user profiles. |
| `ownershipPrivilege` | string enum | Ownership privileges on device. Values: `OWNERSHIP_PRIVILEGE_UNSPECIFIED`, `DEVICE_ADMINISTRATOR`, `PROFILE_OWNER`, `DEVICE_OWNER`. |
| `supportsWorkProfile` | boolean | Whether device supports Android work profiles. If false, this service will not block access to corp data even if an administrator turns on the "Enforce Work Profile" policy. |
| `verifiedBoot` | boolean | Whether Android verified boot status is GREEN. |
| `verifyAppsEnabled` | boolean | Whether Google Play Protect Verify Apps is enabled. |

### `GoogleAppsCloudidentityDevicesV1ApproveDeviceUserRequest` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer}`, where customer is the customer to whom the device belongs. |

### `GoogleAppsCloudidentityDevicesV1ApproveDeviceUserResponse` fields

| Field | Type | Description |
|---|---|---|
| `deviceUser` | GoogleAppsCloudidentityDevicesV1DeviceUser | Resultant DeviceUser object for the action. |

### `GoogleAppsCloudidentityDevicesV1BlockDeviceUserRequest` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer}`, where customer is the customer to whom the device belongs. |

### `GoogleAppsCloudidentityDevicesV1BlockDeviceUserResponse` fields

| Field | Type | Description |
|---|---|---|
| `deviceUser` | GoogleAppsCloudidentityDevicesV1DeviceUser | Resultant DeviceUser object for the action. |

### `GoogleAppsCloudidentityDevicesV1BrowserAttributes` fields

| Field | Type | Description |
|---|---|---|
| `chromeBrowserInfo` | GoogleAppsCloudidentityDevicesV1BrowserInfo | Represents the current state of the Chrome browser attributes (https://cloud.google.com/access-context-manager/docs/browser-attributes) sent by the Endpoint Verification extension (https://chromewebstore.google.com/detail/endpoint-verification/callobklhcbilhphinckomhgkigmfocg?pli=1). |
| `chromeProfileId` | string | Chrome profile ID that is exposed by the Chrome API. It is unique for each device. |
| `lastProfileSyncTime` | string (google-datetime) | Timestamp in milliseconds since the Unix epoch when the profile/gcm id was last synced. |

### `GoogleAppsCloudidentityDevicesV1BrowserInfo` fields

| Field | Type | Description |
|---|---|---|
| `browserManagementState` | string enum | Output only. Browser's management state. Values: `UNSPECIFIED`, `UNMANAGED`, `MANAGED_BY_OTHER_DOMAIN`, `PROFILE_MANAGED`, `BROWSER_MANAGED`. |
| `browserVersion` | string | Version of the request initiating browser. E.g. `91.0.4442.4`. |
| `isBuiltInDnsClientEnabled` | boolean | Current state of built-in DNS client (https://chromeenterprise.google/policies/#BuiltInDnsClientEnabled). |
| `isBulkDataEntryAnalysisEnabled` | boolean | Current state of bulk data analysis (https://chromeenterprise.google/policies/#OnBulkDataEntryEnterpriseConnector). Set to true if provider list from Chrome is non-empty. |
| `isChromeCleanupEnabled` | boolean | Deprecated: This field is not used for Chrome version 118 and later. Current state of Chrome Cleanup (https://chromeenterprise.google/policies/#ChromeCleanupEnabled). |
| `isChromeRemoteDesktopAppBlocked` | boolean | Current state of Chrome Remote Desktop app (https://chromeenterprise.google/policies/#URLBlocklist). |
| `isFileDownloadAnalysisEnabled` | boolean | Current state of file download analysis (https://chromeenterprise.google/policies/#OnFileDownloadedEnterpriseConnector). Set to true if provider list from Chrome is non-empty. |
| `isFileUploadAnalysisEnabled` | boolean | Current state of file upload analysis (https://chromeenterprise.google/policies/#OnFileAttachedEnterpriseConnector). Set to true if provider list from Chrome is non-empty. |
| `isRealtimeUrlCheckEnabled` | boolean | Current state of real-time URL check (https://chromeenterprise.google/policies/#EnterpriseRealTimeUrlCheckMode). Set to true if provider list from Chrome is non-empty. |
| `isSecurityEventAnalysisEnabled` | boolean | Current state of security event analysis (https://chromeenterprise.google/policies/#OnSecurityEventEnterpriseConnector). Set to true if provider list from Chrome is non-empty. |
| `isSiteIsolationEnabled` | boolean | Current state of site isolation (https://chromeenterprise.google/policies/?policy=IsolateOrigins). |
| `isThirdPartyBlockingEnabled` | boolean | Current state of third-party blocking (https://chromeenterprise.google/policies/#ThirdPartyBlockingEnabled). |
| `passwordProtectionWarningTrigger` | string enum | Current state of password protection trigger (https://chromeenterprise.google/policies/#PasswordProtectionWarningTrigger). Values: `PASSWORD_PROTECTION_TRIGGER_UNSPECIFIED`, `PROTECTION_OFF`, `PASSWORD_REUSE`, `PHISHING_REUSE`. |
| `safeBrowsingProtectionLevel` | string enum | Current state of Safe Browsing protection level (https://chromeenterprise.google/policies/#SafeBrowsingProtectionLevel). Values: `SAFE_BROWSING_LEVEL_UNSPECIFIED`, `DISABLED`, `STANDARD`, `ENHANCED`. |

### `GoogleAppsCloudidentityDevicesV1CancelWipeDeviceRequest` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer}`, where customer is the customer to whom the device belongs. |

### `GoogleAppsCloudidentityDevicesV1CancelWipeDeviceResponse` fields

| Field | Type | Description |
|---|---|---|
| `device` | GoogleAppsCloudidentityDevicesV1Device | Resultant Device object for the action. Note that asset tags will not be returned in the device object. |

### `GoogleAppsCloudidentityDevicesV1CancelWipeDeviceUserRequest` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer}`, where customer is the customer to whom the device belongs. |

### `GoogleAppsCloudidentityDevicesV1CancelWipeDeviceUserResponse` fields

| Field | Type | Description |
|---|---|---|
| `deviceUser` | GoogleAppsCloudidentityDevicesV1DeviceUser | Resultant DeviceUser object for the action. |

### `GoogleAppsCloudidentityDevicesV1CertificateAttributes` fields

| Field | Type | Description |
|---|---|---|
| `certificateTemplate` | GoogleAppsCloudidentityDevicesV1CertificateTemplate | The X.509 extension for CertificateTemplate. |
| `fingerprint` | string | The encoded certificate fingerprint. |
| `issuer` | string | The name of the issuer of this certificate. |
| `serialNumber` | string | Serial number of the certificate, Example: "123456789". |
| `subject` | string | The subject name of this certificate. |
| `thumbprint` | string | The certificate thumbprint. |
| `validationState` | string enum | Output only. Validation state of this certificate. Values: `CERTIFICATE_VALIDATION_STATE_UNSPECIFIED`, `VALIDATION_SUCCESSFUL`, `VALIDATION_FAILED`. |
| `validityExpirationTime` | string (google-datetime) | Certificate not valid at or after this timestamp. |
| `validityStartTime` | string (google-datetime) | Certificate not valid before this timestamp. |

### `GoogleAppsCloudidentityDevicesV1CertificateTemplate` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | The template id of the template. Example: "1.3.6.1.4.1.311.21.8.15608621.11768144.5720724.16068415.6889630.81.2472537.7784047". |
| `majorVersion` | integer (int32) | The Major version of the template. Example: 100. |
| `minorVersion` | integer (int32) | The minor version of the template. Example: 12. |

### `GoogleAppsCloudidentityDevicesV1ClientState` fields

| Field | Type | Description |
|---|---|---|
| `assetTags` | `array<string>` | The caller can specify asset tags for this resource |
| `complianceState` | string enum | The compliance state of the resource as specified by the API client. Values: `COMPLIANCE_STATE_UNSPECIFIED`, `COMPLIANT`, `NON_COMPLIANT`. |
| `createTime` | string (google-datetime) | Output only. The time the client state data was created. |
| `customId` | string | This field may be used to store a unique identifier for the API resource within which these CustomAttributes are a field. |
| `etag` | string | The token that needs to be passed back for concurrency control in updates. Token needs to be passed back in UpdateRequest |
| `healthScore` | string enum | The Health score of the resource. The Health score is the callers specification of the condition of the device from a usability point of view. For example, a third-party device management provider may specify a health score based on its compliance with organizational policies. Values: `HEALTH_SCORE_UNSPECIFIED`, `VERY_POOR`, `POOR`, `NEUTRAL`, `GOOD`, `VERY_GOOD`. |
| `keyValuePairs` | `map<string, GoogleAppsCloudidentityDevicesV1CustomAttributeValue>` | The map of key-value attributes stored by callers specific to a device. The total serialized length of this map may not exceed 10KB. No limit is placed on the number of attributes in a map. |
| `lastUpdateTime` | string (google-datetime) | Output only. The time the client state data was last updated. |
| `managed` | string enum | The management state of the resource as specified by the API client. Values: `MANAGED_STATE_UNSPECIFIED`, `MANAGED`, `UNMANAGED`. |
| `name` | string | Output only. Resource name (https://cloud.google.com/apis/design/resource_names) of the ClientState in format: `devices/{device}/deviceUsers/{device_user}/clientState/{partner}`, where partner corresponds to the partner storing the data. For partners belonging to the "BeyondCorp Alliance", this is the partner ID specified to you by Google. For all other callers, this is a string of the form: `{customer}-suffix`, where `customer` is your customer ID. The \*suffix\* is any string the caller specifies. This string will be displayed verbatim in the administration console. This suffix is used in setting up Custom Access Levels in Context-Aware Access. Your organization's customer ID can be obtained from the URL: `GET https://www.googleapis.com/admin/directory/v1/customers/my_customer` The `id` field in the response contains the customer ID starting with the letter 'C'. The customer ID to be used in this API is the string after the letter 'C' (not including 'C') |
| `ownerType` | string enum | Output only. The owner of the ClientState Values: `OWNER_TYPE_UNSPECIFIED`, `OWNER_TYPE_CUSTOMER`, `OWNER_TYPE_PARTNER`. |
| `scoreReason` | string | A descriptive cause of the health score. |

### `GoogleAppsCloudidentityDevicesV1CustomAttributeValue` fields

| Field | Type | Description |
|---|---|---|
| `boolValue` | boolean | Represents a boolean value. |
| `numberValue` | number (double) | Represents a double value. |
| `stringValue` | string | Represents a string value. |

### `GoogleAppsCloudidentityDevicesV1Device` fields

| Field | Type | Description |
|---|---|---|
| `androidSpecificAttributes` | GoogleAppsCloudidentityDevicesV1AndroidAttributes | Output only. Attributes specific to Android devices. |
| `assetTag` | string | Asset tag of the device. |
| `basebandVersion` | string | Output only. Baseband version of the device. |
| `bootloaderVersion` | string | Output only. Device bootloader version. Example: 0.6.7. |
| `brand` | string | Output only. Device brand. Example: Samsung. |
| `buildNumber` | string | Output only. Build number of the device. |
| `compromisedState` | string enum | Output only. Represents whether the Device is compromised. Values: `COMPROMISED_STATE_UNSPECIFIED`, `COMPROMISED`, `UNCOMPROMISED`. |
| `createTime` | string (google-datetime) | Output only. When the Company-Owned device was imported. This field is empty for BYOD devices. |
| `deviceId` | string | Unique identifier for the device. |
| `deviceType` | string enum | Output only. Type of device. Values: `DEVICE_TYPE_UNSPECIFIED`, `ANDROID`, `IOS`, `GOOGLE_SYNC`, `WINDOWS`, `MAC_OS`, `LINUX`, `CHROME_OS`, `GOOGLEBOOK`. |
| `enabledDeveloperOptions` | boolean | Output only. Whether developer options is enabled on device. |
| `enabledUsbDebugging` | boolean | Output only. Whether USB debugging is enabled on device. |
| `encryptionState` | string enum | Output only. Device encryption state. Values: `ENCRYPTION_STATE_UNSPECIFIED`, `UNSUPPORTED_BY_DEVICE`, `ENCRYPTED`, `NOT_ENCRYPTED`. |
| `endpointVerificationSpecificAttributes` | GoogleAppsCloudidentityDevicesV1EndpointVerificationSpecificAttributes | Output only. Attributes specific to Endpoint Verification (https://cloud.google.com/endpoint-verification/docs/overview) devices. |
| `hostname` | string | Host name of the device. |
| `imei` | string | Output only. IMEI number of device if GSM device; empty otherwise. |
| `kernelVersion` | string | Output only. Kernel version of the device. |
| `lastSyncTime` | string (google-datetime) | Most recent time when device synced with this service. |
| `managementState` | string enum | Output only. Management state of the device Values: `MANAGEMENT_STATE_UNSPECIFIED`, `APPROVED`, `BLOCKED`, `PENDING`, `UNPROVISIONED`, `WIPING`, `WIPED`. |
| `manufacturer` | string | Output only. Device manufacturer. Example: Motorola. |
| `meid` | string | Output only. MEID number of device if CDMA device; empty otherwise. |
| `model` | string | Output only. Model name of device. Example: Pixel 3. |
| `name` | string | Output only. Resource name (https://cloud.google.com/apis/design/resource_names) of the Device in format: `devices/{device}`, where device is the unique id assigned to the Device. Important: Device API scopes require that you use domain-wide delegation to access the API. For more information, see Set up the Devices API (https://cloud.google.com/identity/docs/how-to/setup-devices). |
| `networkOperator` | string | Output only. Mobile or network operator of device, if available. |
| `osVersion` | string | Output only. OS version of the device. Example: Android 8.1.0. |
| `otherAccounts` | `array<string>` | Output only. Domain name for Google accounts on device. Type for other accounts on device. On Android, will only be populated if \|ownership_privilege\| is \|PROFILE_OWNER\| or \|DEVICE_OWNER\|. Does not include the account signed in to the device policy app if that account's domain has only one account. Examples: "com.example", "xyz.com". |
| `ownerType` | string enum | Output only. Whether the device is owned by the company or an individual Values: `DEVICE_OWNERSHIP_UNSPECIFIED`, `COMPANY`, `BYOD`. |
| `releaseVersion` | string | Output only. OS release version. Example: 6.0. |
| `securityPatchTime` | string (google-datetime) | Output only. OS security patch update time on device. |
| `serialNumber` | string | Serial Number of device. Example: HT82V1A01076. |
| `unifiedDeviceId` | string | Output only. Unified device id of the device. |
| `wifiMacAddresses` | `array<string>` | WiFi MAC addresses of device. |

### `GoogleAppsCloudidentityDevicesV1DeviceUser` fields

| Field | Type | Description |
|---|---|---|
| `compromisedState` | string enum | Compromised State of the DeviceUser object Values: `COMPROMISED_STATE_UNSPECIFIED`, `COMPROMISED`, `NOT_COMPROMISED`. |
| `createTime` | string (google-datetime) | When the user first signed in to the device |
| `firstSyncTime` | string (google-datetime) | Output only. Most recent time when user registered with this service. |
| `languageCode` | string | Output only. Default locale used on device, in IETF BCP-47 format. |
| `lastSyncTime` | string (google-datetime) | Output only. Last time when user synced with policies. |
| `managementState` | string enum | Output only. Management state of the user on the device. Values: `MANAGEMENT_STATE_UNSPECIFIED`, `WIPING`, `WIPED`, `APPROVED`, `BLOCKED`, `PENDING_APPROVAL`, `UNENROLLED`. |
| `name` | string | Output only. Resource name (https://cloud.google.com/apis/design/resource_names) of the DeviceUser in format: `devices/{device}/deviceUsers/{device_user}`, where `device_user` uniquely identifies a user's use of a device. |
| `passwordState` | string enum | Password state of the DeviceUser object Values: `PASSWORD_STATE_UNSPECIFIED`, `PASSWORD_SET`, `PASSWORD_NOT_SET`. |
| `userAgent` | string | Output only. User agent on the device for this specific user |
| `userEmail` | string | Email address of the user registered on the device. |

### `GoogleAppsCloudidentityDevicesV1EndpointVerificationSpecificAttributes` fields

| Field | Type | Description |
|---|---|---|
| `additionalSignals` | `map<string, any>` | Additional signals (https://cloud.google.com/endpoint-verification/docs/device-information) reported by Endpoint Verification. It includes the following attributes: \* Non-configurable attributes: hotfixes, av_installed, av_enabled, windows_domain_name, is_os_native_firewall_enabled, and is_secure_boot_enabled. \* Configurable attributes (https://cloud.google.com/endpoint-verification/docs/collect-config-attributes): file, folder, and binary attributes; registry entries; and properties in a plist. |
| `browserAttributes` | `array<GoogleAppsCloudidentityDevicesV1BrowserAttributes>` | Details of browser profiles reported by Endpoint Verification. |
| `certificateAttributes` | `array<GoogleAppsCloudidentityDevicesV1CertificateAttributes>` | Details of certificates. |

### `GoogleAppsCloudidentityDevicesV1ListClientStatesResponse` fields

| Field | Type | Description |
|---|---|---|
| `clientStates` | `array<GoogleAppsCloudidentityDevicesV1ClientState>` | Client states meeting the list restrictions. |
| `nextPageToken` | string | Token to retrieve the next page of results. Empty if there are no more results. |

### `GoogleAppsCloudidentityDevicesV1ListDeviceUsersResponse` fields

| Field | Type | Description |
|---|---|---|
| `deviceUsers` | `array<GoogleAppsCloudidentityDevicesV1DeviceUser>` | Devices meeting the list restrictions. |
| `nextPageToken` | string | Token to retrieve the next page of results. Empty if there are no more results. |

### `GoogleAppsCloudidentityDevicesV1ListDevicesResponse` fields

| Field | Type | Description |
|---|---|---|
| `devices` | `array<GoogleAppsCloudidentityDevicesV1Device>` | Devices meeting the list restrictions. |
| `nextPageToken` | string | Token to retrieve the next page of results. Empty if there are no more results. |

### `GoogleAppsCloudidentityDevicesV1LookupSelfDeviceUsersResponse` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | The customer resource name that may be passed back to other Devices API methods such as List, Get, etc. |
| `names` | `array<string>` | Resource names (https://cloud.google.com/apis/design/resource_names) of the DeviceUsers in the format: `devices/{device}/deviceUsers/{user_resource}`, where device is the unique ID assigned to a Device and user_resource is the unique user ID |
| `nextPageToken` | string | Token to retrieve the next page of results. Empty if there are no more results. |

### `GoogleAppsCloudidentityDevicesV1WipeDeviceRequest` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer}`, where customer is the customer to whom the device belongs. |
| `removeResetLock` | boolean | Optional. Specifies if a user is able to factory reset a device after a Device Wipe. On iOS, this is called "Activation Lock", while on Android, this is known as "Factory Reset Protection". If true, this protection will be removed from the device, so that a user can successfully factory reset. If false, the setting is untouched on the device. |

### `GoogleAppsCloudidentityDevicesV1WipeDeviceResponse` fields

| Field | Type | Description |
|---|---|---|
| `device` | GoogleAppsCloudidentityDevicesV1Device | Resultant Device object for the action. Note that asset tags will not be returned in the device object. |

### `GoogleAppsCloudidentityDevicesV1WipeDeviceUserRequest` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer}`, where customer is the customer to whom the device belongs. |

### `GoogleAppsCloudidentityDevicesV1WipeDeviceUserResponse` fields

| Field | Type | Description |
|---|---|---|
| `deviceUser` | GoogleAppsCloudidentityDevicesV1DeviceUser | Resultant DeviceUser object for the action. |

### `Group` fields

| Field | Type | Description |
|---|---|---|
| `additionalGroupKeys` | `array<EntityKey>` | Output only. Additional group keys associated with the Group. |
| `createTime` | string (google-datetime) | Output only. The time when the `Group` was created. |
| `description` | string | An extended description to help users determine the purpose of a `Group`. Must not be longer than 4,096 characters. |
| `displayName` | string | The display name of the `Group`. |
| `dynamicGroupMetadata` | DynamicGroupMetadata | Optional. Dynamic group metadata like queries and status. |
| `externalIds` | `array<ExternalId>` | Optional. External identifiers associated with the `Group`. Allows external identity providers and directory sync tools link their native unique identifiers with this group. The only supported namespace is `system/external`. |
| `groupKey` | EntityKey | Required. The `EntityKey` of the `Group`. |
| `labels` | `map<string, string>` | Required. One or more label entries that apply to the Group. Labels contain a key with an empty value. Google Groups are the default type of group and have a label with a key of `cloudidentity.googleapis.com/groups.discussion_forum` and an empty value. Existing Google Groups can have an additional label with a key of `cloudidentity.googleapis.com/groups.security` and an empty value added to them. \*\*This is an immutable change and the security label cannot be removed once added.\*\* Dynamic groups have a label with a key of `cloudidentity.googleapis.com/groups.dynamic`. Identity-mapped groups for Cloud Search have a label with a key of `system/groups/external` and an empty value. Google Groups can be locked (https://support.google.com/a?p=locked-groups). To lock a group, add a label with a key of `cloudidentity.googleapis.com/groups.locked` and an empty value. Doing so locks the group. To unlock the group, remove this label. |
| `name` | string | Output only. The resource name (https://cloud.google.com/apis/design/resource_names) of the `Group`. Shall be of the form `groups/{group}`. |
| `parent` | string | Required. Immutable. The resource name of the entity under which this `Group` resides in the Cloud Identity resource hierarchy. Must be of the form `identitysources/{identity_source}` for external identity-mapped groups (https://support.google.com/a/answer/9039510) or `customers/{customer_id}` for Google Groups. The `customer_id` must begin with "C" (for example, 'C046psxkn'). Find your customer ID. (https://support.google.com/cloudidentity/answer/10070793) |
| `updateTime` | string (google-datetime) | Output only. The time when the `Group` was last updated. |

### `Group` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `additionalGroupKeys` | `array<EntityKey>` | Output only. Additional group keys associated with the Group. |
| `createTime` | string (google-datetime) | Output only. The time when the `Group` was created. |
| `description` | string | An extended description to help users determine the purpose of a `Group`. Must not be longer than 4,096 characters. |
| `displayName` | string | The display name of the `Group`. |
| `dynamicGroupMetadata` | DynamicGroupMetadata | Optional. Dynamic group metadata like queries and status. |
| `externalIds` | `array<ExternalId>` | Optional. External identifiers associated with the `Group`. Enables external identity providers and directory sync tools to link their native unique identifiers with this group. Currently, the only allowable namespace is `"system/external"`. |
| `groupKey` | EntityKey | Required. The `EntityKey` of the `Group`. |
| `labels` | `map<string, string>` | Required. One or more label entries that apply to the Group. Labels contain a key with an empty value. Google Groups are the default type of group and have a label with a key of `cloudidentity.googleapis.com/groups.discussion_forum` and an empty value. Existing Google Groups can have an additional label with a key of `cloudidentity.googleapis.com/groups.security` and an empty value added to them. \*\*This is an immutable change and the security label cannot be removed once added.\*\* Dynamic groups have a label with a key of `cloudidentity.googleapis.com/groups.dynamic`. Identity-mapped groups for Cloud Search have a label with a key of `system/groups/external` and an empty value. Google Groups can be locked (https://support.google.com/a?p=locked-groups). To lock a group, add a label with a key of `cloudidentity.googleapis.com/groups.locked` and an empty value. Doing so locks the group. To unlock the group, remove this label. |
| `name` | string | Output only. The resource name (https://cloud.google.com/apis/design/resource_names) of the `Group`. Shall be of the form `groups/{group_id}`. |
| `parent` | string | Required. Immutable. The resource name of the entity under which this `Group` resides in the Cloud Identity resource hierarchy. Must be of the form `identitysources/{identity_source}` for external identity-mapped groups (https://support.google.com/a/answer/9039510) or `customers/{customer_id}` for Google Groups. The `customer_id` must begin with "C" (for example, 'C046psxkn'). Find your customer ID. (https://support.google.com/cloudidentity/answer/10070793) |
| `posixGroups` | `array<PosixGroup>` | Optional. The POSIX groups associated with the `Group`. |
| `updateTime` | string (google-datetime) | Output only. The time when the `Group` was last updated. |

### `GroupRelation` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Display name for this group. |
| `group` | string | Resource name for this group. |
| `groupKey` | EntityKey | Entity key has an id and a namespace. In case of discussion forums, the id will be an email address without a namespace. |
| `labels` | `map<string, string>` | Labels for Group resource. |
| `relationType` | string enum | The relation between the member and the transitive group. Values: `RELATION_TYPE_UNSPECIFIED`, `DIRECT`, `INDIRECT`, `DIRECT_AND_INDIRECT`. |
| `roles` | `array<TransitiveMembershipRole>` | Membership roles of the member for the group. |

### `IdpCredential` fields

| Field | Type | Description |
|---|---|---|
| `dsaKeyInfo` | DsaPublicKeyInfo | Output only. Information of a DSA public key. |
| `name` | string | Output only. Resource name (https://cloud.google.com/apis/design/resource_names) of the credential. |
| `rsaKeyInfo` | RsaPublicKeyInfo | Output only. Information of a RSA public key. |
| `updateTime` | string (google-datetime) | Output only. Time when the `IdpCredential` was last updated. |

### `InboundOidcSsoProfile` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | Immutable. The customer. For example: `customers/C0123abc`. |
| `displayName` | string | Human-readable name of the OIDC SSO profile. |
| `idpConfig` | OidcIdpConfig | OIDC identity provider configuration. |
| `name` | string | Output only. Resource name (https://cloud.google.com/apis/design/resource_names) of the OIDC SSO profile. |
| `rpConfig` | OidcRpConfig | OIDC relying party (RP) configuration for this OIDC SSO profile. These are the RP details provided by Google that should be configured on the corresponding identity provider. |

### `InboundSamlSsoProfile` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | Immutable. The customer. For example: `customers/C0123abc`. |
| `displayName` | string | Human-readable name of the SAML SSO profile. |
| `idpConfig` | SamlIdpConfig | SAML identity provider configuration. |
| `name` | string | Output only. Resource name (https://cloud.google.com/apis/design/resource_names) of the SAML SSO profile. |
| `spConfig` | SamlSpConfig | SAML service provider configuration for this SAML SSO profile. These are the service provider details provided by Google that should be configured on the corresponding identity provider. |

### `InboundSsoAssignment` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | Immutable. The customer. For example: `customers/C0123abc`. |
| `name` | string | Output only. Resource name (https://cloud.google.com/apis/design/resource_names) of the Inbound SSO Assignment. |
| `oidcSsoInfo` | OidcSsoInfo | OpenID Connect SSO details. Must be set if and only if `sso_mode` is set to `OIDC_SSO`. |
| `rank` | integer (int32) | Must be zero (which is the default value so it can be omitted) for assignments with `target_org_unit` set and must be greater-than-or-equal-to one for assignments with `target_group` set. |
| `samlSsoInfo` | SamlSsoInfo | SAML SSO details. Must be set if and only if `sso_mode` is set to `SAML_SSO`. |
| `signInBehavior` | SignInBehavior | Assertions about users assigned to an IdP will always be accepted from that IdP. This controls whether/when Google should redirect a user to the IdP. Unset (defaults) is the recommended configuration. |
| `ssoMode` | string enum | Inbound SSO behavior. Values: `SSO_MODE_UNSPECIFIED`, `SSO_OFF`, `SAML_SSO`, `OIDC_SSO`, `DOMAIN_WIDE_SAML_IF_ENABLED`. |
| `targetGroup` | string | Immutable. Must be of the form `groups/{group}`. |
| `targetOrgUnit` | string | Immutable. Must be of the form `orgUnits/{org_unit}`. |

### `IsInvitableUserResponse` fields

| Field | Type | Description |
|---|---|---|
| `isInvitableUser` | boolean | Returns true if the email address is invitable. |

### `ListAllowlistedDomainsResponse` fields

| Field | Type | Description |
|---|---|---|
| `allowlistedDomains` | `array<AllowlistedDomain>` | Contains the list of domains in the allowlist. There is no defined ordering of domains within a result. |
| `nextPageToken` | string | Contains the next page token if the result is not exhaustive. If there are no more results, this token is empty. |

### `ListClientStatesResponse` fields

| Field | Type | Description |
|---|---|---|
| `clientStates` | `array<ClientState>` | Client states meeting the list restrictions. |
| `nextPageToken` | string | Token to retrieve the next page of results. Empty if there are no more results. |

### `ListDeviceUsersResponse` fields

| Field | Type | Description |
|---|---|---|
| `deviceUsers` | `array<DeviceUser>` | Devices meeting the list restrictions. |
| `nextPageToken` | string | Token to retrieve the next page of results. Empty if there are no more results. |

### `ListDevicesResponse` fields

| Field | Type | Description |
|---|---|---|
| `devices` | `array<Device>` | Devices meeting the list restrictions. |
| `nextPageToken` | string | Token to retrieve the next page of results. Empty if there are no more results. |

### `ListGroupsResponse` fields

| Field | Type | Description |
|---|---|---|
| `groups` | `array<Group>` (definitions by version: [`Group` (v1)](#group), [`Group` (v1beta1)](#group-v1beta1)) | Groups returned in response to list request. The results are not sorted. |
| `nextPageToken` | string | Token to retrieve the next page of results, or empty if there are no more results available for listing. |

### `ListIdpCredentialsResponse` fields

| Field | Type | Description |
|---|---|---|
| `idpCredentials` | `array<IdpCredential>` | The IdpCredentials from the specified InboundSamlSsoProfile. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListInboundOidcSsoProfilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `inboundOidcSsoProfiles` | `array<InboundOidcSsoProfile>` | List of InboundOidcSsoProfiles. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListInboundSamlSsoProfilesResponse` fields

| Field | Type | Description |
|---|---|---|
| `inboundSamlSsoProfiles` | `array<InboundSamlSsoProfile>` | List of InboundSamlSsoProfiles. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListInboundSsoAssignmentsResponse` fields

| Field | Type | Description |
|---|---|---|
| `inboundSsoAssignments` | `array<InboundSsoAssignment>` | The assignments. |
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is omitted, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |

### `ListMembershipsResponse` fields

| Field | Type | Description |
|---|---|---|
| `memberships` | `array<Membership>` (definitions by version: [`Membership` (v1)](#membership), [`Membership` (v1beta1)](#membership-v1beta1)) | The `Membership`s under the specified `parent`. |
| `nextPageToken` | string | A continuation token to retrieve the next page of results, or empty if there are no more results available. |

### `ListOrgMembershipsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token, which can be sent as `page_token` to retrieve the next page. If this field is empty, there are no subsequent pages. In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name). |
| `orgMemberships` | `array<OrgMembership>` | The non-vacuous membership in an orgUnit. |

### `ListPoliciesResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The pagination token to retrieve the next page of results. If this field is empty, there are no subsequent pages. |
| `policies` | `array<Policy>` | The results |

### `ListUserInvitationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | The token for the next page. If not empty, indicates that there may be more `UserInvitation` resources that match the listing request; this value can be used in a subsequent ListUserInvitationsRequest to get continued results with the current list call. |
| `userInvitations` | `array<UserInvitation>` | The list of UserInvitation resources. |

### `LookupGroupNameResponse` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The resource name (https://cloud.google.com/apis/design/resource_names) of the looked-up `Group`. |

### `LookupMembershipNameResponse` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | The resource name (https://cloud.google.com/apis/design/resource_names) of the looked-up `Membership`. Must be of the form `groups/{group}/memberships/{membership}`. |

### `LookupSelfDeviceUsersResponse` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | The customer Id that may be passed back to other Devices API methods such as List, Get, etc. |
| `names` | `array<string>` | Resource names (https://cloud.google.com/apis/design/resource_names) of the DeviceUsers in the format: `devices/{device_id}/deviceUsers/{user_resource_id}`, where device_id is the unique ID assigned to a Device and user_resource_id is the unique user ID |
| `nextPageToken` | string | Token to retrieve the next page of results. Empty if there are no more results. |

### `MemberRelation` fields

| Field | Type | Description |
|---|---|---|
| `member` | string | Resource name for this member. |
| `preferredMemberKey` | `array<EntityKey>` | Entity key has an id and a namespace. In case of discussion forums, the id will be an email address without a namespace. |
| `relationType` | string enum | The relation between the group and the transitive member. Values: `RELATION_TYPE_UNSPECIFIED`, `DIRECT`, `INDIRECT`, `DIRECT_AND_INDIRECT`. |
| `roles` | `array<TransitiveMembershipRole>` | The membership role details (i.e name of role and expiry time). |

### `MemberRestriction` fields

| Field | Type | Description |
|---|---|---|
| `evaluation` | RestrictionEvaluation | The evaluated state of this restriction on a group. |
| `query` | string | Member Restriction as defined by CEL expression. Supported restrictions are: `member.customer_id` and `member.type`. Valid values for `member.type` are `1`, `2` and `3`. They correspond to USER, SERVICE_ACCOUNT, and GROUP respectively. The value for `member.customer_id` only supports `groupCustomerId()` currently which means the customer id of the group will be used for restriction. Supported operators are `&&`, `\|\|` and `==`, corresponding to AND, OR, and EQUAL. Examples: Allow only service accounts of given customer to be members. `member.type == 2 && member.customer_id == groupCustomerId()` Allow only users or groups to be members. `member.type == 1 \|\| member.type == 3` |

### `Membership` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time when the `Membership` was created. |
| `deliverySetting` | string enum | Output only. Delivery setting associated with the membership. Values: `DELIVERY_SETTING_UNSPECIFIED`, `ALL_MAIL`, `DIGEST`, `DAILY`, `NONE`, `DISABLED`. |
| `name` | string | Output only. The resource name (https://cloud.google.com/apis/design/resource_names) of the `Membership`. Shall be of the form `groups/{group}/memberships/{membership}`. |
| `preferredMemberKey` | EntityKey | Required. Immutable. The `EntityKey` of the member. |
| `roles` | `array<MembershipRole>` | The `MembershipRole`s that apply to the `Membership`. If unspecified, defaults to a single `MembershipRole` with `name` `MEMBER`. Must not contain duplicate `MembershipRole`s with the same `name`. |
| `type` | string enum | Output only. The type of the membership. Values: `TYPE_UNSPECIFIED`, `USER`, `SERVICE_ACCOUNT`, `GROUP`, `SHARED_DRIVE`, `CBCM_BROWSER`, `CHROME_OS_DEVICE`, `PERSONAL_AGENT`, `COWORKER_AGENT`, `OTHER`. |
| `updateTime` | string (google-datetime) | Output only. The time when the `Membership` was last updated. |

### `Membership` (v1beta1) fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. The time when the `Membership` was created. |
| `deliverySetting` | string enum | Output only. Delivery setting associated with the membership. Values: `DELIVERY_SETTING_UNSPECIFIED`, `ALL_MAIL`, `DIGEST`, `DAILY`, `NONE`, `DISABLED`. |
| `memberKey` | EntityKey | Immutable. The `EntityKey` of the member. Either `member_key` or `preferred_member_key` must be set when calling MembershipsService.CreateMembership but not both; both shall be set when returned. |
| `name` | string | Output only. The resource name (https://cloud.google.com/apis/design/resource_names) of the `Membership`. Shall be of the form `groups/{group_id}/memberships/{membership_id}`. |
| `preferredMemberKey` | EntityKey | Required. Immutable. The `EntityKey` of the member. Either `member_key` or `preferred_member_key` must be set when calling MembershipsService.CreateMembership but not both; both shall be set when returned. |
| `roles` | `array<MembershipRole>` | The `MembershipRole`s that apply to the `Membership`. If unspecified, defaults to a single `MembershipRole` with `name` `MEMBER`. Must not contain duplicate `MembershipRole`s with the same `name`. |
| `type` | string enum | Output only. The type of the membership. Values: `TYPE_UNSPECIFIED`, `USER`, `SERVICE_ACCOUNT`, `GROUP`, `SHARED_DRIVE`, `CBCM_BROWSER`, `CHROME_OS_DEVICE`, `PERSONAL_AGENT`, `COWORKER_AGENT`, `OTHER`. |
| `updateTime` | string (google-datetime) | Output only. The time when the `Membership` was last updated. |

### `MembershipAdjacencyList` fields

| Field | Type | Description |
|---|---|---|
| `edges` | `array<Membership>` (definitions by version: [`Membership` (v1)](#membership), [`Membership` (v1beta1)](#membership-v1beta1)) | Each edge contains information about the member that belongs to this group. Note: Fields returned here will help identify the specific Membership resource (e.g `name`, `preferred_member_key` and `role`), but may not be a comprehensive list of all fields. |
| `group` | string | Resource name of the group that the members belong to. |

### `MembershipRelation` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | An extended description to help users determine the purpose of a `Group`. |
| `displayName` | string | The display name of the `Group`. |
| `group` | string | The resource name (https://cloud.google.com/apis/design/resource_names) of the `Group`. Shall be of the form `groups/{group_id}`. |
| `groupKey` | EntityKey | The `EntityKey` of the `Group`. |
| `labels` | `map<string, string>` | One or more label entries that apply to the Group. Currently supported labels contain a key with an empty value. |
| `membership` | string | The resource name (https://cloud.google.com/apis/design/resource_names) of the `Membership`. Shall be of the form `groups/{group_id}/memberships/{membership_id}`. |
| `roles` | `array<MembershipRole>` | The `MembershipRole`s that apply to the `Membership`. |

### `MembershipRole` fields

| Field | Type | Description |
|---|---|---|
| `expiryDetail` | ExpiryDetail | The expiry details of the `MembershipRole`. Expiry details are only supported for `MEMBER` `MembershipRoles`. May be set if `name` is `MEMBER`. Must not be set if `name` is any other value. |
| `name` | string | The name of the `MembershipRole`. Must be one of `OWNER`, `MANAGER`, `MEMBER`. |
| `restrictionEvaluations` | RestrictionEvaluations | Evaluations of restrictions applied to parent group on this membership. |

### `MembershipRoleRestrictionEvaluation` fields

| Field | Type | Description |
|---|---|---|
| `state` | string enum | Output only. The current state of the restriction Values: `STATE_UNSPECIFIED`, `COMPLIANT`, `FORWARD_COMPLIANT`, `NON_COMPLIANT`, `EVALUATING`. |

### `ModifyMembershipRolesRequest` fields

| Field | Type | Description |
|---|---|---|
| `addRoles` | `array<MembershipRole>` | The `MembershipRole`s to be added. Adding or removing roles in the same request as updating roles is not supported. Must not be set if `update_roles_params` is set. |
| `removeRoles` | `array<string>` | The `name`s of the `MembershipRole`s to be removed. Adding or removing roles in the same request as updating roles is not supported. It is not possible to remove the `MEMBER` `MembershipRole`. If you wish to delete a `Membership`, call MembershipsService.DeleteMembership instead. Must not contain `MEMBER`. Must not be set if `update_roles_params` is set. |
| `updateRolesParams` | `array<UpdateMembershipRolesParams>` | The `MembershipRole`s to be updated. Updating roles in the same request as adding or removing roles is not supported. Must not be set if either `add_roles` or `remove_roles` is set. |

### `ModifyMembershipRolesResponse` fields

| Field | Type | Description |
|---|---|---|
| `membership` | Membership (definitions by version: [`Membership` (v1)](#membership), [`Membership` (v1beta1)](#membership-v1beta1)) | The `Membership` resource after modifying its `MembershipRole`s. |

### `MoveOrgMembershipRequest` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | Required. Immutable. Customer on whose membership change is made. All authorization will happen on the role assignments of this customer. Format: customers/{$customerId} where `$customerId` is the `id` from the Admin SDK `Customer` resource (https://developers.google.com/admin-sdk/directory/reference/rest/v1/customers). You may also use `customers/my_customer` to specify your own organization. |
| `destinationOrgUnit` | string | Required. Immutable. OrgUnit where the membership will be moved to. Format: orgUnits/{$orgUnitId} where `$orgUnitId` is the `orgUnitId` from the Admin SDK `OrgUnit` resource (https://developers.google.com/admin-sdk/directory/reference/rest/v1/orgunits). |

### `OidcIdpConfig` fields

| Field | Type | Description |
|---|---|---|
| `changePasswordUri` | string | The \*\*Change Password URL\*\* of the identity provider. Users will be sent to this URL when changing their passwords at `myaccount.google.com`. This takes precedence over the change password URL configured at customer-level. Must use `HTTPS`. |
| `issuerUri` | string | Required. The Issuer identifier for the IdP. Must be a URL. The discovery URL will be derived from this as described in Section 4 of the OIDC specification (https://openid.net/specs/openid-connect-discovery-1_0.html). |

### `OidcRpConfig` fields

| Field | Type | Description |
|---|---|---|
| `clientId` | string | OAuth2 client ID for OIDC. |
| `clientSecret` | string | Input only. OAuth2 client secret for OIDC. |
| `redirectUris` | `array<string>` | Output only. The URL(s) that this client may use in authentication requests. |

### `OidcSsoInfo` fields

| Field | Type | Description |
|---|---|---|
| `inboundOidcSsoProfile` | string | Required. Name of the `InboundOidcSsoProfile` to use. Must be of the form `inboundOidcSsoProfiles/{inbound_oidc_sso_profile}`. |

### `Operation` fields

| Field | Type | Description |
|---|---|---|
| `done` | boolean | If the value is `false`, it means the operation is still in progress. If `true`, the operation is completed, and either `error` or `response` is available. |
| `error` | Status | The error result of the operation in case of failure or cancellation. |
| `metadata` | `map<string, any>` | Service-specific metadata associated with the operation. It typically contains progress information and common metadata such as create time. Some services might not provide such metadata. Any method that returns a long-running operation should document the metadata type, if any. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | The server-assigned name, which is only unique within the same service that originally returns it. If you use the default HTTP mapping, the `name` should be a resource name ending with `operations/{unique_id}`. |
| `response` | `map<string, any>` | The normal, successful response of the operation. If the original method returns no data on success, such as `Delete`, the response is `google.protobuf.Empty`. If the original method is standard `Get`/`Create`/`Update`, the response should be the resource. For other methods, the response should have the type `XxxResponse`, where `Xxx` is the original method name. For example, if the original method name is `TakeSnapshot()`, the inferred response type is `TakeSnapshotResponse`. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |

### `OrgMembership` fields

| Field | Type | Description |
|---|---|---|
| `member` | string | Immutable. Org member id as full resource name. Format for shared drive resource: //drive.googleapis.com/drives/{$memberId} where `$memberId` is the `id` from Drive API (V3) `Drive` resource (https://developers.google.com/drive/api/v3/reference/drives#resource). |
| `memberUri` | string | Uri with which you can read the member. This follows https://aip.dev/122 Format for shared drive resource: https://drive.googleapis.com/drive/v3/drives/{$memberId} where `$memberId` is the `id` from Drive API (V3) `Drive` resource (https://developers.google.com/drive/api/v3/reference/drives#resource). |
| `name` | string | Required. Immutable. The resource name (https://cloud.google.com/apis/design/resource_names) of the OrgMembership. Format: orgUnits/{$orgUnitId}/memberships/{$membership} The `$orgUnitId` is the `orgUnitId` from the Admin SDK `OrgUnit` resource (https://developers.google.com/admin-sdk/directory/reference/rest/v1/orgunits). The `$membership` shall be of the form `{$entityType};{$memberId}`, where `$entityType` is the enum value of \[OrgMembership.EntityType\], and `memberId` is the `id` from Drive API (V3) `Drive` resource (https://developers.google.com/drive/api/v3/reference/drives#resource) for OrgMembership.EntityType.SHARED_DRIVE. |
| `type` | string enum | Immutable. Entity type for the org member. Values: `ENTITY_TYPE_UNSPECIFIED`, `SHARED_DRIVE`. |

### `Policy` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | Immutable. Customer that the Policy belongs to. The value is in the format 'customers/{customerId}'. The `customerId` must begin with "C" To find your customer ID in Admin Console see https://support.google.com/a/answer/10070793. |
| `name` | string | Output only. Identifier. The resource name (https://cloud.google.com/apis/design/resource_names) of the Policy. Format: policies/{policy}. |
| `policyQuery` | PolicyQuery | Required. The PolicyQuery the Setting applies to. |
| `setting` | Setting | Required. The Setting configured by this Policy. |
| `type` | string enum | Output only. The type of the policy. Values: `POLICY_TYPE_UNSPECIFIED`, `SYSTEM`, `ADMIN`. |

### `PolicyConflict` fields

| Field | Type | Description |
|---|---|---|
| `scope` | string enum | Output only. The scope at which this lower-priority policy is set (USER or MACHINE). Values: `SCOPE_UNKNOWN`, `USER`, `MACHINE`. |
| `source` | string enum | Output only. The source from which this lower-priority policy value originated. Values: `SOURCE_UNKNOWN`, `ENTERPRISE_DEFAULT`, `CLOUD`, `ACTIVE_DIRECTORY`, `DEVICE_LOCAL_ACCOUNT_OVERRIDE_DEPRECATED` (deprecated, see Notes), `PLATFORM`, `PRIORITY_CLOUD_DEPRECATED` (deprecated, see Notes), `MERGED`, `COMMAND_LINE`, `CLOUD_FROM_ASH`, `RESTRICTED_MANAGED_GUEST_SESSION_OVERRIDE`. |
| `value` | string | Output only. The policy value from this lower-priority source. |

### `PolicyQuery` fields

| Field | Type | Description |
|---|---|---|
| `group` | string | Immutable. The group that the query applies to. This field is only set if there is a single value for group that satisfies all clauses of the query. If no group applies, this will be the empty string. |
| `orgUnit` | string | Required. Immutable. Non-empty default. The OrgUnit the query applies to. This field is only set if there is a single value for org_unit that satisfies all clauses of the query. |
| `query` | string | Immutable. The CEL query that defines which entities the Policy applies to (ex. a User entity). For details about CEL see https://opensource.google.com/projects/cel. The OrgUnits the Policy applies to are represented by a clause like so: entity.org_units.exists(org_unit, org_unit.org_unit_id == orgUnitId('{orgUnitId}')) The Group the Policy applies to are represented by a clause like so: entity.groups.exists(group, group.group_id == groupId('{groupId}')) The Licenses the Policy applies to are represented by a clause like so: entity.licenses.exists(license, license in \['/product/{productId}/sku/{skuId}'\]) \*\*Note:\*\* The licenses clause is not supported in mutate endpoints. The above clauses can be present in any combination, and used in conjunction with the &&, \|\| and ! operators. The org_unit and group fields below are helper fields that contain the corresponding value(s) as the query to make the query easier to use. |
| `sortOrder` | number (double) | Output only. The decimal sort order of this PolicyQuery. The value is relative to all other policies with the same setting type for the customer. (There are no duplicates within this set). |

### `PosixGroup` fields

| Field | Type | Description |
|---|---|---|
| `gid` | string (uint64) | GID of the POSIX group. |
| `name` | string | Name of the POSIX group. |
| `systemId` | string | System identifier for which group name and gid apply to. If not specified it will default to empty value. |

### `RestrictionEvaluation` fields

| Field | Type | Description |
|---|---|---|
| `state` | string enum | Output only. The current state of the restriction Values: `STATE_UNSPECIFIED`, `EVALUATING`, `COMPLIANT`, `FORWARD_COMPLIANT`, `NON_COMPLIANT`. |

### `RestrictionEvaluations` fields

| Field | Type | Description |
|---|---|---|
| `memberRestrictionEvaluation` | MembershipRoleRestrictionEvaluation | Evaluation of the member restriction applied to this membership. Empty if the user lacks permission to view the restriction evaluation. |

### `RsaPublicKeyInfo` fields

| Field | Type | Description |
|---|---|---|
| `keySize` | integer (int32) | Key size in bits (size of the modulus). |

### `SamlIdpConfig` fields

| Field | Type | Description |
|---|---|---|
| `changePasswordUri` | string | The \*\*Change Password URL\*\* of the identity provider. Users will be sent to this URL when changing their passwords at `myaccount.google.com`. This takes precedence over the change password URL configured at customer-level. Must use `HTTPS`. |
| `entityId` | string | Required. The SAML \*\*Entity ID\*\* of the identity provider. |
| `logoutRedirectUri` | string | The \*\*Logout Redirect URL\*\* (sign-out page URL) of the identity provider. When a user clicks the sign-out link on a Google page, they will be redirected to this URL. This is a pure redirect with no attached SAML `LogoutRequest` i.e. SAML single logout is not supported. Must use `HTTPS`. |
| `singleSignOnServiceUri` | string | Required. The `SingleSignOnService` endpoint location (sign-in page URL) of the identity provider. This is the URL where the `AuthnRequest` will be sent. Must use `HTTPS`. Assumed to accept the `HTTP-Redirect` binding. |

### `SamlSpConfig` fields

| Field | Type | Description |
|---|---|---|
| `assertionConsumerServiceUri` | string | Output only. The SAML \*\*Assertion Consumer Service (ACS) URL\*\* to be used for the IDP-initiated login. Assumed to accept response messages via the `HTTP-POST` binding. |
| `entityId` | string | Output only. The SAML \*\*Entity ID\*\* for this service provider. |

### `SamlSsoInfo` fields

| Field | Type | Description |
|---|---|---|
| `inboundSamlSsoProfile` | string | Required. Name of the `InboundSamlSsoProfile` to use. Must be of the form `inboundSamlSsoProfiles/{inbound_saml_sso_profile}`. |

### `SearchDirectGroupsResponse` fields

| Field | Type | Description |
|---|---|---|
| `memberships` | `array<MembershipRelation>` | List of direct groups satisfying the query. |
| `nextPageToken` | string | Token to retrieve the next page of results, or empty if there are no more results available for listing. |

### `SearchGroupsResponse` fields

| Field | Type | Description |
|---|---|---|
| `groups` | `array<Group>` (definitions by version: [`Group` (v1)](#group), [`Group` (v1beta1)](#group-v1beta1)) | The `Group` resources that match the search query. |
| `nextPageToken` | string | A continuation token to retrieve the next page of results, or empty if there are no more results available. |

### `SearchTransitiveGroupsResponse` fields

| Field | Type | Description |
|---|---|---|
| `memberships` | `array<GroupRelation>` | List of transitive groups satisfying the query. |
| `nextPageToken` | string | Token to retrieve the next page of results, or empty if there are no more results available for listing. |

### `SearchTransitiveMembershipsResponse` fields

| Field | Type | Description |
|---|---|---|
| `memberships` | `array<MemberRelation>` | List of transitive members satisfying the query. |
| `nextPageToken` | string | Token to retrieve the next page of results, or empty if there are no more results. |

### `SecuritySettings` fields

| Field | Type | Description |
|---|---|---|
| `memberRestriction` | MemberRestriction | The Member Restriction value |
| `name` | string | Output only. The resource name of the security settings. Shall be of the form `groups/{group_id}/securitySettings`. |

### `Setting` fields

| Field | Type | Description |
|---|---|---|
| `type` | string | Required. Immutable. The type of the Setting. |
| `value` | `map<string, any>` | Required. The value of the Setting. |

### `SignInBehavior` fields

| Field | Type | Description |
|---|---|---|
| `redirectCondition` | string enum | When to redirect sign-ins to the IdP. Values: `REDIRECT_CONDITION_UNSPECIFIED`, `NEVER`. |

### `Status` fields

| Field | Type | Description |
|---|---|---|
| `code` | integer (int32) | The status code, which should be an enum value of google.rpc.Code. |
| `details` | `array<map<string, any>>` | A list of messages that carry the error details. There is a common set of message types for APIs to use. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `message` | string | A developer-facing error message, which should be in English. Any user-facing error message should be localized and sent in the google.rpc.Status.details field, or localized by the client. |

### `TransitiveMembershipRole` fields

| Field | Type | Description |
|---|---|---|
| `role` | string | TransitiveMembershipRole in string format. Currently supported TransitiveMembershipRoles: `"MEMBER"`, `"OWNER"`, and `"MANAGER"`. |

### `UpdateInboundOidcSsoProfileOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `state` | string | State of this Operation Will be "awaiting-multi-party-approval" when the operation is deferred due to the target customer having enabled Multi-party approval for sensitive actions (https://support.google.com/a/answer/13790448). |

### `UpdateInboundSamlSsoProfileOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `state` | string | State of this Operation Will be "awaiting-multi-party-approval" when the operation is deferred due to the target customer having enabled Multi-party approval for sensitive actions (https://support.google.com/a/answer/13790448). |

### `UpdateMembershipRolesParams` fields

| Field | Type | Description |
|---|---|---|
| `fieldMask` | string (google-fieldmask) | The fully-qualified names of fields to update. May only contain the field `expiry_detail.expire_time`. |
| `membershipRole` | MembershipRole | The `MembershipRole`s to be updated. Only `MEMBER` `MembershipRole` can currently be updated. |

### `UserInvitation` fields

| Field | Type | Description |
|---|---|---|
| `mailsSentCount` | string (int64) | Number of invitation emails sent to the user. |
| `name` | string | Shall be of the form `customers/{customer}/userinvitations/{user_email_address}`. |
| `state` | string enum | State of the `UserInvitation`. Values: `STATE_UNSPECIFIED`, `NOT_YET_SENT`, `INVITED`, `ACCEPTED`, `DECLINED`. |
| `updateTime` | string (google-datetime) | Time when the `UserInvitation` was last updated. |

### `WindowsSpecificDeviceAttributes` fields

| Field | Type | Description |
|---|---|---|
| `hotfixes` | `array<string>` | Output only. The hotfixes installed on the device. |
| `secureBootMode` | string enum | Output only. Secure boot mode of the device. Values: `SECURE_BOOT_MODE_UNSPECIFIED`, `SECURE_BOOT_MODE_UNKNOWN`, `SECURE_BOOT_MODE_ENABLED`, `SECURE_BOOT_MODE_DISABLED`. |
| `windowsMachineDomain` | string | Output only. The domain of the machine that the user is logged into. This is different from the windows_user_domain as the user could be logged into a domain different from the machine domain. |
| `windowsUserDomain` | string | Output only. The domain of the user account that is logged into the machine. |

### `WipeDeviceRequest` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer_id}`, where customer_id is the customer to whom the device belongs. |
| `removeResetLock` | boolean | Optional. Specifies if a user is able to factory reset a device after a Device Wipe. On iOS, this is called "Activation Lock", while on Android, this is known as "Factory Reset Protection". If true, this protection will be removed from the device, so that a user can successfully factory reset. If false, the setting is untouched on the device. |

### `WipeDeviceResponse` fields

| Field | Type | Description |
|---|---|---|
| `device` | Device | Resultant Device object for the action. Note that asset tags will not be returned in the device object. |

### `WipeDeviceUserRequest` fields

| Field | Type | Description |
|---|---|---|
| `customer` | string | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer_id}`, where customer_id is the customer to whom the device belongs. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `cloudidentity` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/cloudidentity.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261019) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudidentity.v1.json, v1beta1 (revision 20261019) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/cloudidentity.v1beta1.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Added to the Discovery description: the `nextPageToken` rows of `ListIdpCredentialsResponse`, `ListInboundOidcSsoProfilesResponse`, `ListInboundSamlSsoProfilesResponse`, `ListInboundSsoAssignmentsResponse` and `ListOrgMembershipsResponse` end with "In REST, pass the value as the `pageToken` parameter of the next request to the same method (`page_token` is the proto field name)."; the Discovery descriptions do not say this. It restates the `pageToken` query parameter that the list methods define in the same Discovery document.
- Deprecated enum values: a value marked "(deprecated)" in a Values list is marked deprecated in the Discovery document (its `enumDeprecated` entry, or an `enumDescriptions` entry that begins with "Deprecated"); where that entry reads "Deprecated: Use `X` instead.", the mark names `X`. Use the named replacement, or a value that is not deprecated, in new requests.
- Corrected from the official docs (the Discovery text above is verbatim): the ClientState name format is written `devices/{device}/deviceUsers/{device_user}/clientState/{partner}`; the collection is `clientStates` (as in the `clientStates.get` and `clientStates.list` paths), so use `.../clientStates/{partner}`.
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Deprecated: `BrowserInfo.isChromeCleanupEnabled` (v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: This field is not used for Chrome version 118 and later."
- Deprecated: `GoogleAppsCloudidentityDevicesV1BrowserInfo.isChromeCleanupEnabled` (v1, v1beta1) (`deprecated: true` in the Discovery document and its description). Replacement or status stated in the description: "Deprecated: This field is not used for Chrome version 118 and later."
- Source: https://cloudidentity.googleapis.com/$discovery/rest?version=v1, https://cloudidentity.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
