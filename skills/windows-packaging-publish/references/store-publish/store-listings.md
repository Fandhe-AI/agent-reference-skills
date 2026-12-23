# Store Listings

The text and image content shown to customers on an app's Store page, entered per Store-listing language.

## Signature / Usage

Minimum required for completion: a **Description** and at least one **screenshot**, for at least one language. Listings can be edited per-language in Partner Center, or bulk-managed via CSV import/export.

## Options / Props

| Field | Limit | Required |
|---|---|---|
| Description | 10,000 characters (plain text) | Yes |
| What's new in this version | 1,500 characters | No (leave blank on first submission) |
| Product features | Up to 20 items, 200 characters each | No |
| Short title | 50 characters | No |
| Sort title | 255 characters | No |
| Voice title | 255 characters | No |
| Short description | 1,000 characters (best kept under 270; only first 270 shown in some views) | No — falls back to first 500 characters of Description |
| Additional system requirements | Up to 11 items each for Minimum/Recommended hardware, 200 characters each | No |
| Keywords | Up to 7 keywords, 40 characters each, max 21 total words across all keywords | No |
| Copyright and trademark info | 200 characters | No |
| Additional license terms | 10,000 characters (or a single URL) | No — defaults to Standard Application License Terms |
| Developed by | 255 characters | No |

## Notes

- AI-generated keyword suggestions are available based on the entered description.
- Manage languages with **Add/remove languages** on the app overview page; package languages appear under **Languages supported in packages**, above **Additional Store listing languages**.
- Store listing must be completed separately for each language, unless imported via CSV.
- Store logos are required (not optional) if the app is available on Xbox.
- Source: https://learn.microsoft.com/en-us/windows/apps/publish/publish-your-app/msix/add-and-edit-store-listing-info (language management; ms.date 2026-12-18, windows-dev-docs `9faccce`; fetched 2026-12-23).

## Related

- [Create App Submission](./create-app-submission.md)
- [Screenshots and Images](./screenshots-and-images.md)
- [App Package Requirements](./app-package-requirements.md)
