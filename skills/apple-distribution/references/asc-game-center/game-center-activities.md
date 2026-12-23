# Game Center Activities

Activities link players directly to specific content in your game (e.g., a daily puzzle) via deep link, and can be linked to challenges and leaderboards.

## Signature / Usage

```bash
# Create an activity on a Game Center detail or group
POST https://api.appstoreconnect.apple.com/v1/gameCenterActivities

# Create a version, then a localization and image
POST https://api.appstoreconnect.apple.com/v1/gameCenterActivityVersions
POST https://api.appstoreconnect.apple.com/v1/gameCenterActivityLocalizations
POST https://api.appstoreconnect.apple.com/v1/gameCenterActivityImages
```

## Options / Props

### Activities

| Method | Path | Description |
|--------|------|-------------|
| POST | `/v1/gameCenterActivities` | Create an activity for a Game Center detail or group |
| GET | `/v1/gameCenterActivities/{id}` | Read activity information |
| PATCH | `/v1/gameCenterActivities/{id}` | Update an activity |
| DELETE | `/v1/gameCenterActivities/{id}` | Remove an activity |
| GET | `/v1/gameCenterActivities/{id}/versions` | Get versions for an activity |
| POST | `/v1/gameCenterActivities/{id}/relationships/achievementsV2` | Add an achievement to an activity |
| POST | `/v1/gameCenterActivities/{id}/relationships/leaderboardsV2` | Add a leaderboard to an activity |

### Versions / Version releases

| Method | Path | Description |
|--------|------|-------------|
| POST | `/v1/gameCenterActivityVersions` | Create an activity version (supports `fallbackUrl` for pre-iOS 26) |
| GET | `/v1/gameCenterActivityVersions/{id}` | Read version information |
| GET | `/v1/gameCenterActivityVersions/{id}/defaultImage` | Read the default image for a version |
| POST (deprecated) | `/v1/gameCenterActivityVersionReleases` | Add a version release for an activity (deprecated in 4.3) |

### Localizations / Images

| Method | Path | Description |
|--------|------|-------------|
| POST | `/v1/gameCenterActivityLocalizations` | Add a localization for an activity |
| PATCH | `/v1/gameCenterActivityLocalizations/{id}` | Update an activity localization |
| POST | `/v1/gameCenterActivityImages` | Reserve an image for an activity |
| PATCH | `/v1/gameCenterActivityImages/{id}` | Commit an uploaded image as an activity image |

### Attributes on create

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `referenceName` | string | Yes | Alphanumeric label, 40 characters or fewer |
| `vendorIdentifier` | string | Yes | Reverse-URL-scheme label |
| `minimumPlayersCount` / `maximumPlayersCount` | integer | No | Player count bounds |
| `supportsPartyCode` | boolean | No | Whether the activity supports party codes |
| `playStyle` | string | No | `ASYNCHRONOUS`, `SYNCHRONOUS` |
| `properties` | object | No | String-to-string map |

## Notes

- Requires Game Center enabled in the binary and a Game Center detail already enabled.
- Non-multiplayer activities must relate to a leaderboard via `PATCH /v2/gameCenterLeaderboards/{id}/relationships/activity` (the v1 endpoint is deprecated since 4.3).
- Submission requires at least one localization and a default image; submit by creating a review submission (`POST /v1/reviewSubmissions`) and adding the `gameCenterActivityVersion` with `POST /v1/reviewSubmissionItems`.
- `POST/DELETE .../relationships/achievements` and `.../relationships/leaderboards` (non-V2) are deprecated in favor of the `achievementsV2` / `leaderboardsV2` relationships.
- Source: https://developer.apple.com/documentation/appstoreconnectapi/patch-v2-gamecenterleaderboards-_id_-relationships-activity , https://developer.apple.com/documentation/appstoreconnectapi/post-v1-gamecenteractivityversionreleases , https://developer.apple.com/documentation/appstoreconnectapi/app-store-connect-api-4-2-release-notes , https://developer.apple.com/sample-code/app-store-connect/app-store-connect-openapi-specification.zip (version 4.6.1) (fetched 2026-12-24)

## Related

- [Game Center Challenges](./game-center-challenges.md)
- [Game Center Leaderboards](./game-center-leaderboards.md)
- [Game Center Achievements](./game-center-achievements.md)
- [Review Submissions and Items](../asc-app-store/review-submissions.md)
