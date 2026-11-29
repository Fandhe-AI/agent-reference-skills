---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/create-inspection-template
---

# Create a Sensitive Data Protection Inspection Template (Quickstart)

Quickstart for creating and using a Sensitive Data Protection inspection template in the Google Cloud console. To complete it you need data that you can scan in Cloud Storage, BigQuery, or Firestore in Datastore mode (Datastore).

## Signature / Usage

The quickstart is console-only: enable the Sensitive Data Protection API (`dlp.googleapis.com`), open the **Create template** page, define and configure the template, then select it when you create an inspection job or job trigger (a recurring job) on the **Create job or job trigger** page.

The full resource name of an inspection template follows this format (snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/profile-project):

```text
projects/PROJECT_ID/locations/REGION/inspectTemplates/TEMPLATE_ID
```

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Before you begin: to enable APIs you need the `serviceusage.services.enable` permission. If you created the project, you likely already have it through the Owner role (`roles/owner`); otherwise you can get it through the Service Usage Admin role (`roles/serviceusage.serviceUsageAdmin`). `roles/owner` is a broad basic role; Service Usage Admin is the narrower role the source names for this permission.
- Define template: for **Template type**, use the default setting **Inspect (find sensitive data)**; for **Template ID**, enter `quickstart-template`; for **Display name**, enter `Quickstart template`; for **Description**, leave the field empty; for **Resource location**, use the default setting **Global (any region)**.
- Configure detection: in the **InfoTypes** section, click **Manage infoTypes**, select the infoTypes that you want to scan for, and then click **Done**. In the **Confidence threshold** section, select **Possible** from the **Likelihood** list. The default value **Possible** is sufficient for most purposes; if you routinely get matches that are too broad, move the slider up; if you get too few matches, move the slider down.
- Clean up: there are no costs associated with creating and storing templates. To delete a template: Sensitive Data Protection **Configuration** tab, select the project, **Templates** subtab, then in the **Actions** column the actions menu, **Delete**, **Confirm**. Try deleting templates in a disposable project first.
- The source also offers deleting the whole project; deleting a project deletes everything in the project and custom project IDs are lost, so use a disposable project.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/create-inspection-template (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/profile-project

## Related

- [concepts-templates.md](./concepts-templates.md)
- [inspect-sensitive-text-api.md](./inspect-sensitive-text-api.md)
