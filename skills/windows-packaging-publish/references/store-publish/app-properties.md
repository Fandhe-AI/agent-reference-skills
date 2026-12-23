# App Properties

The **Properties** page of the app submission process: category, privacy policy, support info, product declarations, and system requirements.

## Signature / Usage

Required: primary **Category** (and subcategory if applicable). Optional: secondary category, **Privacy policy URL** (always required for Win32 and Desktop Bridge products; for others, required if the app accesses/collects/transmits personal information), support website/contact info, **Game settings** (if category is Games), **Display mode** (the display modes the product supports; 4K/HDR/variable refresh rate for games), **Product declarations**, **System requirements**.

## Options / Props

| Field | Required | Notes |
|---|---|---|
| Category | Yes | Determines Store categorization |
| Subcategory / secondary category | No | Secondary category uses the same list as primary |
| Privacy policy URL | Conditional | Always required for Win32 and Desktop Bridge products. Otherwise required if app collects/transmits personal data; may still be required based on declared package capabilities even if not |
| Support info (website, contact) | Conditional | Support contact required if published to Xbox |
| Game settings | Conditional | Shown only when category is Games; multiplayer session player counts capped at 1000 |
| Display mode | No | Display modes the product supports; for Games, also 4K resolution video output, HDR video output, and variable refresh rate displays. Leave all boxes unchecked if none apply |
| Product declarations | No | Checkboxes affecting how the app is displayed/offered |
| System requirements | No | Indicate required/recommended hardware |

## Notes

- Failure to provide a required privacy policy can result in certification failure.
- Win32 and Desktop Bridge products always need a privacy policy, regardless of whether they handle personal information (Microsoft Store Policies 10.5.1: https://learn.microsoft.com/en-us/windows/apps/publish/store-policies). The Store readiness checklist names packaged WinUI 3, WPF, and Windows Forms apps among them.
- Source: https://learn.microsoft.com/en-us/windows/apps/publish/publish-your-app/msix/enter-app-properties (ms.date 2026-12-02, windows-dev-docs `9faccce`; fetched 2026-12-23).
- Source: https://learn.microsoft.com/en-us/windows/apps/publish/store-readiness-checklist (ms.date 2026-11-10, windows-dev-docs `9faccce`; fetched 2026-12-23).

## Related

- [Create App Submission](./create-app-submission.md)
- [Age Ratings](./age-ratings.md)
