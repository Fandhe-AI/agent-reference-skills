# Microsoft Store Submission API (MSIX)

Programmatic creation/management of app, add-on, and package flight submissions for accounts with many products, using Azure AD (Microsoft Entra ID) authentication.

## Signature / Usage

```
POST https://login.microsoftonline.com/<tenant_id>/oauth2/token
Content-Type: application/x-www-form-urlencoded

grant_type=client_credentials
&client_id=<client_id>
&client_secret=<client_secret>
&resource=https://manage.devcenter.microsoft.com
```

Use the returned Azure AD access token as the `Authorization` header on subsequent Microsoft Store submission API calls (methods grouped into Apps, Add-ons, and Package flights scenarios).

## Options / Props

| Prerequisite | Detail |
|---|---|
| Azure AD directory | Global administrator permission required; can be created for free in Partner Center |
| Azure AD application association | Assigned the **Manager** role in Partner Center; yields tenant ID, client ID, key |
| App must pre-exist | The app must already be created via name reservation in Partner Center — the API cannot create a new app |
| First submission | Must be created manually once in Partner Center (including the age ratings questionnaire) before the API can create further submissions |
| Access token lifetime | 60 minutes |

## Notes

- Once a submission is created/modified via the API, further changes must continue through the API — mixing in Partner Center UI edits can leave the submission in an unrecoverable error state requiring deletion and recreation.
- Not usable for Microsoft Store for Business/Education volume-purchase submissions (discontinued) or direct LOB enterprise distribution — those remain Partner-Center-only.
- Cannot be used for apps/add-ons using mandatory app updates or Store-managed consumable add-ons (returns HTTP 409); Partner Center must be used instead.
- `StoreBroker` is an open-source PowerShell module providing a CLI wrapper over this API.
- To look up the legacy price identifiers and market retail prices of an app submission before updating it, use [Get price tiers for an app submission](./submission-api-price-tiers.md).

### Add-on submission privacy policy fields

- Add-on submissions have `privacyPolicyRequired` (boolean or null) and `privacyPolicyUrl` (string or null), both optional on input. Omitting a value or setting it to null preserves the existing one. Providing a URL does not automatically set `privacyPolicyRequired` to true.
- If you change either field and the resulting declaration is true, a non-blank `privacyPolicyUrl` is required. A new or changed non-empty URL must be an absolute HTTP or HTTPS URL of at most 2,048 characters. An empty string clears the URL only when the resulting `privacyPolicyRequired` is not true.
- Updating these fields is not a partial update: preserve the other submission fields. An unchanged saved URL can be sent back even if it does not meet the requirements for a new URL.
- The create request body is optional (omit it to create the submission from the existing data, including privacy values).
- Errors: 400 for an invalid or overlong new URL or a missing URL (update); 503 when a request explicitly sets a privacy field while privacy policy updates are temporarily unavailable (retry later); on create, 500 is an internal error, and if the message identifies a created submission, delete it before retrying.
- When both fields are omitted or null in an update request, they are omitted from the update response; read saved values with the get-add-on-submission method (which can also omit them when unset or temporarily unavailable).
- Sources: https://learn.microsoft.com/en-us/windows/uwp/monetize/update-an-add-on-submission , https://learn.microsoft.com/en-us/windows/uwp/monetize/create-an-add-on-submission , https://learn.microsoft.com/en-us/windows/uwp/monetize/manage-add-on-submissions , https://learn.microsoft.com/en-us/windows/uwp/monetize/get-an-add-on-submission (ms.date 2026-11-09, windows-dev-docs `9faccce`; fetched 2026-12-23).

## Related

- [Create App Submission](./create-app-submission.md)
- [Price tiers for an app submission](./submission-api-price-tiers.md)
- [Submission API MSI](./submission-api-msi.md)
- [Microsoft Store Developer CLI](./msstore-cli.md)
