---
source: https://docs.slack.dev/reference/methods/users.setPhoto
---

# users.setPhoto

Sets the user's profile photo.

## Signature / Usage

```http
POST https://slack.com/api/users.setPhoto
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api users.setPhoto` |
| JavaScript (Bolt) | `app.client.users.setPhoto` |
| Python (Bolt) | `app.client.users_setPhoto` |
| Java (Bolt) | `app.client().usersSetPhoto` |

Example success response:

```json
{
  "ok": true
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `users.profile:write` |
| Plan | No plan restriction listed |
| Content types | `application/x-www-form-urlencoded` |
| Rate limit | Tier 2: 20+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `crop_w` | string | no | — | Side length of the square crop box (width and height). Example: `100`. |
| `crop_x` | string | no | — | Left edge (X) of the crop box's top-left corner. Example: `10`. |
| `crop_y` | string | no | — | Top edge (Y) of the crop box's top-left corner. Example: `15`. |
| `image` | — | no | — | Image file content, sent as `multipart/form-data`. Example: `...`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `bad_image` | The image couldn't be processed; try a JPEG, GIF or PNG. |
| `internal_error` | An unexpected error happened. |
| `too_large` | The uploaded image's dimensions are too large. |
| `too_many_frames` | The uploaded animated GIF has too many frames. |

## Notes

- Send an HTTP POST as `multipart/form-data`, with the image data labelled with its own `Content-type` such as `image/png`, `image/jpeg` or `image/gif`.
- Cropping via `crop_x`, `crop_y` and `crop_w` is optional. Without it the whole image is used, and non-square images are letterboxed.
- Keep images between 512x512 and 1024x1024 pixels.
- Remove a photo with `users.deletePhoto`.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [users methods](./README.md)
- [Scopes](../../scopes/README.md)
