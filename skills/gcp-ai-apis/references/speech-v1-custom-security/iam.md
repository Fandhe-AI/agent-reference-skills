---
source: https://docs.cloud.google.com/speech-to-text/docs/iam
---

# Speech-to-Text IAM Roles and Permissions

Cloud Speech-to-Text provides predefined IAM roles for granular access to its resources; custom roles are possible. Basic roles (Owner, Editor, Viewer) also apply but give access across Google Cloud.

## Signature / Usage

The source has no code for this page. Snippet taken from https://docs.cloud.google.com/speech-to-text/docs/overview (granting the Speech-to-Text Service Agent role, `roles/speech.serviceAgent`, to the Speech-to-Text service account so it can read Cloud Storage files in another project):

```bash
gcloud projects add-iam-policy-binding PROJECT_ID \
    --member=serviceAccount:service-PROJECT_NUMBER@gcp-sa-speech.iam.gserviceaccount.com \
    --role=roles/speech.serviceAgent
```

## Options / Props

| Name | Cloud STT permissions (`speech.`) | Description |
|---|---|---|
| Project > Owner | All `speech` permissions | Full access and control for all Google Cloud resources including user access and billing for a project |
| Project > Editor | All `speech` permissions except: `config.update` | Read/write access to all Google Cloud and Cloud STT resources except `config.update` and the ability to modify permissions and billing |
| Project > Viewer | `*.get` `*.list` `recognizers.recognize` | Read-only access to all Google Cloud resources, including Cloud Speech-to-Text resources, and permission to make recognition requests |
| Cloud Speech Administrator | All `speech` permissions | Full control for all Cloud Speech-to-Text resources |
| Cloud Speech Editor | `customClasses.*` `locations.*` `operations.*` `phraseSets.*` `recognizers.*` | Read/write access to all Cloud STT resources except `config` |
| Cloud Speech Client | `customClasses.get` `customClasses.list` `locations.get` `locations.list` `operations.get` `operations.list` `phraseSets.get` `phraseSets.list` `recognizers.get` `recognizers.list` `recognizers.recognize` | Read access to all Cloud STT resources |

## Notes

- Broader roles include the narrower ones: the Editor role includes the Viewer/Client permissions, and the Admin role includes the Editor permissions.
- Basic roles (Owner, Editor, Viewer) do not provide fine-grained control and grant access across Google Cloud; Project > Owner grants all `speech` permissions and Project > Editor grants write access to nearly all Speech-to-Text resources.
- Role IDs (the source prints only the names): Cloud Speech Administrator is `roles/speech.admin`, Cloud Speech Editor is `roles/speech.editor`, Cloud Speech Client is `roles/speech.client`; the basic roles Project > Owner, Editor and Viewer are `roles/owner`, `roles/editor` and `roles/viewer`.
- Manage policies in the Google Cloud console IAM page; for IAM in general see the `gcp-foundation` skill.
- Source: https://docs.cloud.google.com/speech-to-text/docs/iam (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/speech-to-text/docs/overview

## Related

- [set-up-encryption.md](./set-up-encryption.md)
- [encryption.md](./encryption.md)
