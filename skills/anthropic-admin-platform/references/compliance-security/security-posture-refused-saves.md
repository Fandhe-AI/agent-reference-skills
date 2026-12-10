<!-- source: https://platform.claude.com/docs/en/manage-claude/compliance-security-posture/refused-saves / last verified: 2026-12-10 -->

# Refused saves on the Security posture page

Why the Security posture page in claude.ai refuses to save an attestation because of its comment, and what to do first for each message.

## Signature / Usage

Tell the two messages apart by their wording and by when they appear (wording and language displayed in claude.ai can differ from these quotations):

| The message says | When you see it | What to do first |
| --- | --- | --- |
| "This control's attestation has a comment that this page no longer shows for your organization" | Only after you click **Attest** in the dialog box | Contact your Anthropic account team. Do not retry or ask another member to; do not clear the attestation first |
| "This attestation may have a comment that couldn't be loaded." | On the attestation and in the dialog box, where you cannot click **Attest** | Reload the page and try again. Do not clear the attestation |

```text
Clear attestation: actions menu at the end of the attestation's line
(some attestations show a trash-icon button instead; the page asks for confirmation)
```

## Notes

- Source: https://platform.claude.com/docs/en/manage-claude/compliance-security-posture/refused-saves (retrieved 2026-12-10)
- For an accepted risk on an automatic or information-only control, the messages say "accepted risk" and "reason" instead of "attestation" and "comment". The page can also refuse a save for other causes; they are not covered here.
- The page refuses these saves on purpose, because saving might delete a hidden comment; the refusal is the same whether you pick another value or renew with the same value. A refused save leaves the attestation unchanged, records no Activity Feed activity, and does not move an end date, so the attestation still ends when that date arrives (Anthropic keeps storing it and its comment). The end date's arrival does not end the refusal.
- Cannot see the comment: organizations with data-handling settings such as CMEK or ZDR cannot save comments, but a comment saved earlier stays stored. Nobody can read it on the page, in the downloaded report, or through the Compliance API. The refusal can repeat for every member who can attest (an Owner included); in some cases the page does not refuse and saving again deletes the comment without showing it.
- Comment could not be loaded: appears on every attestation regardless of role, with or without a comment. Causes are a failed load for you (a reload can end it) or one stored comment that cannot be loaded (all members get the message; a reload may not end it). If it persists, contact your Anthropic account team and ask another member who can attest whether they see it too.
- Clearing an attestation deletes its comment, including a hidden one, and cannot be undone. It also ends an attestation still in effect, and the page does not always offer a way to attest on the control again. The Activity Feed records the clear but not that a comment was deleted.

## Related

- [security-posture.md](./security-posture.md)
- [security-posture-roles.md](./security-posture-roles.md)
