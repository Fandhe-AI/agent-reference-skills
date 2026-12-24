# Users

List and manage team members in App Store Connect, including their roles and app visibility.

## Signature / Usage

```bash
# List all users on your team
GET https://api.appstoreconnect.apple.com/v1/users

# Read a specific user
GET https://api.appstoreconnect.apple.com/v1/users/{id}

# Modify a user (roles, app visibility)
PATCH https://api.appstoreconnect.apple.com/v1/users/{id}

# Remove a user from the team
DELETE https://api.appstoreconnect.apple.com/v1/users/{id}

# List apps visible to a user
GET https://api.appstoreconnect.apple.com/v1/users/{id}/visibleApps

# Grant app access to a user
POST https://api.appstoreconnect.apple.com/v1/users/{id}/relationships/visibleApps
```

## Options / Props

### `PATCH /v1/users/{id}` Request Body (`UserUpdateRequest`)

| Field | Type | Description |
|-------|------|-------------|
| `data.type` | `"users"` | Resource type |
| `data.id` | string | User ID |
| `data.attributes.roles` | `[UserRole]` | Updated list of user roles |
| `data.attributes.allAppsVisible` | boolean | Grant visibility to all apps |
| `data.attributes.provisioningAllowed` | boolean | Allow provisioning access |

### `UserRole` Values

| Role | Description |
|------|-------------|
| `ADMIN` | Full administrative access |
| `FINANCE` | Financial reports access |
| `SALES` | Sales reports access |
| `MARKETING` | App metadata editing |
| `ACCOUNT_HOLDER` | Team account holder |
| `DEVELOPER` | Developer access |
| `APP_MANAGER` | App management |
| `CUSTOMER_SUPPORT` | Customer support access |
| `ACCESS_TO_REPORTS` | Deprecated. Additional permission to download reports |
| `CREATE_APPS` | Lets users with the Developer or Marketing role create app records |
| `CLOUD_MANAGED_APP_DISTRIBUTION` | Submit apps signed by a cloud-managed Apple Distribution certificate |
| `CLOUD_MANAGED_DEVELOPER_ID` | Submit apps cloud signed by a cloud-managed Developer ID certificate |
| `GENERATE_INDIVIDUAL_KEYS` | Generate an individual API key |

### Query Parameters — `GET /v1/users`

| Parameter | Description |
|-----------|-------------|
| `filter[roles]` | Filter by user role |
| `filter[username]` | Filter by username (email) |
| `filter[visibleApps]` | Filter by visible app IDs |
| `include` | `visibleApps` |
| `fields[users]` | Fields to return |
| `limit` | Max per page (max: 200) |

### App Visibility Management

| Operation | Endpoint | Description |
|-----------|----------|-------------|
| List visible apps | `GET /v1/users/{id}/visibleApps` | Get apps this user can see |
| Add app access | `POST /v1/users/{id}/relationships/visibleApps` | Grant access to specific apps |
| Replace app list | `PATCH /v1/users/{id}/relationships/visibleApps` | Replace entire visible app list |
| Remove app access | `DELETE /v1/users/{id}/relationships/visibleApps` | Revoke access to specific apps |

## Notes

- Individual API keys cannot modify user accounts via this resource
- `allAppsVisible: true` overrides the `visibleApps` relationship list
- User `DELETE` removes the user from the team entirely
- `UserRole` has no `TECHNICAL` value
- `ACCESS_TO_REPORTS` is deprecated (4.3 and 4.4 release notes)
- Source: https://developer.apple.com/documentation/appstoreconnectapi/userrole , https://developer.apple.com/documentation/appstoreconnectapi/app-store-connect-api-4-3-release-notes , https://developer.apple.com/documentation/appstoreconnectapi/app-store-connect-api-4-4-release-notes , https://developer.apple.com/sample-code/app-store-connect/app-store-connect-openapi-specification.zip (version 4.6.1) (fetched 2026-12-24)

## Related

- [Apps](./apps.md)
- [Pagination](./pagination.md)
