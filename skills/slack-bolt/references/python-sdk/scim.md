---
source: https://docs.slack.dev/tools/python-slack-sdk/scim
---

# SCIM API client

`SCIMClient` provisions and manages users and groups.

## Signature / Usage

```python
import os
from slack_sdk.scim import SCIMClient

client = SCIMClient(token=os.environ["SLACK_ORG_ADMIN_USER_TOKEN"])

response = client.search_users(
    start_index=1,
    count=100,
    filter='userName Eq "Carly"',
)
response.users  # List[User]
response = client.search_groups(
    start_index=1,
    count=10,
)
response.groups  # List[Group]
```

### Create, patch, replace, deactivate

```python
from slack_sdk.scim.v1.user import User, UserName, UserEmail

user = User(
    user_name="cal",
    name=UserName(given_name="C", family_name="Henderson"),
    emails=[UserEmail(value="your-unique-name@example.com")],
)
creation_result = client.create_user(user)

patch_result = client.patch_user(
    id=creation_result.user.id,
    partial_user=User(user_name="chenderson"),
)

user_to_update = patch_result.user
user_to_update.name = UserName(given_name="Cal", family_name="Henderson")
update_result = client.update_user(user=user_to_update)

delete_result = client.delete_user(user_to_update.id)
```

## Options / Props

| Method | HTTP | Behavior |
| --- | --- | --- |
| `create_user` | `POST /Users` | Needs `user_name` and at least one email |
| `patch_user` | `PATCH /Users/{user_id}` | Overwrites only the given attributes |
| `update_user` | `PUT /Users/{user_id}` | Replaces all values, including ones left empty or omitted |
| `delete_user` | `DELETE /Users/{user_id}` | Deactivates the user; ID starts with `U` or `W` |

## Notes

- Requires an OAuth token with the `admin` scope.
- An email address given as `user_name` is converted to a Slack-style username.
- `AsyncSCIMClient` (from `slack_sdk.scim.async_client`) offers the same calls with `await` and needs `aiohttp`.
- Object shapes: [user.py](https://github.com/slackapi/python-slack-sdk/blob/main/slack_sdk/scim/v1/user.py), [group.py](https://github.com/slackapi/python-slack-sdk/blob/main/slack_sdk/scim/v1/group.py).
- Module reference: [https://docs.slack.dev/tools/python-slack-sdk/reference/scim](https://docs.slack.dev/tools/python-slack-sdk/reference/scim).

## Related

- [Retry handlers](./retry-handlers.md)
- [SCIM API](https://docs.slack.dev/admins/scim-api)
