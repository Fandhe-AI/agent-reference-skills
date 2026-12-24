# Game Center Challenges

Challenges turn a single-player leaderboard into a social experience: players invite friends to a score-based round with real-time updates and rematches. Built on top of an existing leaderboard.

## Signature / Usage

```bash
# Create a challenge referencing an existing leaderboard
POST https://api.appstoreconnect.apple.com/v1/gameCenterChallenges

# Create a version, then add a localization and image
POST https://api.appstoreconnect.apple.com/v1/gameCenterChallengeVersions
POST https://api.appstoreconnect.apple.com/v1/gameCenterChallengeLocalizations
POST https://api.appstoreconnect.apple.com/v1/gameCenterChallengeImages
```

## Options / Props

### Challenges

| Method | Path | Description |
|--------|------|-------------|
| POST | `/v1/gameCenterChallenges` | Create a challenge on a Game Center detail or group by referencing an existing leaderboard |
| GET | `/v1/gameCenterChallenges/{id}` | Read challenge information |
| PATCH | `/v1/gameCenterChallenges/{id}` | Modify a challenge |
| DELETE | `/v1/gameCenterChallenges/{id}` | Delete a challenge |
| PATCH | `/v1/gameCenterChallenges/{id}/relationships/leaderboardV2` | Modify the leaderboard for a challenge |
| GET | `/v1/gameCenterChallenges/{id}/versions` | Read the versions for a challenge |

### Versions / Version releases

| Method | Path | Description |
|--------|------|-------------|
| POST | `/v1/gameCenterChallengeVersions` | Create a challenge version |
| GET | `/v1/gameCenterChallengeVersions/{id}` | Read challenge version information |
| GET | `/v1/gameCenterChallengeVersions/{id}/defaultImage` | Read the default image for a version |
| POST (deprecated) | `/v1/gameCenterChallengeVersionReleases` | Add a version release for a challenge version (deprecated in 4.3) |

### Localizations / Images

| Method | Path | Description |
|--------|------|-------------|
| POST | `/v1/gameCenterChallengeLocalizations` | Add a localization for a challenge |
| PATCH | `/v1/gameCenterChallengeLocalizations/{id}` | Update a challenge localization |
| POST | `/v1/gameCenterChallengeImages` | Reserve an image for a challenge |
| PATCH | `/v1/gameCenterChallengeImages/{id}` | Commit an uploaded image as a challenge image |

### Attributes on create

| Name | Type | Required | Description |
|------|------|----------|-------------|
| `referenceName` | string | Yes | Alphanumeric label, 40 characters or fewer |
| `vendorIdentifier` | string | Yes | Reverse-URL-scheme label |
| `challengeType` | string | Yes | `LEADERBOARD` |
| `repeatable` | boolean | No | Nullable |

## Notes

- Requires an approved or draft leaderboard, Game Center enabled in the binary, and a Game Center detail already enabled.
- At least one localization and one image are required before submission; submit by creating a review submission (`POST /v1/reviewSubmissions`) and adding the `gameCenterChallengeVersion` with `POST /v1/reviewSubmissionItems`.
- `PATCH /v1/gameCenterChallenges/{id}/relationships/leaderboard` (non-V2) is deprecated in favor of `leaderboardV2`; use `leaderboardV2` in the create request too.
- Apple's Configuring Game Center challenges guide still shows `allowedDurations`, the `leaderboard` relationship and submission through a challenge version release. The 4.1 release notes remove `allowedDurations`, and the specification marks `leaderboard` and the release endpoint deprecated
- Source: https://developer.apple.com/documentation/appstoreconnectapi/configuring-game-center-challenges , https://developer.apple.com/documentation/appstoreconnectapi/app-store-connect-api-4-1-release-notes , https://developer.apple.com/documentation/appstoreconnectapi/app-store-connect-api-4-2-release-notes , https://developer.apple.com/documentation/appstoreconnectapi/post-v1-gamecenterchallengeversionreleases , https://developer.apple.com/sample-code/app-store-connect/app-store-connect-openapi-specification.zip (version 4.6.1) (fetched 2026-12-24)

## Related

- [Game Center Leaderboards](./game-center-leaderboards.md)
- [Game Center Activities](./game-center-activities.md)
- [Review Submissions and Items](../asc-app-store/review-submissions.md)
