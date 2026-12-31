---
source:
  - https://docs.slack.dev/reference/methods
  - https://docs.slack.dev/reference/methods/pins.add
---

# Common errors

Error codes that at least half of the 384 documented methods list with the same meaning. Method pages list only what differs.

## Signature / Usage

Error response shape (sample from `pins.add`):

```json
{
  "error": "channel_not_found",
  "ok": false
}
```

## Options / Props

| Code | Meaning | Methods |
| --- | --- | --- |
| `access_denied` | Access to one of the resources named in the request is refused. | 348 |
| `accesslimited` | The current network has limited access to this method. | 384 |
| `account_inactive` | With a `bot` token, the authentication token belongs to a deleted user or workspace. | 384 |
| `deprecated_endpoint` | This endpoint is deprecated. | 384 |
| `ekm_access_denied` | Admins have suspended message posting. | 380 |
| `enterprise_is_restricted` | An Enterprise cannot call this method. | 382 |
| `fatal_error` | A catastrophic server error occurred, and part of the operation may have succeeded before it. | 383 |
| `internal_error` | The operation failed, likely from a transient server issue, and part of it may have succeeded first. | 299 |
| `invalid_arg_name` | An argument name is outside accepted values (e.g. very long, or with non-alphanumerics other than `_`), which usually indicates a badly malformed API call. | 384 |
| `invalid_arguments` | The method call had invalid arguments. | 335 |
| `invalid_array_arg` | An array was passed as an argument; send only valid strings. | 384 |
| `invalid_auth` | Authentication could not be validated: the token is invalid or the request comes from a disallowed IP address. | 322 |
| `invalid_charset` | A `POST` request had an invalid `Content-Type` `charset`; use `utf-8` or `iso-8859-1`. | 384 |
| `invalid_form_data` | A `POST` using `application/x-www-form-urlencoded` or `multipart/form-data` had missing or malformed form data. | 384 |
| `invalid_post_type` | Unsupported `Content-Type` on a `POST`; use `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`, or `text/plain`. | 384 |
| `method_deprecated` | This method is deprecated. | 382 |
| `missing_argument` | The response's `arg` field names the missing required argument; methods that don't list `application/json` as a content type ignore arguments in a JSON body. | 360 |
| `missing_post_type` | A `POST` carried a data payload without a `Content-Type` header. | 384 |
| `missing_scope` | The token used lacks the specific scope permissions for this request. | 350 |
| `no_permission` | The workspace token lacks needed permissions; ensure the app is a member of the conversation it is posting to. | 376 |
| `not_allowed_token_type` | This request does not accept the token type used. | 382 |
| `not_authed` | The request carried no authentication token. | 383 |
| `org_login_required` | The workspace is unavailable until its enterprise migration finishes. | 384 |
| `ratelimited` | The request was rate limited; the `Retry-After` header says when to retry. | 373 |
| `request_timeout` | A `POST` call arrived with its body missing or truncated. | 384 |
| `service_unavailable` | The service is temporarily down. | 384 |
| `team_access_not_granted` | The token lacks the workspace-specific access this request needs. | 382 |
| `team_added_to_org` | The workspace is migrating to an Enterprise Organization; Web API and other platform operations are intermittently unavailable until it finishes. | 384 |
| `token_expired` | The auth token has expired. | 384 |
| `token_revoked` | The token belongs to a deleted user or workspace, or the app was removed (for a `user` token). | 382 |
| `two_factor_setup_required` | 2FA setup is mandatory. | 365 |

## Notes

- Check `ok` on every response; codes outside the documented lists can also appear.

## Related

- [Methods index](https://docs.slack.dev/reference/methods)
