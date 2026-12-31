---
source: https://docs.slack.dev/tools/java-slack-sdk/guides/scim-api
---

# SCIM API

Provision and manage users and groups with `SCIMClient` or `AsyncSCIMClient`.

## Signature / Usage

```java
Slack slack = Slack.getInstance();
String token = System.getenv("SLACK_ADMIN_ACCESS_TOKEN"); // `admin` scope required
SCIMClient scim = slack.scim(token);
```

Users:

Adapted (not in the official docs): removed the call that deleted the first search result.

```java
UsersSearchResponse users = slack.scim(token).searchUsers(req -> req.count(1000));

final String userId = users.getResources().get(0).getId();
UsersReadResponse read = slack.scim(token).readUser(req -> req.id(userId));
```

Groups:

```java
Group newGroup = new Group();
newGroup.setDisplayName("Awesome Group");
slack.scim(token).createGroup(req -> req.group(newGroup));

GroupsSearchResponse groups = slack.scim(token).searchGroups(req -> req.count(1000));
```

Errors:

```java
try {
  slack.scim("dummy").searchUsers(req -> req.count(1000));
} catch (SCIMApiException e) {
  e.getMessage(); // "status: 401, description: invalid_authentication"
  e.getError().getErrors().getCode(); // 401
}
```

Async:

```java
CompletableFuture<UsersSearchResponse> users = slack.scimAsync(token).searchUsers(req -> req
  .startIndex(1)
  .count(100)
  .filter("userName Eq \"Carly\"")
);
```

## Options / Props

| Method | Use |
| --- | --- |
| `searchUsers` | `count`, `startIndex`, `filter` |
| `readUser` / `createUser` / `deleteUser` | Single user operations |
| `createGroup` / `searchGroups` | Create and list groups |
| `patchGroup` | Change specified attributes (`GroupsPatchRequest`) |
| `updateGroup` | Overwrite the whole group, including omitted attributes |

## Notes

- Requires a token with the `admin` scope; the async sample comments it as an org admin user token.
- SCIM rate limits are shared by all SCIM apps in the org. `AsyncSCIMClient` queues and may delay calls; `SCIMClient` sends immediately.
- `SCIMApiException` also exposes `getResponse()` and `getResponseBody()`.
- Limits: https://docs.slack.dev/admins/scim-api
- Corrected from the official docs: the source sample deletes whichever user the search returns first.
- `deleteUser` deactivates a real account. Pass only an ID you have confirmed.

## Related

- [Client configuration and rate limits](./client-configuration.md)
- [Audit Logs API](./audit-logs-api.md)
