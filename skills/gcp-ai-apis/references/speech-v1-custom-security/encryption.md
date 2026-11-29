---
source: https://docs.cloud.google.com/speech-to-text/docs/encryption
---

# Customer-Managed Encryption Keys (CMEK) for Speech-to-Text

Speech-to-Text encrypts customer content at rest by default (Google default encryption). With CMEK you control the key encryption keys (KEKs) in Cloud KMS: protection level, location, rotation schedule, usage and access permissions, and cryptographic boundaries, with audit logs and key lifecycle control.

## Signature / Usage

Setting a key with the Speech-to-Text API: the `speech_v2` sample sets `kms_key_name` in the project's `Config` resource. Snippet taken from https://docs.cloud.google.com/speech-to-text/docs/set-up-encryption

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

## Options / Props

### CMEK-supported resources

| Resource | Material encrypted | Documentation links |
|---|---|---|
| [Recognizer](https://docs.cloud.google.com/speech-to-text/docs/reference/rpc/google.cloud.speech.v2#recognizer) | - The language code in the recognition configuration. - Inline and reference adaptation resources. | - [Recognizers](https://docs.cloud.google.com/speech-to-text/docs/recognizers) - [Adaptation](https://docs.cloud.google.com/speech-to-text/docs/adaptation-model) |
| [PhraseSet](https://docs.cloud.google.com/speech-to-text/docs/reference/rpc/google.cloud.speech.v2#phraseset) | - Phrases in the phrase set. | - [Adaptation](https://docs.cloud.google.com/speech-to-text/docs/adaptation-model) |
| [CustomClass](https://docs.cloud.google.com/speech-to-text/docs/reference/rpc/google.cloud.speech.v2#customclass) | - Class items in the custom class. | - [Adaptation](https://docs.cloud.google.com/speech-to-text/docs/adaptation-model) |
| [Operation](https://docs.cloud.google.com/speech-to-text/docs/reference/rpc/google.longrunning#operation) | - The original request that spawned the operation. - The response from the method that spawned the operation. | - [Recognizers](https://docs.cloud.google.com/speech-to-text/docs/recognizers) - [Adaptation](https://docs.cloud.google.com/speech-to-text/docs/adaptation-model) - [Operations](https://docs.cloud.google.com/speech-to-text/docs/operations) |
| [Batch recognition artifacts](https://docs.cloud.google.com/speech-to-text/docs/batch-recognize) | - Adaptation resources used during transcription. - The accumulated transcript results. - Audio artifacts required for transcription. | - [Batch recognition](https://docs.cloud.google.com/speech-to-text/docs/batch-recognize) |

## Notes

- When a new key is set by using the Speech-to-Text API: resources previously encrypted with the original key remain encrypted with that earlier key and are re-encrypted with the new key if updated with an `Update*` method; previously non-CMEK encrypted resources remain unencrypted until updated with an `Update*` method, then are re-encrypted with the new key; for long-running operations (like batch recognition) still processing, the stored operation is re-encrypted with the new key; newly created resources are encrypted with the newly set key.
- When a key is removed by using the Speech-to-Text API: new resources are created without CMEK encryption; existing resources remain encrypted with the keys with which they were previously encrypted; a resource updated with an `Update*` method, and the stored operation of an ongoing long-running operation (like batch recognition), is re-encrypted using the default encryption managed by Google.
- The location of the Cloud KMS key must match the Cloud Speech-to-Text endpoint used.
- After CMEK setup, accessing Speech-to-Text resources is similar to using Google default encryption.
- Distance: Cloud KMS keys and CMEK administration belong to the `gcp-security` skill.
- Source: https://docs.cloud.google.com/speech-to-text/docs/encryption (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/speech-to-text/docs/set-up-encryption

## Related

- [set-up-encryption.md](./set-up-encryption.md)
- [migration.md](./migration.md)
