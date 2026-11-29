---
source: https://docs.cloud.google.com/speech-to-text/docs/set-up-encryption
---

# Set Up Encryption with Cloud KMS Keys

How to give the Speech-to-Text service account access to a Cloud KMS key and set the key in the `Config` resource so new resources are encrypted with it.

## Signature / Usage

### Grant the service account access to the key

The service account email address is `service-PROJECT_NUMBER@gcp-sa-speech.iam.gserviceaccount.com`.

```bash
gcloud projects add-iam-policy-binding PROJECT_NUMBER \
    --member=serviceAccount:service-PROJECT_NUMBER@gcp-sa-speech.iam.gserviceaccount.com \
    --role=roles/cloudkms.cryptoKeyEncrypterDecrypter
```

### Specify an encryption key (Python)

```python
import os

from google.cloud.speech_v2 import SpeechClient
from google.cloud.speech_v2.types import cloud_speech

PROJECT_ID = os.getenv("GOOGLE_CLOUD_PROJECT")


def enable_cmek(
    kms_key_name: str,
) -> cloud_speech.Config:
    """Enable Customer-Managed Encryption Keys (CMEK) in a project and region.
    Args:
        kms_key_name (str): The full resource name of the KMS key to be used for encryption.
            E.g,: projects/{PROJECT_ID}/locations/{LOCATION}/keyRings/{KEY_RING}/cryptoKeys/{KEY_NAME}
    Returns:
        cloud_speech.Config: The response from the update configuration request,
        containing the updated configuration details.
    """
    # Instantiates a client
    client = SpeechClient()

    request = cloud_speech.UpdateConfigRequest(
        config=cloud_speech.Config(
            name=f"projects/{PROJECT_ID}/locations/global/config",
            kms_key_name=kms_key_name,
        ),
        update_mask={"paths": ["kms_key_name"]},
    )

    # Updates the KMS key for the project and region.
    response = client.update_config(request=request)

    print(f"Updated KMS key: {response.kms_key_name}")
    return response

```

Local authentication for the client library (not needed in Cloud Shell):

```bash
gcloud auth application-default login
```

## Notes

- Cloud Speech-to-Text uses this service account to access your Cloud KMS keys; by default it has no access to Cloud KMS keys.
- The source grants `roles/cloudkms.cryptoKeyEncrypterDecrypter` with `gcloud projects add-iam-policy-binding`, a project-level binding: it opens encryption and decryption with the Cloud KMS keys of that project to the Speech-to-Text service account, not only with the key you set.
- The key is set in the `Config` resource `projects/PROJECT_ID/locations/global/config` with the update mask `kms_key_name`; the sample's docstring gives the key name format `projects/{PROJECT_ID}/locations/{LOCATION}/keyRings/{KEY_RING}/cryptoKeys/{KEY_NAME}`. When a key is specified in the `Config` resource of your project, new resources created in the corresponding location are encrypted with it.
- Encrypted resources have `kms_key_name` and `kms_key_version_name` populated in API responses.
- Remove encryption: run the same code with the empty string (`""`) as the key. New resources are not encrypted; this does not decrypt existing resources.
- Key rotation: resources encrypted with a previous key version stay on that version; new resources use the new default version; resources updated with `Update*` are re-encrypted with the new default version.
- Key deletion or revoking Speech-to-Text permission on the key: Speech-to-Text can't decrypt your data and can't create resources or access resources encrypted with that key. Try key deletion and permission revocation in a disposable project first.
- Re-encrypt data: call the corresponding `Update*` method for each resource after updating the key in `Config`.
- Clean up (as the source lists it): optionally revoke the local credentials with `gcloud auth application-default revoke` and the gcloud CLI credentials with `gcloud auth revoke`. Deleting a project deletes everything in it, and custom project IDs are lost.
- Distance: Cloud KMS itself belongs to the `gcp-security` skill; IAM in general belongs to `gcp-foundation`.
- Source: https://docs.cloud.google.com/speech-to-text/docs/set-up-encryption (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [encryption.md](./encryption.md)
- [iam.md](./iam.md)
