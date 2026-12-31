---
source: https://docs.slack.dev/interactivity/deep-linking
---

# Deep linking

`slack://` URIs and `https://slack.com/app_redirect` URLs that open places in Slack from outside.

## Signature / Usage

```http
https://slack.com/app_redirect?app=A123ABC456
```

```http
https://slack.com/app_redirect?channel=C123ABC456
```

```http
slack://channel?team={TEAM_ID}&id={CHANNEL_ID}
```

## Options / Props

| URI | Opens |
| --- | --- |
| `slack://open` | Client on the default workspace |
| `slack://open?team={TEAM_ID}` | A given workspace |
| `slack://app?team={TEAM_ID}&id={APP_ID}` | App Home; add `&tab=home`, `about` or `messages` |
| `slack://channel?team={TEAM_ID}&id={CHANNEL_ID}` | Channel |
| `slack://user?team={TEAM_ID}&id={USER_ID}` | Direct message |
| `slack://file?team={TEAM_ID}&id={FILE_ID}` | File |
| `slack://share-file?team={TEAM_ID}&id={FILE_ID}` | Share dialog for a file |

| `app_redirect` parameter | Description |
| --- | --- |
| `app` | App ID (from **Basic Information**); invalid IDs go to the Marketplace |
| `channel` | Channel ID or name; invalid or inaccessible gives a 404 |
| `team` | Target workspace ID; without it or when signed out, the default team or sign-in |

## Notes

- `slack://` works on macOS, Windows, iPhone and Android. It takes IDs only (no workspace domains, channel names, user names or filenames). URL-encode parameters; unknown paths fall back to `slack://open`.
- For `app_redirect` to an app that is not installed, users land on the Slack Marketplace; installed apps open a conversation with the bot. Use `team.info` to get the installed workspace ID.
- Message permalinks come from `chat.getPermalink` (channel ID and `ts`).
- The source introduces the `channel` parameters as linking to "a direct message"; they describe channel links.

## Related

- [App Home](./app-home.md)
