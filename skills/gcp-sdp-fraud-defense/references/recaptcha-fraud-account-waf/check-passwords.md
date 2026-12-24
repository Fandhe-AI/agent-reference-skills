---
source: https://docs.cloud.google.com/recaptcha/docs/check-passwords
---

# Password defense (leaked and breached credentials)

Password defense, a feature of Google Cloud Fraud Defense (formerly reCAPTCHA Enterprise), checks whether a username and password pair has been leaked or breached, to prevent account takeovers (ATOs) and credential stuffing. Google uses the Password Checkup feature, and Password defense uses secure multi-party computation (MPC) to protect user data. You run the check from your backend either with cryptographic helper libraries (Java, Python, TypeScript) or with the open-source Docker container.

## Signature / Usage

### Generate request parameters (Java helper library)

```java
PasswordCheckVerifier verifier = new PasswordCheckVerifier();
```

```java
PasswordCheckVerification verification = verifier.createVerification("username", "password").get();
```

```java
byte[] lookupHashPrefix = verification.getLookupHashPrefix();
byte[] encryptedUserCredentialsHash = verification.getEncryptedUserCredentialsHash();
```

### Generate request parameters (Python helper library)

Snippets taken from the library's README (https://github.com/GoogleCloudPlatform/python-recaptcha-password-check-helpers), which the source links to. The library needs Python 3.9 or later:

```bash
pip install recaptcha-password-check-helpers
```

The calls are asynchronous (run them inside an `async` function):

```python
from recaptcha_password_check import PasswordCheckVerifier
```

```python
verifier = PasswordCheckVerifier()
```

```python
verification = await verifier.create_verification("user@example.com", "password123")
```

```python
lookup_hash_prefix = verification.get_lookup_hash_prefix()
encrypted_user_credentials_hash = verification.get_encrypted_user_credentials_hash()
```

### Create an assessment to detect password leaks

Replace `PROJECT_ID`, `LOOKUP_HASH_PREFIX` (prefix of the username SHA-256 hash) and `ENCRYPTED_USER_CREDENTIALS_HASH` (encrypted user credentials Scrypt hash).

```text
POST https://recaptchaenterprise.googleapis.com/v1/projects/PROJECT_ID/assessments
```

```json
{
  "private_password_leak_verification": {
    "lookup_hash_prefix": "LOOKUP_HASH_PREFIX",
    "encrypted_user_credentials_hash": "ENCRYPTED_USER_CREDENTIALS_HASH"
  }
}
```

Save the body as `request.json` and run:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://recaptchaenterprise.googleapis.com/v1/projects/PROJECT_ID/assessments"
```

The response contains `privatePasswordLeakVerification` with `lookupHashPrefix`, `encryptedUserCredentialsHash`, `reencryptedUserCredentialsHash` and `encryptedLeakMatchPrefixes`. Pass the re-encrypted credentials hash and the leak match prefixes from the response to the verifier (Java: `verifier.verify(...)`, then `result.areCredentialsLeaked()`; Python: `result = await verifier.verify(verification, re_encrypted, leak_prefixes)`, then `result.are_credentials_leaked()`) to learn whether the credentials are leaked. The Python arguments are `bytes`; the REST JSON has them base64-encoded.

### Docker container (Pre-GA)

Clone, build and run the container. This uses API key authentication and the localhost-only demo mode; the container serves requests on port 8080 of localhost.

Adapted (not in the official docs): the official command is `git clone github.com/GoogleCloudPlatform/reCAPTCHA-PLD`, without a URL scheme; the clone URL is the full `https://github.com/GoogleCloudPlatform/reCAPTCHA-PLD` URL that the source links to as the GitHub repo.

```bash
git clone https://github.com/GoogleCloudPlatform/reCAPTCHA-PLD
```

Adapted (not in the official docs): `cd reCAPTCHA-PLD` is added before `docker build`, because `git clone` does not change the working directory and the build context must be the cloned repository.

```bash
cd reCAPTCHA-PLD
docker build . -t pld-local
```

```bash
docker run --network host \
-e RECAPTCHA_PROJECT_ID=PROJECT_ID \
-e GOOGLE_CLOUD_API_KEY=API_KEY \
pld-local
```

Send credentials to the container (replace `LEAKED_USERNAME` and `LEAKED_PASSWORD`):

```text
POST http://localhost:8080/createAssessment/
```

```json
{
    "username":"LEAKED_USERNAME",
    "password":"LEAKED_PASSWORD"
}
```

```bash
curl -X POST \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "http://localhost:8080/createAssessment/"
```

```text
  { "leakedStatus":"LEAKED" }


 OR


  { "leakedStatus":"NO_STATUS" }
```

## Options / Props

### Recommended actions when a leaked password is detected

| Leaked password detected | Actions to protect your user |
|---|---|
| During sign-in | Reject and require that the customer choose a different password, and trigger an MFA challenge, if possible. Remind the user to use unique passwords across accounts. Require strong passwords on your site. Prompt the user to enable multi-factor authentication (MFA) if they are not using it. |
| During account creation or password reset | Require the user change their password. Trigger a multi-factor authentication (MFA) flow. |

## Notes

- Source: https://docs.cloud.google.com/recaptcha/docs/check-passwords (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/recaptcha/docs/check-passwords (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0; the Python helper library)
- Source: https://github.com/GoogleCloudPlatform/python-recaptcha-password-check-helpers (README, retrieved 2026-12-24; the Python snippets and requirements)
- To build the Python package from source you also need a C compiler, the Python development headers and the OpenSSL development headers.
- Requires billing to be linked and enabled on the project for Password defense; prepare your environment for Google Cloud Fraud Defense and set up Fraud Defense first.
- Password defense uses MPC; requesting password checks might cause extra latency when creating an assessment. Although the response time is much faster, the source recommends a `500ms` timeout when creating an assessment with Password defense.
- Use it on assessments for actions such as logins, password changes, and password resets. Credentials shared with the Docker container are never read or decrypted by Google; verification is performed by the container itself.
- The Docker container feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms; Pre-GA features are available "as is" and might have limited support.
- The container example runs plain HTTP on localhost; the source recommends HTTPS certificates when running the Docker container in a production environment (see https://github.com/GoogleCloudPlatform/reCAPTCHA-PLD). The example passes an API key in an environment variable: restrict the API key.
- Docker container authentication: the container supports Application Default Credentials or accepts an API key. Because it accepts sensitive end-user credentials (usernames and passwords), it must be run either with HTTPS or in a localhost-only demo mode.
- Helper libraries for generating the request parameters: https://github.com/GoogleCloudPlatform/java-recaptcha-password-check-helpers (Java), https://github.com/GoogleCloudPlatform/python-recaptcha-password-check-helpers (Python, on PyPI as `recaptcha-password-check-helpers`) and https://github.com/GoogleCloudPlatform/typescript-recaptcha-password-check-helpers (TypeScript).
- Adapted from the official docs: `git clone github.com/GoogleCloudPlatform/reCAPTCHA-PLD` was changed to the `https://github.com/GoogleCloudPlatform/reCAPTCHA-PLD` form that the source links to as the GitHub repo.
- Corrected from the official docs: the source runs `docker build . -t pld-local` directly after `git clone github.com/GoogleCloudPlatform/reCAPTCHA-PLD`. `git clone` leaves the shell in the parent directory, so `.` would not be the cloned repository; the build step here first runs `cd reCAPTCHA-PLD`.
- Source inconsistency: the source text says to extract `reEncryptedUserCredentials` and `encryptedLeakMatchPrefixes` from the response, while the response shows `reencryptedUserCredentialsHash` and `encryptedLeakMatchPrefixes` (the Discovery document has `reencryptedUserCredentialsHash`). The sample JSON response is omitted because it contains `...` and a missing comma.
- Omitted: the Java `verify` snippet (it passes `result.getReEncryptedUserCredentials()` while declaring `result` itself), the full Java sample `CreatePasswordLeakAssessment`, the Node.js (TypeScript) and Python samples (linked on GitHub in the source), and the PowerShell variants.

## Related

- [account-defender.md](./account-defender.md)
- MFA with Fraud Defense: https://docs.cloud.google.com/recaptcha/docs/integrate-account-verification
- REST: https://docs.cloud.google.com/recaptcha/docs/reference/rest/v1/projects.assessments/create
