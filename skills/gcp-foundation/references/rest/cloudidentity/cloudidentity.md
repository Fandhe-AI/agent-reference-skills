---
source:
  - https://cloudidentity.googleapis.com/$discovery/rest?version=v1
  - https://cloudidentity.googleapis.com/$discovery/rest?version=v1beta1
---

# Cloud Identity API REST API (cloudidentity)

## Signature / Usage

Base URL: `https://cloudidentity.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line, and a parameter or parameter enum value that not every listed version has is marked with its versions ("Only in ...", "Values only in some versions"; "No enum values in ..." means that the parameter lists no values in those versions); a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and the other parameter details of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `cloudidentity.allowlistedDomains.create`

- Versions: v1, v1beta1
- `POST https://cloudidentity.googleapis.com/v1/allowlistedDomains`
- Adds a domain to the allowlist.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.allowlisteddomains`
- Request: `AllowlistedDomain`; Response: `Operation`

### `cloudidentity.allowlistedDomains.delete`

- Versions: v1, v1beta1
- `DELETE https://cloudidentity.googleapis.com/v1/{+name}`
- Removes a domain from the allowlist.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.allowlisteddomains`
- Request: —; Response: `Operation`

### `cloudidentity.allowlistedDomains.get`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+name}`
- Retrieves a specific domain from the allowlist.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.allowlisteddomains`, `https://www.googleapis.com/auth/cloud-identity.allowlisteddomains.readonly`
- Request: —; Response: `AllowlistedDomain`

### `cloudidentity.allowlistedDomains.list`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/allowlistedDomains`
- Lists the domains in the allowlist.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.allowlisteddomains`, `https://www.googleapis.com/auth/cloud-identity.allowlisteddomains.readonly`
- Request: —; Response: `ListAllowlistedDomainsResponse`

### `cloudidentity.customers.userinvitations.cancel`

- Versions: v1, v1beta1
- `POST https://cloudidentity.googleapis.com/v1/{+name}:cancel`
- Cancels a UserInvitation that was already sent.
- Request: `CancelUserInvitationRequest`; Response: `Operation`

### `cloudidentity.customers.userinvitations.get`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+name}`
- Retrieves a UserInvitation resource. \*\*Note:\*\* New consumer accounts with the customer's verified domain created within the previous 48 hours will not appear in the result. This delay also applies to newly-verified domains.
- Request: —; Response: `UserInvitation`

### `cloudidentity.customers.userinvitations.isInvitableUser`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+name}:isInvitableUser`
- Verifies whether a user account is eligible to receive a UserInvitation (is an unmanaged account). Eligibility is based on the following criteria: \* the email address is a consumer account and it's the primary email address of the account, and \* the domain of the email address matches an existing verified Google Workspace or Cloud Identity domain If both conditions are met, the user is eligible. \*\*Note:\*\* This method is not supported for Workspace Essentials customers.
- Request: —; Response: `IsInvitableUserResponse`

### `cloudidentity.customers.userinvitations.list`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+parent}/userinvitations`
- Retrieves a list of UserInvitation resources. \*\*Note:\*\* New consumer accounts with the customer's verified domain created within the previous 48 hours will not appear in the result. This delay also applies to newly-verified domains.
- Request: —; Response: `ListUserInvitationsResponse`

### `cloudidentity.customers.userinvitations.send`

- Versions: v1, v1beta1
- `POST https://cloudidentity.googleapis.com/v1/{+name}:send`
- Sends a UserInvitation to email. If the `UserInvitation` does not exist for this request and it is a valid request, the request creates a `UserInvitation`. \*\*Note:\*\* The `get` and `list` methods have a 48-hour delay where newly-created consumer accounts will not appear in the results. You can still send a `UserInvitation` to those accounts if you know the unmanaged email address and IsInvitableUser==True.
- Request: `SendUserInvitationRequest`; Response: `Operation`

### `cloudidentity.devices.cancelWipe`

- Versions: v1, v1beta1
- `POST https://cloudidentity.googleapis.com/v1/{+name}:cancelWipe`
- Cancels an unfinished device wipe. This operation can be used to cancel device wipe in the gap between the wipe operation returning success and the device being wiped. This operation is possible when the device is in a "pending wipe" state. The device enters the "pending wipe" state when a wipe device command is issued, but has not yet been sent to the device. The cancel wipe will fail if the wipe command has already been issued to the device.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.devices`
- Request: [`GoogleAppsCloudidentityDevicesV1CancelWipeDeviceRequest` (v1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#googleappscloudidentitydevicesv1cancelwipedevicerequest), [`CancelWipeDeviceRequest` (v1beta1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#cancelwipedevicerequest); Response: `Operation`

### `cloudidentity.devices.create`

- Versions: v1, v1beta1
- `POST https://cloudidentity.googleapis.com/v1/devices`
- Creates a device. Only company-owned device may be created. \*\*Note\*\*: This method is available only to customers who have one of the following SKUs: Enterprise Standard, Enterprise Plus, Enterprise for Education, and Cloud Identity Premium
- Scopes: `https://www.googleapis.com/auth/cloud-identity.devices`
- Request: [`GoogleAppsCloudidentityDevicesV1Device` (v1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#googleappscloudidentitydevicesv1device), [`CreateDeviceRequest` (v1beta1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#createdevicerequest); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `assetTag`, `deviceId`, `hostname`, `lastSyncTime`, `serialNumber`, `wifiMacAddresses` (v1 only); `customer`, `device` (v1beta1 only). Send only the fields of the version you call. The v1 request schema (`GoogleAppsCloudidentityDevicesV1Device`) also has output-only fields, so do not send them in a request body: `androidSpecificAttributes`, `basebandVersion`, `bootloaderVersion`, `brand`, `buildNumber`, `compromisedState`, `createTime`, `deviceType`, `enabledDeveloperOptions`, `enabledUsbDebugging`, `encryptionState`, `endpointVerificationSpecificAttributes` and 14 more.

### `cloudidentity.devices.delete`

- Versions: v1, v1beta1
- `DELETE https://cloudidentity.googleapis.com/v1/{+name}`
- Deletes the specified device.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.devices`
- Request: —; Response: `Operation`

### `cloudidentity.devices.deviceUsers.approve`

- Versions: v1, v1beta1
- `POST https://cloudidentity.googleapis.com/v1/{+name}:approve`
- Approves device to access user data.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.devices`
- Request: [`GoogleAppsCloudidentityDevicesV1ApproveDeviceUserRequest` (v1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#googleappscloudidentitydevicesv1approvedeviceuserrequest), [`ApproveDeviceUserRequest` (v1beta1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#approvedeviceuserrequest); Response: `Operation`

### `cloudidentity.devices.deviceUsers.block`

- Versions: v1, v1beta1
- `POST https://cloudidentity.googleapis.com/v1/{+name}:block`
- Blocks device from accessing user data
- Scopes: `https://www.googleapis.com/auth/cloud-identity.devices`
- Request: [`GoogleAppsCloudidentityDevicesV1BlockDeviceUserRequest` (v1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#googleappscloudidentitydevicesv1blockdeviceuserrequest), [`BlockDeviceUserRequest` (v1beta1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#blockdeviceuserrequest); Response: `Operation`

### `cloudidentity.devices.deviceUsers.cancelWipe`

- Versions: v1, v1beta1
- `POST https://cloudidentity.googleapis.com/v1/{+name}:cancelWipe`
- Cancels an unfinished user account wipe. This operation can be used to cancel device wipe in the gap between the wipe operation returning success and the device being wiped.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.devices`
- Request: [`GoogleAppsCloudidentityDevicesV1CancelWipeDeviceUserRequest` (v1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#googleappscloudidentitydevicesv1cancelwipedeviceuserrequest), [`CancelWipeDeviceUserRequest` (v1beta1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#cancelwipedeviceuserrequest); Response: `Operation`

### `cloudidentity.devices.deviceUsers.clientStates.get`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+name}`
- Gets the client state for the device user
- Scopes: `https://www.googleapis.com/auth/cloud-identity.devices`, `https://www.googleapis.com/auth/cloud-identity.devices.readonly`
- Request: —; Response: [`GoogleAppsCloudidentityDevicesV1ClientState` (v1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#googleappscloudidentitydevicesv1clientstate), [`ClientState` (v1beta1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#clientstate)

### `cloudidentity.devices.deviceUsers.clientStates.list`

- Versions: v1
- `GET https://cloudidentity.googleapis.com/v1/{+parent}/clientStates`
- Lists the client states for the given search query.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.devices`, `https://www.googleapis.com/auth/cloud-identity.devices.readonly`
- Request: —; Response: `GoogleAppsCloudidentityDevicesV1ListClientStatesResponse`

### `cloudidentity.devices.deviceUsers.clientStates.patch`

- Versions: v1, v1beta1
- `PATCH https://cloudidentity.googleapis.com/v1/{+name}`
- Updates the client state for the device user \*\*Note\*\*: This method is available only to customers who have one of the following SKUs: Enterprise Standard, Enterprise Plus, Enterprise for Education, and Cloud Identity Premium
- Scopes: `https://www.googleapis.com/auth/cloud-identity.devices`
- Request: [`GoogleAppsCloudidentityDevicesV1ClientState` (v1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#googleappscloudidentitydevicesv1clientstate), [`ClientState` (v1beta1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#clientstate); Response: `Operation`

### `cloudidentity.devices.deviceUsers.delete`

- Versions: v1, v1beta1
- `DELETE https://cloudidentity.googleapis.com/v1/{+name}`
- Deletes the specified DeviceUser. This also revokes the user's access to device data.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.devices`
- Request: —; Response: `Operation`

### `cloudidentity.devices.deviceUsers.get`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+name}`
- Retrieves the specified DeviceUser
- Scopes: `https://www.googleapis.com/auth/cloud-identity.devices`, `https://www.googleapis.com/auth/cloud-identity.devices.readonly`
- Request: —; Response: [`GoogleAppsCloudidentityDevicesV1DeviceUser` (v1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#googleappscloudidentitydevicesv1deviceuser), [`DeviceUser` (v1beta1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#deviceuser)

### `cloudidentity.devices.deviceUsers.list`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+parent}/deviceUsers`
- Lists/Searches DeviceUsers.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.devices`, `https://www.googleapis.com/auth/cloud-identity.devices.readonly`
- Request: —; Response: [`GoogleAppsCloudidentityDevicesV1ListDeviceUsersResponse` (v1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#googleappscloudidentitydevicesv1listdeviceusersresponse), [`ListDeviceUsersResponse` (v1beta1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#listdeviceusersresponse)

### `cloudidentity.devices.deviceUsers.lookup`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+parent}:lookup`
- Looks up resource names of the DeviceUsers associated with the caller's credentials, as well as the properties provided in the request. This method must be called with end-user credentials with the scope: https://www.googleapis.com/auth/cloud-identity.devices.lookup If multiple properties are provided, only DeviceUsers having all of these properties are considered as matches - i.e. the query behaves like an AND. Different platforms require different amounts of information from the caller to ensure that the DeviceUser is uniquely identified. - iOS: If either the `partner` or `ios_device_id` field is provided, then both fields are required. - Android: Specifying the `android_id` field is required. - Desktop: Specifying the `raw_resource_id` field is required.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.devices.lookup`
- Request: —; Response: [`GoogleAppsCloudidentityDevicesV1LookupSelfDeviceUsersResponse` (v1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#googleappscloudidentitydevicesv1lookupselfdeviceusersresponse), [`LookupSelfDeviceUsersResponse` (v1beta1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#lookupselfdeviceusersresponse)

### `cloudidentity.devices.deviceUsers.wipe`

- Versions: v1, v1beta1
- `POST https://cloudidentity.googleapis.com/v1/{+name}:wipe`
- Wipes the user's account on a device. Other data on the device that is not associated with the user's work account is not affected. For example, if a Gmail app is installed on a device that is used for personal and work purposes, and the user is logged in to the Gmail app with their personal account as well as their work account, wiping the "deviceUser" by their work administrator will not affect their personal account within Gmail or other apps such as Photos.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.devices`
- Request: [`GoogleAppsCloudidentityDevicesV1WipeDeviceUserRequest` (v1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#googleappscloudidentitydevicesv1wipedeviceuserrequest), [`WipeDeviceUserRequest` (v1beta1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#wipedeviceuserrequest); Response: `Operation`

### `cloudidentity.devices.get`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+name}`
- Retrieves the specified device.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.devices`, `https://www.googleapis.com/auth/cloud-identity.devices.readonly`
- Request: —; Response: [`GoogleAppsCloudidentityDevicesV1Device` (v1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#googleappscloudidentitydevicesv1device), [`Device` (v1beta1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#device)

### `cloudidentity.devices.list`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/devices`
- Lists/Searches devices.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.devices`, `https://www.googleapis.com/auth/cloud-identity.devices.readonly`
- Request: —; Response: [`GoogleAppsCloudidentityDevicesV1ListDevicesResponse` (v1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#googleappscloudidentitydevicesv1listdevicesresponse), [`ListDevicesResponse` (v1beta1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#listdevicesresponse)

### `cloudidentity.devices.wipe`

- Versions: v1, v1beta1
- `POST https://cloudidentity.googleapis.com/v1/{+name}:wipe`
- Wipes all data on the specified device.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.devices`
- Request: [`GoogleAppsCloudidentityDevicesV1WipeDeviceRequest` (v1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#googleappscloudidentitydevicesv1wipedevicerequest), [`WipeDeviceRequest` (v1beta1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#wipedevicerequest); Response: `Operation`

### `cloudidentity.groups.create`

- Versions: v1, v1beta1
- `POST https://cloudidentity.googleapis.com/v1/groups`
- Creates a Group.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Group` (v1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#group), [`Group` (v1beta1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#group-v1beta1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `posixGroups` (v1beta1 only). Send only the fields of the version you call.

### `cloudidentity.groups.delete`

- Versions: v1, v1beta1
- `DELETE https://cloudidentity.googleapis.com/v1/{+name}`
- Deletes a `Group`.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudidentity.groups.get`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+name}`
- Retrieves a `Group`.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-identity.groups.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Group` (v1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#group), [`Group` (v1beta1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#group-v1beta1)

### `cloudidentity.groups.getSecuritySettings`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+name}`
- Get Security Settings
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-identity.groups.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SecuritySettings`

### `cloudidentity.groups.list`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/groups`
- Lists the `Group` resources under a customer or namespace.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-identity.groups.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListGroupsResponse`](../../rest-schemas/cloudidentity/cloudidentity-1.md#listgroupsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `cloudidentity.groups.lookup`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/groups:lookup`
- Looks up the resource name (https://cloud.google.com/apis/design/resource_names) of a `Group` by its `EntityKey`.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-identity.groups.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `LookupGroupNameResponse`

### `cloudidentity.groups.memberships.checkTransitiveMembership`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+parent}/memberships:checkTransitiveMembership`
- Check a potential member for membership in a group. \*\*Note:\*\* This feature is only available to Google Workspace Enterprise Standard, Enterprise Plus, and Enterprise for Education; and Cloud Identity Premium accounts. If the account of the member is not one of these, a 403 (PERMISSION_DENIED) HTTP status code will be returned. A member has membership to a group as long as there is a single viewable transitive membership between the group and the member. The actor must have view permissions to at least one transitive membership between the member and group.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-identity.groups.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `CheckTransitiveMembershipResponse`

### `cloudidentity.groups.memberships.create`

- Versions: v1, v1beta1
- `POST https://cloudidentity.googleapis.com/v1/{+parent}/memberships`
- Creates a `Membership`.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Membership` (v1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#membership), [`Membership` (v1beta1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#membership-v1beta1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `memberKey` (v1beta1 only). Send only the fields of the version you call.

### `cloudidentity.groups.memberships.delete`

- Versions: v1, v1beta1
- `DELETE https://cloudidentity.googleapis.com/v1/{+name}`
- Deletes a `Membership`.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudidentity.groups.memberships.get`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+name}`
- Retrieves a `Membership`.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-identity.groups.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`Membership` (v1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#membership), [`Membership` (v1beta1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#membership-v1beta1)

### `cloudidentity.groups.memberships.getMembershipGraph`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+parent}/memberships:getMembershipGraph`
- Get a membership graph of just a member or both a member and a group. \*\*Note:\*\* This feature is only available to Google Workspace Enterprise Standard, Enterprise Plus, and Enterprise for Education; and Cloud Identity Premium accounts. If the account of the member is not one of these, a 403 (PERMISSION_DENIED) HTTP status code will be returned. Given a member, the response will contain all membership paths from the member. Given both a group and a member, the response will contain all membership paths between the group and the member.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-identity.groups.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudidentity.groups.memberships.list`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+parent}/memberships`
- Lists the `Membership`s within a `Group`.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-identity.groups.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`ListMembershipsResponse`](../../rest-schemas/cloudidentity/cloudidentity-1.md#listmembershipsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `cloudidentity.groups.memberships.lookup`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+parent}/memberships:lookup`
- Looks up the resource name (https://cloud.google.com/apis/design/resource_names) of a `Membership` by its `EntityKey`.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-identity.groups.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `LookupMembershipNameResponse`

### `cloudidentity.groups.memberships.modifyMembershipRoles`

- Versions: v1, v1beta1
- `POST https://cloudidentity.googleapis.com/v1/{+name}:modifyMembershipRoles`
- Modifies the `MembershipRole`s of a `Membership`.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `ModifyMembershipRolesRequest`; Response: [`ModifyMembershipRolesResponse`](../../rest-schemas/cloudidentity/cloudidentity-1.md#modifymembershiprolesresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `cloudidentity.groups.memberships.searchDirectGroups`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+parent}/memberships:searchDirectGroups`
- Searches direct groups of a member. Groups for which the actor does not have the permission to view memberships are silently filtered out.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-identity.groups.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SearchDirectGroupsResponse`

### `cloudidentity.groups.memberships.searchTransitiveGroups`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+parent}/memberships:searchTransitiveGroups`
- Search transitive groups of a member. \*\*Note:\*\* This feature is only available to Google Workspace Enterprise Standard, Enterprise Plus, and Enterprise for Education; and Cloud Identity Premium accounts. If the account of the member is not one of these, a 403 (PERMISSION_DENIED) HTTP status code will be returned. A transitive group is any group that has a direct or indirect membership to the member. Actor must have view permissions all transitive groups.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-identity.groups.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SearchTransitiveGroupsResponse`

### `cloudidentity.groups.memberships.searchTransitiveMemberships`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+parent}/memberships:searchTransitiveMemberships`
- Search transitive memberships of a group. \*\*Note:\*\* This feature is only available to Google Workspace Enterprise Standard, Enterprise Plus, and Enterprise for Education; and Cloud Identity Premium accounts. If the account of the group is not one of these, a 403 (PERMISSION_DENIED) HTTP status code will be returned. A transitive membership is any direct or indirect membership of a group. Actor must have view permissions to all transitive memberships.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-identity.groups.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `SearchTransitiveMembershipsResponse`

### `cloudidentity.groups.patch`

- Versions: v1, v1beta1
- `PATCH https://cloudidentity.googleapis.com/v1/{+name}`
- Updates a `Group`.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-platform`
- Request: [`Group` (v1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#group), [`Group` (v1beta1)](../../rest-schemas/cloudidentity/cloudidentity-1.md#group-v1beta1); Response: `Operation`
- Request body fields that not every version has (Discovery documents): `posixGroups` (v1beta1 only). Send only the fields of the version you call.

### `cloudidentity.groups.search`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/groups:search`
- Searches for `Group` resources matching a specified query.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-identity.groups.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`SearchGroupsResponse`](../../rest-schemas/cloudidentity/cloudidentity-1.md#searchgroupsresponse) (same fields in v1, v1beta1; types it references differ by version, so follow the definition of the version you call in the `schemas` of that version's pinned Discovery document (linked in Notes))

### `cloudidentity.groups.updateSecuritySettings`

- Versions: v1, v1beta1
- `PATCH https://cloudidentity.googleapis.com/v1/{+name}`
- Update Security Settings
- Scopes: `https://www.googleapis.com/auth/cloud-identity.groups`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `SecuritySettings`; Response: `Operation`

### `cloudidentity.inboundOidcSsoProfiles.create`

- Versions: v1, v1beta1
- `POST https://cloudidentity.googleapis.com/v1/inboundOidcSsoProfiles`
- Creates an InboundOidcSsoProfile for a customer. When the target customer has enabled Multi-party approval for sensitive actions (https://support.google.com/a/answer/13790448), the `Operation` in the response will have `"done": false`, it will not have a response, and the metadata will have `"state": "awaiting-multi-party-approval"`.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.inboundsso`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `InboundOidcSsoProfile`; Response: `Operation`

### `cloudidentity.inboundOidcSsoProfiles.delete`

- Versions: v1, v1beta1
- `DELETE https://cloudidentity.googleapis.com/v1/{+name}`
- Deletes an InboundOidcSsoProfile.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.inboundsso`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudidentity.inboundOidcSsoProfiles.get`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+name}`
- Gets an InboundOidcSsoProfile.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.inboundsso`, `https://www.googleapis.com/auth/cloud-identity.inboundsso.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `InboundOidcSsoProfile`

### `cloudidentity.inboundOidcSsoProfiles.list`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/inboundOidcSsoProfiles`
- Lists InboundOidcSsoProfile objects for a Google enterprise customer.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.inboundsso`, `https://www.googleapis.com/auth/cloud-identity.inboundsso.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListInboundOidcSsoProfilesResponse`

### `cloudidentity.inboundOidcSsoProfiles.patch`

- Versions: v1, v1beta1
- `PATCH https://cloudidentity.googleapis.com/v1/{+name}`
- Updates an InboundOidcSsoProfile. When the target customer has enabled Multi-party approval for sensitive actions (https://support.google.com/a/answer/13790448), the `Operation` in the response will have `"done": false`, it will not have a response, and the metadata will have `"state": "awaiting-multi-party-approval"`.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.inboundsso`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `InboundOidcSsoProfile`; Response: `Operation`

### `cloudidentity.inboundSamlSsoProfiles.create`

- Versions: v1, v1beta1
- `POST https://cloudidentity.googleapis.com/v1/inboundSamlSsoProfiles`
- Creates an InboundSamlSsoProfile for a customer. When the target customer has enabled Multi-party approval for sensitive actions (https://support.google.com/a/answer/13790448), the `Operation` in the response will have `"done": false`, it will not have a response, and the metadata will have `"state": "awaiting-multi-party-approval"`.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.inboundsso`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `InboundSamlSsoProfile`; Response: `Operation`

### `cloudidentity.inboundSamlSsoProfiles.delete`

- Versions: v1, v1beta1
- `DELETE https://cloudidentity.googleapis.com/v1/{+name}`
- Deletes an InboundSamlSsoProfile.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.inboundsso`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudidentity.inboundSamlSsoProfiles.get`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+name}`
- Gets an InboundSamlSsoProfile.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.inboundsso`, `https://www.googleapis.com/auth/cloud-identity.inboundsso.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `InboundSamlSsoProfile`

### `cloudidentity.inboundSamlSsoProfiles.idpCredentials.add`

- Versions: v1, v1beta1
- `POST https://cloudidentity.googleapis.com/v1/{+parent}/idpCredentials:add`
- Adds an IdpCredential. Up to 2 credentials are allowed. When the target customer has enabled Multi-party approval for sensitive actions (https://support.google.com/a/answer/13790448), the `Operation` in the response will have `"done": false`, it will not have a response, and the metadata will have `"state": "awaiting-multi-party-approval"`.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.inboundsso`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `AddIdpCredentialRequest`; Response: `Operation`

### `cloudidentity.inboundSamlSsoProfiles.idpCredentials.delete`

- Versions: v1, v1beta1
- `DELETE https://cloudidentity.googleapis.com/v1/{+name}`
- Deletes an IdpCredential.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.inboundsso`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudidentity.inboundSamlSsoProfiles.idpCredentials.get`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+name}`
- Gets an IdpCredential.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.inboundsso`, `https://www.googleapis.com/auth/cloud-identity.inboundsso.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `IdpCredential`

### `cloudidentity.inboundSamlSsoProfiles.idpCredentials.list`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+parent}/idpCredentials`
- Returns a list of IdpCredentials in an InboundSamlSsoProfile.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.inboundsso`, `https://www.googleapis.com/auth/cloud-identity.inboundsso.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListIdpCredentialsResponse`

### `cloudidentity.inboundSamlSsoProfiles.list`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/inboundSamlSsoProfiles`
- Lists InboundSamlSsoProfiles for a customer.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.inboundsso`, `https://www.googleapis.com/auth/cloud-identity.inboundsso.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListInboundSamlSsoProfilesResponse`

### `cloudidentity.inboundSamlSsoProfiles.patch`

- Versions: v1, v1beta1
- `PATCH https://cloudidentity.googleapis.com/v1/{+name}`
- Updates an InboundSamlSsoProfile. When the target customer has enabled Multi-party approval for sensitive actions (https://support.google.com/a/answer/13790448), the `Operation` in the response will have `"done": false`, it will not have a response, and the metadata will have `"state": "awaiting-multi-party-approval"`.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.inboundsso`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `InboundSamlSsoProfile`; Response: `Operation`

### `cloudidentity.inboundSsoAssignments.create`

- Versions: v1, v1beta1
- `POST https://cloudidentity.googleapis.com/v1/inboundSsoAssignments`
- Creates an InboundSsoAssignment for users and devices in a `Customer` under a given `Group` or `OrgUnit`.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.inboundsso`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `InboundSsoAssignment`; Response: `Operation`

### `cloudidentity.inboundSsoAssignments.delete`

- Versions: v1, v1beta1
- `DELETE https://cloudidentity.googleapis.com/v1/{+name}`
- Deletes an InboundSsoAssignment. To disable SSO, Create (or Update) an assignment that has `sso_mode` == `SSO_OFF`.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.inboundsso`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `Operation`

### `cloudidentity.inboundSsoAssignments.get`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+name}`
- Gets an InboundSsoAssignment.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.inboundsso`, `https://www.googleapis.com/auth/cloud-identity.inboundsso.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `InboundSsoAssignment`

### `cloudidentity.inboundSsoAssignments.list`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/inboundSsoAssignments`
- Lists the InboundSsoAssignments for a `Customer`.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.inboundsso`, `https://www.googleapis.com/auth/cloud-identity.inboundsso.readonly`, `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `ListInboundSsoAssignmentsResponse`

### `cloudidentity.inboundSsoAssignments.patch`

- Versions: v1, v1beta1
- `PATCH https://cloudidentity.googleapis.com/v1/{+name}`
- Updates an InboundSsoAssignment. The body of this request is the `inbound_sso_assignment` field and the `update_mask` is relative to that. For example: a PATCH to `/v1/inboundSsoAssignments/0abcdefg1234567&update_mask=rank` with a body of `{ "rank": 1 }` moves that (presumably group-targeted) SSO assignment to the highest priority and shifts any other group-targeted assignments down in priority.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.inboundsso`, `https://www.googleapis.com/auth/cloud-platform`
- Request: `InboundSsoAssignment`; Response: `Operation`

### `cloudidentity.orgUnits.memberships.list`

- Versions: v1beta1
- `GET https://cloudidentity.googleapis.com/v1beta1/{+parent}/memberships`
- List OrgMembership resources in an OrgUnit treated as 'parent'. Parent format: orgUnits/{$orgUnitId} where `$orgUnitId` is the `orgUnitId` from the Admin SDK `OrgUnit` resource (https://developers.google.com/admin-sdk/directory/reference/rest/v1/orgunits)
- Scopes: `https://www.googleapis.com/auth/cloud-identity.orgunits`, `https://www.googleapis.com/auth/cloud-identity.orgunits.readonly`
- Request: —; Response: `ListOrgMembershipsResponse`

### `cloudidentity.orgUnits.memberships.move`

- Versions: v1beta1
- `POST https://cloudidentity.googleapis.com/v1beta1/{+name}:move`
- Move an OrgMembership to a new OrgUnit. NOTE: This is an atomic copy-and-delete. The resource will have a new copy under the destination OrgUnit and be deleted from the source OrgUnit. The resource can only be searched under the destination OrgUnit afterwards.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.orgunits`
- Request: `MoveOrgMembershipRequest`; Response: `Operation`

### `cloudidentity.policies.create`

- Versions: v1, v1beta1
- `POST https://cloudidentity.googleapis.com/v1/policies`
- Create a policy.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.policies`
- Request: `Policy`; Response: `Operation`

### `cloudidentity.policies.delete`

- Versions: v1, v1beta1
- `DELETE https://cloudidentity.googleapis.com/v1/{+name}`
- Delete a policy.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.policies`
- Request: —; Response: `Operation`

### `cloudidentity.policies.get`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/{+name}`
- Get a policy.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.policies`, `https://www.googleapis.com/auth/cloud-identity.policies.readonly`
- Request: —; Response: `Policy`

### `cloudidentity.policies.list`

- Versions: v1, v1beta1
- `GET https://cloudidentity.googleapis.com/v1/policies`
- List policies.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.policies`, `https://www.googleapis.com/auth/cloud-identity.policies.readonly`
- Request: —; Response: `ListPoliciesResponse`

### `cloudidentity.policies.patch`

- Versions: v1, v1beta1
- `PATCH https://cloudidentity.googleapis.com/v1/{+name}`
- Update a policy.
- Scopes: `https://www.googleapis.com/auth/cloud-identity.policies`
- Request: `Policy`; Response: `Operation`

### Example request

Generated from the Discovery entry of `cloudidentity.allowlistedDomains.get` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/allowlistedDomains/ALLOWLISTED_DOMAIN HTTP/1.1
Host: cloudidentity.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `cloudidentity.allowlistedDomains.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Specifies the resource name (https://google.aip.dev/122) of the domain to delete. Format for this method (from its `flatPath`): `allowlistedDomains/{allowlistedDomainsId}`. |

### `cloudidentity.allowlistedDomains.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Specifies the resource name (https://google.aip.dev/122) of the domain to retrieve. Format for this method (from its `flatPath`): `allowlistedDomains/{allowlistedDomainsId}`. |

### `cloudidentity.allowlistedDomains.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `filter` | query | string | no | Optional. Provides an optional filter for list results. Currently, only exact matches on the domain are supported, such as "domain = 'google.com'", with no composite conditions. |
| `pageSize` | query | integer (int32) | no | Optional. Specifies the requested page size. If unspecified, the service returns at most 5000 domains. The maximum value is 5000; values above 5000 coerce to 5000. The limits can change over time. |
| `pageToken` | query | string | no | Optional. Identifies a token from a previous page of results, if any. In the REST JSON response the field is `nextPageToken` (`ListAllowlistedDomainsResponse`); pass its value as `pageToken`. |

### `cloudidentity.customers.userinvitations.cancel` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. `UserInvitation` name in the format `customers/{customer}/userinvitations/{user_email_address}` |

### `cloudidentity.customers.userinvitations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. `UserInvitation` name in the format `customers/{customer}/userinvitations/{user_email_address}`. Format for this method (from its `flatPath`): `customers/{customersId}/userinvitations/{userinvitationsId}`. |

### `cloudidentity.customers.userinvitations.isInvitableUser` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. `UserInvitation` name in the format `customers/{customer}/userinvitations/{user_email_address}` |

### `cloudidentity.customers.userinvitations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The customer ID of the Google Workspace or Cloud Identity account the UserInvitation resources are associated with. Format for this method (from its `flatPath`): `customers/{customersId}`. |
| `filter` | query | string | no | Optional. A query string for filtering `UserInvitation` results by their current state, in the format: `"state=='invited'"`. |
| `orderBy` | query | string | no | Optional. The sort order of the list results. You can sort the results in descending order based on either email or last update timestamp but not both, using `order_by="email desc"`. Currently, sorting is supported for `update_time asc`, `update_time desc`, `email asc`, and `email desc`. If not specified, results will be returned based on `email asc` order. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of UserInvitation resources to return. If unspecified, at most 100 resources will be returned. The maximum value is 200; values above 200 will be set to 200. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListUserInvitations` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListBooks` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListUserInvitationsResponse`); pass its value as `pageToken`. |

### `cloudidentity.customers.userinvitations.send` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. `UserInvitation` name in the format `customers/{customer}/userinvitations/{user_email_address}` |

### `cloudidentity.devices.cancelWipe` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name (https://cloud.google.com/apis/design/resource_names) of the Device in format: `devices/{device}`, where device is the unique ID assigned to the Device. Format for this method (from its `flatPath`): `devices/{devicesId}`. |

### `cloudidentity.devices.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `customer` | query | string | no | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer}`, where customer is the customer to whom the device belongs. Only in v1 (not in v1beta1). |

### `cloudidentity.devices.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name (https://cloud.google.com/apis/design/resource_names) of the Device in format: `devices/{device}`, where device is the unique ID assigned to the Device. Format for this method (from its `flatPath`): `devices/{devicesId}`. |
| `customer` | query | string | no | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer}`, where customer is the customer to whom the device belongs. |

### `cloudidentity.devices.deviceUsers.approve` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name (https://cloud.google.com/apis/design/resource_names) of the Device in format: `devices/{device}/deviceUsers/{device_user}`, where device is the unique ID assigned to the Device, and device_user is the unique ID assigned to the User. Format for this method (from its `flatPath`): `devices/{devicesId}/deviceUsers/{deviceUsersId}`. |

### `cloudidentity.devices.deviceUsers.block` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name (https://cloud.google.com/apis/design/resource_names) of the Device in format: `devices/{device}/deviceUsers/{device_user}`, where device is the unique ID assigned to the Device, and device_user is the unique ID assigned to the User. Format for this method (from its `flatPath`): `devices/{devicesId}/deviceUsers/{deviceUsersId}`. |

### `cloudidentity.devices.deviceUsers.cancelWipe` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name (https://cloud.google.com/apis/design/resource_names) of the Device in format: `devices/{device}/deviceUsers/{device_user}`, where device is the unique ID assigned to the Device, and device_user is the unique ID assigned to the User. Format for this method (from its `flatPath`): `devices/{devicesId}/deviceUsers/{deviceUsersId}`. |

### `cloudidentity.devices.deviceUsers.clientStates.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name (https://cloud.google.com/apis/design/resource_names) of the ClientState in format: `devices/{device}/deviceUsers/{device_user}/clientStates/{partner}`, where `device` is the unique ID assigned to the Device, `device_user` is the unique ID assigned to the User and `partner` identifies the partner storing the data. To get the client state for devices belonging to your own organization, the `partnerId` is in the format: `customerId-*anystring*`. Where the `customerId` is your organization's customer ID and `anystring` is any suffix. This suffix is used in setting up Custom Access Levels in Context-Aware Access. You may use `my_customer` instead of the customer ID for devices managed by your own organization. You may specify `-` in place of the `{device}`, so the ClientState resource name can be: `devices/-/deviceUsers/{device_user_resource}/clientStates/{partner}`. Format for this method (from its `flatPath`): `devices/{devicesId}/deviceUsers/{deviceUsersId}/clientStates/{clientStatesId}`. |
| `customer` | query | string | no | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer}`, where customer is the customer to whom the device belongs. |

### `cloudidentity.devices.deviceUsers.clientStates.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. To list all ClientStates, set this to "devices/-/deviceUsers/-". To list all ClientStates owned by a DeviceUser, set this to the resource name of the DeviceUser. Format: devices/{device}/deviceUsers/{deviceUser} |
| `customer` | query | string | no | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer}`, where customer is the customer to whom the device belongs. |
| `filter` | query | string | no | Optional. Additional restrictions when fetching list of client states. |
| `orderBy` | query | string | no | Optional. Order specification for client states in the response. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListClientStates` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListClientStates` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleAppsCloudidentityDevicesV1ListClientStatesResponse`); pass its value as `pageToken`. |

### `cloudidentity.devices.deviceUsers.clientStates.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Resource name (https://cloud.google.com/apis/design/resource_names) of the ClientState in format: `devices/{device}/deviceUsers/{device_user}/clientState/{partner}`, where partner corresponds to the partner storing the data. For partners belonging to the "BeyondCorp Alliance", this is the partner ID specified to you by Google. For all other callers, this is a string of the form: `{customer}-suffix`, where `customer` is your customer ID. The \*suffix\* is any string the caller specifies. This string will be displayed verbatim in the administration console. This suffix is used in setting up Custom Access Levels in Context-Aware Access. Your organization's customer ID can be obtained from the URL: `GET https://www.googleapis.com/admin/directory/v1/customers/my_customer` The `id` field in the response contains the customer ID starting with the letter 'C'. The customer ID to be used in this API is the string after the letter 'C' (not including 'C'). Format for this method (from its `flatPath`): `devices/{devicesId}/deviceUsers/{deviceUsersId}/clientStates/{clientStatesId}`. |
| `customer` | query | string | no | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer}`, where customer is the customer to whom the device belongs. |
| `updateMask` | query | string (google-fieldmask) | no | Optional. Comma-separated list of fully qualified names of fields to be updated. If not specified, all updatable fields in ClientState are updated. |

### `cloudidentity.devices.deviceUsers.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name (https://cloud.google.com/apis/design/resource_names) of the Device in format: `devices/{device}/deviceUsers/{device_user}`, where device is the unique ID assigned to the Device, and device_user is the unique ID assigned to the User. Format for this method (from its `flatPath`): `devices/{devicesId}/deviceUsers/{deviceUsersId}`. |
| `customer` | query | string | no | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer}`, where customer is the customer to whom the device belongs. |

### `cloudidentity.devices.deviceUsers.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name (https://cloud.google.com/apis/design/resource_names) of the Device in format: `devices/{device}/deviceUsers/{device_user}`, where device is the unique ID assigned to the Device, and device_user is the unique ID assigned to the User. Format for this method (from its `flatPath`): `devices/{devicesId}/deviceUsers/{deviceUsersId}`. |
| `customer` | query | string | no | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer}`, where customer is the customer to whom the device belongs. |

### `cloudidentity.devices.deviceUsers.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. To list all DeviceUsers, set this to "devices/-". To list all DeviceUsers owned by a device, set this to the resource name of the device. Format: devices/{device} |
| `customer` | query | string | no | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer. If you're using this API for your own organization, use `customers/my_customer` If you're using this API to manage another organization, use `customers/{customer}`, where customer is the customer to whom the device belongs. |
| `filter` | query | string | no | Optional. Additional restrictions when fetching list of devices. For a list of search fields, refer to Mobile device search fields (https://developers.google.com/admin-sdk/directory/v1/search-operators). Multiple search fields are separated by the space character. |
| `orderBy` | query | string | no | Optional. Order specification for devices in the response. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of DeviceUsers to return. If unspecified, at most 5 DeviceUsers will be returned. The maximum value is 20; values above 20 will be coerced to 20. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListDeviceUsers` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListBooks` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleAppsCloudidentityDevicesV1ListDeviceUsersResponse`); pass its value as `pageToken`. |

### `cloudidentity.devices.deviceUsers.lookup` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Must be set to "devices/-/deviceUsers" to search across all DeviceUser belonging to the user. Format for this method (from its `flatPath`): `devices/{devicesId}/deviceUsers`. |
| `androidId` | query | string | no | Android Id returned by Settings.Secure#ANDROID_ID (https://developer.android.com/reference/android/provider/Settings.Secure.html#ANDROID_ID). |
| `iosDeviceId` | query | string | no | Optional. The partner-specified device identifier assigned to the iOS device that initiated the Lookup API call. This string must match the value of the iosDeviceId key in the app config dictionary provided to Google Workspace apps. |
| `pageSize` | query | integer (int32) | no | The maximum number of DeviceUsers to return. If unspecified, at most 20 DeviceUsers will be returned. The maximum value is 20; values above 20 will be coerced to 20. |
| `pageToken` | query | string | no | A page token, received from a previous `LookupDeviceUsers` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `LookupDeviceUsers` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleAppsCloudidentityDevicesV1LookupSelfDeviceUsersResponse`); pass its value as `pageToken`. |
| `partner` | query | string | no | Optional. The partner ID of the calling iOS app. This string must match the value of the partner key within the app configuration dictionary provided to Google Workspace apps. |
| `rawResourceId` | query | string | no | Raw Resource Id used by Google Endpoint Verification. If the user is enrolled into Google Endpoint Verification, this id will be saved as the 'device_resource_id' field in the following platform dependent files. Mac: ~/.secureConnect/context_aware_config.json Windows: C:\Users\\%USERPROFILE%\\.secureConnect\context_aware_config.json Linux: ~/.secureConnect/context_aware_config.json |
| `userId` | query | string | no | The user whose DeviceUser's resource name will be fetched. Must be set to 'me' to fetch the DeviceUser's resource name for the calling user. |

### `cloudidentity.devices.deviceUsers.wipe` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name (https://cloud.google.com/apis/design/resource_names) of the Device in format: `devices/{device}/deviceUsers/{device_user}`, where device is the unique ID assigned to the Device, and device_user is the unique ID assigned to the User. Format for this method (from its `flatPath`): `devices/{devicesId}/deviceUsers/{deviceUsersId}`. |

### `cloudidentity.devices.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name (https://cloud.google.com/apis/design/resource_names) of the Device in the format: `devices/{device}`, where device is the unique ID assigned to the Device. Format for this method (from its `flatPath`): `devices/{devicesId}`. |
| `customer` | query | string | no | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the Customer in the format: `customers/{customer}`, where customer is the customer to whom the device belongs. If you're using this API for your own organization, use `customers/my_customer`. If you're using this API to manage another organization, use `customers/{customer}`, where customer is the customer to whom the device belongs. |

### `cloudidentity.devices.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `customer` | query | string | no | Optional. Resource name (https://cloud.google.com/apis/design/resource_names) of the customer in the format: `customers/{customer}`, where customer is the customer to whom the device belongs. If you're using this API for your own organization, use `customers/my_customer`. If you're using this API to manage another organization, use `customers/{customer}`, where customer is the customer to whom the device belongs. |
| `filter` | query | string | no | Optional. Additional restrictions when fetching list of devices. For a list of search fields, refer to Mobile device search fields (https://developers.google.com/admin-sdk/directory/v1/search-operators). Multiple search fields are separated by the space character. |
| `orderBy` | query | string | no | Optional. Order specification for devices in the response. Only one of the following field names may be used to specify the order: `create_time`, `last_sync_time`, `model`, `os_version`, `device_type` and `serial_number`. `desc` may be specified optionally at the end to specify results to be sorted in descending order. Default order is ascending. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of Devices to return. If unspecified, at most 20 Devices will be returned. The maximum value is 100; values above 100 will be coerced to 100. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListDevices` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListDevices` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`GoogleAppsCloudidentityDevicesV1ListDevicesResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | Optional. The view to use for the List request. Values: `VIEW_UNSPECIFIED`, `COMPANY_INVENTORY`, `USER_ASSIGNED_DEVICES`. |

### `cloudidentity.devices.wipe` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Resource name (https://cloud.google.com/apis/design/resource_names) of the Device in format: `devices/{device}/deviceUsers/{device_user}`, where device is the unique ID assigned to the Device, and device_user is the unique ID assigned to the User. Format for this method (from its `flatPath`): `devices/{devicesId}`. |

### `cloudidentity.groups.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `initialGroupConfig` | query | string enum | no | Optional. The initial configuration option for the `Group`. Values: `INITIAL_GROUP_CONFIG_UNSPECIFIED`, `WITH_INITIAL_OWNER`, `EMPTY`. |

### `cloudidentity.groups.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name (https://cloud.google.com/apis/design/resource_names) of the `Group` to retrieve. Must be of the form `groups/{group}`. Format for this method (from its `flatPath`): `groups/{groupsId}`. |

### `cloudidentity.groups.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name (https://cloud.google.com/apis/design/resource_names) of the `Group` to retrieve. Must be of the form `groups/{group}`. Format for this method (from its `flatPath`): `groups/{groupsId}`. |

### `cloudidentity.groups.getSecuritySettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The security settings to retrieve. Format: `groups/{group_id}/securitySettings`. Format for this method (from its `flatPath`): `groups/{groupsId}/securitySettings`. |
| `readMask` | query | string (google-fieldmask) | no | Field-level read mask of which fields to return. "\*" returns all fields. If not specified, all fields will be returned. May only contain the following field: `member_restriction`. In the REST URL, send each path in lowerCamelCase: `memberRestriction` (see Notes). |

### `cloudidentity.groups.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. Note that the number of results returned may be less than this value even if there are more available results. To fetch all results, clients must continue calling this method repeatedly until the response no longer contains a `next_page_token`. If unspecified, defaults to 200 for `View.BASIC` and to 50 for `View.FULL`. Must not be greater than 1000 for `View.BASIC` or 500 for `View.FULL`. In the REST JSON response the field is `nextPageToken` (`ListGroupsResponse`). |
| `pageToken` | query | string | no | The `next_page_token` value returned from a previous list request, if any. In the REST JSON response the field is `nextPageToken` (`ListGroupsResponse`); pass its value as `pageToken`. |
| `parent` | query | string | yes | Required. The parent resource under which to list all `Group` resources. Must be of the form `identitysources/{identity_source}` for external- identity-mapped groups or `customers/{customer_id}` for Google Groups. The `customer_id` must begin with "C" (for example, 'C046psxkn'). Find your customer ID. (https://support.google.com/cloudidentity/answer/10070793) |
| `view` | query | string enum | no | The level of detail to be returned. If unspecified, defaults to `View.BASIC`. Values: `VIEW_UNSPECIFIED`, `BASIC`, `FULL`. |

### `cloudidentity.groups.lookup` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `groupKey.id` | query | string | no | The ID of the entity. For Google-managed entities, the `id` should be the email address of an existing group or user. Email addresses need to adhere to name guidelines for users and groups (https://support.google.com/a/answer/9193374). For external-identity-mapped entities, the `id` must be a string conforming to the Identity Source's requirements. Must be unique within a `namespace`. |
| `groupKey.namespace` | query | string | no | The namespace in which the entity exists. If not specified, the `EntityKey` represents a Google-managed entity such as a Google user or a Google Group. If specified, the `EntityKey` represents an external-identity-mapped group. The namespace must correspond to an identity source created in Admin Console and must be in the form of `identitysources/{identity_source}`. |

### `cloudidentity.groups.memberships.checkTransitiveMembership` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Resource name (https://cloud.google.com/apis/design/resource_names) of the group to check the transitive membership in. Format: `groups/{group}`, where `group` is the unique id assigned to the Group to which the Membership belongs to. Format for this method (from its `flatPath`): `groups/{groupsId}`. |
| `query` | query | string | yes | Required. A CEL expression that MUST include member specification. This is a `required` field. Certain groups are uniquely identified by both a 'member_key_id' and a 'member_key_namespace', which requires an additional query input: 'member_key_namespace'. Example query: `member_key_id == 'member_key_id_value'` |

### `cloudidentity.groups.memberships.create` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent `Group` resource under which to create the `Membership`. Must be of the form `groups/{group}`. |

### `cloudidentity.groups.memberships.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name (https://cloud.google.com/apis/design/resource_names) of the `Membership` to delete. Must be of the form `groups/{group}/memberships/{membership}`. Format for this method (from its `flatPath`): `groups/{groupsId}/memberships/{membershipsId}`. |

### `cloudidentity.groups.memberships.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name (https://cloud.google.com/apis/design/resource_names) of the `Membership` to retrieve. Must be of the form `groups/{group}/memberships/{membership}`. Format for this method (from its `flatPath`): `groups/{groupsId}/memberships/{membershipsId}`. |

### `cloudidentity.groups.memberships.getMembershipGraph` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Resource name (https://cloud.google.com/apis/design/resource_names) of the group to search transitive memberships in. Format: `groups/{group}`, where `group` is the unique ID assigned to the Group to which the Membership belongs to. group can be a wildcard collection id "-". When a group is specified, the membership graph will be constrained to paths between the member (defined in the query) and the parent. If a wildcard collection is provided, all membership paths connected to the member will be returned. Format for this method (from its `flatPath`): `groups/{groupsId}`. |
| `query` | query | string | yes | Required. A CEL expression that MUST include member specification AND label(s). Certain groups are uniquely identified by both a 'member_key_id' and a 'member_key_namespace', which requires an additional query input: 'member_key_namespace'. Example query: `member_key_id == 'member_key_id_value' && in labels` |

### `cloudidentity.groups.memberships.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent `Group` resource under which to lookup the `Membership` name. Must be of the form `groups/{group}`. |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. Note that the number of results returned may be less than this value even if there are more available results. To fetch all results, clients must continue calling this method repeatedly until the response no longer contains a `next_page_token`. If unspecified, defaults to 200 for `GroupView.BASIC` and to 50 for `GroupView.FULL`. Must not be greater than 1000 for `GroupView.BASIC` or 500 for `GroupView.FULL`. In the REST JSON response the field is `nextPageToken` (`ListMembershipsResponse`). |
| `pageToken` | query | string | no | The `next_page_token` value returned from a previous search request, if any. In the REST JSON response the field is `nextPageToken` (`ListMembershipsResponse`); pass its value as `pageToken`. |
| `view` | query | string enum | no | The level of detail to be returned. If unspecified, defaults to `View.BASIC`. Values: `VIEW_UNSPECIFIED`, `BASIC`, `FULL`. Values only in some versions: `VIEW_UNSPECIFIED` (v1). |

### `cloudidentity.groups.memberships.lookup` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent `Group` resource under which to lookup the `Membership` name. Must be of the form `groups/{group}`. |
| `memberKey.id` | query | string | no | The ID of the entity. For Google-managed entities, the `id` should be the email address of an existing group or user. Email addresses need to adhere to name guidelines for users and groups (https://support.google.com/a/answer/9193374). For external-identity-mapped entities, the `id` must be a string conforming to the Identity Source's requirements. Must be unique within a `namespace`. |
| `memberKey.namespace` | query | string | no | The namespace in which the entity exists. If not specified, the `EntityKey` represents a Google-managed entity such as a Google user or a Google Group. If specified, the `EntityKey` represents an external-identity-mapped group. The namespace must correspond to an identity source created in Admin Console and must be in the form of `identitysources/{identity_source}`. |

### `cloudidentity.groups.memberships.modifyMembershipRoles` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name (https://cloud.google.com/apis/design/resource_names) of the `Membership` whose roles are to be modified. Must be of the form `groups/{group}/memberships/{membership}`. Format for this method (from its `flatPath`): `groups/{groupsId}/memberships/{membershipsId}`. |

### `cloudidentity.groups.memberships.searchDirectGroups` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Resource name (https://cloud.google.com/apis/design/resource_names) of the group to search transitive memberships in. Format: groups/{group_id}, where group_id is always '-' as this API will search across all groups for a given member. Format for this method (from its `flatPath`): `groups/{groupsId}`. |
| `orderBy` | query | string | no | The ordering of membership relation for the display name or email in the response. The syntax for this field can be found at https://cloud.google.com/apis/design/design_patterns#sorting_order. Example: Sort by the ascending display name: order_by="group_name" or order_by="group_name asc". Sort by the descending display name: order_by="group_name desc". Sort by the ascending group key: order_by="group_key" or order_by="group_key asc". Sort by the descending group key: order_by="group_key desc". |
| `pageSize` | query | integer (int32) | no | The default page size is 200 (max 1000). |
| `pageToken` | query | string | no | The `next_page_token` value returned from a previous list request, if any. In the REST JSON response the field is `nextPageToken` (`SearchDirectGroupsResponse`); pass its value as `pageToken`. |
| `query` | query | string | yes | Required. A CEL expression that MUST include member specification AND label(s). Users can search on label attributes of groups. CONTAINS match ('in') is supported on labels. Identity-mapped groups are uniquely identified by both a `member_key_id` and a `member_key_namespace`, which requires an additional query input: `member_key_namespace`. Example query: `member_key_id == 'member_key_id_value' && 'label_value' in labels` |

### `cloudidentity.groups.memberships.searchTransitiveGroups` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Resource name (https://cloud.google.com/apis/design/resource_names) of the group to search transitive memberships in. Format: `groups/{group}`, where `group` is always '-' as this API will search across all groups for a given member. Format for this method (from its `flatPath`): `groups/{groupsId}`. |
| `pageSize` | query | integer (int32) | no | The default page size is 200 (max 1000). |
| `pageToken` | query | string | no | The `next_page_token` value returned from a previous list request, if any. In the REST JSON response the field is `nextPageToken` (`SearchTransitiveGroupsResponse`); pass its value as `pageToken`. |
| `query` | query | string | yes | Required. A CEL expression that MUST include member specification AND label(s). This is a `required` field. Users can search on label attributes of groups. CONTAINS match ('in') is supported on labels. Identity-mapped groups are uniquely identified by both a `member_key_id` and a `member_key_namespace`, which requires an additional query input: `member_key_namespace`. Example query: `member_key_id == 'member_key_id_value' && in labels` Query may optionally contain equality operators on the parent of the group restricting the search within a particular customer, e.g. `parent == 'customers/{customer_id}'`. The `customer_id` must begin with "C" (for example, 'C046psxkn'). This filtering is only supported for Admins with groups read permissions on the input customer. Example query: `member_key_id == 'member_key_id_value' && in labels && parent == 'customers/C046psxkn'` |

### `cloudidentity.groups.memberships.searchTransitiveMemberships` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Resource name (https://cloud.google.com/apis/design/resource_names) of the group to search transitive memberships in. Format: `groups/{group}`, where `group` is the unique ID assigned to the Group. Format for this method (from its `flatPath`): `groups/{groupsId}`. |
| `pageSize` | query | integer (int32) | no | The default page size is 200 (max 1000). |
| `pageToken` | query | string | no | The `next_page_token` value returned from a previous list request, if any. In the REST JSON response the field is `nextPageToken` (`SearchTransitiveMembershipsResponse`); pass its value as `pageToken`. |

### `cloudidentity.groups.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name (https://cloud.google.com/apis/design/resource_names) of the `Group`. Shall be of the form `groups/{group}`. Format for this method (from its `flatPath`): `groups/{groupsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The names of fields to update. May only contain the following field names: `display_name`, `description`, `labels`. In the REST URL, send each path in lowerCamelCase: `displayName` (see Notes). |

### `cloudidentity.groups.search` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. Note that the number of results returned may be less than this value even if there are more available results. To fetch all results, clients must continue calling this method repeatedly until the response no longer contains a `next_page_token`. If unspecified, defaults to 200 for `GroupView.BASIC` and 50 for `GroupView.FULL`. Must not be greater than 1000 for `GroupView.BASIC` or 500 for `GroupView.FULL`. In the REST JSON response the field is `nextPageToken` (`SearchGroupsResponse`). |
| `pageToken` | query | string | no | The `next_page_token` value returned from a previous search request, if any. In the REST JSON response the field is `nextPageToken` (`SearchGroupsResponse`); pass its value as `pageToken`. |
| `query` | query | string | yes | Required. The search query. \* Must be specified in Common Expression Language (https://opensource.google/projects/cel). See CEL Introduction (https://github.com/google/cel-spec/blob/master/doc/intro.md) for CEL syntax usage and examples. \* Must contain equality operators on the parent, e.g. `parent == 'customers/{customer_id}'`. The `customer_id` must begin with "C" (for example, 'C046psxkn'). Find your customer ID. (https://support.google.com/cloudidentity/answer/10070793) \* Can contain optional inclusion operators on `labels` such as `'cloudidentity.googleapis.com/groups.discussion_forum' in labels`). \* Can contain an optional equality operator on `domain_name`. e.g. `domain_name == 'examplepetstore.com'` \* Can contain optional `startsWith/contains/equality` operators on `group_key`, e.g. `group_key.startsWith('dev')`, `group_key.contains('dev'), group_key == 'dev@examplepetstore.com'` \* Can contain optional `startsWith/contains/equality` operators on `display_name`, such as `display_name.startsWith('dev')` , `display_name.contains('dev')`, `display_name == 'dev'` Examples: \* Search for all discussion forums under a customer: `parent == 'customers/C046psxkn' && 'cloudidentity.googleapis.com/groups.discussion_forum' in labels` \* Search for groups with key starting with 'sales': `parent == 'customers/C046psxkn' && group_key.startsWith('sales')` \* Search for groups with display name containing 'test': `parent == 'customers/C046psxkn' && display_name.contains('test')` |
| `view` | query | string enum | no | The level of detail to be returned. If unspecified, defaults to `View.BASIC`. Values: `VIEW_UNSPECIFIED`, `BASIC`, `FULL`. Values only in some versions: `VIEW_UNSPECIFIED` (v1). |
| `orderBy` | query | string | no | The ordering of groups for the display name or email in the search groups response. The syntax for this field can be found at https://cloud.google.com/apis/design/design_patterns#sorting_order. Example: Sort by the ascending name: order_by="display_name" Sort by the descending group key email: order_by="group_key desc". Only in v1beta1 (not in v1). |

### `cloudidentity.groups.updateSecuritySettings` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. The resource name of the security settings. Shall be of the form `groups/{group_id}/securitySettings`. Format for this method (from its `flatPath`): `groups/{groupsId}/securitySettings`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The fully-qualified names of fields to update. May only contain the following field: `member_restriction.query`. In the REST URL, send each path in lowerCamelCase: `memberRestriction.query` (see Notes). |

### `cloudidentity.inboundOidcSsoProfiles.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name (https://cloud.google.com/apis/design/resource_names) of the InboundOidcSsoProfile to delete. Format: `inboundOidcSsoProfiles/{sso_profile_id}`. Format for this method (from its `flatPath`): `inboundOidcSsoProfiles/{inboundOidcSsoProfilesId}`. |

### `cloudidentity.inboundOidcSsoProfiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name (https://cloud.google.com/apis/design/resource_names) of the InboundOidcSsoProfile to get. Format: `inboundOidcSsoProfiles/{sso_profile_id}`. Format for this method (from its `flatPath`): `inboundOidcSsoProfiles/{inboundOidcSsoProfilesId}`. |

### `cloudidentity.inboundOidcSsoProfiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `filter` | query | string | no | A Common Expression Language (https://github.com/google/cel-spec) expression to filter the results. The only supported filter is filtering by customer. For example: `customer=="customers/C0123abc"`. Omitting the filter or specifying a filter of `customer=="customers/my_customer"` will return the profiles for the customer that the caller (authenticated user) belongs to. Specifying a filter of `customer==""` will return the global shared OIDC profiles. |
| `pageSize` | query | integer (int32) | no | The maximum number of InboundOidcSsoProfiles to return. The service may return fewer than this value. If omitted (or defaulted to zero) the server will use a sensible default. This default may change over time. The maximum allowed value is 100. Requests with page_size greater than that will be silently interpreted as having this maximum value. |
| `pageToken` | query | string | no | A page token, received from a previous `ListInboundOidcSsoProfiles` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListInboundOidcSsoProfiles` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListInboundOidcSsoProfilesResponse`); pass its value as `pageToken`. |

### `cloudidentity.inboundOidcSsoProfiles.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Resource name (https://cloud.google.com/apis/design/resource_names) of the OIDC SSO profile. Format for this method (from its `flatPath`): `inboundOidcSsoProfiles/{inboundOidcSsoProfilesId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to be updated. |

### `cloudidentity.inboundSamlSsoProfiles.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name (https://cloud.google.com/apis/design/resource_names) of the InboundSamlSsoProfile to delete. Format: `inboundSamlSsoProfiles/{sso_profile_id}`. Format for this method (from its `flatPath`): `inboundSamlSsoProfiles/{inboundSamlSsoProfilesId}`. |

### `cloudidentity.inboundSamlSsoProfiles.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name (https://cloud.google.com/apis/design/resource_names) of the InboundSamlSsoProfile to get. Format: `inboundSamlSsoProfiles/{sso_profile_id}`. Format for this method (from its `flatPath`): `inboundSamlSsoProfiles/{inboundSamlSsoProfilesId}`. |

### `cloudidentity.inboundSamlSsoProfiles.idpCredentials.add` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The InboundSamlSsoProfile that owns the IdpCredential. Format: `inboundSamlSsoProfiles/{sso_profile_id}` |

### `cloudidentity.inboundSamlSsoProfiles.idpCredentials.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name (https://cloud.google.com/apis/design/resource_names) of the IdpCredential to delete. Format: `inboundSamlSsoProfiles/{sso_profile_id}/idpCredentials/{idp_credential_id}`. Format for this method (from its `flatPath`): `inboundSamlSsoProfiles/{inboundSamlSsoProfilesId}/idpCredentials/{idpCredentialsId}`. |

### `cloudidentity.inboundSamlSsoProfiles.idpCredentials.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name (https://cloud.google.com/apis/design/resource_names) of the IdpCredential to retrieve. Format: `inboundSamlSsoProfiles/{sso_profile_id}/idpCredentials/{idp_credential_id}`. Format for this method (from its `flatPath`): `inboundSamlSsoProfiles/{inboundSamlSsoProfilesId}/idpCredentials/{idpCredentialsId}`. |

### `cloudidentity.inboundSamlSsoProfiles.idpCredentials.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The parent, which owns this collection of `IdpCredential`s. Format: `inboundSamlSsoProfiles/{sso_profile_id}` |
| `pageSize` | query | integer (int32) | no | The maximum number of `IdpCredential`s to return. The service may return fewer than this value. |
| `pageToken` | query | string | no | A page token, received from a previous `ListIdpCredentials` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListIdpCredentials` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListIdpCredentialsResponse`); pass its value as `pageToken`. |

### `cloudidentity.inboundSamlSsoProfiles.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `filter` | query | string | no | A Common Expression Language (https://github.com/google/cel-spec) expression to filter the results. The only supported filter is filtering by customer. For example: `customer=="customers/C0123abc"`. Omitting the filter or specifying a filter of `customer=="customers/my_customer"` will return the profiles for the customer that the caller (authenticated user) belongs to. |
| `pageSize` | query | integer (int32) | no | The maximum number of InboundSamlSsoProfiles to return. The service may return fewer than this value. If omitted (or defaulted to zero) the server will use a sensible default. This default may change over time. The maximum allowed value is 100. Requests with page_size greater than that will be silently interpreted as having this maximum value. |
| `pageToken` | query | string | no | A page token, received from a previous `ListInboundSamlSsoProfiles` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListInboundSamlSsoProfiles` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListInboundSamlSsoProfilesResponse`); pass its value as `pageToken`. |

### `cloudidentity.inboundSamlSsoProfiles.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Resource name (https://cloud.google.com/apis/design/resource_names) of the SAML SSO profile. Format for this method (from its `flatPath`): `inboundSamlSsoProfiles/{inboundSamlSsoProfilesId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to be updated. |

### `cloudidentity.inboundSsoAssignments.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name (https://cloud.google.com/apis/design/resource_names) of the InboundSsoAssignment to delete. Format: `inboundSsoAssignments/{assignment}`. Format for this method (from its `flatPath`): `inboundSsoAssignments/{inboundSsoAssignmentsId}`. |

### `cloudidentity.inboundSsoAssignments.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The resource name (https://cloud.google.com/apis/design/resource_names) of the InboundSsoAssignment to fetch. Format: `inboundSsoAssignments/{assignment}`. Format for this method (from its `flatPath`): `inboundSsoAssignments/{inboundSsoAssignmentsId}`. |

### `cloudidentity.inboundSsoAssignments.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `filter` | query | string | no | A CEL expression to filter the results. The only supported filter is filtering by customer. For example: `customer=="customers/C0123abc"`. Omitting the filter or specifying a filter of `customer=="customers/my_customer"` will return the assignments for the customer that the caller (authenticated user) belongs to. |
| `pageSize` | query | integer (int32) | no | The maximum number of assignments to return. The service may return fewer than this value. If omitted (or defaulted to zero) the server will use a sensible default. This default may change over time. The maximum allowed value is 100, though requests with page_size greater than that will be silently interpreted as having this maximum value. This may increase in the futue. |
| `pageToken` | query | string | no | A page token, received from a previous `ListInboundSsoAssignments` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListInboundSsoAssignments` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListInboundSsoAssignmentsResponse`); pass its value as `pageToken`. |

### `cloudidentity.inboundSsoAssignments.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Resource name (https://cloud.google.com/apis/design/resource_names) of the Inbound SSO Assignment. Format for this method (from its `flatPath`): `inboundSsoAssignments/{inboundSsoAssignmentsId}`. |
| `updateMask` | query | string (google-fieldmask) | yes | Required. The list of fields to be updated. |

### `cloudidentity.orgUnits.memberships.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. Immutable. OrgUnit which is queried for a list of memberships. Format: orgUnits/{$orgUnitId} where `$orgUnitId` is the `orgUnitId` from the Admin SDK `OrgUnit` resource (https://developers.google.com/admin-sdk/directory/reference/rest/v1/orgunits). |
| `customer` | query | string | yes | Required. Immutable. Customer that this OrgMembership belongs to. All authorization will happen on the role assignments of this customer. Format: customers/{$customerId} where `$customerId` is the `id` from the Admin SDK `Customer` resource (https://developers.google.com/admin-sdk/directory/reference/rest/v1/customers). You may also use `customers/my_customer` to specify your own organization. |
| `filter` | query | string | no | The search query. Must be specified in Common Expression Language (https://opensource.google/projects/cel). May only contain equality operators on the `type` (e.g., `type == 'shared_drive'`). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. The service may return fewer than this value. If omitted (or defaulted to zero) the server will default to 50. The maximum allowed value is 100, though requests with page_size greater than that will be silently interpreted as 100. |
| `pageToken` | query | string | no | A page token, received from a previous `OrgMembershipsService.ListOrgMemberships` call. Provide this to retrieve the subsequent page. When paginating, all other parameters provided to `ListOrgMembershipsRequest` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListOrgMembershipsResponse`); pass its value as `pageToken`. |

### `cloudidentity.orgUnits.memberships.move` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Immutable. The resource name (https://cloud.google.com/apis/design/resource_names) of the OrgMembership. Format: orgUnits/{$orgUnitId}/memberships/{$membership} The `$orgUnitId` is the `orgUnitId` from the Admin SDK `OrgUnit` resource (https://developers.google.com/admin-sdk/directory/reference/rest/v1/orgunits). To manage a Membership without specifying source `orgUnitId`, this API also supports the wildcard character '-' for `$orgUnitId` per https://google.aip.dev/159. The `$membership` shall be of the form `{$entityType};{$memberId}`, where `$entityType` is the enum value of OrgMembership.EntityType, and `memberId` is the `id` from Drive API (V3) `Drive` resource (https://developers.google.com/drive/api/v3/reference/drives#resource) for OrgMembership.EntityType.SHARED_DRIVE. Format for this method (from its `flatPath`): `orgUnits/{orgUnitsId}/memberships/{membershipsId}`. |

### `cloudidentity.policies.delete` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the policy to delete. Format: `policies/{policy}`. Format for this method (from its `flatPath`): `policies/{policiesId}`. |

### `cloudidentity.policies.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. The name of the policy to retrieve. Format: `policies/{policy}`. Format for this method (from its `flatPath`): `policies/{policiesId}`. |

### `cloudidentity.policies.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `filter` | query | string | no | Optional. A CEL expression for filtering the results. Policies can be filtered using the expression in the following ways: - Filter by application: `setting.type.matches('^settings/gmail\\..*$')` - Filter by setting type: `setting.type.matches('^.*\\.service_status$')` - Filter by customer: `customer == "customers/{customer}"` Where `customer` is the `id` from the Admin SDK `Customer` resource (https://developers.google.com/admin-sdk/directory/reference/rest/v1/customers). You may use `customers/my_customer` to specify your own organization. When no `customer` is mentioned it will be default to `customers/my_customer`. You may only filter on policies for a single customer at a time. The above clauses can be combined together in a single filter expression with the `&&` and `\|\|` operators, like in the following example: `customer == "customers/my_customer" && ( setting.type.matches('^settings/gmail\\..*$') \|\| setting.type.matches('^.*\\.service_status$') )`. |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return. The service can return fewer than this number. If omitted or set to `0`, the default is `50` results per page. The maximum allowed value is `100`. `page_size` values greater than `100` default to `100`. |
| `pageToken` | query | string | no | Optional. The pagination token received from a prior call to PoliciesService.ListPolicies to retrieve the next page of results. When paginating, all other parameters provided to `ListPoliciesRequest` must match the call that provided the page token. In the REST JSON response the field is `nextPageToken` (`ListPoliciesResponse`); pass its value as `pageToken`. |

### `cloudidentity.policies.patch` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required in the URL: names the resource that this method acts on. Identifier. The resource name (https://cloud.google.com/apis/design/resource_names) of the Policy. Format: policies/{policy}. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `cloudidentity` (retrieved 2026-12-23; byte-identical to `googleapiclient/discovery_cache/documents/cloudidentity.<version>.json` in google-api-python-client v2.204.1, commit `e891d4c`, use these pinned files for type lookups: v1 (revision 20261116) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/cloudidentity.v1.json, v1beta1 (revision 20261116) https://github.com/googleapis/google-api-python-client/blob/e891d4cc165f399f9f2619e4ad62095154e634a7/googleapiclient/discovery_cache/documents/cloudidentity.v1beta1.json). Resources on this page: allowlistedDomains, customers, devices, groups, inboundOidcSsoProfiles, inboundSamlSsoProfiles, inboundSsoAssignments, orgUnits, policies.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/cloudidentity/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Path variables whose description starts with "Output only" are still required in the URL: they name the resource that the method acts on, so they are `yes` in the Required column: `name` in `cloudidentity.devices.deviceUsers.clientStates.patch`, `name` in `cloudidentity.groups.patch`, `name` in `cloudidentity.groups.updateSecuritySettings`, `name` in `cloudidentity.inboundOidcSsoProfiles.patch`, `name` in `cloudidentity.inboundSamlSsoProfiles.patch`, `name` in `cloudidentity.inboundSsoAssignments.patch`, `name` in `cloudidentity.policies.patch`. The Discovery document gives them the description of the resource field of the same name, and "Output only" applies to that field of the resource, not to the URL. In the parameter tables their description starts with "Required in the URL" in place of the leading "Output only".
- Added to the Discovery description: the `pageToken` rows of 18 methods (`cloudidentity.allowlistedDomains.list` … `cloudidentity.policies.list`) end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Added to the Discovery description: the `pageSize` rows of `cloudidentity.groups.list`, `cloudidentity.groups.memberships.list` and `cloudidentity.groups.search` end with "In the REST JSON response the field is `nextPageToken` (...)."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Corrected from the official docs (the Discovery text above is verbatim): the `name` description of `cloudidentity.devices.wipe` gives the DeviceUser format `devices/{device}/deviceUsers/{device_user}`, but the method wipes a whole Device, whose resource name is `devices/{device}` (as in `cloudidentity.devices.get`); the DeviceUser format belongs to `cloudidentity.devices.deviceUsers.wipe`, which wipes only the user account.
- Corrected from the official docs (the Discovery text above is verbatim): the ClientState name format is written `devices/{device}/deviceUsers/{device_user}/clientState/{partner}`; the collection is `clientStates` (as in the `clientStates.get` and `clientStates.list` paths), so use `.../clientStates/{partner}`.
- Corrected from the official docs (the Discovery text above is verbatim): the `inboundSsoAssignments.patch` example `/v1/inboundSsoAssignments/0abcdefg1234567&update_mask=rank` lacks the `?` that starts the query string; the request is `PATCH /v1/inboundSsoAssignments/0abcdefg1234567?updateMask=rank` (`updateMask` is the query parameter in the table).
- Field masks in a REST URL: the descriptions list proto field names in snake_case. In a REST URL the field mask is the JSON form, and the protobuf `field_mask.proto` (tag v33.1, https://github.com/protocolbuffers/protobuf/blob/v33.1/src/google/protobuf/field_mask.proto) says under "JSON Encoding of Field Masks": "In JSON, a field mask is encoded as a single string where paths are separated by a comma. Fields name in each path are converted to/from lower-camel naming conventions.".
- Descriptions not marked as corrected are verbatim from Discovery, which drops angle-bracket placeholders of the source comments (on this page: `cloudidentity.groups.memberships.getMembershipGraph.query`, `cloudidentity.groups.memberships.searchTransitiveGroups.query`): a format such as `projects//locations/global` stands for `projects/{project}/locations/global` (likewise `"@.iam.gserviceaccount.com"` lost the account ID before `@`, and a name format ending in a collection such as `projects/*/locations/*/registrations/` lost its last ID), and an expression such as `... && in labels` lost its left operand (for example `'label_value' in labels`). Check the method or field in the product's REST reference before relying on such a format.
- Source: https://cloudidentity.googleapis.com/$discovery/rest?version=v1, https://cloudidentity.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
